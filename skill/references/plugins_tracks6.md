# T-RackS 6 reference (Brahima owns T-RackS 6 MAX)

Verified facts per module: what it models, key controls, latency, CPU,
character, starting points, sources. Researched Dec 2026 for FL Studio 2025 on
Brahima's laptop (Ryzen 7 3700U, 4 cores/8 threads, 12 GB RAM). "NOT
DOCUMENTED" / "NOT FOUND" means no source gave it: do not fill the gap with a
guess. Say "set it by ear and meter" instead.

## Quick picks for Brahima (from the facts below)

- **Vocal peak + level pair:** Black 76 (1176 LN; attack 20-800 us, release
  50-1100 ms, 7 = fastest) into White 2A (LA-2A; Compress mode, no
  attack/release). Both light; Comprexxor uses more CPU than either.
- **Character compressor:** Comprexxor (Distressor): 2nd-order = fuller bass
  and vocals, 3rd-order = transients forward. Sourced starts: kick ratio 4,
  3rd order, 10 ms / 100 ms, ~6 dB GR; snare bus ratio 6, 2nd order,
  sidechain HP ~120 Hz.
- **Bus glue:** Bus Compressor (SSL G-bus VCA, plus a Grit switch for 2nd
  harmonic). Hardware-generic start: 2:1, 10 or 30 ms attack, Auto release,
  2-4 dB GR.
- **Cheap reverb sends:** CSR Room/Plate/Hall (SOS: negligible CPU). Sunset
  Sound chambers "add instant magic to almost any vocal" but CPU is unknown;
  use as one send.
- **Avoid stacking on this laptop:** tape machines (SOS: one instance takes a
  fair chunk of a thread) and the modules users flag for CPU: Classic
  Clipper, EQ-81, Space Delay, Tape Echo, Tapes, Quad Saturator. Print or
  freeze them.
- **Parallel paths:** FL users report phasing when T-RackS plugins sit in
  parallel even though they report latency. Check phase (MixBuddy stereo
  tools or polarity flip test) after any T-RackS parallel bus.
- **Mastering:** Stealth Limiter is single-band, level-tracking (not classic
  look-ahead); users run it as the first of two limiters. Master Match X:
  learn on the loudest section, then trim EQ Match; it "can be pushed into a
  disastrous master if abused".

## Black 76
- Models: UREI/UA 1176 "blackface" low-noise (LN) revision — FET limiting amplifier, Bill Putnam design (SOS).
- Key params: Ratio buttons 4/8/12/20:1 plus virtual "All" button (= all-buttons-in / nuke mode; distortion rises, attack/release "no longer fixed and stable"). No threshold — input gain vs fixed threshold, output make-up. Attack 20–800 microseconds (fastest fully clockwise); Release 50–1100 ms (fastest clockwise). VU meter GR/level. Stereo/dual-mono/M-S. Extra vs hardware: dedicated "All ratios" button; Off switch disables compression but leaves modeled I/O coloration (SOS, MusicRadar).
- Latency: NOT DOCUMENTED (SOS review silent).
- CPU: Comprexxor review (Lord Reverb) notes Black 76 is lighter than Comprexxor on the same system ("Comprexxor pulled more resources than the White 2A or White 76 models").
- Character: "imposes a definite character" in "a very musical and powerful way" when pushed; nuke mode "very down and dirty" (SOS Paul White). Nearly identical to UA's 1176 emulation "even in the 'nuke' position", UA slightly more defined/clear.
- Starting points: SOS: flattering on voices and instruments; "beefing up drums without killing the transient detail"; nuke adds "dirt and attitude to drums, bass and even vocals". NailTheMix (metal context): "go-to for aggression and punch... ultra-fast attack time makes it perfect for slamming a snare". Gearspace shootout users ran slowest attack/fastest release, 4:1, ~-7 dB GR on bass.
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-black-76-white-2a ; https://www.musicradar.com/reviews/tech/ik-multimedia-black-76-493446 ; https://gearspace.com/threads/uad-1176-vs-ik-black-76-shootout.1106634 ; https://www.nailthemix.com/ik-multimedia-t-racks-6 ; https://lordreverb.com/plugins/ik-multimedia-comprexxor-review

## White 2A
- Models: Teletronix LA-2A leveling amplifier (opto: sidechain lamp + photosensitive element).
- Key params: Gain (output), Peak Reduction (amount), Limit/Compress switch ("fairly gentle compression" vs "more aggressive, limiter-type operation"), meter 0VU = +10 or +4 dB. No attack/release controls — "What you get is what you get!" (SOS). No sidechain EQ knob on the SOS-reviewed unit.
- Latency: NOT DOCUMENTED.
- CPU: Light — lighter than Comprexxor per Lord Reverb review.
- Character: "you can pile on a lot of gain reduction without incurring unpleasant side-effects"; UA LA-2A plug-in had "a touch more clarity/focus".
- Starting points: SOS: suits vocals, "adds a nice polish to acoustic guitars", warms bass, gentle use on buses. Standout trick: White 2A in M-S on a final mix — small low-ratio compression on Mid, a little more on Side "really opened out the mix".
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-black-76-white-2a ; https://lordreverb.com/plugins/ik-multimedia-comprexxor-review

