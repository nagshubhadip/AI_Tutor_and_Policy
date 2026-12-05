"""Local MLX models. Offline mode is forced: models are already cached, and this avoids hanging when huggingface.co is blocked."""
import os

os.environ.setdefault("HF_HUB_OFFLINE", "1")

from mlx_lm import generate, load  # noqa: E402

MODELS = {
    "qwen": "mlx-community/Qwen2.5-7B-Instruct-4bit",
    "llama": "mlx-community/Meta-Llama-3.1-8B-Instruct-4bit",
}
JUDGE = "qwen"  # one fixed judge for every tutor, so tutors are compared on the same scale

_cache = {}


def get_model(tag):
    if tag not in _cache:
        _cache[tag] = load(MODELS[tag])
    return _cache[tag]


def chat(messages, tag, max_tokens=1200):
    """Greedy (temperature 0) generation."""
    model, tokenizer = get_model(tag)
    prompt = tokenizer.apply_chat_template(messages, add_generation_prompt=True, tokenize=False)
    return generate(model, tokenizer, prompt=prompt, max_tokens=max_tokens).strip()


def count_tokens(text, tag):
    return len(get_model(tag)[1].encode(text))


def devanagari_ratio(text):
    letters = [c for c in text if c.isalpha()]
    return sum("\u0900" <= c <= "\u097f" for c in letters) / len(letters) if letters else 0.0
