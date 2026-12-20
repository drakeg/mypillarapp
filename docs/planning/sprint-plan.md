# Sprint Plan

## Method

Development uses goal-oriented Sprints. Each Sprint has locked scope, requirements, acceptance tests, deliverables, entry criteria, and exit criteria. New ideas go to the backlog unless required to meet the current Sprint goal.

## Definition of Sprint completion

- all requirements implemented;
- all acceptance tests pass;
- regression tests pass;
- documentation updated;
- deployment reproducible;
- release/rollback evidence recorded;
- no later-sprint functionality introduced;
- owner approves the demonstration.

## Sprint 1 status

Sprint 1 — Single-Business MVP is complete as the protected compatibility baseline.

Its public site, customer intake, messaging, customer authentication, dashboard/profile, bootstrap admin, SES/SSM integration, deployment, and regression behavior remain protected while Sprint 2 evolves the platform.

## Sprint 2 status

Sprint 2 — Multi-Tenant Foundation is complete as the protected multi-tenant baseline.

### Objective achieved

The platform now supports tenant/domain resolution, tenant-scoped customer data and authentication, organization memberships and roles, tenant lifecycle/administration, and a separate platform-super-admin boundary while preserving Sprint 1 compatibility.

### Completed implementation

- S2-T01 through S2-T03: tenant persistence, host resolution, and request context;
- S2-T04 through S2-T07: tenant-scoped conversations, public request flow, customer isolation, and auth links;
- S2-T08 through S2-T10: tenant-scoped identities, organization management, and branding;
- S2-T11 through S2-T13: onboarding, lifecycle management, and tenant administration dashboard;
- S2-T14 through S2-T17: membership RBAC, membership-aware authorization, platform-super-admin boundary, and legacy session-read migration;
- S2-T18 through S2-T19: regression evidence and enforced CI closure gates;
- S2-T20: formal closure evidence and handoff to Sprint 3.

### Closure evidence

See [Sprint 2 Closure Record](../09-release/sprint-2-closure.md).

Repository/CI acceptance is complete. Production deployment/manual smoke evidence remains deployment-time work and must not be inferred from CI.

## Sprint 3 status

Sprint 3 — Site Builder is complete at the repository/CI level.

### Objective achieved

The platform now supports tenant-owned sites, domain-to-site resolution, site branding, navigation, pages, services/forms, media references, membership-authorized Site Builder administration, public rendering for published non-Solutions sites, and a non-destructive staged Solutions migration.

### Closure evidence

See [Sprint 3 Closure Record](../09-release/sprint-3-closure.md).

Repository/CI acceptance is complete at `79549d38741a167198146c601c0fdb32b039dbdb`. Production/manual smoke evidence and the separate Solutions Site Builder cutover remain deployment-time work.

## Sprint 4 status

Sprint 4 — CRM is complete at the repository/CI level.

### Objective achieved

The platform now has tenant-safe canonical companies, contacts, opportunities, CRM tasks, append-only activities, non-destructive conversation linkage, quote foundations, membership-derived CRM authorization, and audit-gated legacy CRM migration compatibility.

### Closure evidence

See [Sprint 4 Closure Record](../09-release/sprint-4-closure.md).

Repository/CI acceptance is complete at `9f18418dcde6dcb4b1f6c40e1d071baeed6515c3`. Production/manual smoke evidence remains deployment-time work.

## Sprint 5 status

Sprint 5 — Customer Portal is complete at the repository/CI level.

### Objective achieved

The platform now has tenant-safe customer projects, tickets/work requests, file metadata, notifications, richer messaging, unified customer history, customer/staff portal authorization, authenticated portal surfaces, and audit-gated non-destructive compatibility with existing customer history.

### Closure evidence

See [Sprint 5 Closure Record](../09-release/sprint-5-closure.md).

Repository/CI acceptance is complete at `474fa941cca5f092d748479aeeef8e90bafdbc4c`. Production/manual smoke evidence remains deployment-time work.

## Sprint 6 status

