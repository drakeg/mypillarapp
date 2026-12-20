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

### White-label self-service increment

- Tenant owner/admin can edit the existing organization branding record from the dashboard at `/staff/branding`; authorization uses active memberships and resolved tenant context, with session-bound CSRF.
- Account, portal and scheduling shell uses the saved display name, logo/favicon, tagline, support email, and primary/secondary accents. Choose contrasting primary button text; preserve the MIT/developer footer.
- Registration is host-scoped and never lists unrelated tenants; account completion/error screens and account email subjects use resolved tenant identity.
- Acceptance: real request-handler tests with SQLite and two hosts, unauthorized/foreign sessions, malformed image URLs, blank optional fields, persisted settings, and mocked verification/reset emails.
- Still pending: public-site override reconciliation, legacy global admin and messaging surfaces, verified tenant email sender identity, PDFs/exports, full integration audit, and deployed browser acceptance. Continue S10-T03 availability/blackouts.

### S10-T03 — resource availability and blackout editor

- Tenant owner/admin manages weekly availability and dated blackout intervals for existing calendar resources using `/staff/scheduling/config`.
- Times are entered in the calendar's IANA timezone; blackout timestamps are converted to UTC for the existing scheduling engine.
- Resource ownership, membership role and session-bound form CSRF remain enforced. Existing overlap, range and active-resource constraints are retained.
- Acceptance: focused UI submission tests for valid weekly intervals, local-to-UTC conversion, CSRF rejection, foreign-resource rejection and invalid DST/time input; full Django regression gates. No new schema or paid dependencies.
