"""
Session brief: the top 3 things to watch before a mixing session, from the
user's bounce history (history.json from MixBuddy Lab: every old dated
bounce) plus every bounce MixBuddy has checked since (the event store).

For each habit it looks at the beat-aware residual (value minus what songs
built like that one usually have) when it can, so a run of bright afro
songs doesn't read as "getting brighter". Then:
  - EWMA (lambda 0.15) of the residual: where the habit sits now
  - the shift point: the date that best splits the history into before/after
  - trend: recent 20 vs the 20 before
Priority = how far off now + how fast it's getting worse.
"""
from __future__ import annotations

import json
import os

import numpy as np

import progress
import targets

HABITS = {
    "mix.band_share_db.high_mids": ("2-6 kHz presence", +1,
                                    "Presence shelf on the vocal from ~3 kHz first, then a gentle lift on the bus."),
    "mix.band_share_db.low_bass": ("60-200 Hz build-up", -1,
                                   "High-pass the vocal ~90 Hz and pull the 808/kick 2-3 dB in 60-200 Hz."),
    "mix.band_share_db.low_mids": ("200-500 Hz mud", -1,
                                   "Cut 2-3 dB around 250 Hz on the vocal; check the beat bus too."),
    "mix.band_share_db.mid_range": ("500 Hz-2 kHz body", 0, ("Mids are thin: ease the mid cuts on the vocal and beat.",
                                                            "Dip the beat 500 Hz-2 kHz before raising the vocal.")),
    "mix.band_share_db.sub_bass": ("deep sub (20-60 Hz)", +1,
                                   "Check the 808 note; try it an octave lower or add a sine sub layer."),
    "mix.side_minus_mid_db.high": ("high-end width", 0, ("Widen ad-libs and hats in the hook, keep the lead centred.",
                                                          "Top end is wide: check mono, narrow hats/reverb a little.")),
}
LAMBDA = 0.15


def history_path() -> str | None:
    p = os.environ.get("MIXBUDDY_HISTORY", "")
    if p and os.path.isfile(p):
        return p
    t = targets.targets_path()
    for d in ([os.path.dirname(t)] if t else []) + [os.environ.get("MIXBUDDY_HOME") or
                                                    os.path.join(os.path.expanduser("~"), ".mix-buddy")]:
        p = os.path.join(d, "history.json")
        if os.path.isfile(p):
            return p
    return None


def _change_points() -> dict:
    """Regime changes per habit found by the lab (ruptures PELT) in history.json."""
    hp = history_path()
    if not hp:
        return {}
    with open(hp, encoding="utf-8") as fh:
        return json.load(fh).get("change_points", {})


def _series(t: dict | None):
    rows = []
    hp = history_path()
    if hp:
        with open(hp, encoding="utf-8") as fh:
            for b in json.load(fh)["bounces"]:
                rows.append({"date": b["date"], "song": b["song"], "m": b["metrics"], "res": b.get("residual", {})})
    for r in progress.rows():
        if r.get("kind") in ("song", "targets") and r.get("metrics"):
            m = dict(r["metrics"])
            res = {}
            if t:
                c = targets.conditional_check(m, t, "genre:rap") or {}
                res = {x["metric"]: round(x["value"] - x["expected"], 2) for x in c.get("checked", [])}
            rows.append({"date": (r.get("file_time") or r["time"])[:10], "song": r["song"], "m": m, "res": res})
    rows.sort(key=lambda r: r["date"])
    return rows


def _shift(v, dates, min_size=10):
    best = None
    for i in range(min_size, len(v) - min_size):
        d = np.mean(v[i:]) - np.mean(v[:i])
        sd = np.sqrt((np.var(v[:i]) + np.var(v[i:])) / 2) + 1e-9
        if best is None or abs(d) / sd > abs(best[1]):
            best = (i, d / sd, d)
    if best and abs(best[1]) > 1.0:
        return {"date": dates[best[0]], "change_db": round(float(best[2]), 1)}
    return None


def brief(group: str = "genre:rap") -> dict:
    t = targets.load_targets()
    rows = _series(t)
    if len(rows) < 12:
        return {"summary": "Not enough bounce history yet (need about 12 bounces).", "bounces": len(rows)}
    g = ((t or {}).get("groups", {}).get(group) or {}).get("metrics", {})
    items = []
    cpts = _change_points()
    for k, (name, good, fix) in HABITS.items():
        use_res = sum(k in r["res"] for r in rows) >= 12
        pts = [(r["date"], r["res"][k] if use_res else r["m"][k]) for r in rows
               if (k in r["res"] if use_res else k in r["m"])]
        if len(pts) < 12:
            continue
        dates = [p[0] for p in pts]
        v = np.array([p[1] for p in pts], float)
        if not use_res:  # compare with the genre's typical value instead
            if k not in g:
                continue
            v = v - g[k]["p50"]
            sd = max((g[k]["p90"] - g[k]["p10"]) / 2.56, 0.5)
        else:
            cm = (t.get("conditional", {}).get("mix", {}).get("targets", {}).get(k) or {})
            sd = cm.get("sd") or float(np.std(v))
        e = v[0]
        for x in v[1:]:
            e = LAMBDA * x + (1 - LAMBDA) * e
        recent, before = v[-20:], v[-40:-20] if len(v) >= 40 else v[:-20]
        trend = float(np.mean(recent) - np.mean(before)) if len(before) else 0.0
        off = e / sd
        # "worse" = moving away from 0 (or against the good direction)
        if good:
            worsening = -trend * good / sd
            badness = max(0.0, -off * good)
        else:
            worsening = (abs(np.mean(recent)) - abs(np.mean(before))) / sd if len(before) else 0.0
            badness = abs(off)
        score = badness + max(0.0, worsening)
        if isinstance(fix, tuple):
            fix = fix[1] if e > 0 else fix[0]
        item = {"habit": name, "metric": k, "now_vs_expected_db": round(float(e), 1),
                "typical_miss_db": round(float(sd), 1), "trend_db": round(trend, 1),
                "direction": "worse" if worsening > 0.3 else "better" if worsening < -0.3 else "steady",
                "beat_aware": use_res, "bounces": len(v), "priority": round(float(score), 2), "first_move": fix}
        cps = [c for c in cpts.get(k, []) if c["bounces_after"] >= 10]
        if cps:  # every lasting shift the lab found, newest last
            item["shifts"] = [{"date": c["date"], "change_db": round(c["after"] - c["before"], 1)} for c in cps]
            item["shift"] = item["shifts"][-1]
        else:
            sh = _shift(v, dates)
            if sh:
                item["shift"] = sh
        items.append(item)
    items.sort(key=lambda x: -x["priority"])
    top = [i for i in items if i["priority"] > 0.4][:3]
    keep = [i["habit"] for i in items if i["direction"] == "better" and i not in top]
    lines = [f"{n + 1}. {i['habit']}: {i['now_vs_expected_db']:+} dB vs expected"
             f" ({i['direction']}). {i['first_move']}" for n, i in enumerate(top)]
    return {"summary": ("Watch today: " + " | ".join(lines)) if lines else "No habit is off right now.",
            "top": top, "improving": keep, "all": items, "bounces": len(rows),
            "latest": rows[-1]["date"]}
