"""
Blind room-decay estimate for a raw vocal take (no impulse response needed).

When the singer stops, what's left is the room ringing out. We find those
free decays (a sharp drop of 20+ dB after a phrase), fit the slope of the
-5 to -25 dB part, and turn it into RT60 (time to fall 60 dB). The median
over many phrase ends is the estimate (same idea as blind RT60 methods such
as Lollmann et al. 2010, without the neural parts).

Per-octave decays separate the two causes of a boomy take:
  - mic proximity: lots of 60-200 Hz, but low bands die away as fast as mids
  - room mode: a low band rings on clearly longer than the mids

numpy + scipy only; ~0.2 s per take.
"""
from __future__ import annotations

import numpy as np
from scipy.signal import butter, sosfilt

FRAME_S = 0.01
OCTAVES = [125, 250, 500, 1000, 2000, 4000]


def _env_db(x, sr):
    hop = max(1, int(FRAME_S * sr))
    n = len(x) // hop
    p = (x[: n * hop].astype(np.float64) ** 2).reshape(n, hop).mean(axis=1)
    return 10 * np.log10(p + 1e-20)


def _band(x, sr, fc):
    lo, hi = fc / np.sqrt(2), min(fc * np.sqrt(2), 0.45 * sr)
    sos = butter(3, [lo, hi], btype="band", fs=sr, output="sos")
    return sosfilt(sos, x)


def _decays(env, floor_db, min_drop=20.0):
    """Slopes (dB/s) of free decays in a 10 ms level envelope."""
    out = []
    n = len(env)
    look = int(0.6 / FRAME_S)
    pre = int(0.2 / FRAME_S)
    i = pre
    while i < n - look:
        start = env[i]
        if start < floor_db + min_drop + 5 or start < env[i - pre:i + 1].max() - 3:
            i += 1
            continue
        seg = env[i:i + look]
        run = np.minimum.accumulate(seg)
        # must keep falling: no new onset (rise > 3 dB above the running min)
        rise = np.where(seg > run + 3)[0]
        end = rise[0] if len(rise) else look
        seg = run[:end]
        if len(seg) < 8 or start - seg[-1] < min_drop:
            i += 1
            continue
        lo_lim = max(start - 25, floor_db + 5)
        sel = np.where((seg <= start - 5) & (seg >= lo_lim))[0]
        if len(sel) >= 5 and seg[sel[0]] - seg[sel[-1]] >= 10:
            t = sel * FRAME_S
            slope = np.polyfit(t, seg[sel], 1)[0]
            if slope < -20:  # slower than 3 s RT60 is not a room decay
                out.append(slope)
            i += end
        else:
            i += 1
    return out


def rt60(x, sr):
    """Broadband (500 Hz-4 kHz) and per-octave RT60 in seconds."""
    x = np.asarray(x, dtype=np.float64)
    if len(x) < sr * 2:
        return {"error": "Take too short for a room estimate."}
    sos = butter(3, [400, 4500], btype="band", fs=sr, output="sos")
    env = _env_db(sosfilt(sos, x), sr)
    floor = float(np.percentile(env, 5))
    sl = _decays(env, floor)
    res = {"n_decays": len(sl)}
    if len(sl) < 3:
        res["note"] = ("Not enough clean phrase endings followed by silence to measure "
                       "the room. Leave a second of silence after a line to measure it.")
        return res
    # The voice can fade slower than the room but never faster, so lean
    # towards the quicker decays (30th percentile) rather than the median.
    res["rt60_s"] = round(float(np.percentile(-60.0 / np.array(sl), 30)), 2)
    per = {}
    for fc in OCTAVES:
        if fc * np.sqrt(2) >= 0.45 * sr:
            continue
        e = _env_db(_band(x, sr, fc), sr)
        s = _decays(e, float(np.percentile(e, 5)), min_drop=15.0)
        if len(s) >= 3:
            per[str(fc)] = round(float(np.median(-60.0 / np.array(s))), 2)
    res["rt60_by_octave_s"] = per
    mids = [per[k] for k in ("500", "1000", "2000") if k in per]
    if mids:
        ref = float(np.median(mids))
        ring = {k: v for k, v in per.items() if int(k) <= 250 and v >= 1.5 * ref and v >= 0.25}
        # an octave filter leaks into its neighbour, so keep only local maxima
        keep = [k for k in ring if not any(abs(np.log2(int(j) / int(k))) == 1 and ring[j] > ring[k]
                                           for j in ring)]
        if keep:
            res["low_ringing_hz"] = [int(k) for k in keep]
    return res


def verdict(r: dict, low_bass_vs_usual_db: float | None = None) -> tuple[list[str], list[dict]]:
    """Flags and send settings from an rt60() result."""
    flags, sends = [], []
    t = r.get("rt60_s")
    if t is None:
        return flags, sends
    if t > 0.35:
        flags.append(f"Room is audible: RT60 about {t:.2f} s (dry booth < 0.3 s). Fix this before EQ: "
                     "blankets or a duvet behind you and at the sides, sing closer to the corner-free "
                     "side of the room, and don't boost 2-6 kHz much (it lifts the room too).")
        decay = 0.6 if t > 0.5 else 0.9
        sends.append({"plugin": "Fruity Reeverb 2 (send)", "decay_s": decay, "low_cut_hz": 300,
                      "high_cut_hz": 7000, "predelay_ms": 30,
                      "why": f"the take already carries ~{t:.2f} s of room; a short, filtered send "
                             "keeps the two from smearing together"})
    low = r.get("low_ringing_hz")
    if low:
        flags.append(f"Room mode: the room rings on at {', '.join(str(f) for f in low)} Hz longer than the "
                     "mids. That's the room, not the mic: a narrow cut there (Q 4-6, 3-4 dB) or a "
                     "dynamic band, and bass trapping/absorption if you can.")
    elif low_bass_vs_usual_db is not None and low_bass_vs_usual_db > 3:
        flags.append("Extra 60-200 Hz with no room ringing: that's mic proximity. Back off a few cm "
                     "rather than EQing it out.")
    return flags, sends
