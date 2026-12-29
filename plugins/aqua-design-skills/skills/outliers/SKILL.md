---
name: outliers
description: Rank a single matched channel/platform/format cohort of authorized exported post metrics by median view multiple, then analyze the strongest topics and hooks.
---

# Outliers — offline hub adaptation

Adapted from Chris James's MIT-licensed Claude Outliers. Use existing authorized APIs, permitted public search, or user-provided exports. Do not scrape signed-in sessions or download competitor media. Supply one already-filtered cohort per file (same creator, platform, format, language and comparable age), with at least five measured positive view counts. Keep exact zero distinct from missing; this upstream calculator skips zero counts, so report their number separately and disclose that limitation. The threshold is a heuristic, not proof of virality or cause.

Run only the local JSON mode:
```bash
python3 scripts/outliers.py entries.json --threshold 3 --out research
```

Input is an array of objects with url, title and measured views. Preserve URLs, source dates and why entries were excluded. Do not use its URL/network mode. Study patterns in the authorized evidence, not the creator's exact expression; suggest original topics and visual hooks. No downloading, publishing, scheduling or account access is implied.
