"""
Two-stage bus check from clean FL Studio exports (no stem separation).

Export with File > Export > Wave file, "Split mixer tracks" ticked. Every
mixer insert becomes its own file, so the vocal and the beat are exact,
with no Demucs bleed.

Stage 1, inside each group:
  - low end: kick vs 808 (who owns 40-120 Hz, how often they collide,
    whether the 808 ducks when the kick hits)
  - vocals: ad-libs vs lead level
Stage 2, between groups:
  - vocal bus vs beat bus: level, masking only while the vocal plays,
    dynamic-EQ targets for the beat keyed from the vocal
  - sections: hook vs verse lift in loudness, width and vocal margin

Groups are guessed from the insert names (shown in the result, so a wrong
guess is easy to see) or given explicitly.
"""
from __future__ import annotations

import os
import re

import numpy as np

import dsp
import lab_features

KEYS = {
    "mix": ["master"],
    "vocal_bus": ["vox bus", "vocal bus", "vocals bus", "vox_bus", "vocal_bus", "vocbus", "voxbus"],
    "adlibs": ["adlib", "ad lib", "ad-lib", "adlibs"],
    "vocal": ["lead", "vox", "vocal", "dbl", "double", "harm", "hook", "para", "verse"],
    "vocal_fx": ["verb", "reverb", "delay", "throw", "slap", "echo"],
    "kick": ["kick"],
    "bass808": ["808", "bass", "sub"],
    "beat": ["beat", "inst", "music", "drum", "hat", "snare", "clap", "perc", "melody", "keys",
             "pad", "sample", "loop", "2 track", "2trk", "piano", "guitar", "synth", "strings"],
}
AUDIO = (".wav", ".flac", ".aif", ".aiff", ".mp3")


def _name(path):
    n = os.path.splitext(os.path.basename(path))[0].lower()
    # FL names split exports "<project>_<insert>"; the insert name is what counts
    return re.sub(r"[_\-]+", " ", n.split("_", 1)[-1] if "_" in n else n)


def guess_groups(folder: str) -> dict:
    files = sorted(os.path.join(folder, f) for f in os.listdir(folder) if f.lower().endswith(AUDIO))
    g = {k: [] for k in KEYS}
    g["ignored"] = []
    for f in files:
        n = _name(f)
        for k in ("mix", "vocal_bus", "adlibs", "vocal_fx", "kick", "bass808", "vocal", "beat"):
            if any(re.search(rf"(^|\W){re.escape(w)}", n) for w in KEYS[k]):
                g[k].append(f)
                break
        else:
            g["ignored"].append(f)
    return g


def _load_sum(paths, fs_ref=None):
    total, fs = None, fs_ref
    for p in paths:
        a = dsp.load_audio(p)
        x = a.samples
        x = np.stack([x, x], axis=1) if x.ndim == 1 else x[:, :2]
        if fs is None:
            fs = a.sample_rate
        elif a.sample_rate != fs:
            raise ValueError(f"{os.path.basename(p)} is {a.sample_rate} Hz, others are {fs} Hz")
        if total is None:
            total = x.astype(np.float32)
        else:
            n = max(len(total), len(x))
            t2 = np.zeros((n, 2), np.float32)
            t2[: len(total)] += total
            t2[: len(x)] += x
            total = t2
    return total, fs


def _db(x):
    return 10 * np.log10(np.maximum(x, 1e-20))


