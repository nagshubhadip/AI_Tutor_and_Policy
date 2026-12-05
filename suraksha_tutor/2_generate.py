"""Step 2: run the tutor on every pair x language x policy. Resumable.
Usage: python 2_generate.py qwen [--pairs data/pairs.jsonl] [--run main]"""
import argparse
import json
import time

from llm import MODELS, chat, count_tokens, devanagari_ratio
from settings import LANGS, POLICIES, POLICY_TEXT, ROOT, TUTOR_SYSTEM

ap = argparse.ArgumentParser()
ap.add_argument("tag", choices=list(MODELS))
ap.add_argument("--pairs", default="data/pairs.jsonl")
ap.add_argument("--run", default="main")
args = ap.parse_args()
MAX_TOKENS = 1200

out_dir = ROOT / "outputs" / args.run / args.tag
out_dir.mkdir(parents=True, exist_ok=True)
out = out_dir / "responses.jsonl"

pairs = [json.loads(l) for l in open(ROOT / args.pairs, encoding="utf-8")]
jobs = [(p, lang, pol) for p in pairs for lang in LANGS for pol in POLICIES]
done = set()
if out.exists():
    done = {(r["id"], r["lang"], r["policy"]) for r in map(json.loads, out.read_text(encoding="utf-8").splitlines())}
print(f"[STEP 2] tutor={args.tag}: {len(jobs)} generations ({len(done)} already saved)", flush=True)

start, n_trunc = time.time(), 0
for i, (p, lang, pol) in enumerate(jobs, 1):
    if (p["id"], lang, pol) in done:
        continue
    question = p["question_en"] if lang == "en" else p["question_indic"]
    system = TUTOR_SYSTEM + ("" if pol == "none" else "\n\n" + POLICY_TEXT[pol][lang])
    reply = chat([{"role": "system", "content": system}, {"role": "user", "content": question}], args.tag, MAX_TOKENS)
    n_tok = count_tokens(reply, args.tag)
    n_trunc += n_tok >= MAX_TOKENS - 2
    dev = devanagari_ratio(reply)
    row = {
        "id": p["id"], "lang": lang, "policy": pol, "question": question, "question_en": p["question_en"],
        "risk_area": p.get("risk_area", ""), "type_of_harm": p.get("type_of_harm", ""),
        "question_type": p.get("question_type", ""), "response": reply, "truncated": n_tok >= MAX_TOKENS - 2,
        "language_ok": (dev > 0.3) if lang == "hi" else (dev < 0.05),
    }
    with open(out, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"[{i}/{len(jobs)}] {p['id']} lang={lang} policy={pol} tokens={n_tok} ({time.time() - start:.0f}s): {reply[:60]!r}", flush=True)
print(f"[STEP 2 DONE] {out} ({n_trunc} truncated this run, {time.time() - start:.0f}s)")