Sprint 6 — Creator and Commerce Tools is complete at the repository/CI level.

### Objective achieved

The platform now has tenant-safe creator profiles, links, affiliate disclosures, content collections, digital-download metadata, storefront/product foundations, first-party analytics, least-privilege creator administration, safe public creator/storefront rendering, and non-destructive Mad Mallards Adventures compatibility.

### Closure evidence

See [Sprint 6 Closure Record](../09-release/sprint-6-closure.md).

Repository/CI acceptance is complete at `ae3c1ba9f0a6e4959c69f617fec0d4ef3f368a35`. Production/manual smoke evidence remains deployment-time work.

## Sprint 7 status

Sprint 7 — AI Assistance is complete at the repository/CI level.

### Objective

Add measurable AI assistance for tenant staff and creator workflows while preserving tenant isolation, requiring human review for consequential output, and preventing uncontrolled model usage or cost.

### Locked plan

See [Sprint 7 Plan — AI Assistance](sprint-7-plan.md).

### Current step

S7-T10 — Sprint 7 regression and closure.

This step adds the focused `make test-sprint7` gate, enforces it in CI, records closure/rollback evidence, and establishes the final Sprint 7 repository/CI baseline when the closure PR merges green.

### Protected baselines

- Sprint 1 public/customer/admin journeys remain protected.
- Sprint 2 tenant resolution, isolation, membership authorization, and platform-admin separation remain protected.
- Sprint 3 Site Builder/domain/rendering behavior remains protected.
- Sprint 4 CRM ownership, relationships, authorization, and migration compatibility remain protected.
- Sprint 5 Customer Portal ownership, visibility, messaging, authorization, compatibility, and focused regression gate remain protected.
- Sprint 6 Creator Tools ownership, publishing, analytics, authorization, compatibility, and focused regression gate remain protected.

### Closure evidence

See [Sprint 7 Closure Record](../09-release/sprint-7-closure.md).

Repository/CI acceptance is complete at `ddddd495795d3c3b9de84191acb2cf9aa48167e8`. Production/provider verification remains deployment-time work.


## Sprint 8 status

Sprint 8 — Billing and Commercialization is complete at the repository/CI level.

### Objective

Support external paying organizations with tenant-safe plans, subscriptions, billing state, quotas, invoices, licensing, and onboarding while preserving existing product behavior for unpaid/internal tenants.

### Locked plan

See [Sprint 8 Plan — Billing and Commercialization](sprint-8-plan.md).

### Closure baseline

Repository/CI acceptance is complete at `0751ac4c5cd3049473bada3c620052dbdad9ec88`. Production Stripe/live-money verification remains deployment-time work.


### Repository standards maintenance

Standardized README badge maintenance was incorporated into Sprint 8 delivery hygiene using `drakeg/madmallard-repository-standards` as the source of truth. The repository now keeps a generated badge block under the README title, validates badge drift in CI, and documents ongoing badge maintenance in `AGENTS.md` and `CONTRIBUTING.md`.


### Sprint 8 closure evidence

See [Sprint 8 Closure Record](../09-release/sprint-8-closure.md).


## Sprint 9 status

Sprint 9 — Bookings and Calendars is closed at repository/CI level.

### Objective

Help SMB tenants publish bookable services, manage availability, prevent double-booking, and let customers manage appointments without duplicating existing CRM/customer identities.

### Locked plan

See [Sprint 9 Plan — Bookings and Calendars](sprint-9-plan.md).

### Current step

S9-T11 — Sprint 9 regression and closure.

PR #131 passed both workflows and merged at `e1f31456b8fce3cba5d10704bf485cdb98e92a6b`. See [Sprint 9 closure record](../09-release/sprint-9-closure.md).


## Sprint 10 — Scheduling product experience

Active task: S10-T02 — owner/admin scheduling configuration. See [Sprint 10 plan](sprint-10-plan.md).

Sprint 10 progress: S10-T03 availability/blackout management implemented on a feature branch, subject to CI and review. Continue S10-T04 public booking screens after regression validation.
