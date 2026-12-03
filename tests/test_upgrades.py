"""Tests for compare_to_song, check_vocal_take, progress_log and the EQ fitter.
Run: python tests/test_upgrades.py"""
import json
import os
import sys
import tempfile

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "mcp_server"))

passed = failed = 0


def check(name, cond, detail=""):
    global passed, failed
    if cond:
        passed += 1
        print(f"  PASS  {name}")
    else:
        failed += 1
        print(f"  FAIL  {name} {detail}")


FS = 44100
tmp = tempfile.mkdtemp()
os.environ["MIXBUDDY_HOME"] = os.path.join(tmp, "home")
os.makedirs(os.environ["MIXBUDDY_HOME"])
for k in ("MIXBUDDY_TARGETS", "MIXBUDDY_LIBRARY"):
    os.environ.pop(k, None)

import eqfit  # noqa: E402
import progress  # noqa: E402
import server  # noqa: E402
import songs  # noqa: E402

rng = np.random.default_rng(1)


def song(name, bright=1.0, bass=1.0, bpm=90.0, secs=20):
    t = np.arange(FS * secs) / FS
    beat = (np.mod(t, 60 / bpm) < 0.05).astype(np.float32)
    x = bass * 0.3 * np.sin(2 * np.pi * 50 * t) * (0.5 + beat) + 0.1 * np.sin(2 * np.pi * 400 * t)
    x = x + bright * 0.03 * rng.standard_normal(len(t)) * (0.3 + beat)
    p = os.path.join(tmp, name)
    sf.write(p, np.stack([x, x * 0.95], 1).astype(np.float32), FS)
    return p


print("EQ fit")
r = eqfit.fit({"sub_bass": -3, "low_bass": 4, "low_mids": 1, "mid_range": 0, "high_mids": -4, "highs": -2})
check("returns bands", len(r["bands"]) >= 2, r)
check("gains capped", all(abs(b["gain_db"]) <= 6 for b in r["bands"]))
cut = [b for b in r["bands"] if 70 < b["freq_hz"] < 250 and b["gain_db"] < 0]
check("cuts the crowded 60-200 Hz", bool(cut) or r["bands"][0]["gain_db"] < 0, r["bands"])
check("fits closely", r["fit_rmse_db"] < 1.0, r["fit_rmse_db"])
check("tiny gap -> no EQ", eqfit.fit({b: 0.3 for b in eqfit.CENTRES})["bands"] == [])

print("compare_to_song with a file")
mine = song("MYSONG.ver2.wav", bright=0.4, bass=1.6)
ref = song("ref.wav", bright=1.5, bass=0.8)
r = server.compare_to_song(mine, ref, nearest=0)
check("no error", "error" not in r, r)
check("band gap says mine is darker", r["band_gap_db"].get("highs", 0) < 0, r.get("band_gap_db"))
check("eq suggestion", "eq_suggestion" in r)
check("same file -> few differences", len(server.compare_to_song(ref, ref, nearest=0)["differences"]) == 0)

print("library: lookup by name and nearest songs")
lib_songs = []
for i in range(30):
    m = {"bpm": 70 + 3 * i, "mix.transient_ratio": 0.2 + 0.01 * i, "mix.band_share_db.sub_bass": -3 - 0.1 * i,
         "mix.correlation": 0.9, "mix.level_range_db": 8 + 0.1 * (i % 5)}
    m.update({f"mix.band_share_db.{b}": -10.0 for b in songs.BANDS if b != "sub_bass"})
    lib_songs.append({"id": f"s{i}", "title": f"Song {i}", "artists": "Artist", "genre": "rap", "metrics": m})
lib_songs[5]["title"] = "Never Bend [0wdKiSBUT7aZkXUIdJWcwC]"
with open(os.path.join(os.environ["MIXBUDDY_HOME"], "library.json"), "w") as fh:
    json.dump({"songs": lib_songs}, fh)