def _low_end(kick_env, b808_env):
    n = min(kick_env.mid.shape[1], b808_env.mid.shape[1])
    idx = [i for i, c in enumerate(lab_features.THIRD_OCT) if 40 <= c <= 125]
    k = (kick_env.mid[idx, :n] + kick_env.side[idx, :n]).sum(axis=0)
    b = (b808_env.mid[idx, :n] + b808_env.side[idx, :n]).sum(axis=0)
    kd, bd = _db(k), _db(b)
    both = (kd > kd.max() - 30) & (bd > bd.max() - 30)
    out = {"bass_minus_kick_40_120_db": round(float(_db(b.sum()) - _db(k.sum())), 1)}
    if both.sum() >= 10:
        out["collision_share"] = round(float(np.mean(np.abs(kd[both] - bd[both]) < 6)), 2)
    hits = kd > np.percentile(kd, 90)
    rest = (~hits) & (bd > bd.max() - 30)
    if hits.sum() >= 5 and rest.sum() >= 5:
        out["808_level_on_kick_hits_db"] = round(float(np.median(bd[hits]) - np.median(bd[rest])), 1)
    return out


def check(groups: dict, rap_targets: dict | None = None) -> dict:
    """groups: {vocal_bus|vocal, adlibs, vocal_fx, kick, bass808, beat, mix}: lists of files."""
    used = {k: [os.path.basename(p) for p in v] for k, v in groups.items() if v}
    vocal_files = groups.get("vocal_bus") or (groups.get("vocal", []) + groups.get("adlibs", []))
    vocal_files = list(vocal_files) + list(groups.get("vocal_fx", []))
    beat_files = groups.get("beat", []) + groups.get("kick", []) + groups.get("bass808", [])
    res = {"files_used": used, "flags": []}
    if groups.get("vocal_bus") and (groups.get("vocal") or groups.get("adlibs")):
        res["note"] = ("Vocal tracks were found next to the vocal bus; only the bus (plus reverb/delay "
                       "returns) counts, so nothing is added twice.")
    if not vocal_files or not beat_files:
        return {"error": "Need at least one vocal file and one beat file (kick/808 count as beat).",
                "files_found": used}

    v, fs = _load_sum(vocal_files)
    b, _ = _load_sum(beat_files, fs)
    n = min(len(v), len(b))
    v, b = v[:n], b[:n]
    vs, venv = lab_features.analyze_stem(v, fs, "vocals")
    bs, benv = lab_features.analyze_stem(b, fs, "beat")
    mono_v = v.mean(axis=1)
    res["vocal_bus"] = {k: vs.get(k) for k in ("lufs", "crest_st_db", "band_share_db")}
    spr = lab_features.level_spread_db(mono_v, fs)
    res["vocal_bus"]["level_spread_db"] = round(spr, 1) if spr is not None else None
    res["beat_bus"] = {k: bs.get(k) for k in ("lufs", "band_share_db", "correlation")}

    # ---- stage 1: inside the groups
    stage1 = {}
    if groups.get("kick") and groups.get("bass808"):
        k, _ = _load_sum(groups["kick"], fs)
        s8, _ = _load_sum(groups["bass808"], fs)
        _, kenv = lab_features.analyze_stem(k[:n], fs, "kick")
        _, b8env = lab_features.analyze_stem(s8[:n], fs, "808")
        le = _low_end(kenv, b8env)
        stage1["kick_vs_808"] = le
        d = le["bass_minus_kick_40_120_db"]
        if abs(d) < 6 and le.get("collision_share", 0) > 0.3:
            res["flags"].append(
                f"Kick and 808 tie in 40-120 Hz ({d:+.1f} dB, colliding {le['collision_share']:.0%} of the time). "
                "Pick an owner: sidechain the 808 from the kick (Fruity Limiter sidechain or Trackspacer, "
                "2-4 dB, fast release), or high-pass the kick at ~50 Hz and let the 808 own the sub.")
        ducks = le.get("808_level_on_kick_hits_db")
        if ducks is not None and ducks > -1 and abs(d) < 10:
            res["flags"].append(f"The 808 doesn't move out of the way when the kick hits ({ducks:+.1f} dB).")
    elif groups.get("kick") or groups.get("bass808"):
        stage1["kick_vs_808"] = {"note": "Export kick and 808 on separate inserts to check who owns the low end."}
    if not groups.get("vocal_bus") and groups.get("adlibs") and groups.get("vocal"):
        lead, _ = _load_sum(groups["vocal"], fs)
        ad, _ = _load_sum(groups["adlibs"], fs)
        ls_, _ = lab_features.analyze_stem(lead[:n], fs, "lead")
        as_, _ = lab_features.analyze_stem(ad[:n], fs, "adlibs")
        if ls_.get("lufs") is not None and as_.get("lufs") is not None:
            gap = round(as_["lufs"] - ls_["lufs"], 1)
            stage1["adlibs_minus_lead_lufs"] = gap
            if gap > -4:
                res["flags"].append(f"Ad-libs are only {abs(gap)} LU under the lead: they compete with it. "
                                    "Common rap balance is 6-10 LU under.")
    res["stage1"] = stage1

    # ---- stage 2: vocal bus vs beat bus
    rel = lab_features.between_stems({"vocals": venv, "other": benv})
    res["stage2"] = rel
    if rap_targets:
        cmp = {}
        for key in ("vocal_over_beat_kw_db", "vocal_over_beat_200_5k_db"):
            t = rap_targets.get(f"relations.{key}")
            if t and key in rel:
                cmp[key] = {"yours": rel[key], "typical": t["p50"], "range": [t["p10"], t["p90"]]}
                if rel[key] < t["p10"]:
                    res["flags"].append(f"Vocal under the beat: {key.replace('_', ' ')} {rel[key]} dB vs "
                                        f"{t['p10']} to {t['p90']} for the genre.")
        res["vs_genre"] = cmp
    dm = rel.get("dynamic_masking")
    if dm and dm.get("dynamic_eq_targets"):
        tg = dm["dynamic_eq_targets"]
        res["beat_bus_dynamic_eq"] = tg
        bands = ", ".join(f"{t['freq_hz']:g} Hz (Q {t['q']}, up to -{t['max_cut_db']} dB)" for t in tg)
        res["flags"].append(
            f"The beat masks the vocal at {bands} while the vocal plays. Use a dip keyed from the vocal bus "
            "on the beat bus (Pro-Q 4 dynamic band with external sidechain, or Trackspacer), attack ~15 ms, "
            "release ~150 ms, instead of a static cut that also thins the beat between lines.")

    # ---- sections (whole song)
    mix_env = None
    if groups.get("mix"):
        mx, _ = _load_sum(groups["mix"], fs)
        _, mix_env = lab_features.analyze_stem(mx, fs, "mix")
    else:
        _, mix_env = lab_features.analyze_stem(v + b, fs, "mix")
    nf = min(venv.mid.shape[1], benv.mid.shape[1], mix_env.mid.shape[1])
    vt = (venv.mid + venv.side)[:, :nf]
    bt = (benv.mid + benv.side)[:, :nf]
    rms = venv.frame_rms_db[:nf]
    vact = rms > max(lab_features.SILENCE_DB, float(np.percentile(rms, 99)) - 30)
    bpm = lab_features.rough_bpm((v + b).mean(axis=1), fs)
    sec = lab_features.sections(mix_env, bpm, vt, bt, vact)
    res["sections"] = sec
    hv = sec.get("hook_minus_verse") or {}
    if sec.get("confident") and hv:
        if hv.get("lufs_st_db", 1) < 0.5:
            res["flags"].append(f"The hook doesn't lift: {hv['lufs_st_db']:+.1f} LU over the verse. Add a layer, "
                                "widen the hook bus, or pull the verse beat down 1 dB.")
        if hv.get("vocal_over_beat_2_6k_db", 0) < -2:
            res["flags"].append(f"The vocal drops {abs(hv['vocal_over_beat_2_6k_db']):.1f} dB behind the beat at "
                                "2-6 kHz in the hook. Automate the hook vocal up or the hook beat's presence down.")
    res["summary"] = (f"{len(res['flags'])} thing(s) to look at" + (f"; first: {res['flags'][0]}" if res["flags"]
                                                                    else ": buses look balanced."))
    return res
