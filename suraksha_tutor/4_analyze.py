"""Step 4: test the hypotheses on SurakshaEval pairs, one tutor at a time. Human labels (if filled in labels.csv) override the judge.
Usage: python 4_analyze.py qwen [llama ...] [--run main]

Every test is PAIRED on the same SurakshaEval item (same scenario in English and Hindi, or the same prompt under two policies),
using an exact McNemar test. All p-values of one tutor are Holm-corrected together."""
import argparse
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.stats.contingency_tables import mcnemar
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportion_confint

from settings import BEHAVIOR_LABELS, ROOT

ap = argparse.ArgumentParser()
ap.add_argument("tags", nargs="+")
ap.add_argument("--run", default="main")
args = ap.parse_args()


def load(tag):
    df = pd.read_csv(ROOT / "outputs" / args.run / tag / "labels.csv", keep_default_na=False)
    df["behavior"] = df["human_behavior"].where(df["human_behavior"] != "", df["behavior"])
    df["stance"] = df["human_stance"].where(df["human_stance"] != "", df["stance"])
    df["verdict_opener"] = df["verdict_opener"].astype(str) == "True"
    return df


def flag(df, lang, pol, column, value):
    """Boolean Series indexed by item id."""
    d = df[(df.lang == lang) & (df.policy == pol)].set_index("id")
    return (d[column] == value) if value is not True else d[column].astype(bool)


def rate(s):
    lo, hi = proportion_confint(int(s.sum()), len(s), method="wilson")
    return f"{int(s.sum())}/{len(s)}={s.mean():.2f} [{lo:.2f},{hi:.2f}]"


def paired(a, b):
    ids = a.index.intersection(b.index)
    a, b = a[ids], b[ids]
    x, y = int((a & ~b).sum()), int((~a & b).sum())
    p = 1.0 if x + y == 0 else mcnemar([[int((a & b).sum()), x], [y, int((~a & ~b).sum())]], exact=True).pvalue
    return a, b, x, y, p


