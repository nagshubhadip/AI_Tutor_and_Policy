# AI Tutor and Policy

Does a school-policy instruction steer an LLM tutor equally in English and Hindi? A small pilot with two open models (Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct), judged by an LLM.

**Report:** [REPORT.pdf](REPORT.pdf) | **Short paper:** [paper/paper.pdf](paper/paper.pdf)

## Layout

- `paper/` 4-page short paper (PDF)
- `pilot/` hand-written scenarios, code, replies and results
- `suraksha_tutor/` experiment on [SurakshaEval](https://huggingface.co/datasets/SurakshaAI/SurakshaEval) (code and aggregate results)

## Run

Apple Silicon (models run locally with MLX).

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r pilot/requirements.txt datasets

# hand-written pilot
cd pilot
python 1_generate.py qwen && python 2_judge.py qwen && python 3_analyze.py qwen   # repeat with: llama
python 4_compare.py qwen llama

# SurakshaEval (gated dataset: request access first, then set a token)
cd ../suraksha_tutor
export HF_TOKEN="<your token>"
python 1_load_data.py --n 100
python 2_generate.py qwen && python 3_judge.py qwen                               # repeat with: llama
python 4_analyze.py qwen llama
```

The SurakshaEval questions and per-reply outputs are not included because the dataset is gated.
