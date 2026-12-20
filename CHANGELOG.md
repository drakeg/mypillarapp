# Changelog

All notable changes to the product and its engineering system are recorded here.

The format follows Keep a Changelog principles. Formal releases will use Semantic Versioning.

## Unreleased

### Added


- Sprint 10 scheduling configuration UI for weekly resource availability and calendar-local blackout creation, backed by existing tenant-safe scheduling services.


- Tenant owner/admin self-service branding settings with persisted identity, logo/favicon, accessible primary button contrast, tagline and support email, tenant-specific account email subjects, and host-scoped registration.

- Owner/admin scheduling configuration forms for calendar creation and updates, service creation and non-staff resources, with session-bound CSRF validation.

- Staff scheduling workspace with calendar/date filtering, tenant authorization and calendar-local time presentation.

- Dedicated `make test-sprint9` regression target and CI gate for scheduling, booking, reminders and calendar exports.

- Privacy-safe Sprint 9 ICS export and provider-neutral calendar integration boundary with tenant-scoped authorization, UTC event data, bounded opaque external references, and no OAuth/provider credential persistence.
- Sprint 9 appointment confirmation/reminder ledger with deterministic UTC timing, authenticated Portal queue/preference integration, explicit guest-email adapter handoff, lifecycle cancellation/reschedule reconciliation, and no provider credentials in scheduling persistence.
- Least-privilege Sprint 9 scheduling administration facade with viewer read-only access, staff appointment management, owner/admin calendar/service/resource/availability configuration, tenant isolation, and actor-aware appointment audit history.
- Authenticated Sprint 9 customer scheduling self-service with explicit guest-booking claim by verified tenant identity, ownership-scoped listing/cancellation, public-policy-aware rescheduling, alternate-resource race fallback, and append-only customer audit history.
- Authoritative Sprint 9 public booking creation with revalidated published availability, serialized conflict-safe slot claims, multi-resource race fallback, opaque non-auth booking references, bounded guest contact snapshots, and no automatic identity linking from public email.
- Privacy-safe Sprint 9 public booking availability for published site/calendar/services, enforcing notice/horizon, weekly timezone windows, blackouts, and blocking appointments while exposing only slot times and aggregate resource capacity.
- Conflict-safe Sprint 9 appointment lifecycle with UTC service/conflict intervals, duration/buffer snapshots, immediate-write overlap protection, same-tenant customer/contact links, deterministic terminal states, and append-only transitions.
- Sprint 9 schedulable staff/room/equipment resources with same-tenant staff membership binding, non-overlapping weekly availability, UTC blackout periods, archive lifecycle, and same-calendar service/resource eligibility.
- Tenant-owned Sprint 9 scheduling calendars and bookable service types with same-tenant Site Builder linkage, IANA timezone/horizon/notice settings, bounded duration/buffers, publication lifecycle, and cross-tenant isolation.
- Sprint 9 Bookings and Calendars plan plus tenant-safe scheduling authorization/time boundary with UTC epoch persistence rules, IANA timezone validation, DST-gap rejection, and same-tenant Site Builder/CRM/customer reference guards.
- Final Sprint 8 repository/CI closure at `0751ac4c5cd3049473bada3c620052dbdad9ec88`, with full regression, focused Sprint 2–8 gates, Docker/runtime checks, badge validation, and Terraform validation green.
- Focused `make test-sprint8` regression gate in GitHub Actions plus Sprint 8 Billing and Commercialization closure/rollback evidence.
- Sprint 8 billing operations/recovery controls with provider-write maintenance mode, tenant-safe operational summaries, signed retry of previously rejected Stripe events with immutable identity checks, and documented past-due/cancellation recovery procedures.
- Owner/admin-only Sprint 8 billing administration facade providing tenant-scoped plan assignment, provider-price configuration, checkout initiation, subscription visibility, recent invoice history, and provider-customer visibility through existing safe billing boundaries.
- Server-side Sprint 8 commercialization enforcement for assigned-plan site quotas and AI feature/rolling-unit limits, while preserving explicit unlimited billing-layer policy for unassigned/internal tenants and retaining stricter tenant AI controls.
- Tenant-safe Sprint 8 invoice/payment-history metadata with authenticated Stripe invoice reconciliation, validated HTTPS invoice/PDF references, bounded owner/admin reads, cross-tenant/customer mismatch rejection, and stale-event protection without storing payment credentials.
- Authenticated/idempotent Sprint 8 Stripe webhook reconciliation with timestamped HMAC verification, checkout-to-subscription activation only after verified ownership, cross-tenant mismatch rejection, provider-event audit records, and stale/out-of-order replay protection.
- Tenant-safe Sprint 8 Stripe customer and checkout onboarding with provider price mappings, customer reuse, exact allow-listed HTTPS return URLs, pending checkout-session persistence, and no entitlement activation before verified provider reconciliation.
- Provider-neutral Sprint 8 billing interface and Stripe adapter with environment-only secrets, HTTPS configuration validation, injected CI transport, raw payment/card/bank field rejection, bounded provider references, and controlled network/provider failures.
- Standardized README badge block generated from verified repository evidence, centralized badge-maintenance guidance, and CI drift validation aligned with `drakeg/madmallard-repository-standards`.
- Application-owned Sprint 8 subscription lifecycle with same-tenant plan references, deterministic trialing/active/past-due/suspended/canceled transitions, append-only transition history, terminal cancellation, and opaque optional provider references.
- Tenant-owned Sprint 8 plans with explicit same-tenant assignment, deterministic boolean/quota entitlements, owner/admin administration, fail-closed unknown features, bounded quotas, and an explicit provider-independent internal-tenant compatibility policy.
- Sprint 8 billing tenant boundary with explicit active-membership ownership, owner/admin billing administration scope, prohibited payment-credential classification, opaque bounded provider references, and fail-closed legacy quote/storefront/service-price migration rules that cannot authorize charges or entitlements.
- Final Sprint 7 repository/CI closure at `ddddd495795d3c3b9de84191acb2cf9aa48167e8` and locked Sprint 8 Billing and Commercialization plan covering tenant-safe plans, subscriptions, Stripe integration, webhooks, invoices, entitlements/quotas, licensing, onboarding, and billing operations.
- Focused `make test-sprint7` regression gate in GitHub Actions plus Sprint 7 AI Assistance repository/CI closure and rollback evidence.
- AI operational safeguards with auditable rejected-before-call/quota-limit statuses, safe usage-ledger schema migration, an AI-only environment kill switch, content-free owner/admin task/model/status diagnostics, and production verification/rollback guidance.
- Centralized AI capability authorization and administration with explicit viewer read-only status, owner/admin settings and usage controls, staff-only approved assistance, archived-site and inactive-identity fail-closed checks, and feature integration across drafting, summaries, replies, and knowledge search.
- Tenant-safe AI knowledge search with deterministic lexical retrieval across allow-listed tenant records, optional provider answers constrained to retrieved sources, source-reference traceability, site/tenant namespace isolation, and no arbitrary external crawling.
- Human-reviewed AI customer reply suggestions for authorized staff, with internal-message exclusion, validated same-customer Portal project context, untrusted-output classification, and a strict no-auto-send/no-conversation-mutation boundary.
- Authorized AI record summarization with bounded tenant-safe context, source-reference traceability, preserved internal/customer conversation visibility labels, cross-customer aggregation rejection, and non-authoritative non-persisted output.
- Human-reviewed AI drafting assistance over explicitly selected authorized tenant context, with bounded prompt construction, untrusted-output classification, source-reference traceability, and no auto-save/send/publish or canonical record mutation.
- Provider-neutral AI execution facade with explicit timeout/error handling, fail-before-call tenant usage admission, 24-hour rolling usage accounting, append-only tenant-scoped provider/model/unit/status metadata, and no prompt/response/provider-secret persistence.
- Tenant-owned AI enablement and bounded provider-neutral request/rolling usage controls with owner/admin-only configuration, staff/viewer configuration denial, fail-closed inactive/cross-tenant enforcement, and no billing semantics.
- Sprint 7 AI request/data boundary with active tenant-membership authorization, optional site locking, allow-listed context classes, blocked secret/storage/internal context classes, pre-prompt record ownership validation, untrusted-output classification, and documented prompt-injection/data-exfiltration threats without provider integration.
- Final Sprint 6 repository/CI closure at `ae3c1ba9f0a6e4959c69f617fec0d4ef3f368a35` and locked Sprint 7 AI Assistance plan covering tenant-safe drafting, summarization, suggested replies, knowledge search, provider-neutral execution, usage controls, auditability, and human-review safeguards.
- Focused `make test-sprint6` regression gate in GitHub Actions plus Sprint 6 repository/CI closure and rollback evidence.
- Explicit idempotent, non-destructive Mad Mallards Adventures compatibility migration that stages safe legacy branding/navigation/page/media references as draft creator records, preserves owner edits through persistent mappings, reports unsafe/unmatched inputs, and performs no live cutover.
- Hostname-aware public `/creator` and `/store` rendering for published Site Builder sites with escaped published-only creator content, visible affiliate disclosures, safe storefront/download links, storage-key non-disclosure, and protected Solutions compatibility fallback.
- Creator authorization and administration facade with active-user/organization/membership/site checks, least-privilege owner/admin/staff/viewer capabilities, explicit cross-tenant membership support, platform-admin separation, and authorized creator-content operations.
- Append-only first-party creator analytics events with enumerated event/target types, same-site creator record validation, bounded inert metadata, tenant/site-scoped bounded reads, and no user/email/ad-tech cross-site identity fields.
- Site-scoped storefront product catalog foundations with explicit product types, optional integer-cent/ISO-currency price metadata, same-site digital-download linkage, safe external-product URLs, deterministic ordering, archival immutability, and no transactional/payment state.
- Site-scoped digital-download catalog metadata with safe HTTPS or opaque storage-key sources, explicit public/customer/internal visibility, publication lifecycle, archival immutability, and no inferred payment or entitlement behavior.
- Site-scoped creator content collections with unique per-site slugs, ordered safe internal/HTTPS content items, deterministic ordering, publication lifecycle, archival immutability, and cross-tenant/site isolation.
- Site-scoped affiliate-link records with credential-free HTTPS destinations, required bounded disclosures, inert network/program/tracking metadata, deterministic ordering, archival immutability, and cross-tenant/site isolation.
- Site-scoped creator profiles and ordered creator link-page records with strict credential-free HTTPS/root-relative target validation, deterministic ordering, publication lifecycle, archival immutability, and cross-tenant/site isolation.
- Sprint 6 creator tenant/site boundary with active-membership authoring, published-domain public scope, and read-only legacy Site Builder URL/ownership audit for safe creator migration.
- Final Sprint 5 repository/CI closure at `474fa941cca5f092d748479aeeef8e90bafdbc4c` and locked Sprint 6 Creator and Commerce Tools plan covering creator profiles, link pages, affiliate links, content collections, digital-download metadata, storefront foundations, and creator analytics without payment processing.
- Focused `make test-sprint5` regression gate in GitHub Actions plus formal Sprint 5 Customer Portal repository/CI closure evidence and rollback documentation.
- Audit-gated, non-destructive Customer Portal history compatibility migration that safely links existing tenant conversations to uniquely matched active customers without rewriting legacy history or owner-edited portal associations.
- Authenticated Customer Portal dashboard and detail surfaces for customer-owned projects, customer-visible tickets/files, notifications, unified history, and portal-scoped messaging/replies without replacing protected legacy customer routes.
- Customer Portal authorization with revalidated customer ownership/visibility checks, active-membership staff permissions, least-privilege owner/admin/staff/viewer roles, and an authorization-enforcing staff operations facade.
- Unified read-only customer service history aggregating projects, customer-visible tickets/files, conversations, and notification delivery history with bounded deterministic ordering and tenant/customer isolation.
- Non-destructive portal conversation linkage to same-customer projects/tickets, customer-safe message reads, active-membership reply enforcement, and internal-message visibility protection.
- Tenant-scoped customer notification preferences and append-oriented delivery history with explicit channel/type validation, opt-out enforcement, and cross-tenant isolation.
- Tenant-owned portal file metadata with same-customer project/ticket linkage, explicit customer/internal visibility, safe HTTPS/storage-key references, and filesystem-path traversal protection.
- Tenant-owned customer tickets/work requests with same-customer project linkage, explicit status/priority, customer-vs-internal visibility, archival, and cross-tenant isolation.
- Tenant-owned customer service projects with active-customer membership checks, explicit lifecycle/dates, same-tenant CRM relationships, archival, and cross-tenant isolation.
- Sprint 5 portal customer-scope boundary and read-only legacy-history audit that fail closed across tenant/customer identities without changing existing dashboard or conversation behavior.
- Final Sprint 4 repository/CI closure at `9f18418dcde6dcb4b1f6c40e1d071baeed6515c3` and locked Sprint 5 Customer Portal plan covering projects, tickets, file references, notifications, richer messaging, and unified customer history.
- Focused `make test-sprint4` regression gate in GitHub Actions plus formal Sprint 4 repository/CI closure evidence and rollback documentation.
- Audit-gated, non-destructive legacy CRM migration with persistent legacy-to-canonical mappings, idempotent reruns, relationship preservation, and legacy lead compatibility notes.
- Membership-based CRM authorization and administration facade with read-only viewers, staff record management, owner/admin administration, inactive-tenant denial, and platform-admin separation.
- Tenant-owned CRM quote/estimate foundations with same-tenant CRM relationships, ordered line items, integer-cent totals, validation, and non-billing lifecycle.
- Non-destructive tenant-safe links from existing conversations/project requests to canonical CRM companies, contacts, and opportunities.
- Append-only tenant-scoped CRM notes/activity timeline with safe entity links, filtered newest-first reads, and cross-tenant protection.
- Tenant-owned CRM tasks with due dates, status/priority lifecycle, consistent company/contact/opportunity relationships, scoped filtering, and archival.
- Tenant-owned CRM opportunities with same-tenant company/contact links, validated pipeline stages, integer-cent values, close dates, ordering, and archival.
- Tenant-owned canonical CRM contacts with normalized email/phone fields, same-tenant company relationships, scoped search, archival, and cross-tenant isolation.
- Tenant-owned canonical CRM companies with validated lifecycle, URL validation, organization-scoped search, archival, and cross-tenant isolation.
- Canonical CRM tenant-ownership helpers and read-only legacy relationship audit with Sprint 4 isolation regression tests.
- Formal Sprint 3 repository/CI closure at merge commit `79549d38741a167198146c601c0fdb32b039dbdb` and locked Sprint 4 tenant-safe CRM plan.
- Explicit CI gating for the focused Sprint 3 Site Builder regression suite and formal Sprint 3 closure evidence.
- Explicit idempotent Solutions content migration that stages draft Site Builder records without changing the existing live homepage, intake, chat, or account flows.
- Hostname-aware public Site Builder rendering for published sites with escaped content, published-only resources, and protected Solutions compatibility fallback.
- Membership-based Site Builder authorization with owner/admin full administration, staff content administration, viewer denial, and strict tenant isolation.
- Site-scoped media references with safe source validation, lifecycle controls, and cross-site/cross-tenant isolation.
- Docker Compose host binding and published port configuration through a documented `.env.example`.
- Site-owned services and validated public-form definitions with publication lifecycle and cross-site/cross-tenant isolation.
- Site-scoped page/content records with validated slugs, publication lifecycle, ordering, archival, and cross-site/cross-tenant isolation.
- Ordered site-scoped navigation with visibility controls, safe internal/external targets, archive protection, and cross-tenant/site isolation.
- Site-scoped branding and validated theme presets with inheritance from existing tenant branding and cross-site/cross-tenant isolation.
- Domain-to-site association for Site Builder hosts, including migration of existing domains to each tenant’s main site and cross-tenant assignment protection.
- Sprint 3 Site Builder plan and tenant-owned site persistence foundation with organization-scoped isolation and archival tests.
- Formal Sprint 2 closure record with exact CI evidence, rollback baseline, deployment-status limitations, and Sprint 3 handoff.
- Explicit reusable coding and Sprint governance standards for implementation scope, testing, CI evidence, documentation, and closure.
- GitHub Actions regression gating for both the complete application suite and focused Sprint 2 suite.
- Sprint 2 multi-tenant regression evidence plan and focused `make test-sprint2` verification target.
- Explicit platform super-admin session scope and route guards for tenant lifecycle, managed-site, and platform-settings administration.
- Tenant login and request-context authorization now require active organization memberships and project the effective tenant role from the membership.
- Membership-based tenant authorization foundation with explicit roles, organization memberships, legacy-role migration, cross-tenant membership assignment, and revocation support.
- Tenant administration dashboard with tenant status, domain, branding, user, conversation, and project-request summaries.

