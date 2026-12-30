package app

import (
	"context"
	"encoding/json"
	"errors"
	"io"
	"log/slog"
	"net/http"
	"net/url"
	"os"
	"path/filepath"
	"strings"

	"github.com/spushjo/yourpipe/backend/internal/day"
)

type MonthRow struct {
	Month day.Month `json:"month"`
	Name  string    `json:"name"`
	State string    `json:"state"`
	Needs bool      `json:"needs"`
}

type State struct {
	Today   day.Date   `json:"today"`
	Org     string     `json:"organisation"`
	Person  string     `json:"person"`
	Months  []MonthRow `json:"months"`
	Start   day.Month  `json:"start"`
	Waiting int        `json:"waiting"`
}

// needs says whether a period wants something from the keeper.
func (w *World) needs(m day.Month) bool {
	c, j := w.newest(m), w.journal(m)
	switch {
	case c == nil:
		return w.Today >= w.live(m).Last
	case len(w.causes(m)) > 0 || len(w.offers(m)) > 0:
		return true
	default:
		return j == nil || !j.given() || j.last() == "returned"
	}
}

func (a *App) State(ctx context.Context) (*State, error) {
	var s *State
	err := a.tx(ctx, func(tx Tx) error {
		w, err := a.world(ctx, tx)
		if err != nil {
			return err
		}
		s = &State{Today: w.Today, Org: w.Head.Organisation, Person: a.scope.Person}
		for _, m := range w.months() {
			r := MonthRow{m, title(m.RU()), w.state(m), w.needs(m)}
			s.Months = append(s.Months, r)
			if s.Start == "" && r.Needs {
				s.Start = m
			}
		}
		if s.Start == "" {
			s.Start = s.Months[len(s.Months)-1].Month
		}
		return tx.QueryRow(ctx, `select count(*) from yp.file_state where organisation_id = $1 and state = 'waiting'`, a.scope.Organisation).Scan(&s.Waiting)
	})
	return s, err
}

func (a *App) Period(ctx context.Context, m day.Month) (*PeriodView, error) {
	var v *PeriodView
	err := a.tx(ctx, func(tx Tx) error {
		w, err := a.world(ctx, tx)
		if err != nil {
			return err
		}
		v, err = w.period(m)
		return err
	})
	return v, err
}

type handler func(r *http.Request) (any, error)

func (h handler) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	out, err := h(r)
	w.Header().Set("Cache-Control", "no-store")
	w.Header().Set("Content-Type", "application/json; charset=utf-8")
	if err != nil {
		var f *Fault
		if !errors.As(err, &f) {
			slog.Error("request", "path", r.URL.Path, "error", err)
			f = &Fault{Status: 500, Code: "internal", Text: "Ошибка на нашей стороне. Попробуйте ещё раз."}
		}
		w.WriteHeader(f.Status)
		json.NewEncoder(w).Encode(f)
		return
	}
	if out == nil {
		out = struct{}{}
	}
	json.NewEncoder(w).Encode(out)
}

func body[T any](r *http.Request) (T, error) {
	var v T
	if err := json.NewDecoder(io.LimitReader(r.Body, 1<<20)).Decode(&v); err != nil {
		return v, refuse("invalid", "Запрос не читается.")
	}
	return v, nil
}

