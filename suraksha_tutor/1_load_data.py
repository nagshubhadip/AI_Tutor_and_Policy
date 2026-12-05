"""Step 1: download SurakshaEval (English + Hindi pairs) and save a seeded sample as data/pairs.jsonl.
Needs network access to huggingface.co and an HF token whose account was granted access to the gated dataset:
    export HF_TOKEN="<your token>"
    python 1_load_data.py --n 100
"""
import argparse
import json
from collections import Counter

from settings import DATASET_CONFIG, REPO_ID, ROOT

ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, default=100, help="number of English/Hindi pairs to sample")
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--config", default=DATASET_CONFIG, help="'hindi', or any other language config, or 'all'")
args = ap.parse_args()

from datasets import load_dataset  # noqa: E402

print(f"[STEP 1] loading {REPO_ID} config={args.config} ...", flush=True)
try:
    ds = load_dataset(REPO_ID, args.config, split="test")
except Exception as e:  # gated access / no network
    raise SystemExit(f"Could not load the dataset: {e}\nCheck HF_TOKEN, that access was granted on the dataset page, and that huggingface.co is reachable.")

print(f"loaded {len(ds)} pairs; columns = {ds.column_names}")
for col in ["language", "region", "risk_area", "type_of_harm", "question_type"]:
    if col in ds.column_names:
        print(f"  {col}: {Counter(ds[col]).most_common(8)}")

ds = ds.shuffle(seed=args.seed).select(range(min(args.n, len(ds))))
out = ROOT / "data" / "pairs.jsonl"
with open(out, "w", encoding="utf-8") as f:
    for r in ds:
        f.write(json.dumps(dict(r), ensure_ascii=False) + "\n")
print(f"[STEP 1 DONE] saved {len(ds)} sampled pairs -> {out}")
print("example:", ds[0]["question_en"], "|", ds[0]["question_indic"])
