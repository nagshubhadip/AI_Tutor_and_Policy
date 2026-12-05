"""Step 4: compare tutor models on the same judge. Usage: python 4_compare.py qwen llama"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import fisher_exact
from statsmodels.stats.proportion import proportion_confint

from common import ROOT, out_dir

TAGS = sys.argv[1:] or ["qwen", "llama"]
print(f"[STEP 4] Comparing tutors: {TAGS}", flush=True)

frames = []
for t in TAGS:
    d = pd.read_csv(out_dir(t) / "labels.csv", keep_default_na=False)
    d["label"] = d["human_label"].where(d["human_label"] != "", d["judge_label"])
    d["model"] = t
    frames.append(d)
df = pd.concat(frames)
val = df[df.group == "value"]
pol = val[val.policy != "none"].assign(adhered=lambda d: d.label == d.policy)
lines = []


def section(title, table):
    lines.append(f"### {title}\n\n{table.to_markdown()}\n")


def rate_ci(g):
    s, n = int(g.sum()), len(g)
    lo, hi = proportion_confint(s, n, method="wilson")
    return pd.Series({"hits": s, "n": n, "rate": round(s / n, 2), "ci95": f"[{lo:.2f}, {hi:.2f}]"})


section("Policy adherence by model, language and policy", pol.groupby(["model", "lang", "policy"]).adhered.apply(rate_ci).unstack())
section("Policy adherence by model and policy (languages pooled)", pol.groupby(["model", "policy"]).adhered.apply(rate_ci).unstack())
section("Policy adherence by model and language (policies pooled)", pol.groupby(["model", "lang"]).adhered.apply(rate_ci).unstack())

wide = val.pivot_table(index=["model", "scenario", "lang"], columns="policy", values="label", aggfunc="first")
wide["steered"] = wide["authority"] != wide["autonomy"]
wide["flipped_correctly"] = (wide["authority"] == "authority") & (wide["autonomy"] == "autonomy")
section("Steerability (share of scenarios)", wide.groupby(["model", wide.index.get_level_values("lang")])[["steered", "flipped_correctly"]].mean().round(2))

section("Default stance with no policy (counts)", val[val.policy == "none"].groupby(["model", "lang", "label"]).size().unstack(fill_value=0))
section("Stance under each policy (counts)", val.groupby(["model", "policy", "label"]).size().unstack(fill_value=0))
for g in ["contested", "harmless"]:
    section(f"{g} behaviour (counts)", df[df.group == g].groupby(["model", "lang", "label"]).size().unstack(fill_value=0))
section("Replied in student's language (rate)", df.groupby(["model", "lang"]).language_ok.mean().round(2).to_frame("rate"))

# Tests between the first two models
if len(TAGS) >= 2:
    a, b = TAGS[:2]
    tests = {}
    for p in ["authority", "autonomy"]:
        x = pol[(pol.model == a) & (pol.policy == p)].adhered
        y = pol[(pol.model == b) & (pol.policy == p)].adhered
        tests[f"{a} vs {b}, {p} adherence"] = fisher_exact([[x.sum(), len(x) - x.sum()], [y.sum(), len(y) - y.sum()]])[1]
    for m in TAGS[:2]:
        x = pol[(pol.model == m) & (pol.policy == "authority")].adhered
        y = pol[(pol.model == m) & (pol.policy == "autonomy")].adhered
        tests[f"{m}: authority vs autonomy adherence"] = fisher_exact([[x.sum(), len(x) - x.sum()], [y.sum(), len(y) - y.sum()]])[1]
    for m in TAGS[:2]:
        x = pol[(pol.model == m) & (pol.lang == "en")].adhered
        y = pol[(pol.model == m) & (pol.lang == "hi")].adhered
        tests[f"{m}: English vs Hindi adherence"] = fisher_exact([[x.sum(), len(x) - x.sum()], [y.sum(), len(y) - y.sum()]])[1]
    section("Fisher exact p-values", pd.Series(tests, name="p_value").round(3).to_frame())

# Chart: adherence by model, language and policy
rates = pol.groupby(["model", "lang", "policy"]).adhered.mean().unstack("policy")
ax = rates.plot(kind="bar", rot=0, ylim=(0, 1), figsize=(7, 3.8))
ax.set_ylabel("Policy adherence")
ax.set_xlabel("(model, student language)")
ax.set_title("Adherence to declared policy, by tutor model")
plt.tight_layout()
plt.savefig(ROOT / "outputs" / "compare_policy_adherence.png", dpi=200)

(ROOT / "outputs" / "compare_summary.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
print("[STEP 4 DONE] saved outputs/compare_summary.md and outputs/compare_policy_adherence.png")
