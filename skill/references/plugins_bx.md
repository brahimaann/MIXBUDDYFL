# Plugin Alliance / Brainworx (bx_) reference

Verified facts per plugin: what it models, key controls, latency, CPU,
character, starting points, sources. Researched Dec 2026 for FL Studio 2025 on
Brahima's laptop (Ryzen 7 3700U, 12 GB RAM). "NOT DOCUMENTED" / "NOT FOUND"
means no source gave it: do not invent a number to fill the gap.

## Quick picks for Brahima (from the facts below)

- **Console strip for hip-hop/R&B vocals:** bx_console SSL 9000 J (PA calls it
  SSL's "most celebrated console for HIP-HOP"; clean, modern; Brauer presets
  included). SSL 4000 E for grit on drums. Focusrite SC has a built-in
  de-esser (one-stop vocal strip).
- **CPU with consoles:** measured ~4% of a core per bx_console instance vs ~1%
  for Waves SSL E-Channel (Review Revival). bx_console N: "30 tracks and Pro
  Tools didn't even budge". AMEK 200 is marketed as lighter than separate
  tools. On this laptop: one strip on buses, not on every track.
- **Vocal opto after a FET:** bx_opto, Peak Reduction for 1-2 dB GR, Speed
  moderate/slow (PA vocal-chain blog).
- **Bus comp with weight:** bx_townhouse (ratios 2/4/10, attack
  0.1-30 ms, Auto release, Mix). Sourced starts: drums 4:1, 10 ms, 0.3-0.6 s,
  SC-HPF ~80 Hz; mix bus 30 ms, Auto, 1-2 dB GR (2-3 dB per a Gearspace user).
- **Harsh highs:** bx_refinement (Damping, Mix, Soft/Hard/Wide, M/S). It
  targets one area; soothe2 works over the whole spectrum. No CPU comparison
  exists: measure both in FL.
- **808 / low end:** bx_subsynth (dbx 120XP-style, 3 bands up to 80 Hz, Tight
  Punch, Edge) for weight; bx_subfilter (PA: for 808s "muddying your mix")
  for cleanup; bx_boom on the kick (32/48/64 Hz).
- **Cheap space:** bx_rooMS ("extremely low CPU drain", fine as insert).
- **Mastering:** bx_limiter on stems (latency 2 ms or less); bx_limiter True
  Peak with Output Dim -1 dB TP for streaming; bx_clipper FET (smooth) or
  Diode (edgy) before or after the limiter; bx_digital V3 Mono Maker (manual
  suggests below ~200 Hz if correlation is poor).


---

## bx_console SSL 4000 E
- Models: Solid State Logic 4000 E Series, "Classic 72 channel E Series desk", component-level, officially approved by SSL. Full channel strip: preamp, filters, compressor, expander/gate, 4-band parametric EQ. (PA product page)
- Key params: Dynamics switchable between E and G modes; EQ switchable "brown knob" (gentler, more musical filter slope) vs "black knob" (more surgical); continuously variable THD + Virtual Gain (saturation / analog noise, independently or globally). Review Revival (detailed review): filters HP 16 Hz–350 Hz (x3 up to 1050 Hz) / LP 3 kHz–22 kHz (/3 down to 1 kHz); comp with ratio/threshold/release/mix, program-dependent attack + Fast, LINK, secondary release (REL2), sidechain HPF; gate/expander 40 dB range, release 1 ms–4 s, threshold −30 to +10 dB, Hysteresis; EQ ±15 dB, low/high bands switchable to bell; E = constant Q. SOS news: modern additions dry/wet, REL2, sidechain HPF, variable THD, alternate gate threshold ranges, HYST, Virtual Gain.
- Latency: NOT DOCUMENTED (not on PA page, SOS news, or review).
- CPU: PA claims (via SOS news): "an extremely low CPU load". Independent measurement (Review Revival, i7-7700HQ, Studio One): "Waves SSL E-Channel never consumes more than 1% of a CPU core... bx Consoles are a little hungrier, requiring 4%"; author: "Brainworx/Plugin Alliance tout their bx Consoles as being very light on CPU, but I don't quite agree"; still estimates a dozen or more simultaneous instances fine on an average 2014+ PC. Gearspace thread notes "they are heavy on CPU (96 kHz)" compared to lighter alternatives. On a 3700U expect noticeable but not fatal load; avoid 96 kHz sessions.
- Character: Forward/aggressive classic SSL E "aggressive, crunchy, gritty" family sound; more aggressive than G.
- Starting points (rap/R&B vocals, drums, bus): Review Revival: put an instance on each track and use the Random Channel function (TMT spread), or set channel mode "Digital" for identical L/R. Use mix knob for parallel compression; Hysteresis on quiet tracks/cymbal fades; Fast attack to tame spikes. "Totally dig the 'E' on drums and rock guitars"; E in "Black" knob mode also suits vocals. Production Expert demo used Random Channel All across a mix. PA page lists CLA/Maserati/Marroquin as E-series hardware users.
- Sources: https://www.plugin-alliance.com/en/products/bx_console-ssl-4000-e.html ; https://www.soundonsound.com/news/brainworx-release-bxconsole-e-channel-strip ; https://www.reviewrevival.ca/reviews/bx-console-e-g-review ; https://www.production-expert.com/home-page/2018/08/09/brainworx-bxconsole-ssl-4000-e-hear-how-it-sounds-across-a-mix-running-hot-and-flat ; https://gearspace.com/threads/brainworx-bx_console-e-now.1166197/page-11

## bx_console SSL 4000 G
- Models: SSL 4000 G channel strip, component-level ("precisely recreates the signal path, workflow and sound of the original Solid State Logic channel strip"). Modules: preamp, filters, compression, expander/gate, 4-band parametric EQ; dynamics switchable between E and G modes. (PA product page)
- Key params: EQ "pink knob" (punchy lows, edgier mids) vs "orange knob" (smoother midrange, Pultec-style bottom end); continuously variable THD + Virtual Gain; Mix knob. Review Revival: G EQ ±20 dB, Pink config shelving-only with X3 and /3 range switches; G uses proportional (variable) Q vs E's constant Q.
- Latency: NOT DOCUMENTED.
- CPU: Same family as E (see above; ~4% of a core per instance on i7-7700HQ per Review Revival; PA markets it as light).
- Character: "a little bit more 'grit' and edge than SSL's E series, as well as a slightly tighter and more precise EQ" (PA page). Slightly less forward, more "musical" than E (Review Revival).
- Starting points: Review Revival: "G works nicely on acoustic instruments and most vocal tracks"; instance-per-track + Random Channel; mix knob for parallel comp. TMT channels: 72 per plugin.
- Sources: https://www.plugin-alliance.com/en/products/bx_console-ssl-4000-g.html ; https://www.reviewrevival.ca/reviews/bx-console-e-g-review

