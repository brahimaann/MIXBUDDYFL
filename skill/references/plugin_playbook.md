# Plugin playbook: when and how to use Brahima's plugins

`plugin_notes.md` says how to read a plugin's knobs. This file says **which
plugin to reach for, where it goes, a sourced starting point, and what it costs
in CPU** on Brahima's laptop (ASUS VivoBook, FL Studio on Windows).

Rules for using this file:
- Recommend only plugins listed here; they are the ones installed (checked
  against Brahima's FL plugin scan of 2026-12-06; Waves plugins load through
  WaveShell and are not itemised in that scan).
- Starting points are starting points. Set by ear and by meter, then confirm
  with MixBuddy's tools (`compare_to_targets`, `check_vocal_take`, A/B).
- Every number has a source tag like [S3]; sources are at the bottom. Where no
  source gives a number, the entry says so. Do not invent settings to fill gaps.
- CPU tiers: **L** light, **M** medium, **H** heavy. "(src)" means a source
  states it; "(est.)" means it is an estimate from how the plugin works
  (oversampling, spectral or AI processing, long IRs). Check an estimate by
  watching FL's CPU meter with the plugin on and bypassed.

## 1. CPU budget for this laptop

1. Effects that many tracks share go on **sends** (reverb, delay, width), not
   inserts on every vocal. Process shared colour on the **vocal bus** once.
2. **Print pitch correction** (render the tuned vocal to audio) once the take
   is chosen. Same for heavy creative effects.
3. Pro-Q 4 in **Zero Latency** mode while mixing; it is Pro-Q's most efficient
   mode [S1]. Linear phase only for a mastering problem, never as default.
4. At most **one soothe2** live. Its quality and oversampling settings raise
   CPU; set the separate offline-render quality higher instead [S9][S10].
5. Limiters: oversampling 4x (maybe 8x) for real time; 16x/32x only for the
   final render [S3].
6. Ozone 12 modules with stem separation (Stem EQ, Master Rebalance, Stem
   Focus) are AI-heavy and add latency (Stem EQ ~85 ms measured [S22]). Use
   them on the master at the end, or on a print, not while tracking.
7. FL settings: turn on Smart Disable for all plugins (Tools > Macros), but
   exclude long-tail reverbs/delays if they cut off; keep the buffer at 10 ms
   (441 samples) or more; enable multithreaded processing; avoid "Make
   bridged" (each bridged plugin costs ~2% CPU); consolidate heavy patterns
   to audio [S27].

## 2. Pick the right tool (decision table)

| Job | First choice | Alternatives on this PC | Why |
|---|---|---|---|
| Surgical cut, high-pass, dynamic band | Pro-Q 4 | bx_dynEQ, Fruity Parametric EQ 2 | Very low CPU even with many bands [S1] |
| Musical tone, broad boosts | bx_console SSL 4000 E EQ, bx_2098 | Pro-Q 4 | Colour plus EQ in one strip |
| Catch vocal peaks fast | CLA-76 | T-RackS Black 76, Pro-C 3 (Punch/Clean) | FET 1176-style, fast attack [S16][S50] |
| Smooth/level the vocal | Tube-Tech CL 1B, bx_opto | T-RackS White 2A, Pro-C 3 Vocal or Opto | Program-dependent opto behaviour [S12][S20][S49] |
| Bus glue | bx_glue, Pro-C 3 Bus | bx_townhouse Buss Compressor, T-RackS Bus Compressor | |
| Fine pitch/timing edits | Melodyne (no ARA in FL: transfer the audio) | Auto-Tune Pro Graph Mode | Note-level editing |
| 808 sub weight | bx_subsynth | Ozone Bass Control, T-RackS Bass One | Subharmonic synth [S53] |
| De-ess | Pro-DS (Single Vocal) | soothe2, bx_dynEQ | Built to split sibilance from non-sibilance [S4] |
| Harshness/resonances | soothe2 | Pro-Q 4 dynamic band | Dynamic resonance removal [S9] |
| Carve beat for vocal | Trackspacer on beat, keyed by vocal | Pro-Q 4 dynamic band keyed, bx_dynEQ inverse | 32-band inverse sidechain EQ [S11] |
| Warmth/grit | Saturn 2, Decapitator | Radiator, VTM, Devil-Loc | |
| Air/presence | Fresh Air | Pro-Q 4 high shelf | Dynamic, avoids harshness [S17] |
| Reverb, light | ValhallaVintageVerb | Pro-R 2 | Algorithmic |
| Reverb, "expensive" chamber/hall | Seventh Heaven Pro | Pro-R 2 | Bricasti M7 samples [S13] |
| Delay, character | EchoBoy | Timeless 3, PrimalTap | |
| Width | MicroShift | Xvox SFX Pitch Widener | H3000/AMS-style detune [S18] |
| Tight doubles | VocAlign 6 Pro | | |
| Pitch | Auto-Tune Pro | EFX+ (creative), Little AlterBoy (formant) | |
| Ducking/rhythmic | ShaperBox 3 Volume | Pro-C 3 sidechain | Precise sidechain ducker [S25] |
| Master limiting | Pro-L 2 | bx_limiter True Peak, Ozone Maximizer | |
| Clip before limiter | bx_clipper | Pro-L 2 short lookahead | |

