# Studio / Aureon integration

## Inspect first
Locate actual source repos/services for Studio, existing content agent, CRM/Aquakart SEO, Motiondozze scripts, publisher, job leases and auto-update agent. Read current contracts and logs, inventory existing platform account IDs/permissions and live state. Map gaps before proposing code. No claim that any of these capabilities is deployed without evidence. Reuse existing modes/adapters/job queues, and preserve existing operational stability, release gates and user-approved production schedule. Develop/test in isolated fixtures and separate branch as requested.

## Suggested components
- Deterministic ingestion uses existing API/SEO adapters (YouTube Data/Analytics, authorized Instagram Insights and media fields, Search Console only for website, brand-local media, public competitor data, trusted event sources). No new paid subscriptions. Cache with timestamp and respect quotas. Deduplicate by platform/account/post or normalized canonical competitor URL; store source provenance.
- Competitor/title and keyword research produces evidence-linked comparisons and opportunities; AI reasoning only once per meaningful batch when needed, not routine collection.
- Trend/event desk stores regional date, source, momentum signal, brand relevance, expiry and approval.
- Editorial QA creates distinct title/caption/cover options per platform, checks actual asset, verifies hook/rehook/information/CTA and claim accuracy. Keep content safety, brand style and rights.
- Existing auto-update agent gets revision proposals and verified authorization, not direct unsupervised AI writes; use the dry-run validator, snapshot/version concurrency checks, lock/lease and idempotency keys. Use persistent job history, retry limits and manual handoff on unsupported fields.
- Analytics ingestor takes timestamped snapshots; distinguish platform metrics, unavailable vs zero and pre/post revisions. Feed own cohort evidence into recommendations. Do not route updates based on competitor views alone.

## Minimal records
Brand / account / platform | owned post ID / media version / URL / timestamps | competitor post + evidence | topic / query / intent / source / observed at | content opportunity / expiry | current metadata | immutable proposal and revision snapshots | approval scope / actor / policy | execution outcome / API verification | time-bounded metrics | user-visible rationale & AI usage.
Never expose credentials, OAuth tokens or personal customer information in audit records or UI.

## Studio UI
Extend existing authenticated Studio design with Competitors, Keywords, Trends & Events, Content Audit, Update Queue, and Performance. Include brand/platform filters, sample window/source links, actual current vs proposed titles/covers, evidence, review reason, status, baseline and after metrics. Support review, approve/reject/edit per field, manual action, batch cap, pause auto-update, and rollback policy. Show whether AI was invoked, why, and tokens/cost when available. Show no data honestly. Never fabricate scores or represent an unimplemented UI as live.

## Suggested cadence (configurable, not a command to deploy)
- Daily competitor scan and event calendar refresh; trend discovery up to every 6 hours if permitted and useful.
- Pre-publish research/metadata validation on each new item, using fresh evidence from cache. Do not block current schedule silently when research unavailable: mark gate status and follow approved failure policy (hold for review vs continue with already-approved content).
- Weekly backlog review, small opt-in metadata batch; track each revision after 24h/72h/7d and respect cooldown.
- Existing evergreen scheduled posts remain intact; propose additional festival/trending slots on relevance. Avoid load spikes near render/publish and reserve independent queue/limits using existing scheduler, no duplicate runner. Respect any deployment freeze.

## Required acceptance tests
- Audit with no own-channel API access returns missing-data status, not invented metrics or updates.
- Two accounts with same post ID cannot cross-update; unauthorized/expired policy and account mismatch block.
- Competitor title observation links are preserved; recommendations are original and reflect existing video.
- No write on propose/dry run; manual cover when platform cannot edit; full current YouTube snippet preserved when metadata changes; concurrent edits cause stale conflict, not overwrite.
- Duplicate execution is idempotent; ambiguous API response is reconciled before retry. Strong performer kept, no deletion/repost/privacy mutation.
- Event expiry, content relevance and normal publisher schedule respected.
- Metrics use matched time windows, report unknown separately, and no claimed growth guarantees.
- Verify integration in isolated fixtures; get explicit rollout approval before deployment or modifying live schedules.