## Comprexxor (highest priority)
- Models: Empirical Labs Distressor ("based on one of the most flexible and creative analog compressors ever made" — IK page; Distressor widely named in press: MusicRadar "inspired by... Empirical Labs Distressor, known for Swiss Army Knife levels of flexibility").
- Key params: 8 selectable ratio curves (1:1 warmth-without-compression up to 20:1, plus "Max" full brickwall limiting curve); ratios are switched (7 ratios + Max per Gearspace). Selectable 2nd-order (tube-like, even harmonics — "warmer, denser"; makes "bass and vocals feel fuller") or 3rd-order (tape-like, odd harmonics — "pushes transients forward", aggressive on percussive material) harmonic distortion; both run continuously alongside compression, not parallel. Opto mode: selecting it makes the unit work "as a standard opto-compressor, adjustable with attack and release controls" (MusicRadar). Sidechain: two adjustable filters — high-pass and band-pass on the detector path (IK page: "high-pass/band-pass filters on the sidechain path"); snare-bus use with HP ~120 Hz (Lord Reverb). Tone knob gives extra harmonic-distortion control range (Gearspace). Exact ms attack/release ranges: NOT FOUND in any source I saw (hardware EL8 spec is 50 µs–50 ms attack — hardware figure only, from theproaudio.com Distressor listing, not IK's plugin).
- Latency: NOT DOCUMENTED. Runs inside the T-RackS shell (Lord Reverb, TR5 era).
- CPU: Lord Reverb: "IK hasn't published CPU load figures"; "Comprexxor pulled more resources than the White 2A or White 76 models on the same system" — "Not crushing, but annoying when you're stacking multiple instances"; CPU efficiency 3.3/5; "higher than we'd like for a mastering session with multiple instances".
- Character: "harmonic modes deliver real character; not the closest hardware clone but genuinely useful color"; vs UAD Arousor: "UAD tracks the hardware's specific knee behavior more accurately", "Arousor's release response feels tighter"; Comprexxor "trades some of that hardware accuracy for the expanded feature set"; dirtier character when wanted.
- Starting points (Lord Reverb review, real session values): Kick: ratio 4, 3rd-order distortion, attack 10 ms, release 100 ms, ~6 dB GR — kick "stopped fighting the snare". Snare bus: ratio 6, 2nd-order tube mode, sidechain HP ~120 Hz — "snare got thicker through the body without the hat bleed getting louder". Mix bus M-S: ratio 3 mid / ratio 2 sides, shorter mid release — "center tightened without narrowing the stereo image". Band-pass sidechain usable for vocal de-essing (reviewer found response "slightly slower than ideal on fast consonants"). Room mics: ratio 8 for "squashed, 90s alt-rock drum sound". Hardware-derived familiar setting (accessanalog.com, hardware Distressor article): 6:1, attack 2, release 4, Dist 2/3 off.
- Sources: https://www.ikmultimedia.com/products/comprexxor/ ; https://www.musicradar.com/news/ik-multimedia-releases-the-t-racks-comprexxor-plugin-so-does-it-distress-or-impress ; https://lordreverb.com/plugins/ik-multimedia-comprexxor-review ; https://gearspace.com/threads/ik-multimedia-comprexxor.1352659 ; https://www.theproaudio.com/shop/ (hardware EL8 spec) ; https://accessanalog.com/distressor-vs-1176/

## VC 670 (Vintage Tube Compressor/Limiter Model 670)
- Models: Fairchild 670 tube compressor (identified in Japanese review title "TR5 VC-670 Review — T-RackS 5 Fairchild 670 Tube Compressor" and dealer listings "Vintage Tube Compressor/Limiter Model 670").
- Key params: NOT FOUND in fetched sources (generic Fairchild 670 hardware has 6 time constants, threshold, input/output — emastered.com hardware article; IK-specific values not verified).
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: (note.com reviewer) "produces a clean, polished sound that is safe, for better or worse. Recommended for those who like rock sounds."
- Starting points: NOT FOUND.
- Sources: https://note.com/masatsumu/n/n5081d2c3f12b ; https://emastered.com/blog/vari-mu-compression ; https://discuss.cakewalk.com/topic/84279-ik-multimedia-t-racks-joe-chiccarelli-vocal-strip-2999-until-33125

## Dyna-Mu
- Models: Manley Vari-Mu-style vari-mu tube comp/limiter (added in T-RackS 5: SOS Facebook news "T-RackS 5... adds Dyna-Mu comp/limiter"; Manley Vari-Mu lineage named in press). IK-specific parameter list: NOT FOUND in my sources.
- Latency/CPU/Character/Starting points: NOT FOUND (not deep-dived within budget).
- Sources: https://www.facebook.com/soundonsoundmag/posts/1895541553793657 ; https://gearspace.com/threads/manley-vari-mu-and-or-dangerous-compressor-for-mastering.1034568 (hardware context only)

## Bus Compressor
- Models: SSL 4000 G-bus VCA compressor — IK page: "mix bus VCA type compressor of a worldwide known and acknowledged British large format mixing console" of the 1980s (SSL not named for trademark reasons; proaudio.tech calls it "a simulation of the SSL classic").
- Key params: IK product page lists no parameter ranges. Adds a "Grit" switch not on hardware: "reproduce the slightly increased 2nd harmonic distortion of an out of calibration unit" — a character many engineers prefer. (Hardware-standard SSL bus starting point, generic source not IK-specific: 2:1, 10 or 30 ms attack, Auto release, 2–4 dB GR on peaks; 4:1 for more obvious — mixingconsoleexpert.com.)
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: the "glue effect" — "every instrument blends nicely with the others"; IK measured compression curve, soft-knee behavior, detection circuit "down to the very single component".
- Starting points: Only hardware-generic values above (flagged as such). KVR thread "Driving the IK Multimedia Bus compressor" exists (master-bus gain-staging discussion).
- Sources: https://www.ikmultimedia.com/products/trbuscomp/ ; https://www.proaudio.tech/reviews/ik-multimedia-t-racks-6 ; https://mixingconsoleexpert.com/en/ssl-bus-compressor-history-settings ; https://www.kvraudio.com/forum/viewtopic.php?t=395097

## Opto Comp (Opto Compressor)
- Models: IK original design — "not modeled after anything really" (HomeRecording T-RackS 3 Deluxe review); "opto compressor" architecture.
- Key params: NOT FOUND in detail (midi-audio-expert.com snippet cites "threshold: -30→+20 dB" for an opto compressor in a tube-plugin roundup — attribution to this exact plugin unverified).
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: TapeOp: "Opto compressor's gain-reduction stage — very smooth."
- Starting points: Sweetwater product copy: "excels at gently taming dynamics on individual tracks like vocals or bass... fantastic choice for bus compression on drums or even the master [bus]."
- Sources: https://homerecording.com/bbs/threads/obi-t-racks-3-deluxe-review.285725 ; https://tapeop.com/reviews/gear/70/t-racks-3-deluxe-plug-in-suite ; https://www.sweetwater.com/store/detail/TRCSOPC--ik-multimedia-t-racks-opto-compressor-plug-in

## Precision Comp-Limiter
- Models: "legendary British compressor... Originally produced in the '70s as an evolution of the previous 2254 model" (IK page; 2254→33609 Neve lineage implied but Neve never named; B&H lists it as "British-style limiter emulating bridged-diode gain-reduction circuitry"). Gearspace user: "the best 33609 plugin I've heard".
- Key params: Compressor and limiter can be engaged/excluded separately (combined GR + time constants). Threshold/ratio/attack/release values NOT listed by IK.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: "unique, fat and bold character" from diode-bridge + closely modeled input/output transformers; Class-A circuit colors sound "even when no compression is applied".
- Starting points: Gearspace user quote: "awesome on toms and on the drum bus". IK demos cover drum/EDM/rock.
- Sources: https://ikmultimedia.com/en-us/products/trpreccomplim ; https://gearspace.com/threads/how-do-we-feel-about-ik-multimedia-compressors.1310156 ; https://www.bhphotovideo.com/c/product/1263408-REG/ik_multimedia_tr_max_ddu_in_t_racks_max_mastering.html

## Quad Compressor / Quad Limiter
- Models: IK modern multiband designs ("contemporary classics like our multiband Quad compressor" — Alto Music T-RackS MAX listing; "Quad Limiter — limiter version of Quad Comp" — KVR/user copy).
- Key params: NOT FOUND in verified sources (multiband crossover architecture referenced only).
- Latency: NOT DOCUMENTED (multiband designs typically incur PDC; no IK statement seen — do not assume). CPU: NOT FOUND.
- Character: KVR user: "both quad compressor and quad limiter are not by definition bad plugins" (couldn't fit author's EDM material).
- Starting points: NOT FOUND.
- Sources: https://www.altomusic.com/products/ik-multimedia-t-racks-max-digital-upgrade-tracksmax ; https://www.kvraudio.com/forum/viewtopic.php?t=381860 ; https://www.kvraudio.com/developer/ik-multimedia

## EQ-73
- Models: Neve 1073 EQ (identified via dealer/YouTube "Free Neve 1081 Plugin | IK TRackS Eq 81" pairing and third-party comparisons, e.g., KVR "Sonimus Burnley 73 VS Waves Scheps-73 VS IK multimedia EQ 73").
- Key params / Latency / CPU / Starting points: NOT FOUND (no IK page or review fetched in budget).
- Character: only third-party comparisons exist (KVR thread pits it against Scheps-73).
- Sources: https://www.kvraudio.com/forum/viewtopic.php?t=462726&start=60 ; https://www.youtube.com/watch?v=0F2ixuKkFvc

## EQ-81
- Models: Neve 1081 EQ.
- Key params / Latency / CPU / Character / Starting points: NOT FOUND (not deep-dived).
- Sources: https://www.youtube.com/watch?v=0F2ixuKkFvc

## EQP-1A (Vintage Tube Program Equalizer)
- Models: Pultec EQP-1A — "Extremely accurate modeling of two real world units" with IK DSM/SCS tech (JRR/IK copy). Original EQP-1 (1951) was first passive program EQ; EQP-1A added tube makeup gain (12AU7, 12AX7, 6X4).
- Key params: IK/JRR copy "closely replicates the frequency centers, boost/cut ranges and filters bandwidth" but does NOT list exact Hz values. Generic Pultec low-band frequencies (20/30/60/100 Hz) per Pultec-style guides (pluginsmasters.com: "Low frequency... 20 Hz 30 Hz 60 Hz 100 Hz") — hardware-standard values, not IK-verified. Wide filter bandwidth; IK suggests pairing with a sharper-Q EQ for surgical cuts.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: "euphonic and musically rich" tube stage; character most apparent on broad boosts; "shines in mix bus situations".
- Starting points: JRR/IK: low-end "whomp" on kick drum, presence on drum overheads, "color" and "air" on vocals. The "Pultec trick" (simultaneous low boost + attenuate at same freq for tight boosted bass with resonance dip) is name-checked by IK's store copy ("the 'Pultec EQ Trick'") but not explained there; explanation + freq options in pluginsmasters guide: boost and attenuate the same low frequency simultaneously; 20 Hz deepest shaping, 30 Hz for electronic kicks/synth bass, 60 Hz often better for modern kicks (songmixmaster.com).
- Sources: https://www.jrrshop.com/ik-multimedia-vintage-tube-program-equalizer.html ; https://pluginsmasters.com/blogs/guides/pultec-eqp-1a-how-to-use ; https://songmixmaster.com/how-to-use-pultec-eq-for-warm-and-punchy-sound ; https://www.makingascene.org/how-to-use-a-pultec-style-tube-eq

## EQ-PA / EQ-PB / EQ-PG (API 550A / 550B / 560)
- Models: API 550A (EQ PA), 550B (EQ PB), 560 graphic (EQ PG) — API style per reaper.blog ("EQ-PG... an API style EQ with different control layout") and note.com TR5 EQ PA/PB/PG review.
- Key params: NOT FOUND in IK-specific detail (note.com: easy scooped-mid sound, good for drums/guitars).
- Latency: NOT DOCUMENTED. CPU: NOT FOUND (Gearspace user wishlist asks IK to "Reduce CPU on... 81" — that refers to EQ-81).
- Character: note.com (EQ PA/PB/PG): "easy to create a scooped-mid sound... get the sound of drums and guitars closer to your vision". Hardware API reference (Gearspace): 550A "always warm, big and huge, soft like a big pillow... a bit smearing"; 550B "always bright and clean".
- Starting points: NOT FOUND (IK-specific).
- Sources: https://note.com/masatsumu/n/n319d9fee5bc4 ; https://reaper.blog/2019/09/eq-pg-review ; https://gearspace.com/threads/api-550a-550b-560.592130 (hardware)

## British Channel
- Models: SSL 4000 E console channel strip (identified via Reddit thread title "IK Multimedia SSL 4000e (The British Channel Strip)"; T-RackS 5-era ask.video review covers it among three modules).
- Key params: Full channel strip with EQ + dynamics (+ gate/expander typical of the design — NOT itemized in my fetched sources).
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: KVR: "the 4000 sounds great if you crank both input and output". Reddit user: its compressor is "extremely resistant [to push]" and "never sat well with me" vs brainworx SSL. ask.video: British Channel "slightly warmer" than White Channel.
- Starting points: NOT FOUND (IK-specific).
- Sources: https://www.reddit.com/r/mixingmastering/comments/1i4j6zy/ ; https://www.kvraudio.com/forum/viewtopic.php?t=401301 ; https://ask.video/article/audio/review-ik-multimedia-adds-three-new-modules-to-t-racks

## White Channel
- Models: SSL 9000 J-series modern console channel strip (KVR thread "Which Series Does the IK British/White Channel Model?" — "the 9000, also like the hardware, has great input saturation, but clipping the output..."; IK markets it as "modern counterpart to our acclaimed British Channel... a modern, high resolution large format analogue [console]").
- Key params: NOT FOUND in detail.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: ask.video: "the White channel has a brighter more aggressive sound, with the British channel coming across slightly warmer".
- Starting points: NOT FOUND.
- Sources: https://www.kvraudio.com/forum/viewtopic.php?t=401301 ; https://gearspace.com/threads/ik-multimedia-white-channel-modern-channel-strip.834330 ; https://ask.video/article/audio/review-ik-multimedia-adds-three-new-modules-to-t-racks

## Joe Chiccarelli Vocal Strip
- Models: Chiccarelli's own vocal chain, built from modeled pieces. Modules (per Vintage King interview): three parallel compressors — Main (pair of 1176s), Retro (vintage Fairchild), Heavy (hybrid of UA 176 + Tube-Tech CL 1B, modeled on Sunset Sound's 176 after LA-2A/CL 1B tries; "a little distorted, a little gritty—but that's the magic... makes a vocal jump out the track, almost like... a guitar overdrive pedal"); EQ with Body and Air bands based on Pultec EQP-1A3 ("my favorite frequencies for the top and bottom"); Presence control based on API 550A placed after main comp ("boost a little bit of 3 or 5 kHz"); live chamber reverb + plate reverb; analog-style and digital-style delays; modulation based on AMS DMX delay/pitch shifter and Eventide H949 ("gives the track an instantaneous vocal double"). No gate or de-esser mentioned.
- Key params: Simple macro control per compressor ("I love the way each of the compressors just has a simple macro control. It's tuned to work" — dancetech via IK blog). Every parameter automatable.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: parallel-compression vocal machine learned from Shelly Yakus; "radio-ready vocals using advanced parallel compression techniques".
- Starting points: Keep 1176 through the song, engage Fairchild on choruses for "a tougher vocal sound"; Presence at 3 or 5 kHz "whichever is appropriate"; doubles via H949 modulation; also does telephone filtering/distorted vocals.
- Sources: https://vintageking.com/blogs/product-news/creating-joe-chiccarellis-vocal-strip ; https://ikmultimedia.com/en-us/blogs/news/dancetech-on-joe-chiccarelli-vocal-strip ; https://blackoctopus-sound.com/product/t-racks-jon-chiccarelli-vocal-strip