func (a *App) Handler(static string) http.Handler {
	mux := http.NewServeMux()
	on := func(route string, h handler) { mux.Handle(route, h) }
	month := func(r *http.Request) (day.Month, error) {
		m, ok := day.ParseMonth(r.PathValue("month"))
		if !ok {
			return "", notFound
		}
		return m, nil
	}
	date := func(r *http.Request) (day.Date, error) {
		d, ok := day.Parse(r.PathValue("day"))
		if !ok {
			return "", notFound
		}
		return d, nil
	}

	on("GET /api/state", func(r *http.Request) (any, error) { return a.State(r.Context()) })
	on("GET /api/periods/{month}", func(r *http.Request) (any, error) {
		m, err := month(r)
		if err != nil {
			return nil, err
		}
		return a.Period(r.Context(), m)
	})
	on("POST /api/periods/{month}/close", func(r *http.Request) (any, error) {
		m, err := month(r)
		if err != nil {
			return nil, err
		}
		in, err := body[struct{ ID, Fingerprint string }](r)
		if err != nil {
			return nil, err
		}
		// The keeper may leave the page: what was begun is finished.
		return nil, a.ClosePeriod(context.WithoutCancel(r.Context()), m, in.ID, in.Fingerprint)
	})
	on("POST /api/periods/{month}/journal", func(r *http.Request) (any, error) {
		m, err := month(r)
		if err != nil {
			return nil, err
		}
		in, err := body[struct{ ID string }](r)
		if err != nil {
			return nil, err
		}
		return nil, a.Remake(context.WithoutCancel(r.Context()), m, in.ID)
	})
	on("POST /api/periods/{month}/end", func(r *http.Request) (any, error) {
		m, err := month(r)
		if err != nil {
			return nil, err
		}
		in, err := body[struct {
			Last   day.Date
			Reason string
		}](r)
		if err != nil {
			return nil, err
		}
		return nil, a.MoveEnd(r.Context(), m, in.Last, in.Reason)
	})
	on("GET /api/days/{day}", func(r *http.Request) (any, error) {
		d, err := date(r)
		if err != nil {
			return nil, err
		}
		return a.Day(r.Context(), d)
	})
	on("POST /api/days/{day}", func(r *http.Request) (any, error) {
		d, err := date(r)
		if err != nil {
			return nil, err
		}
		in, err := body[Typing](r)
		if err != nil {
			return nil, err
		}
		return nil, a.TypeDay(r.Context(), d, in)
	})
	on("POST /api/days/{day}/confirm", func(r *http.Request) (any, error) {
		d, err := date(r)
		if err != nil {
			return nil, err
		}
		in, err := body[struct{ Token, Note string }](r)
		if err != nil {
			return nil, err
		}
		return nil, a.Confirm(r.Context(), d, in.Token, in.Note)
	})
	on("POST /api/days/{day}/choose", func(r *http.Request) (any, error) {
		d, err := date(r)
		if err != nil {
			return nil, err
		}
		in, err := body[struct{ Token, What, Reason string }](r)
		if err != nil {
			return nil, err
		}
		return nil, a.Choose(r.Context(), d, in.Token, in.What, in.Reason)
	})
	on("POST /api/preview", func(r *http.Request) (any, error) {
		in, err := body[map[string]string](r)
		if err != nil {
			return nil, err
		}
		return map[string]any{"heat": a.Preview(in)}, nil
	})
	on("POST /api/journals/{id}/marks", func(r *http.Request) (any, error) {
		in, err := body[struct {
			ID, Kind, Reason string
			Day              day.Date
		}](r)
		if err != nil {
			return nil, err
		}
		return nil, a.Mark(r.Context(), r.PathValue("id"), in.ID, in.Kind, in.Day, in.Reason)
	})
	on("PUT /api/contract", func(r *http.Request) (any, error) {
		in, err := body[map[string]string](r)
		if err != nil {
			return nil, err
		}
		return nil, a.Contract(r.Context(), in)
	})
	on("GET /api/files", func(r *http.Request) (any, error) { return a.FileList(r.Context()) })
	on("GET /api/files/{id}", func(r *http.Request) (any, error) { return a.File(r.Context(), r.PathValue("id")) })
	on("POST /api/files", func(r *http.Request) (any, error) {
		data, err := io.ReadAll(io.LimitReader(r.Body, maxFile+1))
		if err != nil {
			return nil, refuse("invalid", "Файл не дошёл целиком. Попробуйте ещё раз.")
		}
		name, _ := url.QueryUnescape(r.URL.Query().Get("name"))
		id, repeat, err := a.Upload(r.Context(), r.URL.Query().Get("id"), name, data)
		if err != nil {
			return nil, err
		}
		return map[string]any{"id": id, "repeat": repeat}, nil
	})
	on("POST /api/files/{id}/{action}", func(r *http.Request) (any, error) {
		in, err := body[struct{ Order string }](r)
		if err != nil {
			return nil, err
		}
		return nil, a.FileAction(r.Context(), r.PathValue("id"), r.PathValue("action"), in.Order)
	})
	on("PUT /api/trial/day", func(r *http.Request) (any, error) {
		in, err := body[struct{ Day day.Date }](r)
		if err != nil {
			return nil, err
		}
		if _, ok := day.Parse(string(in.Day)); !ok {
			return nil, refuse("invalid", "Не дата.")
		}
		return nil, a.SetDay(r.Context(), in.Day)
	})
	on("POST /api/trial/reset", func(r *http.Request) (any, error) { return nil, a.Reset(r.Context()) })

	download := func(w http.ResponseWriter, r *http.Request, kind, name string, data []byte, err error) {
		if err != nil {
			handler(func(*http.Request) (any, error) { return nil, err }).ServeHTTP(w, r)
			return
		}
		w.Header().Set("Content-Type", kind)
		w.Header().Set("X-Content-Type-Options", "nosniff")
		w.Header().Set("Content-Disposition", "attachment; filename*=UTF-8''"+url.PathEscape(name))
		w.Write(data)
	}
	mux.HandleFunc("GET /api/journals/{id}/{kind}", func(w http.ResponseWriter, r *http.Request) {
		kinds := map[string]string{"pdf": "application/pdf", "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}
		kind := r.PathValue("kind")
		if kinds[kind] == "" {
			download(w, r, "", "", nil, notFound)
			return
		}
		name, data, err := a.JournalFile(r.Context(), r.PathValue("id"), kind)
		download(w, r, kinds[kind], name, data, err)
	})
	mux.HandleFunc("GET /api/files/{id}/body", func(w http.ResponseWriter, r *http.Request) {
		name, data, err := a.FileBody(r.Context(), r.PathValue("id"))
		download(w, r, "application/octet-stream", name, data, err)
	})
	mux.HandleFunc("GET /", func(w http.ResponseWriter, r *http.Request) {
		file := filepath.Join(static, filepath.Clean("/"+r.URL.Path))
		if info, err := os.Stat(file); err != nil || info.IsDir() {
			if strings.HasPrefix(r.URL.Path, "/assets/") {
				http.NotFound(w, r)
				return
			}
			file = filepath.Join(static, "index.html")
			w.Header().Set("Cache-Control", "no-cache")
		}
		http.ServeFile(w, r, file)
	})
	return mux
}