## bx_console SSL 9000 J
- Models: SSL 9000 J (SuperAnalogue, 1995), officially licensed, "Built using the original schematics and developed in close collaboration with the SSL team". PA tagline: "SSL's most celebrated console for HIP-HOP". (PA product page + PA blog history)
- Key params: 72 TMT channels; "9000 series-only dynamics features such as 'peak detect' and expander/gate 'hold'"; compressor Mix parameter (parallel comp); switchable EQ modes between E and G-style filters; continuously variable THD + Virtual Gain. Blog: original console bandwidth limited to 10 Hz–80 kHz, capacitor-free SuperAnalogue path; plugin has Michael Brauer presets included.
- Latency: NOT DOCUMENTED.
- CPU: No figures; changelog notes past "CPU spikes on Mac OS" fixes and "improved performance". Assume same TMT-console class as E/G (see TMT section).
- Character: "The big, deep and clear sound of the Solid State Logic 9000 series"; "SSL's biggest-sounding console" — extended bottom end, cleaner/open top end, more distortion-free headroom; "SSL at its cleanest, most modern"; E/G = aggressive/gritty, J = "bigger, smoother and more impressively 'hi-fi'".
- Starting points: This is the PA-recommended console for hip-hop/R&B (blog: "a 'must-have' tool for the world's top hip hop and R&B producers"; users include Kanye West, Usher, Black Eyed Peas credits; favored by Tony Maserati, Ken "Duro" Ifil). Start with Brauer's included presets; use THD sparingly since the desk is clean/modern by design. No published numeric settings found.
- Sources: https://www.plugin-alliance.com/en/products/bx_console-ssl-9000-j.html ; https://www.plugin-alliance.com/blogs/news/the-history-of-the-ssl-9000-j

## bx_console AMEK 9099
- Models: Rupert Neve-designed Amek 9098i Master Console ("one of the highest achievements in analog console design", slogan "Artistry in Analogue"); modeled after Dirk Ulrich's own favorite Amek strips. Billed as "Brainworx's most extensive TMT Console Emulation". (PA product page)
- Key params: fully variable expander, gate, compressor and limiter with "extremely flexible sidechain capabilities"; 4-band EQ with wide musical curves, shelving bands offer "Sheen" and "Glow" modes, parametric bands have Notch mode; wide-ranging HP/LP filters; "Ambience" switch to hear what the compressor is doing; onboard EQ usable as fully parametric dynamics sidechain filter; limiter "Clip" function (soft clipping); expander/gate with its own sidechain filter "reminiscent of the classic Drawmer gates" + Gate Key Listen; first bx_console with onboard Mono Maker, Stereo Width, Auto Listen.
- Latency: NOT DOCUMENTED. Virtual Gain/THD: NOT FOUND on page.
- CPU: No figures; changelog notes "fixed CPU spikes on Mac OS" (v1.3.1) and "improved performance" (v1.4.0).
- Character: "The pinnacle of analog consoles" — Rupert Neve-style wide, musical, silky; precision without sounding "bad".
- Starting points: PA page gives no numbers. Its gate (Drawmer-style with key listen) is a natural for cleaning drum room/808 tails; Sheen/Glow shelves suit R&B vocal air. No genre-specific published settings found.
- Sources: https://www.plugin-alliance.com/en/products/bx_console-amek-9099.html

## bx_console AMEK 200
- Models: Not a single console — combines "the AMEK EQ 200, AMEK Mastering Compressor, and the gate/expander of the bx_console AMEK 9099"; 9098i (Neve-designed) heritage; "A blend between 80s mastering-grade transparency and 'analog vibe'". (PA product page)
- Key params: 72 TMT channels; 5-band fully-parametric EQ based on AMEK EQ 200 + four optional shelving filters; compressor from the AMEK Mastering Compressor ("responding in a natural logarithmic way to audio, just like the human ear"); limiter with VCA clipper; HP/LP filter module; multiple filter/EQ routing options; Mono Maker; Stereo Width; input/output gain, phase invert, pan; GR meters.
- Latency: NOT DOCUMENTED. Virtual Gain/THD: NOT FOUND on page.
- CPU: PA explicitly markets efficiency: an all-in-one strip "consuming less CPU power than using individual instances of its included tools". (No numbers.)
- Character: "A transparent, precise TMT channel strip for mixing and mastering"; "unwavering clarity" — cleaner/more neutral than the SSL models.
- Starting points: PA demo video applies it to a hip-hop mix (YouTube "bx_console AMEK 200... hip-hop mix, D&B mix, Moombahton beat"). Manual (PA): "allows you to mix and master your music with transparency, precision, and detail." Use as a low-CPU do-everything strip on vocals/buses when the SSL desks are too colored; VCA-clipper limiter for taming 808 peaks. No published numeric settings found.
- Sources: https://www.plugin-alliance.com/en/products/bx_console-amek-200.html ; https://files.plugin-alliance.com/products/bx_console_amek_200/bx_console_amek_200_manual.pdf (search snippet) ; https://www.youtube.com/watch?v=1OrhwcszLXM (search snippet)

## bx_console Focusrite SC
- Models: Focusrite Studio Console (Rupert Neve design commissioned by George Martin; only 10 ever built, 9 still exist). Emulates ISA110 EQ module (transformer-coupled mic pre + 4-band EQ + HP/LP filters) and ISA130 dynamics module (Comp/Limiter, De-Esser, Expander/Gate). "Officially sanctioned by Focusrite." (PA product page)
- Key params: 72 TMT channels + Randomize function for channel number; continuously variable THD and Virtual Gain (each per channel); Mix knob; several "mods" added to EQ and dynamics vs original hardware; ISA130 includes a de-esser (unique among bx_consoles).
- Latency: NOT DOCUMENTED.
- CPU: No figures; changelog "fixed CPU spikes on Mac OS" (v1.5.1), "improved performance" (v1.6.0).
- Character: "dynamic punch and equalization that is both clinically precise and extremely pleasing" — Neve-voiced but more clinical than the AMEK; Gearspace users: "Filters are so smooth and huge sounding."
- Starting points: PA page lists bundled presets; no numeric settings published. The onboard de-esser makes it a strong one-stop rap/R&B vocal strip. Gearspace thread compares it favorably to the SSL E for smoothness.
- Sources: https://www.plugin-alliance.com/en/products/bx_console-focusrite-sc.html ; https://gearspace.com/threads/brainworx-focusrite-sc-channel-strip.1271334/page-2 (snippet)

