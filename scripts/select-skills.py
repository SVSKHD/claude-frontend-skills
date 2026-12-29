#!/usr/bin/env python3
"""Resolve and validate exact install/verify selections (stdlib only)."""
import argparse
import json
import sys
from pathlib import Path

def select(hub, profile="", only="", category=""):
    man = json.loads((hub / "manifest.json").read_text())
    config = json.loads((hub / "scripts/profiles.json").read_text())
    rows = [(s["category"], s["directory"]) for s in man["skills"]]
    mapping = dict((name, cat) for cat, name in rows)
    if len(mapping) != len(rows):
        raise ValueError("duplicate skill names in manifest")
    expected = {f"{c}:{n}" for c,n in rows}
    actual = [s for s in (hub/"scripts/categories.txt").read_text().splitlines() if s.strip()]
    if len(actual) != len(expected) or set(actual) != expected:
        raise ValueError("categories.txt does not match manifest")
    profiles, dependencies = config["profiles"], config["dependencies"]
    def split(s):
        if not s: return set()
        values = {part.strip() for part in s.split(",")}
        if "" in values: raise ValueError("empty selection item")
        return values
    names, cats = split(only), split(category)
    if names - mapping.keys(): raise ValueError("unknown skill(s): "+", ".join(sorted(names-mapping.keys())))
    if cats - set(mapping.values()): raise ValueError("unknown category: "+", ".join(sorted(cats-set(mapping.values()))))
    if profile and profile not in profiles: raise ValueError("unknown profile: "+profile)
    for n, entries in profiles.items():
        if not entries or set(entries)-mapping.keys():
            raise ValueError("invalid profile: "+n)
    for n, ds in dependencies.items():
        if n not in mapping or set(ds)-mapping.keys():
            raise ValueError("invalid dependency mapping for "+n)
    chosen=set(profiles[profile]) if profile else set(mapping)
    if names: chosen &= names
    if cats: chosen &= {n for n,c in mapping.items() if c in cats}
    if not chosen: raise ValueError("empty selection")
    queue=list(chosen)
    while queue:
        for dep in dependencies.get(queue.pop(),[]):
            if dep not in chosen: chosen.add(dep); queue.append(dep)
    return [f"{c}:{n}" for c,n in rows if n in chosen]

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--hub",type=Path,default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--profile",default="")
    ap.add_argument("--only",default="")
    ap.add_argument("--category",default="")
    a=ap.parse_args()
    try:
        print("\n".join(select(a.hub,a.profile,a.only,a.category)))
    except (ValueError, OSError, KeyError, TypeError) as e:
        print(f"selection error: {e}",file=sys.stderr); sys.exit(2)
