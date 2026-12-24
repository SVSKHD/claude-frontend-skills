# Instagram skills

`skills/instagram/` holds the 13 `ig-*` skills from [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) (MIT, unmodified) and `instagram-brands`, written for this hub.
They write drafts only. The bundled Python uses the standard library and makes no network calls.

## Install

```bash
bash scripts/install.sh --category instagram
bash scripts/verify.sh --category instagram
```

**Use one source for the `ig-*` skills.** They also ship as the upstream `instagram-agent` plugin. If that plugin is installed for your user,
`install.sh` skips the `ig-*` folders, even with `--force`, and `verify.sh` checks the plugin's copies. `instagram-brands` works with either.
The `aqua-design-skills` plugin also contains them, so do not install it together with `instagram-agent`.

## Accounts

`instagram-brands` keeps one profile per account in `~/.claude/instagram/brands/<brand>/` and links the active one to the paths the `ig-*` skills read.

```bash
B=~/.claude/skills/instagram-brands/scripts
python3 $B/igbrand.py new my-brand     # then fill in voice.md
python3 $B/igbrand.py use my-brand
```

Profiles are private working files. They are not stored in this public repository, so back them up separately.

## Telugu

The upstream scripts read Latin letters only, and `humanize.py` deletes the zero-width non-joiners Telugu spelling needs.
Use `telugu.py beats | hooks | clean` from `instagram-brands` for Telugu text.

## Test

```bash
python3 skills/instagram/instagram-brands/scripts/test_instagram_brands.py
```
