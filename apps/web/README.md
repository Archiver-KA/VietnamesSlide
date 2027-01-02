# Easy Viet web · B0–B11

See [product readiness](../../docs/product-readiness.md) for cross-platform release blockers and B12–B13 evidence. The checks below cover the local web scope.

The Next shell mounts the shared UI at `/`. Session, access, lesson state,
reviews, saved items and statistics come from the server. Only the appearance
preference and a sign-out signal use local storage. The isolated UI fixture
and Google simulator are test tools.

## Staging preparation

Use the five server-only names in `.env.example` with the host's secret
manager. Register the exact HTTPS origin and its `/api/auth/callback/google`
redirect URI on the Google web client. Run these commands from the repository
root with configuration already injected.

```sh
node --test apps/web/tests/staging.mjs
node apps/web/scripts/check-staging.mjs
```

The second command checks the origin, selected Easy-Viet database, schema,
SSL mode, secret format and simulator exclusions without network access.
It cannot verify credentials or access. No staging host is configured yet.
Do not run migration, fixture or simulator commands against the hosted project.

## Local setup

Use Node 24.22.3 and pnpm 11.25.0. Supply environment variables to the
server process only. Never prefix these values with NEXT_PUBLIC or commit them.

| Key | Local value |
|---|---|
| DATABASE_URL | Disposable PostgreSQL database on 127.0.0.1 named ev_b02_test with ?schema=easy_viet |
| BETTER_AUTH_URL | Web origin without trailing slash, e.g. http://127.0.0.1:3127 |
| BETTER_AUTH_SECRET | Random secret of at least 32 bytes, stable for the lifetime of the sessions |
| GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET | Google web application credentials. Register the origin followed by /api/auth/callback/google as the exact redirect URI. |
| CREEM_TEST_WEBHOOK_SECRET | Generate once with openssl rand -hex 32 and share only between the local server and test process. |
| CREEM_TEST_SIX and CREEM_TEST_UNLIMITED | prod_six and prod_unlimited respectively. These are simulator IDs. |

Real Google approval is external to the automated test. The provider returns
to the configured origin after authentication. The server fixes the success, onboarding and error destinations.
Use a fresh local test database for the following checks. Never run this
sequence on the Supabase project. See packages/db/README.md for its baseline.

```sh
pnpm install --frozen-lockfile --ignore-scripts
node packages/db/project-schema.mjs --check
pnpm --filter @easy-viet/db exec prisma generate
pnpm --filter @easy-viet/db exec prisma migrate deploy
pnpm --filter @easy-viet/web typecheck
pnpm --filter @easy-viet/web build
```

For the smoke run, export BETTER_AUTH_URL as http://127.0.0.1:3127, generate
a throwaway secret and set both Google variables to the literal smoke in
both local processes. Start the built server in one terminal and run the
suite in a second terminal with the same environment.

```sh
pnpm --filter @easy-viet/web exec next start --hostname 127.0.0.1 -p 3127
# Second terminal
pnpm --filter @easy-viet/web exec node --test tests/smoke.mjs
```

The suite writes two lessons, test copies, a vocabulary fixture and synthetic accounts in the disposable
database. Discard that database afterwards. Only the test process imports the
Better Auth test helpers. The HTTP checks use signed session cookies and
exercise the built server, Google redirect initiation, token revocation,
denials, two full attempts and transport replay. For browser coverage, use a fresh local test database and replace the start
and test commands above with the following. Set EV_UI_TOOLS to the external
fixture tool directory in packages/ui/README.md and CHROMIUM to an absolute
executable path. Run both processes from apps/web.

```sh
node --import ./tests/google-provider.mjs node_modules/next/dist/bin/next start --hostname 127.0.0.1 -p 3127
# Second terminal
EV_BROWSER_SMOKE=1 EV_LAYOUT_MATRIX=1 node --test tests/smoke.mjs
```

Chromium substitutes the consent redirect. The local test preload verifies
the proof key and serves synthetic Google tokens and signing keys. Better Auth
processes the callback and persists the session. The optional layout matrix
checks document width at eight viewport sizes in two themes on the first
visit to each state. It does not compare pixels or emulate native runtimes.

## HTTP contract

For the user routes use same-origin requests with cookies. Mutations require Origin and
application/json. Use compact JSON, exact fields and no duplicate keys.
The caller never supplies user identity, mastery, points or a grant.