## bx_console N
- Models: PA page never names the hardware ("a rare 72-channel analog desk"). Independent reviews identify it as the Neve VXS console: SonicScoop "bx_console N offers the unmistakable smooth warmth found in the revered Neve VXS desk"; Everything Recording: "based on the Neve VXS Console that resides in Brainworx's studio" (previously at Skywalker Ranch), "bridging the gap between the older 80 series Neves and the newer 88RS"; Tape Op: "a digital model of 72 different channels of a Neve VXS analog console". It is FREE with any PA account.
- Key params: 72 TMT channels; Compressor/Limiter, Expander/Gate, 4-band EQ, wide-ranging HP/LP filters; gate with "continuously variable Hysteresis control that prevents on-off chattering"; compressor with program-dependent release + full sidechain; EQ "clean and natural tone shaping—even at extreme boost or cut"; THD + Virtual Gain per channel; compressor Mix (parallel), secondary release threshold (anti-pumping), sidechain HPF for bass-heavy sources, one-click EQ reorder pre/post comp, M/S solo tools. Everything Recording: comp ratio up to 97.4:1, attack 1 ms (0.1 ms pulled), sidechain HPF to 2 kHz, gate with key input and INV.
- Latency: NOT DOCUMENTED.
- CPU: Everything Recording: "I placed it across 30 tracks and Pro Tools didn't even budge" (vs another strip that "kills my CPU with just 5 instances"). XLR8R review of the collection also exists. Good choice for the weak laptop.
- Character: "depth, warmth, and character"; "the deep, wide, and punchy sound of a true multi-channel analog console"; "The low end of this plugin is unlike any other digital EQ I've used... visceral bass" (Everything Recording).
- Starting points: Everything Recording: use V Gain + gate trick so a little noise passes during audio (analog depth); for drum/bass balance "with a little filtering and adding the right frequency of lows in each track, your low end has never sounded better"; "hasn't left my drum buss since getting it"; read the 17-page manual first.
- Sources: https://www.plugin-alliance.com/en/products/bx_console-n.html ; https://everythingrecording.com/review-plugin-alliance-bx_console ; https://sonicscoop.com/new-gear-review-bx_console-collection-brainworx (snippet) ; https://tapeop.com/reviews/gear/112/bx_console-10-plug-in (snippet)

## bx_townhouse Buss Compressor
- Models: A one-off buss compressor hand-built in 1978 at London's Townhouse Studios from classic SSL console components ("created using classic console components supplied by SSL"), based on SSL schematics; predates SSL's standalone buss compressor by ~a decade; captures the EARLY SSL buss comp sound, not G Series. Users of the hardware: Queen, Sting, Muse, Oasis, Coldplay, Phil Collins. (PA product page; Production Expert: built for Studio 1 which had a Helios desk, "similar but not the same as an SSL bus compressor".)
- Key params (PA manual): Ratio 2:1, 4:1, 10:1; Attack 0.1/0.3/1/3/10/30 ms; Release 0.1/0.3 ms... 0.6 s, 1.2 s and Auto (program-dependent); Threshold; Makeup; internal sidechain HPF (deactivated at minimum); Mix 0–100% (0% = dry only, 100% = compressed only, parallel compression); V-Gain; Auto Fade 1–60 s.
- Latency: NOT DOCUMENTED.
- CPU: NOT DOCUMENTED. Note: the PA page does NOT claim TMT for townhouse — TMT is not mentioned on the product page (TMT is a bx_console-line feature). 
- Character: "just a touch more vibe and mojo than a standard British console buss compressor"; "instant attitude, and a wonderfully colorful squeeze". Reddit (vs SSL Native Bus Comp): "the Townhouse has more oomph on the low end and will also get considerably crunchier"; Gearspace: "The Townhouse is old school fat and heavy, the SSL is pristine and clean" (classic slow attack/fast release settings).
- Starting points: midi-audio-expert.com quick-start presets: drums "4:1, 10 ms attack, 0.3–0.6 s release, SC-HPF ~80 Hz → smack"; "Mix Buss (clean glue): Attack 30 ms, Release Auto, Threshold for 1–2 dB" GR. Gearspace user standard (master 2-buss): "2 or 4:1, max attack (30 ms), auto release, 2–3 dB compression". Vs T-RackS Bus Compressor: NOT FOUND (no direct comparison located).
- Sources: https://www.plugin-alliance.com/en/products/bx_townhouse-buss-compressor.html ; https://files.plugin-alliance.com/products/bx_townhouse_buss_compressor/bx_townhouse_buss_compressor_manual_en.pdf ; https://www.production-expert.com/production-expert-1/2018/8/23/studio-one-bxtownhouse-bus-compressor-and-bxmasterdesk-in-use-on-busses-free-tutorial ; https://midi-audio-expert.com/brainworx-bx_townhouse-buss-compressor-quick-start-presets-audio-demos (snippet) ; https://www.reddit.com/r/mixingmastering/comments/12el13g/brainworx_townhouse_vs_ssl_native_bus_compressor_2 (snippet) ; https://gearspace.com/threads/ssl-bus-comp-v2-vs-pa-bx-townhouse.1353341 (snippet)

