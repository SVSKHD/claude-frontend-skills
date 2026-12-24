#!/usr/bin/env python3
"""Telugu-safe front end to the Instagram Agent plugin's tools.
  telugu.py beats script.txt [--target 30] [--scenes 6]   one line = one beat
  telugu.py hooks hooks.tsv                               Telugu<TAB>English gloss
  telugu.py clean draft.txt [-o out.txt]"""
import argparse, json, os, re, sys

RATE, PAUSE = 6.1, 0.45          # syllables/s and s per sentence pause: 8 approved AI Awaaz v2 clips, speed 1
LEAD_TAIL, GAP = 1.9, 0.4        # aquakart-reel-style audio master: 0.3 lead + 1.6 tail, silence per scene change
SYL = re.compile(r'[\u0C05-\u0C14\u0C15-\u0C39\u0C58-\u0C5A](?!\u0C4D)')
LATIN = re.compile(r'[A-Za-z]+'); VOW = re.compile(r'[aeiouy]+')
STOP = re.compile(r'(?:\.\.\.|[.!?…।])+')
KEEP = {'\u200c': '\ue000', '\u200d': '\ue001', '…': '\ue002'}   # joiners are spelling; … is a narration pause

def plugin(skill):
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', skill)      # ig-* installed beside this skill
    if not os.path.isdir(d):
        try: d = os.path.join(json.load(open(os.path.expanduser('~/.claude/plugins/installed_plugins.json')))['plugins']['instagram-agent@instagram-agent-skill'][0]['installPath'], 'skills', skill)
        except (OSError, KeyError, IndexError): sys.exit(f'error: {skill} not found. Install the instagram-agent plugin or the ig-* skills')
    sys.path.insert(0, d); return d
def read(p): return sys.stdin.read() if p == '-' else open(p, encoding='utf-8').read()
def syllables(t): return len(SYL.findall(t)) + sum(max(1, len(VOW.findall(w.lower()))) for w in LATIN.findall(t))
def seconds(t, final=False): return syllables(t) / RATE + PAUSE * max(0, len(STOP.findall(t)) - final)

def beats(a):
    if re.search(r'\d', a.text): print('NOTE digits are not timed; write numbers as they are spoken.')
    lines = [l.strip() for l in a.text.splitlines() if l.strip()]
    if not lines: sys.exit('error: empty script')
    t = 0.0
    for i, l in enumerate(lines):
        d = seconds(l, i == len(lines) - 1); lim = 3.0 if i == 0 else 4.0
        print(f'{t:5.1f}s {d:4.1f}s  {l}' + (f'   <-- over {lim:.0f}s, ' + ('shorten' if i == 0 else 'change the picture mid-beat') if d - PAUSE > lim else '')); t += d
    total = t + LEAD_TAIL + GAP * (a.scenes - 1)
    print(f'narration ~{t:.1f}s, finished reel ~{total:.1f}s with {a.scenes} scenes, {len(a.text.strip())} characters')
    if a.target:
        off = total - a.target
        print('on target' if abs(off) <= a.target * .07 else f'{abs(off):.1f}s {"over" if off > 0 else "under"} target: about {abs(off) * RATE:.0f} syllables')
def hooks(a):
    plugin('ig-reel'); from hookscore import run
    rows = []
    for l in a.text.splitlines():
        if not l.strip(): continue
        te, sep, en = l.partition('\t')
        if not en.strip(): sys.exit(f'error: needs Telugu<TAB>English gloss: {l!r}')
        res, score, verdict, flags = run(en.strip()); rows.append((score, verdict, te.strip(), en.strip(), flags, min(res, key=lambda k: res[k][0]), seconds(te, True)))
    for s, v, te, en, fl, weak, d in sorted(rows, key=lambda r: -r[0]):
        print(f'{s:5.1f} {v:<6} {d:.1f}s{" TOO LONG" if d > 3 else ""}  {te}\n      gloss: {en}\n      weakest: {weak}'); [print('      dealbreaker:', f) for f in fl]
def clean(a):
    d = plugin('ig-human'); import humanize as h
    t = a.text
    for k, v in KEEP.items(): t = t.replace(k, v)
    out, rep = h.humanize(t, h.load_lexicon(os.path.join(d, 'slop.json')))
    for k, v in KEEP.items(): out = out.replace(v, k)
    if [out.count(k) for k in KEEP] != [a.text.count(k) for k in KEEP]: sys.exit('error: Telugu joiners or pauses changed; not writing output')
    open(a.out, 'w', encoding='utf-8').write(out) if a.out else sys.stdout.write(out)
    h.render_report(rep)
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=('beats', 'hooks', 'clean')); ap.add_argument('input', nargs='?', default='-')
    ap.add_argument('--target', type=float); ap.add_argument('--scenes', type=int, default=6); ap.add_argument('-o', '--out')
    a = ap.parse_args(); a.text = read(a.input); globals()[a.cmd](a)
if __name__ == '__main__': main()
