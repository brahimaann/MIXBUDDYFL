# Brahima's mix fingerprint

Measured 2026-12-03 by MixBuddy Lab from 389 of Brahima's bounces (Desktop\MRND
and FL Projects, Jan-Nov 2026), 635 raw vocal takes, and 45 of their songs
split into vocal/beat with Demucs. Compared against 33 rap songs from their
own reference crate. Use it to know where to look first, not as a verdict on a
new mix: measure the new bounce, then check whether the old habit is there.

**Default comparison group: `genre:rap`.** The `all` group in targets.json is
mostly pop/rock (MUSDB), so always pass `group="genre:rap"` to
`compare_to_targets` unless Brahima says the song is R&B (`genre:rnb-trapsoul`)
or afro/dancehall (`genre:afro-dancehall`).

## Habits, most important first

| Habit | Their typical value | Rap crate typical (p10-p90) | First move |
|---|---|---|---|
| Dark top end | high_mids (2-6 kHz) share -19.5 dB in mixes | -15.5 (-19.4 to -12.4) | Fix at the vocal first (presence shelf from ~3 kHz), then the bus |
| Crowded 60-200 Hz | low_bass share -3.9 dB, 55% of mixes above range | -8.0 (-10.8 to -4.3) | High-pass vocal ~90 Hz; pull 808/kick 2-3 dB in 60-200 Hz |
| Light deep sub | sub_bass share -4.7 dB (Nov 2026: -7.3) | -2.6 (-5.6 to -1.1) | Check the 808 note; an octave lower or a sine sub layer |
| Vocal a bit low | vocal_over_beat_kw_db -4.5 dB; _200_5k_db +2.3 dB, 31% of songs below range | -2.7 / +4.3 (+0.4 to +5.9) | Dip the beat 500 Hz-2 kHz before raising the vocal |
| Beat masks vocal mids | vocal_masking_index.mid_range 0.45 | 0.35 | Dynamic EQ on the beat bus keyed from the vocal |
| 808 and kick tie | low_end_bass_minus_drums_db 0 dB | +12.5 | Decide who owns 40-120 Hz; sidechain the 808 to the kick or vice versa |
| Masters a bit quiet | -10.7 LUFS | -9.1 (-11.6 to -6.1) | About 1.5 LU more if they want crate level |

Mastering in their sessions adds ~2.5 LU and ~-0.9 dB crest but moves tone by
under 1 dB, so tone problems must be fixed in the mix.

Trend: October-November 2026 mixes are much brighter (high_mids -13 to -16 dB,
inside the rap range) and wider (correlation 0.85 vs 0.97 before), but the deep
sub dropped below range. Praise the brighter top; watch the sub.

## Starting vocal chain (lead vocal, stock FL, CPU-light)

A default for their voice; `check_vocal_take` adjusts it per take. Put it on
the vocal bus, not on every vocal track.

1. **Fruity Parametric EQ 2** (minimum phase, not LIN):
   - High-pass 18 dB/oct at ~90 Hz (their lowest notes sit ~108 Hz).
   - Cut 2-3 dB at ~250 Hz, Q ~1.2 (their 2nd harmonic plus mic proximity).
     If the take is boomy, a second cut at 120-150 Hz.
   - High shelf +3 dB from ~3 kHz (raw takes are ~11 dB darker than finished
     rap vocals at 2-6 kHz; EQ only part of that, fix the rest at the mic).
   - Optional air shelf +1-1.5 dB from ~10 kHz, after checking sibilance.
2. **Fruity Limiter, COMP mode**: ratio ~3:1, attack 5-10 ms, release
   80-120 ms, 3-6 dB of gain reduction. If one stage pumps, use two light ones.
3. **De-esser at 5-6 kHz** (their S peaks ~5.6 kHz): 3-5 dB off the S sounds only.
4. **Fruity Waveshaper**, subtle (mix 15-25%): adds presence without
   another big EQ boost, which would lift room noise (takes have ~36 dB SNR).
5. **Sends**: Fruity Reeverb 2 with low cut ~300 Hz, high cut ~7 kHz, short
   decay; Fruity Delay 3 filtered the same way. Long, full-range reverb is
   what makes a vocal sit behind the beat.
6. **Beat bus**: dip 1-2 dB at 500 Hz-2 kHz (or sidechain it from the
   vocal) before turning the vocal up, and keep it mono below ~120 Hz.

At the mic: a few cm further back and slightly off-axis, input peaks around
-10 to -6 dBFS (28 of 635 old takes clipped).

## What their chain actually does (measured)

440 raw lead takes from 10 songs lined up with the Demucs vocal of the same
song's bounce (`~/.mix-buddy/vocal_chain.json`, used by `check_vocal_take`).
Change from raw take to finished vocal, per band (median, with song range):

| Band | Chain adds | Finished vocal | Finished rap vocals | Verdict |
|---|---|---|---|---|
| sub (<60 Hz) | -16 dB (-22 to -11) | -44.5 | -39.3 | High-pass works |
| 60-200 Hz | +1.5 dB (-5 to +7) | -9.8 | -15.5 | ~6 dB too much: the chain should cut here, not add |
| 200-500 Hz | -0.8 dB | -4.2 | -5.8 | Slightly thick |
| 500 Hz-2 kHz | 0 dB | -4.6 | -2.9 | Fine, a touch low |
| 2-6 kHz | +7.1 dB (0 to +14) | -12.6 | -10.0 | ~2.5 dB short |
| 6 kHz+ | +9.2 dB (+2 to +17) | -16.8 | -13.2 | ~3.5 dB short |

So the brightening is real but not enough, and something in the chain (or
saturation, or a low shelf) is adding 60-200 Hz. Part of that low band may be
808 bleed in the Demucs split, so check by soloing the vocal bus first.
Songs where the chain already lands close: IONFXKWU, keep going, KEEP GOING 2.
Biggest misses: GOOOO, KEEPGOING3 (2-6 kHz ~7-8 dB short), Aint got none left
(+7 dB at 60-200 Hz, no top boost).

## Voice and recording

- Baritone rap voice: f0 about 125 Hz (108-134 within a take), adlibs ~180 Hz.
  The 2nd harmonic near 250 Hz adds to 200-500 Hz build-up.
- Raw takes are dark: 2-6 kHz share -20.9 dB vs -10.0 for finished rap
  vocals, highs -26.6 vs -13.2, 60-200 Hz -9.9 vs -15.5. Likely mic choice or
  distance (proximity effect). Suggest a few cm further back and slightly
  off-axis before heavy EQ.
- Sibilance peaks around 5.6 kHz (4.3-8.1): set de-essers at 5-6 kHz.
- Gain staging is healthy: peaks ~-7 dBFS, singing level ~-24 dBFS, noise
  floor ~-61 dBFS (36 dB SNR). 28 of 635 takes clipped at the preamp, and
  takes are mono recorded into stereo files.

## Songs worth using as their own references

Vocal clearly on top (200 Hz-5 kHz): THECITYNEEDSME, YEAHOE,
IWANTYOU(REDROOM). Most buried: FAWTY FLO, GET IT, Orange soda, MYGIRL3X,
WAT HAPPAN.
