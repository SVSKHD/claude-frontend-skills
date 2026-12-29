#!/usr/bin/env bash
# claude-frontend-skills updater — refresh the hub's vendored skills from upstream.
#
#   ./scripts/update.sh              # refresh every upstream, report drift
#   ./scripts/update.sh --check      # report drift only, change nothing
#   ./scripts/update.sh --repo emil  # one upstream key from manifest.json
#
# Clones each upstream at its default branch into a temp dir, copies the
# selected skill directories into skills/<category>/, then regenerates
# manifest.json with the new commit pins. Run scripts/verify.sh --hub after.
set -uo pipefail
HUB="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CHECK=0; ONEREPO=""
while [ $# -gt 0 ]; do
  case "$1" in
    --check) CHECK=1 ;;
    --repo)  ONEREPO="${2:?}"; shift ;;
    -h|--help) sed -n '2,12p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac; shift
done
command -v git >/dev/null || { echo "git is required" >&2; exit 1; }
command -v python3 >/dev/null || { echo "python3 is required" >&2; exit 1; }

TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
export HUB TMP CHECK ONEREPO
python3 - <<'PY'
import json, os, shutil, subprocess, sys
HUB=os.environ["HUB"]; TMP=os.environ["TMP"]
CHECK=os.environ["CHECK"]=="1"; ONE=os.environ["ONEREPO"]

man=json.load(open(f"{HUB}/manifest.json"))
ups={u["key"]:u for u in man["upstreams"]}
# which hub skill dirs come from which upstream, and where they live upstream
SRCPATH={  # upstream key -> (glob root inside repo)
 "taste-skill":"", "taste-classics":"", "emil":"", "ibelick":"",
 "antfu":"", "impeccable":".claude/skills", "uipromax":".claude/skills",
}
bykey={}
for s in man["skills"]:
    if s.get("origin") == "local":
        continue  # authored in this hub; never replace from upstream
    k=next(k for k,u in ups.items() if u["repo"]==s["upstream"]["repo"])
    bykey.setdefault(k,[]).append(s)

changed=[]
for key,skills in sorted(bykey.items()):
    if ONE and key!=ONE: continue
    u=ups[key]; d=os.path.join(TMP,key)
    print(f"— {u['repo']}")
    rc=subprocess.run(["git","clone","--depth","1","-q",u["url"],d],
                      capture_output=True,text=True)
    if rc.returncode:
        print(f"    clone FAILED: {rc.stderr.strip()[:120]}"); continue
    new=subprocess.check_output(["git","-C",d,"rev-parse","HEAD"],text=True).strip()
    old=u.get("commit") or ""
    if new==old:
        print(f"    up to date ({new[:12]})"); continue
    print(f"    {old[:12]} -> {new[:12]}  CHANGED")
    changed.append(u["repo"])
    if CHECK: continue
    root=SRCPATH.get(key,"")
    for s in skills:
        # locate the skill dir upstream by its SKILL.md yaml name
        cand=None
        search=os.path.join(d,root) if root else d
        for dp,dn,fn in os.walk(search):
            if "node_modules" in dp or "/tests/" in dp: continue
            if "SKILL.md" in fn:
                txt=open(os.path.join(dp,"SKILL.md"),encoding="utf-8",errors="replace").read(4000)
                if f"\nname: {s['name']}\n" in txt or f'\nname: "{s["name"]}"\n' in txt:
                    cand=dp; break
        if not cand:
            print(f"    !! {s['directory']}: not found upstream — LEFT UNCHANGED"); continue
        if s.get("vendor_policy") == "pinned-review":
            print(f"    {s['directory']}: pinned-review; review and update explicitly")
            continue
        dst=os.path.join(HUB,s["path"])
        shutil.rmtree(dst, ignore_errors=True); shutil.copytree(cand,dst)
        print(f"    updated {s['directory']}")

print()
if CHECK:
    print("drift:", ", ".join(changed) if changed else "none")
    sys.exit(0)
if changed:
    print("Upstreams changed:", ", ".join(changed))
    print("Now regenerate manifest.json commit pins, then run scripts/verify.sh --hub")
else:
    print("Nothing to update.")
PY
