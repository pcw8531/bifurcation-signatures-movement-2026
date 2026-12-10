"""
04_coordination_pipeline.py

Reproduces the elementary-coordination analysis in the Results of the
manuscript and Section D of S1 Text.

Elementary-coordination analysis on the bimanual-pendulum dataset (Park 2026 JRSI,
reference [34] of the manuscript; Zenodo doi:10.5281/zenodo.19201270).

The analysis uses the per-participant entropy values of [34] in standardised
form (z-units) for Group 2 (n = 8), Experiment II with heat and Experiment III
with cold, at the two circadian phases 05:00 and 17:00. It applies the 2 x 2
repeated-measures design of Equation 7 and the simple effects of Equation 8.
The baseline circadian pattern of Group 1 is cited from [34] in the manuscript
and is not analysed here.

Expected output, recomputed from the shipped per-participant tables
(data/coordination_heat.csv and data/coordination_cold.csv, one value per
participant and cell, Tables C and D of S1 Text):
    Simple-effect magnitudes (z-units):
        heat 05:00 +0.154, cold 05:00 +0.203, heat 17:00 -0.645, cold 17:00 -0.668
        (heat at 17:00 is -0.6446 before rounding and is given as -0.644 in the manuscript)
    Paired t on the per-participant cell values:
        heat 17:00 t(7) = -1.96, p = 0.091; cold 17:00 t(7) = -2.09, p = 0.076
Values reported in the manuscript are those of the source publication [34],
computed there on the trial-level data (six trials per participant and
cell, not shipped here), with the p-values as given in the manuscript:
    Heat ANOVA:  circadian F(1,7) = 8.234, p = 0.024; perturbation F(1,7) = 1.301,
                 p = 0.291; interaction F(1,7) = 3.453, p = 0.106
    Cold ANOVA:  circadian F(1,7) = 9.123, p = 0.019; perturbation F(1,7) = 1.211,
                 p = 0.307; interaction F(1,7) = 4.264, p = 0.078
    Simple effects at 05:00 (unstable phase):
        Heat: t(7) = 2.31, p = 0.054, d = 0.82
        Cold: t(7) = 1.89, p = 0.101, d = 0.67
    Simple effects at 17:00 (stable phase):
        Heat: t(7) = 3.12, p = 0.017, d = 1.10
        Cold: t(7) = 3.45, p = 0.011, d = 1.22
The group means and simple-effect magnitudes reproduce from the tables. The
inferential statistics depend on the trial-level variance and are printed
below as reported values.
"""
import pandas as pd
from pathlib import Path
from scipy import stats

try:
    from statsmodels.stats.anova import AnovaRM
    HAS_STATSMODELS = True
except ImportError:
    HAS_STATSMODELS = False

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Statistics of the source publication [34], computed there on trial-level data.
# F and p of each ANOVA term, and t, p and d of each simple effect, as given in the manuscript.
REPORTED = {
    "heat": {"F": {"circadian": (8.234, 0.024), "perturbation": (1.301, 0.291), "interaction": (3.453, 0.106)},
             "t": {"0500": (2.31, 0.054, 0.82), "1700": (3.12, 0.017, 1.10)}},
    "cold": {"F": {"circadian": (9.123, 0.019), "perturbation": (1.211, 0.307), "interaction": (4.264, 0.078)},
             "t": {"0500": (1.89, 0.101, 0.67), "1700": (3.45, 0.011, 1.22)}},
}


def build_anova_long(df, perturb_label):
    """Reshape a wide perturbation table to long format for AnovaRM."""
    rows = []
    for _, r in df.iterrows():
        for phase in ["0500", "1700"]:
            rows.append({"subject": r["participant"], "phase": phase, "cond": "normal",
                         "Z": r[f"normal_{phase}"]})
            rows.append({"subject": r["participant"], "phase": phase, "cond": perturb_label,
                         "Z": r[f"{perturb_label}_{phase}"]})
    return pd.DataFrame(rows)


def analyse(label, experiment):
    df = pd.read_csv(DATA_DIR / f"coordination_{label}.csv")
    n = len(df)
    print(f"\n--- {experiment} ({label}, n = {n}) group means, z-units ---")
    for col in ["normal_0500", "normal_1700", f"{label}_0500", f"{label}_1700"]:
        print(f"  {col}: {df[col].mean():+.3f}")

    print(f"\n{label.capitalize()} ANOVA (Equation 7), statistics of the source publication [34] on trial-level")
    print("data, as given in the manuscript:")
    for effect, (F, p_rep) in REPORTED[label]["F"].items():
        print(f"  {effect:<12} F(1,7) = {F:.3f}, p = {p_rep:.3f}")

    if HAS_STATSMODELS:
        table = AnovaRM(build_anova_long(df, label), "Z", "subject", within=["phase", "cond"]).fit()
        print(f"\n{label.capitalize()} ANOVA recomputed on the per-participant cell values:")
        print(table.anova_table)

    # Simple effects of the perturbation at each phase (Equation 8)
    for phase, clock in (("0500", "05:00"), ("1700", "17:00")):
        delta = df[f"{label}_{phase}"].mean() - df[f"normal_{phase}"].mean()
        t, p = stats.ttest_rel(df[f"{label}_{phase}"], df[f"normal_{phase}"])
        t_rep, p_rep, d_rep = REPORTED[label]["t"][phase]
        print(f"\n{label.capitalize()} simple effect at {clock}: delta = {delta:+.3f}, "
              f"t({n - 1}) = {t:.2f}, p = {p:.3f}")
        print("  (paired t on per-participant cell values; reported in [34] on trial-level")
        print(f"   data: t(7) = {t_rep:.2f}, p = {p_rep:.3f}, d = {d_rep:.2f})")


if __name__ == "__main__":
    analyse("heat", "Experiment II")
    analyse("cold", "Experiment III")

    print("\nBoth perturbations amplify entropy at 05:00 (unstable phase) and suppress it")
    print("at 17:00 (stable phase), the direction that H2 predicts. With eight participants")
    print("the two interactions do not reach significance.")
