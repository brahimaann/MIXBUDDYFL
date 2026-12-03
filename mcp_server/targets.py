"""
Read targets.json from MixBuddy Lab and check a mix against it.

MixBuddy Lab (github.com/brahimaann/mixbuddy-lab) measures many songs and
writes targets.json: the normal range (p10..p90) of each metric, by genre.
This module only reads that file. The measuring code is lab_features.py, a
byte-for-byte copy of the lab's lab/features.py, so both sides measure the
same way. Copy it again whenever the lab's features.py changes.

Where targets.json is looked for, first hit wins:
  $MIXBUDDY_TARGETS, $MIXBUDDY_HOME/targets.json, ~/.mix-buddy/targets.json
"""
from __future__ import annotations

import json
import os

import numpy as np

import dsp
import lab_features

PCTS = (10, 25, 50, 75, 90)
MAX_SECONDS = 90  # same default as the lab: the middle 90 s of the song


def targets_path() -> str | None:
    home = os.environ.get("MIXBUDDY_HOME") or os.path.join(os.path.expanduser("~"), ".mix-buddy")
    for p in (os.environ.get("MIXBUDDY_TARGETS", ""), os.path.join(home, "targets.json")):
        if p and os.path.isfile(p):
            return p
    return None


def load_targets() -> dict | None:
    p = targets_path()
    if not p:
        return None
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def _stereo_middle(path: str):
    audio = dsp.load_audio(path)
    x = audio.samples
    if x.ndim == 1:
        x = np.stack([x, x], axis=1)
    x = x[:, :2]
    n = int(MAX_SECONDS * audio.sample_rate)
    if len(x) > n:
        start = (len(x) - n) // 2
        x = x[start:start + n]
    return x, audio.sample_rate


def _flatten(d, prefix):
    for k, v in d.items():
        key = f"{prefix}.{k}"
        if isinstance(v, dict):
            yield from _flatten(v, key)
        elif isinstance(v, (int, float)) and not isinstance(v, bool) and np.isfinite(v):
            yield key, float(v)


def measure(mix_path: str, vocal_path: str = "", beat_path: str = "") -> dict:
    """Same metric names as the lab: mix.*, stems.vocals.*, relations.*"""
    envs, metrics = {}, {}
    x, fs = _stereo_middle(mix_path)
    summary, envs["mix"] = lab_features.analyze_stem(x, fs, "mix")
    metrics.update(_flatten(summary, "mix"))
    if vocal_path:
        v, vfs = _stereo_middle(vocal_path)
        summary, envs["vocals"] = lab_features.analyze_stem(v, vfs, "vocals")
        if not summary.get("silent"):
            metrics.update(_flatten(summary, "stems.vocals"))
    if beat_path:
        b, _ = _stereo_middle(beat_path)
        # The beat counts as "everything but the vocal" for the relations.
        _, envs["other"] = lab_features.analyze_stem(b, fs, "other")
    rel = lab_features.between_stems(envs)
    rel.pop("stem_vs_mix_db", None)  # only meaningful with all four stems
    metrics.update(_flatten(rel, "relations"))
    return metrics


def _tolerance(key, t):
    if key.endswith("_hz"):
        return 0.05 * abs(t["p50"])
    if "db" in key or "lufs" in key:
        return 0.5
    return 0.02


LEVEL_SUFFIXES = (".lufs", ".true_peak_dbfs", ".crest_db")


def check(metrics: dict, targets: dict, group: str = "all", stage: str = "mix") -> dict:
    """stage="mix" skips absolute level/peak metrics (a pre-master mix is
    meant to be quieter and peakier than the finished masters in a crate)."""
    groups = targets.get("groups", {})
    used = group if group in groups else "all"
    g = groups.get(used, {"n_songs": 0, "metrics": {}})
    outside, inside = [], 0
    for k, v in metrics.items():
        if stage == "mix" and k.endswith(LEVEL_SUFFIXES):
            continue
        t = g["metrics"].get(k)
        if not t:
            continue
        tol = _tolerance(k, t)
        if v < t["p10"] - tol:
            far = (t["p10"] - v) / max(t["p50"] - t["p10"], tol)
            side = "below"
        elif v > t["p90"] + tol:
            far = (v - t["p90"]) / max(t["p90"] - t["p50"], tol)
            side = "above"
        else:
            inside += 1
            continue
        outside.append({"metric": k, "value": round(v, 2), "side": side,
                        "normal_range": [t["p10"], t["p90"]], "typical": t["p50"],
                        "how_far": round(far, 2)})
    outside.sort(key=lambda r: -r["how_far"])
    return {"group": used, "group_songs": g["n_songs"], "stage": stage,
            "inside": inside, "outside": outside,
            "available_groups": sorted(groups)}