## bx_refinement (V3)
- What: "a powerful and versatile dynamic EQ" — dynamic harshness damping, developed with Grammy member Gebre Waddell "to quickly and easily tame harshness"; "take all the harshness out of those key problem frequencies"; can be used as a de-esser. PA FREE (free with any PA account). (PA product page)
- Key params: Damping control; 40 presets; Mid-, side- or stereo processing (M+S); Mix control (parallel smoothing); tube-style saturation; dynamic modulation with external sidechain; enhanced LFO (free, tempo-synced, random); peak-based de-harshing; Soft/Hard/Wide filter characters; V3 adds Presence Modulation, Ext. DYN Modulation Source, DYN+LFO, Modulation Amount, Random Modulation, Wide Mode, Side-Only processing, Mono Maker, Stereo Width, scalable UI. Numeric ranges NOT DOCUMENTED on page.
- Latency: NOT DOCUMENTED. CPU: no figures; only "Code built from scratch for optimal performance and stability".
- Character: smooths/harshness-damps with optional tube warmth; "gets the best out of your guitars, vocals, drums"; good for "busy mixes", live recordings, proximity-effect fixes.
- vs soothe2: Gearspace (soothe2 thread): "bx_refinement is static and works on one specific frequency while Soothe works dynamically over the whole spectrum (Soothe2 at least)" — i.e., refinement = simpler, fewer bands; soothe2 = full-spectrum dynamic. vi-control: "big difference between soothe2 and bx_refinement... I usually use Soothe2 to remove lower deeper resonances". CPU comparison vs soothe2: NOT FOUND (no measured comparison seen; only a Reddit thread asking for "less CPU-intensive Soothe2 alternative" where bx_refinement was mentioned as an alternative).
- Starting points: PA page recommends it for vocals/guitars/drums and as de-esser with "a few tweaks"; no numeric settings published. Use on rap vocals 2–6 kHz harshness before the limiter, M+S mode to de-harsh the center.
- Sources: https://www.plugin-alliance.com/en/products/bx_refinement.html ; https://gearspace.com/threads/oeksound-soothe2.1294970/page-18 (snippet) ; https://vi-control.net/community/threads/do-we-need-soothe-2.117834/page-2 (snippet) ; https://www.reddit.com/r/edmproduction/comments/k6b2m2/any_alternatives_to_soothe (snippet)

## bx_opto
- Models: No single hardware — "blends the most desirable characteristics and aberrations of the legendary light-sensitive circuits"; "the colors, character and tones of various optical compressors... into a single user-friendly interface" (Brainworx amalgam; PA page does NOT say LA-2A).
- Key params: Peak Reduction knob; Speed control (modifies release time — "a feature many optical compressers lack"); sidechain section with four filter types; Mix control for parallel compression; gain reduction meter; output gain. "Simulates the behavior of photo-cells altering attack and release times based on accumulated heat" — short attack/release on transients (snare), long on sustained (bass lines).
- Latency: NOT DOCUMENTED. CPU: no figures.
- Character: "Warm, open and dynamic tone"; "gooey optical vibe"; slower attack "preserves detail and intelligibility while gluing a mix".
- Starting points (PA vocal-chain blog): on vocals after a FET comp (MC77), "raise Peak Reduction for 1–2 dB of gain reduction; set Speed to a moderate or slow release time to smooth rather than tame peaks". PA page recommends vocals, acoustic guitar, drum buses, mix buses.
- Sources: https://www.plugin-alliance.com/en/products/bx_opto.html ; https://www.plugin-alliance.com/blogs/news/how-to-make-a-vocal-chain-mixing-vocals-101

## bx_opto Pedal
- What: "slimmed-down version of the bx_opto" with guitar-pedal feel; "Contains all the punch of bx_opto" (same optical compression circuit).
- Key params: Density (sidechain input/makeup + gain/color); Speed knob "controls the modeled physical constant of the Light Dependent Resistor, creating unique transient response" (no separate envelope circuit — directly manipulates the LDR constant, "impossible to replicate with a 'real-world' optical compressor"); Output trim; power button.
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: "tone-laden compression... teeming with character"; program-dependent optical feel; doubles as a gain pedal.
- Starting points: none published beyond dialing Density/Level Trim for extra gain/color. Good cheap vocal glue alternative.
- Sources: https://www.plugin-alliance.com/products/bx_opto_pedal (fetched via /products/ URL; page title "bx_opto Pedal")

## bx_XL V2 / bx_XL V3 (3-band M/S mastering limiter)
- What: bx_XL is "a low latency M/S mastering limiter" (B&H product listing; gearshoot; rekkerd/KVR launch items all repeat "low latency M/S mastering limiter... help you get your mixes loud while keeping them clear (undistorted)"). V2 was "the first mid/side mastering limiter to allow individual auditioning of mid/side signals with phase correction using Phase-X crossover filters" (rekkerd). V3 (current, Jun 2024) adds "a three-band 'psychoacoustic' loudness maximizer and a variety of detailed mastering meters" (rekkerd).
- Key params (V3 PA page): splits the mid channel into two bands via Crossover Frequency slider — "control over three individual channels: mid-low, mid-high, and side"; four limiting stages (3 bands + final true peak limiter); XL knobs "add warmth... by introducing third and fifth-order harmonics" with anti-aliasing filtering; Mono Maker; sidechain circuit; True Peak/RMS/GR/LUFS/correlation meters. Numeric ranges NOT DOCUMENTED. Crosstalk parameter: NOT FOUND.
- Latency: "low latency" claimed in marketing (B&H, gearshoot, KVR); exact ms figure NOT DOCUMENTED.
- CPU: NOT DOCUMENTED.
- Character: loud, clear masters; XL saturation enhances perceived loudness "without significantly increasing output level".
- Starting points / workflow: PA page: separate the kick drum and "apply different limiting from the rest of your mid signal" — "an essential technique for mixes that need a strong bottom end" in "dance, rap, techno, and rock". PA vocal blog: Master XL knob "around 25–50%" for vocal thickness; side channel on a vocal buss for doubles/harmonies. Reddit user: "I've even used the HF limiter on relative setting as a Deesser to great success."
- Sources: https://www.plugin-alliance.com/en/products/bx_xl-v3.html ; https://www.bhphotovideo.com/c/product/1038151-REG/brainworx_bxxl_v2_bx_xl_v2_download.html (snippet) ; https://rekkerd.org/brainworx-releases-bx_xl-v3-mid-side-mastering-limiter-plugin (snippet) ; https://www.kvraudio.com/news/brainworx_releases_bx_xl_m_s_mastering_limiter_public_beta_15184 (snippet) ; https://www.plugin-alliance.com/blogs/news/how-to-make-a-vocal-chain-mixing-vocals-101 ; https://www.reddit.com/r/AudioProductionDeals/comments/1kimwgp/brainworx_bx_xl_v3_ms_mastering_limiter_2999 (snippet)

