"""Separate participant-score marginals. No cross-outcome row linkage."""
from collections import Counter
from math import comb, exp, lgamma, sqrt

import numpy as np
import pandas as pd
from scipy import optimize, stats

from .process_data import CONFIG, D, L, GROUP_SIZE, TARGETS, FOILS

B = CONFIG["analysis"]["draws"]
SEED = CONFIG["analysis"]["seed"]
ITEMS = {"direction": len(D), "landmark": len(L)}


def exact(x, y):
    """Inclusive two-sided and MAP-greater tails under balanced assignment."""
    scores = np.concatenate([x, y])
    n = len(x)
    if not n or n != len(y) or scores.ndim != 1 or scores.dtype.kind not in "iu":
        raise ValueError("Expected two equal nonempty integer samples")
    # Descending sizes prevent reuse. Each tied observation adds its own choices.
    ways = [Counter({0: 1})] + [Counter() for _ in range(n)]
    for i, value in enumerate(scores.tolist()):
        for k in range(min(i + 1, n), 0, -1):
            for subtotal, count in ways[k - 1].items():
                ways[k][subtotal + value] += count
    denominator = comb(2*n, n)
    if sum(ways[n].values()) != denominator:
        raise ArithmeticError("Assignment count mismatch")
    total = sum(scores.tolist())
    observed = 2*sum(scores[:n].tolist()) - total
    two = upper = 0
    for subtotal, count in ways[n].items():
        contrast = 2*subtotal - total
        if abs(contrast) >= abs(observed):
            two += count
        if contrast >= observed:
            upper += count
    return two / denominator, upper / denominator


def holm(p):
    values = np.asarray(p, dtype=float)
    if values.shape != (2,) or not np.all((0 <= values) & (values <= 1)):
        raise ValueError("Expected two valid primary probabilities")
    order = np.argsort(values)
    adjusted = np.empty(2)
    adjusted[order] = np.minimum(1, np.maximum.accumulate(values[order]*[2, 1]))
    return adjusted


def hedges(x, y):
    """Exact gamma correction for the pooled sample SD, last axis."""
    nx, ny = x.shape[-1], y.shape[-1]
    df = nx + ny - 2
    j = exp(lgamma(df/2) - lgamma((df-1)/2)) / sqrt(df/2)
    variance = ((nx-1)*x.var(-1, ddof=1) + (ny-1)*y.var(-1, ddof=1))/df
    if np.any(variance == 0):
        raise ValueError("Undefined standardized contrast at zero pooled variance")
    return j*(x.mean(-1) - y.mean(-1))/np.sqrt(variance)


def leave_one_out(x, y):
    """Delete one observation from one arm of a single outcome at a time."""
    return np.r_[(x.sum()-x)/(len(x)-1) - y.mean(),
                 x.mean() - (y.sum()-y)/(len(y)-1)]


def compare(d):
    rng = np.random.default_rng(SEED)
    rows = []
    for name, width in ITEMS.items():
        x, y = [d.loc[d.group == group, name].to_numpy() for group in ("MAP", "TBT")]
        scale = 100 / width
        a, b = [rng.choice(z, (B, len(z))) for z in (x, y)]
        low, high = np.percentile((a.mean(1)-b.mean(1))*scale, [2.5, 97.5])
        gl, gh = np.percentile(hedges(a, b), [2.5, 97.5])
        bca = stats.bootstrap(
            (x, y), lambda u, v, axis: (u.mean(axis)-v.mean(axis))*scale,
            n_resamples=B, method="BCa", random_state=SEED
        ).confidence_interval
        loo = leave_one_out(x, y)*scale
        p, upper = exact(x, y)
        rows.append(dict(
            outcome=name, MAP_n=len(x), TBT_n=len(y), MAP_correct=x.sum(),
            TBT_correct=y.sum(), trials_per_group=len(x)*width,
            MAP_pct=x.mean()*scale, TBT_pct=y.mean()*scale,
            MAP_sd=x.std(ddof=1)*scale, TBT_sd=y.std(ddof=1)*scale,
            difference_pp=(x.mean()-y.mean())*scale, low=low, high=high,
            BCa_low=bca.low, BCa_high=bca.high, g=hedges(x, y), g_low=gl, g_high=gh,
            leave_one_out_min=loo.min(), leave_one_out_max=loo.max(),
            p_two_sided=p, exploratory_MAP_greater=upper))
    table = pd.DataFrame(rows)
    table["p_Holm"] = holm(table.p_two_sided)
    return table


def sensitivity(alpha, n=GROUP_SIZE):
    """Approximate 80% MDE in Cohen d under a two-sided pooled t model."""
    df = 2*n - 2
    cutoff = stats.t.isf(alpha/2, df)

    def power(ncp):
        dist = stats.nct(df, ncp)
        return dist.sf(cutoff) + dist.cdf(-cutoff)

    # Bound noncentrality directly to avoid unstable far-tail evaluations as n grows.
    ncp = optimize.brentq(lambda value: power(value) - 0.8, 0, 5)
    return ncp / sqrt(n/2)


def summaries(d):
    rows, recognition = [], []
    for group, part in [("All", d), *d.groupby("group")]:
        for field in ("Age", "Exp", "TBT", "MAP", "habit_delta", "direction_pct", "landmark_pct"):
            x = part[field]
            rows.append([group, field, len(x), x.mean(), x.std(), *x.quantile([.25, .5, .75]),
                         x.min(), x.max()])
        hits, alarms = part.hits.sum(), part.false_alarms.sum()
        targets, foils = len(part)*TARGETS, len(part)*FOILS
        recognition.append(dict(
            group=group, targets=targets, foils=foils, hits=hits, false_alarms=alarms,
            hit_pct=100*hits/targets, FA_pct=100*alarms/foils,
            max_D_n=part.direction.eq(len(D)).sum(), max_L_n=part.landmark.eq(len(L)).sum()))
    columns = "group field n mean sd Q1 median Q3 min max".split()
    return pd.DataFrame(rows, columns=columns), pd.DataFrame(recognition)


def habits(d):
    """Resample the pooled distribution of differences computed before publication."""
    x = d.habit_delta.to_numpy()
    means = np.random.default_rng(SEED).choice(x, (B, len(x))).mean(1)
    return x.mean(), *np.percentile(means, [2.5, 97.5])


def habit_checks(d):
    x = d.habit_delta.to_numpy()
    mean, low, high = habits(d)
    ci = stats.bootstrap((x,), np.mean, method="BCa", n_resamples=B,
                         random_state=SEED).confidence_interval
    loo = (x.sum()-x)/(len(x)-1)
    return pd.DataFrame([dict(mean_delta=mean, low=low, high=high,
                              BCa_low=ci.low, BCa_high=ci.high,
                              leave_one_out_min=loo.min(), leave_one_out_max=loo.max(),
                              positive=sum(x > 0), tied=sum(x == 0), negative=sum(x < 0))])
