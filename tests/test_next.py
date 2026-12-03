"""Tests for beat-aware targets, session_brief, blind A/B and the advice scorecard.
Run: python tests/test_next.py"""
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
HOME = os.path.join(tmp, "home")
os.makedirs(HOME)
os.environ["MIXBUDDY_HOME"] = HOME
for k in ("MIXBUDDY_TARGETS", "MIXBUDDY_LIBRARY", "MIXBUDDY_HISTORY"):
    os.environ.pop(k, None)

import ab  # noqa: E402
import brief  # noqa: E402
import progress  # noqa: E402
import server  # noqa: E402
import targets  # noqa: E402

rng = np.random.default_rng(3)
HM = "mix.band_share_db.high_mids"
ANCH = ["bpm_fold", "mix.transient_ratio", "mix.band_share_db.sub_bass", "mix.level_range_db",
        "mix.correlation", "genre=rap", "genre=rnb-trapsoul", "genre=afro-dancehall"]
T = {"groups": {"genre:rap": {"n_songs": 100, "metrics": {
    HM: {"p10": -19.0, "p25": -17.0, "p50": -15.5, "p75": -14.0, "p90": -12.4},
    "mix.band_share_db.low_bass": {"p10": -10.8, "p25": -9, "p50": -8.0, "p75": -6, "p90": -4.3},
    "mix.band_share_db.sub_bass": {"p10": -5.6, "p25": -4, "p50": -2.6, "p75": -2, "p90": -1.1}}},
    "all": {"n_songs": 100, "metrics": {}}},
    "conditional": {"mix": {"n_songs": 900, "anchors": ANCH, "anchor_range": {"mix.transient_ratio": [0.1, 0.6]},
                            "targets": {HM: {"intercept": -20.0, "slopes": [0, 10, 0, 0, 0, 0, 0, 0], "sd": 2.0},
                                        "mix.band_share_db.highs": {"cv_rmse": 3, "baseline_rmse": 3,
                                                                    "improvement": 0.0}}}}}
with open(os.path.join(HOME, "targets.json"), "w") as fh:
    json.dump(T, fh)

print("beat-aware targets")
m = {"bpm": 90, "mix.transient_ratio": 0.5, "mix.band_share_db.sub_bass": -3, "mix.level_range_db": 9,
     "mix.correlation": 0.9, HM: -20.0, "mix.band_share_db.highs": -30}
c = targets.conditional_check(m, T, "genre:rap")
check("expected value follows the anchors", c and abs(c["checked"][0]["expected"] - (-15.0)) < 1e-6, c)
check("miss bigger than the model error is flagged", c["off"] and c["off"][0]["side"] == "below", c["off"])
check("targets the model couldn't predict are skipped", all(r["metric"] == HM for r in c["checked"]))
m2 = dict(m, **{"mix.transient_ratio": 0.2})
c2 = targets.conditional_check(m2, T, "genre:rap")
check("same value is fine for a softer beat", not c2["off"], c2["off"])
m3 = dict(m, **{"mix.transient_ratio": 0.9})
check("unusual anchors get a note", targets.conditional_check(m3, T, "genre:rap")["notes"])
check("no model -> None", targets.conditional_check(m, {"groups": {}}, "genre:rap") is None)

print("session brief")
rows = []
for i in range(120):
    hm = -21 + (6 * i / 119)   # getting brighter
    sub = -2.5 - (4 * max(0, i - 80) / 40)  # sub drops at the end
    rows.append({"date": f"2026-{1 + i // 12:02d}-{1 + i % 12:02d}", "song": f"s{i // 3}", "stage": "mix",
                 "metrics": {HM: hm + rng.normal(0, .5), "mix.band_share_db.sub_bass": sub + rng.normal(0, .3),
                             "mix.band_share_db.low_bass": -4 + rng.normal(0, .5)},
                 "residual": {HM: hm + 15 + rng.normal(0, .5)}})
with open(os.path.join(HOME, "history.json"), "w") as fh:
    json.dump({"bounces": rows}, fh)
b = server.session_brief()
names = [x["habit"] for x in b["top"]]
check("brief runs", "error" not in b and b["bounces"] == 120, b)
check("deep sub loss is a priority", "deep sub (20-60 Hz)" in names, names)
check("crowded 60-200 Hz is a priority", "60-200 Hz build-up" in names, names)
pres = next(x for x in b["all"] if x["metric"] == HM)
check("presence counts as improving", pres["direction"] == "better" and pres["beat_aware"], pres)
sub = next(x for x in b["all"] if x["metric"] == "mix.band_share_db.sub_bass")
check("shift date found for the sub drop", "shift" in sub and sub["shift"]["date"] >= "2026-07", sub.get("shift"))

print("blind A/B")


def bounce(name, gain, bright):
    t = np.arange(FS * 12) / FS
    x = gain * (0.3 * np.sin(2 * np.pi * 60 * t) + bright * 0.05 * rng.standard_normal(len(t)))
    p = os.path.join(tmp, name)
    sf.write(p, np.stack([x, x], 1).astype(np.float32), FS)
    return p


a, b_ = bounce("v1.wav", 0.5, 0.5), bounce("v2.wav", 1.0, 1.5)
r = server.ab_compare(a, b_, seconds=8)
check("pair made", "error" not in r and os.path.exists(r["X"]) and os.path.exists(r["Y"]), r)
check("loudness matched within 0.2 LU", r["loudness_difference_lu"] <= 0.2, r["loudness_difference_lu"])
x, _ = sf.read(r["X"])
check("clip length", abs(len(x) / FS - 8) < 0.01)
r2 = server.ab_pick(r["pair"], "X")
check("pick reveals files", {r2["X_was"], r2["Y_was"]} == {"v1.wav", "v2.wav"}, r2)
check("bad choice rejected", "error" in server.ab_pick(r["pair"], "maybe"))
s = ab.bradley_terry([("a", "b")] * 5 + [("b", "c")] * 5 + [("a", "c")] * 3 + [("c", "a")])
check("Bradley-Terry orders a > b > c", s["a"] > s["b"] > s["c"], s)
c3 = bounce("v3.wav", 0.7, 1.0)
server.ab_pick(server.ab_compare(b_, c3, seconds=4)["pair"], "same")
rk = server.ab_ranking()
check("ranking lists all bounces", len(rk["ranking"]) == 3 and "next_pair" in rk, rk)
check("next pair is real file paths", all(os.path.isfile(p) for p in rk["next_pair"]), rk.get("next_pair"))

print("advice scorecard")
song = os.path.join(tmp, "TRACK.ver1.wav")
open(song, "w").close()
for i in range(9):
    progress.record("song", song, "ref", {}, 3.0 - 0.1 * i)
    progress.outcome("TRACK", "presence shelf", "used")
progress.record("song", song, "ref", {}, 1.0)
for i in range(9):
    progress.outcome("TRACK", "sub boost", "skipped")
card = {c["advice"]: c for c in progress.report()["advice_scorecard"]}
check("advice that keeps helping is promoted", card["presence shelf"]["status"] == "promoted", card["presence shelf"])
check("advice that's always skipped is demoted", card["sub boost"]["status"] == "demoted", card["sub boost"])
check("binomial gate", progress._binom_p(7, 8) < 0.05 and progress._binom_p(6, 8) > 0.05)

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
