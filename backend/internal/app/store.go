// Package app is the trial program: one organisation, one user, the way from a file to a sent journal.
package app

import (
	"context"
	_ "embed"
	"encoding/json"
	"errors"
	"fmt"
	"log/slog"
	"sync"
	"time"
	"uuid"

	"github.com/jackc/pgx/v5"
	"github.com/jackc/pgx/v5/pgxpool"

	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
)

//go:embed schema.sql
var schemaSQL string

type Tx = pgx.Tx

// Scope says for whom a request works. The trial has one; a test makes others.
type Scope struct{ Organisation, Person string }

var Trial = Scope{"0199b1a0-0000-7000-8000-000000000001", "И. Петрова"}

type App struct {
	pool   *pgxpool.Pool
	pdfURL string
	scope  Scope
	work   chan string
	closed sync.Once
}

// Fault is an error a user can read.
type Fault struct {
	Status int               `json:"-"`
	Code   string            `json:"code"`
	Text   string            `json:"text"`
	Fields map[string]string `json:"fields,omitempty"`
	Asks   []calc.Finding    `json:"asks,omitempty"`
}

func (f *Fault) Error() string { return f.Code + ": " + f.Text }

func refuse(code, text string, args ...any) *Fault {
	return &Fault{Status: 422, Code: code, Text: fmt.Sprintf(text, args...)}
}
func conflict(code, text string) *Fault { return &Fault{Status: 409, Code: code, Text: text} }

var notFound = &Fault{Status: 404, Code: "not_found", Text: "Такой страницы нет, или у вас нет к ней доступа."}

func New(ctx context.Context, db, pdfURL string) (*App, error) {
	pool, err := pgxpool.New(ctx, db)
	if err != nil {
		return nil, err
	}
	a := &App{pool: pool, pdfURL: pdfURL, scope: Trial, work: make(chan string, 1000)}
	var there bool
	for try := 0; ; try++ {
		if err = pool.QueryRow(ctx, `select to_regclass('yp.trial') is not null`).Scan(&there); err == nil {
			break
		}
		if try > 60 {
			return nil, err
		}
		time.Sleep(500 * time.Millisecond)
	}
	if !there {
		if err := a.Reset(ctx); err != nil {
			return nil, err
		}
	}
	go a.worker(ctx)
	return a, a.resume(ctx)
}

// As gives the same program for somebody else.
func (a *App) As(s Scope) *App {
	return &App{pool: a.pool, pdfURL: a.pdfURL, scope: s, work: a.work}
}

// tx runs f as the program's own role, which sees the rows of one organisation only.
func (a *App) tx(ctx context.Context, f func(Tx) error) error {
	return pgx.BeginFunc(ctx, a.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(ctx, `select set_config('yp.organisation', $1, true)`, a.scope.Organisation); err != nil {
			return err
		}
		if _, err := tx.Exec(ctx, `set local role yp_app`); err != nil {
			return err
		}
		return f(tx)
	})
}

// Reset empties everything and puts the start of the journey there.
func (a *App) Reset(ctx context.Context) error {
	return pgx.BeginFunc(ctx, a.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(ctx, `drop schema if exists yp cascade`); err != nil {
			return err
		}
		if _, err := tx.Exec(ctx, schemaSQL); err != nil {
			return err
		}
		opening := `{"heat":"146.22","supply_volume":"30087.5","return_volume":"30079.62","supply_mass":"0","return_mass":"0","hours_worked":"3170.46"}`
		for _, q := range []struct {
			sql  string
			args []any
		}{
			{`insert into yp.trial (day) values ('2026-10-24')`, nil},
			{`insert into yp.organisation values ($1, 'ООО Интарный 24', 'Asia/Vladivostok')`, []any{Trial.Organisation}},
			{`insert into yp.person values (gen_random_uuid(), $1, $2)`, []any{Trial.Organisation, Trial.Person}},
			{`insert into yp.building (id, organisation_id, address, street, phone, closing_day, due_day)
			  values ('0199b1a0-0000-7000-8000-000000000002', $1, 'г. Владивосток, ул. Барбюса 18', 'ул. Барбюса 18', '700-54-75', 23, 26)`, []any{Trial.Organisation}},
			{`insert into yp.meter values ('0199b1a0-0000-7000-8000-000000000003', $1, '0199b1a0-0000-7000-8000-000000000002', 'Эльф-03', '19503113',
			  '2026-10-05', $2::jsonb, 'последний журнал в Excel', true)`, []any{Trial.Organisation, opening}},
		} {
			if _, err := tx.Exec(ctx, q.sql, q.args...); err != nil {
				return err
			}
		}
		return nil
	})
}

var zone = func() *time.Location {
	z, err := time.LoadLocation("Asia/Vladivostok")
	if err != nil {
		return time.FixedZone("VLAT", 10*3600)
	}
	return z
}()

// now is the day that is played, at the real time of day in the organisation's zone.
func (a *App) now(ctx context.Context, tx Tx) (time.Time, error) {
	var d string
	if err := tx.QueryRow(ctx, `select day from yp.trial`).Scan(&d); err != nil {
		return time.Time{}, err
	}
	t, clock := day.Date(d).Time(), time.Now().In(zone)
	return time.Date(t.Year(), t.Month(), t.Day(), clock.Hour(), clock.Minute(), clock.Second(), clock.Nanosecond(), zone), nil
}

func (a *App) SetDay(ctx context.Context, d day.Date) error {
	_, err := a.pool.Exec(ctx, `update yp.trial set day = $1`, string(d))
	return err
}

func onDay(t time.Time) day.Date { return day.From(t.In(zone)) }

func newID() string { return uuid.NewV7().String() }

func validID(s string) bool { _, err := uuid.Parse(s); return err == nil }

func toJSON(v any) string {
	b, err := json.Marshal(v)
	if err != nil {
		panic(err)
	}
	return string(b)
}

func collect[T any](ctx context.Context, tx Tx, sql string, args []any, scan func(pgx.Rows) (T, error)) ([]T, error) {
	rows, err := tx.Query(ctx, sql, args...)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	var out []T
	for rows.Next() {
		x, err := scan(rows)
		if err != nil {
			return nil, err
		}
		out = append(out, x)
	}
	return out, rows.Err()
}

func noRows(err error) bool { return errors.Is(err, pgx.ErrNoRows) }

func logError(what string, err error) {
	if err != nil {
		slog.Error(what, "error", err)
	}
}
