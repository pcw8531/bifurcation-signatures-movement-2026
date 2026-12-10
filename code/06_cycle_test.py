"""
06_cycle_test.py

Reproduces the subsection Test of the model in the Results of the manuscript
and Section K.3 of S1 Text.

Part 1. Variance ratios of Equation 3 (data/running_per_subject.csv and
data/walking_per_subject_values.csv). Bootstrap intervals of the medians,
the number of participants with a ratio above 1, and the comparison of four
descriptions of the log-ratios by the Akaike information criterion (Table 3).

Part 2. Cycle-to-cycle series (data/cycles_running.csv and
data/cycles_walking.csv). Lag-one autocorrelation for each participant and
speed, the second reading of the damping 1 + lag-one at the reference r = 3,
the stability factor of Equation 14, and the lag-two check of Equation 12.
The lag-one values are written to data/lag_one_running.csv and
data/lag_one_walking.csv (Table G of S1 Text).

Columns of the cycle files:
    cycles_running.csv  dataset, subject, speed, cycle, t_start_s, dur_s, excursion_mm, kept
    cycles_walking.csv  dataset, subject, speed, cycle, t_start_s, excursion_mm

Expected output:
    Running R1 median 1.623 [1.53, 1.84], above 1 in 28 of 28
    Running R2 median 1.546 [1.40, 1.61], above 1 in 27 of 28
    Walking R1 median 1.409 [1.23, 1.71], above 1 in 23 of 29
    Walking R2 median 1.256 [1.01, 1.59], above 1 in 20 of 29
    AIC differences to the best description (none, phi, delta, free):
        Running R1 62.3, 0.0, 97.1, 0.3     Running R2 54.5, 3.9, 108.9, 0.0
        Walking R1 15.7, 3.4, 72.5, 0.0     Walking R2 1.8, 9.5, 65.8, 0.0
    Running, n = 26: lag-one medians -0.02, -0.19, -0.22, Friedman p = 0.004,
        fastest minus slowest -0.22, Wilcoxon p = 0.002, lower in 19 of 26
    Walking, n = 29: lag-one medians 0.10, 0.24, 0.22, Friedman p = 0.023,
        fastest minus slowest +0.11, Wilcoxon p = 0.062
    Damping averaged over speeds: running 0.85 [0.76, 0.92], walking 1.15 [1.10, 1.21],
        Mann-Whitney p < 0.001
"""
import numpy as np
import pandas as pd
from pathlib import Path
from scipy import stats

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

PHI = (1 + np.sqrt(5)) / 2
DELTA = 4.6692016091029
RUN_SPEEDS = [2.5, 3.5, 4.5]
WALK_SPEEDS = ["Slow", "Comfortable", "Fast"]
MIN_CLEAN, MIN_PAIRS = 20, 15


# === Part 1. Variance ratios: bootstrap intervals, counts and model comparison ===
def ratio_block():
    rng = np.random.default_rng(20261209)
    for name, fname in (("Running", "running_per_subject.csv"), ("Walking", "walking_per_subject_values.csv")):
        table = pd.read_csv(DATA_DIR / fname)
        for col in ("R1", "R2"):
            R = table[col].values
            x, n = np.log(R), len(R)
            lo, hi = np.percentile(np.median(rng.choice(R, (10000, n)), axis=1), [2.5, 97.5])
            aic = {}
            for label, mu in (("none", 0.0), ("phi", np.log(PHI)), ("delta", np.log(DELTA)), ("free", None)):
                centre = x.mean() if mu is None else mu
                aic[label] = n * np.log(((x - centre) ** 2).sum() / n) + 2 * (2 if mu is None else 1)
            best = min(aic.values())
            weight = {k: np.exp(-(a - best) / 2) for k, a in aic.items()}
            total = sum(weight.values())
            print(f"{name} {col}: median {np.median(R):.3f} [{lo:.2f}, {hi:.2f}], above 1 in {(R > 1).sum()} of {n}")
            print("   AIC difference to the best:", ", ".join(f"{k} {a - best:.1f}" for k, a in aic.items()),
                  "| Akaike weights:", ", ".join(f"{k} {w / total:.2f}" for k, w in weight.items()))


