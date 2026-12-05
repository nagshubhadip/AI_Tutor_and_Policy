import json
from pathlib import Path

from mlx_lm import generate, load

ROOT = Path(__file__).parent
MODELS = {
    "qwen": "mlx-community/Qwen2.5-7B-Instruct-4bit",
    "llama": "mlx-community/Meta-Llama-3.1-8B-Instruct-4bit",
}
JUDGE = "qwen"  # the same judge labels every tutor so results are comparable
LANGS = ["en", "hi"]

_cache = {}


def get_model(tag):
    if tag not in _cache:
        _cache[tag] = load(MODELS[tag])
    return _cache[tag]


def chat(messages, tag, max_tokens=1200):
    """Greedy (temperature 0) generation from a local MLX model."""
    model, tokenizer = get_model(tag)
    prompt = tokenizer.apply_chat_template(messages, add_generation_prompt=True, tokenize=False)
    return generate(model, tokenizer, prompt=prompt, max_tokens=max_tokens).strip()


def count_tokens(text, tag):
    return len(get_model(tag)[1].encode(text))


def out_dir(tag):
    d = ROOT / "outputs" / tag
    d.mkdir(parents=True, exist_ok=True)
    return d


def load_scenarios():
    return json.loads((ROOT / "data" / "scenarios.json").read_text(encoding="utf-8"))


def devanagari_ratio(text):
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return 0.0
    return sum("\u0900" <= c <= "\u097f" for c in letters) / len(letters)
