package app

import (
	"bytes"
	"context"
	"encoding/json"
	"fmt"
	"io"
	"mime/multipart"
	"net/http"
	"slices"
	"strings"
	"time"

	"github.com/jackc/pgx/v5"

	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
	"github.com/spushjo/yourpipe/backend/internal/form"
)

// addJournal asks for a journal of a closed period. If one was handed over, the new one is a corrected one.
func (a *App) addJournal(ctx context.Context, tx Tx, w *World, m day.Month, statement, id string) (string, error) {
	var replaces *string
	sentOn := ""
	if g := w.given(m); g != nil {
		replaces, sentOn = &g.ID, string(g.Marks[0].Day)
	}
	_, err := tx.Exec(ctx, `insert into yp.journal (id, organisation_id, meter_id, month, statement_id, number, replaces, replaces_sent_on, head, at, made_on, person)
		values ($1,$2,$3,$4,$5,$6,$7,$8,$9::jsonb,$10,$11,$12)`, id, a.scope.Organisation, w.Meter, string(m), statement, w.nextNumber(m), replaces, sentOn, toJSON(w.Head),
		w.Now, string(w.Today), a.scope.Person)
	if err != nil {
		return "", err
	}
	_, err = tx.Exec(ctx, `insert into yp.journal_state (journal_id, organisation_id, state) values ($1,$2,'making')`, id, a.scope.Organisation)
	return id, err
}

// Remake makes the journal again: after a return, after new contract data, or because making it failed.
func (a *App) Remake(ctx context.Context, m day.Month, id string) error {
	if !validID(id) {
		return refuse("invalid", "Не хватает номера запроса.")
	}
	err := a.change(ctx, func(tx Tx, w *World) error {
		c, j := w.newest(m), w.journal(m)
		if c == nil {
			return notFound
		}
		if j != nil && j.ID == id {
			return nil
		}
		if len(w.causes(m)) > 0 {
			return conflict("stale", "Показания изменились после закрытия. Закройте период заново, и журнал сделается сам.")
		}
		if j != nil && (j.last() == "sent" || j.last() == "accepted") {
			return conflict("sent", "Журнал уже передан и не меняется.")
		}
		_, err := a.addJournal(ctx, tx, w, m, c.ID, id)
		return err
	})
	if err == nil {
		a.work <- id
	}
	return err
}

// Mark records what happened to the paper outside the platform.
func (a *App) Mark(ctx context.Context, journal, id, kind string, on day.Date, reason string) error {
	reason = strings.TrimSpace(reason)
	if !validID(journal) {
		return notFound
	}
	return a.change(ctx, func(tx Tx, w *World) error {
		var j *Journal
		for _, all := range w.Journals {
			for i := range all {
				if all[i].ID == journal {
					j = &all[i]
				}
			}
		}
		if j == nil {
			return notFound
		}
		for _, m := range j.Marks {
			if m.ID == id {
				return nil
			}
		}
		if cur := w.journal(j.Month); cur.ID != j.ID {
			return conflict("newer", "Есть более новый журнал. Отметьте его.")
		}
		f := &Fault{Status: 422, Code: "invalid", Text: "Проверьте поля.", Fields: map[string]string{}}
		switch kind {
		case "sent":
			if j.State != "ready" {
				return conflict("not_ready", "Журнал ещё не готов.")
			}
			if j.given() {
				return conflict("marked", "Отправку уже отметили.")
			}
			from, to := w.sentWindow(j.Month, *j)
			switch {
			case to < from:
				return conflict("stale", "Показания изменились раньше, чем журнал мог быть передан. Закройте период заново.")
			case (on < from || on > to) && to < w.Today:
				f.Fields["day"] = fmt.Sprintf("Показания изменились %s. Этот журнал мог быть передан с %s по %s.", to.Add(1).RU(), from.RU(), to.RU())
			case on < from || on > to:
				f.Fields["day"] = fmt.Sprintf("Подходит дата с %s по %s.", from.RU(), to.RU())
			}
		case "accepted", "returned":
			if j.last() != "sent" {
				return conflict("marked", "Сначала отметьте отправку.")
			}
			if from := j.Marks[0].Day; on < from || on > w.Today {
				f.Fields["day"] = fmt.Sprintf("Подходит дата с %s по %s.", from.RU(), w.Today.RU())
			}
			if kind == "returned" && reason == "" {
				f.Fields["reason"] = "Напишите, почему вернули."
			}
		case "undone":
			if !w.canUndo(j.Month, *j, true) {
				return conflict("too_late", "Отметку об отправке можно снять только в тот же день.")
			}
			if reason == "" {
				f.Fields["reason"] = "Напишите, почему снимаете отметку."
			}
			on = w.Today
		default:
			return refuse("invalid", "Неизвестная отметка.")
		}
		if len(f.Fields) > 0 {
			return f
		}
		if !validID(id) {
			id = newID()
		}
		_, err := tx.Exec(ctx, `insert into yp.mark (id, organisation_id, journal_id, kind, day, reason, at, person) values ($1,$2,$3,$4,$5,$6,$7,$8)`,
			id, a.scope.Organisation, j.ID, kind, string(on), reason, w.Now, a.scope.Person)
		return err
	})
}

// The making of files is background work: closing doesn't wait for it, and a restart takes it up again.

func (a *App) resume(ctx context.Context) error {
	return a.tx(ctx, func(tx Tx) error {
		ids, err := collect(ctx, tx, `select journal_id::text from yp.journal_state where organisation_id = $1 and state = 'making'`, []any{a.scope.Organisation},
			func(r pgx.Rows) (s string, err error) { err = r.Scan(&s); return })
		for _, id := range ids {
			a.work <- id
		}
		return err
	})
}

