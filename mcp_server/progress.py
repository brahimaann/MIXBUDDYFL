"""
Progress log: every comparison MixBuddy runs is stored in
~/.mix-buddy/mixbuddy_events.db (SQLite, part of Python; or $MIXBUDDY_HOME),
so it can show how a song moved from bounce to bounce, and how mixes drift
over weeks. An older progress.jsonl is imported once on first use and left
in place.

Each row: time, song (from the file name), file, file time, what it was
compared against, a score (mean distance from the target, lower is closer),
the six band shares, the vocal-over-beat numbers when stems were given, and
the moves MixBuddy suggested. Outcomes (used / changed / skipped) come from
log_suggestion_outcome.
"""
from __future__ import annotations

import json
import os
import re
import sqlite3
import time

import numpy as np

KEY = ("mix.band_share_db.", "mix.level_range_db", "mix.side_minus_mid_db.high", "bpm", "relations.vocal_over_beat_kw_db", "relations.vocal_over_beat_200_5k_db",
       "mix.correlation", "mix.transient_ratio", "mix.lufs", "stems.vocals.band_share_db.high_mids")
HABITS = {  # Brahima's known habits (my_fingerprint.md): metric, direction that's good
    "mix.band_share_db.high_mids": ("dark top end", +1),
    "mix.band_share_db.low_bass": ("crowded 60-200 Hz", -1),
    "mix.band_share_db.sub_bass": ("light deep sub", +1),
    "relations.vocal_over_beat_200_5k_db": ("vocal a bit low", +1),
}


def _home() -> str:
    base = os.environ.get("MIXBUDDY_HOME") or os.path.join(os.path.expanduser("~"), ".mix-buddy")
    os.makedirs(base, exist_ok=True)
    return base


def path() -> str:
    """The event store (SQLite)."""
    return os.path.join(_home(), "mixbuddy_events.db")


SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  time TEXT NOT NULL,
  kind TEXT NOT NULL,          -- song | targets | outcome
  song TEXT,
  action TEXT,                 -- outcomes: applied_exact | applied_modified | rejected
  row TEXT NOT NULL            -- the full event as JSON
);
CREATE INDEX IF NOT EXISTS events_song ON events(song);
CREATE INDEX IF NOT EXISTS events_kind ON events(kind);
CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT);
"""
ACTION_NAMES = {"used": "applied_exact", "changed": "applied_modified", "skipped": "rejected"}


def _db() -> sqlite3.Connection:
    con = sqlite3.connect(path())
    con.executescript(SCHEMA)
    if not con.execute("SELECT 1 FROM meta WHERE k='jsonl_imported'").fetchone():
        old = os.path.join(_home(), "progress.jsonl")
        if os.path.exists(old):
            with open(old, encoding="utf-8") as fh:
                for line in fh:
                    if line.strip():
                        _insert(con, json.loads(line))
        con.execute("INSERT OR REPLACE INTO meta VALUES ('jsonl_imported', ?)", (time.strftime("%Y-%m-%dT%H:%M:%S"),))
        con.commit()
    return con


def _insert(con, row: dict) -> None:
    con.execute("INSERT INTO events(time, kind, song, action, row) VALUES (?,?,?,?,?)",
                (row.get("time", ""), row.get("kind", ""), row.get("song"),
                 ACTION_NAMES.get(row.get("action"), row.get("action")), json.dumps(row, ensure_ascii=False)))


def _append(row: dict) -> None:
    con = _db()
    try:
        with con:
            _insert(con, row)
    finally:
        con.close()


def song_name(file_path: str) -> str:
    """'MYGIRL3X.ver2.wav', 'MYGIRL3X v3 master.wav' -> 'mygirl3x'."""
    n = os.path.splitext(os.path.basename(file_path))[0]
    n = re.split(r"[._ ]+(?:v|ver|version|mix|master|mas|mstr|final|bounce|demo|rough)\d*\b", n, flags=re.I)[0]
    n = re.sub(r"[._ ]+\d{3,8}$", "", n)
    return re.sub(r"[^a-z0-9]+", " ", n.lower()).strip() or "unknown"


def record(kind: str, file_path: str, against: str, metrics: dict, score: float | None,
           suggestions: list | None = None, song: str = "") -> dict:
    row = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "kind": kind,
           "song": song or song_name(file_path), "file": os.path.basename(file_path),
           "file_time": time.strftime("%Y-%m-%dT%H:%M", time.localtime(os.path.getmtime(file_path)))
           if os.path.exists(file_path) else "",
           "against": against, "score": None if score is None else round(float(score), 2),
           "metrics": {k: round(v, 2) for k, v in metrics.items() if k.startswith(KEY)}}
    if suggestions:
        row["suggested"] = suggestions
    _append(row)
    return row


def outcome(song: str, suggestion: str, action: str, note: str = "") -> dict:
    row = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "kind": "outcome", "song": song_name(song) if "." in song else song.lower(),
           "suggestion": suggestion, "action": action, "note": note}
    _append(row)
    return row


def rows() -> list[dict]:
    con = _db()
    try:
        return [json.loads(r[0]) for r in con.execute("SELECT row FROM events ORDER BY id")]
    finally:
        con.close()


def report(song: str = "", last: int = 30) -> dict:
    all_rows = rows()
    checks = [r for r in all_rows if r.get("kind") != "outcome"]
    if song:
        s = song_name(song) if "." in song else re.sub(r"[^a-z0-9]+", " ", song.lower()).strip()
        checks = [r for r in checks if r["song"] == s or s in r["song"]]
    if not checks:
        return {"summary": "Nothing logged yet" + (f" for {song}" if song else "") + ".", "entries": 0}
    out = {"entries": len(checks)}
    # per song: first vs latest
    by = {}
    for r in checks:
        by.setdefault(r["song"], []).append(r)
    songs = []
    for name, rs in by.items():
        a, b = rs[0], rs[-1]
        d = {"song": name, "checks": len(rs), "first": a["time"][:10], "latest": b["time"][:10]}
        if a.get("score") is not None and b.get("score") is not None and len(rs) > 1:
            d["score_first"], d["score_latest"] = a["score"], b["score"]
            d["closer"] = b["score"] < a["score"]
        moved = {k: round(b["metrics"][k] - a["metrics"][k], 1) for k in b["metrics"]
                 if k in a["metrics"] and abs(b["metrics"][k] - a["metrics"][k]) >= 1.0}
        if moved:
            d["moved_db"] = moved
        songs.append(d)
    out["songs"] = sorted(songs, key=lambda d: d["latest"], reverse=True)[:last]
    # habits over the most recent checks (one per song, latest)
    latest = [rs[-1] for rs in by.values()][-last:]
    habits = []
    for k, (name, good) in HABITS.items():
        vals = [r["metrics"][k] for r in latest if k in r["metrics"]]
        if len(vals) >= 4:
            half = len(vals) // 2
            trend = float(np.median(vals[half:]) - np.median(vals[:half]))
            habits.append({"habit": name, "metric": k, "recent_median": round(float(np.median(vals[half:])), 1),
                           "trend_db": round(trend, 1),
                           "direction": "better" if trend * good > 0.5 else "worse" if trend * good < -0.5 else "flat"})
    if habits:
        out["habits"] = habits
    outs = [r for r in all_rows if r.get("kind") == "outcome"]
    if outs:
        tally = {}
        for r in outs:
            tally.setdefault(r["suggestion"], {}).setdefault(r["action"], 0)
            tally[r["suggestion"]][r["action"]] += 1
        out["suggestion_outcomes"] = tally
        out["advice_scorecard"] = scorecard(all_rows)
    closer = [d for d in songs if "closer" in d]
    out["summary"] = (f"{len(checks)} checks across {len(by)} songs"
                      + (f"; {sum(d['closer'] for d in closer)} of {len(closer)} re-checked songs got closer to target"
                         if closer else "") + ".")
    return {"summary": out.pop("summary"), **out}


def _binom_p(k: int, n: int) -> float:
    """One-sided P(X >= k) for X ~ Binomial(n, 0.5)."""
    from math import comb
    return sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n


def scorecard(all_rows: list[dict]) -> list[dict]:
    """Which advice works for this user. A 'win' = they used (or changed) the
    advice and the song's next check came out closer to target than the check
    before the advice. Lifecycle: candidate (< 8 tries), promoted (one-sided
    binomial p < 0.05, e.g. 7 of 8), demoted (shrunk win rate < 45% or skipped
    > 65% of the time), else probation."""
    # log order is time order (append-only), so use positions, not timestamps
    checks = [(i, r) for i, r in enumerate(all_rows)
              if r.get("kind") in ("song", "targets") and r.get("score") is not None]
    cards = {}
    for j, o in enumerate(all_rows):
        if o.get("kind") != "outcome":
            continue
        c = cards.setdefault(o["suggestion"], {"advice": o["suggestion"], "tries": 0, "wins": 0, "skipped": 0})
        if o["action"] == "skipped":
            c["skipped"] += 1
            continue
        before = [r for i, r in checks if r["song"] == o["song"] and i < j]
        after = [r for i, r in checks if r["song"] == o["song"] and i > j]
        if before and after:
            c["tries"] += 1
            c["wins"] += int(after[0]["score"] < before[-1]["score"])
    out = []
    for c in cards.values():
        n, w = c["tries"], c["wins"]
        shrunk = (w + 2) / (n + 4)  # Beta(2,2) prior
        skip_rate = c["skipped"] / max(1, c["skipped"] + n)
        if c["skipped"] + n >= 8 and skip_rate > 0.65:
            status = "demoted"
        elif n < 8:
            status = "candidate"
        elif _binom_p(w, n) < 0.05:
            status = "promoted"
        elif shrunk < 0.45:
            status = "demoted"
        else:
            status = "probation"
        out.append({**c, "win_rate": round(shrunk, 2), "status": status})
    return sorted(out, key=lambda c: (-c["tries"], c["advice"]))
