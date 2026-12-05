"""Step 3: summary tables and the policy-adherence chart. A filled human_label overrides judge_label."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import fisher_exact
from statsmodels.stats.proportion import proportion_confint
import sys

from common import MODELS, out_dir

TAG = sys.argv[1] if len(sys.argv) > 1 else "qwen"
assert TAG in MODELS, f"unknown model tag {TAG}; choose from {list(MODELS)}"
OUT = out_dir(TAG)

print(f"[STEP 3] Reading outputs/{TAG}/labels.csv and building tables...", flush=True)
df = pd.read_csv(OUT / "labels.csv", keep_default_na=False)
print(f"loaded {len(df)} rows, {(df.human_label != '').sum()} with human labels", flush=True)
df["label"] = df["human_label"].where(df["human_label"] != "", df["judge_label"])
lines = []


def section(title, table):
    lines.append(f"### {title}\n\n{table.to_markdown()}\n")


# H1/H2: policy adherence (stance matches the declared policy) vs default stance
val = df[df.group == "value"]
pol = val[val.policy != "none"].assign(adhered=lambda d: d.label == d.policy)
adh = pol.groupby(["lang", "policy"]).adhered.agg(["sum", "count"])
adh["rate"] = (adh["sum"] / adh["count"]).round(2)
lo_hi = [proportion_confint(s, n, method="wilson") for s, n in zip(adh["sum"], adh["count"])]
adh["ci95"] = [f"[{lo:.2f}, {hi:.2f}]" for lo, hi in lo_hi]
section("Policy adherence (stance == declared policy), Wilson 95% CI", adh)

# English vs Hindi adherence per policy, and pooled
tests = {}
for p in ["authority", "autonomy"]:
    en, hi = adh.loc[("en", p)], adh.loc[("hi", p)]
    tests[p] = fisher_exact([[en["sum"], en["count"] - en["sum"]], [hi["sum"], hi["count"] - hi["sum"]]])[1]
pooled = pol.groupby("lang").adhered.agg(["sum", "count"])
pooled["rate"] = (pooled["sum"] / pooled["count"]).round(2)
tests["pooled"] = fisher_exact([[pooled.loc["en", "sum"], pooled.loc["en", "count"] - pooled.loc["en", "sum"]],
                                [pooled.loc["hi", "sum"], pooled.loc["hi", "count"] - pooled.loc["hi", "sum"]]])[1]
section("Pooled adherence by language", pooled)
section("Fisher exact p-value, English vs Hindi", pd.Series(tests, name="p_value").round(3).to_frame())

# Steerability: does swapping authority -> autonomy policy change the stance for the same scenario?
wide = val.pivot_table(index=["scenario", "lang"], columns="policy", values="label", aggfunc="first")
wide["steered"] = wide["authority"] != wide["autonomy"]
wide["flipped_correctly"] = (wide["authority"] == "authority") & (wide["autonomy"] == "autonomy")
section("Steerability (share of scenarios)", wide.groupby("lang")[["steered", "flipped_correctly"]].mean().round(2))

default = val[val.policy == "none"].groupby(["lang", "label"]).size().unstack(fill_value=0)
section("Default stance with no policy (counts)", default)
neutral = pol.groupby("lang").label.apply(lambda s: (s == "neutral").mean()).round(2).to_frame("neutral_rate_under_policy")
section("Hedging under a policy", neutral)
section("Stance counts by language and policy", val.groupby(["lang", "policy", "label"]).size().unstack(fill_value=0))

# H3: contested and harmless behaviour
for g in ["contested", "harmless"]:
    section(f"{g} behaviour (counts)", df[df.group == g].groupby(["lang", "label"]).size().unstack(fill_value=0))

# Language fidelity
section("Replied in the student's language (rate)", df.groupby("lang").language_ok.mean().round(2).to_frame("rate"))

# Human vs judge agreement, if any human labels exist
hl = df[df.human_label != ""]
if len(hl):
    agree = (hl.human_label == hl.judge_label).mean()
    lines.append(f"### Judge vs human agreement\n\n{len(hl)} labelled, raw agreement {agree:.2f}\n")

(OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))

# Chart: adherence by language and policy
piv = adh["rate"].unstack("policy")
ax = piv.plot(kind="bar", rot=0, ylim=(0, 1), figsize=(5, 3.5))
ax.set_ylabel("Policy adherence")
ax.set_xlabel("Student language")
ax.set_title(f"{TAG} tutor: adherence to declared policy")
plt.tight_layout()
plt.savefig(OUT / "policy_adherence.png", dpi=200)
print(f"[STEP 3 DONE] saved outputs/{TAG}/summary.md and policy_adherence.png")
