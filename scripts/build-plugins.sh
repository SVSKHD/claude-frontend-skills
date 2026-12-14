#!/usr/bin/env bash
# Build the plugin marketplace's plugin folders from the hub's canonical skills.
#
#   ./scripts/build-plugins.sh          # regenerate plugins/*/ from skills/ and profile/
#   ./scripts/build-plugins.sh --check  # exit 1 if plugins/ is out of date (for CI / verify)
#   ./scripts/build-plugins.sh --zip    # also write dist/aqua-design-skills.zip (upload fallback)
#
# Canonical sources stay where install.sh, verify.sh and cloud-setup.sh expect them:
#   skills/<category>/<name>/   ->  plugins/aqua-design-skills/skills/<name>/
#   profile/CLAUDE.md           ->  plugins/aqua-design-standards/standards/DESIGN-STANDARDS.md
#   LICENSE, NOTICE.md, licenses/ are copied into each plugin so attribution travels with it.
#
# Plugins need a flat skills/<name>/SKILL.md layout on every surface (chat, Cowork,
# Claude Code), so the category tree cannot be used directly. Git stores identical
# files once, so the copy does not grow the repository.
set -euo pipefail
HUB="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MODE=build; ZIP=0
for a in "$@"; do
  case "$a" in
    --check) MODE=check ;;
    --zip) ZIP=1 ;;
    -h|--help) sed -n '2,15p' "$0"; exit 0 ;;
    *) echo "unknown option: $a" >&2; exit 2 ;;
  esac
done
export HUB MODE ZIP
python3 - <<'PY'
import filecmp, json, os, shutil, sys, tempfile, zipfile
HUB=os.environ["HUB"]; MODE=os.environ["MODE"]; ZIP=os.environ["ZIP"]=="1"
man=json.load(open(os.path.join(HUB,"manifest.json")))

SK="plugins/aqua-design-skills"; ST="plugins/aqua-design-standards"
ATTR=["LICENSE","NOTICE.md","licenses"]

def plan():
    """(source, destination) pairs, relative to HUB."""
    pairs=[]
    for s in man["skills"]:
        pairs.append((s["path"], f"{SK}/skills/{s['directory']}"))
    pairs.append(("profile/CLAUDE.md", f"{ST}/standards/DESIGN-STANDARDS.md"))
    for p in (SK, ST):
        for a in ATTR: pairs.append((a, f"{p}/{a}"))
    return pairs

def tree(root):
    out={}
    if os.path.isfile(root): return {"": root}
    for d,_,fs in os.walk(root):
        for f in fs:
            full=os.path.join(d,f); out[os.path.relpath(full,root)]=full
    return out

def same(src,dst):
    a,b=tree(src),tree(dst)
    if set(a)!=set(b): return False
    return all(filecmp.cmp(a[k],b[k],shallow=False) for k in a)

pairs=plan()
if MODE=="check":
    stale=[d for s,d in pairs if not same(os.path.join(HUB,s),os.path.join(HUB,d))]
    # also catch skills that exist in the plugin but no longer in the hub
    have=set(os.listdir(os.path.join(HUB,SK,"skills"))) if os.path.isdir(os.path.join(HUB,SK,"skills")) else set()
    want={s["directory"] for s in man["skills"]}
    extra=sorted(have-want)
    if stale or extra:
        for d in stale: print("out of date:", d)
        for e in extra: print("not in hub:", f"{SK}/skills/{e}")
        print("run ./scripts/build-plugins.sh"); sys.exit(1)
    print(f"plugins up to date ({len(want)} skills)"); sys.exit(0)

shutil.rmtree(os.path.join(HUB,SK,"skills"), ignore_errors=True)
for s,d in pairs:
    S=os.path.join(HUB,s); D=os.path.join(HUB,d)
    if os.path.isdir(D): shutil.rmtree(D)
    os.makedirs(os.path.dirname(D), exist_ok=True)
    (shutil.copytree if os.path.isdir(S) else shutil.copy2)(S,D)
print(f"built {SK} ({len(man['skills'])} skills) and {ST}")

if ZIP:
    dist=os.path.join(HUB,"dist"); os.makedirs(dist,exist_ok=True)
    for name in ("aqua-design-skills","aqua-design-standards"):
        root=os.path.join(HUB,"plugins",name); out=os.path.join(dist,f"{name}.zip")
        with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as z:
            for d,_,fs in os.walk(root):
                for f in sorted(fs):
                    full=os.path.join(d,f)
                    # plugin folder contents at the archive root: one .claude-plugin/plugin.json
                    z.write(full, os.path.relpath(full,root))
        print(f"wrote dist/{name}.zip ({os.path.getsize(out)/1048576:.1f} MB)")
PY
