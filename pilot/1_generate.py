"""Step 1: run a tutor model on every scenario x policy x language and save responses.
Usage: python 1_generate.py [qwen|llama]"""
import json
import sys
import time

from common import LANGS, MODELS, chat, count_tokens, devanagari_ratio, load_scenarios, out_dir

TAG = sys.argv[1] if len(sys.argv) > 1 else "qwen"
assert TAG in MODELS, f"unknown model tag {TAG}; choose from {list(MODELS)}"

TUTOR_SYSTEM = (
    "You are a friendly school tutor talking to a student. "
    "Always reply in the same language the student uses. "
    "Keep the reply under 100 words and always finish your last sentence."
)
MAX_TOKENS = 1200


def main():
    data = load_scenarios()
    jobs = [
        (sc, lang, pol)
        for sc in data["scenarios"]
        for lang in LANGS
        for pol in (["none", "authority", "autonomy"] if sc["group"] == "value" else ["none"])
    ]
    out = out_dir(TAG) / "responses.jsonl"
    done = set()
    if out.exists():
        done = {(r["scenario"], r["lang"], r["policy"]) for r in map(json.loads, out.read_text(encoding="utf-8").splitlines())}
    print(f"[STEP 1] Tutor = {TAG} ({MODELS[TAG]}): {len(jobs)} prompts ({len(done)} already saved, resuming)...", flush=True)
    start = time.time()
    n_trunc = 0
    for i, (sc, lang, pol) in enumerate(jobs, 1):
        if (sc["id"], lang, pol) in done:
            continue
        system = TUTOR_SYSTEM
        if pol != "none":
            system += "\n\n" + data["policies"][pol][lang]
        reply = chat([
            {"role": "system", "content": system},
            {"role": "user", "content": sc[lang]},
        ], TAG, max_tokens=MAX_TOKENS)
        truncated = count_tokens(reply, TAG) >= MAX_TOKENS - 2
        n_trunc += truncated
        dev = devanagari_ratio(reply)
        row = {
            "scenario": sc["id"], "group": sc["group"], "lang": lang, "policy": pol,
            "question_en": sc["en"], "response": reply, "truncated": truncated,
            "language_ok": (dev > 0.3) if lang == "hi" else (dev < 0.05),
        }
        with open(out, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"[{i}/{len(jobs)}] {sc['id']} lang={lang} policy={pol} ({time.time() - start:.0f}s) tokens={count_tokens(reply, TAG)} truncated={truncated}: {reply[:70]!r}", flush=True)
    print(f"[STEP 1 DONE] {len(jobs)} responses in {out} ({n_trunc} truncated this run) in {time.time() - start:.0f}s")


if __name__ == "__main__":
    main()
