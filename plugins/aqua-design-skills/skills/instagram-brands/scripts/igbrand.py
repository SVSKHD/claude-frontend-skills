#!/usr/bin/env python3
"""Switch the Instagram Agent plugin between brand profiles. list | current | use NAME | new NAME | check"""
import os, re, sys
ROOT = os.path.expanduser(os.environ.get('IG_HOME', '~/.claude/instagram'))
BRANDS = os.path.join(ROOT, 'brands')
FILES = ('voice.md', 'swipe.md', 'log.md', 'plan.md')
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'templates', 'voice.md')

def die(msg): sys.exit('error: ' + msg)
def brands(): return sorted(b for b in os.listdir(BRANDS) if os.path.isfile(os.path.join(BRANDS, b, 'voice.md'))) if os.path.isdir(BRANDS) else []
def current():
    p = os.path.join(ROOT, 'voice.md')
    m = re.fullmatch(r'brands/([^/]+)/voice\.md', os.readlink(p)) if os.path.islink(p) else None
    return m.group(1) if m else None
def valid(n):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', n): die('brand names use lowercase letters, digits and hyphens')
    return n
def use(n):
    if valid(n) not in brands(): die(f'no profile "{n}". Have: {", ".join(brands()) or "none"}')
    real = [f for f in FILES if os.path.lexists(os.path.join(ROOT, f)) and not os.path.islink(os.path.join(ROOT, f))]
    if real: die(f'{", ".join(real)} in {ROOT} is a real file, not a link. Move its content into the right brand folder first; nothing was changed.')
    for f in FILES:
        tmp = os.path.join(ROOT, f'.{f}.{os.getpid()}')
        os.symlink(f'brands/{n}/{f}', tmp); os.replace(tmp, os.path.join(ROOT, f))
    print('active brand:', n)
def new(n):
    d = os.path.join(BRANDS, valid(n))
    if os.path.exists(d): die(f'{d} already exists')
    os.makedirs(d)
    with open(os.path.join(d, 'voice.md'), 'w', encoding='utf-8') as fh: fh.write(open(TEMPLATE, encoding='utf-8').read().replace('BRAND', n))
    print(f'created {d}/voice.md. Fill it in, then: igbrand.py use {n}')
def check():
    bad = 0; cur = current()
    print('active brand:', cur or 'NONE')
    for f in FILES:
        p = os.path.join(ROOT, f); ok = os.path.islink(p) and os.readlink(p) == f'brands/{cur}/{f}'
        bad += not ok; print(f'  {"ok " if ok else "BAD"} {f}' + ('' if os.path.exists(p) else ' (not written yet)'))
    for b in brands():
        n = open(os.path.join(BRANDS, b, 'voice.md'), encoding='utf-8').read().count('TODO')
        print(f'  {b}: {"complete" if not n else str(n) + " TODO"}')
    sys.exit(1 if bad else 0)
def main():
    a = sys.argv[1:] or ['list']
    if a[0] == 'list':
        for b in brands(): print('*' if b == current() else ' ', b)
    elif a[0] == 'current': print(current() or die('no active brand'))
    elif a[0] == 'check': check()
    elif a[0] in ('use', 'new') and len(a) == 2: {'use': use, 'new': new}[a[0]](a[1])
    else: die(__doc__)
if __name__ == '__main__': main()
