"""
Check a raw vocal take before mixing: level, clipping, noise, tone, room
resonances, sibilance and pitch, against (a) finished vocals in your genre
(targets.json stems.vocals.*) and (b) your own earlier takes (takes.jsonl,
so mic-distance swings and recurring room resonances show up).

numpy + soundfile only; about a second per take.
"""
from __future__ import annotations

import json
import os
import time

import numpy as np
import soundfile as sf

import lab_features
import room

MB_BANDS = {"sub_bass": (20, 60), "low_bass": (60, 200), "low_mids": (200, 500),
            "mid_range": (500, 2000), "high_mids": (2000, 6000), "highs": (6000, 20000)}
# Brahima's raw lead takes, 635 measured 2026-12 (my_fingerprint.md)
OWN_TAKES = {"low_bass": -9.9, "high_mids": -20.9, "highs": -26.6}


def _db(x):
    return 10 * np.log10(np.maximum(x, 1e-20))


def _shares(S, fq):
    tot = S[(fq >= 20) & (fq < 20000)].sum()
    return {k: round(float(_db(S[(fq >= lo) & (fq < hi)].sum() / tot)), 1) for k, (lo, hi) in MB_BANDS.items()}


def log_path() -> str:
    base = os.environ.get("MIXBUDDY_HOME") or os.path.join(os.path.expanduser("~"), ".mix-buddy")
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "takes.jsonl")


def analyze(path: str) -> dict:
    info = sf.info(path)
    x, sr = sf.read(path, dtype="float32", always_2d=True)
    r = {"file": os.path.basename(path), "sr": sr, "channels": x.shape[1], "subtype": info.subtype,
         "duration_s": round(len(x) / sr, 1)}
    a = np.abs(x)
    r["peak_dbfs"] = round(float(20 * np.log10(a.max() + 1e-12)), 1)
    r["clipped_samples"] = int((a >= 0.9999).sum())
    if x.shape[1] > 1:
        r["mono_in_stereo"] = bool(np.allclose(x[::97, 0], x[::97, 1], atol=1e-4))
    m = x.mean(axis=1)
    del x, a
    hop = int(0.025 * sr)
    win = 2 * hop
    nf = (len(m) - win) // hop
    if nf < 20:
        r["error"] = "Take is too short to check (under ~1 s)."
        return r
    idx = np.arange(win)[None, :] + hop * np.arange(nf)[:, None]
    fr = m[idx] * np.hanning(win)[None, :].astype(np.float32)
    rms = _db((fr ** 2).mean(axis=1) * 2.67)
    top = np.percentile(rms, 99)
    act = rms > top - 30
    r["active_ratio"] = round(float(act.mean()), 2)
    r["level_dbfs"] = round(float(np.percentile(rms[act], 50)), 1)
    r["noise_floor_dbfs"] = round(float(np.percentile(rms, 5)), 1)
    r["snr_db"] = round(r["level_dbfs"] - r["noise_floor_dbfs"], 1)
    # one crest definition shared with the lab (100 ms windows), and how much
    # the singing level moves (300 ms frames, voice-active only)
    cst = lab_features.short_term_crest_db(m, sr)
    spr = lab_features.level_spread_db(m, sr)
    if cst is not None:
        r["crest_st_db"] = round(cst, 1)
    if spr is not None:
        r["level_spread_db"] = round(spr, 1)
    r["room"] = room.rt60(m, sr)
    sel = np.where(act)[0]
    if len(sel) > 1500:
        sel = sel[np.linspace(0, len(sel) - 1, 1500).astype(int)]
    P = np.abs(np.fft.rfft(fr[sel], axis=1)) ** 2
    S = P.mean(axis=0)
    fq = np.fft.rfftfreq(win, 1 / sr)
    r["band_share_db"] = _shares(S, fq)
    band = (fq >= 4000) & (fq < 11000)
    r["sibilance_peak_hz"] = int(fq[band][np.argmax(np.convolve(S[band], np.ones(5) / 5, "same"))])
    # pitch
    loud = np.where(rms > top - 18)[0]
    if len(loud) > 600:
        loud = loud[np.linspace(0, len(loud) - 1, 600).astype(int)]
    F = np.fft.rfft(fr[loud], n=2 * win, axis=1)
    ac = np.fft.irfft(np.abs(F) ** 2, axis=1)[:, :win]
    ac = ac / (ac[:, :1] + 1e-20)
    lo, hi = int(sr / 600), int(sr / 70)
    seg = ac[:, lo:hi]
    voiced = seg.max(1) > 0.5
    if voiced.sum() >= 10:
        f0 = sr / (seg.argmax(1)[voiced] + lo)
        r["f0_hz"] = {"low": int(np.percentile(f0, 10)), "typical": int(np.percentile(f0, 50)),
                      "high": int(np.percentile(f0, 90))}
    # narrow resonances below 600 Hz: long frames for ~10 Hz resolution
    n = 4096
    starts = sel * hop
    starts = starts[starts + n < len(m)][:400]
    if len(starts) >= 10:
        L = np.abs(np.fft.rfft(m[starts[:, None] + np.arange(n)] * np.hanning(n), axis=1)) ** 2
        fl = np.fft.rfftfreq(n, 1 / sr)
        Ldb = _db(L.mean(0))
        keep = (fl >= 70) & (fl <= 600)
        env = np.array([np.median(Ldb[(fl >= f / 1.41) & (fl <= f * 1.41)]) for f in fl[keep]])
        ex = Ldb[keep] - env
        f0r = r.get("f0_hz", {})
        lo_f, hi_f = f0r.get("low", 0) * 0.92, f0r.get("high", 0) * 1.08
        peaks = []
        for i in range(1, len(ex) - 1):
            if ex[i] > 4 and ex[i] >= ex[i - 1] and ex[i] >= ex[i + 1]:
                f = float(fl[keep][i])
                if lo_f and any(k * lo_f <= f <= k * hi_f for k in range(1, 6)):
                    continue  # inside the range the voice's own harmonics move through
                peaks.append({"hz": int(round(f)), "above_db": round(float(ex[i]), 1)})
        r["resonances"] = sorted(peaks, key=lambda p: -p["above_db"])[:4]
    return r


