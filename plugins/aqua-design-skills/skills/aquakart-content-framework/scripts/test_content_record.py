import json, struct, tempfile, unittest, zlib
from pathlib import Path
import content_record as c


def png(p, w, h):
    k = lambda t, b: struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b)); p.write_bytes(b"\x89PNG\r\n\x1a\n" + k(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)) + k(b"tEXt", b"x" * 21000) + k(b"IEND", b""))


class T(unittest.TestCase):
    def setUp(s): s.t = tempfile.TemporaryDirectory(); s.d = Path(s.t.name); (s.d / "e.md").write_text("evidence " * 9)
    def tearDown(s): s.t.cleanup()
    def make(s, f="reel", dur=32.0, **over):
        png(s.d / "c.png", 1080, 1350 if f == "post" else 1920); (s.d / "cap.txt").write_text("hello")
        r = dict(schema=1, format=f, id="x-0600", judged_by="m", skills={k: "e.md" for k in c.FORMATS[f][0]}, design=dict(lead="a", palette=["#000"], layout="b", differs_from=["c"]), scores={k: dict(score=85 + i, finding="seen at full size at three seconds") for i, k in enumerate(c.CHECKS)}, covers=dict(instagram="c.png", youtube="c.png"), image="c.png", caption="cap.txt", alt="a",
                 structure=dict(hook=0, information=3, rehook=11, demonstration=13, takeaway=24, cta=28) if f == "reel" else dict(hook=0, wish=6, cta=13), rehook_text="word11 word12", takeaway="check the bucket today", next=dict(kind="related", topic="t", how="h"))
        r.update(over); (s.d / "content-record.json").write_text(json.dumps(r)); W = [[f"word{i}", i + .1, i + .8] for i in range(int(dur) - 2)]
        (s.d / "t.json").write_text(json.dumps(dict(duration=dur, scenes=[dict(lines=[dict(words=W)])]))); (s.d / "s.json").write_text(json.dumps(dict(hook=dict(last_line_from=0)))); (s.d / "run.json").write_text(json.dumps(dict(assets=dict(timeline="t.json", spec="s.json")))); return c.check(s.d)[0]
    def test_good(s):
        s.assertEqual(s.make(), []); s.assertEqual(s.make("greeting-reel", 18.0), []); s.assertEqual(s.make("post"), [])
    def test_low_score(s):
        q = {k: dict(score=85 + i, finding="seen at full size at three seconds") for i, k in enumerate(c.CHECKS)}; q["hook"]["score"] = 79; s.assertTrue(any("hook" in b for b in s.make(scores=q)))
    def test_missing_skill_and_evidence(s):
        k = {x: "e.md" for x in c.FORMATS["reel"][0]}; k.pop("motion-direction"); k["ig-reel"] = "none.md"; b = " ".join(s.make(skills=k)); s.assertIn("motion-direction", b); s.assertIn("ig-reel", b)
    def test_rehook_place_and_text(s):
        s.assertTrue(s.make(structure=dict(hook=0, information=3, rehook=4, demonstration=13, takeaway=24, cta=28))); s.assertTrue(s.make(rehook_text="never spoken"))
    def test_length(s): s.assertTrue(s.make("greeting-reel", 25.0)); s.assertTrue(s.make(dur=20.0))
    def test_product_needs_skill(s): s.assertTrue(s.make(id="2027-01-02-1800"))
    def test_outside_path(s): s.assertTrue(s.make("post", image="/etc/hostname"))
    def test_index_keeps_one_line_per_piece(s):
        s.make(); i = s.d / "index.jsonl"; a = [str(s.d), "--index", str(i)]; s.assertEqual((c.main(a), c.main(a)), (0, 0)); s.assertEqual(len(i.read_text().splitlines()), 1)


if __name__ == "__main__": unittest.main()
