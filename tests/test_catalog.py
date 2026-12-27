import importlib.util
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from catalog import merge, review_queue, START, END
from priority import assess


def load(file):
    spec = importlib.util.spec_from_file_location("entry", ROOT / "scripts" / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def event(name="org/test", rid=7, private=False):
    return {"repo": {"private": private, "full_name": name, "id": rid, "topics": ["rag"],
                     "description": "Knowledge graph", "stargazers_count": 9},
            "starred_at": "2026-12-23T10:00:00Z"}


class CatalogTests(unittest.TestCase):
    def test_two_accounts_repeat_and_rename(self):
        a, m = merge([], {}, [event(), event(), event("private/secret", 23, True)])
        self.assertEqual(len(a), 1)
        self.assertEqual(m["org/test"]["category"], "rag-kg-memory")
        self.assertEqual(merge(a,m,[event()]), (a,m))
        m["org/test"] = dict(category="misc", subcategory=None, zh="自定义")
        a, m = merge(a, m, [event("org/renamed")])
        self.assertEqual(a[0]["aliases"], ["org/test"])
        self.assertEqual(m["org/renamed"]["zh"], "自定义")
        self.assertNotIn("org/test", m)

    def test_name_reuse_stops(self):
        a, m = merge([], {}, [event()])
        with self.assertRaises(ValueError):
            merge(a, m, [event(rid=8)])

    def test_queue_is_bounded(self):
        text = "manual note\n" + START + "\n" + END + "\nfooter"
        _, m = merge([], {}, [event()])
        once = review_queue(text, m)
        self.assertEqual(once, review_queue(once, m))
        self.assertEqual(once.count("org/test"), 1)
        del m["org/test"]["provisional"]
        result = review_queue(once, m)
        self.assertNotIn("org/test", result)
        self.assertTrue(result.startswith("manual note"))
        self.assertTrue(result.endswith("footer"))
        with self.assertRaises(ValueError):
            review_queue("manual only", m)

    def test_boundary(self):
        d = dict(archived=False, latest="2026-12-26", commits7=3, commits28=20,
                 filtered7=1, filtered28=10, days=4, stars=10000)
        for diff, level in [({}, "A"), ({"stars":9999}, "B"), ({"days":1}, "C"),
                            ({"filtered7":0}, "C"), ({"commits28":0}, "R"),
                            ({"archived":True}, "D"), ({"latest":"2026-09-27"}, "D")]:
            self.assertEqual(assess("org/test", d | diff, "2026-12-26")[0], level)
        self.assertEqual(assess("org/test", None, "2026-12-26")[0], "?")

    def test_generated_tables(self):
        build = load("build-readme.py")
        build.check_coverage()
        for lang, name in (("en", "README.md"), ("zh", "README.zh-CN.md")):
            text = build.build_readme(lang)
            self.assertEqual((ROOT / name).read_text(), text)
            self.assertEqual(sum(line.startswith("| [") for line in text.splitlines()),
                             len(build.MANIFEST))
        for row in build.ACTIVITY["repositories"].values():
            self.assertTrue(0 <= row["filtered7"] <= row["commits7"] <= row["commits28"])
            self.assertTrue(row["filtered7"] <= row["filtered28"] <= min(600, row["commits28"]))
            self.assertTrue(0 <= row["days"] <= 28)

    def test_counts_and_filtering(self):
        module = load("refresh-activity.py")
        rows = [dict(sha="a"*40, author=dict(type=t, login=author), parents=[None]*parents,
                     commit=dict(committer={"date": date+"T10:00:00Z"}))
                for t, author, parents, date in [("User","a",1,"2026-12-26"),
                      ("User","a",2,"2026-12-24"), ("Bot","b",1,"2026-12-23"),
                      ("User","c",1,"2026-11-29"), ("User","d",1,"2026-11-28")]]
        with patch.object(module, "api", return_value=rows):
            result = module.measure(dict(full_name="org/test",stargazers_count=20),
                                    module.datetime.fromisoformat("2026-12-26").date())
        self.assertEqual([result[k] for k in ["commits7","commits28","filtered7","filtered28","days"]],
                         [3,4,1,2,2])
        reply = type("Response", (), dict(returncode=0,stdout='HTTP/2 200\nLink: <https://api.github.com/repos/o/r/commits?per_page=1&page=845>; rel="last"\n\n[{}]'))
        with patch.object(module.subprocess, "run", return_value=reply):
            self.assertEqual(module.api("org/test", {}, True), 845)
