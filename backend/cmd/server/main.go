// The trial program of the pilot specification. It is thrown away afterwards.
package main

import (
	"context"
	"log"
	"net/http"
	"os"
	"time"
	_ "time/tzdata"

	"github.com/spushjo/yourpipe/backend/internal/app"
)

func env(name, otherwise string) string {
	if v := os.Getenv(name); v != "" {
		return v
	}
	return otherwise
}

func main() {
	a, err := app.New(context.Background(), env("DB", "postgres://yp:yp@localhost:5433/yp"), env("PDF_URL", "http://localhost:3011"))
	if err != nil {
		log.Fatal(err)
	}
	server := &http.Server{Addr: env("ADDR", "127.0.0.1:8090"), Handler: a.Handler(env("STATIC", "../frontend/dist")), ReadHeaderTimeout: 10 * time.Second}
	log.Println("http://" + server.Addr)
	log.Fatal(server.ListenAndServe())
}
