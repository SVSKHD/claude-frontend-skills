#!/usr/bin/env python3
"""Caption text -> narration text for the TTS voice. Captions are never modified.
CLI: narrate.py < captions.txt > narration.txt   (pending terms are listed on stderr)"""
import json, os, re, sys
TERMS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pronunciation.json'), encoding='utf-8'))['terms']
_map = {}
for name, t in TERMS.items():
    for m in t['match']: _map[m] = (t['say'], name)
    for m in t['latin']: _map[m.lower()] = (t.get('latin_say', t['say']), name)
def _pat(m):
    if re.match(r'[A-Za-z]', m): return r'(?<![A-Za-z.@/])(?:%s)(?![A-Za-z]|\.\w)' % (re.escape(m) if m.isupper() else '(?i:%s)' % re.escape(m))
    return r'(?<![\u0C00-\u0C7F\u200c])' + re.escape(m)
_keys = [m for t in TERMS.values() for m in t['match'] + t['latin']]
_rx = re.compile('|'.join(_pat(m) for m in sorted(_keys, key=len, reverse=True)))
_tag = re.compile(r'(\[[^\]]*\]|<[^>]*>)')          # voice tags pass through untouched
def to_narration(text):
    """Returns (narration, terms_used). Raises if the word count would change."""
    used = []
    def sub(m):
        k = m.group(0); say, name = _map.get(k) or _map[k.lower()]; used.append(name); return say
    out = ''.join(p if _tag.fullmatch(p) else _rx.sub(sub, p) for p in _tag.split(text))
    if len(out.split()) != len(text.split()): raise ValueError('respelling changed the word count; captions would lose sync')
    return out, sorted(set(used))
def restore_captions(timed_words, caption):
    """timed_words [[narration_word, start, end], ...] -> same timing with the caption's own spelling."""
    want, cap = to_narration(caption)[0].split(), caption.split()
    if [w[0] for w in timed_words] != want: raise ValueError('timed words do not match the narration text')
    return [[c, *w[1:]] for c, w in zip(cap, timed_words)]
def pending(names): return [n for n in names if TERMS[n]['status'] != 'approved']
if __name__ == '__main__':
    n, used = to_narration(sys.stdin.read()); sys.stdout.write(n)
    if pending(used): print('WARNING not yet approved by the owner: ' + ', '.join(pending(used)), file=sys.stderr)