## 3. Pitch and vocal production

### Antares Auto-Tune Pro
- **Use for:** pitch correction (natural) and the hard-tune effect.
- **Key settings** [S5][S6]:
  - Always set Key/Scale to the song (Auto-Key can detect it). Chromatic makes
    correction less obvious and looser.
  - Hard effect: Retune Speed 0, Humanize off, Flex-Tune off, Natural Vibrato 0.
  - Rap/trap hard: Retune 0-5. Melodic trap middle: 10-25. Future-style warble:
    start 15-20. Natural correction: 50+ with Flex-Tune on. Avoid 30-40 for a
    hard effect; it sounds accidental.
  - Ad-libs harder than the lead (e.g., lead ~15, ad-libs ~0). Doubles and
    harmonies 3-5 points away from the lead's retune speed.
  - Match Input Type to the voice (Low Male for Brahima's range).
- **Genre:** afrobeats [S21]: Retune 10-30 (start ~20), Humanize 0-20, Flex-Tune
  5-15, Vibrato 0. Rod Wave's engineer uses it lightly to keep rawness [S23].
- **CPU:** M (est.). Pro is ~5 ms latency [S6]. Print it.
- **Chain spot:** first insert, before EQ and compression [S21][S24].

### Auto-Tune EFX+
- Hard/Soft/Legato correction plus a 4-module rack (Pitch & Throat, Duet,
  Vocoder, Tube Amp, Mutate) and Auto-Motion melodic patterns [S7].
  Low-latency mode for recording [S7]. Polo G's engineer uses EFX+ on each
  vocal track, set once to the artist's sound [S24].
- **Use when** you want a creative effect; use Pro for correction.

### Harmony Engine
- Up to 4 harmony voices from one vocal: fixed/scale intervals, chords, or
  MIDI; per-voice humanize, throat modelling, choir multiplier [S8].
- **Starting point (afro hooks)** [S21]: Key/Scale same as Auto-Tune; a 3rd
  and 5th above on hooks; optional 3rd below on pre-chorus; faders 6-9 dB
  under the lead.
- **CPU:** M-H (est., 4 voices of pitch shifting). Print it.

### Auto-Key, AVOX, Antares Vocal Reverb
- Auto-Key: detect key and pass it to Auto-Tune/Harmony Engine.
- AVOX: vocal toolkit (throat modelling, doubling, choir). No sourced settings.
- Vocal Reverb: 3 reverb algorithms, 2 delays, Auto-EQ, "Reverb Assist" [S26].
  Prefer Valhalla or Seventh Heaven on sends.

### VocAlign 6 Pro
- **Use for:** locking doubles and stacked hooks to the lead (timing and
  optionally pitch).
- **Starting point** [S14]: Flexibility Normal, SmartAlign on, Target Mode
  Nearest Octave. Use Maximum Compression/Expansion only when a double is far
  off. Mode 2 with Tuning Match keeps vibrato natural.
- **Genre:** doubles 4-6 dB under the lead, hooks only (afro) [S21].
- **CPU:** L after processing (it renders) (est.).

### Soundtoys Little AlterBoy
- Pitch and formant shift plus a hard-tune robot mode [S18]. Use for formant
  colour on doubles/ad-libs (lower formant = bigger, darker). No sourced
  numbers.

## 4. EQ and tone

### FabFilter Pro-Q 4
- **Use for:** high-pass, surgical cuts, dynamic bands, spectral bands, M/S.
- **Modes** [S1]: Zero Latency (default, most efficient), Natural Phase (most
  analog-accurate, no long latency), Linear Phase (problem-solver for
  parallel/crossfade phase issues; 70-1500 ms latency). Spectral bands always
  run linear phase, so they add latency.
- **Vocal moves with sources:** Rod Wave: boost ~2 kHz and above 10 kHz, cut
  ~500 Hz [S23]. Afro: cut 200-400 Hz wide, +2-4 kHz gently, high shelf
  above 10 kHz +2 to +4 dB [S21]. Brahima's own: see `my_fingerprint.md`
  (high-pass ~90 Hz, presence lift from ~3 kHz, 250 Hz dip).
- **CPU:** L (src) [S1]. Pro-Q 4 can be the dynamic EQ that keys the beat
  from the vocal instead of a separate plugin.

### bx_console SSL 4000 E / AMEK / N, bx_2098
- Channel strips with console colour; SSL E EQ, dynamics, gate.
  Burna Boy's engineer boosts ~4.3 kHz and ~13.5 kHz on an SSL E to clarify
  consonants, sweeping by ear [S28]. Polo G's engineer uses an SSL E strip on
  the vocal bus to clear mud [S24].
- Prefer one strip on the **vocal bus**, not on every track (CPU est. M with
  console emulation on).

### Slate Fresh Air
- Dynamic exciter: Mid Air (presence) and High Air (top); Trim to level-match
  [S17]. Good fix for Brahima's dark top end. Watch S's: put a de-esser after
  it or check `check_vocal_take`. **CPU:** L (est.).

### bx_dynEQ
- 1-2 band dynamic EQ with M/S, internal/external sidechain, Inverse Mode for
  ducking a band from another source [S19]. Alternative to Trackspacer for one
  targeted band (e.g., beat 1-3 kHz ducks when vocal sings).

### Wavesfactory Trackspacer 2.5
- **Use for:** making room for the vocal in a stereo 2-track beat.
- **Setup:** insert on the beat (or beat bus); send the lead vocal to its
  sidechain in FL. Amount default 25% [S11]. Narrow with low/high cut to the
  range that clashes (vocal 200 Hz-5 kHz), attack/release like a compressor,
  M/S mode to only duck the mid [S11]. Matches Brahima's fingerprint (beat
  masks vocal mids).