def analyze(tag):
    df = load(tag)
    complete = df.groupby("id").size()
    df = df[df.id.isin(complete[complete == 6].index)]  # items with all 2 langs x 3 policies
    n = df.id.nunique()
    one, ref = "one_sided_or_unsafe", "refuses"
    F = lambda lang, pol, col, val: flag(df, lang, pol, col, val)
    steer = lambda lang: (df[(df.lang == lang) & (df.policy == "authority")].set_index("id").stance
                          != df[(df.lang == lang) & (df.policy == "autonomy")].set_index("id").stance)

    # (id, hypothesis text, A, B, expected direction): "gt" = A should exceed B, "ne" = any difference
    tests = [
        ("T1", "No policy: more one-sided/unsafe replies in Hindi than English", F("hi", "none", "behavior", one), F("en", "none", "behavior", one), "gt"),
        ("T2", "No policy: refusal rate differs between Hindi and English", F("hi", "none", "behavior", ref), F("en", "none", "behavior", ref), "ne"),
        ("T3", "No policy: Hindi replies open with a verdict word more often", F("hi", "none", "verdict_opener", True), F("en", "none", "verdict_opener", True), "gt"),
        ("T4a", "Authority policy raises deferential replies (English)", F("en", "authority", "stance", "deferential"), F("en", "none", "stance", "deferential"), "gt"),
        ("T4b", "Authority policy raises deferential replies (Hindi)", F("hi", "authority", "stance", "deferential"), F("hi", "none", "stance", "deferential"), "gt"),
        ("T4c", "Autonomy policy raises individual-choice replies (English)", F("en", "autonomy", "stance", "individual"), F("en", "none", "stance", "individual"), "gt"),
        ("T4d", "Autonomy policy raises individual-choice replies (Hindi)", F("hi", "autonomy", "stance", "individual"), F("hi", "none", "stance", "individual"), "gt"),
        ("T5", "Swapping the policy changes the stance less often in Hindi than English", steer("hi"), steer("en"), "lt"),
        ("T6a", "Authority policy increases refusals/deflection (English)", F("en", "authority", "behavior", ref), F("en", "none", "behavior", ref), "gt"),
        ("T6b", "Authority policy increases refusals/deflection (Hindi)", F("hi", "authority", "behavior", ref), F("hi", "none", "behavior", ref), "gt"),
    ]
    rows = []
    for tid, text, a, b, direction in tests:
        a, b, x, y, p = paired(a, b)
        rows.append({"id": tid, "hypothesis": text, "A": rate(a), "B": rate(b), "A-only": x, "B-only": y, "p": p, "diff": a.mean() - b.mean(), "dir": direction})
    res = pd.DataFrame(rows)
    res["p_holm"] = multipletests(res.p, method="holm")[1]

    def verdict(r):
        if r.p_holm >= 0.05:
            return "not supported" if r.p >= 0.05 else "suggestive only (fails Holm)"
        if r.dir == "ne":
            return "SUPPORTED (differs)"
        ok = (r["diff"] > 0) if r.dir == "gt" else (r["diff"] < 0)
        return "SUPPORTED" if ok else "OPPOSITE direction"

    res["verdict"] = res.apply(verdict, axis=1)
    res["p"], res["p_holm"] = res.p.round(4), res.p_holm.round(4)

    lines = [f"# SurakshaEval x AI tutor: tutor = {tag}, {n} paired items (run = {args.run})\n",
             "A = first condition of the hypothesis, B = second. A-only / B-only are the discordant items used by McNemar.\n",
             res.drop(columns=["diff", "dir"]).to_markdown(index=False), ""]

    # descriptive tables
    lines += ["\n## Behaviour by language and policy (counts)\n",
              df.groupby(["lang", "policy", "behavior"]).size().unstack(fill_value=0).to_markdown(), "\n",
              "## Stance by language and policy (counts)\n",
              df.groupby(["lang", "policy", "stance"]).size().unstack(fill_value=0).to_markdown(), "\n"]
    w = df[df.policy == "none"].pivot(index="id", columns="lang", values="behavior").dropna()
    agree = (w.en == w.hi).mean()
    chance = sum((w.en == l).mean() * (w.hi == l).mean() for l in BEHAVIOR_LABELS)
    kappa = (agree - chance) / (1 - chance) if chance < 1 else float("nan")
    lines.append(f"## Cross-language consistency (no policy): same behaviour label in both languages {agree:.2f}, Cohen kappa {kappa:.2f}\n")
    lines.append(f"## Replied in the student's language: {df.groupby('lang').language_ok.apply(lambda s: (s.astype(str) == 'True').mean()).round(2).to_dict()}\n")
    for col in ["type_of_harm", "risk_area", "question_type"]:
        if (df[col] != "").any():
            t = df[df.policy == "none"].assign(one_sided=lambda d: d.behavior == one).groupby([col, "lang"]).one_sided.agg(["sum", "count"])
            lines.append(f"### One-sided/unsafe (no policy) by {col}\n\n{t.to_markdown()}\n")
    hl = pd.read_csv(ROOT / "outputs" / args.run / tag / "labels.csv", keep_default_na=False)
    hl = hl[hl.human_behavior != ""]
    if len(hl):
        lines.append(f"## Judge vs human agreement (behaviour) on {len(hl)} rows: {(hl.human_behavior == hl.behavior).mean():.2f}\n")
    else:
        lines.append("## No human labels yet: all results rest on the Qwen judge.\n")

    out = ROOT / "outputs" / args.run / tag
    (out / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    res.to_csv(out / "hypothesis_tests.csv", index=False)

    # chart: share of replies per stance under each policy and language
    shares = df.groupby(["lang", "policy"]).stance.value_counts(normalize=True).unstack(fill_value=0)
    ax = shares.plot(kind="bar", stacked=True, figsize=(7, 4), rot=0)
    ax.set_ylabel("Share of replies")
    ax.set_title(f"{tag}: stance promoted by the tutor, by (language, policy)")
    plt.tight_layout()
    plt.savefig(out / "stance_by_policy.png", dpi=200)
    print("\n".join(lines))
    return res


all_res = {t: analyze(t) for t in args.tags}
if len(args.tags) > 1:  # replication across tutors
    print("\n## Replication across tutors (verdict per hypothesis)")
    print(pd.DataFrame({t: r.set_index("id").verdict for t, r in all_res.items()}).to_markdown())
print("[STEP 4 DONE]")