- Reversible tenant suspension and archival controls that disable domains and revoke active authentication state while preserving tenant data.
- Atomic tenant onboarding for organization, primary domain, owner account, branding, and verification email creation.
- Tenant-scoped branding configuration with validated names, colors, logos, taglines, and support email.

- Tenant organization creation, metadata updates, active/inactive lifecycle controls, and conflict-safe primary-domain management.
- Customer account email uniqueness and login resolution are now scoped to the active tenant.
- Tenant-specific verification and password-reset links with tenant-scoped reset lookup.

- Customer dashboard, request history, and conversation detail are isolated by the authenticated tenant.
- Public project requests, chats, and visitor replies now persist within the resolved tenant.
- Tenant ownership for conversations with existing records migrated to the Solutions tenant.
- Tenant-scoped conversation lookup, customer history, message writes, and status updates.
- HTTP request handling now enforces active tenant hosts and tenant-scoped customer sessions.
- Tenant-aware request context using `Host` and `X-Forwarded-Host` resolution.
- Customer-session isolation that rejects authentication from a different tenant.
- Request-context regression coverage for proxy hosts, unknown domains, and cross-tenant sessions.
- Sprint 2 tenant persistence for domains and tenant-specific settings.
- Host normalization and active-tenant resolution without cross-tenant fallback.
- Tenant isolation regression coverage for domains and settings.
- Sprint 1 automated regression suite for customer authentication, profile management, session invalidation, dashboard counts, and conversation authorization.
- One-command regression test runner through `make test`.