## Lurssen Mastering EQ
- Models: "faithfully emulates a classic stereo tube [mastering EQ]" (Black Octopus copy; full sentence truncated in snippet — the modeled unit is not named in my sources).
- Key params / Latency / CPU / Starting points: NOT FOUND (Gearspace thread exists discussing it; not fetched).
- Sources: https://blackoctopus-sound.com/product/ik-lurssen-mastering-eq ; https://gearspace.com/threads/ik-multimedia-releases-t-racks-lurssen-mastering-eq-plugin.1444769/page-3

## Master EQ-432
- Models: Program EQ (Sweetwater categorization: "Program EQ Plug-in"); specific hardware NOT FOUND in my sources.
- Key params / Latency / CPU: NOT FOUND.
- Character/uses: Gearspace user: "I use the IKM Master EQ 432 quite a lot on guitars...".
- Sources: https://www.sweetwater.com/brand/ik-multimedia/plugins-virtual-processors ; https://gearspace.com/threads/ik-multimedia-releases-t-racks-lurssen-mastering-eq-plugin.1444769/page-3

## Classic Clipper
- Models: IK original peak clipper ("Unlike standard limiters... uses peak clipping to manage peaks, providing a more transparent sound" — Equipboard).
- Key params: NOT FOUND in detail.
- Latency: NOT DOCUMENTED. CPU: appears on a Gearspace user wishlist asking IK to "Reduce CPU on Classic Clipper, 81, Space Delay, Tape Echo, Tapes, Quad Saturator" (implies it is considered CPU-heavy by that user).
- Character: transparent peak control; Audio Geek Zine (T-RackS Deluxe era): "The Clipper and Brickwall Limiter work together to get things loud."
- Starting points: NOT FOUND.
- Sources: https://equipboard.com/items/ik-multimedia-t-racks-classic-clipper ; https://gearspace.com/threads/ik-multimedia-releases-t-racks-6.1434413/page-23 ; http://audiogeekzine.com/2012/02/review-ik-multimedia-t-racks-deluxe

