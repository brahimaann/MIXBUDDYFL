"""
Tests for the research upgrades: bus check, sections, dynamic masking,
room decay, short-term crest, level spread. Synthetic audio with known
answers, so each detector is checked against ground truth.

Run: python tests/test_research.py
"""
import os
import sys
import tempfile

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mcp_server"))
import buses  # noqa: E402
import lab_features as F  # noqa: E402
import room  # noqa: E402
import takes  # noqa: E402

SR = 44100
rng = np.random.default_rng(7)
passed = failed = 0


def ok(name, cond, info=""):
    global passed, failed
    if cond:
        passed += 1
        print(f"  PASS  {name}")
    else:
        failed += 1
        print(f"  FAIL  {name}  {info}")


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype="band", fs=SR, output="sos"), x)


def voice(seconds, gaps=True, level=0.15):
    """Formant-ish noise phrases with pauses (a stand-in for rapping)."""
    n = int(seconds * SR)
    x = np.zeros(n)
    t = 0
    while t < n:
        L = int(SR * rng.uniform(1.5, 3.0))
        ph = bp(rng.standard_normal(L), 150, 900) + 0.6 * bp(rng.standard_normal(L), 1800, 3500)
        env = np.minimum(1, np.minimum(np.arange(L), L - np.arange(L)) / (0.04 * SR))  # 40 ms in/out
        e = min(L, n - t)
        x[t:t + e] = (ph * env)[:e]
        t += L + (int(SR * rng.uniform(0.4, 0.8)) if gaps else 0)
    return level * x / (np.abs(x).max() + 1e-9)


def song(parts, bpm=120):
    """parts: list of (seconds, 'verse'|'hook'|'intro'). Returns dict of stems (n, 2)."""
    beat_s = 60 / bpm
    total = int(sum(p[0] for p in parts) * SR)
    kick = np.zeros(total)
    b808 = np.zeros(total)
    music = np.zeros((total, 2))
    t0 = 0
    for secs, kind in parts:
        n = int(secs * SR)
        gain = {"intro": 0.3, "verse": 1.0, "hook": 1.6}[kind]
        for b in np.arange(0, secs, beat_s):
            i = t0 + int(b * SR)
            L = min(int(0.25 * SR), total - i)
            tt = np.arange(L) / SR
            kick[i:i + L] += gain * 0.5 * np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 25)
            b808[i:i + L] += gain * 0.5 * np.sin(2 * np.pi * 50 * tt) * np.exp(-tt * 4)
        pad = bp(rng.standard_normal(n), 600, 4000) * 0.05 * gain
        wide = bp(rng.standard_normal(n), 1500, 6000) * (0.05 if kind == "hook" else 0.004)
        music[t0:t0 + n, 0] += pad + wide
        music[t0:t0 + n, 1] += pad - wide
        t0 += n
    voc = voice(total / SR)
    st = lambda m: np.stack([m, m], axis=1)  # noqa: E731
    return {"vocal": st(voc), "kick": st(kick), "808": st(b808), "music": music}


def write(folder, name, x):
    p = os.path.join(folder, name)
    sf.write(p, np.clip(x, -1, 1), SR, subtype="FLOAT")
    return p


print("short-term crest and level spread")
x = rng.standard_normal(SR * 10) * 0.1
c = F.short_term_crest_db(x, SR)
ok("white noise crest ~ 12-13 dB (Gaussian peak/RMS over 4410 samples)", 11 < c < 14.5, c)
sine = 0.5 * np.sin(2 * np.pi * 440 * np.arange(SR * 5) / SR)
ok("sine crest = 3.0 dB", abs(F.short_term_crest_db(sine, SR) - 3.01) < 0.1)
steps = np.concatenate([rng.standard_normal(SR * 3) * a for a in (0.02, 0.2, 0.05, 0.1)])
s = F.level_spread_db(steps, SR)
ok("level spread finds a 20 dB swing", 15 < s < 21, s)
ok("steady noise has little spread", F.level_spread_db(x, SR) < 1.5)

print("room decay (RT60) against known rooms")
dry = voice(20, gaps=True)
for T in (0.2, 0.4, 0.7):
    nn = int(SR * T * 1.5)
    h = rng.standard_normal(nn) * np.exp(-6.91 * np.arange(nn) / (T * SR))
    h[0] = 4
    y = fftconvolve(dry, h)[: len(dry)]
    y = y / np.abs(y).max() * 0.5 + rng.standard_normal(len(y)) * 1e-4
    r = room.rt60(y, SR)
    est = r.get("rt60_s")
    ok(f"RT60 {T} s estimated within 35% ({est})", est is not None and abs(est - T) / T < 0.35, r)
nn = SR
tt = np.arange(nn) / SR
h = rng.standard_normal(nn) * np.exp(-6.91 * tt / 0.25)
h[0] = 4
h += 0.4 * np.sin(2 * np.pi * 125 * tt) * np.exp(-6.91 * tt / 0.9)
y = fftconvolve(dry, h)[: len(dry)]
y = y / np.abs(y).max() * 0.5 + rng.standard_normal(len(y)) * 1e-4
r = room.rt60(y, SR)
ok("room mode at 125 Hz found as low ringing", r.get("low_ringing_hz") == [125], r)
flags, sends = room.verdict({"rt60_s": 0.6})
ok("roomy take gets a short filtered reverb send", sends and sends[0]["low_cut_hz"] == 300 and sends[0]["decay_s"] <= 0.9)
flags, _ = room.verdict({"rt60_s": 0.2}, low_bass_vs_usual_db=5)
ok("extra lows without ringing = mic proximity", any("proximity" in f for f in flags))

