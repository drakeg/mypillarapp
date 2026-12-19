# Sprint 10 — Scheduling product experience

Goal: make the scheduling foundations usable by small businesses.

- S10-T01: staff-only read-only agenda, calendar and date filters, tenant-local presentation, authorization tests.
- S10-T02: owner/admin calendar, service and resource configuration with CSRF protection.
- S10-T03: availability and blackout management.
- S10-T04: public booking screens with authoritative slot validation and abuse controls.
- S10-T05: customer appointment management and staff lifecycle actions.
- S10-T06: LAN Docker browser smoke tests, usability fixes, release acceptance and rollback.

Acceptance: preserve Sprint 1–9 gates; verify session and tenant isolation, accessible forms, no customer data leakage, and real booking workflows. No live provider credentials or paid services required. Do not declare production readiness from unit tests alone.

## Approved scope adjustment — white-label foundation

P0 cross-cutting requirement: use existing tenant branding for authenticated workspace, portal and authentication pages; neutral fallback; preserve stable calendar identifiers. Follow-up: administration, email, PDFs, favicon, theme coverage, and integration audit. Scheduling tasks remain in scope.