## Saturator X
- Models: IK original multi-style saturator — "From tape to tube to transformer to transistor... 10 individual styles of saturation and distortion from the gentle, subtle hint of..." (Vintage King); "10 modes" (Gearspace release thread).
- Key params: Modes span transformer coloration, tape saturation, tube modes — Performer review names "tube modes (Push Pull for its crunch, Class A for its...)"; Sweetwater: "transformer excitement and tape breakup to full-on tube and solid-state distortion". Full 10-mode list NOT FOUND in fetched text.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND (not on the Gearspace "reduce CPU" list).
- Character: "classic analog saturation" across four color families.
- Starting points: NOT FOUND.
- Sources: https://gearspace.com/threads/ik-multimedia-releases-t-racks-saturator-x-for-mac-pc.1086220 ; https://vintageking.com/ik-multimedia-t-racks-saturator-x ; https://performermag.com/home-recording/best-daw-software/t-racks-saturator-x-plug-in-review ; https://www.sweetwater.com/store/detail/TRCSSAT--ik-multimedia-t-racks-saturator-by

## Quad Saturator (formerly "Pusher")
- Models: IK original. NOTE: shipped in T-RackS 6 v6.0 as "Pusher"; renamed "Quad Saturator" in v6.1.2 (changelog line "Pusher: renamed to Quad Saturator, session recall will..." seen in v6.1.2 release notes).
- Key params: 4-band saturation, five different saturation types per band, envelope control/follower per band (IK announcement + MusicRadar + rekkerd).
- Latency: NOT DOCUMENTED. CPU: on the Gearspace user "reduce CPU" wishlist (see Classic Clipper entry).
- Character: rekkerd: "a dynamic, multi-band, saturation powerhouse" that "responds to audio in a way that's both natural and organic"; spans "subtle warmth through to flat-out distorted destruction" (SOS, on Pusher).
- Starting points: SOS (Pusher): "strong on drums, bass and vocals".
- Sources: https://ikmultimedia.com/en-us/blogs/news/ik-releases-t-racks-6 ; https://rekkerd.org/review-t-racks-6-max-by-ik-multimedia ; https://www.soundonsound.com/reviews/ik-multimedia-t-racks-6 ; https://www.torrentmac.net/ik-multimedia-t-racks-6-max-v6-1-2 (changelog)

## Lo-Fi Punch
- Models: IK original "harmonics and dynamics multiprocessor" (IK announcement).
- Key params: Noise, Wow, Flutter and Pitch controls (SOS); LO-FI dial with two types of vintage saturation (rekkerd).
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: SOS: not really an RC-20 rival — more about "grit and characterful compression"; lo-fi charm or "a harder, darker edge". rekkerd: LO-FI dial "really brings this module to life... add grit and dirt"; overlaps with T-RackS tape emulations.
- Starting points: NOT FOUND.
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-t-racks-6 ; https://rekkerd.org/review-t-racks-6-max-by-ik-multimedia ; https://ikmultimedia.com/en-us/blogs/news/ik-releases-t-racks-6

## Tape Machine 440
- Models: Ampex 440B (US, late 1960s).
- Key params (all four TMs share): tape speed, head selection, record bias, drive, record/play EQ; true stereo mode (L/R channel differences); 4 tape formulations (3M/Scotch 250, Ampex 456 minus sticky-shed, Quantegy GP9, Ampex 499); wow/flutter via Transport Modeling switch.
- Latency: NOT DOCUMENTED. CPU: SOS (collection-wide): detailed modeling "eats up a fair amount of CPU overhead"; a single instance "takes a fair chunk out of one of my Mac's processing threads".
- Character: "lends a subtle but distinctive coloration"; original was the stereo mixdown standard with "a rounded, solid bass and a silky presence on highs and upper mids" (Best Service).
- Starting points: SOS: bias down a little to warm up; bias up to add presence. Push input levels to reveal color ("suitably crunchy" driven hard); moderate drive adds polish to a final mix; hard settings suit snare, distorted guitar, mid-rangey synths, parallel distortion on vocals.
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-t-racks-tape-machine-collection ; https://www.bestservice.com/en/t-racks_tape_machine_440.html

