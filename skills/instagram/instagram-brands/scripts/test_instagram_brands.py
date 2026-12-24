#!/usr/bin/env python3
"""Run: python3 test_instagram_brands.py"""
import os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
def run(script, *a, home=None, stdin=''):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', **({'IG_HOME': home} if home else {}))
    return subprocess.run([sys.executable, os.path.join(HERE, script), *a], input=stdin, capture_output=True, text=True, env=env)
class Brands(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.h = t.name
        for b in ('one', 'two'): self.assertEqual(run('igbrand.py', 'new', b, home=self.h).returncode, 0)
    def test_accounts_stay_separate(self):
        run('igbrand.py', 'use', 'one', home=self.h); log = os.path.join(self.h, 'log.md'); open(log, 'w').write('x')
        run('igbrand.py', 'use', 'two', home=self.h); self.assertFalse(os.path.exists(log))
        self.assertTrue(os.path.exists(os.path.join(self.h, 'brands/one/log.md')))
    def test_real_file_is_never_replaced(self):
        p = os.path.join(self.h, 'voice.md'); open(p, 'w').write('mine')
        self.assertNotEqual(run('igbrand.py', 'use', 'one', home=self.h).returncode, 0); self.assertEqual(open(p).read(), 'mine')
    def test_bad_name(self): self.assertNotEqual(run('igbrand.py', 'new', '../x', home=self.h).returncode, 0)
class Telugu(unittest.TestCase):
    T = 'హార్డ్ వాటర్\u200cలో కాల్షియం… మీ ఇంట్లో \u2014 సాఫ్ట్\u200cనర్'
    def test_clean_keeps_joiners_and_pauses(self):
        r = run('telugu.py', 'clean', stdin=self.T); self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual((r.stdout.count('\u200c'), r.stdout.count('…'), r.stdout.count('\u2014')), (2, 1, 0))
    def test_beats_count_telugu(self): self.assertIn('narration ~1.8s', run('telugu.py', 'beats', stdin='మీ ఇంటి నీటిని టెస్ట్ చేయించండి').stdout)
    def test_hooks_score_gloss(self): self.assertIn('STRONG', run('telugu.py', 'hooks', stdin="నీరు\tDon't change the shampoo. Look at the water first.").stdout)
if __name__ == '__main__': unittest.main()
