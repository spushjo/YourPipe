# 01 — Product brief

Purpose: problem, users, JTBD, scope, success measures. Audience: all. Status: drafted. Dependencies: `02-domain-model`.
Inputs to read: `02-domain-model.md`.

## 1. Problem

Monthly ritual: copy calculator archive into a 73-sheet workbook, fix dates, drag formulas, print, sign. Error-prone (D1–D14), no single source of truth, no validation, no archive.

## 2. Users

Operator (office engineer/accountant, non-technical, Windows+Excel, prints A4, 1..N buildings); Approver (signs printed form); Admin (installs, backs up, manages users/templates); Inspector (receives output only).

## 3. Jobs-to-be-done

1. Import daily archive without manual cell edits.
2. Validate before generating (catch D1–D14).
3. Generate a faithful Excel report (C3) for any supplier layout.
4. Declare bindings for a new template without code.
5. Track period chain + events (resets, splits, gaps).
6. Backfill history from legacy workbook.
7. Archive issued reports immutably.
8. Manage users/roles/tokens + backup/restore.

## 4. Scope

In v1: objects/devices; import; validation; periods + chain; events; generation + archive; template builder; backfill; users/roles; backup/restore. Out: e-submission, e-signatures, in-browser spreadsheet editing, chart authoring, BI beyond simple trends, user-defined custom fields (extension point only).

## 5. Success measures

Clean month from upload to download ≤3 minutes with zero manual cell edits; 100% of D1–D14 caught by named rules; golden proof reproduces 10.25 cell-by-cell (values, formats, merges, print setup).

REQ-PRO-001 When an operator completes F2, the system shall require zero manual cell edits for a clean month. Example: 28 valid rows → generate → download in ≤3 min.