## Tape Machine 80
- Models: Studer A80 MkII (Swiss 24-track 2-inch, sold 1970–1988).
- Key params: same control set as above (shared).
- Latency: NOT DOCUMENTED. CPU: same SOS collection comment applies.
- Character: "Subtlety is the key here, with just a dash of harmonic enhancement and that all-important magic glue". vi-control user: "Of the four I like Tape Machine 80 best. It does have hyped bass and high 'air' frequencies, so perhaps not ideal on the master bus."
- Starting points: see Tape Machine 440 (SOS collection-wide guidance).
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-t-racks-tape-machine-collection ; https://vi-control.net/community/threads/ik-multimedia-tape-machine-the-reel-deal.93913/page-2

## Tape Machine 24
- Models: MCI JH24 (first built 1980, US studios).
- Key params: shared set. Latency: NOT DOCUMENTED. CPU: as above.
- Character: transformerless op-amp circuitry aimed at "the cleanest sound possible from tape"; pushing levels brings warmth; low-level running "extremely subtle".
- Starting points: see TM 440.
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-t-racks-tape-machine-collection

## Tape Machine 99
- Models: Revox PR99 MkII (1980s high-end stereo, Studer-built).
- Key params: shared set. Latency: NOT DOCUMENTED. CPU: as above.
- Character: "very smooth frequency response, with less of a bass end 'head bump' than typical machines"; mixed discrete/op-amp design.
- Starting points: see TM 440.
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-t-racks-tape-machine-collection

