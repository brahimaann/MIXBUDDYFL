"""
Turn a band-by-band gap (dB, MixBuddy's six bands) into a few Fruity
Parametric EQ 2 bands: RBJ biquad peaking / shelf filters fitted with
scipy least_squares (soft-L1), gains capped. Milliseconds on CPU.

The fitted curve only says *where* and *roughly how much*; always listen
level-matched. FL's scripting can't reliably set PEQ2 bandwidth, so Q is
something to dial by hand.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import least_squares

FS = 48000
# geometric centres of MixBuddy's six bands (Hz)
CENTRES = {"sub_bass": 40, "low_bass": 110, "low_mids": 316, "mid_range": 1000,
           "high_mids": 3464, "highs": 11000}
F = np.geomspace(25, 18000, 160)


def _peak(f, f0, g, q, fs=FS):
    A = 10 ** (g / 40)
    w0 = 2 * np.pi * f0 / fs
    al = np.sin(w0) / (2 * q)
    b = np.array([1 + al * A, -2 * np.cos(w0), 1 - al * A])
    a = np.array([1 + al / A, -2 * np.cos(w0), 1 - al / A])
    return _resp(b, a, f, fs)


def _shelf(f, f0, g, high, fs=FS, s=0.8):
    A = 10 ** (g / 40)
    w0 = 2 * np.pi * f0 / fs
    al = np.sin(w0) / 2 * np.sqrt((A + 1 / A) * (1 / s - 1) + 2)
    c, sq = np.cos(w0), 2 * np.sqrt(A) * al
    if high:
        b = [A * ((A + 1) + (A - 1) * c + sq), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - sq)]
        a = [(A + 1) - (A - 1) * c + sq, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - sq]
    else:
        b = [A * ((A + 1) - (A - 1) * c + sq), 2 * A * ((A - 1) - (A + 1) * c), A * ((A + 1) - (A - 1) * c - sq)]
        a = [(A + 1) + (A - 1) * c + sq, -2 * ((A - 1) + (A + 1) * c), (A + 1) + (A - 1) * c - sq]
    return _resp(np.array(b), np.array(a), f, fs)


def _resp(b, a, f, fs):
    z = np.exp(-1j * 2 * np.pi * f / fs)
    h = (b[0] + b[1] * z + b[2] * z * z) / (a[0] + a[1] * z + a[2] * z * z)
    return 20 * np.log10(np.abs(h) + 1e-12)


def target_curve(gap_db: dict) -> np.ndarray:
    """Smooth correction curve (dB) through the band centres. gap_db is
    'mine minus target', so the correction is its negative."""
    names = [b for b in CENTRES if b in gap_db]
    x = np.log([CENTRES[b] for b in names])
    y = np.array([-gap_db[b] for b in names], float)
    return np.interp(np.log(F), x, y)


def fit(gap_db: dict, max_bands: int = 4, max_gain: float = 6.0, amount: float = 0.6) -> dict:
    """amount < 1 goes part of the way (moves stack; small steps are safer).
    Returns PEQ2-style bands, plus how well they match."""
    tgt = amount * target_curve(gap_db)
    if np.max(np.abs(tgt)) < 0.75:
        return {"bands": [], "fit_rmse_db": 0.0, "note": "Gap under ~1 dB everywhere: no EQ needed."}
    # start: low shelf, two peaks at the worst spots, high shelf
    order = np.argsort(-np.abs(tgt[(F > 70) & (F < 7000)]))
    mid_f = F[(F > 70) & (F < 7000)]
    p1 = mid_f[order[0]]
    p2 = next((mid_f[i] for i in order if abs(np.log(mid_f[i] / p1)) > 1.0), 1000.0)
    kinds = ["low_shelf", "peak", "peak", "high_shelf"][:max(1, max_bands)]
    x0, lo, hi = [], [], []
    for k, f0 in zip(kinds, [60, p1, p2, 8000]):
        g0 = float(np.interp(np.log(f0), np.log(F), tgt))
        x0 += [np.log(f0), np.clip(g0, -max_gain + .1, max_gain - .1), 1.0]
        lo += [np.log(25), -max_gain, 0.4]
        hi += [np.log(16000), max_gain, 4.0]

    def curve(p):
        out = np.zeros_like(F)
        for i, k in enumerate(kinds):
            f0, g, q = np.exp(p[3 * i]), p[3 * i + 1], p[3 * i + 2]
            out += _peak(F, f0, g, q) if k == "peak" else _shelf(F, f0, g, k == "high_shelf")
        return out

    w = np.where((F > 40) & (F < 14000), 1.0, 0.4)
    r = least_squares(lambda p: w * (curve(p) - tgt), x0, bounds=(lo, hi), loss="soft_l1", f_scale=0.5)
    bands = []
    for i, k in enumerate(kinds):
        f0, g, q = float(np.exp(r.x[3 * i])), float(r.x[3 * i + 1]), float(r.x[3 * i + 2])
        if abs(g) < 0.5:
            continue
        b = {"type": k, "freq_hz": int(round(f0, -1 if f0 > 200 else 0)), "gain_db": round(g, 1)}
        if k == "peak":
            b["q"] = round(q, 2)
        bands.append(b)
    rmse = float(np.sqrt(np.mean((curve(r.x) - tgt) ** 2)))
    return {"bands": sorted(bands, key=lambda b: b["freq_hz"]), "fit_rmse_db": round(rmse, 2),
            "amount": amount,
            "note": "Fruity Parametric EQ 2, minimum phase. Starts at "
                    f"{int(amount * 100)}% of the gap; bounce and re-check. Set Q by hand."}
