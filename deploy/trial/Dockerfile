# The trial in one image: the pages, and the program that serves them.
FROM node:24-alpine AS pages
WORKDIR /src
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY frontend/index.html frontend/vite.config.ts frontend/tsconfig.json ./
COPY frontend/src ./src
RUN npm run build

FROM golang:1.27.5-alpine AS program
WORKDIR /src
COPY backend/go.mod backend/go.sum ./
RUN go mod download
COPY backend/ ./
RUN CGO_ENABLED=0 go build -o /server ./cmd/server

FROM alpine:3.23
RUN apk add --no-cache tzdata
COPY --from=program /server /server
COPY --from=pages /src/dist /web
ENV ADDR=0.0.0.0:8090 STATIC=/web
USER nobody
ENTRYPOINT ["/server"]
