---
name: instagram-brands
description: Brand profiles for the Instagram Agent plugin (ig-reel, ig-caption, ig-human, ig-audit, ig-plan and the other ig-* skills). Use BEFORE any ig-* skill when working for Aquakart or another managed Instagram account, when switching or adding an Instagram account, or when running ig-* tools on Telugu text.
---
# Instagram brand profiles

The ig-* skills come from the `instagram-agent` plugin (`/instagram-agent:ig-reel`) or are installed beside this one (`/ig-reel`). They read `~/.claude/instagram/{voice,swipe,log,plan}.md`.
Those four paths are symlinks to the active brand in `~/.claude/instagram/brands/<brand>/`. Never edit the ig-* files: updates replace them.
Profiles stay on the machine and are not part of any repository.

```bash
B=~/.claude/skills/instagram-brands/scripts   # the scripts folder of this skill
python3 $B/igbrand.py list            # brands, * = active
python3 $B/igbrand.py use aquakart    # switch the active brand
python3 $B/igbrand.py new <brand>     # new blank profile for another account
python3 $B/igbrand.py check           # links intact, profile complete
```

## Every time
1. Work out which account this is for, run `list`, and `use` the right one if needed. The active brand is shared by all sessions on this machine.
2. Read that brand's `voice.md` in full, even for ig-* skills that do not mention it. **It overrides the ig-* defaults** (cadence, length, CTA, branding, faceless).
3. Run the ig-* skill. For any text containing Telugu, use the Telugu tools below in place of the plugin's.
4. Stop at a draft. Publishing follows the brand's approval route in `voice.md`, never a direct publish.

## Telugu text
The plugin's scripts read Latin letters only. On Telugu, `beats.py` reports 0.0 s, `hookscore.py` scores near zero, and
`humanize.py` deletes the zero-width non-joiners that words like వాటర్‌లో need. `detect.py` scores mean nothing on Telugu: do not quote them.

| instead of | run |
| --- | --- |
| `beats.py` | `telugu.py beats script.txt --target 30 --scenes 6` (one line per beat) |
| `hookscore.py` | `telugu.py hooks hooks.tsv` (`Telugu<TAB>faithful English gloss` per line) |
| `humanize.py` | `telugu.py clean draft.txt -o clean.txt` |

- `beats` is calibrated on 8 clips of the approved AI Awaaz voices. It is an estimate; the generated audio is the truth.
- `hooks` scores the English gloss as a proxy and times the Telugu. Say "gloss score" when reporting it.
- `caption.py` works on Telugu, but counts only Latin-letter hashtags and capitals, so judge HOOK IS CONCRETE yourself.
- Pure English text: use the plugin's own tools.