hit, _ = songs.find_song("never bend", songs.load_library())
check("finds by name, ignoring the id suffix", hit and hit["id"] == "s5", hit)
r = server.compare_to_song(mine, "Never Bend")
check("compares against a library song", "error" not in r and r["sample"].startswith("Never Bend - "), r)
check("closest songs listed", len(r.get("closest_songs", [])) == 5, r.get("closest_songs"))
check("unknown name -> error", "error" in server.compare_to_song(mine, "zzqq not a song"))
P = songs.ledoit_wolf(rng.standard_normal((40, 5)))
check("ledoit-wolf is positive definite", np.all(np.linalg.eigvalsh(P) > 0))

print("progress log")
check("song name from file", progress.song_name("MYGIRL3X.ver2.wav") == "mygirl3x"
      and progress.song_name("YEAHOE v3 master.wav") == "yeahoe", progress.song_name("MYGIRL3X.ver2.wav"))
mine3 = song("MYSONG.ver3.wav", bright=1.2, bass=0.9)
server.compare_to_song(mine3, ref, nearest=0)
rep = server.progress_log("mysong")
check("both bounces logged", rep["entries"] >= 3, rep)
s = rep["songs"][0]
check("ver3 is closer than ver2", s.get("closer") is True, s)
server.log_suggestion_outcome("MYSONG", "presence shelf 3 kHz", "changed", "+1.5 dB")
check("outcomes tallied", server.progress_log()["suggestion_outcomes"]["presence shelf 3 kHz"]["changed"] == 1)
check("bad action rejected", "error" in server.log_suggestion_outcome("x", "y", "maybe"))

print("check_vocal_take")


def take(name, gain=0.2, boom=0.0, clip=False, noise=0.001, secs=8):
    t = np.arange(FS * secs) / FS
    f0 = 125 + 10 * np.sin(2 * np.pi * 0.3 * t)
    ph = 2 * np.pi * np.cumsum(f0) / FS
    v = sum(np.sin(k * ph) * (np.exp(-((k * 125 - 900) / 900) ** 2) + 0.08) for k in range(1, 40)) * (np.sin(2 * np.pi * 0.5 * t) > -0.3)
    gate = (np.sin(2 * np.pi * 0.5 * t) > -0.3)
    v = gain * v / np.abs(v).max() + boom * np.sin(2 * np.pi * 90 * t) * gate + noise * rng.standard_normal(len(t))
    if clip:
        v = np.clip(v * 8, -1, 1)
    p = os.path.join(tmp, name)
    sf.write(p, v.astype(np.float32), FS)
    return p


r = server.check_vocal_take(take("clean.wav"))
check("clean take: no error", "error" not in r, r)
check("pitch found near 125 Hz", 100 < r.get("f0_hz", {}).get("typical", 0) < 150, r.get("f0_hz"))
check("starting chain has a high-pass", r["starting_chain"][0]["step"].startswith("High-pass"), r["starting_chain"])
r = server.check_vocal_take(take("clipped.wav", clip=True))
check("clipping flagged", any("Clipped" in f for f in r["flags"]), r["flags"])
r = server.check_vocal_take(take("noisy.wav", gain=0.02, noise=0.01))
check("noise flagged", any("Noisy" in f for f in r["flags"]), r["flags"])
for i in range(5):
    server.check_vocal_take(take(f"t{i}.wav"))
r = server.check_vocal_take(take("close.wav", boom=0.15))
check("mic-distance swing flagged vs own takes", any("closer to" in f for f in r["flags"]), r["flags"])
check("voice harmonics not called room resonances", not any("Recurring" in f for f in r["flags"]), r["flags"])
with open(os.path.join(os.environ["MIXBUDDY_HOME"], "vocal_chain.json"), "w") as fh:
    json.dump({"summary": {"low_bass": {"chain_median_db": 1.0, "finished_rap_vocal_db": -15.5},
                           "high_mids": {"chain_median_db": 7.0, "finished_rap_vocal_db": -10.0}}}, fh)
r = server.check_vocal_take(take("chain.wav"))
check("compares with the usual chain", "vs_your_usual_chain" in r and
      r["vs_your_usual_chain"]["low_bass"]["your_chain_usually_db"] == 1.0, r.get("vs_your_usual_chain"))
check("missing file", "error" in server.check_vocal_take(os.path.join(tmp, "nope.wav")))

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
