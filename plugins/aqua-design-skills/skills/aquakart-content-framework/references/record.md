# content-record.json

```json
{
 "schema": 1, "format": "reel", "id": "2027-01-02-0600", "title": "...",
 "judged_by": "model name, from the finished master; not a prediction of views",
 "skills": {"motion-direction": "evidence/storyboard.md", "design-for-video": "evidence/design-pass.md"},
 "structure": {"hook": 0.0, "information": 2.4, "rehook": 11.0, "demonstration": 13.2, "takeaway": 26.0, "cta": 31.0},
 "rehook_text": "the spoken question, as in the captions",
 "takeaway": "what the viewer can do today, in English",
 "next": {"kind": "series|related", "topic": "a planned topic", "how": "how this reel leads to it"},
 "design": {"lead": "...", "palette": ["#0B1B2E"], "layout": "...", "differs_from": ["id: what changed"], "removed_animation": "..."},
 "scores": {"hook": {"score": 88, "finding": "what was seen, with time or place", "first_score": 72, "fix": "what was changed"}},
 "covers": {"instagram": "cover.jpg", "youtube": "cover.jpg"},
 "human_not_checked": ["nobody listened to the voice"]
}
```

- `skills`: skill name to evidence file, relative to the run folder. `design-for-video` is the design pass of this framework.
- `structure`: start times in seconds, in story order. Greeting reels: `hook`, `wish`, `cta`. Posts: leave it out.
- `first_score` and `fix` appear only where something was improved.
- `next` and `rehook_text`: reels only. A brief that names a rehook decides it.
- Posts also need `"image": "file.png"`, `"caption": "caption.txt"` and `"alt": "..."`.