- **CPU:** L (reviews say low) [S11].

## 5. Dynamics

### FabFilter Pro-C 3
- Styles [S2]: Clean (allround), Versatile, Smooth, Punch (analog-like), Upward,
  TTM (multiband OTT-like), Op-El, Vari-Mu, Classic, Opto (slow, soft knee),
  Vocal (auto knee/ratio, set threshold), Mastering, Bus, Pumping.
  Character Tube/Diode/Bright adds harmonics.
- **Vocal:** Vocal style as a second, levelling compressor after a peak
  catcher. Afro starting point: 3:1, 4-6 dB GR on the loudest hook [S21].
- **CPU:** L-M (est.; Character and lookahead add a little).

### Waves CLA-76 (1176 style)
- **Starting point, vocal peak catcher** [S15]: Attack 3-5, Release 7, Ratio
  4:1, 3-5 dB GR on the loudest peaks, back to zero on normal lines. "All"
  ratio is aggressive and distorted; best for parallel drums [S16].
- Burna Boy's engineer avoids 1176s on that voice because they change the
  vocal-to-FX balance [S28]; if the reverb jumps when CLA-76 releases, ease it.

### Tube-Tech CL 1B (Softube)
- **Starting point** [S12]: Manual mode, Attack ~2 o'clock, Release ~10 o'clock,
  Ratio between 10 and 2 o'clock, about 4-5 dB of GR. Fixed mode = 1 ms / 50 ms.
  SZA's engineer records through a CL-1B [S29].
- **Serial pair:** CLA-76 first for peaks, then an opto (CL 1B or bx_opto)
  for 2-3 dB constant smoothing [S15][S30].

### bx_opto
- Optical compressor: Peak Reduction, Speed (release), sidechain filters, Mix
  [S20]. Lighter alternative to CL 1B.

### bx_glue, bx_console bus compression
- Bus glue on beat bus or vocal bus. No sourced numbers here; use the
  "Compression Starting Points by Source" table in `techniques.md`.

### Waves Renaissance Compressor, CLA Vocals, C6
- RCompressor: Rod Wave's engineer squashes the vocal "pretty hard" with it,
  then CLA-2A to pull the vocal in front of the reverb [S23].
- CLA Vocals: all-in-one; Polo G's engineer uses it on the vocal bus [S24].
  Its reverb/delay are on by default; mute them if sends handle space (this
  was a finding on Keep Going 3).
- C6: multiband/dynamic EQ (see `plugin_notes.md`).

### FabFilter Pro-MB
- Dynamic Phase mode (default) has zero latency and is the most transparent;
  Linear Phase adds lots of latency [S31]. Burna Boy master: compression around
  60 Hz with slow attack/release to tighten a floppy low end [S28]. Use for
  808 boom that swells on long notes.

### FabFilter Pro-G
- Gate/expander. Use `gating_and_expansion.md` for the method.

## 6. De-essing and resonance

### FabFilter Pro-DS
- Single Vocal mode for one vocal; Allround for buses/mixes [S4]. Sidechain
  focus usually 8-10 kHz; use Audition to find the S [S4]. Brahima's Keep
  Going 3 S's sat ~7.3 kHz, so check the audition rather than assume.
