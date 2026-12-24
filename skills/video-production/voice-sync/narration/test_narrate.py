import unittest
from narrate import to_narration as T, restore_captions, TERMS
n = lambda s: T(s)[0]
class C(unittest.TestCase):
    def test_suffixes(self):
        ca, mg = TERMS['Calcium']['say'], TERMS['Magnesium']['say']
        self.assertEqual(n('కాల్షియం, మెగ్నీషియం'), f'{ca}ం, {mg}ం')
        self.assertEqual(n('కాల్షియాన్ని మెగ్నీషియంతో'), f'{ca}ాన్ని {mg}ంతో')
    def test_latin(self):
        self.assertEqual(n('TDS, RO'), 'టీడీఎస్, ఆర్వో'); self.assertEqual(n('calcium'), TERMS['Calcium']['latin_say'])
        for s in ('aquakart.co.in', 'https://aquakart.co.in', 'Rohit rod', 'PRO ROI'): self.assertEqual(n(s), s)
    def test_tags_and_pauses(self):
        s = '[softly] మీ ఇల్లు… <break time="1s"/> ఒక్క నిమిషం!\n\nసరే?'; self.assertEqual(n(s), s)
        self.assertEqual(n('[resin] నీరు'), '[resin] నీరు')
    def test_idempotent_and_all_terms(self):
        for t in TERMS.values():
            for m in t['match'] + t['latin']: self.assertEqual(n(n(m)), n(m)); self.assertEqual(T(m)[1].__len__(), 1)
    def test_captions_keep_spelling(self):
        cap = 'హార్డ్ వాటర్‌లో కాల్షియం, TDS ఉంటాయి.'; timed = [[w, i, i + 1] for i, w in enumerate(n(cap).split())]
        self.assertEqual([w[0] for w in restore_captions(timed, cap)], cap.split())
        with self.assertRaises(ValueError): restore_captions(timed[1:], cap)
unittest.main()