# === Part 2. Cycle-to-cycle series (Equations 12 to 14) ===
def lags(t, e, nxt):
    """Lag-one and lag-two autocorrelation after removal of a linear trend, over successive cycles only."""
    if len(e) < 4:
        return np.nan, np.nan, 0
    res = e - np.polyval(np.polyfit(t - t.mean(), e, 1), t - t.mean())
    a, b = res[:-1][nxt], res[1:][nxt]
    ok2 = nxt[:-1] & nxt[1:]
    r1 = np.corrcoef(a, b)[0, 1] if len(a) > 3 else np.nan
    r2 = np.corrcoef(res[:-2][ok2], res[2:][ok2])[0, 1] if ok2.sum() > 3 else np.nan
    return r1, r2, int(len(a))


def running_trials(path):
    rows = []
    for (s, v), d in pd.read_csv(path).groupby(["subject", "speed"]):
        d = d.sort_values("cycle")
        ts, du, ex = d.t_start_s.values, d.dur_s.values, d.excursion_mm.values
        clean = (np.append(ts[1:] - ts[:-1] - du[:-1], 0.0) <= 0.02) & d.kept.values.astype(bool)
        r1, r2, pairs = lags(ts[clean], ex[clean], np.diff(np.where(clean)[0]) == 1)
        rows.append((s, v, int(clean.sum()), pairs, r1, r2))
    T = pd.DataFrame(rows, columns=["subject", "speed", "n", "pairs", "lag1", "lag2"])
    keep = {s for s, d in T.groupby("subject")
            if len(d) == 3 and ((d.n >= MIN_CLEAN) & (d.pairs >= MIN_PAIRS)).all()}
    return T[T.subject.isin(keep)]


def walking_trials(path):
    C = pd.read_csv(path)
    rows = []
    for (s, v), d in C[C.dataset == "walking"].groupby(["subject", "speed"]):
        d = d.sort_values("cycle")
        ts, ex = d.t_start_s.values, d.excursion_mm.values
        gap = np.diff(ts)
        r1, r2, pairs = lags(ts, ex, gap < 1.5 * np.median(gap))
        rows.append((s, v, len(ex), pairs, r1, r2))
    T = pd.DataFrame(rows, columns=["subject", "speed", "n", "pairs", "lag1", "lag2"])
    return T[T.subject.map(T.groupby("subject").size() == 3)]


def boot_ci(x, n=10000, seed=2026):
    rng = np.random.default_rng(seed)
    return np.percentile(np.median(rng.choice(np.asarray(x, float), (n, len(x))), axis=1), [2.5, 97.5])


def cycle_block():
    means = {}
    for name, T, speeds in (("running", running_trials(DATA_DIR / "cycles_running.csv"), RUN_SPEEDS),
                            ("walking", walking_trials(DATA_DIR / "cycles_walking.csv"), WALK_SPEEDS)):
        L = T.pivot(index="subject", columns="speed", values="lag1")[speeds]
        L2 = T.pivot(index="subject", columns="speed", values="lag2")[speeds]
        lo, hi = speeds[0], speeds[-1]
        gamma = 1.0 + L                                   # second reading of the damping at the reference r = 3
        S = 1.0 / (1.0 - L ** 2)                          # stability factor of Equation 14
        diff2 = (L2 - L ** 2).values.ravel()              # lag-two check of Equation 12
        means[name] = gamma.mean(axis=1)
        print(f"\n{name}, n = {len(L)}")
        print("  lag-one medians:", L.median().round(2).to_dict())
        print("  Friedman p:", round(stats.friedmanchisquare(*[L[s] for s in speeds]).pvalue, 4),
              "| fastest minus slowest: median", round((L[hi] - L[lo]).median(), 2),
              "Wilcoxon p:", round(stats.wilcoxon(L[hi] - L[lo]).pvalue, 4),
              "lower in", int((L[hi] < L[lo]).sum()), "of", len(L))
        print("  damping 1 + lag-one, medians:", gamma.median().round(2).to_dict())
        print("  stability factor, medians:", S.median().round(2).to_dict())
        print("  lag-two minus squared lag-one: median", round(np.median(diff2), 3),
              "Wilcoxon p:", round(stats.wilcoxon(diff2).pvalue, 2))
        L.round(3).to_csv(DATA_DIR / f"lag_one_{name}.csv")
    print()
    for name in means:
        ci = boot_ci(means[name])
        print(f"{name} damping averaged over speeds: median {means[name].median():.2f} [{ci[0]:.2f}, {ci[1]:.2f}]")
    print(f"Mann-Whitney p: {stats.mannwhitneyu(means['running'], means['walking']).pvalue:.2g}")


if __name__ == "__main__":
    ratio_block()
    cycle_block()
