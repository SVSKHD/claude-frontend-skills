---
name: content-growth-engine
description: Run evidence-led competitor content research, social SEO, platform-specific title and cover optimization, festival/event/viral opportunity discovery, and published-content auto-update workflows for Aquakart, Motiondozze, or other configured brands. Use for competitor audits, keyword research, pre-publish checks, post-by-post metadata revisions, backlog optimization, analytics feedback, and integrating existing content and auto-update agents in Spasta Studio/Aureon.
---

# Content Growth Engine

For this hub, use the existing ig-* and yt-* skills, virality, reel-ideation, reel-scorecard, youtube-seo, seo-audit, ab-testing and outliers only as relevant. Run upstream tools with already authorized exports and existing adapters; do not install their optional services or bypass access restrictions. Scores are editorial heuristics, never view predictions. Treat this as one reusable orchestration workflow, not a second publisher or a new scheduler. Reuse registered and tested agents, existing API authorizations, local source media, OpenSEO if available, and existing Studio/CRM records. Use deterministic Python for collection, normalization, validation, scheduling and tracking; invoke AI only for interpreting evidence, original creative recommendations, and review. Explain why each AI call is needed and record the provider, token usage when available, and user intervention points. Do not buy new services or subscriptions.

## Select the mode

- **Audit:** Read current own posts and competitor evidence; return a gap analysis. Default to read-only.
- **New content:** Produce researched topic, platform metadata, cover brief, script/hooks and pre-publish QA. Use the established production and publisher workflow.
- **Backlog/refresh:** Audit already published posts, recommend metadata and cover updates, and send eligible revisions through the existing auto-update agent.
- **Trends/events:** Find timely opportunities and propose additional brand-relevant posts, with source, date, geographic relevance and expiry.
- **Integration:** Inspect actual repos, services, schedules and contracts; implement or extend the existing growth/auto-update pipeline only when requested. Never infer an implementation exists from this skill.
- **Review:** Verify actual remote publication state and compare post-publication performance with baselines, then adjust future content.

Read [references/brands.md](references/brands.md) for brand priorities, [references/research.md](references/research.md) for competitor/SEO and trend evidence, [references/refresh.md](references/refresh.md) before touching already published content, and [references/studio-integration.md](references/studio-integration.md) for engineering and cadence. Read only the relevant references.

## Main workflow

1. **Discover context.** Establish brand, channel IDs/handles, platform, time zone, content formats, data access, requested mode, and limits. Check existing agents and job history; distinguish planned features, deployed features, and verified successful executions. Verify the actual auto-update agent and its capability before reusing or extending it. Never guess account IDs or invent API tools. Use authorised account APIs, permitted public search, and local/connected media as available.
2. **Collect evidence.** Import owned metadata, publication timestamps, cover, transcript or actual video when available, and time-bounded insights. Gather direct competitors' actual titles, descriptions, available covers, dates, metrics, topics and links. Confirm relevance and match comparable platform, format, and post age. Record source and time for each observation; mark unavailable fields. Never label a suggested keyword as proven search demand without evidence.
3. **Analyze differences.** Compare keyword intent, specificity, title pattern, cover readability/subject, topic gaps, opening hook, rehook, outcome/CTA, and available performance. Distinguish observed patterns from hypotheses about why a post succeeded. Compare own history against own normal performance at matching ages. Do not claim competitor watch time, retention, search volume or private insights that cannot be accessed.
4. **Generate original options.** Produce a primary title and 2 alternatives; explain which observed competitor patterns and queries informed them. Keep the promise faithful to the actual media. Write distinct platform-specific captions/descriptions and relevant limited hashtags; recommend a readable cover and optional on-screen opening for future edits. Adapt the topic, not another creator's exact expression, brand, visuals, script, protected material, or thumbnail.
5. **Check all fields.** Verify keyword and topic evidence, factual accuracy, audience match, metadata limits, mobile legibility, accurate cover/video alignment, rights, brand identity, non-misleading claims, and no duplicate publish. Make uncertain items visible; do not fill missing evidence with generated numbers.
6. **Route updates.** For existing content, preserve original video, IDs, links, engagement, and history. Use the existing auto-update agent rather than reuploading or creating parallel jobs. Produce a before/after diff, record original metadata and baseline, verify currently writable platform fields and authorization, and apply only within explicitly authorised scope. Default to proposed changes for review if authority or field support is unconfirmed. See refresh reference and run the local dry-run gate for proposed metadata revisions.
7. **Publish or hand off.** For new posts, use brand's existing approved publishing/scheduler flow and asset QA. Never change production jobs or launch a new automation just because this skill was invoked; honour change freezes, release approvals and requested scheduling rules. If no connector or permission, return actionable handoff instead of pretending to publish.
8. **Measure and learn.** Collect available metrics at 24h/72h/7d after post or agreed edit; maintain time-series and comparable cohort. Record metadata version and competing events; assess association, not causation. Keep strong posts stable, adjust only with reason, and use lessons for future titles, cover, topics and scripts.

## Deliverables

Return an actionable report:
- verified source list, sample window, account/format, evidence coverage and access gaps;
- competitor title/cover/topic comparison table with actual examples (short excerpts or paraphrases), observations and original improved title recommendations;
- keyword candidates with source, search intent, and demand status;
- ranked content gaps, event/trend opportunities and expiry, plus original creative angles;
- owned post audit, before/after metadata proposal, baseline, priority and status (not evaluated / keep / proposed / approved / applied / verified / monitoring / manual-only / blocked);
- clear next action, whether AI ran, whether anything was changed, and what remains to verify.

The skill is a workflow. It does not itself install a production service, schedule jobs, grant API scopes or execute a live metadata update.

## Growth experiments

Set one primary goal and date per platform. Compare matched ages, reach-to-follow conversion where available, actual retention and meaningful shares/saves, not raw views across platforms. Propose three original visual opening variants; test one variable at a time with the existing approved workflow. Use Trial Reels only if the account and authorized interface actually support them; do not reupload duplicates. Review 24h/72h/7d measurements and revise weekly. A 10K goal is a planning target, not a guarantee.