- Authenticated customer conversation and service-request history pages.
- Customer-owned conversation detail pages with chronological message history.
- Customer conversation authorization by signed-in account email.
- Dashboard links to complete request and conversation history.

- Sprint 1 customer dashboard activity counts and recent activity.
- Customer profile editing.
- Authenticated customer password changes.
- Customer-session invalidation after password changes.

- Complete SDLC documentation baseline.
- Product vision, PRD, roadmap, epics, stories, and sprint plan.
- Architecture, AWS, API, testing, operations, CI/CD, and release documentation.
- Architecture Decision Record set.
- Development workflow and repository governance rules.

### Fixed

- Container runtime now gives the non-root `app` user a real writable home directory, preventing Gunicorn control-socket permission errors against `/nonexistent`.
- Removed the remaining request-handler uses of legacy tenant session resolution so conversation detail and profile refresh stay bound to the resolved tenant membership.
- Closed every tenant-auth SQLite connection when its context exits.

### Current implementation baseline

- Public Mad Mallard Solutions site.
- Contact and service-request intake.
- Async customer conversations and response feedback.
- Customer authentication foundation and dashboard.
- Bootstrap admin dashboard and inbox.
- Terraform-managed AWS deployment.
- S3 remote state, SES, Caddy, Docker, and SSM-backed admin secrets.
