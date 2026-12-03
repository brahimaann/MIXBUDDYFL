"""
Blind, level-matched A/B between bounces, and a running ranking.

ab_make cuts the same stretch from two bounces, matches loudness to within
0.2 LU (turning the louder one down, never up), and saves them as X.wav and
Y.wav in random order, so the louder-sounds-better trap and knowing which is
which are both out of the way. ab_pick records the pick. ab_ranking fits a
Bradley-Terry model (MM algorithm, numpy) over every pick so far and suggests
the next most useful pair (the two closest in score).

Files: ~/.mix-buddy/ab/<pair>/X.wav, Y.wav; picks in ~/.mix-buddy/ab.jsonl.
"""
from __future__ import annotations

import json
import os
import random
import time

import numpy as np
import soundfile as sf

import dsp


def _home():
    base = os.environ.get("MIXBUDDY_HOME") or os.path.join(os.path.expanduser("~"), ".mix-buddy")
    os.makedirs(base, exist_ok=True)
    return base


def _log():
    return os.path.join(_home(), "ab.jsonl")


def _rows():
    if not os.path.exists(_log()):
        return []
    with open(_log(), encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def _append(row):
    with open(_log(), "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def make(a_path: str, b_path: str, seconds: float = 20.0, start_s: float = -1.0) -> dict:
    A, B = dsp.load_audio(a_path), dsp.load_audio(b_path)
    if A.sample_rate != B.sample_rate:
        return {"error": f"Sample rates differ ({A.sample_rate} vs {B.sample_rate}); bounce both at the same rate."}
    fs = A.sample_rate
    xa, xb = A.samples, B.samples
    xa = xa if xa.ndim == 2 else np.stack([xa, xa], 1)
    xb = xb if xb.ndim == 2 else np.stack([xb, xb], 1)
    n = min(len(xa), len(xb), int(seconds * fs))
    s = int(start_s * fs) if start_s >= 0 else max(0, (min(len(xa), len(xb)) - n) // 2)
    xa, xb = xa[s:s + n, :2], xb[s:s + n, :2]
    la, lb = dsp.integrated_loudness_lufs(xa, fs), dsp.integrated_loudness_lufs(xb, fs)
    if not (np.isfinite(la) and np.isfinite(lb)):
        return {"error": "One of the clips is silent in that stretch; pick another start_s."}
    if la > lb:
        xa = xa * 10 ** ((lb - la) / 20)
    else:
        xb = xb * 10 ** ((la - lb) / 20)
    la2, lb2 = dsp.integrated_loudness_lufs(xa, fs), dsp.integrated_loudness_lufs(xb, fs)
    pair = time.strftime("%Y%m%d-%H%M%S") + f"-{random.randint(0, 0xfff):03x}"
    d = os.path.join(_home(), "ab", pair)
    os.makedirs(d, exist_ok=True)
    flip = random.random() < 0.5
    xs = {"X": xb if flip else xa, "Y": xa if flip else xb}
    for k, x in xs.items():
        sf.write(os.path.join(d, f"{k}.wav"), x.astype(np.float32), fs)
    key = {"X": os.path.basename(b_path if flip else a_path), "Y": os.path.basename(a_path if flip else b_path)}
    _append({"kind": "pair", "pair": pair, "key": key, "paths": [a_path, b_path], "time": pair,
             "loudness_matched_lu": round(abs(la2 - lb2), 2), "start_s": round(s / fs, 1)})
    return {"pair": pair, "X": os.path.join(d, "X.wav"), "Y": os.path.join(d, "Y.wav"),
            "loudness_difference_lu": round(abs(la2 - lb2), 2), "clip_seconds": round(n / fs, 1),
            "how": "Listen to X and Y (loop them, switch back and forth), then tell MixBuddy which is better "
                   "(or 'same'). Which file is which stays hidden until you pick."}


def pick(pair: str, choice: str) -> dict:
    choice = choice.strip().upper()
    if choice not in ("X", "Y", "SAME"):
        return {"error": "choice must be X, Y or same"}
    p = next((r for r in _rows() if r.get("kind") == "pair" and r["pair"] == pair), None)
    if not p:
        return {"error": f"No A/B pair {pair}."}
    row = {"kind": "pick", "pair": pair, "choice": choice, "time": time.strftime("%Y-%m-%dT%H:%M:%S")}
    if choice != "SAME":
        row["winner"], row["loser"] = p["key"][choice], p["key"]["Y" if choice == "X" else "X"]
    else:
        row["tie"] = [p["key"]["X"], p["key"]["Y"]]
    _append(row)
    return {"recorded": True, "X_was": p["key"]["X"], "Y_was": p["key"]["Y"], **ranking()}


def bradley_terry(wins: list[tuple[str, str]], iters: int = 200) -> dict:
    """MM algorithm (Hunter 2004) with a light prior (one virtual tie vs an
    average item) so items that never lost don't run off to infinity."""
    items = sorted({x for w in wins for x in w})
    if not items:
        return {}
    idx = {k: i for i, k in enumerate(items)}
    n = len(items)
    W = np.zeros((n, n))
    for a, b in wins:
        W[idx[a], idx[b]] += 1
    p = np.ones(n)
    for _ in range(iters):
        num = W.sum(1) + 0.5
        den = np.array([sum((W[i, j] + W[j, i]) / (p[i] + p[j]) for j in range(n) if j != i) + 1 / (p[i] + 1)
                        for i in range(n)])
        p = num / den
        p = p / np.exp(np.mean(np.log(p)))
    return {k: float(np.log(p[idx[k]])) for k in items}


def ranking() -> dict:
    rows = _rows()
    wins = []
    for r in rows:
        if r.get("kind") != "pick":
            continue
        if "winner" in r:
            wins.append((r["winner"], r["loser"]))
        else:  # a tie counts half each way
            a, b = r["tie"]
            wins += [(a, b), (b, a)]
    if not wins:
        return {"ranking": [], "picks": 0}
    s = bradley_terry(wins)
    count = {}
    for a, b in wins:
        count[a] = count.get(a, 0) + 1
        count[b] = count.get(b, 0) + 1
    rank = sorted(s, key=lambda k: -s[k])
    out = {"picks": sum(r.get("kind") == "pick" for r in rows),
           "ranking": [{"bounce": k, "score": round(s[k], 2), "comparisons": count[k]} for k in rank]}
    if len(rank) >= 3:  # next most informative pair: closest scores, fewest comparisons
        best = min(((a, b) for i, a in enumerate(rank) for b in rank[i + 1:]),
                   key=lambda ab: abs(s[ab[0]] - s[ab[1]]) + 0.1 * (count[ab[0]] + count[ab[1]]))
        paths = {}
        for r in rows:
            if r.get("kind") == "pair":
                for p in r["paths"]:
                    paths[os.path.basename(p)] = p
        out["next_pair"] = [paths.get(b, b) for b in best]
    return out