| Request | Body or response |
|---|---|
| POST /api/auth/sign-in/social | Send {"provider":"google"} and follow the returned authorization URL. |
| GET /api/auth/callback/google | Provider callback handled by Better Auth. |
| POST /api/auth/sign-out | Empty JSON object. |
| GET /api/v1/profile | id, name, image and learning preferences of the current session. |
| PATCH /api/v1/profile | nativeLang EN/JA/KO/ZH and targetDialect NORTHERN. A stored preference does not indicate translation availability. |
| GET /api/v1/catalog | Published v1.0 nodes of published arcs, version digest and the current learner's summary. |
| POST /api/v1/attempts | nodeId, version and number. Use completed attempts + 1 to start or resume. Reuse a completed number to read its result. |
| POST /api/v1/answers | Same identity plus attemptId, revision, slideId and optionId. Use null for neutral steps without choices, including the optional S06 draft. Never send draft text. |
| GET /api/v1/dashboard?month=2026-01&timeZone=Asia%2FHo_Chi_Minh | Calendar days in the requested month, saved nodes, progress, due count and in-app reminders. |
| POST /api/v1/saved | nodeId and saved boolean. Repeating the desired state is safe. |
| GET /api/v1/reviews | due count and next due card, or null. |
| POST /api/v1/reviews | cardId, revision, rating (again or good). Same revision and verdict returns the original due date. |
| GET /api/v1/membership | Effective plan, validity, purchased arcs, usage, cycle end and remaining limited opens. |
| POST /api/v1/membership | plan SIX or UNLIMITED with arcId null, or ARC with a published arcId. Creates or returns a pending test reference. |

After submission read the same attempt again for the next step or result.
A wrong choice advances revision only. Retrying the same delivery returns
the stored verdict. A new answer uses the returned revision. An expired or
revoked session produces 401. Denied origin, missing parent mastery or PRO
produces 403. Unpublished content produces 404. A conflict or changed version
produces 409. Refresh the canonical state before any new action. No automatic
mutation retry. A version change during a run requires reconciliation before
the learner can continue. Live release switching is outside this batch.

The API expects an approved, immutable publication. Tests alone project
a Vietnamese text/choice subset into ev.web.v1. Publication of authoring
drafts, audio, full localization and interactive scene rendering are separate.

## Local Creem simulation

Only the signed simulator uses POST /api/creem/webhook. The handler reads
up to 8192 bytes and verifies creem-signature against the original bytes
using HMAC-SHA256 before parsing. Fixtures use compact JSON and mode local.
See tests/billing.mjs for the exact fixture subset. The simulator requires
a loopback origin, a loopback ev_b02_test database and a test-only secret.
Never connect a payment provider to this route.

A verified subscription.paid or paid arc checkout.completed can grant access.
subscription.canceled, subscription.past_due and subscription.expired disable
that subscription. A full refund.created revokes its matching transaction.
Duplicates return DUPLICATE. Older events return STALE. Ambiguous ownership,
overlap and unmatched reversals return RECONCILE. An event ID with a changed
digest returns 409 after recording the conflicting digest. The private event
log stores identifiers and digests, never payloads or credentials. Inspect
the original fixture when reconciling. No automatic reassignment or replay.

## Delivery checklist · 2026-12-29

- [x] B3 bookmarks, progress, calendar with IANA time zones and derived reminders.
- [x] B3 card creation on completed nodes, due queue and serialized FSRS reviews.
- [x] B4 simulated checkout, signature verification, receipt deduplication, ownership, entitlement, quota and arc bypass.
- [x] B4 verification of mastery and current access on both open and submission.
- [x] The dashboard derives xpTotal, streakDays, studyMinutes, monthXp,
  monthStudyMinutes and daily xp/studyMinutes per spec 10. Minutes are
  estimated from accepted events up to 120 seconds apart. Time in the
  background cannot be distinguished within a short interval.
- [ ] Production vocabulary, IPA and audio publication. The publish-ready check rejects all 4,591 entries. Tests use isolated data.
- [ ] Live checkout, provider validation, operational reconciliation and native billing. No real payments or provider requests.
- [x] B5 web integration with the shared UI, including empty, locked and quota states.
- [x] B6 hosted private migrations and access checks. See packages/db/README.md.
- [x] B7 staging configuration check and isolated Google sign-in, cancel, logout and returning user.
- [x] B8 lesson, reload, retry, latest versus best result and vocabulary review.
- [ ] Staging deployment, real Google consent and callback, hosted application writes and native device tests.

## P0 · B9–B11 local checks

Each authenticated v1 GET uses a repeatable-read snapshot for that response.
Concurrent requests may still observe different commits. Bookmark creation
holds shared locks on the published node and arc through commit. Deletion
remains available to the owner if the content is withdrawn.

The isolated smoke run above now races conflicting submissions, finalization
and the first PRO open. It checks expired access and replay after withdrawal.
The browser goes offline before a write, then drops a response after a scored
mistake commits. After reconnecting, a fresh read must restore the same step
and preserve exactly one penalty. No writes are queued or retried automatically.

Run the additional offline checks from the repository root with the same
external browser tool directory and Chromium as above.

```sh
node tests/ui/exercise.mjs
node tests/ui/smoke.mjs
node --test tools/curriculum/27_review_queue.test.mjs tools/curriculum/30_consistency.test.mjs apps/web/tests/staging.mjs
node tools/workspace/check-content.mjs
node tools/curriculum/34_audit_mcq_distractors.mjs --markdown
```

The complete authoring checks cover all releases. Only v1.0 exercises are
projected by the existing web tests. Full media, audio, native device tests
and linguistic approval remain outside this verification.
