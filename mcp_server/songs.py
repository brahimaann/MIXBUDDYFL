"""
Compare a mix against one sample song, and find the songs in the measured
library (MixBuddy Lab's library.json) that are built most like it.

The sample song can be any audio file, or the name of a song in the library
(then its stored numbers are used, including vocal-vs-beat if the lab split
it into stems).

"Closest songs" uses Ledoit-Wolf Mahalanobis distance on arrangement
features only (tempo, punch, 808 weight, width, movement). It never matches on
the things you might be trying to fix (low-mids, presence, highs), so a dark
mix doesn't just find the darkest references.

library.json is looked for at $MIXBUDDY_LIBRARY, then next to targets.json.
"""
from __future__ import annotations

import difflib
import json
import os
import re

import numpy as np

import lab_features
import targets

ANCHORS = ("bpm", "mix.transient_ratio", "mix.band_share_db.sub_bass", "mix.correlation",
           "mix.level_range_db")
BANDS = ("sub_bass", "low_bass", "low_mids", "mid_range", "high_mids", "highs")
_cache = {}


def library_path() -> str | None:
    p = os.environ.get("MIXBUDDY_LIBRARY", "")
    if p and os.path.isfile(p):
        return p
    t = targets.targets_path()
    if t:
        p = os.path.join(os.path.dirname(t), "library.json")
        if os.path.isfile(p):
            return p
    home = os.environ.get("MIXBUDDY_HOME") or os.path.join(os.path.expanduser("~"), ".mix-buddy")
    p = os.path.join(home, "library.json")
    return p if os.path.isfile(p) else None


def load_library() -> list[dict]:
    p = library_path()
    if not p:
        return []
    mt = os.path.getmtime(p)
    if _cache.get("p") != (p, mt):
        with open(p, encoding="utf-8") as fh:
            _cache["songs"] = json.load(fh)["songs"]
        _cache["p"] = (p, mt)
    return _cache["songs"]


def _key(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def find_song(name: str, songs: list[dict]) -> tuple[dict | None, list[str]]:
    """Best match by title (and 'title - artist'); also returns close names."""
    q = _key(name)
    labels = {}
    for s in songs:
        t = re.sub(r"\s*\[\w{22}\]", "", s["title"])
        for lab in (t, label(s)):
            labels.setdefault(_key(lab), s)
    if q in labels:
        return labels[q], []
    hits = [k for k in labels if q and q in k]
    if len(hits) == 1:
        return labels[hits[0]], []
    close = difflib.get_close_matches(q, list(labels), n=5, cutoff=0.55)
    pool = hits or close
    if pool:
        best = max(pool, key=lambda k: difflib.SequenceMatcher(None, q, k).ratio())
        return labels[best], [label(labels[k]) for k in pool[:5] if labels[k] is not labels[best]]
    return None, []


def label(s: dict) -> str:
    a = s.get("artists", "")
    out = f"{s['title']} - {a}" if a else s["title"]
    return re.sub(r"\s*\[\w{22}\]", "", out)


def measure_file(path: str, vocal_path: str = "", beat_path: str = "") -> dict:
    m = targets.measure(path, vocal_path, beat_path)
    x, fs = targets._stereo_middle(path)
    m["bpm"] = lab_features.rough_bpm(x.mean(axis=1), fs)
    return m


def _fold(bpm: float) -> float:
    # treat half/double time alike: 70-140 on a log scale
    while bpm and bpm < 70:
        bpm *= 2
    while bpm >= 140:
        bpm /= 2
    return np.log2(bpm) if bpm else np.nan


def _vec(m: dict) -> np.ndarray:
    return np.array([_fold(m.get("bpm", 0)) if k == "bpm" else m.get(k, np.nan) for k in ANCHORS], float)


def ledoit_wolf(X: np.ndarray) -> np.ndarray:
    """Shrunk covariance (Ledoit & Wolf 2004), numpy only."""
    n, p = X.shape
    Xc = X - X.mean(0)
    S = Xc.T @ Xc / n
    mu = np.trace(S) / p
    d2 = np.sum((S - mu * np.eye(p)) ** 2)
    b2 = sum(np.sum((np.outer(x, x) - S) ** 2) for x in Xc) / n ** 2
    shrink = min(b2, d2) / d2 if d2 > 0 else 1.0
    return shrink * mu * np.eye(p) + (1 - shrink) * S


def nearest(m: dict, songs: list[dict], k: int = 5, genre: str = "", exclude_id: str = "") -> list[dict]:
    pool = [s for s in songs if (not genre or s.get("genre") == genre) and s.get("id") != exclude_id]
    V = np.array([_vec(s["metrics"]) for s in pool])
    ok = ~np.isnan(V).any(1)
    pool, V = [s for s, o in zip(pool, ok) if o], V[ok]
    q = _vec(m)
    if len(pool) < 8 or np.isnan(q).any():
        return []
    mu, sd = V.mean(0), V.std(0) + 1e-9
    Z, qz = (V - mu) / sd, (q - mu) / sd
    P = np.linalg.inv(ledoit_wolf(Z))
    D = Z - qz
    d = np.sqrt(np.einsum("ij,jk,ik->i", D, P, D))
    out, seen = [], set()
    for i in np.argsort(d):
        s = pool[i]
        if len(out) >= k:
            break
        if d[i] < 0.01 or label(s) in seen:  # the same song (or a duplicate copy)
            continue
        seen.add(label(s))
        out.append({"song": label(s), "genre": s.get("genre"), "style": s.get("style", ""),
                    "vibe": s.get("vibe", ""), "bpm": s["metrics"].get("bpm"), "distance": round(float(d[i]), 2)})
    return out




def compare(mine: dict, ref: dict, stage: str = "mix") -> list[dict]:
    """Metric-by-metric differences that matter, biggest first."""
    rows = []
    for k, v in mine.items():
        r = ref.get(k)
        if r is None or k == "bpm" or k.endswith("_hz"):  # brightness is covered by band_gap_db
            continue
        if stage == "mix" and k.endswith(targets.LEVEL_SUFFIXES):
            continue
        if k.endswith("_hz"):
            tol = 0.15 * abs(r)
        elif "masking_index" in k or k.endswith(("correlation", "transient_ratio", "active_ratio")):
            tol = 0.05
        else:
            tol = 1.5
        diff = v - r
        if abs(diff) > tol:
            rows.append({"metric": k, "mine": round(v, 2), "sample": round(r, 2), "diff": round(diff, 2),
                         "how_far": round(abs(diff) / tol, 2)})
    rows.sort(key=lambda r: -r["how_far"])
    return rows


def band_gap(mine: dict, ref: dict, prefix: str = "mix.band_share_db.") -> dict:
    return {b: mine[prefix + b] - ref[prefix + b] for b in BANDS if prefix + b in mine and prefix + b in ref}
