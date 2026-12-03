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
        bsum, envs["other"] = lab_features.analyze_stem(b, fs, "other")
        if not bsum.get("silent"):
            metrics.update(_flatten({"band_share_db": bsum.get("band_share_db", {})}, "beat"))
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
LOSSLESS_ONLY = (".true_peak_dbfs",)


def check(metrics: dict, targets: dict, group: str = "all", stage: str = "mix") -> dict:
    """stage="mix" skips absolute level/peak metrics (a pre-master mix is
    meant to be quieter and peakier than the finished masters in a crate)."""
    groups = targets.get("groups", {})
    used = group if group in groups else "all"
    g = groups.get(used, {"n_songs": 0, "metrics": {}})
    lossless = groups.get("source:lossless", {}).get("metrics", {})
    outside, inside = [], 0
    for k, v in metrics.items():
        if stage == "mix" and k.endswith(LEVEL_SUFFIXES):
            continue
        t = g["metrics"].get(k)
        if t is None and k.endswith(LOSSLESS_ONLY):
            t = lossless.get(k)  # true peak comes from lossless references only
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


GENRE_OF = {"rap": "rap", "rnb-trapsoul": "rnb-trapsoul", "afro-dancehall": "afro-dancehall"}


def _bpm_fold(bpm):
    if not bpm:
        return float("nan")
    while bpm < 70:
        bpm *= 2
    while bpm >= 140:
        bpm /= 2
    return float(np.log2(bpm))


def conditional_check(metrics: dict, t: dict, group: str = "all") -> dict | None:
    """Beat-aware targets: what songs built like this one (tempo, punch, 808,
    width, beat tone) usually have, from the lab's cross-validated model.
    Only targets that beat the plain genre median in cross-validation are
    stored, and only misses bigger than that model's typical error are flagged."""
    cond = t.get("conditional") or {}
    g = group.split(":", 1)[1].split("/")[0] if ":" in group else ""
    a_vals = dict(metrics)
    a_vals["bpm_fold"] = _bpm_fold(metrics.get("bpm", 0))
    for gg in ("rap", "rnb-trapsoul", "afro-dancehall"):
        a_vals[f"genre={gg}"] = float(g == gg)
    out = {"checked": [], "off": [], "notes": []}
    for name, model in cond.items():
        if not isinstance(model, dict) or "anchors" not in model:
            continue
        a = np.array([a_vals.get(k, np.nan) for k in model["anchors"]], float)
        if not np.isfinite(a).all():
            continue
        unusual = [k for k, (lo, hi) in model.get("anchor_range", {}).items()
                   if not lo <= a_vals[k] <= hi]
        if unusual:
            out["notes"].append(f"{name} model: this song is unusual in {', '.join(unusual)}, "
                                "so its expected values are less certain.")
        for tk, e in model["targets"].items():
            if "slopes" not in e or tk not in metrics:
                continue
            exp = e["intercept"] + float(np.dot(e["slopes"], a))
            v = metrics[tk]
            row = {"metric": tk, "value": round(v, 2), "expected": round(exp, 2), "sd": e["sd"],
                   "model": name, "songs": model["n_songs"]}
            out["checked"].append(row)
            z = (v - exp) / e["sd"]
            if abs(z) > 1.28:  # outside the middle 80%, like p10-p90
                row["side"] = "above" if z > 0 else "below"
                row["how_far"] = round(abs(z), 2)
                out["off"].append(row)
    if not out["checked"]:
        return None
    out["off"].sort(key=lambda r: -r["how_far"])
    return out
