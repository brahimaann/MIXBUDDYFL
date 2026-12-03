"""Tests for compare_to_targets (reads MixBuddy Lab's targets.json).
Run: python tests/test_targets.py"""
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
os.environ.pop("MIXBUDDY_TARGETS", None)

import server  # noqa: E402
import targets  # noqa: E402


def write_song(name, vocal_gain):
    t = np.arange(FS * 10) / FS
    gate = (np.sin(2 * np.pi * 0.4 * t) > 0).astype(np.float32)
    voc = vocal_gain * gate * np.sin(2 * np.pi * 300 * t) * (1 + 0.5 * np.sin(2 * np.pi * 2400 * t))
    beat = 0.2 * np.sin(2 * np.pi * 55 * t) + 0.02 * np.random.default_rng(0).standard_normal(len(t))
    paths = {}
    for k, x in {"vocal": voc, "beat": beat, "mix": voc + beat}.items():
        paths[k] = os.path.join(tmp, f"{name}_{k}.wav")
        sf.write(paths[k], np.stack([x, x], 1).astype(np.float32), FS)
    return paths


# No targets file yet -> a clear error with the fix
song = write_song("loud", 0.2)
r = server.compare_to_targets(song["mix"])
check("missing targets.json -> error with fix", "error" in r and "fix" in r, r)

# Build tiny targets from five songs with a range of vocal levels
vals = {}
for i, g in enumerate((0.15, 0.18, 0.2, 0.22, 0.25)):
    p = write_song(f"ref{i}", g)
    for k, v in targets.measure(p["mix"], p["vocal"], p["beat"]).items():
        vals.setdefault(k, []).append(v)
metrics = {k: {"n": len(v), **{f"p{q}": float(np.percentile(v, q)) for q in targets.PCTS}}
           for k, v in vals.items()}
tj = {"groups": {"all": {"n_songs": 5, "metrics": metrics},
                 "genre:rap": {"n_songs": 5, "metrics": metrics}}}
os.makedirs(os.environ["MIXBUDDY_HOME"], exist_ok=True)
with open(os.path.join(os.environ["MIXBUDDY_HOME"], "targets.json"), "w") as fh:
    json.dump(tj, fh)

check("measure has vocal_over_beat", "relations.vocal_over_beat_db" in vals)
r = server.compare_to_targets(song["mix"], song["vocal"], song["beat"], group="genre:rap")
check("in-range song: vocal level not flagged",
      all(o["metric"] != "relations.vocal_over_beat_db" for o in r["outside"]), r)
check("group used", r["group"] == "genre:rap", r["group"])

quiet = write_song("quiet", 0.02)
r = server.compare_to_targets(quiet["mix"], quiet["vocal"], quiet["beat"])
flag = [o for o in r["outside"] if o["metric"] == "relations.vocal_over_beat_db"]
check("buried vocal flagged below", flag and flag[0]["side"] == "below", r["outside"][:3])
check("unknown group falls back to all",
      server.compare_to_targets(song["mix"], group="genre:nope")["group"] == "all")
check("missing file -> error", "error" in server.compare_to_targets(os.path.join(tmp, "nope.wav")))

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