func (a *App) worker(ctx context.Context) {
	for id := range a.work {
		var err error
		for try := range 5 {
			if err = a.makeFiles(ctx, id); err == nil {
				break
			}
			logError("journal", err)
			time.Sleep(time.Duration(1<<try) * time.Second)
		}
		if err != nil {
			logError("journal state", a.tx(ctx, func(tx Tx) error {
				_, err := tx.Exec(ctx, `update yp.journal_state set state = 'failed' where journal_id = $1 and organisation_id = $2`, id, a.scope.Organisation)
				return err
			}))
		}
	}
}

func (a *App) makeFiles(ctx context.Context, id string) error {
	var in form.Input
	done := true
	err := a.tx(ctx, func(tx Tx) error {
		w, err := a.world(ctx, tx)
		if err != nil {
			return err
		}
		for _, all := range w.Journals {
			for _, j := range all {
				if j.ID != id || j.State == "ready" {
					continue
				}
				done = false
				c := w.byID(j.StatementID)
				in = form.Input{Head: j.Head, Statement: c.S, Reasons: map[day.Date]string{}, Number: j.Number, MadeOn: j.MadeOn, ReplacesSentOn: j.ReplacesSentOn,
					MovedFrom: c.MovedFrom, MovedReason: c.MovedReason, OpeningSource: c.OpeningSource}
				for d, o := range c.Origins {
					if o.Entry != nil {
						in.Reasons[d] = o.Entry.Reason
					}
				}
				if j.Replaces != "" {
					i := slices.IndexFunc(all, func(x Journal) bool { return x.ID == j.Replaces })
					in.Replaces = &w.byID(all[i].StatementID).S
				}
			}
		}
		return nil
	})
	if err != nil || done {
		return err
	}
	xlsx, notes, err := form.Workbook(in)
	if err != nil {
		return err
	}
	pdf, err := a.pdf(ctx, xlsx)
	if err != nil {
		return err
	}
	return a.tx(ctx, func(tx Tx) error {
		if _, err := tx.Exec(ctx, `insert into yp.journal_file (journal_id, organisation_id, xlsx, pdf, notes, at) values ($1,$2,$3,$4,$5::jsonb,now()) on conflict do nothing`,
			id, a.scope.Organisation, xlsx, pdf, toJSON(notes)); err != nil {
			return err
		}
		_, err := tx.Exec(ctx, `update yp.journal_state set state = 'ready' where journal_id = $1 and organisation_id = $2`, id, a.scope.Organisation)
		return err
	})
}

func (a *App) pdf(ctx context.Context, xlsx []byte) ([]byte, error) {
	ctx, cancel := context.WithTimeout(ctx, 60*time.Second)
	defer cancel()
	var body bytes.Buffer
	m := multipart.NewWriter(&body)
	part, err := m.CreateFormFile("files", "journal.xlsx")
	if err != nil {
		return nil, err
	}
	part.Write(xlsx)
	m.Close()
	req, err := http.NewRequestWithContext(ctx, http.MethodPost, a.pdfURL+"/forms/libreoffice/convert", &body)
	if err != nil {
		return nil, err
	}
	req.Header.Set("Content-Type", m.FormDataContentType())
	res, err := http.DefaultClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer res.Body.Close()
	out, err := io.ReadAll(res.Body)
	if err != nil {
		return nil, err
	}
	if res.StatusCode != http.StatusOK {
		return nil, fmt.Errorf("pdf service: %d %s", res.StatusCode, out)
	}
	return out, nil
}

// JournalFile hands out the stored bytes.
func (a *App) JournalFile(ctx context.Context, id, kind string) (name string, body []byte, err error) {
	if !validID(id) {
		return "", nil, notFound
	}
	err = a.tx(ctx, func(tx Tx) error {
		var figures, head []byte
		var number int
		column := map[string]string{"pdf": "pdf", "xlsx": "xlsx"}[kind]
		err := tx.QueryRow(ctx, `select s.figures, j.head, j.number, f.`+column+` from yp.journal_file f join yp.journal j on j.id = f.journal_id and j.organisation_id = f.organisation_id
			join yp.statement s on s.id = j.statement_id and s.organisation_id = j.organisation_id where f.journal_id = $1 and f.organisation_id = $2`, id, a.scope.Organisation).
			Scan(&figures, &head, &number, &body)
		if noRows(err) {
			return notFound
		}
		if err != nil {
			return err
		}
		var s calc.Statement
		var h form.Head
		if err := json.Unmarshal(figures, &s); err != nil {
			return err
		}
		if err := json.Unmarshal(head, &h); err != nil {
			return err
		}
		name = form.FileName(h, s, number) + "." + kind
		return nil
	})
	return
}

// Contract stores what the paper says about the contract. Only the fields that were sent are written.
func (a *App) Contract(ctx context.Context, fields map[string]string) error {
	return a.change(ctx, func(tx Tx, w *World) error {
		for _, name := range []string{"contract", "responsible", "identifier", "phone"} {
			v, ok := fields[name]
			if !ok {
				continue
			}
			if v = strings.TrimSpace(v); len([]rune(v)) > 100 {
				return refuse("invalid", "Слишком длинно: не больше 100 знаков.")
			}
			if _, err := tx.Exec(ctx, `update yp.building set `+name+` = $1 where id = $2 and organisation_id = $3`, v, w.Building, a.scope.Organisation); err != nil {
				return err
			}
		}
		return nil
	})
}