print("take checker reports room and leveling")
with tempfile.TemporaryDirectory() as d:
    os.environ["MIXBUDDY_HOME"] = d
    nn = int(SR * 0.9)
    h = rng.standard_normal(nn) * np.exp(-6.91 * np.arange(nn) / (0.6 * SR))
    h[0] = 4
    wet = fftconvolve(dry, h)[: len(dry)]
    wet = wet / np.abs(wet).max() * 0.4
    wet[: len(wet) // 2] *= 0.08  # first half much quieter: needs riding
    p = write(d, "take.wav", np.stack([wet, wet], 1))
    r = takes.check(p, None)
    ok("take has rt60", r.get("room", {}).get("rt60_s") is not None, r.get("room"))
    ok("roomy take flagged", any("Room is audible" in f for f in r["flags"]), r["flags"])
    ok("big level swing -> pre-level step", r["starting_chain"][0]["step"].startswith("Pre-level"),
       r.get("level_spread_db"))
    ok("crest_st on take", "crest_st_db" in r)

print("sections: hook vs verse")
parts = [(8, "intro"), (32, "verse"), (16, "hook"), (32, "verse"), (16, "hook"), (32, "verse"), (16, "hook")]
stems = song(parts)
mixx = sum(stems.values())
_, env = F.analyze_stem(mixx, SR, "mix")
sec = F.sections(env, 120)
hv = sec.get("hook_minus_verse", {})
ok("sections confident on a verse/hook song", sec.get("confident"), [s["part"] for s in sec["sections"]])
ok("hook louder than verse (beat +4 dB in hook)", hv.get("lufs_st_db", 0) > 1.5, hv)
ok("hook wider than verse", hv.get("width_hi_db", 0) > 3, hv)
hooks = [s for s in sec["sections"] if s["part"] == "hook"]
ok("hooks found near 40, 88, 136 s", all(any(abs(h["start_s"] - t) < 6 for h in hooks) for t in (40, 88, 136)),
   [(h["start_s"], h["end_s"]) for h in hooks])

print("bus check from split exports")
with tempfile.TemporaryDirectory() as d:
    write(d, "KG3_Insert 6 (vox bus).wav", stems["vocal"])
    write(d, "KG3_Insert 2 (lead).wav", stems["vocal"])
    write(d, "KG3_Kick.wav", stems["kick"])
    write(d, "KG3_808.wav", stems["808"])
    write(d, "KG3_Beat.wav", stems["music"] * 3)
    write(d, "KG3_Verb.wav", stems["vocal"] * 0.05)
    g = buses.guess_groups(d)
    ok("vox bus grouped", len(g["vocal_bus"]) == 1 and len(g["vocal"]) == 1)
    ok("kick, 808, beat, verb grouped", len(g["kick"]) == 1 and len(g["bass808"]) == 1
       and len(g["beat"]) == 1 and len(g["vocal_fx"]) == 1, g)
    r = buses.check(g, {"relations.vocal_over_beat_kw_db": {"p10": -7.2, "p50": -2.7, "p90": 1.1}})
    ok("no error", "error" not in r, r.get("error"))
    ok("lead not added twice", "note" in r)
    le = r["stage1"]["kick_vs_808"]
    ok("808 vs kick measured", "bass_minus_kick_40_120_db" in le, le)
    ok("kick/808 tie flagged", any("Kick and 808 tie" in f or "808 doesn't move" in f for f in r["flags"]), le)
    ok("dynamic EQ targets for the beat", bool(r.get("beat_bus_dynamic_eq")), r["stage2"].get("dynamic_masking"))
    ok("dynamic targets in 600-4000 Hz",
       all(600 <= t["freq_hz"] <= 4000 for t in r.get("beat_bus_dynamic_eq", [])), r.get("beat_bus_dynamic_eq"))
    ok("sections with vocal margin", "sections" in r and r["sections"].get("hook_minus_verse") is not None)

print("dynamic masking ignores beat between phrases")
nb = len(F.THIRD_OCT)
voc = np.full((nb, 200), 1e-9)
beat = np.full((nb, 200), 1e-6)
act = np.zeros(200, bool)
act[::2] = True
i2k = F.THIRD_OCT.index(2000)
voc[:, act] = 1e-5
beat[i2k, act] = 1e-5      # beat as loud as the vocal at 2 kHz only while the vocal plays
dm = F.dynamic_masking(voc, beat, act, SR)
ok("2 kHz target found", dm and dm["dynamic_eq_targets"] and dm["dynamic_eq_targets"][0]["freq_hz"] == 2000, dm)

print("event store (SQLite)")
import json  # noqa: E402
import sqlite3  # noqa: E402
with tempfile.TemporaryDirectory() as d:
    os.environ["MIXBUDDY_HOME"] = d
    with open(os.path.join(d, "progress.jsonl"), "w") as fh:
        fh.write(json.dumps({"time": "2026-12-01T10:00:00", "kind": "song", "song": "x", "metrics": {}}) + "\n")
    import progress  # noqa: E402
    progress.outcome("x", "cut 250 Hz", "changed")
    rows = progress.rows()
    ok("old progress.jsonl imported once, plus the new outcome", len(rows) == 2 and len(progress.rows()) == 2)
    con = sqlite3.connect(progress.path())
    ok("outcome stored as applied_modified",
       con.execute("SELECT action FROM events WHERE kind='outcome'").fetchone()[0] == "applied_modified")
    con.close()

print(f"\nRESEARCH: {passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
