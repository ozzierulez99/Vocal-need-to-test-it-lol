# Things You Can Play

## 17 object-inspired patches for Serum 2 and serum-mcp

Thunder, frozen lake ice, train brakes, a winding clock, a bee swarm and a zipper each get a transition or foley gesture and a playable interpretation. A spinning coin, a flickering exit sign and a rubbed glass rim extend the set. Two optional hybrids use CC0 recordings as the physical front of a sound and Serum oscillators for a new pitched tail.

The recipes are original and use the same generation standard as the drum and melody packs. **15 use Tier 1 factory synthesis and effects. Two use conditional Tier 2 sample playback.** All 17 passed structural and parameter checks against the supplied serum-mcp 0.1.0 snapshot `eada85a87f529e39f0c735d403c1067e00bbcc6c`. Native generation, loading and audio auditioning are pending. The sample recipes name and link the original WAV sources, which the compiler needs as local files.

**[Patch index](#patch-index) · [Put the sounds in a song](#put-the-sounds-in-a-song) · [Sample sources](#sample-sources)**

## Patch index

| Subject | Recipe | What you hear |
| --- | --- | --- |
| Thunder | [T01 First Flash](#t01-first-flash) | Close crack, then uneven rolling thunder |
| Thunder | [T02 Distant Front](#t02-distant-front) | Playable root pedal with a distant storm underneath |
| Frozen lake ice | [I01 Fault Under Glass](#i01-fault-under-glass) | Breaking ice, pitch trails and a wide ring |
| Frozen lake ice | [I02 Lake Mallet](#i02-lake-mallet) | Tuned mallet with a fading fracture |
| Train brakes | [R01 Last Car Enters](#r01-last-car-enters) | Rising friction, shifting narrow squeal and release |
| Train brakes | [R02 Brake Bow](#r02-brake-bow) | Gliding, bowed-sounding friction lead |
| Winding clock | [C01 Key in the Back](#c01-key-in-the-back) | Uneven winding teeth followed by a catch |
| Winding clock | [C02 Clock Hands](#c02-clock-hands) | Tuned clock body with buried tick pairs |
| Swarm of bees | [B01 Hive at the Mic](#b01-hive-at-the-mic) | A grouped fly-by with a center that holds in mono |
| Swarm of bees | [B02 Wax Oscillator](#b02-wax-oscillator) | Playable pulse and reed with a muted swarm layer |
| Zipper | [Z01 One Quick Pull](#z01-one-quick-pull) | High-speed teeth with a contact at the end |
| Zipper | [Z02 Seam Pluck](#z02-seam-pluck) | Syncopated pluck with a cloth-like onset |
| Extra objects | [E01 Copper Wobble](#e01-copper-wobble) | Spinning coin with tightening contact spacing |
| Extra objects | [E02 Exit Sign](#e02-exit-sign) | Low hum and irregular electrical-sounding pulses |
| Extra objects | [E03 Finger on the Rim](#e03-finger-on-the-rim) | Slow glass ring and soft surface noise |
| Frozen lake ice | [I03 Recorded Fracture](#i03-recorded-fracture) | Recorded crack plus synthesized lake tail · sample |
| Zipper | [Z03 Metal Pull Recording](#z03-metal-pull-recording) | Recorded pull and synthesized metal catch · sample |

## Put the sounds in a song

| Song moment | Try | Audition it against the arrangement |
| --- | --- | --- |
| First beat of a section | **T01 First Flash** | Trigger the crack on the first kick or replace that kick for the entrance. Give the low rolls a few beats before a long 808 arrives. Shorten the MIDI gate for a smaller hit. |
| Last part of a build | **R01 Last Car Enters**, then **Z01 One Quick Pull** | Let the squeal build first and clear its upper band for the fast zipper cut. Use the zipper instead of the final short hat so the two transients stay distinct. |
| A sudden frozen pause | **I01 Fault Under Glass** or **I03 Recorded Fracture** | Let the brittle crack lead. Pull down the drums for a beat so the pitched lake tail has a moment to ring. I03 combines recorded crushed ice with a synthesized bloom. |
| Quiet detail between lines | **C01 Key in the Back** or **E01 Copper Wobble** | Treat the whole gesture as one accent. Around the densest click cluster, leave out the neighboring rim and hat. |
| A melody with an object edge | **I02 Lake Mallet**, **R02 Brake Bow**, **C02 Clock Hands** | Keep the pitched centers audible. Lake Mallet likes isolated notes, Brake Bow likes a connected phrase, and Clock Hands gives short taps or longer ticking notes from the same patch. |
| An atmosphere under sustained chords | **T02 Distant Front**, **B02 Wax Oscillator**, **E03 Finger on the Rim** | Try one root pedal or a two-note voicing. The larger *Hive at the Mic* or *Exit Sign* works as a separate feature when the same region is quiet. |
| Percussive counterpoint | **Z02 Seam Pluck**, or **Z03 Metal Pull Recording** for a bigger gesture | Match Seam Pluck’s pitches to the main melody and keep the gates short. Play Z03 on the verified original-rate note so its tail arrives where intended. |

### Audition sequence

1. For the six foley and transition patches, audition their printed MIDI note, velocity and gate first. Listen for the order of the close contact, second event and tail. The support recipes use tuned inputs and specify their own note ranges and articulation.
2. For multi-contact patches, test a full gate and a shorter gate. Amp release still governs the overall response. A built-in reverb tail can continue after the dry source falls away. Leave enough space between notes to hear the programmed ending.
3. Render quietly and compare with the rest of the track. Check the output after distortion and at macro maximum. Keep the loudest crack or squeal controlled against the vocal and cymbals, and the longest rumble clear of the kick and 808. Use stereo and mono for every big transition. Compare the effects bypassed and restored at a similar audible level.

## How the sound studies became patches

| Sound | Feature to listen for | Synthesis choice | Sources |
| --- | --- | --- | --- |
| Thunder | A close fracture or crack and later uneven rolling energy. | An early noisy opening and separate body, then irregular low energy as the perceived distance increases. | [World Meteorological Organization Cloud Atlas](https://cloudatlas.wmo.int/en/thunder.html) · [National Weather Service](https://www.weather.gov/safety/lightning-science-thunder) |
| Frozen lake ice | Brittle fractures and long, changing pitched components as vibrations travel across an ice sheet. | A short, uneven noise cluster followed by separately timed pitch sweeps and a wider ring. | [Published measurements of dispersive ice waves](https://dael.euracoustics.org/bin/EAA/aaua_dl?document_id=52048) · [NPR’s frozen-lake acoustics demonstration](https://www.youtube.com/watch?v=OC7_zpyqCrU) |
| Train brakes | Friction produces narrow, often shifting resonant squeal over a more diffuse mechanical background. | Two high modes build and bend differently over lower rolling noise. Filter, distortion and compression keep the energy pointed. | [Brake squeal in high-speed trains](https://www.sciencedirect.com/science/article/abs/pii/S0003682X20306447) · [Friction-driven wheel squeal experiment](https://journals.sagepub.com/doi/10.1243/0954409JRRT85) |
| Clock winding | Short teeth as a pawl passes a ratchet wheel, followed by a catch. | One irregular envelope curve excites the metal and noise together. A separate late voice makes the lower stop. | [American Watchmakers-Clockmakers Institute discussion of winding mechanisms](https://www.awci.com/wp-content/uploads/ht/1995/1995-11-web.pdf#page=24) |
| Bees | Wingbeat-related tones vary between individual insects. A swarm gesture has multiple overlapping rates and levels. | Several buzzy voices drift and beat at different depths with slow position movement. A central voice holds the sound together in mono. | [Acoustic monitoring of bee wingbeats](https://pmc.ncbi.nlm.nih.gov/articles/PMC11070252/) |
| Zipper | Closely spaced contacts form a nearly continuous scratch with short changes in friction and speed. | A high-rate gain curve articulates the teeth inside a broader filtered scrape. A late tonal contact marks the end. | [Recorded zipper opening and closing description](https://freesound.org/people/NajmSharqi/sounds/867588/) · [Zipper foley reference](https://www.asoundeffect.com/sound-library/zipper-foley/) |
| Spinning coin and rubbed glass | Coin contacts converge toward an abrupt stop. A rubbed glass rim sustains a dominant ring. | The coin uses increasingly close pulses. The glass uses a slow harmonic bloom with a quiet friction lane. | [Moffatt’s spinning-disk study](https://www.nature.com/articles/35009017) · [Acoustical Society of America on glass resonances](https://acoustics.org/pressroom/httpdocs/147th/Rossing_Harmonicas1.htm) |

## Sample sources

The names beginning with `assets/` are staging names for the compiler, and the source sites supply the original files. Download the original WAV, give it the corresponding filename, and set `sample_playback_source` to the resolved local absolute path. The author and license are recorded here for each source. [CC0 1.0 deed](https://creativecommons.org/publicdomain/zero/1.0/)

| Patch | Exact recording and license | Asset staging and checks |
| --- | --- | --- |
| **I03 Recorded Fracture** | **Cracking ice #1**, sound no. 2205 by **Joseph SARDIN** at BigSoundBank. Source lists CC0, mono studio foley, 48 kHz, 24-bit and about two seconds. [Source and WAV selector](https://bigsoundbank.com/glace-qui-craque-1-s2205.html) | Choose WAV and stage the original as `assets/Cracking-Ice-2205.wav`. Keep mono, full length and loop off. The pitched bloom is in the preset, so keep the original contact rather than pre-shaping it outside Serum. |
| **Z03 Metal Pull Recording** | **Zipper Regular Pull Deep 02**, sound no. 536237 by **Rudmer_Rotteveel** on Freesound. Source lists CC0, stereo, 44.1 kHz, 16-bit and 0.866 s. [Source and original WAV](https://freesound.org/people/Rudmer_Rotteveel/sounds/536237/) | Use Freesound’s original download and stage the WAV as `assets/Zipper-536237.wav`. The source may ask you to log in for the original. Keep both channels, full length and loop off. The patch provides the final pitched stop. |

## Compiler and release checks

- Start each recipe from a fresh initialized fixture. The patch’s displayed name and description become `name` and `description`. A/B/C, Noise and Sub occupy physical slots 0–4. Filter 1 is index 0 and Filter 2 index 1. Preserve documented slot states, routing, zero base levels and the displayed FX order. Unused slots and FX remain initialized. Oscillator `master` routes around the voice filter into the main FX rack. Oscillator `filter` routes through Filter 1 and then that same rack. All effects process on serial rack 0.
- Every selected oscillator and alias is in the supplied standard. **Analog/Basic Shapes.wav** at `table_position=0` is the expected sine. The bee reed uses `pwm` at position 112 as a pulse-color region of **Analog/PWM Juno.wav**. Verify the installed table files and positions. Noise uses factory White, Pink or Brown, and the selected Sub shapes are built in. The sample recipes use valid local WAV files with Sample playback, full range and loop off. C5/MIDI 72 is the reported reference, so verify that note plays each file at its intended original speed. Pitch and duration can change together if another note is used.
- All amp and modulation envelope times are seconds. Modulation depths are signed amounts. Filter cutoff and oscillator level/warp/detune are normalized, and filter resonance, drive and stereo use the documented 0–100 scales. FX wet also uses 0–100. Effect EQ frequencies use Hz, compressor threshold is normalized, and reverb predelay and compressor time fields use ms. Chorus and flanger rate and chorus depth use the documented nominal and approximate units.
- LFO curves include the exact points and flags. Envelope and Retrig rates are nominal off-sync values. The crucial timing checks are the order of the crack and rolls in T01, the fractured events in I01, the teeth and lower stop in C01, the dense flutter and end stop in Z01, and the tight convergence of the coin’s contacts in E01. Z01 requests the documented `rate10x` option in free mode with nominal rate 10; verify actual fast motion. The sample end tone in Z03 is intended near the end of the reference-speed pull. Check timing against the actual original WAV.
- Read back the slot engine and asset resolution, modulation polarity, remaining effect wet values, and exact curves before any render. Check single notes, shorter gates, dynamic accents, macros and summed mono. Keep the results separate as schema-targeted, generated, load-verified and audio-verified. [Serum 2 manual](https://xferrecords.com/web-manual/serum-2/welcome) · [serum-mcp parameter reference](https://github.com/Celian-mrc/serum-mcp/blob/main/docs/PARAMETER_SCHEMA.md)

## Thunder

### T01 First Flash

**Flash and rolling thunder transition**. A short crack leads a partly pitched low impact. Several uneven rolls travel through a darkening noise tail while the first boom clears.

**In the mix.** A chorus-entry hit or scene change. Put the dry crack on the entrance and give this patch the first low-end swell. Bring the song’s 808 in on a later beat.

**Play.** Trigger MIDI 34 at velocity 104, hold 3.2 s and allow a full second after note-off. Repeat at velocity 82. Compare Distance at 0, 27 and 100.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.18` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=7` · `fine=-24` · `volume=0` · `pan=3` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.28` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=triangle` · `octave=0` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.34` · `resonance=14` · `drive=8` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0012 | 0 | 2.85 | 0.11 | 0.43 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.15 | 0 | 0.031 |
| ENV 3 · `env2` | 0.008 | 0 | 0.28 | 0 | 0.095 |

**LFOs**

LFO 1 · `lfo0` · `rate=0.36` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.34, 0.5), (0.039, 1, 0.5), (0.085, 0.39, 0.5), (0.128, 0.17, 0.5), (0.168, 0.69, 0.5),
(0.231, 0.28, 0.5), (0.291, 0.44, 0.5), (0.358, 0.14, 0.5), (0.437, 0.54, 0.5), (0.522, 0.24, 0.5),
(0.568, 0.31, 0.5), (0.648, 0.13, 0.5), (0.751, 0.21, 0.5), (0.85, 0.07, 0.5), (1, 0, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+46` | `false` | None | `false` |
| `env1` | `oscillator0.pitch` | `+22` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+38` | `false` | None | `false` |
| `lfo0` | `oscillator4.volume` | `+43` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+34` | `false` | None | `false` |
| `macro0` | `filter0.cutoff` | `-17` | `false` | None | `false` |
| `macro0` | `fx3.wet` | `+19` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Distance | 27 | Brighter close crack and less room | Darker strike and more reflected roll |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 56 | `kParamMode=kSoftClip` · `kParamDrive=40` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=310` · `kParamGain1=-2.1` · `kParamFreq2=3100` · `kParamGain2=-2.5` |
| `fx2` | `FXComp` | 0 | 55 | `kParamThresh=0.43` · `kParamRatio=3.1` · `kParamAttack=11` · `kParamRelease=125` · `kParamMakeup=1` |
| `fx3` | `FXReverb` | 0 | 12 | `kParamType=kHall` · `kParamSize=42` · `kParamDelay=31` · `kParamWidth=86` |

Clip the early crack and boom before the room. Keep the darker mono energy strong during the separate rolls.

**Global.** `master_volume=0.42` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Read back the noise cutoff sweep and the grouped rumble curve. Hear a fast crack, a separate early boom and different levels for the later rolls. In mono the main blow should hold and the bass output should clear before the first full 808.

### T02 Distant Front

**Playable storm-toned pedal**. A soft centered tone appears through a slower, wavering brown-noise bed. A quiet upper anchor gives the rumble a note you can follow.

**In the mix.** Use a root pedal in the last two beats of a sparse verse, then clear it under the drop. Fits between a character pad and the 808, especially when the 808 is resting.

**Play.** Hold MIDI 43 for 2.5 s at velocity 74, then MIDI 46 for 1.5 s. Storm at 26 for pitched underscoring and test maximum for a transition.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=0` · `fine=0` · `volume=0.49` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=5` · `volume=0` · `pan=7` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.21` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Brown` · `volume=0.12` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.4` · `resonance=16` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.134 | 0 | 1.04 | 0.59 | 0.43 |
| ENV 2 · `env1` | 0.42 | 0 | 0.73 | 0.52 | 0.29 |

**LFOs**

LFO 1 · `lfo0` · `rate=0.57` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.16, 0.9, 0.5), (0.29, 0.47, 0.5), (0.43, 0.6, 0.5), (0.62, 0.16, 0.5),
(0.83, 0.38, 0.5), (1, 0.5, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+32` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+22` | `true` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+10` | `true` | None | `false` |
| `macro0` | `oscillator3.volume` | `+22` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+15` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Storm | 26 | Mostly pitched pedal with faint distant air | Larger brown-noise roll and more room |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 45 | `kParamMode=kTapeSat` · `kParamDrive=24` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=235` · `kParamGain1=-2.4` · `kParamFreq2=1850` · `kParamGain2=-1.5` |
| `fx2` | `FXReverb` | 0 | 11 | `kParamType=kVintage` · `kParamSize=29` · `kParamDelay=20` · `kParamWidth=68` |

Allow a faint dusty roll while the main oscillator carries the root cleanly.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** The note should stay in tune close to the center, and the rustle should sit behind it at the default. Confirm that the long release doesn’t fill the next bass entry.

## Frozen lake ice

### I01 Fault Under Glass

**Frozen lake crack and dispersive twang**. A brittle close fracture breaks into smaller clicks, then a downward high ping and a softer answering resonance. This recreates the impression of energy spreading away across a frozen surface.

**In the mix.** A hinge between sections, or an exposed sound before a verse. The brittle snap works over a kick if the kick’s click is quiet. The long high ring is clearer with the hats out for a moment.

**Play.** Trigger MIDI 69 at velocity 98, hold 1.55 s and leave 650 ms for the room. Compare a 0.38 s hold and listen for how it shortens the later twang.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=4` · `volume=0` · `pan=-6` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=0` · `fine=-26` · `volume=0` · `pan=12` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.17` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=5` · `fine=33` · `volume=0` · `pan=-14` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.045` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.61` · `resonance=27` · `drive=8` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, C → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0009 | 0 | 1.19 | 0.08 | 0.19 |
| ENV 2 · `env1` | 0.001 | 0 | 0.24 | 0 | 0.069 |
| ENV 3 · `env2` | 0.018 | 0 | 0.46 | 0 | 0.105 |
| ENV 4 · `env3` | 0.0013 | 0 | 0.11 | 0 | 0.028 |

**LFOs**

LFO 1 · `lfo0` · `rate=5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.97, 0.5), (0.043, 0.78, 0.5), (0.086, 0, 0.5), (0.16, 0, 0.5), (0.184, 0.58, 0.5),
(0.233, 0.16, 0.5), (0.278, 0, 0.5), (0.376, 0, 0.5), (0.402, 0.71, 0.5), (0.456, 0.39, 0.5),
(0.491, 0, 0.5), (0.692, 0, 0.5), (0.726, 0.31, 0.5), (0.819, 0.14, 0.5), (1, 0, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+38` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+40` | `false` | None | `false` |
| `env2` | `oscillator2.pitch` | `-20` | `false` | None | `false` |
| `env3` | `oscillator1.volume` | `+48` | `false` | None | `false` |
| `env3` | `oscillator1.pitch` | `+47` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+66` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+15` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+23` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Surface | 31 | Closer fractures and clearer pitch paths | More diffuse reflecting ice tail |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 44 | `kParamMode=kSoftClip` · `kParamDrive=25` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=1720` · `kParamGain1=-1.9` · `kParamFreq2=4950` · `kParamGain2=-2` |
| `fx2` | `FXReverb` | 0 | 18 | `kParamType=kHall` · `kParamSize=45` · `kParamDelay=25` · `kParamWidth=87` |

Cut back the brittle upper mids after saturating. Reverb carries the stretched parts away from the dry point of impact.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Confirm the little noise fractures decay before the wide ring. Two pitch contours should travel differently, with the highest feature receding first. In mono listen for a sharp snap and an audible answer.

### I02 Lake Mallet

**Playable ice-fracture key**. A stable round note makes the patch playable, with two non-octave fragments that fade faster than the body and a tiny noise crack only at the front.

**In the mix.** Use as a sparse melodic percussion hook or a quieter high double. Try it in EXETER or 333-style arrangements that leave room between words.

**Play.** Play MIDI 62, 65 and 69 at velocities 64, 95 and 81 with 0.26–0.52 s gates. Release the notes apart if their rings are masking each other.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.47` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=8` · `fine=-24` · `volume=0` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=5` · `fine=29` · `volume=0` · `pan=11` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0` · `pan=4` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.65` · `resonance=18` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

C, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0026 | 0 | 0.585 | 0.05 | 0.15 |
| ENV 2 · `env1` | 0.001 | 0 | 0.17 | 0 | 0.039 |
| ENV 3 · `env2` | 0.001 | 0 | 0.059 | 0 | 0.022 |
| ENV 4 · `env3` | 0.0007 | 0 | 0.025 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+32` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+39` | `false` | None | `false` |
| `env3` | `oscillator3.volume` | `+22` | `false` | `macro0` | `false` |
| `env2` | `oscillator2.pitch` | `+17` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+10` | `false` | None | `false` |
| `random1` | `oscillator2.fine` | `+6` | `true` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Fracture | 44 | Mostly pitched bell contact | More dry noise at the start of the crack |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=690` · `kParamGain1=-1.7` · `kParamFreq2=5730` · `kParamGain2=-1.6` |
| `fx1` | `FXReverb` | 0 | 16 | `kParamType=kHall` · `kParamSize=31` · `kParamDelay=21` · `kParamWidth=81` |

Leave the tuned center mostly dry and let the short fragments dissolve into the reverb.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** The target melody should remain easy to tune after each fracture. Low velocity should retain a small bell-like body and the brighter edge should emerge mainly with accents.

### I03 Recorded Fracture

**Recorded ice crack with synthesized lake resonance**. Crushed ice provides the front edge. Two quieter oscillator modes bring in the long, pitched part as though the crack spread into a resonating surface.

**In the mix.** Use this as a longer scene cut when the real fracture transient should be clear. The recording is a studio block-ice crack, and the pitched lake-like tail is synthesized.

**Play.** Use MIDI 72 at velocity 96 for 2.40 s after verifying original-rate sample playback. Hold the note until the main recorded crack and the synthesized answer have passed.

**Compatibility.** Tier 2 conditional. Resolve the unmodified CC0 WAV from the Sample sources section to a local absolute file path. Verify file readability, original-rate note and loop-off sample playback in Serum. I01 is the factory-only sound-alike.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Sample playback | `enabled=true` · `sample_playback_source=assets/Cracking-Ice-2205.wav` · `octave=0` · `semitone=0` · `volume=0.61` · `pan=0` · `filter_routing=master` · `sample_loop=off` · `sample_loop_start=0` · `sample_loop_end=100` · `sample_loop_crossfade=0` · `sample_center_pan=true` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=0` · `fine=-5` · `volume=0` · `pan=-10` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=7` · `fine=15` · `volume=0` · `pan=11` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.57` · `resonance=16` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, C → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0013 | 0 | 1.53 | 0.65 | 0.31 |
| ENV 2 · `env1` | 0.47 | 0 | 0.81 | 0.21 | 0.23 |
| ENV 3 · `env2` | 0.63 | 0 | 0.94 | 0.19 | 0.26 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+35` | `false` | `macro0` | `false` |
| `env2` | `oscillator2.volume` | `+30` | `false` | `macro0` | `false` |
| `env2` | `oscillator2.pitch` | `-18` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Lake | 52 | Recorded ice fracture and a little room | More synthesized pitched resonance behind the recording |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 37 | `kParamMode=kSoftSat` · `kParamDrive=17` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=920` · `kParamGain1=-1.8` · `kParamFreq2=4200` · `kParamGain2=-2.1` |
| `fx2` | `FXReverb` | 0 | 17 | `kParamType=kHall` · `kParamSize=44` · `kParamDelay=26` · `kParamWidth=84` |

Keep the sample’s contact ahead of the wider tonal tail, and cut the upper mids before the hall.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Verify the WAV is read from disk through the sample engine with loop off and that the reference note plays it at original speed. Confirm the tail stays below the dominant impacts in the recording.

## Train brakes

### R01 Last Car Enters

**Synthesized brake squeal transition**. A grainy lower wheel tone sets up a narrow squeal. Two slightly different high modes bend and break away at different times, with dry rushing noise underneath.

**In the mix.** Use as the late part of a stop before a drop or a tape-cut transition. Keep the brightest snare or synth out until the peak clears.

**Play.** Trigger MIDI 65 at velocity 83 for 2.15 s. Release at 0.75 s for a shorter stop. Start from Bite 37.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=0` · `fine=-19` · `volume=0` · `pan=-7` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.2` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=3` · `fine=24` · `volume=0` · `pan=10` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.22` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=5` · `fine=9` · `volume=0.24` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.33` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.17` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.6` · `resonance=31` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

C → main FX rack.

A, B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.023 | 0 | 1.78 | 0.17 | 0.22 |
| ENV 2 · `env1` | 0.16 | 0 | 0.89 | 0.13 | 0.14 |
| ENV 3 · `env2` | 0.31 | 0 | 0.66 | 0.03 | 0.14 |

**LFOs**

LFO 1 · `lfo0` · `rate=3.8` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.125, 0.854, 0.5), (0.25, 1, 0.5), (0.375, 0.854, 0.5), (0.5, 0.5, 0.5),
(0.625, 0.146, 0.5), (0.75, 0, 0.5), (0.875, 0.146, 0.5), (1, 0.5, 0.5)
```

LFO 2 · `lfo1` · `rate=6.2` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.25, 1, 0.5), (0.5, 0.5, 0.5), (0.75, 0, 0.5), (1, 0.5, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+61` | `false` | None | `false` |
| `env1` | `oscillator0.pitch` | `-41` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+42` | `false` | None | `false` |
| `env2` | `oscillator1.pitch` | `+24` | `false` | None | `false` |
| `lfo0` | `oscillator0.fine` | `+18` | `true` | None | `false` |
| `lfo1` | `oscillator1.fine` | `+22` | `true` | None | `false` |
| `velocity` | `oscillator3.volume` | `+9` | `false` | None | `false` |
| `macro0` | `oscillator1.warp_amount` | `+32` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Bite | 37 | Rounder narrow-band squeal | Rougher harmonics around the same stop |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 54 | `kParamMode=kDiode1` · `kParamDrive=41` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=2250` · `kParamGain1=-2.8` · `kParamFreq2=4650` · `kParamGain2=-3` |
| `fx2` | `FXComp` | 0 | 72 | `kParamThresh=0.42` · `kParamRatio=4` · `kParamAttack=5` · `kParamRelease=92` · `kParamMakeup=1` |
| `fx3` | `FXReverb` | 0 | 11 | `kParamType=kSpace` · `kParamSize=30` · `kParamDelay=23` · `kParamWidth=73` |

Drive the upper modes to establish friction, then cut the two brightest pressure bands ahead of the reflection.

**Global.** `master_volume=0.39` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Listen for the dry scrape first, then one pressing high tone with a smaller beating shadow. At macro maximum check the loudest note in mono at low monitoring level and confirm that upper-mid EQ restrains the peak.

### R02 Brake Bow

**Playably bent friction lead**. A centered tone with a bowed attack has a quiet, detuned and folded shadow that arrives just late enough to suggest friction. Slow independent pitch motion runs under an assured mono glide.

**In the mix.** An expressive single-note response in industrial cloud rap, or a countermelody above an 808. Leave its most sustained notes in vocal gaps.

**Play.** Play MIDI 62→65→67 at velocities 72, 84 and 79, with approximately 25 ms overlaps and 0.24 s gates. End on MIDI 69 for 0.9 s. Compare Friction at 20 and 65.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build. Verify glide behavior with detached and overlapping notes.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.48` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.27` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=-17` · `volume=0` · `pan=-12` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.26` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.07` · `pan=7` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.56` · `resonance=18` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.026 | 0 | 0.57 | 0.72 | 0.15 |
| ENV 2 · `env1` | 0.079 | 0 | 0.38 | 0.39 | 0.097 |

**LFOs**

LFO 1 · `lfo0` · `rate=5` · `mode=Retrig` · `beat_sync=false` · `mono=false` · `delay=0.15` · `rise=0.17` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.125, 0.854, 0.5), (0.25, 1, 0.5), (0.375, 0.854, 0.5), (0.5, 0.5, 0.5),
(0.625, 0.146, 0.5), (0.75, 0, 0.5), (0.875, 0.146, 0.5), (1, 0.5, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+37` | `false` | None | `false` |
| `lfo0` | `oscillator1.fine` | `+22` | `true` | None | `false` |
| `macro0` | `oscillator1.warp_amount` | `+29` | `false` | None | `false` |
| `macro0` | `filter0.resonance` | `+15` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+8` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Friction | 29 | Softer bowed synth lead | Richer rough upper shadow and tighter resonant color |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 51 | `kParamMode=kAsym` · `kParamDrive=35` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=340` · `kParamGain1=-2.4` · `kParamFreq2=3480` · `kParamGain2=-2.3` |
| `fx2` | `FXReverb` | 0 | 11 | `kParamType=kVintage` · `kParamSize=22` · `kParamDelay=18` · `kParamWidth=64` |

Use the filtered voice for the rough edge and hold the primary melody in the center.

**Global.** `master_volume=0.43` · `mono=true` · `poly_count=1` · `portamento_time=0.097` · `porta_always=true`.

**Verify.** Check clean enough settled pitch after each glide. At the upper octave check that the main note remains audible and the friction edge stays behind it.

## Winding clock

### C01 Key in the Back

**Winding clock ratchet and stop**. An uneven cluster of dry metal clicks suggests a pawl crossing teeth. The hand starts gently, catches a few faster teeth, then the mechanism leaves one slightly lower final stop.

**In the mix.** A useful two-hand gesture in an empty bar or under a distant vocal, especially before an exposed first verse. Use the audition pattern to decide where the last click should land.

**Play.** Trigger MIDI 62 at velocity 91 for about 0.83 s and leave a 0.35 s gap. Repeat at velocity 68. Shorten the gate to leave only the first winding motion.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=0` · `fine=13` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.24` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=6` · `fine=-13` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=5` · `fine=-27` · `volume=0` · `pan=5` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.03` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.63` · `resonance=21` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

B → main FX rack.

A, C, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.001 | 0 | 1.15 | 0.42 | 0.085 |

**LFOs**

LFO 1 · `lfo0` · `rate=1.5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.51, 0.5), (0.028, 0.8, 0.5), (0.047, 0, 0.5), (0.14, 0, 0.5), (0.153, 1, 0.5),
(0.177, 0, 0.5), (0.234, 0, 0.5), (0.245, 0.7, 0.5), (0.268, 0, 0.5), (0.329, 0, 0.5),
(0.338, 0.85, 0.5), (0.36, 0, 0.5), (0.416, 0, 0.5), (0.432, 0.7, 0.5), (0.449, 0, 0.5),
(0.495, 0, 0.5), (0.502, 0.62, 0.5), (0.521, 0, 0.5), (0.591, 0, 0.5), (0.601, 0.71, 0.5),
(0.633, 0, 0.5), (0.739, 0, 0.5), (0.752, 0.51, 0.5), (0.778, 0, 0.5), (1, 0, 0.5)
```

LFO 2 · `lfo1` · `rate=1.5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0, 0.5), (0.842, 0, 0.5), (0.877, 0.92, 0.5), (0.908, 0.38, 0.5), (1, 0, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.volume` | `+46` | `false` | None | `false` |
| `lfo0` | `oscillator2.volume` | `+27` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+49` | `false` | None | `false` |
| `lfo1` | `oscillator1.volume` | `+49` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+11` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+17` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Case | 32 | Drier exposed clock teeth | More small-case reflection |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 49 | `kParamMode=kTapeSat` · `kParamDrive=27` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=960` · `kParamGain1=-2` · `kParamFreq2=4500` · `kParamGain2=-1.6` |
| `fx2` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=14` · `kParamDelay=9` · `kParamWidth=68` |

A little tape levels the harder teeth. The final lower tone stays forward and dry.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** On the full note check the separate early and later teeth and one lower catch. The smallest gaps should still read as discrete contacts. Keep overlapping key turns off this patch when using it as foley.

### C02 Clock Hands

**Pitched dry ostinato with ticking tail**. A clean small resonator plays the note. Three faint paired ticks keep moving around its edge when held, like a clock continuing inside a little music-box body.

**In the mix.** Use at the head of a rhythmic answer, or as a compact top line in a spare cloud track. A short tap gives a woody note. Held gates make the ticking rhythm part of the arrangement.

**Play.** Play MIDI 60/64/67 at velocities 74/92/80, first with 0.14 s gates and then 0.58 s gates. Hold 67 and compare Mechanism 0, 46 and 100.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.5` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=6` · `volume=0` · `pan=7` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=5` · `fine=-15` · `volume=0` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=4` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.68` · `resonance=17` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

C, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.285 | 0.32 | 0.094 |
| ENV 2 · `env1` | 0.0018 | 0 | 0.09 | 0 | 0.023 |

**LFOs**

LFO 1 · `lfo0` · `rate=2` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0, 0.5), (0.117, 0, 0.5), (0.135, 1, 0.5), (0.16, 0.21, 0.5), (0.181, 0, 0.5),
(0.218, 0, 0.5), (0.236, 0.43, 0.5), (0.258, 0, 0.5), (0.435, 0, 0.5), (0.448, 0.76, 0.5),
(0.467, 0.23, 0.5), (0.49, 0, 0.5), (0.52, 0, 0.5), (0.535, 0.36, 0.5), (0.558, 0, 0.5),
(0.748, 0, 0.5), (0.766, 0.61, 0.5), (0.791, 0.13, 0.5), (0.82, 0, 0.5), (0.845, 0, 0.5),
(0.859, 0.25, 0.5), (0.88, 0, 0.5), (1, 0, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+30` | `false` | None | `false` |
| `lfo0` | `oscillator2.volume` | `+44` | `false` | `macro0` | `false` |
| `lfo0` | `oscillator3.volume` | `+38` | `false` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+14` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Mechanism | 46 | Pitched body and transient only | The paired late teeth move forward |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 42 | `kParamMode=kTapeSat` · `kParamDrive=21` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=552` · `kParamGain1=-1.7` · `kParamFreq2=5600` · `kParamGain2=-1.5` |
| `fx2` | `FXReverb` | 0 | 12 | `kParamType=kVintage` · `kParamSize=17` · `kParamDelay=14` · `kParamWidth=66` |

Keep the head note pitched, and let dry clock ticks occupy the gaps where a hat might normally play.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** A muted Mechanism should leave a clean keyed tone. With it up, check that the three ticks heard on the longer gate remain quieter than the pitched body.

## Swarm of bees

### B01 Hive at the Mic

**Swarm fly-by transition**. A centered hum leads two slightly spread, wavering wings and quieter rushing air. Slow pan and color motion suggest a grouped pass with several insects inside it.

**In the mix.** A bridge texture that leans in underneath a held chord and leaves before the verse. Use the default register to hear the insect gesture. A lower register gives a more ominous underlay.

**Play.** Hold MIDI 56 for 2.35 s at velocity 86, let the release ring. Repeat at MIDI 53. Compare Swarm 0, 44 and 100 in mono and stereo.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=-27` · `volume=0.24` · `pan=-19` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.29` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=31` · `volume=0.26` · `pan=20` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.43` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.07` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=pulse` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.31` · `pan=0` · `filter_routing=master` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.44` · `resonance=23` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Sub → main FX rack.

A, B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.22 | 0 | 0.98 | 0.65 | 0.24 |
| ENV 2 · `env1` | 0.46 | 0 | 0.81 | 0.37 | 0.19 |

**LFOs**

LFO 1 · `lfo0` · `rate=0.49` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.125, 0.854, 0.5), (0.25, 1, 0.5), (0.375, 0.854, 0.5), (0.5, 0.5, 0.5),
(0.625, 0.146, 0.5), (0.75, 0, 0.5), (0.875, 0.146, 0.5), (1, 0.5, 0.5)
```

LFO 2 · `lfo1` · `rate=2` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.25, 1, 0.5), (0.5, 0.5, 0.5), (0.75, 0, 0.5), (1, 0.5, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator3.volume` | `+24` | `false` | None | `false` |
| `lfo0` | `oscillator0.pan` | `+19` | `true` | None | `false` |
| `lfo0` | `oscillator1.pan` | `-16` | `true` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+14` | `true` | `macro0` | `false` |
| `lfo1` | `oscillator0.fine` | `+28` | `true` | None | `false` |
| `lfo1` | `oscillator1.fine` | `-25` | `true` | None | `false` |
| `macro0` | `oscillator0.warp_amount` | `+26` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Swarm | 44 | Simple tight buzz | A rougher and more mobile upper swarm |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 51 | `kParamMode=kSoftSat` · `kParamDrive=32` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=320` · `kParamGain1=-2.1` · `kParamFreq2=3300` · `kParamGain2=-2.6` |
| `fx2` | `FXChorus` | 0 | 17 | `kParamRate=0.48` · `kParamDepth=2.9` · `kParamDelay=7` · `kParamFeedback=5` · `kParamFilt=4100` |
| `fx3` | `FXReverb` | 0 | 11 | `kParamType=kSpace` · `kParamSize=24` · `kParamDelay=14` · `kParamWidth=69` |

Saturation binds the buzzing strands before widening. The centered oscillator keeps the transition solid.

**Global.** `master_volume=0.41` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** The fly-by should start small, become busiest through the hold, then fade quickly at note-off. The center must survive a mono sum even at the widest part of the pan.

### B02 Wax Oscillator

**Swarm-inspired playable reed**. A muted pulse voice keeps the melody readable, with a softly beating double and a quiet centered sine. A slower independent shift in pulse color gives the body a hive texture.

**In the mix.** Use as a mellow countermelody or a thin chord layer. It fits between garage stabs and a noisier foreground, especially when the main drums are strong.

**Play.** Hold MIDI 58→62→65 for 0.55 s each at velocity 78, then try the dyad 62/69. Compare Wax at 0 and 100.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=pwm` · `table_position=112` · `octave=0` · `semitone=0` · `fine=-5` · `volume=0.43` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=11` · `volume=0.21` · `pan=11` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.27` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.22` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.53` · `resonance=15` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

C → main FX rack.

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.028 | 0 | 0.57 | 0.76 | 0.147 |

**LFOs**

LFO 1 · `lfo0` · `rate=0.88` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.125, 0.854, 0.5), (0.25, 1, 0.5), (0.375, 0.854, 0.5), (0.5, 0.5, 0.5),
(0.625, 0.146, 0.5), (0.75, 0, 0.5), (0.875, 0.146, 0.5), (1, 0.5, 0.5)
```

LFO 2 · `lfo1` · `rate=2` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.25, 1, 0.5), (0.5, 0.5, 0.5), (0.75, 0, 0.5), (1, 0.5, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.table_position` | `+17` | `true` | `macro0` | `false` |
| `lfo1` | `oscillator1.fine` | `+10` | `true` | None | `false` |
| `macro0` | `oscillator1.warp_amount` | `+23` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+10` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Wax | 31 | Stable filtered pulse and soft double | More pulse-color motion and fuzz from the double |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 47 | `kParamMode=kTapeSat` · `kParamDrive=23` |
| `fx1` | `FXChorus` | 0 | 14 | `kParamRate=0.34` · `kParamDepth=2.5` · `kParamDelay=6.6` · `kParamFeedback=5` · `kParamFilt=4400` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=310` · `kParamGain1=-2` · `kParamFreq2=3570` · `kParamGain2=-1.6` |

Low chorus and stable tuning turn the moving buzz into a playable line.

**Global.** `master_volume=0.42` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** The dry note should stay steady when the stereo and color movements reach their extremes. Check that Wax adds buzz density without a second unintended note.

## Zipper

### Z01 One Quick Pull

**Fast synthetic zipper gesture**. A dense stream of tiny teeth rides a broad friction sound. The scrape brightens in the middle, then a separate metal stop gives it a definite end.

**In the mix.** As a fast pickup before a new refrain, or into a drumless cut. The scrape sits higher than a kick and the stop is small enough to place close to a backbeat.

**Play.** Play a single MIDI 64 at velocity 92. Hold 0.44 s for the full pull and around 0.18 s only if you want the earlier scrape. Compare Teeth at 20 and 75.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=4` · `fine=21` · `volume=0` · `pan=-7` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=quantize` · `warp_amount=0.25` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=4` · `fine=-25` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.15` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.59` · `resonance=24` · `drive=10` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

B → main FX rack.

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.005 | 0 | 0.35 | 0.12 | 0.036 |
| ENV 2 · `env1` | 0.032 | 0 | 0.19 | 0 | 0.04 |

**LFOs**

LFO 1 · `lfo0` · `rate=10` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=true`.

Curve `(x, y, tension)` in play order.

```text
(0, 0, 0.5), (0.12, 1, 0.5), (0.27, 0.64, 0.5), (0.53, 0, 0.5), (1, 0, 0.5)
```

LFO 2 · `lfo1` · `rate=2` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0, 0.5), (0.54, 0, 0.5), (0.58, 0.94, 0.5), (0.64, 0.5, 0.5), (0.71, 0.11, 0.5),
(0.84, 0, 0.5), (1, 0, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+40` | `false` | `macro0` | `false` |
| `lfo0` | `oscillator0.volume` | `+42` | `false` | `macro0` | `false` |
| `env1` | `filter0.cutoff` | `+23` | `false` | None | `false` |
| `lfo1` | `oscillator1.volume` | `+39` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+9` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Teeth | 58 | Mostly continuous cloth-like friction | More clearly textured rapid contacts |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 54 | `kParamMode=kAsym` · `kParamDrive=38` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3800` · `kParamGain1=-2.5` · `kParamFreq2=9800` · `kParamGain2=-2` |
| `fx2` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=15` · `kParamDelay=10` · `kParamWidth=68` |

Keep a narrow friction band and use the end tone as a physical stopping point.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Verify the rapid flutter on a scope or spectrogram and listen for a blended scrape with rapid individual teeth inside it. The small end stop should arrive on a long gate and diminish with the shorter note.

### Z02 Seam Pluck

**Zipper-inspired rhythmic pluck**. A tiny rough unzip on the front turns into a short pitched pulse. Brighter attacks reveal extra zipper friction while the body stays small and playable.

**In the mix.** Use as an upper offbeat, an extra hat-like pitched hit, or a short rhythmic figure behind a hook. It has only a trace of late space.

**Play.** Play MIDI 60/63/67 at velocities 61/93/78 with 0.12–0.21 s gates; then play four equal 0.13 s MIDI 65 taps.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.47` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.18` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=19` · `volume=0` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=quantize` · `warp_amount=0.28` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=-6` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.64` · `resonance=19` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0034 | 0 | 0.152 | 0.11 | 0.055 |
| ENV 2 · `env1` | 0.0009 | 0 | 0.059 | 0 | 0.014 |
| ENV 3 · `env2` | 0.001 | 0 | 0.083 | 0 | 0.022 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+34` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `-21` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+30` | `false` | `macro0` | `false` |
| `env2` | `filter0.cutoff` | `+18` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+11` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Cloth | 53 | Almost clean pluck | More filtered zipper cloth at the onset |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 51 | `kParamMode=kSoftClip` · `kParamDrive=28` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=760` · `kParamGain1=-2` · `kParamFreq2=5100` · `kParamGain2=-1.8` |
| `fx2` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=14` · `kParamDelay=11` · `kParamWidth=67` |

Let the scrape soften as the note takes focus. Keep the space small and the gate playable.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The pitch should be clear soon after the scrape and the short notes should stay distinct in a roll. Compare quiet and loud touches with the hats muted.

### Z03 Metal Pull Recording

**Recorded zipper and tuned end stop**. A real close recorded pull leads a small tuned end-stop sound. Leave the recording at its reference pitch when the recognizable zipper timing is important.

**In the mix.** Use at the end of a phrase or right after the drums mute. It is a denser option than the short musical zipper pluck.

**Play.** Use MIDI 72 at velocity 90 for 1.05 s after verifying original-rate playback. The source is listed as 0.866 s. Test Stop at 0 and 34 with the notes spaced apart.

**Compatibility.** Tier 2 conditional. Resolve the unmodified CC0 stereo WAV from the Sample sources section to a local absolute file path. Verify file readability, stereo handling, reference pitch and loop-off playback. Z01 is the factory-only zipper gesture. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Sample playback | `enabled=true` · `sample_playback_source=assets/Zipper-536237.wav` · `octave=0` · `semitone=0` · `volume=0.63` · `pan=0` · `filter_routing=master` · `sample_loop=off` · `sample_loop_start=0` · `sample_loop_end=100` · `sample_loop_crossfade=0` · `sample_center_pan=false` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=-8` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.24` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=5` · `fine=20` · `volume=0` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.6` · `resonance=19` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, C → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0012 | 0 | 1 | 0.75 | 0.16 |

**LFOs**

LFO 1 · `lfo0` · `rate=0.95` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0, 0.5), (0.72, 0, 0.5), (0.78, 1, 0.5), (0.835, 0.53, 0.5), (0.91, 0.13, 0.5),
(1, 0, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator1.volume` | `+42` | `false` | `macro0` | `false` |
| `lfo0` | `oscillator2.volume` | `+30` | `false` | `macro0` | `false` |
| `lfo0` | `oscillator2.pitch` | `+14` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Stop | 34 | Recorded pull remains up front | More audible tuned material in the final catch |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 41 | `kParamMode=kSoftSat` · `kParamDrive=22` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=1900` · `kParamGain1=-1.8` · `kParamFreq2=5600` · `kParamGain2=-1.9` |
| `fx2` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=19` · `kParamDelay=10` · `kParamWidth=74` |

Preserve the recorded pull and use only a short room around the extra catch.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Check that stereo is preserved, the source plays from start to end once, and the tuned catch arrives during the end of the pull. The original teeth should remain the most recognizable event.

## Extra objects

### E01 Copper Wobble

**Spinning coin decay**. Separated metallic ticks crowd together and finally become a short rattle. Two ringing bands slip upward as the coin settles, with a last dry contact.

**In the mix.** As a small feature before a drum break or a last-beat pickup. A whole note gives the complete spin-down. A short note gives a loose, dry coin percussion hit.

**Play.** Play MIDI 66 at velocity 86 with a 0.78 s gate, then 0.26 s. Use Rebound 38 as a starting point.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=9` · `fine=21` · `volume=0` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.2` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=5` · `fine=-20` · `volume=0` · `pan=10` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=5` · `fine=7` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.01` · `pan=1` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.63` · `resonance=23` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

C → main FX rack.

A, B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0009 | 0 | 0.87 | 0.24 | 0.085 |
| ENV 2 · `env1` | 0.001 | 0 | 0.46 | 0 | 0.048 |

**LFOs**

LFO 1 · `lfo0` · `rate=1.5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.83, 0.5), (0.035, 0, 0.5), (0.132, 0, 0.5), (0.151, 1, 0.5), (0.174, 0, 0.5),
(0.258, 0, 0.5), (0.277, 0.84, 0.5), (0.296, 0, 0.5), (0.367, 0, 0.5), (0.382, 0.76, 0.5),
(0.399, 0, 0.5), (0.457, 0, 0.5), (0.47, 0.73, 0.5), (0.489, 0, 0.5), (0.534, 0, 0.5),
(0.546, 0.72, 0.5), (0.561, 0, 0.5), (0.601, 0, 0.5), (0.612, 0.64, 0.5), (0.628, 0, 0.5),
(0.659, 0, 0.5), (0.67, 0.57, 0.5), (0.683, 0, 0.5), (0.711, 0, 0.5), (0.72, 0.55, 0.5),
(0.733, 0, 0.5), (0.756, 0, 0.5), (0.765, 0.49, 0.5), (0.776, 0, 0.5), (0.798, 0, 0.5),
(0.806, 0.43, 0.5), (0.816, 0, 0.5), (0.833, 0, 0.5), (0.84, 0.42, 0.5), (0.855, 0, 0.5),
(0.87, 0, 0.5), (0.877, 0.35, 0.5), (0.897, 0, 0.5), (1, 0, 0.5)
```

LFO 2 · `lfo1` · `rate=1.5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0, 0.5), (0.904, 0, 0.5), (0.924, 1, 0.5), (0.955, 0.32, 0.5), (1, 0, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `-28` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `-18` | `false` | None | `false` |
| `lfo0` | `oscillator0.volume` | `+57` | `false` | None | `false` |
| `lfo0` | `oscillator1.volume` | `+45` | `false` | `macro0` | `false` |
| `lfo0` | `oscillator3.volume` | `+33` | `false` | None | `false` |
| `lfo1` | `oscillator2.volume` | `+43` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Rebound | 38 | Narrower duller coin | More upper metallic partial at each rebound |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 44 | `kParamMode=kSoftClip` · `kParamDrive=26` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=2300` · `kParamGain1=-2.1` · `kParamFreq2=5700` · `kParamGain2=-1.7` |
| `fx2` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=15` · `kParamDelay=11` · `kParamWidth=67` |

Keep the table-like stop centered and let the two brighter modes supply apparent travel.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Confirm that contact spacing tightens toward the end, the last stop is audible and the sustained resonance clears with note-off.

### E02 Exit Sign

**Flickering ballast-inspired tone**. An almost stationary low hum has an upper electrical overtone and irregular light fizz. The attraction is the rhythm of the interruptions around a nearly steady pitch.

**In the mix.** Hold under a cold intro or make it the faint sound left behind after a beat cuts. It works as a small tonal signature at the distance of the existing room.

**Play.** Play MIDI 34 for 2.8 s at velocity 76 for the light-hum register. Try MIDI 46 for a higher board-like drone. Compare Flicker 0 and 65.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.39` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=4` · `volume=0` · `pan=2` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.27` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=-13` · `volume=0.18` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.22` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.04` · `pan=-8` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.45` · `resonance=21` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, C, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.038 | 0 | 1.1 | 0.71 | 0.12 |

**LFOs**

LFO 1 · `lfo0` · `rate=0.82` · `mode=Retrig` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0, 0.5), (0.13, 0, 0.5), (0.16, 0.93, 0.5), (0.22, 0.87, 0.5), (0.245, 0, 0.5),
(0.4, 0, 0.5), (0.43, 0.53, 0.5), (0.47, 0.29, 0.5), (0.51, 0.02, 0.5), (0.63, 0, 0.5),
(0.66, 0.82, 0.5), (0.72, 0.59, 0.5), (0.76, 0.8, 0.5), (0.79, 0.04, 0.5), (0.93, 0, 0.5),
(1, 0, 0.5)
```

LFO 2 · `lfo1` · `rate=5` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.125, 0.854, 0.5), (0.25, 1, 0.5), (0.375, 0.854, 0.5), (0.5, 0.5, 0.5),
(0.625, 0.146, 0.5), (0.75, 0, 0.5), (0.875, 0.146, 0.5), (1, 0.5, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator1.volume` | `+54` | `false` | `macro0` | `false` |
| `lfo0` | `oscillator3.volume` | `+39` | `false` | `macro0` | `false` |
| `lfo1` | `oscillator2.fine` | `+12` | `true` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+16` | `false` | None | `false` |
| `macro0` | `oscillator1.warp_amount` | `+19` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Flicker | 51 | Steady soft hum | More of the irregular sputter and pulsing overtone |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 46 | `kParamMode=kAsym` · `kParamDrive=24` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=210` · `kParamGain1=-1.9` · `kParamFreq2=4050` · `kParamGain2=-1.6` |
| `fx2` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=21` · `kParamDelay=16` · `kParamWidth=59` |

Leave the main oscillator nearly dry and keep the strongest fizz subdued so it can sit under a vocal.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The center should remain quiet and stable while the upper layer appears in uneven windows. Check that the dropout leaves a useful pitched trace and the release leaves room for a clean bar line.

### E03 Finger on the Rim

**Rubbed glass sustaining tone**. A sustained, almost pure clear note appears gradually under subtle rubbing noise. A weak overtone pulls into focus when held. The long onset suggests a finger coaxing a ring out of the glass.

**In the mix.** An exposed high stem behind soft synths, or a suspended moment after a melody. Try one note above a chord where a conventional string pad would be too dense.

**Play.** Hold MIDI 69 for 2.1 s at velocity 75, then MIDI 72 at 89. Try 0.2 s taps to hear the small note before it fully catches.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.45` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=6` · `volume=0` · `pan=-13` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.14` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=-6` · `volume=0.1` · `pan=11` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.05` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.59` · `resonance=19` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, C → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.24 | 0 | 0.96 | 0.74 | 0.34 |
| ENV 2 · `env1` | 0.45 | 0 | 0.74 | 0.49 | 0.29 |

**LFOs**

LFO 1 · `lfo0` · `rate=5` · `mode=Retrig` · `beat_sync=false` · `mono=false` · `delay=0.38` · `rise=0.28` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order.

```text
(0, 0.5, 0.5), (0.125, 0.854, 0.5), (0.25, 1, 0.5), (0.375, 0.854, 0.5), (0.5, 0.5, 0.5),
(0.625, 0.146, 0.5), (0.75, 0, 0.5), (0.875, 0.146, 0.5), (1, 0.5, 0.5)
```

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+39` | `false` | None | `false` |
| `lfo0` | `oscillator1.fine` | `+13` | `true` | None | `false` |
| `macro0` | `oscillator3.volume` | `+17` | `false` | None | `false` |
| `macro0` | `oscillator1.warp_amount` | `+18` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Pressure | 25 | Clear glass note with trace surface sound | A rougher upper partial and more audible rubbing |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=660` · `kParamGain1=-1.4` · `kParamFreq2=4350` · `kParamGain2=-1.5` |
| `fx1` | `FXReverb` | 0 | 18 | `kParamType=kHall` · `kParamSize=43` · `kParamDelay=25` · `kParamWidth=85` |

Noisy color should remain faint and late. The dry sine-like body gives the tail a musical center.

**Global.** `master_volume=0.42` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** The ring must grow before the bright halo. Confirm stable pitch in mono and keep the high overtone softer than the main note at Pressure 100.

