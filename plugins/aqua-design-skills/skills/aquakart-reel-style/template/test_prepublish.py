import json
import tempfile
import unittest
from pathlib import Path
from prepublish import DAILY, WEEKLY, CHECKS, GATES, validate, validate_gate_output


class PrepublishTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.path = self.root / "run.json"
        for f in ("evidence.txt", "master.mp4", "voice.wav", "spec.json"):
            (self.root / f).write_text("test")
        self.write("timeline.json", {"scenes":[{"lines":[{"words":[["సబ్బు",0.1,0.6],["నురగ",0.7,1.3],["ఎందుకు?",1.4,1.9],["తక్కువ",2.1,2.5]]}]}]})
        self.write("metadata.json", {"instagram":{"caption":"Useful"}, "threads":{"text":"Useful"},
                                    "youtube":{"title":"Hard water","description":"An explanation","language":"te"}})
        stage = {"status":"pass","evidence":"evidence.txt","summary":"Executed"}
        self.run = {"schema":1,"run_id":"demo","topic":"Foam","publish_at":"2026-12-25T06:00:00+05:30",
                    "category":"information","weekly":{"reviewed_on":"2026-12-21","stages":{s:dict(stage) for s in WEEKLY}},
                    "stages":{s:dict(stage) for s in DAILY},
                    "checks":{**{k:True for k in CHECKS},"pending_pronunciations":[]},
                    "hook":{"candidates":["సబ్బు నురగ ఎందుకు?", "నీరు ఎలా?", "మరకలు ఎందుకు?", "సబ్బు తక్కువా?", "ఇది తెలుసా?"],
                            "chosen":"సబ్బు నురగ ఎందుకు?","rationale":"Curiosity","visual_frame_one":True,"text_frame_one":True},
                    "assets":{"video":"master.mp4","timeline":"timeline.json","voice":"voice.wav","spec":"spec.json","metadata":"metadata.json"},
                    "publish_request":{"platforms":["instagram","threads","youtube"],"preBranded":True,"publishMode":"auto_now"}}
    def write(self, name, data):
        (self.root / name).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    def check(self):
        self.write("run.json", self.run)
        return validate(self.path)
    def test_valid_contract(self):
        self.assertEqual(self.check()[0]["run_id"], "demo")
    def test_missing_ig_reel(self):
        del self.run["stages"]["ig-reel"]
        with self.assertRaisesRegex(ValueError,"Required skill"): self.check()
    def test_no_data_is_explicit(self):
        self.run["weekly"]["stages"]["ig-viral"]["status"]="no_data"
        self.check()
        self.run["weekly"]["stages"]["ig-plan"]["status"]="no_data"
        with self.assertRaises(ValueError): self.check()
    def test_stale_week(self):
        self.run["weekly"]["reviewed_on"]="2026-12-10"
        with self.assertRaisesRegex(ValueError,"stale"): self.check()
    def test_missing_hook_candidates(self):
        self.run["hook"]["candidates"]=["one"]*5
        with self.assertRaises(ValueError): self.check()
    def test_text_only_hook_blocked(self):
        self.run["hook"]["chosen"]=self.run["hook"]["candidates"][1]
        with self.assertRaisesRegex(ValueError,"spoken hook"): self.check()
    def test_late_voice_blocked(self):
        self.write("timeline.json", {"scenes":[{"lines":[{"words":[["సబ్బు",.6,1.0],["నురగ",1.1,1.4],["ఎందుకు?",1.5,1.9]]}]}]})
        with self.assertRaisesRegex(ValueError,"starts too late"): self.check()
    def test_unapproved_pronunciation(self):
        self.run["checks"]["pending_pronunciations"]=["resin"]
        with self.assertRaises(ValueError): self.check()
    def test_real_product_required(self):
        self.run["publish_at"]="2026-12-25T18:00:00+05:30"
        self.run["category"]="sales"
        with self.assertRaisesRegex(ValueError,"product-cinematography"): self.check()
    def test_no_overlay(self):
        self.run["publish_request"]["preBranded"]=False
        with self.assertRaises(ValueError): self.check()
    def test_no_crm_scheduling(self):
        self.run["publish_request"]["publishMode"]="auto_scheduled"
        with self.assertRaises(ValueError): self.check()
    def test_path_escape(self):
        self.run["assets"]["video"]="../other.mp4"
        with self.assertRaisesRegex(ValueError,"outside"): self.check()
    def test_all_gates_must_pass(self):
        out="\n".join(f"PASS        {gate}: checked" for gate in sorted(GATES))
        validate_gate_output(0,out)
        with self.assertRaises(ValueError): validate_gate_output(0,out.replace("PASS        logo on every frame", "NOT CHECKED logo on every frame"))
        with self.assertRaises(ValueError): validate_gate_output(0,out.replace("PASS        stream: checked",""))
        with self.assertRaises(ValueError): validate_gate_output(1,out)


if __name__ == "__main__":
    unittest.main()
