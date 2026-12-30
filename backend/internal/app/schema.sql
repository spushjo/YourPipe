create extension if not exists pgcrypto;
do $$ begin create role yp_app nologin; exception when duplicate_object then null; end $$;
create schema yp;
grant usage on schema yp to yp_app;

create table yp.organisation (organisation_id uuid primary key, name text not null, zone text not null);
create table yp.person (id uuid primary key, organisation_id uuid not null, name text not null);
create table yp.building (id uuid primary key, organisation_id uuid not null, address text not null, street text not null, phone text not null,
  closing_day int not null, due_day int not null,
  contract text not null default '', responsible text not null default '', identifier text not null default '', settings jsonb not null default '{}');
create table yp.meter (id uuid primary key, organisation_id uuid not null, building_id uuid not null references yp.building, model text not null, serial text not null,
  opening_day text not null, opening jsonb not null, opening_source text not null, closed_system boolean,
  unique (organisation_id, serial));

-- As received, never changed.
create table yp.file (id uuid primary key, organisation_id uuid not null, seq bigint generated always as identity, name text not null, sha text not null, body bytea not null,
  at timestamptz not null, person text not null, unique (organisation_id, sha));
create table yp.reading (id uuid primary key, organisation_id uuid not null, meter_id uuid not null, day text not null, file_id uuid not null, line int not null,
  values jsonb not null, status jsonb not null, unique (organisation_id, file_id, day));
create table yp.entry (id uuid primary key, organisation_id uuid not null, n bigint generated always as identity, meter_id uuid not null, day text not null,
  kind text not null check (kind in ('typed','kept','released')), values jsonb, reason text not null, seen jsonb not null, at timestamptz not null, person text not null);
create table yp.answer (id uuid primary key, organisation_id uuid not null, meter_id uuid not null, day text not null, check_name text not null, values jsonb not null,
  note text not null, at timestamptz not null, person text not null);
create table yp.moved_end (id uuid primary key, organisation_id uuid not null, n bigint generated always as identity, meter_id uuid not null, month text not null, last_day text not null,
  reason text not null, at timestamptz not null, person text not null);
create table yp.statement (id uuid primary key, organisation_id uuid not null, meter_id uuid not null, month text not null, version int not null,
  figures jsonb not null, origins jsonb not null, moved_from text not null, moved_reason text not null, opening_source text not null, fingerprint text not null,
  at timestamptz not null, person text not null, unique (organisation_id, meter_id, month, version));
create table yp.journal (id uuid primary key, organisation_id uuid not null, n bigint generated always as identity, meter_id uuid not null, month text not null,
  statement_id uuid not null references yp.statement, number int not null, replaces uuid references yp.journal, replaces_sent_on text not null default '',
  head jsonb not null, at timestamptz not null, made_on text not null, person text not null);
create table yp.journal_file (journal_id uuid primary key references yp.journal, organisation_id uuid not null, xlsx bytea not null, pdf bytea not null, notes jsonb not null, at timestamptz not null);
create table yp.mark (id uuid primary key, organisation_id uuid not null, n bigint generated always as identity, journal_id uuid not null references yp.journal,
  kind text not null check (kind in ('sent','accepted','returned','undone')), day text not null, reason text not null, at timestamptz not null, person text not null);

-- What became of a file or a journal, and the day that is played. These may change.
create table yp.file_state (file_id uuid primary key references yp.file, organisation_id uuid not null, state text not null, waits text not null default '',
  date_order text not null default '', meter_id uuid, result jsonb not null default '{}');
create table yp.journal_state (journal_id uuid primary key references yp.journal, organisation_id uuid not null, state text not null, error text not null default '');
create table yp.trial (one boolean primary key default true check (one), day text not null);
grant select on yp.trial to yp_app;

create function yp.never() returns trigger language plpgsql as $$ begin raise exception '% is never changed', tg_table_name; end $$;
do $$
declare t text;
begin
  foreach t in array array['file','reading','entry','answer','moved_end','statement','journal','journal_file','mark'] loop
    execute format('create trigger never before update or delete on yp.%I for each row execute function yp.never()', t);
    execute format('grant select, insert on yp.%I to yp_app', t);
  end loop;
  foreach t in array array['organisation','person','building','meter','file_state','journal_state'] loop
    execute format('grant select, insert, update on yp.%I to yp_app', t);
  end loop;
  foreach t in array array['organisation','person','building','meter','file_state','journal_state','file','reading','entry','answer','moved_end','statement','journal','journal_file','mark'] loop
    execute format('alter table yp.%I enable row level security', t);
    execute format('create policy own on yp.%I to yp_app using (organisation_id = nullif(current_setting(''yp.organisation'', true), '''')::uuid)', t);
  end loop;
end $$;