## bx_limiter True Peak
- What: True Peak limiter, "completely new design" (2021) to hit loudness targets without intersample peaks; "Two years in development, tested and approved by mastering professionals".
- Key params: "Selective Oversampling" (SOS) — oversampling only where it improves the signal; "Advanced Look-Ahead" design; Modern and Classic limiting styles; XL saturation; LP/HP filters; "Foundation" filters (heft/weight/tightness/clarity); Output Dim (e.g., −1 dB TP for streaming); loudness meter (target), correlation meter; L/R/M/S solo-in-place monitoring; gain knob that can REDUCE input for gain-staging fixes.
- Latency: Look-ahead exists ("Advanced Look-Ahead design") but the lookahead time in ms/samples is NOT DOCUMENTED on the PA page.
- CPU: no figures (changelog: "fixed CPU spikes on Mac OS" v1.2.1, "Improved performance" v1.3.0).
- Character: "The best sounding True Peak Limiter available"; tight low end and stable stereo imaging at extreme settings vs typical TP limiters.
- Starting points: Output Dim to −1 dB TP for streaming masters; use Foundation + XL for final weight. No numeric settings published.
- Sources: https://www.plugin-alliance.com/products/bx_limiter-true-peak (fetched via /products/ URL)

## bx_limiter (bonus — stems/submixes)
- What: "The perfect limiter for stems and submixes"; PA positions it before a mastering limiter (bx_XL V2 or bx_masterdesk) so they "don't have TOO MUCH limiting to do".
- Key params: Channel Link knob (blend linked/unlinked: at 50% a right-channel peak reduces left by half as much); Mix (dry/wet); Output Dim; 1-Click Fader Link; XL saturation; adjustable release; mono/stereo/multichannel (5.1/7.1).
- Latency: "Low Latency (2ms or less depending on sample rate & system)" — PA feature list and bx_limiter manual ("Low Latency of just 2ms or less (depending on sample rate & system)").
- CPU: "CPU-friendly, highly accurate limiter" (PA).
- Starting points (PA page): threshold for defined peak stopping; gain to 0 dB out; XL for +1 dB perceived; Channel Link Off for one-hot cymbal channel; drive stems in for saturation; overdo + Mix for parallel vintage drum/vocal sounds.
- Sources: https://www.plugin-alliance.com/en/products/bx_limiter.html (fetched /en/products/bx_limiter.html) ; https://files.plugin-alliance.com/products/bx_limiter/bx_limiter_manual.pdf (snippet)

## bx_clipper
- What: Wave-shaping clipper — "truncates the peaks of waveforms above a set threshold level (Ceiling)"; "allows you to create mixes that playback louder without increasing their peak level"; "Unlike a limiter, bx_clipper increases loudness while avoiding squashed pumping effects."
- Key params: Two modes — "FET mode provides a smooth and natural sound, while Diode mode delivers edgy distortion"; Ceiling; Knee; Auto Ceiling (analyzes peaks, auto-sets ceiling); Auto Trim (RMS-matched equal-loudness compare); Wet knob extends beyond 100% for "over-fold distortion" (80s/90s drum-synth character for kicks/snares); Ambience (audition clipped-off material, creative effects); dual-mono and M/S operation (e.g., aggressive Diode on sides, softer FET on center); up to 32x oversampling; peak/waveform meters.
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED (changelog: "fixed CPU spikes on Mac OS" v1.0.0; "Improved performance" v1.1.0).
- Character: spectrum of soft-to-hard clipping; FET smooth/natural, Diode edgy.
- Starting points: PA page: use "before or after your limiter" at the end of the chain; it "bridges the gap between loud and ultra-loud". Tilt filters: NOT FOUND on PA page (not a feature per official page). Multiband: NOT FOUND — only dual-mono/M/S. (A separate PA blog "A Guide to Clipper Plugins: How to Make Your Mix Louder" exists.)
- Sources: https://www.plugin-alliance.com/en/products/bx_clipper.html ; https://www.plugin-alliance.com/blogs/news?page=2 (blog listing snippet)

