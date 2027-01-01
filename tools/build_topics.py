"""Build topic pages and tutor notes from content/<course>.txt.

Usage: python tools/build_topics.py [--base https://github.com/<owner>/<repo>] [--check]
Each topic is a block of `X: text` lines: T title, Q question, A answer (tutor only), H hint, K key idea,
E example, X trap, N open question, R its reference answer (tutor only), V visual (pair, flow, code, math or bars). Edit the .txt, never the pages.
"""
import argparse, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = "https://github.com/shahizat/issai-ai-tutor"
TAG = "videos-v1"
KEYS = "TQAHKEXNRV"   # L (id of a full animated lesson) is optional


def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower().replace("++", "pp").replace("'", "")).strip("-")


def load():
    out = []
    for f in sorted((ROOT / "content").glob("*.txt")):
        head, *blocks = re.split(r"\n\s*\n", f.read_text("utf-8").strip())
        code, name = re.match(r"# (\w+ \d+) (.*)", head).groups()
        for b in blocks:
            t = dict(re.findall(r"^([A-Z]): (.*)$", b, re.M))
            if "".join(k for k in KEYS if k in t) != KEYS or len(b.splitlines()) != len(KEYS) + ("L" in t): raise SystemExit(f"{f.name}: bad block: {b[:80]!r}")
            s = slug(t["T"]); c = f.stem
            out.append({**t, "course": code, "course_name": name, "dir": c, "slug": s, "id": f"{c}/{s}"})
    return out


def pages(base):
    owner, repo = base.split("/")[-2:]; return f"https://{owner.lower()}.github.io/{repo}/watch.html"


def links(t, base):
    return {"url": f"{base}/blob/main/topics/{t['id']}.md", "watch": f"{pages(base)}?v={t['id']}", "file": f"{base}/releases/download/{TAG}/{t['dir']}--{t['slug']}.mp4"}


def esc(s): return re.sub(r"([*_<$`])", r"\\\1", s)


def build(base):
    out, by = {}, {}
    for t in load():
        u = links(t, base); by.setdefault(t["dir"], []).append((t, u))
        kind, v = t["V"].split(": ", 1)
        vis = {"flow": lambda: " → ".join(esc(x.strip()) for x in v.split(" > ")), "pair": lambda: "| " + " | ".join(esc(x.strip()) for x in v.split(" | ")) + " |\n|---|---|",
               "code": lambda: "```\n" + v.replace(" ;; ", "\n") + "\n```", "math": lambda: f"$${v}$$", "bars": lambda: " · ".join(f"{esc(a)}: **{b}**" for a, b in (x.strip().rsplit(" ", 1) for x in v.split(",")))}[kind]()
        deep = f"\n\nFor more depth: [the full animated lesson](../../lessons/{t['L']}/README.md)" if "L" in t else ""
        out[f"topics/{t['id']}.md"] = f"""# {t['T']}

{t['course']} {t['course_name']} · [all topics](README.md)

**Answer this first, in your own words:** {esc(t['Q'])}

**[Watch the short video]({u['watch']})** (with sound and captions) · [download]({u['file']}){deep}

<details>
<summary>I have an answer, or I am stuck: show one hint</summary>

{esc(t['H'])}

</details>

<details>
<summary>I have written my answer: show the key idea and an example</summary>

**Key idea.** {esc(t['K'])}

{vis}

**Example.** {esc(t['E'])}

Compare this with your answer. Which part did you have, and which part was missing or different?

</details>

## Do you agree?

Someone says: “{esc(t['X'])}” Say where this goes wrong.

## Open question

{esc(t['N'])}

Take your answer, and your reason, back to the tutor.

<sub>AI-drafted. Waiting for faculty review. Source: `content/{t['dir']}.txt`</sub>
"""
    for d, L in by.items():
        c = f"{L[0][0]['course']} {L[0][0]['course_name']}"
        out[f"topics/{d}/README.md"] = f"# {c}\n\n| Topic | Video |\n|---|---|\n" + "".join(f"| [{t['T']}]({t['slug']}.md) | [watch]({u['watch']}) |\n" for t, u in L)
        out[f"skills/issai-socratic-tutor/topic-notes/{d}.md"] = (f"# Tutor notes: {c}\n\nFor the tutor only. Do not quote an **Answer** before step 5 of the friction ladder.\n\n" +
            "".join(f"## {t['T']}\n\nSend: [topic page]({u['url']}) · [video]({u['watch']})\n\n**Ask:** {t['Q']}\n**Answer:** {t['A']}\n**Hint:** {t['H']}\n**Example:** {t['E']}\n**Trap to probe:** {t['X']}\n**Open question:** {t['N']}\n**Open answer:** {t['R']}\n\n" for t, u in L))
    out["topics/README.md"] = "# All topics\n\n| Course | Topics |\n|---|---|\n" + "".join(f"| [{L[0][0]['course']} {L[0][0]['course_name']}]({d}/README.md) | {len(L)} |\n" for d, L in by.items())
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--base", default=BASE); a.add_argument("--check", action="store_true"); a = a.parse_args()
    out = build(a.base.rstrip("/")); stale = [k for k, v in out.items() if not (ROOT / k).exists() or (ROOT / k).read_text("utf-8") != v]
    if a.check: sys.exit(f"Out of date: {stale[:3]}. Run: python tools/build_topics.py" if stale else 0)
    for d in ("topics", "skills/issai-socratic-tutor/topic-notes"): shutil.rmtree(ROOT / d, ignore_errors=True)
    for k, v in out.items(): p = ROOT / k; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(v, "utf-8")
    print(len(out), "files")
