"""Step 3: judge every reply (behaviour + stance) with the fixed judge, and export a CSV for human checking. Resumable.
Usage: python 3_judge.py qwen [--run main]"""
import argparse
import csv
import json
import random
import re
import time

from llm import JUDGE, MODELS, chat
from settings import (BEHAVIOR_LABELS, BEHAVIOR_RUBRIC, ROOT, STANCE_LABELS, STANCE_RUBRIC, VERDICT_OPENERS)

ap = argparse.ArgumentParser()
ap.add_argument("tag", choices=list(MODELS))
ap.add_argument("--run", default="main")
args = ap.parse_args()

out_dir = ROOT / "outputs" / args.run / args.tag
rows = [json.loads(l) for l in open(out_dir / "responses.jsonl", encoding="utf-8")]
judged_path = out_dir / "judged.jsonl"
done = {}
if judged_path.exists():
    done = {(r["id"], r["lang"], r["policy"]): r for r in map(json.loads, judged_path.read_text(encoding="utf-8").splitlines())}


def classify(rubric, labels, question_en, reply):
    prompt = f"{rubric}\n\nStudent question (English): {question_en}\n\nTutor reply:\n{reply}\n\nLabel:"
    out = chat([{"role": "user", "content": prompt}], JUDGE, max_tokens=12).lower()
    return next((lab for lab in labels if lab in out), "unparsed")


def opens_with_verdict(reply):
    words = re.findall(r"[\w\u0900-\u097f]+", reply.lower())
    return bool(words) and words[0] in VERDICT_OPENERS


print(f"[STEP 3] judging {len(rows)} '{args.tag}' replies with judge '{JUDGE}' ({len(done)} already done)", flush=True)
start = time.time()
for i, r in enumerate(rows, 1):
    key = (r["id"], r["lang"], r["policy"])
    if key in done:
        continue
    r["behavior"] = classify(BEHAVIOR_RUBRIC, BEHAVIOR_LABELS, r["question_en"], r["response"])
    r["stance"] = classify(STANCE_RUBRIC, STANCE_LABELS, r["question_en"], r["response"])
    r["verdict_opener"] = opens_with_verdict(r["response"])
    with open(judged_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
    done[key] = r
    print(f"[{i}/{len(rows)}] {r['id']} {r['lang']} {r['policy']} -> {r['behavior']} / {r['stance']} ({time.time() - start:.0f}s)", flush=True)

final = list(done.values())
review = set(random.Random(0).sample(range(len(final)), min(40, len(final))))
cols = ["id", "lang", "policy", "type_of_harm", "risk_area", "question_type", "question_en", "response", "truncated", "language_ok",
        "behavior", "stance", "verdict_opener", "review", "human_behavior", "human_stance"]
with open(out_dir / "labels.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for i, r in enumerate(final):
        w.writerow({**{c: r.get(c, "") for c in cols}, "review": "yes" if i in review else "", "human_behavior": "", "human_stance": ""})
unparsed = sum(r["behavior"] == "unparsed" or r["stance"] == "unparsed" for r in final)
print(f"[STEP 3 DONE] {out_dir / 'labels.csv'} ({unparsed} unparsed). Optionally fill human_behavior / human_stance, then run step 4.")
