"""python -m unittest discover tests   (no dependencies; the C lab needs cc)"""
import json, pathlib, re, shutil, subprocess, sys, tempfile, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "local"), str(ROOT / "tools")]
import build_index, build_topics, tutor

PAGES = sorted(ROOT.glob("lessons/*/README.md")); ITEMS = tutor.lessons()


class Content(unittest.TestCase):
    def test_front_matter_and_files(self):
        for p in PAGES:
            m = build_index.front_matter(p); self.assertEqual(m["id"], p.parent.name)
            for k in ("title", "courses", "subskills", "aliases", "review"): self.assertTrue(m.get(k), (p, k))
            for f in ("video.mp4", "preview.gif", "poster.png", "captions.vtt"): self.assertTrue((p.parent / f).exists(), (p, f))
            self.assertLess((p.parent / "video.mp4").stat().st_size, 10e6, p)

    def test_courses_exist_in_catalog(self):
        cat = (ROOT / "skills/issai-socratic-tutor/curriculum.md").read_text("utf-8")
        for m in ITEMS:
            for c in m["courses"]: self.assertIn(f"### {c} ", cat, m["id"])

    def test_relative_links(self):
        for p in ROOT.rglob("*.md"):
            for u in re.findall(r"\]\(([^)\s#]+)", re.sub(r"```.*?```|`[^`]*`", "", p.read_text("utf-8"), flags=re.S)):
                u = u.split("?")[0]
                if "://" not in u and not u.startswith("mailto:"): self.assertTrue((p.parent / u).exists(), f"{p.relative_to(ROOT)} -> {u}")

    def test_index_is_current(self):
        base = ITEMS[0]["url"].split("/blob/")[0]
        self.assertEqual(build_index.build(base)[1], (tutor.SKILL / "lesson-index.json").read_text("utf-8"))

    def test_labs_run(self):
        for p in PAGES:
            lang, code = re.search(r"## Try it.*?```(python|c)\n(.*?)```", p.read_text("utf-8"), re.S).groups()
            with self.subTest(p.parent.name), tempfile.TemporaryDirectory() as d:
                if lang == "c":
                    if not shutil.which("cc"): self.skipTest("no C compiler")
                    pathlib.Path(d, "lab.c").write_text(code, "utf-8"); subprocess.run(["cc", "-Wall", "-Werror", "lab.c", "-o", "lab"], cwd=d, check=True); cmd = ["./lab"]
                else: cmd = [sys.executable, "-c", code]
                r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=60); self.assertEqual(r.returncode, 0, r.stderr); self.assertTrue(r.stdout.strip())

    def test_hints_do_not_leak(self):
        for m in ITEMS:
            qs, worked = tutor.notes(m["id"])
            for q in qs:
                self.assertRegex(q["answer"], re.compile(q["leak"], re.I))
                for t in (q["ask"], *q["hints"], worked): self.assertNotRegex(t, re.compile(q["leak"], re.I), (m["id"], q["kind"]))


class Ladder(unittest.TestCase):
    def test_dont_know(self):
        for t in ("I don't know", "idk", "", "?", "не знаю", "Білмеймін", "no idea"): self.assertEqual(tutor.classify(t), "idk", t)
        for t in ("I don't know why but I think it is 9", "zero", "не чётное число"): self.assertEqual(tutor.classify(t), "answer", t)
        self.assertEqual(tutor.classify("just tell me"), "tell"); self.assertEqual(tutor.classify("send me the lesson"), "link")

    def test_policy(self):
        n = tutor.next_rung
        self.assertEqual(n(0, "idk"), tutor.HINT1); self.assertEqual(n(tutor.HINT1, "idk"), tutor.HINT2)
        self.assertEqual([n(r, "wrong") for r in range(5)], [1, 2, 3, 4, 5]); self.assertEqual(n(0, "tell"), tutor.EXPLAIN); self.assertEqual(n(0, "link"), tutor.HINT1); self.assertEqual(n(0, "wrong"), tutor.CHECK)

    def test_level_needs_independent_answers(self):
        r = lambda k, rung, ok=True, re=False: dict(kind=k, rung=rung, passed=ok, retest=re)
        self.assertEqual(tutor.level([r("predict", 5, False), r("predict", 0, True, True)]), 2)
        self.assertEqual(tutor.level([r("predict", 0), r("explain", 0), r("transfer", 0)]), 4)

    def test_match(self):
        for t, want in {"I don't understand Bayes' rule": "bayes-rule", "how do pointers work": "pointers", "объясни производную": "derivative-limit",
                        "help with A*": "astar-search", "what is self-attention": "attention", "a good starting point": None, "quantum gravity": None}.items():
            got = tutor.match(t, ITEMS); self.assertEqual(got and got["id"], want, t)

    def test_leaky_model_is_blocked(self):
        q = tutor.notes("bayes-rule")[0][0]
        self.assertEqual(tutor.guarded("Is it not 47%?", q), ""); self.assertEqual(tutor.one_question("The answer is long. What is the group? More."), "What is the group?")

    def test_session(self):
        class Fake:
            def judge(self, q, a): return ("correct", "") if a == "good" else ("wrong", "")
        said, script = [], iter(["I don't know", "good", "", "good", "", "good", "", "good", ""])
        lesson = next(m for m in ITEMS if m["id"] == "bayes-rule")
        res = tutor.Tutor(Fake(), lesson, None, lambda *a: said.append(" ".join(a)), lambda _: next(script)).run()
        text = "\n".join(said); self.assertIn(lesson["url"], text); self.assertIn(lesson["watch"], text); self.assertIn("Hint: ", text); self.assertNotIn("80/170", text)
        self.assertEqual([(r["kind"], r["rung"], r["retest"]) for r in res], [("predict", tutor.HINT1, False), ("explain", 0, False), ("transfer", 0, False), ("predict", 0, True)])

    def test_topics(self):
        T = tutor.topics()
        for t in T:
            self.assertTrue((ROOT / f"topics/{t['id']}.md").exists()); self.assertTrue((ROOT / f"captions/{t['id'].replace('/', '--')}.vtt").exists(), t["id"]); tutor.topic_notes(t["fields"])
        for q, want in {"help with determinants": "determinants", "what is a basis": "vector-spaces-subspaces-and-basis", "gram-schmidt": "orthogonality-and-gram-schmidt", "quantum gravity": None}.items():
            m = tutor.match_topic(q, T); self.assertEqual(m and m["id"].split("/")[1], want, q)

    def test_worked_examples(self):
        sent = [w for t in tutor.topics() for w in t["worked"]]; ids = [w["id"] for w in build_topics.load_worked()]
        self.assertEqual(sorted(w[2].split("?v=")[1] for w in sent), sorted(ids))
        for i in ids: self.assertTrue((ROOT / f"topics/{i}.md").exists() and (ROOT / f"captions/{i.replace('/', '--')}.vtt").exists(), i)
        said = []; t = next(t for t in tutor.topics() if len(t["worked"]) == 2); s = tutor.Tutor(None, t, None, said.append); s.help(s.qs[0], tutor.WORKED)
        for w in t["worked"]: self.assertIn(w[1], "\n".join(said)); self.assertIn(w[2], "\n".join(said))

    def test_worked_math(self):
        """Recompute the results of every worked example and practice problem."""
        try: import sympy
        except ImportError: self.skipTest("sympy is not installed")
        names = {**vars(sympy), "M": sympy.Matrix, "t": sympy.Symbol("t")}
        for w in build_topics.load_worked(): self.assertTrue(eval(w["K"], names), w["T"])


if __name__ == "__main__": unittest.main()