## TASCAM 388 / PORTA ONE / TEAC A-3340S / TEAC A-6100 MKII (TASCAM Tape Collection)
- Models (per IK announcement, Oct 12, 2021, official TASCAM collaboration — TASCAM selected and rebuilt each unit and provided tape-bias info):
  - TASCAM 388 "Studio 8-track" (1985): 8-channel console + 8-track tape in one; "revered for its warm and evocative sound".
  - TASCAM Porta One Ministudio (1984): best-selling PORTASTUDIO cassette 4-track; "popular for creating 'lo-fi' sounds, creative experiments and even live performance".
  - TEAC A-3340S (early '70s): "the deck behind many famous song demos, and even whole albums made by some of the most influential rock bands ever".
  - TEAC A-6100 MKII (1973): upgraded mastering recorder; sought after for "adding tape warmth and color".
- Key params: input/output levels, selectable input and reproduction audio paths, classic tape formulations, physically modeled alignment section (bias levels, record levels, record/play EQs), Transport Modeling, True Stereo.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND for TASCAM collection specifically (IK tape plugs generally flagged CPU-heavy — see general facts).
- Character: "warmth, and subtle idiosyncrasies" of analog (IK CTO Davide Barbi).
- Starting points: NOT FOUND (lo-fi Porta One use is the only stated application).
- Sources: https://ikmultimedia.com/en-us/blogs/news/ik-multimedia-announces-the-t-racks-tascam-tape-collection ; https://www.sweetwater.com/store/detail/TRacksTascamTape--ik-multimedia-t-racks-tascam-tape-collection ; https://tascam.com/us/learn/detail/50858

## Sunset Sound Studio Reverb
- Models (v1, Feb 2020; v2 "II", Feb 2026): the rooms of Sunset Sound Recorders, LA — three live rooms (Studios 1, 2, 3), echo chambers, isolation booths, EMT plates, and an AKG BX20 spring. 336 live-room IRs total (Dubspot spec page for v2); each live room multisampled 20+ loudspeaker positions (SOS: "multisampled more than 20 times"); VRM = Volumetric Response Modeling — the reverb changes as you move the source on a grid, rather than one static IR per room. Studios 1 and 3 have variable damping (Dubspot; SOS says listening position is halfway along the left side for Studios 1/2, reversed for Studio 3).
- Key params (v2): dual independent reverb engines, each with own pre-delay, decay time, size, width, panning, level, filters, and three-band EQ; combine live room + chamber/plate/spring. (Numeric ranges not given in sources.)
- Latency: NOT DOCUMENTED (SOS review silent). CPU: NOT FOUND in fetched sources.
- Character: SOS: "the chambers in particular add instant magic to almost any vocal"; plates and live spaces "highly usable results with minimal [tweaking]"; "bridges the gap between applying a nice-sounding reverb to something and making it sound like room mics were placed in a great room"; "neither as complex nor as sophisticated" as UA Ocean Way Studios Deluxe. Gearspace user: "Basically a multiband reverb. Loved the vibe. Checked the phase and was floored by how well everything lined up phase wise."
- Starting points: SOS drums recipe: feed snare or full drum mix, position mid-grid, add "a small amount of chamber on the second channel" for "excitement and scale". Cakewalk forum user: "I love the rooms, especially Studio 2 for drums but the secret weapons are the plates, the chambers and the booths."
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-sunset-sound-studio-reverb-ii ; https://blog.dubspot.com/plugins/sunset-sound-studio-reverb-ii ; https://musictech.com/news/ik-multimedia-sunset-sound-studio-reverb ; https://gearspace.com/threads/ik-multimedia-t-racks-sunset-sound-studio-reverb-recreates-iconic-studios-spaces.1295027/page-22 ; https://discuss.cakewalk.com/topic/74826-ik-multimedia-sunset-sound-studio-reverb-2999-or-less

## Fame Studio Reverb
- Models: FAME Studios, Muscle Shoals, Alabama — 9 spaces total: 2 live rooms, 5 iso booths, an EMT plate reverb, and FAME's newly-restored echo chamber (IK press release via studio.se; SOS news).
- Key params / Latency / CPU: NOT FOUND in fetched sources.
- Character: "innovative controls for achieving the Muscle Shoals sound in any studio" (IK).
- Starting points: NOT FOUND.
- Sources: https://www.studio.se/nyheter/pressmeddelande/ik-multimedia-announces-t-racks-fame-studio-reverb-r565 ; https://www.soundonsound.com/news/ik-launch-fame-studios-reverb ; https://vi-control.net/community/threads/ik-multimedia-announces-t-⁠racks-fame-studio-reverb-intro-special-pricing.116575

## The Farm Stone Room
- Models: The stone live drum room at Genesis' Fisher Lane Farm studio (UK) — built by Hugh Padgham to the same specs as the Townhouse Studios room where the gated '80s drum sound originated (both rooms now gone; IK sampled the Farm before it closed). Songs tied to the sound: Phil Collins "In the Air Tonight", Peter Gabriel "Intruder", Genesis "Mama". Includes a modeled SSL 4000G console and SSL Listen Mic Compressor.
- Key params: input stage (level, stereo mode), output level, dry/wet mixer; Stereo room channel (transparent compressor + fixed 3-band EQ); Mono Crush channel (vintage STC 4021 "Ball & Biscuit" mic + aggressive compressor + 3-band EQ with semi-parametric mid); reverb pre-delay, decay time, room size, high-pass filter; Curtain dampening toggles.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: "combination of heavy reverb and massive compression" that defined '80s drums; stereo = natural and open, mono = "punchy and dirty"; "nothing else can get you the big smashed drum sound".
- Starting points: IK positions it primarily for drums — '80s recreation or "adding hugeness in modern rock and hip hop"; also EPs and electric guitar in demos.
- Sources: https://ikmultimedia.com/en-us/products/trfarmstoneroom ; https://vintageking.com/products/ik-multimedia-t-racks-the-farm-stone-room-reverb ; https://www.sweetwater.com/store/detail/TRacksFarmVerb--ik-multimedia-t-racks-farm-stone-room-reverb-plug-in

## CSR Hall / Plate / Room / Inverse (Classik Studio Reverb)
- Models: IK algorithmic (synthetic) reverb suite — four separate plug-ins: Plate, Hall, Room, Inverse; "modeled after popular outboard classics" stylistically (Sweetwater/YRS copy), not convolution.
- Key params: Easy mode (decay time, brightness, essentials); Advanced mode ~100 parameters incl. pre-delay, diffusion, echo, colour, reflections; modulation matrix (8 sources → 8 destinations), LFOs, 2 envelopes, Macros linking up to 8 parameters to one slider.
- Latency: NOT DOCUMENTED (SOS review silent). CPU: SOS: "Very little processor overhead" vs convolution reverbs; "two or three instances of CSR will add negligible load to a modern system"; listed Pro: "Low CPU overhead" — relevant for a weak laptop.
- Character: SOS: Room "perhaps the most impressive module" with "very realistic, short-decay ambiences"; Plate at long decays shows "slightly cyclic tonality" but at sensible settings "just the right amount of metallic coloration"; Inverse does classic gated/reverse + reverse tape; reverbs "integrate well with the dry sound".
- Starting points: SOS: Room suits drums and acoustic guitars; Inverse for gated/reverse effects.
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-classik-studio-reverb ; https://www.sweetwater.com/store/detail/ClassikRev--ik-multimedia-csr-classik-studio-reverb-software-suite ; https://www.kvraudio.com/product/t-racks-csr-classik-studio-reverb-by-ik-multimedia

## Dual Spring
- Models: Spring reverb — two modeled springs with "never-before-seen parameters such as spring material"; selectable spring material, stereo/mono, length, stretch (IK T-RackS 6 announcement). rekkerd: convolution-based, ten IRs captured from sought-after analog units across two parallel engines.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: rekkerd: blends "rich timbres, especially when overdriving the module"; SOS: "sounds authentically spring-like".
- Starting points: NOT FOUND.
- Sources: https://ikmultimedia.com/en-us/blogs/news/ik-releases-t-racks-6 ; https://rekkerd.org/review-t-racks-6-max-by-ik-multimedia ; https://www.soundonsound.com/reviews/ik-multimedia-t-racks-6

## Space Delay
- Models: YES — official Roland RE-201 Space Echo emulation ("emulation of the iconic tape delay Space Echo RE-201" — macprovideo/AskVideo news; synthanatomy: "an accurate emulation of the famous Roland delay").
- Key params / Latency / CPU: NOT FOUND in fetched text (Ask.Video review body would not load; Production Expert article exists). On Gearspace user CPU-reduction wishlist.
- Character: "flexible controls and instantly recognizable organic sound of the classic Roland RE-201" (AskVideo).
- Starting points: NOT FOUND.
- Sources: https://macprovideo.com/article/audio-hardware/ik-multimedia-releases-tracks-space-delay-plugin-emulation-of-iconic-tape-delay-space-echo-re201 ; https://synthanatomy.com/2020/07/ik-multimedia-intros-t-racks-space-delay-roland-re-201-recreation-as-plugin.html ; https://www.production-expert.com/production-expert-1/classic-tape-delay-sound-with-ik-multimedia-t-racks-space-delay

## Tape Echo
- Models: Echoplex EP-3 (1969) — "a faithful recreation of the highly sought after Echoplex EP3 tape delay" (multiple retail listings, consistent).
- Key params / Latency: NOT FOUND. CPU: on Gearspace user CPU-reduction wishlist.
- Character: "warm, organic, and slightly imperfect sound of classic tape delay" (Sweetwater).
- Starting points: NOT FOUND.
- Sources: https://www.bestservice.com/en/t-racks_tape_echo.html ; https://www.sweetwater.com/store/detail/TRCSTPEC--ik-multimedia-t-racks-tape-echo-plug-in ; https://www.kvraudio.com/product/t-racks-tape-echo-by-ik-multimedia

## Delay Lab
- Models: IK original "modern delay" (new T-RackS 6 module).
- Key params: Bit Reduction and Downsampling capabilities, applicable to both dry and processed signals for "aggressively degraded textures" (rekkerd); general delay controls not itemized in my sources.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: rekkerd: a modern digital delay; SOS: fills the suite's workhorse-delay gap — "Delay Lab ticks that box and more".
- Starting points: SOS: "Great on vocals and melodic lines."
- Sources: https://www.soundonsound.com/reviews/ik-multimedia-t-racks-6 ; https://rekkerd.org/review-t-racks-6-max-by-ik-multimedia

## Prism Reverb (new module, July 31, 2025)
- Models: IK original — "more than just another shimmer reverb", a 4-module sound-design reverb added to T-RackS 6 MAX (suite grew to 63 processors).
- Key params: Reverb Core (initial reflections, Size, Diffusion — tight spaces to vast ambiences); Modulation built into reverb stage (Depth, LFO Rate, randomization, per-channel L/R for asymmetrical textures); two independent pitch shifters, ±2-octave range, fine tuning to 1/100th of a semitone, dedicated level/pan; Feedback section shaping shimmer intensity/tone with frequency-specific high/low shaping, FB PITCH switch (pitch in/out of loop) and FLIP (stereo channel swap each pass). Artist presets for Bass, Guitar, Keys, FX, Voice.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: "Traditional shimmer reverbs end at beautiful" — Prism goes into "the lush, the infinite, and the experimental"; textures that "breathe, dance, and evolve".
- Starting points: NOT FOUND (preset categories above).
- Sources: https://ikmultimedia.com/en-us/blogs/news/ik-releases-t-racks-6-prism-reverb ; https://www.bonedo.de/artikel/ik-multimedia-t-racks-6-prism-reverb-hall-fuer-sound-designer

## Triad Chorus
- Models: IK original tri-chorus — "Shape motion with three independently controlled chorus" (IK T-RackS 6 product page). Released Dec 3, 2024 (KVR news line).
- Key params / Latency / CPU / Character / Starting points: NOT FOUND (not deep-dived).
- Sources: https://ikmultimedia.com/en-us/products/tr6 ; https://www.kvraudio.com/news/ik-announces-leslie-collection-for-amplitube-and-t-racks-40092

## Leslie
- Models: Official Leslie rotary-speaker emulation (IK "Leslie Collection" for AmpliTube and T-RackS, announced 2018 with official Leslie licensing).
- Key params / Latency / CPU / Starting points: NOT FOUND (not deep-dived).
- Sources: https://www.kvraudio.com/news/ik-announces-leslie-collection-for-amplitube-and-t-racks-40092 ; https://www.kvraudio.com/developer/ik-multimedia

## Stealth Limiter
- Models: IK original — "Ultra-Transparent Mastering Inter-Sample Peak Limiter". IMPORTANT: IK's page describes it as a single-band peak limiter, NOT multiband (the Classic Multiband Limiter is a separate product).
- Key params: "advanced inter-sample peak limiting algorithm" driven by a "smart level-tracking algorithm"; reduces "levels below the volume ceiling moment-by-moment" rather than traditional look-ahead envelope-based fast-attack compression; "This algorithm doesn't sound like a compressor, and that's because it's not a compressor!" Control list not itemized on the page I fetched.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: IK claims "the most transparent, clear and loud software mastering peak limiter available"; "an impressive increase in loudness without the discernable effects of compression". Reddit user: "The IK Stealth Limiter lives permanently in my mastering chain as the first of the two limiters I tend to use. It's very transparent." Sweetwater user review: "an extremely good transparent mastering limiter... surpasses the standard set by the ol' faithful Waves L2."
- Starting points: Reddit user practice: first of two limiters in the chain (i.e., gain-stage into Stealth, follow with a final brickwall).
- Sources: https://ikmultimedia.com/en-us/products/trstealthlimiter ; https://www.reddit.com/r/AudioProductionDeals/comments/1n6senp/ ; https://www.sweetwater.com/store/detail/TRCSSTL--ik-multimedia-t-racks-stealth-limiter-plug-in/reviews ; https://www.musicradar.com/reviews/tech/ik-multimedia-stealth-limiter-630431

## Brickwall Limiter
- Models: IK original "intelligent" mastering limiter — nine different algorithms (Videomaker T-RackS 3 Deluxe review); "designed to be used in mastering applications... as a final tool" (JRR).
- Key params: 9 selectable limiter algorithms (algorithm names not captured in my sources).
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: "easily one of the most [used for loudness]" (HomeRecording review, truncated).
- Starting points: Audio Geek Zine workflow: "The Clipper and Brickwall Limiter work together to get things loud. I find setting these up first, then jumping back to the corrective EQ to be [effective]."
- Sources: https://www.videomaker.com/article/c5/14671-ik-multimedia-t-racks-3-deluxe-review ; https://www.jrrshop.com/ik-multimedia-brickwall-limiter.html ; http://audiogeekzine.com/2012/02/review-ik-multimedia-t-racks-deluxe ; https://homerecording.com/bbs/threads/obi-t-racks-3-deluxe-review.285725

## One
- Models: IK original all-in-one mastering processor ("all-in-one mastering solution designed to give your mixes a professional, polished sound" — Sweetwater).
- Key params: NOT FOUND in fetched sources.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: MusicTech: "Far from being a gimmick, ONE has come to be well regarded as a powerful mastering tool used by novices and pros alike." proaudio.tech singles it out as "particularly effective standalone".
- Starting points: NOT FOUND.
- Sources: https://musictech.com/reviews/plug-ins/ik-multimedia-t-racks-6-review (snippet) ; https://www.sweetwater.com/store/detail/TRCSOne--ik-multimedia-t-racks-one-mastering-processor-plug-in ; https://www.proaudio.tech/reviews/ik-multimedia-t-racks-6

## Master Match X
- Models: IK original "next generation of intelligent mastering" — reference-matching mastering plug-in (heavily revamped Master Match).
- Key params / how it works: pick a genre from the Reference List (per-genre presets for "accurate EQ-matching results tailored to your music style") or load up to three custom reference tracks (stored inside the plug-in); Learn Track button — "play the loudest part of your track for better results" — then MATCH. EQ Match intensity adjustable 0–200%; EQ Balance = customizable tilt EQ post-matching (plus user EQ on the reference curve); multi-band compressor between EQ matching and final limiter with three styles: Gentle, Balanced, Hard; final stage is a "customized Stealth Limiter" with level control; Stereo Enhance widens/narrows; Mono Maker narrows stereo content below a set frequency "to tighten the low end" (relevant for 808s). Real-time spectrum analyzer + reference curve display.
- Latency: NOT DOCUMENTED. CPU: NOT FOUND.
- Character: SOS: "Master Match X is a doddle to use", works like Ozone's Assistant View — matches tonal balance and dynamics; "can be pushed into a disastrous master if abused". proaudio.tech: spectral matching to reference or genre list, selectable time range, gain-correction curve display, compressor (3 types), downstream limiter with input level. rekkerd: "depending on the sources of audio being fed into it, results can vary"; best for "rough masters or demo tracks"; "further processing and expertise is always required".
- Starting points: SOS workflow — learn on the loudest section, match, then fine-tune EQ Match amount; use genre references as starting curve. Lite version included free in T-RackS 6 INTRO.
- Sources: https://www.ikmultimedia.com/products/trmastermatchx/ ; https://www.soundonsound.com/reviews/ik-multimedia-t-racks-6 ; https://www.proaudio.tech/reviews/ik-multimedia-t-racks-6 ; https://rekkerd.org/review-t-racks-6-max-by-ik-multimedia ; https://ikmultimedia.com/en-us/blogs/news/ik-releases-t-racks-6

# T-RackS 6 general facts
- Release date: September 5, 2024 (IK announcement; MusicRadar same day; Gearspace release thread Sep 5, 2024).
- Scale: 60 processors at launch (now 63 after Triad Chorus Dec 2024 and Prism Reverb Jul 31, 2025). Tiers: INTRO free (3 plug-ins: Classic Comp, Classic EQ, Master Match X lite; all modules 14-day trial, no white noise), T-RackS 6 $/€99.99 (19 plug-ins), PRO $/€199.99 (40), MAX $/€299.99 (60) — SOS lists VAT-inclusive €119.99/€239.99/€359.99. All tiers include T-RackS plug-in + Mastering Console.
- The 8 launch modules: Master Match X, Channel Strip X (EQ, de-esser, dynamics, transient shaper), Bass ONE (low-end multi-algorithm), Lo-Fi Punch, Dual Spring, Delay Lab, Pusher (4-band saturation, 5 types per band; renamed Quad Saturator in v6.1.2), Filter Fusion (5 filter types incl. Moog transistor-ladder model, step sequencer, modulation joystick). Later additions: Triad Chorus (Dec 3, 2024), Prism Reverb (Jul 31, 2025, $/€79.99 intro, free for MAX owners).
- What's new vs T-RackS 5: redesigned resizable GUI (each plug-in resizable in the DAW "even to tiny sizes"); single-window T-RackS 6 plug-in hosting full chains in one DAW slot with drag-and-drop serial/parallel routing and A/B/C/D banks (up to 16 modules per chain); standalone Mastering Console with per-song chains, master bus allowing up to 4 additional global processors, and I/O metering per module for gain staging; Modules Manager (show/hide modules across DAW/plug-in/console); floating Preset Browser with tags and smart search; new metering (EBU R128 / ATSC A/85 / OP-59 / TR-B32 loudness, true-peak PPM, dynamic range, RMS, sonogram, filter-based RTA); side-chain inputs added to ALL T-RackS compressors (external sidechain activation button in header — SOS: "could perhaps be better documented in the PDF manual"). No backwards compatibility with T-RackS 5 (older versions must stay installed — rekkerd). Host limitation: "only provides sixteen automation slots for the DAW to recognise" (rekkerd).
- Latency/PDC: No official per-plugin latency figures published by IK in any source I found — per-plugin latency: NOT DOCUMENTED everywhere except user reports. User evidence that some modules DO report latency to the DAW: (1) Image-Line FL Studio forum thread "PDC Bug w/ IK Multimedia T-Racks" (Nov 2015): "The plugs report their latency and the tracks are compensated to the same amount, but there is phasing when processing in parallel." (2) Reddit r/mixingmastering (2025): "Some of their plugins use higher than average CPU and have more PDC latency than competitor products (their tape plugins are the biggest example...)" (3) Gearspace T-RackS 6 thread (Oct 2024, user on i7-4770K): "I found the CPU requirements and latency ..." (snippet truncated — thread exists). (4) Gearspace "performance vs. latency - RTFM!" thread: user claims "all of the IK plugs run best at 96k, more CPU efficient with less latency" (individual claim, not IK-verified). NailTheMix (Oct 2025): "When you start stacking complex plugins on individual tracks or in parallel, you risk introducing latency and phase problems that your DAW's [PDC can't fully handle]." Practical FL Studio guidance: don't run T-RackS (esp. tape) plugins in parallel paths without checking phase; use FL's PDC and be wary of parallel routing.
- CPU: rekkerd (T-RackS 6 MAX review): "CPU usage is moderate-to-high depending on the amount of modules being used." IK tape emulations have a CPU-heavy reputation: Gearspace user (Sep 2024): "It's often said the IK Tape emulations are CPU heavy. I wonder if v6 addressed this or...?" (unanswered in snippet); SOS tape review: modeling "eats up a fair amount of CPU overhead", one instance "takes a fair chunk out of one of my Mac's processing threads". Gearspace wishlist (Mar 2025) asking IK to "Reduce CPU on Classic Clipper, 81, Space Delay, Tape Echo, Tapes, Quad Saturator". Light modules documented: CSR reverbs ("negligible load", SOS). IK system requirements: 64-bit, macOS 10.15+ / Win 10+, i5 or equivalent, 8 GB RAM, ~9 GB disk, OpenGL 2 — producerspot lists 4 GB RAM min (8 GB recommended). On a 4-core/8-thread Ryzen 7 3700U: expect tape machines and the flagged list to be the heavy items; CSR/Opto/Black 76/White 2A light.
- Reception: MusicRadar: "a respectable update with eight new plugins, a new standalone Mastering Console and sidechaining capabilities". SOS (Dec 2024, John Walden): "All tiers are good value for money... Some excellent new additions, notably Master Match X, Bass ONE [and Filter Fusion]"; cons: "Lacks pitch-correction and creative modulation effects". rekkerd: "one of the most complete audio processing bundles on the market". proaudio.tech: "the pro sector have absolutely underestimated IK Multimedia's products". MusicTech title: "an excellent mastering solution".
- Sources: https://ikmultimedia.com/en-us/blogs/news/ik-releases-t-racks-6 ; https://www.musicradar.com/news/ik-multimedia-tracks-6 ; https://www.soundonsound.com/reviews/ik-multimedia-t-racks-6 ; https://rekkerd.org/review-t-racks-6-max-by-ik-multimedia ; https://www.proaudio.tech/reviews/ik-multimedia-t-racks-6 ; https://forum.image-line.com/viewtopic.php?t=150382 ; https://www.reddit.com/r/mixingmastering/comments/1n31rgk/thoughts_on_ik_medias_tracks_6 ; https://gearspace.com/threads/ik-multimedia-releases-t-racks-6.1434413/page-4 ; https://gearspace.com/threads/ik-multimedia-releases-t-racks-6.1434413/page-23 ; https://gearspace.com/threads/ik-multimedia-t-racks-cs-performance-vs-latency-rtfm.955811 ; https://www.nailthemix.com/ik-multimedia-t-racks-6 ; https://www.producerspot.com/t-racks-6-better-mixing-mastering-plugins/ ; https://ikmultimedia.com/en-us/blogs/news/ik-releases-t-racks-6-prism-reverb ; https://gearspace.com/threads/ik-multimedia-releases-t-racks-6.1434413

# Unverified / NOT FOUND list
- Per-plugin latency/PDC figures: NOT DOCUMENTED by IK anywhere I could access (T-RackS 6 Module Processors Manual exists on Scribd but Scribd blocked fetching). Only qualitative user reports exist (see general facts).
- Comprexxor: exact attack/release ms ranges for the plugin, the exact Hz values of detector HP/BP filters, and explicit "British mode"/"Nuke" mode names in IK's plugin — NOT FOUND (British Mode and Dist 2/3 are documented for the hardware EL8X Distressor, not confirmed in IK's plug-in copy; MusicRadar and Lord Reverb do not name them for the plugin; IK page confirms 8 curves, 2nd/3rd-order harmonics, opto mode, HP+BP sidechain filters).
- VC 670, Dyna-Mu, Quad Compressor, Quad Limiter: parameter details, CPU, latency — NOT FOUND.
- EQ-73, EQ-81: IK parameter lists (frequency points, Q) — NOT FOUND (only identity as 1073/1081 emulations and third-party comparisons).
- EQ-PA/PB/PG: IK parameter details and starting settings — NOT FOUND.
- British Channel / White Channel: IK parameter itemization — NOT FOUND.
- Lurssen Mastering EQ and Master EQ-432: modeled hardware identity and parameters — NOT FOUND (full pages not fetched/blocked).
- Saturator X: complete list of all 10 mode names — NOT FOUND (four families confirmed: tape, tube [incl. Push Pull, Class A], transformer, transistor).
- Classic Clipper: parameter ranges — NOT FOUND.
- Tape machines: any latency figures — NOT DOCUMENTED.
- Sunset Sound / Fame / Farm Stone Room: numeric control ranges (decay ms, pre-delay ms) and CPU data — NOT FOUND.
- Space Delay / Tape Echo / Delay Lab / Triad Chorus / Leslie: parameter lists, latency, CPU — NOT FOUND (identity confirmations only: RE-201, Echoplex EP-3).
- Stealth Limiter / Brickwall Limiter / One: full control lists — NOT FOUND from fetched pages.
- Sound On Sound review of the ORIGINAL Sunset Sound Studio Reverb: could not locate a direct SOS review URL for v1 (SOS reviewed Reverb II; v1-era quotes appear inside it).
- Gearspace and Scribd pages return HTTP 403 to fetching; several Gearspace threads (T-RackS 6 CPU/latency thread, Saturator X thread) could only be used via search snippets.