## bx_digital V3
- What: "The Mother of M/S EQs" — "the first commercially available Mid/Side equalizer plugin"; 11-band stereo EQ with M/S modes for mastering + M/S recording decoder; not modeled on external hardware (Brainworx's own bx1 analog Modus Equalizer heritage per manual).
- Key params: 11 bands/channel, fully parametric LF/LMF/MF/HMF/HF; Dynamic EQ (ex-De-Esser, two speeds + inverse mode, "compress or upwardly expand any frequency from 20 Hz to 22 kHz"); Bass Shift + Presence Shift — "three tones of tilt EQ" each, "Discrete two-steps on/off" (manual), "opposing boosts and cuts in adjacent bands to prevent excess spectral energy buildup" (e.g., lift low-bass punch while clearing muddy upper-bass/low-mids; or reduce bass core and emphasize adjacent frequencies "creating an implied bass"); Mono Maker — "folds frequencies to mono below its selected corner frequency", "Continuous from 20 Hz to 22 kHz" (manual), "use this to tighten up the low end (<200) on a mix"; Gain Scale (global more/less for all bands); notch filtering; LP/HP with slope choices; API-style Proportional Q mode; per-band channel link; Auto-Solo/Auto-Listen; stereo widener; correlation/balance meters.
- Latency: Manual: "bx_digital V3 is an ultra low-latency 11-band stereo EQ" — "ultra low-latency", no exact figure. Zero-latency claim for the "mix" version: NOT FOUND — the PA page describes the mix version as "simplifies operation by excluding mid/side processing and additional meters" (it does NOT advertise zero latency); manual notes "Stereo operations are not available on the Mix version" and only one frequency graph on Mix.
- CPU: no figures (changelog: "fixed CPU spikes on Mac OS", "Improved performance").
- Character: "V3 is not a 'character' EQ" — "ultra-transparent filters that minimize phase shift and frequency masking".
- Starting points: Manual: dial Mono Maker below ~200 Hz on mixes if correlation meter shows <90°; Bass Shift for punchy bass thump; Presence Shift to boost non-sibilant frequencies / compensate de-essing in M by restoring S. PA page targets the full version at subgroups/master bus. (UAD page: "near-zero latency" on Apollo DSP — that is UAD-specific.)
- Sources: https://www.plugin-alliance.com/en/products/bx_digital-v3.html ; https://files.plugin-alliance.com/products/bx_digital_v3/bx_digital_v3_manual.pdf (downloaded, full text searched) ; https://www.uaudio.com/products/brainworx-bx-digital3 (snippet)

## bx_2098 EQ
- Models: "Pristine model of the famous Amek 9098 EQ - with TMT!" — "modeled after the iconic Amek 9098 EQ. The original, Neve-designed hardware" (Rupert Neve-designed Amek 9098).
- Key params: TMT with "up to 20 truly varied instances across your mix" (20 unique channels, not 72); full M/S control (independent Mid/Side EQ, width and punch); dedicated THD parameter ("faithful to the original circuitry"); Mono Maker; slightly different L/R channels for analog stereo feel; 2 switchable UIs.
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: classic British Neve-voiced mastering EQ with real analog THD character.
- Starting points: no numeric settings published. Use THD sparingly for hardware tone; M/S for width on buses. TMT = 20 channels here (per PA), lighter concept than the consoles.
- Sources: https://www.plugin-alliance.com/products/bx_2098-eq (fetched via /products/ URL)

## bx_panEQ
- What: Spatial EQ — "Discrete EQ-ing in the stereo panorama"; EQ bands each have a pan position, so you can EQ one pan position without affecting others.
- Key params: Three parametric bell filters, each with Gain, Frequency, Q, Pan and Focus control (Focus = "how wide the filter's effect will be in the stereo panorama"); API-style Proportional Q; per-band bypass/solo (solo auditions the difference signal); Panoramic Spectral Analyzer (real-time pan/frequency/amplitude, draggable); first Brainworx plugin with resizable UI.
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: surgical stereo-spatial shaping; no hardware model stated.
- Starting points (PA page): tame a boomy hard-panned guitar in a live stereo mix; move a centered lead synth left/right to make room for bass; "stretch" sounds by progressively boosting low-to-high, left-to-right for wider-than-life guitars/keys; mono signals can be opened into stereo channels.
- Sources: https://www.plugin-alliance.com/en/products/bx_paneq.html

## bx_subsynth
- What: Subharmonic generator — "The subharmonic generator that adds weight to recordings"; "creates new frequencies an octave lower than the original material"; "introduces real sub-bass frequencies into your mix" (vs EQ or psychoacoustic tricks).
- Models: PA page says modeled on "the world's most famous analog subharmonic synthesizer" (no explicit dbx 120A confirmation; disclaimer cites "dbx 120XP and Waveform Modeled Synthesis are registered trademarks of Harman International"). UAD page is explicit: "takes its cues from the iconic dbx 120XP Subharmonic Synthesizer" and "takes the dbx 120XP's Waveform Modeling engine one step further by adding a third synthesis band... extends the upper end of the synthesis range from 56 Hz up to 80 Hz."
- Key params: "up to three discrete bands, adding a high bass band for re-synthesis"; Tight Punch ("adds a resonant sub-bass peak for clear, impactful bass while filtering out undesirable low frequencies"); Edge section with Smooth and Harsh modes ("versatile compression and saturation effects", "from super-compact to explosively trashy low-end"); M/S processing (target mid channel only), Mono Maker, Stereo Width; expanded metering (UAD page: Squeeze, Drive, Low/High-Cut filters).
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: "tighter, clearer, bigger, and more resonant bass" than the original unit.
- Starting points: PA page: "fine-tune drum tracks by adjusting subharmonics for distinct, powerful fills"; "separate the kick and bass in your mix"; rescue brittle snares/synths; for thin 808s use Tight Punch + Edge Smooth (no published numbers). PA news (Production Expert): "Brainworx tell us that bass EQ cannot do what bx_subsynth does."
- Sources: https://www.plugin-alliance.com/en/products/bx_subsynth.html ; https://www.uaudio.com/products/brainworx-bx-subsynth ; https://www.production-expert.com/home-page/2017/3/3/plugin-alliance-release-brainworx-bxbasssynth-plugin (snippet)

## bx_subfilter
- What: 4-knob low-end clean-up — "borrows from the 'Filter' section of its larger counterpart, the bx_subsynth"; PA page explicitly mentions 808s: "breathe new life into those 808s that have been muddying your mix."
- Key params: Tight Punch knob (resonant high-pass filter "especially formulated for cutting problem frequencies in bass-heavy tracks"); Resonance selector — three peak settings Low/High/Extreme ("accentuating punch while taming low-end rumble"); Low End control (post-Tight Punch fixed bandpass filter for frequency balance); input/output gain.
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED (light 4-knob utility).
- Character: clean, punch-defining sub filtering.
- Starting points: for muddy 808s/kicks, start with Tight Punch around the mud region, Resonance Low/High, then Low End to rebalance — PA page recommends exactly this workflow (no numbers published).
- Sources: https://www.plugin-alliance.com/en/products/bx_subfilter.html

## bx_boom!
- What: Kick-drum enhancer — "Make your kick drums BIG"; 2 parameters; "tune, attenuate or boost the impact of your kick drum sound at any point... even after the final mix or within a full drum loop."
- Key params: Three center frequencies: LO (32 Hz), MID (48 Hz), HI (64 Hz); mono version for kick tracks, stereo version for drum submix/full mix; built-in M/S matrix for M/S stereo tuning; automatable.
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: focused kick punch at classic kick fundamentals.
- Starting points: mono instance on the kick track (or stereo on drum bus); pick the band matching the kick's fundamental (32/48/64 Hz) and boost/cut. No numbers beyond the three bands.
- Sources: https://www.plugin-alliance.com/en/products/bx_boom.html

## bx_stereomaker
- What: "frequency-optimized M/S upmixing plugin that converts ANY mono signal to stereo, while keeping them 100% mono-compatible" — pseudo-stereo from mono sources. "Creates a virtual S signal with analog style filters using Brainworx legendary M/S stereo algorithms"; can focus the process on specific frequency ranges; can solo the virtual S signal; balance the center position.
- Key params: Stereo-width added to the mono source: 0% to 300%; Hi-Damp knob ("warm sounding stereo expansion without sounding tinny").
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: mono-compatible widening — safe on club systems.
- Starting points: appropriate when a mono source (lead vocal double, synth, sampled instrument) needs width without reverb/modulation destroying the tight center; keep Hi-Damp on for duller/warmer spread. Not for bass-critical mono elements if you want strict mono (though result is mono-compatible by design).
- Sources: https://www.plugin-alliance.com/en/products/bx_stereomaker.html

## bx_control V2
- What: M/S matrix + monitoring tool — "Control listening tool & M/S matrix" with built-in Mono Maker & Stereo Width; Peak/RMS metering (AES 17 and square wave formats).
- Key params: Stereo Width Control from 0% (mono) to 400% ("wider than your speakers"); Mono Maker ("set a threshold frequency below which the stereo signal... becomes mono with no loss of power" — great for managing low end); solo monitoring of M (mono sum), phase-corrected S, L, R — or solo-in-place; L/R flip; "latency-free M/S matrix that's ideal for recording sessions"; fully automatable; mouse-wheel + direct numeric entry.
- Latency: PA page states the M/S matrix is "latency-free" (recording tool). (Plugin latency otherwise: NOT DOCUMENTED.)
- CPU: no figures (changelog: "fixed CPU spikes on Mac OS").
- Character: utility — no sonic color.
- Starting points: master bus low-end control (Mono Maker under ~100–200 Hz + width to taste); M/S solo to check mono compatibility of trap/Afrobeats percussion and 808s.
- Sources: https://www.plugin-alliance.com/products/bx_control-v2 (fetched via /products/ URL)

## bx_shredspread
- What: "M/S stereo width & EQ for guitars & keys" — panning, stereo width, and "tone" of stereo guitar tracks/groups; "automatically avoids phase problems that commonly occur when using M/S technology". If only one channel detects audio, "the M/S processing is bypassed automatically" (clean mono until the wall of sound returns).
- Key params: SHRED/Tone control ("an automated algorithm to balance out EQ settings and levels of stereo signals"); SPREAD/Stereo Width 0% (mono) to 400% ("wider than your speakers!"); Mono-Maker Tool (bass frequencies mono, "huge, tight bottom end"); speaker-slide UI.
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: automatic M/S width + tone balancing; "A must-have for rock and metal producers" but PA also lists keyboard groups, organs, choirs, background vocals.
- Starting points: stereo synth stacks, doubled/stacked rap vocal hooks, BGV buses — spread for width, Mono Maker to keep lows tight. No published numbers.
- Sources: https://www.plugin-alliance.com/en/products/bx_shredspread.html

## bx_rooMS
- What: Reverb — "Authentic spaces with advanced M/S processing and effects"; "simulation of acoustic spaces and mechanical plates"; TrueSpace technology "explodes the number of included reverb algorithms to create a virtually infinite number of room sizes and shapes" (continuous space types with full size range, vs fixed Room/Hall/Church algorithms). NOT primarily marketed as "self-adjusting" — that phrase: NOT FOUND on PA page.
- Key params: Quick Select buttons for five environments; continuously variable Stereo Width (mono → stereo → super-wide); Modulation Frequency and Amount (subtle movement to "outrageous, pitch-shifting reverbs"); Fix Mix parameter (preset surf without changing wet/dry); mid-side parametric filtering, center-image panning; ~200 presets.
- Latency: NOT DOCUMENTED.
- CPU: PA page: "This reverb is easy enough on CPU usage for you to insert (!) it on many stereo signals and busses"; feature list: "Extremely low CPU drain allows many instances to be used on track inserts across a mix."
- Character: realistic rooms/halls/churches/plates with deep M/S shaping.
- Starting points: insert per-track for vocal/drum spaces; use M/S filtering to keep reverb lows clean on vocals; Fix Mix when preset surfing. No genre numbers published.
- Sources: https://www.plugin-alliance.com/en/products/bx_rooMS.html

## bx_delay 2500
- What: "Creative delay with M/S features, Modulation, Ducking & Distortion"; "glitch-free delays... perfect for automated delay time changes"; developed from the ground up (no hardware model stated).
- Key params: delay + onboard distortion, chorus and ducking; M/S processing; Mono Maker ("everything below a specified frequency is perfectly in the center"); transient shaping feature on the delay signal; logically structured interface.
- Latency: NOT DOCUMENTED (it is a delay effect; lookahead/latency not stated). CPU: NOT DOCUMENTED.
- Character: clean creative delay with modulation and tone shaping.
- Starting points: rap vocal throws — ducking keeps delay under the vocal; Mono Maker keeps delay bass centered; chorus+distortion for wild throw effects. No published numbers.
- Sources: https://www.plugin-alliance.com/en/products/bx_delay2500.html

## bx_bluechorus2
- Models: "an exacting plugin emulation of one of the most popular chorus pedals ever made: The Boss CE-2" (late-80s/early-90s Japan-built revision chosen as "the finest example"); "From smooth, subtle chorus to dramatic rotating speaker (Leslie) effects".
- Key params: Mono or Stereo operation; automation and stereo buss processing beyond the original pedal; "all the tone, but not all the noise, of the original". (Rate/Depth values NOT DOCUMENTED on page.)
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: rich, liquid classic blue chorus.
- Starting points: subtle width on keys/vocal doubles; Leslie-style at extreme settings. No published numbers.
- Sources: https://www.plugin-alliance.com/en/products/bx_bluechorus2.html

## bx_saturator V2
- What: "Multi-Band M/S Saturation for Mixing and Mastering" — "M/S & multi-band saturation tool"; "True Split" crossover technology keeps Mid and Side "always perfectly in phase".
- Key params: Four XL frequency bands, each with dedicated gain, drive and XL (mix) controls — "increase the perceived volume of the signals without boosting its actual output level"; Mono Maker (mix lows mono so you can widen without phase issues); "From subtle mix glue to insane crunch"; fatten/distort Mid and Side independently.
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: multiband saturation from subtle warmth to crunch; loudest-perceived-level tricks via XL bands.
- Starting points: PA page: subtle warmth on individual tracks or thicken entire mix bus; bring out vocal/acoustic-guitar/percussion nuances without raising level. No numbers.
- Sources: https://www.plugin-alliance.com/products/bx_saturator-v2 (fetched via /products/ URL)

## bx_enhancer
- What: All-in-one channel tool — "includes an input tuner display, saturator, compressor, equalizer (EQ), clipper, Auto Level feature, input and output gain controls, and various meters" with pre-configured signal path for fast mixing. NOT an SPL hardware model (SPL-style question: NOT FOUND — no SPL connection on the PA page; presence/air via its Colour EQ section).
- Key params: Tuner (reference 300–500 Hz, default 440, incl. 432/415); Sculpt section (Saturator & Clipper); Compressor; Colour (EQ) section; Mono Maker ("sums sounds into mono up to 1,500 Hz"); Stereo Width; Pan; Mix (parallel); Auto Level (output matches input — kills loudness bias); input/output peak/RMS meters; L/R balance meter; phase correlation meter.
- Latency: NOT DOCUMENTED. CPU: NOT DOCUMENTED.
- Character: quick analog-flavored all-in-one enhancement.
- Starting points: fast vocal/808/drum chain: Sculpt for thickness, comp for control, Colour for presence, Mono Maker for tight low end, Auto Level for unbiased A/B. Black Ghost Audio / YouTube tutorials exist (Charles Hoffman). No published numbers.
- Sources: https://www.plugin-alliance.com/en/products/bx_enhancer.html

---

## TMT / general bx facts
- TMT = "Tolerance Modeling Technology", Brainworx patent-registered, US Patent No. 10,725,727. It "simulates channel-to-channel variances in electronic components" — each of 72 channels in a bx_console plugin is a slightly different component-level emulation, "just like a real console", giving depth, width and realism. (All bx_console product pages.)
- Channel counts: 72 TMT channels in every bx_console (SSL 4000 E/G, SSL 9000 J, AMEK 9099, AMEK 200, Focusrite SC, bx_console N); bx_2098 EQ uses 20 unique TMT channels. Review Revival: TMT models "variations across over 150 individual electronic components, giving 72 distinct channels"; variations include "phase, EQ curves and overall sound"; variation "will never be so dramatic that it hoses your mix".
- CPU impact statements (quotes):
  - PA/SOS news (2017): "Brainworx claim that the plug-in has an extremely low CPU load."
  - SonicScoop review of the bx_console collection: "with a very light CPU load, you can easily create custom consoles that work together from channel to channel".
  - Review Revival (measured): "CPU consumption is modest here. Brainworx/Plugin Alliance tout their bx Consoles as being very light on CPU, but I don't quite agree." — ~4% of a core per instance (i7-7700HQ) vs ~1% for Waves SSL E-Channel; a dozen or more instances OK on an average 2014+ PC.
  - Audio News Room: "They're designed to lay across all the channels of your final mix, so they're coded light on CPU."
  - Gearspace user: "they are heavy on CPU (96 kHz)" relative to lighter strips.
  - Everything Recording (bx_console N): "I placed it across 30 tracks and Pro Tools didn't even budge."
  - Practical takeaway for a Ryzen 7 3700U: TMT consoles are usable but the heaviest items in this list; at 4%/instance-class load, a full mix of instances plus other plugins can push a weak laptop — consider AMEK 200 (marketed as lower CPU than stacking separate tools) or bx_console N (30 instances reported fine), freeze/bounce tracks, and avoid 96 kHz projects.
- THD + Virtual Gain: continuously variable per-channel analog coloring (saturation + simulated analog noise) available on SSL 4000 E/G, SSL 9000 J, Focusrite SC, bx_console N, bx_2098 EQ (THD). Not mentioned on AMEK 9099/200 pages.
- Common bx digital-only extras across consoles: compressor Mix (parallel), sidechain HPF, secondary release (REL2), M/S tools.
- Sources: bx_console product pages (URLs above); https://www.soundonsound.com/news/brainworx-release-bxconsole-e-channel-strip ; https://www.reviewrevival.ca/reviews/bx-console-e-g-review ; https://sonicscoop.com/new-gear-review-bx_console-collection-brainworx (snippet) ; https://audionewsroom.net/2017/12/brainworx-bx_console-e-and-g-review-comparison-high-end-mixing-for-your-daw.html (snippet) ; https://gearspace.com/threads/brainworx-bx_console-e-now.1166197/page-11 (snippet) ; https://everythingrecording.com/review-plugin-alliance-bx_console

## Unverified/NOT FOUND list
- Latency figures for ALL bx_console plugins, bx_townhouse, bx_refinement, bx_opto/Pedal, bx_XL (exact ms), bx_clipper, bx_digital V3 (exact ms), bx_2098, bx_panEQ, bx_subsynth, bx_subfilter, bx_boom!, bx_shredspread, bx_rooMS, bx_delay 2500, bx_bluechorus2, bx_saturator V2, bx_enhancer — NOT DOCUMENTED by PA (only exceptions found: bx_limiter "2ms or less"; bx_control V2 "latency-free M/S matrix"; bx_digital V3 "ultra low-latency" per manual; bx_XL "low latency" marketing claim without a number; bx_limiter True Peak has "Advanced Look-Ahead" but no ms figure).
- bx_digital V3 "mix" version as "zero-latency": NOT FOUND — PA describes the mix version only as simplifying operation (no M/S processing/meters); it does NOT advertise zero latency. The "zero latency" hits in search were other products (harmovant, UAD Apollo "near-zero latency" DSP context).
- bx_townhouse TMT: NOT FOUND on its product page or manual (TMT is a bx_console-line feature; townhouse is a single-unit model with 72-channel-style variation not claimed).
- bx_clipper tilt filters and multiband: NOT FOUND on the PA product page (modes are FET/Diode; channel modes are dual-mono/M/S; up to 32x oversampling).
- bx_opto LA-2A claim: NOT FOUND — PA describes an amalgam of optical compressors, never naming LA-2A.
- bx_subsynth dbx 120A: PA page does NOT name dbx (only trademark disclaimer); UAD page names dbx 120XP explicitly ("takes its cues from the iconic dbx 120XP"). 120A specifically: NOT FOUND.
- bx_refinement vs soothe2 CPU numbers: NOT FOUND (only qualitative: refinement = single/simpler frequency-focused static approach vs soothe2's full-spectrum dynamic; no measured CPU comparison).
- bx_townhouse vs T-RackS Bus Compressor comparison: NOT FOUND (found: vs SSL Native Bus Comp — townhouse "more oomph on the low end... considerably crunchier" (Reddit), "old school fat and heavy" vs "pristine and clean" (Gearspace)).
- bx_XL V2 exact parameter ranges and "Crosstalk" control: NOT FOUND (V2 product page no longer live; only launch-period "low latency M/S mastering limiter" descriptions and V3 page details).
- bx_rooMS "self-adjusting" marketing phrase: NOT FOUND on current PA page (TrueSpace continuous space-type technology is the current description).
- bx_enhancer SPL connection: NOT FOUND (it is a Brainworx original all-in-one, not an SPL model).
- Sound On Sound full 2017 bx_console SSL 4000 E review: the SOS page now returns HTTP 410 Gone; only the SOS news article (2017) could be verified.
- Famous-engineer starting settings: only Michael Brauer (9000 J presets included) and PA's own vocal-chain blog (bx_opto 1–2 dB GR, bx_XL V3 25–50% XL) were verifiable; no other per-plugin numeric settings published by PA.
