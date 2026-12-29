#!/usr/bin/env bash
# claude-frontend-skills verifier.
#
#   ./scripts/verify.sh                # verify installed skills (~/.claude/skills)
#   ./scripts/verify.sh --dest DIR
#   ./scripts/verify.sh --hub          # verify the hub's own copies
#   ./scripts/verify.sh --json
#   ./scripts/verify.sh --category video-production
#   ./scripts/verify.sh --profile motiondozze
#   ./scripts/verify.sh --only yt-viral,yt-script
#
# Checks, per skill: SKILL.md exists; frontmatter parses and carries name +
# description; the yaml name matches the directory (or is a known alias);
# supporting files present; symlinks resolve; declared dependencies available.
set -uo pipefail
HUB="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$HOME/.claude/skills"; JSON=0; USEHUB=0; CATEGORY=""; PROFILE=""; ONLY=""
while [ $# -gt 0 ]; do
  case "$1" in
    --dest) DEST="${2:?}"; shift ;;
    --hub)  USEHUB=1 ;;
    --profile) PROFILE="${2:?--profile needs a name}"; shift ;;
    --only) ONLY="${2:?--only needs a list}"; shift ;;
    --category) CATEGORY="${2:?--category needs a name}"; shift ;;
    --json) JSON=1 ;;
    -h|--help) sed -n '2,12p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac; shift
done
SELECTION="$(python3 "$HUB/scripts/select-skills.py" --profile "$PROFILE" --only "$ONLY" --category "$CATEGORY")" || exit $?
export HUB DEST JSON USEHUB CATEGORY SELECTION
python3 - <<'PY'
import json, os, re, shutil, sys, subprocess
HUB=os.environ["HUB"]; DEST=os.environ["DEST"]
JSON_OUT=os.environ["JSON"]=="1"; USEHUB=os.environ["USEHUB"]=="1"

man=json.load(open(os.path.join(HUB,"manifest.json")))
# alias: directory name -> yaml name, when upstream differs
rows=[]; ok=0; bad=0; warn=0

def parse_fm(p):
    t=open(p,encoding="utf-8",errors="replace").read()
    m=re.match(r"^---\s*\n(.*?)\n---\s*\n", t, re.S)
    if not m: return None, "no frontmatter block"
    body=m.group(1); out={}; key=None
    for line in body.split("\n"):
        km=re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if km: key=km.group(1); out[key]=km.group(2).strip()
        elif key and line.startswith((" ","\t")): out[key]=(out[key]+" "+line.strip()).strip()
        elif line.strip()=="" : pass
        else: return None, f"unparsable frontmatter line: {line[:60]!r}"
    return out, None

# ig-* skills may come from the instagram-agent plugin instead (install.sh skips them then)
try:
    reg=json.load(open(os.path.expanduser("~/.claude/plugins/installed_plugins.json")))["plugins"]
    IG=next(v[0]["installPath"] for k,v in reg.items() if k.startswith("instagram-agent@"))
except (OSError, KeyError, IndexError, ValueError, StopIteration):
    IG=None

category=os.environ["CATEGORY"]
chosen=set(os.environ["SELECTION"].splitlines())
selected=[s for s in man["skills"] if f"{s['category']}:{s['directory']}" in chosen]
if not selected:
    sys.exit("unknown or empty category: "+category)

for s in selected:
    d = os.path.join(HUB, s["path"]) if USEHUB else os.path.join(DEST, s["directory"])
    if IG and not USEHUB and not os.path.isdir(d) and DEST==os.path.expanduser("~/.claude/skills") and s["directory"].startswith("ig-"):
        d = os.path.join(IG, "skills", s["directory"])
    r = dict(skill=s["directory"], category=s["category"], path=d,
             present=False, skill_md=False, frontmatter=False, name_match=False,
             supporting=False, symlinks="n/a", deps=[], status="MISSING", problems=[])
    if not os.path.isdir(d):
        r["problems"].append("directory not found"); rows.append(r); bad+=1; continue
    r["present"]=True
    sm=os.path.join(d,"SKILL.md")
    if not os.path.isfile(sm):
        r["problems"].append("SKILL.md missing"); r["status"]="FAIL"; rows.append(r); bad+=1; continue
    r["skill_md"]=True
    fm,err=parse_fm(sm)
    if fm is None:
        r["problems"].append(err); r["status"]="FAIL"; rows.append(r); bad+=1; continue
    if not fm.get("name") or not fm.get("description"):
        r["problems"].append("frontmatter missing name or description")
    else:
        r["frontmatter"]=True
    r["name_match"] = (fm.get("name")==s["name"])
    if not r["name_match"]:
        r["problems"].append(f"name {fm.get('name')!r} != manifest {s['name']!r}")
    # supporting files
    n=sum(len(f) for _,_,f in os.walk(d))
    r["supporting"] = n >= s["files"]
    if n < s["files"]:
        r["problems"].append(f"file count {n} < expected {s['files']}")
    # symlinks resolve
    broken=[]
    for dp,dn,fn in os.walk(d):
        for x in list(dn)+list(fn):
            p=os.path.join(dp,x)
            if os.path.islink(p) and not os.path.exists(p): broken.append(p)
    r["symlinks"] = "ok" if not broken else f"{len(broken)} broken"
    if broken: r["problems"].append(f"{len(broken)} broken symlink(s)")
    # dependencies (structured probes)
    for dep in s["dependencies"]:
        if isinstance(dep, str):
            dep = {"what": dep, "kind": "note", "probe": [], "optional": True}
        kind = dep.get("kind","note"); probes = dep.get("probe") or []
        opt  = bool(dep.get("optional"))
        if kind == "exe":
            hit = next((t for t in probes if shutil.which(t)), None)
            have, where = hit is not None, (shutil.which(hit) if hit else None)
        elif kind == "path":
            hit = next((t for t in probes if os.path.exists(t)), None)
            have, where = hit is not None, hit
        else:
            have, where = True, "runtime-fetched (not checked)"
        r["deps"].append({"what":dep["what"],"kind":kind,"available":bool(have),
                          "resolved":where,"optional":opt})
        if not have:
            r["problems"].append(("optional dependency missing: " if opt
                                  else "dependency missing: ") + dep["what"])
    hard=[p for p in r["problems"] if "SKILL.md" in p or "frontmatter" in p
          or "not found" in p or "broken symlink" in p
          or p.startswith("dependency missing")
          or (s["category"] in ("content-growth","youtube","seo") and (p.startswith("name ") or p.startswith("file count")))]
    if hard: r["status"]="FAIL"; bad+=1
    elif r["problems"]: r["status"]="WARN"; warn+=1
    else: r["status"]="OK"; ok+=1
    rows.append(r)

if JSON_OUT:
    print(json.dumps({"target": HUB if USEHUB else DEST, "ok":ok,"warn":warn,"fail":bad,"results":rows}, indent=2))
else:
    print(f"target: {HUB if USEHUB else DEST}\n")
    print(f"{'SKILL':<32}{'CAT':<20}{'STATUS':<8}NOTES")
    for r in rows:
        print(f"{r['skill']:<32}{r['category']:<20}{r['status']:<8}{'; '.join(r['problems'])[:70]}")
    print(f"\nOK={ok}  WARN={warn}  FAIL={bad}  (of {len(rows)})")
    optin=[s['directory'] for s in selected if not s['model_invocable']]
    print(f"\nUser-only (slash command; Claude cannot invoke these): {', '.join(optin)}")
sys.exit(1 if bad else 0)
PY
