"""
07_model_check.py

Reproduces Section K.4 of S1 Text.

Simulation check of the local analysis of the damped logistic map
(Equations 12 and 13 of the manuscript). The damped map of Equation 11 is
iterated with a small additive disturbance, and the variance, the lag-one
and the lag-two autocorrelation of the simulated series are compared with
the values that Equations 12 and 13 give.

Expected output: the simulated variance agrees with Equation 13 within
1 percent and the autocorrelations within 0.003 at all six parameter pairs.
"""
import numpy as np

rng = np.random.default_rng(20261209)

def simulate(r, gamma, sigma, n=400000):
    """Damped map of Equation 11 with an additive disturbance of standard deviation sigma."""
    x = 1.0 - (1.0 + gamma) / r
    out = np.empty(n)
    e = rng.normal(0.0, sigma, n)
    for i in range(n):
        x = r * x * (1.0 - x) - gamma * x + e[i]
        out[i] = x
    y = out[1000:] - out[1000:].mean()
    return y.var(), np.corrcoef(y[:-1], y[1:])[0, 1], np.corrcoef(y[:-2], y[2:])[0, 1]

sigma = 0.002
for r, gamma in ((3.0, 1.06), (3.0, 1.31), (3.0, 0.80), (3.0, 0.30), (3.4, 0.60), (2.6, 0.00)):
    mu = 2.0 + gamma - r
    var, r1, r2 = simulate(r, gamma, sigma)
    print(f"r = {r:.1f}, gamma = {gamma:.2f}: variance / sigma^2 = {var / sigma ** 2:.3f} "
          f"(Equation 13: {1.0 / (1.0 - mu ** 2):.3f}), lag-one = {r1:+.3f} (theory {mu:+.3f}), "
          f"lag-two = {r2:+.3f} (theory {mu ** 2:+.3f})")
