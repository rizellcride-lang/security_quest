import json
import pathlib
import unittest
import re
ROOT = pathlib.Path(__file__).resolve().parents[1]
def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))

class ContentTests(unittest.TestCase):
    def test_basic(self):
        questions = load("basic_questions.json")
        self.assertEqual(len(questions), 300)
        self.assertEqual(len({q["id"] for q in questions}), 300)
        for q in questions:
            with self.subTest(id=q["id"]):
                self.assertTrue(all(isinstance(q[k], str) and q[k].strip() for k in ("id","mode","topic","screen","q","why")))
                self.assertIn(q["mode"], ("review", "preview"))
                self.assertEqual(len(q["opts"]), 4)
                self.assertEqual(len(set(q["opts"])), 4)
                self.assertTrue(all(isinstance(x,str) and x.strip() for x in q["opts"]))
                self.assertIs(type(q["a"]), int)
                self.assertIn(q["a"], range(4))
    def test_stories(self):
        cases = load("story_cases.json")
        self.assertTrue(cases)
        self.assertEqual(len({c["id"] for c in cases}), len(cases))
        ids = set()
        for c in cases:
            self.assertTrue(c["title"] and c["brief"])
            self.assertEqual(len(c["questions"]), 10)
            for q in c["questions"]:
                self.assertNotIn(q["id"], ids)
                ids.add(q["id"])
                self.assertTrue(all(q[k].strip() for k in ("id","stage","screen","prompt","why","next")))
                self.assertEqual(len(q["options"]),4)
                self.assertEqual(len(set(q["options"])),4)
                self.assertIs(type(q["correct"]),int)
                self.assertIn(q["correct"],range(4))
                self.assertIn(q["phase"],range(6))
                if "command" in q:
                    self.assertEqual(q["command"],q["options"][q["correct"]])
                    self.assertTrue(q["output"].strip())
            self.assertTrue(all(c["report"][k].strip() for k in ("facts","unknown","action")))
    def test_offline_assets_exist(self):
        sw = (ROOT/"sw.js").read_text(encoding="utf-8")
        assets = re.search(r"const ASSETS=\[(.*?)\];",sw).group(1)
        for asset in re.findall(r"'([^']+)'",assets):
            with self.subTest(asset=asset):
                self.assertTrue((ROOT / asset.split("?")[0]).exists())
        for name in ("data/basic_questions.json","data/story_cases.json","story.html","story.js?v=1","app.js?v=5"):
            self.assertIn("'./"+name+"'",assets)
    def test_practice_logs(self):
        login=(ROOT/"practice/login/auth.log").read_text(encoding="utf-8")
        web=(ROOT/"practice/web/access.log").read_text(encoding="utf-8")
        self.assertEqual(sum("Failed password" in l for l in login.splitlines()),2)
        self.assertEqual(sum(l.endswith(" 404") for l in web.splitlines()),2)
        cases=load("story_cases.json")
        self.assertEqual(cases[0]["questions"][3]["output"],login.strip())
        self.assertEqual(cases[1]["questions"][1]["output"],web.strip())
    def test_home_links(self):
        html=(ROOT/"index.html").read_text(encoding="utf-8")
        for href in re.findall(r'href="(\./[^"]+)"',html):
            self.assertTrue((ROOT / href.split("#")[0].split("?")[0]).exists(),href)
if __name__=="__main__":
    unittest.main()