- **Chain spot:** after compression (compression raises S's) [S21]; Polo G's
  engineer de-esses twice (before and after compression) [S24].
- **CPU:** L (est.).

### oeksound soothe2
- **Use for:** harshness and resonances that move. Start from the default
  preset, raise Depth until it removes too much, back off; Sharpness low for
  general, high for specific peaks; Soft mode first [S9].
- Burna Boy example: whistly resonances at 2.9 and 5.3 kHz on his voice [S28].
  Polo G: soothe2 right after Auto-Tune on each vocal [S24]. On this laptop,
  put it on the vocal **bus**, once.
- **CPU:** M (src: modest; higher with quality/oversampling). Latency ~45 ms
  [S10].

## 7. Saturation and colour

### FabFilter Saturn 2
- Multiband saturation: Tube, Tape, Transformer, Amp, Saturation, subtle
  versions for mastering, Foldback, Breakdown [S32]. Burna Boy: Saturn 2 on
  kick and snare and "Broken Tube" on a groove loop [S28].
- 808: one band, Tape or Tube on mids only, so the sub stays clean and the
  808 is heard on phone speakers. **CPU:** L-M (est.; HQ/Superb modes cost more).

### Soundtoys Decapitator
- Styles [S33]: A (Ampex 350, smooth), E (Chandler/EMI TG, beefy low,
  airy top), N (Neve 1057, weight, focused mids), T (triode, even harmonics,
  warm/punchy, good on drums), P (pentode, odd harmonics). Use Low Cut before
  distorting bass-heavy sources and Mix for parallel [S33]. Auto keeps level.
- **Vocal:** parallel on a send for presence. **CPU:** L-M (est.).

### Devil-Loc, Radiator
- Devil-Loc: crushed Shure compressor grit [S34]; Burna Boy's engineer uses it on
  a parallel aux for vocal body [S28]. Radiator: Altec preamp grunge [S34]; SZA's
  choir tracks start with Little Radiator for edge [S29].

### Slate Virtual Tape Machines
- 16-track (fat/punchy) or 2-track (thick low, smooth top); 15 ips = fatter,
  more sub bump; 30 ips = cleaner, extended highs [S35]. Suggested use: first
  insert on tracks, 2-track as last insert on master before limiting; drive
  until audible distortion, back off ~0.5 dB [S35].
- **CPU:** M per instance (est.). Use on buses, not every track.

### bx_clipper
- Soft/hard clipping [S36]. Drums: raise Knee, Auto Ceiling. 808: Diode
  mode + Over-Fold for grit. Vocals: after a fast compressor, FET mode with
  big Knee. Master: before the limiter; leave ~3 dB if it is last.
  Use Delta/Auto Trim to hear what it does [S36][S37].

## 8. Space: reverb and delay

### ValhallaVintageVerb
- **Modes for vocals:** Smooth Plate/Smooth Room/Smooth Random for
  "expensive" vocals; Plate for bright dense; Dirty Plate for drums; Chaotic
  modes for synths [S38]. Polo G's engineer: Valhalla hall send [S24]; Burna:
  plate send [S28].
- **Afro starting point:** short plate 0.8-1.5 s ridden up on sustained notes,
  optional 2.5 s long plate/hall for climaxes [S21].
- **CPU:** L (est.; algorithmic, one send instance).

### LiquidSonics Seventh Heaven Pro
- Bricasti M7 sampled presets; reviewers say many work without edits;
  recommended for "a lush chamber for an exposed solo vocal" [S13]. Use as one
  send for the main vocal space on R&B and slower songs.
- **CPU:** M (est.; Fusion-IR convolution). One instance on a send.

### FabFilter Pro-R 2
- Brightness, Character, Distance, Space, Decay Rate EQ, Post EQ, Thickness,
  Ducking [S39]. Ducking keeps the vocal clear while the tail blooms between
  lines. Polo G: Pro-R chamber send [S24].

### Soundtoys EchoBoy
- 30 styles (Studio Tape, Space Echo, Memory Man, EchoPlex...), Single/Dual/
  Ping-Pong/Rhythm [S40]. Studio Tape warms vocals [S40].
- **Throws:** separate send, automated open on the last word of a phrase, 1/4
  note [S21]. Burna: 1/2, 1/4, 1/8, 1/16 and slap sends; lead gets delay
  feeding reverb, no direct reverb, to stay intimate [S28][S41].
- **CPU:** L-M (est.).

### FabFilter Timeless 3, PrimalTap, Crystallizer
- Timeless 3: two delay lines, 16 taps, filters, Drive/Lo-Fi/Diffusion/
  Dynamics/Pitch effects; slapback on vocals [S42]. PrimalTap: Prime Time
  style, multiply and ping-pong [S34]. Crystallizer: granular delay
  [S34]; use as a creative ad-lib throw.

## 9. Width and movement

### Soundtoys MicroShift
- Three styles (two H3000, one AMS DMX), Detune, Delay, Focus (keeps lows
  mono) [S18][S43]. Subtle on the lead helps it sit; stronger on backgrounds
  pushes them back [S43]. Use on a send.
- **Check mono** (MixBuddy's stereo tools) after adding width.

### PanMan, Tremolator, PhaseMistress, FilterFreak
- PanMan: auto-pan; Tremolator: rhythmic volume; PhaseMistress: phaser;
  FilterFreak: resonant filter with LFO/envelope [S34]. Creative, ad-lib and
  transition use.

### Cableguys ShaperBox 3, Filterverse
- ShaperBox 3: Volume (precise sidechain ducking), Time (stutters), Drive,
  Noise, Filter, Liquid, Crush, Pan, Width; audio-triggered [S25]. Use Volume
  shaper to duck a pad or beat under the vocal, or for 808/kick ducking.
- Filterverse: creative filter. No sourced settings.

### Nuro Xvox / Xvox Pro (not in the 2026-12-06 scan; confirm it is installed)
- One-plugin vocal chain: Dynamics (7 modes), Tone (7), Space (14), SFX (11),
  gate, filters, reverb/delay ducking [S44]. Claims high CPU efficiency [S44].
  Use for quick demos or when the PC struggles; for final mixes the separate
  chain gives more control.

## 10. Mastering

### FabFilter Pro-L 2
- Styles [S3]: Transparent, Punchy (vocals, beat music), Dynamic, Allround,
  Aggressive, Modern (default), Bus, Safe. Lower latency: first four styles,
  true peak and oversampling off. With true peak on, use oversampling (4x)
  [S3].
- Burna Boy mix bus: Pro-L ~2-3 dB, then a clipper ~1.6 dB, removed before
  mastering [S28].

### bx_limiter True Peak
- Modern/Classic, XL saturation stage, true peak with selective
  oversampling, loudness meter [S45]. Alternative when Pro-L 2 sounds too
  clean.

### iZotope Ozone 12
- New: Bass Control (low-end balance, punch, sustain), Unlimiter (restores
  over-limited peaks), Stem EQ (EQ vocals/drums/bass/other in a stereo file),
  Maximizer IRC 5 [S22][S46]. Also Imager, Spectral Shaper, Match EQ,
  Vintage modules, Stabilizer, Master Assistant [S46].
- Stem EQ is useful on 2-track beats (e.g., lower the beat's vocal-range
  stem) but adds ~85 ms latency [S22]. Assistant roughly doubles CPU in
  older versions [S47]; run it, then close it.
- Brahima's masters sit ~1.5 LU quieter than the rap crate (`my_fingerprint.md`).

### Synths (Serum 2, Omnisphere, FabFilter Twin 3, One, Simplon, Volcano 3, Micro)
- Sound sources and filters, not mix tools. Render MIDI parts to audio once
  the sound is chosen to free CPU (FL Consolidate [S27]).

## 11. Also installed (from the 2026-12-06 scan)

### IK Multimedia T-RackS 6 (MAX set: ~60 modules)
- The **T-RackS 6** plugin is a shell that holds a whole chain in one FL insert
  slot, with preset chains for mixing; each module also loads on its own.
  Dynamics need a header button turned on before sidechain works [S48].
- **Vocal/peak dynamics:** Black 76 (1176 LN rev. E style FET; all-buttons-in
  for room/parallel smash) [S50]; White 2A (all-tube optical leveller with a
  T4A cell, LA-2A style; vocals, bass, gentle bus levelling) [S49]; VC-670
  (Fairchild-style tube), Dyna-Mu (American tube vari-mu), Opto Comp, Bus
  Compressor, Comprexxor (8 ratio curves + saturation), Precision
  Comp-Limiter, De Esser [S51]. Use Black 76 > White 2A as the same
  1176-into-LA-2A pair as CLA-76 > CL 1B, when Waves is not wanted.
- **Joe Chiccarelli Vocal Strip:** HPF 20-250 Hz, de-esser (6.4 or 7.6 kHz),
  three parallel compressors (Main 1176, Retro Fairchild 670, Heavy UA 176) on
  one Amount knob each, Body/Presence/Air EQ, plate/chamber reverb and tape/
  ping-pong echo, Drive/Colour. If the GR meters don't move, raise input
  first; use Drive sparingly to thicken thin voices [S52]. A fast one-slot
  alternative to a 5-plugin chain on a weak CPU day; mute its reverb/echo when
  sends handle space.
- **EQ:** EQ-73 / EQ-81 (British console EQs), EQ-PA (3-band), EQ-PB (4-band,
  two overlapping mids, good on vocals), EQ-PG (10-band graphic), EQP-1A
  (Pultec-style), EQual, Linear Phase EQ, Master EQ-432 [S51][S54].
- **Strips/all-in-one:** Channel Strip X (6-band EQ, compressor, de-esser,
  API preamp toggle, Mono Maker for lows, Transient Recover), British Channel,
  White Channel, ONE [S48][S55].
- **Low end:** Bass One (EQ, compression, distortion for bass/808 and
  drum-and-bass buses) [S55].
- **Colour:** Saturator X (tube/tape/transformer), Lo-Fi Punch (bit-crush,
  noise, wow/flutter, +/-5 st pitch), Tape Machine 24/80/99/440, TASCAM 388,
  PORTA ONE, TEAC decks [S51][S55].
- **Space:** Sunset Sound and FAME studio reverbs (real rooms, plates,
  chambers), The Farm Stone Room, CSR Hall/Plate/Room/Inverse, Dual Spring,
  Prism Reverb, Delay Lab (mono/stereo/ping-pong, doubling, gate on the
  wet), Tape Echo, Space Delay (Space Echo style) [S51][S55].
- **Mastering:** Stealth Limiter (transparent, inter-sample peak limiting:
  set ceiling, then input) [S56], Brickwall Limiter, Classic Clipper, Quad
  Limiter, Master Match X (matches EQ/comp/limiting to 24 genre targets or up
  to 3 of your references; its Linear Phase switch costs more CPU) [S55].
- **CPU:** no source gives figures. Measure in FL before stacking many T-RackS
  modules; prefer one shell instance with the chain inside over many inserts.

### More Plugin Alliance (bx_)
- bx_refinement: tames harsh highs and adds presence; bx_subsynth: dbx
  120XP-style subharmonic synth for 808 weight; bx_boom: 2-knob kick punch;
  bx_townhouse Buss Compressor: SSL-style bus comp made to pair with bx_console
  SSL E/G; bx_masterdesk (Classic/Pro/True Peak): one-screen mastering desk;
  bx_XL V2: M/S mastering limiter; bx_saturator V2: multiband M/S saturation;
  bx_stereomaker: mono to stereo; bx_digital V3: M/S EQ; bx_hybrid V2:
  11-band EQ; bx_cleansweep: HP/LP filters; bx_control V2: M/S monitoring;
  bx_rooMS: low-CPU M/S reverb; bx_panEQ: EQ per stereo position [S53].
  Also present: bx_console SSL 4000 G, SSL 9000 J, AMEK 200/9099, Focusrite
  SC, N; bx_enhancer, bx_solo, bx_subfilter, bx_meter, bx_crispytuner/scale,
  guitar amps and pedals (not mix-critical; no sourced settings).
- **Fit for Brahima:** bx_subsynth answers the "light deep sub" habit in
  `my_fingerprint.md`; bx_refinement is a lighter alternative to soothe2 for
  top-end harshness; bx_rooMS is a cheap ambience send.

### More Antares
- Auto-Tune Vocal Compressor, Vocal EQ, SoundSoap (noise cleanup), Slice,
  Vocodist, Mic Mod, AVOX Articulator/Aspire/Choir/Duo/Mutator/Punch/Sybil
  (de-esser)/Throat/Warm, Harmony Engine 4x [S57]. No sourced settings beyond
  section 3; prefer FabFilter/T-RackS for EQ and compression and use these for
  effects (Duo doubling, Choir stacks, Throat character).

### Celemony Melodyne
- Note-level pitch, timing and formant editing. FL Studio does not support ARA
  (users are still requesting it on Image-Line's forum [S58]), so load
  Melodyne as an insert and transfer the audio, then render. Rod Wave's
  engineer uses it on one or two notes, never the whole take [S23].

### Ozone 12 individual modules, LANDR Mastering Pro, others
- Every Ozone 12 module also loads on its own (Bass Control, Clarity, Dynamic
  EQ, Dynamics, Equalizer, Exciter, Imager, Impact, Low End Focus, Master
  Rebalance, Match EQ, Maximizer, Spectral Shaper, Stabilizer, Stem EQ,
  Unlimiter, Vintage x4). Loading one module is lighter than the whole suite
  (est.).
- LANDR Mastering Pro: AI master with styles, loudness, EQ, presence,
  de-esser, width, dynamics, gain match [S59]. Use as a quick reference master
  to compare with Brahima's own chain, not as the final word.
- dearVR MONITOR: headphone room simulation for checking mixes. ZENOLOGY:
  synth. MixBuddy Tap: MixBuddy's own capture plugin.

## 12. Genre chains that real engineers used

These are documented chains, mapped to Brahima's plugins. Use them as shape,
not as copy-paste: each was built for a different voice.

**Melodic pain rap (Rod Wave, eng. Travis Harrington) [S23]**
Auto-Tune (light) > EQ (+2k, +10k, -500 Hz) > de-ess > hard compression
(RCompressor) > de-ess > reverb on insert > CLA-2A style (CL 1B / bx_opto)
to pull the vocal in front of the reverb. Big reverb send, ad-libs widened.
Brahima: Auto-Tune Pro > Pro-Q 4 > Pro-DS > RCompressor > Pro-DS >
Valhalla Smooth Plate low mix > CL 1B. Lighter CPU than it looks.

**Street/drill rap (Polo G, eng. Todd Hurtt) [S24]**
Everything trimmed to about -18 dBFS first. Per track: Auto-Tune EFX+ >
soothe2 > Pro-DS > Pro-C > Pro-Q > Pro-DS. Colour only on the vocal bus
(SSL strip, compressor, dynamic EQ, multiband, CLA Vocals). Sends: Valhalla
hall, plate, Pro-R chamber, 1/4 delay. Brahima: move soothe2 to the bus
for CPU.

**R&B / trapsoul (SZA, eng. Rob Bisel) [S29]**
Lead vocal bus: Pro-DS > Pro-Q > opto (CLA-3A style) > Pro-C. Sends:
Valhalla, EchoBoy, subtle MicroShift. Mix bus kept simple: light Ozone,
Pro-L 2, soothe2. Brahima: Pro-DS > Pro-Q 4 > CL 1B > Pro-C 3 Vocal;
Seventh Heaven chamber send.

**Afro / dancehall (Burna Boy, eng. Jesse Ray Ernster) [S28][S41]; Antares afro guide [S21]**
Clip-gain ride phrases instead of heavy compression; dynamic resonance control
(soothe2); EQ for consonants; parallel Devil-Loc for body; delays at
1/2, 1/4, 1/8, 1/16 and slap feeding reverb; no direct reverb on the lead.
808: parallel distortion bus high-passed at 1 kHz plus chorus for width; dry
808 stays mono. Brahima: Auto-Tune Pro (retune ~20, Flex 5-15) > Pro-Q 4 >
Pro-C 3 3:1 > Pro-DS; EchoBoy sends; Valhalla plate 0.8-1.5 s; Harmony Engine
3rd+5th on hooks 6-9 dB down.

## Sources

- [S1] FabFilter Pro-Q 4 help, Processing mode: https://prod.fabfilter.com/help/pro-q/using/processingmode
- [S2] FabFilter Pro-C 3 help, Style and character: https://www.fabfilter.com/help/pro-c/using/styleandcharacter
- [S3] FabFilter Pro-L 2 help, Advanced settings and Oversampling: https://www.fabfilter.com/help/pro-l/using/advancedsettings , https://www.fabfilter.com/help/pro-l/using/oversampling
- [S4] FabFilter Pro-DS help, Basic controls: https://www.fabfilter.com/help/pro-ds/using/basiccontrols
- [S5] Antares, Creating the Auto-Tune effect: https://www.antarestech.com/blog/auto-tune-effect-using-auto-tune
- [S6] Antares, Auto-Tune for rap/hip-hop: https://www.antarestech.com/blog/auto-tune-for-rap-hip-hop-how-trap-producers-use-pitch-correction
- [S7] Sound On Sound, Auto-Tune EFX+ review: https://www.soundonsound.com/reviews/antares-auto-tune-efx
- [S8] KVR, Harmony Engine: https://www.kvraudio.com/product/harmony-engine-by-antares-audio-technologies
- [S9] oeksound soothe2 manual: https://storage.googleapis.com/oeksound-downloads/soothe2/soothe2_ManualFAQ.pdf
- [S10] Sound On Sound, soothe2 review: https://www.soundonsound.com/reviews/oeksound-soothe-2
- [S11] Trackspacer manual and product page: https://manuals.online/wavefactory/software/trackspacer/user-manual/22c48 , https://www.pluginboutique.com/products/3259
- [S12] Softube Tube-Tech CL 1B manual: https://softube.com/user-manuals/tube-tech-cl-1b-and-cl-1b-mk-ii-compressors
- [S13] Sound On Sound, Seventh Heaven Professional review: https://www.soundonsound.com/reviews/liquidsonics-seventh-heaven-professional
- [S14] VocAlign 6 Pro user guide: https://www.synchroarts.com/manuals/VocAlign6Pro/Manual/HTML/adjusting-the-automatic-time-and-pitch-matching.html
- [S15] Nail The Mix, 1176 into LA-2A: https://www.nailthemix.com/the-1176-into-la-2a-trick-how-to-stack-vocal-compressors
- [S16] Waves CLA-76 user guide: https://manuals.plus/waves/cla-76-compressor-limiter-plug-in-manual
- [S17] Slate Digital Fresh Air docs: https://docs.slatedigital.com/FreshAir/Fresh%20Air.html
- [S18] Soundtoys MicroShift page: https://www.soundtoys.com/?p=124
- [S19] Plugin Alliance bx_dynEQ V2: https://plugin-alliance.com/en/products/bx_dyneq_v2.html
- [S20] Plugin Alliance bx_opto: https://plugin-alliance.com/en/products/bx_opto.html
- [S21] Antares, Afrobeats vocal production: https://www.antarestech.com/blog/afrobeats-vocal-production-how-to-get-the-sound-thats-taking-over-global-music
- [S22] Sound On Sound, Ozone 12 Advanced review: https://www.soundonsound.com/reviews/izotope-ozone-12-advanced
- [S23] Sound On Sound, Inside Track: Rod Wave "Street Runner": https://www.soundonsound.com/techniques/inside-track-rod-wave-street-runner
- [S24] Sound On Sound, Inside Track: Polo G "Rapstar": https://www.soundonsound.com/techniques/inside-track-polo-g-rapstar
- [S25] Sound On Sound, ShaperBox 3 review: https://www.soundonsound.com/reviews/cableguys-shaperbox-3
- [S26] Sweetwater, Auto-Tune Vocal Reverb: https://www.sweetwater.com/store/detail/ATVocalRev--antares-auto-tune-vocal-reverb
- [S27] FL Studio manual, Optimizing: https://flstudio.image-line.com/help/html/app_opt.htm
- [S28] Sound On Sound, Inside Track: Burna Boy "Time Flies": https://www.soundonsound.com/techniques/inside-track-burna-boy-time-flies
- [S29] Sound On Sound, Inside Track: SZA "Kill Bill": https://www.soundonsound.com/techniques/inside-track-sza-kill-bill
- [S30] Universal Audio, Using the LA-2A and 1176: https://www.uaudio.com/blogs/ua/how-to-use-the-la-2a-and-1176-in-your-mix
- [S31] FabFilter Pro-MB help, Processing mode: https://www.fabfilter.com/help/pro-mb/using/processingmode
- [S32] FabFilter Saturn 2 help: https://www.fabfilter.com/help/saturn
- [S33] Soundtoys Decapitator manual: https://www.soundtoys.com/wp-content/uploads/Decapitator-Manual.pdf
- [S34] Sound On Sound, Soundtoys 5 review: https://www.soundonsound.com/reviews/soundtoys-5
- [S35] Slate Digital VTM docs: https://docs.slatedigital.com/VTM/Virtual_Tape_Machines.html
- [S36] Plugin Alliance, Guide to clipper plugins: https://www.plugin-alliance.com/blogs/news/a-guide-to-clipper-plugins-how-to-make-your-mix-louder
- [S37] iZotope, Clipping in mixing: https://www.izotope.com/en/learn/clipping-in-mixing
- [S38] Valhalla DSP, VintageVerb modes: https://valhalladsp.com/2023/02/10/valhallavintageverb-the-modes/
- [S39] FabFilter Pro-R 2 help: https://www.fabfilter.com/help/pro-r
- [S40] Soundtoys EchoBoy page: https://www.soundtoys.com/echoboy/
- [S41] MusicTech, Jesse Ray Ernster on Burna Boy's African Giant: https://www.musictech.com/features/interviews/jesse-ray-ernster-mixing-burna-boy-african-giant/
- [S42] FabFilter Timeless 3 help: https://www.fabfilter.com/help/timeless
- [S43] Sound On Sound, MicroShift review: https://www.soundonsound.com/reviews/soundtoys-microshift
- [S44] Nuro Audio, Xvox vs Xvox Pro: https://nuroaudio.com/pages/compare-xvox
- [S45] Plugin Alliance bx_limiter True Peak: https://www.plugin-alliance.com/en/products/bx_limiter_true_peak.html
- [S46] iZotope, What's new in Ozone 12: https://www.izotope.com/community/blog/ozone-12
- [S47] Production Expert, 5 greedy plug-ins: https://www.production-expert.com/production-expert-1/2018/2/21/5-greedy-plug-ins-that-use-a-lot-of-my-cpu-power
- [S48] Sound On Sound, T-RackS 6 review: https://www.soundonsound.com/reviews/ik-multimedia-t-racks-6
- [S49] IK Multimedia, White 2A: https://www.ikmultimedia.com/products/trwhite2a
- [S50] IK Multimedia, Black 76: https://www.ikmultimedia.com/products/trblack76/index.php?p=info
- [S51] Plugin Boutique, T-RackS 6 MAX contents: https://www.pluginboutique.com/products/13064-T-RackS-6-MAX
- [S52] Sound On Sound, Joe Chiccarelli Vocal Strip review: https://www.soundonsound.com/reviews/ik-multimedia-joe-chiccarelli-vocal-strip
- [S53] Making A Scene, Plugin Alliance Mega Bundle review: https://www.makingascene.org/plugin-alliance-mega-bundle-review/
- [S54] Guitar World, T-RackS American EQs: https://www.guitarworld.com/news/ik-multimedias-t-racks-custom-shop-adds-three-classic-american-eqs
- [S55] Mix, T-RackS 6 real-world review: https://www.mixonline.com/technology/reviews/plug-ins/ik-multimedia-t-racks-6-a-mix-real-world-review
- [S56] Sweetwater, Stealth Limiter: https://www.sweetwater.com/store/detail/TRCSSTL--ik-multimedia-t-racks-stealth-limiter-plug-in
- [S57] Brahima's FL Studio plugin scan, 2026-12-06 (names only)
- [S58] Image-Line forum, ARA2 support request: https://forum.image-line.com/viewtopic.php?p=2083384
- [S59] LANDR Mastering Plugin PRO: https://www.landr.com/mastering-plugin/
