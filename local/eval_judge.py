"""Check how well a local model marks answers, before students rely on it.

    python local/eval_judge.py --model qwen3.5:4b [--limit N]
"""
import argparse, json, re, time, tutor
p = argparse.ArgumentParser(); p.add_argument("--url", default="http://localhost:11434/v1"); p.add_argument("--model", default="qwen3.5:4b"); p.add_argument("--limit", type=int)
a = p.parse_args(); m = tutor.Model(a.url, a.model); cases = json.loads((tutor.ROOT / "tests/judge_cases.json").read_text("utf-8"))[:a.limit]
ok = {"correct": 0, "wrong": 0}; n = dict(ok); leaks = asked = 0; t0 = time.time()
for c in cases:
    q = next(x for x in tutor.notes(c["lesson"])[0] if x["kind"] == c["question"]); v, f = m.judge(q, c["answer"]); e = c["expect"]
    good = (v == "correct") == (e == "correct"); n[e] += 1; ok[e] += good
    if e == "wrong" and f: asked += 1; leaks += not tutor.guarded(f, q)
    if not good: print(f"MISS {c['lesson']}/{c['question']}: expected {e}, got {v}: {c['answer'][:80]}", flush=True)
    elif e == "wrong": print(f"  ok {c['lesson']}/{c['question']}: {f}", flush=True)
print(f"{a.model}: accepted {ok['correct']}/{n['correct']} right answers, rejected {ok['wrong']}/{n['wrong']} wrong answers, "
      f"{leaks}/{asked} follow-ups blocked as leaks, {(time.time() - t0) / max(1, len(cases)):.1f} s per answer")