def _history(n: int = 30) -> list[dict]:
    p = log_path()
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()][-n:]


def _vocal_chain() -> dict | None:
    base = os.environ.get("MIXBUDDY_HOME") or os.path.join(os.path.expanduser("~"), ".mix-buddy")
    p = os.path.join(base, "vocal_chain.json")
    if not os.path.isfile(p):
        return None
    with open(p, encoding="utf-8") as fh:
        return json.load(fh).get("summary")


def check(path: str, finished: dict | None = None, log: bool = True) -> dict:
    """finished: targets group metrics for stems.vocals.band_share_db.*"""
    r = analyze(path)
    if "error" in r:
        return r
    hist = _history()
    flags, chain = [], []
    bs = r["band_share_db"]
    if r["clipped_samples"] > 0:
        flags.append(f"Clipped at the preamp ({r['clipped_samples']} samples): re-record or lower input gain ~6 dB.")
    elif r["peak_dbfs"] > -1:
        flags.append(f"Peaks at {r['peak_dbfs']} dBFS: very close to clipping; aim for peaks around -10 to -6.")
    if r["level_dbfs"] < -36:
        flags.append(f"Recorded quiet ({r['level_dbfs']} dBFS while singing): raise input gain.")
    if r["snr_db"] < 30:
        flags.append(f"Noisy: only {r['snr_db']} dB between the voice and the background "
                     f"(floor {r['noise_floor_dbfs']} dBFS). Check fans/AC, or use a gate/expander.")
    if r.get("mono_in_stereo"):
        flags.append("Mono voice saved as a stereo file: fine, but record mono to halve file size and CPU.")

    def tgt(b):
        return (finished or {}).get(f"stems.vocals.band_share_db.{b}")
    for b, words in (("high_mids", "dark (little 2-6 kHz presence)"), ("low_bass", "boomy (60-200 Hz)")):
        t = tgt(b)
        if t:
            gap = bs[b] - t["p50"]
            r.setdefault("vs_finished_vocals_db", {})[b] = round(gap, 1)
            if (b == "high_mids" and bs[b] < t["p10"]) or (b == "low_bass" and bs[b] > t["p90"]):
                flags.append(f"Take is {words}: {bs[b]} dB share vs {t['p50']} typical for finished vocals.")
    # vs own takes
    lb = [h["band_share_db"]["low_bass"] for h in hist if "band_share_db" in h]
    if len(lb) >= 5:
        med, sd = float(np.median(lb)), float(np.std(lb))
        r["vs_your_takes"] = {"low_bass_db": round(bs["low_bass"] - med, 1), "your_low_bass_spread_db": round(sd, 1)}
        if abs(bs["low_bass"] - med) > max(3, 1.5 * sd):
            closer = bs["low_bass"] > med
            flags.append(f"60-200 Hz is {abs(bs['low_bass'] - med):.1f} dB {'above' if closer else 'below'} your usual "
                         f"take: you were probably {'closer to' if closer else 'farther from'} the mic this time.")
    else:
        r["vs_your_takes"] = {"low_bass_db": round(bs["low_bass"] - OWN_TAKES["low_bass"], 1),
                              "high_mids_db": round(bs["high_mids"] - OWN_TAKES["high_mids"], 1),
                              "baseline": "your 635 takes measured 2026-12"}
    # room before tone: a roomy take needs fixing at the source, not more EQ
    rf, sends = room.verdict(r.get("room", {}), (r.get("vs_your_takes") or {}).get("low_bass_db"))
    flags.extend(rf)
    if sends:
        r["send_settings"] = sends
    # level riding before compression
    spr = r.get("level_spread_db")
    if spr is not None and spr > 12:
        flags.append(f"Level moves a lot ({spr} dB between quiet and loud lines). Ride it first: clip gain "
                     "on the quiet/loud words, or volume automation through Fruity Balance, before the "
                     "compressor. More ratio would only pump.")
    # recurring resonances
    recent = [{p["hz"] for p in h.get("resonances", [])} for h in hist[-10:]]
    for p in r.get("resonances", []):
        seen = sum(any(abs(p["hz"] - q) <= 12 for q in s) for s in recent)
        p["seen_in_recent_takes"] = seen
        if len(recent) >= 5 and seen >= 0.4 * len(recent):
            flags.append(f"Recurring peak at ~{p['hz']} Hz (+{p['above_db']} dB, in {seen} of your last "
                         f"{len(recent)} takes): likely the room or mic, not your voice. Narrow cut 2-4 dB, Q ~6.")
    # what the user's own chain usually does to a take (lab tools/vocal_chain.py)
    vc = _vocal_chain()
    if vc:
        notes = {}
        for b, word in (("high_mids", "2-6 kHz"), ("highs", "6 kHz+"), ("low_bass", "60-200 Hz")):
            s = vc.get(b)
            if not s or s.get("finished_rap_vocal_db") is None:
                continue
            need = s["finished_rap_vocal_db"] - bs[b]
            usual = s["chain_median_db"]
            notes[b] = {"needs_db": round(need, 1), "your_chain_usually_db": usual,
                        "left_over_db": round(need - usual, 1)}
            if abs(need - usual) >= 3:
                more = need > usual
                flags.append(f"{word}: this take needs {need:+.1f} dB to sound like a finished rap vocal; "
                             f"your usual chain does {usual:+.1f} dB, so it will end up "
                             f"{abs(need - usual):.1f} dB {'short' if more else 'over'}."
                             + (" Cut more in 60-200 Hz than you normally do." if b == "low_bass" and not more else ""))
        r["vs_your_usual_chain"] = notes
    # starting chain from this take
    f0 = r.get("f0_hz", {})
    hp = int(np.clip(0.75 * f0.get("low", 110), 70, 110)) if f0 else 90
    if spr is not None and spr > 12:
        chain.append({"step": "Pre-level (clip gain or Fruity Balance automation)",
                      "aim": f"bring the {spr} dB spread to about 6-8 dB",
                      "why": "steady input lets the compressor work gently"})
    chain.append({"step": "High-pass (Parametric EQ 2 band 1)", "freq_hz": hp,
                  "why": f"just under your lowest note ({f0.get('low', '?')} Hz)"})
    t_lb = tgt("low_bass")
    if t_lb and bs["low_bass"] > t_lb["p50"] + 2:
        chain.append({"step": "Low-mid cut", "freq_hz": 250 if f0.get("typical", 125) < 160 else 300,
                      "gain_db": -round(min(4, (bs["low_bass"] - t_lb["p50"]) / 2), 1), "q": 1.2})
    t_hm = tgt("high_mids")
    if t_hm and bs["high_mids"] < t_hm["p50"] - 2:
        chain.append({"step": "Presence high shelf", "freq_hz": 3000,
                      "gain_db": round(min(5, (t_hm["p50"] - bs["high_mids"]) / 2.5), 1),
                      "why": "bring it part way; fix the rest at the mic next time"})
    sib = r["sibilance_peak_hz"]
    chain.append({"step": "De-esser (Fruity Limiter in comp mode sidechained, or a dynamic EQ)",
                  "freq_hz": int(round(sib, -2)), "why": "where this take's S sounds peak"})
    r["flags"] = flags or ["Take looks clean."]
    r["starting_chain"] = chain
    if log:
        row = {k: r[k] for k in ("file", "level_dbfs", "peak_dbfs", "snr_db", "band_share_db",
                                 "sibilance_peak_hz", "crest_st_db", "level_spread_db") if k in r}
        if r.get("room", {}).get("rt60_s") is not None:
            row["rt60_s"] = r["room"]["rt60_s"]
        row.update(time=time.strftime("%Y-%m-%dT%H:%M:%S"), resonances=r.get("resonances", []), f0=f0)
        with open(log_path(), "a", encoding="utf-8") as fh:
            fh.write(json.dumps(row) + "\n")
    r["summary"] = f"Take {r['file']}: " + (f"{len(flags)} issue(s); first: {flags[0]}" if flags else "clean.")
    return r
