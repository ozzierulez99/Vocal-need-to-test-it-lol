# Eleven Song Kits

## Original drum recipes for Serum 2 and serum-mcp

**11 song packs · 59 presets.** Each pack contains an 808, a kick, a backbeat, a hat role and a percussion voice. Four packs add a second layer or an alternate accent. The rage kit includes the kick as a separate preset and uses the 808 as the main impact in its default pattern. A foil scrape and a chain rattle serve as hats in two other kits.

Each kit starts with a one-bar audition grid and notes for how the sounds fit together. The recipes that follow specify the exact synthesis, internal FX and global settings. The listening references describe the aesthetic and production ideas. All patch designs and patterns are original.

**Verification.** The recipes were checked against the supplied *Serum Sound Design Standard*, serum-mcp 0.1.0 snapshot `eada85a87f529e39f0c735d403c1067e00bbcc6c`. They use Tier 1 features and factory assets. Native generation, plugin loading and listening tests are pending. Ten patches use a per-note custom LFO curve whose audible timing should be confirmed on the installed build. The note grids and the preset settings are ready for a compiler to transcribe separately.

**[Red Light kit](#12-tinted-tail-lights) · [Bonus sounds](#bonus-sounds)**

## Kit index

| Kit | Style | BPM | Design focus |
| --- | --- | --- | --- |
| [01 Snow Glass](#01-snow-glass) | Icy early cloud rap | 132 | Icy thud with a delayed bass bed |
| [02 Arcade Carpet](#02-arcade-carpet) | Ripsquad and plugg bounce | 148 | Pocket bass and a purpose-built snare–clap stack |
| [03 Red Corridor](#03-red-corridor) | Kickless rage and heavy trap | 154 | 808-led impact with a paired-kick hook option |
| [04 Static Organ](#04-static-organ) | Glitch cloud and object percussion | 142 | Foil in the hat slot and a paper backbeat |
| [05 UV Steps](#05-uv-steps) | Four-on-the-floor trance pop | 136 | Four-on-the-floor kick and offbeat 808 |
| [06 Afterhours Platform](#06-afterhours-platform) | Skippy two-step and garage-pop | 134 | Two-step kick with hand-set subdivision offsets |
| [07 Service Entrance](#07-service-entrance) | Post-punk and guitar-led rap | 122 | Dry guitar kit with an amp-edged 808 |
| [08 Copper Procession](#08-copper-procession) | Martial industrial cloud | 124 | Martial ruff, chain hat and dark shared room |
| [09 Blue Sodium](#09-blue-sodium) | Weightless melodic rap and ambient pop | 116 | Soft breaths and widely spaced melodic hits |
| [10 No Return](#10-no-return) | Sliding 808, drill-adjacent dark trap | 144 | Narrow moving bass with a skip and a rise |
| [11 Fault Line](#11-fault-line) | Fast breaks and clipped digital drums | 168 | Fast synthetic break with velocity-shaped ghosts |
| [12 Tinted Tail Lights](#12-tinted-tail-lights) | Red Light-era melodic trap | 144 | Red Light pocket with a staggered kick and two quiet accents |

## How to audition a kit

- Put each preset on its own Serum 2 instance. The patterns are one bar of 4/4 at the listed BPM. Play the grid straight before adding any groove. In `step/note/velocity/gate`, the step is 1–16, the note is a MIDI number, the velocity is 1–127 and the gate is milliseconds. Steps 1, 5, 9 and 13 are the starts of the four beats. `9+12/60/75/145` means MIDI 60 starts 12 ms after step 9 at velocity 75 and holds for 145 ms. A minus sign before the offset starts the note early. A dash is a resting lane. Some FX or soft releases ring into the next bar. The deliberate offsets supply the groove, especially in *Afterhours Platform*. [Ableton’s reference on timing and velocity in grooves](https://www.ableton.com/en/manual/using-grooves/)
- A stated frequency is the nominal equal-tempered frequency of the settled main tone at A440, after static transposition. This identifies pitch ownership between kick and bass. The perceptual center of an inharmonic or clipped hit depends on its transient and overtones. Matrix depth is a signed control value. Gate plus amp release is a nominal timing budget and the tail needs audio inspection, particularly after compression, saturation or reverb.
- The relative mix suggestions are starting points for a single kit audition. Match sample peaks on representative rendered hits, then set the balance by ear in a bar of context. The printed ranges are dB below the named anchor, not conversions from `master_volume`. For an optional layer, measure it at the prescribed velocity so the trim does not accidentally favor the doubled backbeat. Aim to leave a few dB of peak room on the drum bus through the loudest bars before comparing the original balance and finished mix. [iZotope on gain staging](https://izotope.com/community/blog/gain-staging-what-it-is-and-how-to-do-it)

## Research translated into the kits

| Observation | What changed in the designs | Sources |
| --- | --- | --- |
| A bass-drum attack and the stable low tail do different work. The TR-808 circuit has a brief early frequency change and a separate slower pitch behavior. Kick and bass summation also depends on their overlap and phase. | *Red Corridor* builds the main impact into the bass and offers a lower-impact mode for the separate kick. *UV Steps* leaves the 808 an offbeat pocket. *Snow Glass* and *Blue Sodium* use a soft bass onset behind the kick. Pulse timing is specified at the song level so the solution survives preset compilation. | [Werner, Abel and Smith’s TR-808 bass drum analysis](https://www.dafx.de/paper-archive/2014/dafx14_kurt_james_werner_a_physically_informed%2C_ci.pdf) · [Practical bass drum synthesis](https://www.soundonsound.com/techniques/practical-bass-drum-synthesis) · [Mike Senior on kick and bass](https://www.soundonsound.com/techniques/mix-tips-kick-bass) · [Phase and layered sounds](https://www.soundonsound.com/techniques/phase-demystified) |
| A snare can get its center from damped head modes and its brightness from a separate noise envelope. A clap can suggest multiple contacts and late energy. Layered percussion can use center and sides for different jobs. | *Arcade Carpet* uses a body-first snap and a higher, quieter clap that arrives 12 ms later. *Copper Procession* and *UV Steps* put several noise bursts inside one note. A narrow dry snare stays intelligible when neighboring effects have width. | [Gordon Reid on snare synthesis](https://www.soundonsound.com/techniques/synthesizing-drums-snare-drum) · [TR-808 handclap circuit notes](https://www.firstpr.com.au/rwi/tr-808/TR-808-Sound-Mods.pdf#page=2) · [Sound On Sound on center and side roles in drum layering](https://www.soundonsound.com/techniques/creative-m-s-techniques) |
| Transient shape, spectral placement and playing dynamics help hats and snares share the top of a mix. Shuffled and ghosted subdivisions can carry momentum while the backbeat stays stable. | The busy hats generally have shorter gates and less energy in the snare’s presence band. *Afterhours Platform* offsets the weak sixteenths explicitly. *Fault Line* changes the snare’s wire level with velocity and uses short hats and quiet snare ghosts to make a synthetic break breathe. | [Practical cymbal synthesis](https://www.soundonsound.com/techniques/practical-cymbal-synthesis) · [Sound On Sound on cymbal and drum EQ](https://www.soundonsound.com/techniques/mixing-multitracked-drums) · [MusicRadar on 2-step](https://www.musicradar.com/how-to/uk-garage-tutorial) · [MusicRadar on MIDI accents and ghosts](https://www.musicradar.com/tutorials/music-production-tutorials/midi-drums-program-drum-week) |
| Event spacing and the decay of separately excited modes influence how the ear identifies material. Distortion and compression can bring these details forward or blur them depending on where they sit in the chain. | *Static Organ* gives paper, foil and relay different event shapes so they keep different jobs even at low levels. *Service Entrance* matches short room dimensions across its synthetic acoustic drums. Hard clipping is reserved for kits where the grit is part of the attack, and parallel compression is used where the dry shell or beater needs room to speak. | [Perry Cook’s physically informed percussion research](https://soundlab.cs.princeton.edu/publications/) · [Turchet et al. on footsteps and surfaces](https://dafx10.iem.at/proceedings/papers/TurchetSerafinDimitrovNordahl_DAFx10_P50.pdf) · [Sound On Sound, Drum Compression](https://www.soundonsound.com/techniques/drum-compression) |

## Compiler handoff

- Use a fresh initialized fixture for each recipe. Use its preset name and sound description as `name` and `description`. The two-digit kit number and role suffix are file organization labels. The physical slots are A=0, B=1, C=2, Noise=3 and Sub=4, with Filter 1 at index 0. Preserve the off slots. Use only the listed envelopes, LFOs, matrix routes, macros and serial FX. Leave other voice, envelope curve, warp lane and bus settings at initialized defaults. The audition grids give musical inputs and do not translate into any preset arpeggiator.
- `analog_basic` means factory `Analog/Basic Shapes.wav` at `table_position=0`, the intended first-frame sine. Verify the actual installed waveform. Other sound sources are factory **White**, **Pink** and **Brown** noise, and the built-in Sub `triangle`. Every reverb here uses a built-in mode. [Xfer Serum 2 Manual](https://xferrecords.com/web-manual/serum-2/welcome) · [Basic Shapes first-frame reference](https://bpmlab.io/guides/serum-sound-design-basics)
- An oscillator’s `filter_routing=master` bypasses the voice filter and feeds the conventional main FX path. `filter` includes the active voice filter on that path. All effects are serial on rack 0. Preserve exact FX order and each effect’s one wet value where shown. Leave the EQ band types and resonance at fixture defaults. The supplied client FX schema accepts numeric and string values, while free-time delay needs a Boolean. These kits get discrete extra contacts from oscillator envelopes or custom LFOs and reflections from built-in reverb predelay.
- Envelope attack, hold, decay and release are seconds, sustain is 0–1. Filter cutoff, oscillator level, warp amount, detune and master volume are normalized 0–1. Filter resonance and drive are 0–100, stereo 50 is neutral, pan runs −50 to +50, and oscillator fine is approximately cents. FX wet is 0–100, compressor threshold is normalized, attack and release use ms and makeup is a gain factor. Reverb predelay uses ms. Chorus delay and depth are approximate ms. Flanger and chorus rate values are nominal. Modulation depth is signed; use the explicit polarity and auxiliary flags. Set gains shown as zero exactly, since envelope and LFO routes deliberately lift those oscillators during the hit.
- LFO curves have the exact listed coordinate and tension values. `mode=Envelope`, `beat_sync=false` and `mono=false` request a free-time single traversal on each note. Treat the numeric rate as nominal for these Envelope-mode patches and check the audible landmarks with the installed tools. Inspect `list_parameters()` and the installed generation schema before compiling, then read back the slots, values, mod matrix, FX order and enabled states. In *Red Corridor*, verify the Impact macro while the envelopes are active. In *No Return*, verify always-portamento under separated and overlapping notes. [serum-mcp parameter reference](https://github.com/Celian-mrc/serum-mcp/blob/main/docs/PARAMETER_SCHEMA.md)

## Release checks

1. **Render kick and 808 alone, then together.** Check the settled note against the intended root and compare the pair over several repeated starts, in mono and on small speakers. Verify the dry strike first, then restore the finished FX. If the same pairing sometimes loses low weight or gains an unwanted peak, confirm note gates and trim first. Compare the written offset against small shifts on both sides, with the pitch and patches unchanged. Keep the offset that stays consistent across the sequence. Initial oscillator phase has no explicit recipe setting in the supplied interface.
2. **Listen to the whole top end.** Audition the loud backbeat, hats and percussion together at equal overall level, then mute the hat or the optional clap briefly. The backbeat should remain recognizable in mono. Ghost hats and foley should give the groove movement without becoming a second backbeat. Use the listed layer level and timing as the starting point, then check alternate accents.
3. **Verify processing under real repetition.** Try low, typical and loud velocities, short and long gates, consecutive hits and macro endpoints. Check that clipping or drive shapes the intended hit inside the patch and that summed output still has headroom. Verify wet tails at bar boundaries and comparison levels against the song’s synths, guitars or vocals. Render the core kit, the densest section and the transition as separate tests.

## 01 Snow Glass

**Icy early cloud rap · 132 BPM**

A felt-covered kick, a long pure sub and a brittle wire hit in a narrow field. The tiny bell appears in gaps like one bright point in an otherwise fogged arrangement.

[Eversince label credits](https://year0001.com/yr0014) · [Early-era contrast in the EXETER review](https://pitchfork.com/reviews/albums/bladee-exeter/)

**Kick and 808.** The kick settles near MIDI 33 (55 Hz) and drops away quickly. The 808 settles at MIDI 29 (43.65 Hz) in the demo. Its opening is deliberately soft. On beat 1 the 808 starts 58 ms after the kick. The second kick hits a gap in the bass.

**Hat and backbeat.** The snare owns the central body and upper-mid wire. The closed hat is short, softly filtered and mostly heard between the snare strokes. Use the quiet hat tick on beat 3 to check the overlap.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Keeps the kick’s upper edge rounded. |
| Kick + hat | Uses a dim kick tick, leaving the brighter subdivision to the hat. |
| Kick + perc | Alternates low strike and high bell. |
| 808 + snare | Gives the sub one stable center under the wire. |
| 808 + hat | Separates a held pitch from the small noise accents. |
| 808 + perc | Stays clear with a two-octave-plus gap, and the bell follows the song key. |
| Snare + perc | Keeps bell attacks out of the backbeat. |
| Hat + perc | Drops the hat on the bell step. |

**Arrangement.** The verse can use only 808, backbeat and a few hats. Add both kicks and the high bell for the hook. Use the same snare buildup in both sections.

**Starting balance.** Anchor the felt kick. Start the 808 around 1–3 dB below it, wire snare 2–4 dB below and flurry hat 9–13 dB below. Set the glass 10–14 dB below. Raise the smallest note in its own gap before raising the entire top end.

**Kit check.** Check 12 repetitions of the beat-1 pair in mono. The soft bass entry should remain audible as a continuation of the kick, and the bell must stay audible at low monitoring volume.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Snow Glass Felt Heel](#01-k-snow-glass-felt-heel) | `1/33/108/150` · `10/33/96/150` |
| 808 | [Snow Glass 808](#01-b-snow-glass-808) | `1+58/29/102/640` · `12/32/96/420` |
| Backbeat | [Snow Glass Wire](#01-s-snow-glass-wire) | `9/56/105/190` |
| Hat role | [Snow Glass Flurry](#01-h-snow-glass-flurry) | `3/65/82/66` · `5/65/73/66` · `7/65/84/66` · `9+9/65/42/58` · `13/65/77/64` · `15/65/68/58` |
| Percussion | [Snow Glass Key](#01-p-snow-glass-key) | `11/65/76/410` |

### 01-B Snow Glass 808

**Soft sustained 808**. Clean root with a faint upper octave that decays first. Its soft start is designed to follow the kick.

**Play.** MIDI 29–36. Demo root 29, gate 640 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.8` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.45` · `resonance=10` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.014 | 0 | 0.93 | 0.21 | 0.075 |
| ENV 2 · `env1` | 0.001 | 0 | 0.036 | 0 | 0.01 |
| ENV 3 · `env2` | 0.009 | 0 | 0.22 | 0 | 0.04 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+9` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+16` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 43 | `kParamMode=kTapeSat` · `kParamDrive=18` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=280` · `kParamGain1=-1.8` · `kParamFreq2=1800` · `kParamGain2=-0.9` |

Gentle tape gives phone playback some pitch without turning the upper octave into a kick layer.

**Global.** `master_volume=0.52` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Measure the settled root after the brief pitch contour.

### 01-K Snow Glass Felt Heel

**Soft kick**. A compact falling body and a quiet damped upper partial, with a little more sound above the range of the settled bass.

**Play.** MIDI 33, gate 150 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.75` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=2` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.48` · `resonance=8` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0035 | 0 | 0.114 | 0 | 0.02 |
| ENV 2 · `env1` | 0.001 | 0 | 0.031 | 0 | 0.01 |
| ENV 3 · `env2` | 0.001 | 0 | 0.023 | 0 | 0.01 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+21` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+21` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 43 | `kParamMode=kSoftSat` · `kParamDrive=19` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=280` · `kParamGain1=-1.9` · `kParamFreq2=2870` · `kParamGain2=-1.3` |

The EQ leaves space in the kick for the snare wire.

**Global.** `master_volume=0.54` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Listen for a small felt strike, then check its merger with the delayed sub.

### 01-S Snow Glass Wire

**Narrow wire snare**. Two quick head tones under a gauzy pink-noise wire. The tail is close and dark.

**Play.** MIDI 56, gate 190 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=1` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=5` · `fine=18` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.45` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.58` · `resonance=14` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0018 | 0 | 0.155 | 0 | 0.032 |
| ENV 2 · `env1` | 0.001 | 0 | 0.082 | 0 | 0.015 |
| ENV 3 · `env2` | 0.001 | 0 | 0.031 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+38` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+24` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+14` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXComp` | 0 | 60 | `kParamThresh=0.44` · `kParamRatio=2.6` · `kParamAttack=9` · `kParamRelease=69` · `kParamMakeup=1` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=490` · `kParamGain1=-2` · `kParamFreq2=4870` · `kParamGain2=-1` |
| `fx2` | `FXReverb` | 0 | 7 | `kParamType=kVintage` · `kParamSize=16` · `kParamDelay=12` · `kParamWidth=57` |

Parallel compression carries the shell and the small room catches the edge.

**Global.** `master_volume=0.51` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The center knock should survive under a bright pad and at velocity 65.

### 01-H Snow Glass Flurry

**Damped closed hat**. A low-level wash of filtered pink noise with a softened onset and mild note-to-note pan.

**Play.** MIDI 65, gate 66 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.49` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.62` · `resonance=8` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0028 | 0 | 0.052 | 0 | 0.016 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `oscillator3.volume` | `+21` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+8` | `true` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 36 | `kParamMode=kTapeSat` · `kParamDrive=15` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3600` · `kParamGain1=-1.6` · `kParamFreq2=8500` · `kParamGain2=-1.2` |

Put the apparent brightness above the wire and keep the tail dry.

**Global.** `master_volume=0.48` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** Quiet backbeat coincidence should lift the edge of the wire without turning it into a hard snare.

### 01-P Snow Glass Key

**Pitched glass accent**. A stable tuned note and a much shorter uneven partial. Its audible room starts after the dry contact.

**Play.** MIDI 65–73. Demo 65, gate 410 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.36` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=3` · `fine=21` · `volume=0` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.31 | 0 | 0.086 |
| ENV 2 · `env1` | 0.001 | 0 | 0.056 | 0 | 0.014 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+33` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+20` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Halo | 18 | Close glass | More stereo tail |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=2350` · `kParamGain1=-1.5` · `kParamFreq2=6900` · `kParamGain2=0.9` |
| `fx1` | `FXReverb` | 0 | 10 | `kParamType=kHall` · `kParamSize=28` · `kParamDelay=22` · `kParamWidth=78` |

Let the room open beyond the narrow snare without hardening the front.

**Global.** `master_volume=0.46` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Check the note agrees with the bass key and remains a single accent at low volume.

## 02 Arcade Carpet

**Ripsquad and plugg bounce · 148 BPM**

A fast elastic bass with a low, short kick, a dry finger-snap center and a loose bright clap around it. A hollow wooden accent makes one little rhythmic answer.

[Icedancer and Ripsquad](https://index.year0001.com/article/icedancer) · [The Fool](https://index.year0001.com/article/the-fool) · [MexikoDro on the Atlanta plugg lineage](https://pitchfork.com/thepitch/an-interview-with-mexikodro/)

**Kick and 808.** The kick settles at MIDI 36 (65.41 Hz). The 808 is demoed at MIDI 31 (49 Hz), with shorter note gates and a fast release. Start it 43 ms after kicking on beat 1. Keep that kick and the accent kick at step 12 ahead of the next bass entry.

**Hat and backbeat.** The snare provides the first central contact. The companion clap is thinner, wider, starts 12 ms later and plays at velocity 75. The closed hat is a short high noise burst. A quieter hat near the backbeat allows the clap’s noise cluster to finish the backbeat.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Keeps the kick dry and soft above the body. |
| Kick + hat | Gives upper articulation to the hat. |
| Kick + perc | Avoids shared accents. |
| 808 + snare | Places the octave flick below the clap wire. |
| 808 + hat | Leaves a quiet edge on bass onsets. |
| 808 + perc | Separates the tuned octave and damped wooden knocks. |
| Snare + perc | Uses the wood as an answer. |
| Hat + perc | Thins the grid on the wood hit. |
| Additional voice | The companion clap adds sides and tail to the snare, stays out of the kick and bass onsets, and sits above the wood ring. |

**Arrangement.** Use the snare alone in verses. Add the companion clap on the hook backbeat, and add the final softer hat as a pickup.

**Starting balance.** Anchor the kick. Start the 808 and snap 1–3 dB below it, and the hat and wood 8–12 dB below. Measure Side Clap separately at its prescribed velocity and aim for roughly 7–10 dB below Thumb Snap. Compare the combined hit in mono at a similar overall level.

**Kit check.** A/B snare alone and snare plus clap at matched gain. The center must stay defined in mono. If a second separate strike dominates, test the layer muted and then compare 8, 12 and 16 ms around the specified 12 ms starting point.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Arcade Carpet Heel](#02-k-arcade-carpet-heel) | `1/36/110/110` · `12/36/100/110` |
| 808 | [Arcade Carpet Rubber 808](#02-b-arcade-carpet-rubber-808) | `1+43/31/100/240` · `7/34/93/271` · `14/31/95/200` |
| Backbeat | [Arcade Carpet Thumb Snap](#02-s-arcade-carpet-thumb-snap) | `9/57/110/118` |
| Clap layer | [Arcade Carpet Side Clap](#02-c-arcade-carpet-side-clap) | `9+12/60/75/145` |
| Hat role | [Arcade Carpet Pin](#02-h-arcade-carpet-pin) | `3/67/83/52` · `5/67/61/48` · `7+9/67/73/46` · `10/67/48/42` · `13/67/83/50` · `15/67/76/50` · `16/67/56/40` |
| Percussion | [Arcade Carpet Hollow Button](#02-p-arcade-carpet-hollow-button) | `6/67/87/120` |

### 02-B Arcade Carpet Rubber 808

**Short plugg 808**. Triangle root with a small short octave yip, intended to leave a clear pocket after each gate.

**Play.** MIDI 29–39. Demo root 31, gate 220–280 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.24` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=triangle` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.75` · `pan=0` · `filter_routing=master` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.53` · `resonance=12` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Sub → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.31 | 0.16 | 0.045 |
| ENV 2 · `env1` | 0.001 | 0 | 0.037 | 0 | 0.01 |
| ENV 3 · `env2` | 0.002 | 0 | 0.09 | 0 | 0.018 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator4.pitch` | `+15` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+22` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 51 | `kParamMode=kSoftClip` · `kParamDrive=27` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=255` · `kParamGain1=-1.9` · `kParamFreq2=1300` · `kParamGain2=1` |

A little soft clip firms the small-speaker root and the dry tail stays short.

**Global.** `master_volume=0.51` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The low note stays legible at 170 ms and has a clean ending.

### 02-K Arcade Carpet Heel

**Fast bounce kick**. A small centered thud with a rising sense of attack from pitch falling into a brief body.

**Play.** MIDI 36, gate 110 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.78` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.57` · `resonance=11` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0017 | 0 | 0.086 | 0 | 0.014 |
| ENV 2 · `env1` | 0.0007 | 0 | 0.026 | 0 | 0.007 |
| ENV 3 · `env2` | 0.0007 | 0 | 0.008 | 0 | 0.006 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+32` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+17` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 56 | `kParamMode=kSoftClip` · `kParamDrive=24` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=295` · `kParamGain1=-1.8` · `kParamFreq2=3200` · `kParamGain2=-1.6` |

Keep the beater short and the kick bright only in the lower midrange.

**Global.** `master_volume=0.52` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The hit should feel compact on step 12 and finish before step 14 bass.

### 02-S Arcade Carpet Thumb Snap

**Snare center**. A low round mode and a narrow upper contact with only a trace of noise. This supplies the clap’s center.

**Play.** MIDI 57, gate 118 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=18` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.6` · `resonance=14` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.001 | 0 | 0.092 | 0 | 0.019 |
| ENV 2 · `env1` | 0.001 | 0 | 0.066 | 0 | 0.013 |
| ENV 3 · `env2` | 0.0005 | 0 | 0.017 | 0 | 0.008 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+51` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+27` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+30` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 54 | `kParamMode=kSoftSat` · `kParamDrive=28` |
| `fx1` | `FXComp` | 0 | 63 | `kParamThresh=0.43` · `kParamRatio=2.8` · `kParamAttack=7` · `kParamRelease=55` · `kParamMakeup=1` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=480` · `kParamGain1=-1.6` · `kParamFreq2=4700` · `kParamGain2=-1.5` |

Leave the snare central and out of the clap’s brightest band.

**Global.** `master_volume=0.53` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Snare alone should still sound complete. Add the companion at the default offset and check one larger hit.

### 02-C Arcade Carpet Side Clap

**Additive clap layer**. Thin three-part upper noise on a short tail with a predelayed stereo reflection. Its level is set for a layer over Thumb Snap.

**Play.** MIDI 60, gate 145 ms, velocity 75, start 12 ms after S.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.09` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.69` · `resonance=18` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0027 | 0 | 0.104 | 0 | 0.028 |

**LFOs**

LFO 1 · `lfo0` · `rate=20` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.83, 0.5), (0.09, 0.45, 0.5), (0.15, 0, 0.5), (0.23, 0, 0.5), (0.27, 0.65, 0.5), (0.36, 0.23, 0.5), (0.42, 0, 0.5), (0.53, 0, 0.5), (0.58, 0.58, 0.5), (0.77, 0.13, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+49` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+14` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 42 | `kParamMode=kSoftClip` · `kParamDrive=24` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=850` · `kParamGain1=-2.7` · `kParamFreq2=5700` · `kParamGain2=0.9` |
| `fx2` | `FXReverb` | 0 | 16 | `kParamType=kVintage` · `kParamSize=22` · `kParamDelay=16` · `kParamWidth=90` |

Keep the room more audible proportionally than on the snare and let its dry body peak lower.

**Global.** `master_volume=0.38` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Hear one central snap with wider edges. The center should carry the transient in mono.

### 02-H Arcade Carpet Pin

**Fast closed hat**. Bright narrow-tick noise with a short folded upper contact. Velocity lifts the noise more than the metal.

**Play.** MIDI 67, gate 54 ms, use 40 ms for doubled tails.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=8` · `fine=19` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.24` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.51` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.72` · `resonance=8` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.001 | 0 | 0.034 | 0 | 0.01 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.011 | 0 | 0.006 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+23` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+21` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=4800` · `kParamGain1=-2.4` · `kParamFreq2=10000` · `kParamGain2=1` |
| `fx1` | `FXDistortion` | 0 | 28 | `kParamMode=kSoftSat` · `kParamDrive=18` |

Leave a high tick and trim the area where the layered backbeat needs to read.

**Global.** `master_volume=0.48` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Rolls should read at low velocity while leaving the snare-clap stack in front.

### 02-P Arcade Carpet Hollow Button

**Wood percussion**. Two damped resonances fizz briefly into a hollow tap. It sits lower and lasts longer than the hat.

**Play.** MIDI 63–69. Demo 67, gate 120 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=7` · `fine=9` · `volume=0.39` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=4` · `fine=-32` · `volume=0` · `pan=6` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0015 | 0 | 0.093 | 0 | 0.021 |
| ENV 2 · `env1` | 0.0007 | 0 | 0.027 | 0 | 0.009 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+35` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 47 | `kParamMode=kTapeSat` · `kParamDrive=27` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=630` · `kParamGain1=-1.1` · `kParamFreq2=2600` · `kParamGain2=0.8` |

Keep the wooden taps dry so a quiet answer survives against the hi-hat.

**Global.** `master_volume=0.47` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The low mode should feel wooden and comfortably below the bright clap band.

## 03 Red Corridor

**Kickless rage and heavy trap · 154 BPM**

A clipped 808 is the primary impact. A thin kick is included for switchups. The backbeat is dry steel, the hat is short enough to run into doubles, and the spring-like percussion is saved for gaps.

[Cold Visions review](https://pitchfork.com/reviews/albums/bladee-cold-visions/) · [F1LTHY profile](https://www.image-line.com/artists/f1lthy) · [Working on Dying credits](https://index.year0001.com/article/working-on-dying)

**Kick and 808.** Default verse uses the self-punching 808 alone with Impact at 75. Its quick harmonic transient and root both trigger on the same note. The optional kick is a high-punch short layer (body around 87 Hz at MIDI 41). In the paired hook test set Impact to 18 and place the 808 45 ms after the kick.

**Hat and backbeat.** The backbeat gets an upper-mid crack and a compact center. The hat gets a much higher band and short dry decay. Remove the hat on the backbeat by default.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Dials back kick click to leave room for the sharp crack. |
| Kick + hat | Uses a momentary beater against thin noise. |
| Kick + perc | Saves spring motion for bass gaps or the bar line. |
| 808 + snare | Keeps the clipped bass brighter on the front and quieter in the upper mids during the snare. |
| 808 + hat | Gives high subdivision to the hat alone. |
| 808 + perc | Leaves the tonal sweeps in separate bars or short gaps. |
| Snare + perc | Keeps high, moving metal off the crack. |
| Hat + perc | Deletes a roll on the spring hit. |

**Arrangement.** Verse uses the default grid and no kick lane. For the hook add the hook kick lane at steps 1 and 11 and change the bass to 1+45, 6 and 11+45, with the same pitches and gates as the grid.

**Starting balance.** In the kickless verse use the 808 strike as the reference, with the snare roughly 1–3 dB lower, hat 9–13 dB lower and spring 7–11 dB lower. In the paired hook let the kick supply the first peak. Trim the 808 at Impact 18 until the paired bar peaks close to the kickless bar.

**Kit check.** Compare kickless and paired versions at similar peak level. In the paired version success is a single low-end gesture on first hearing and two separate tails under solo inspection.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Red Corridor Skin Kick](#03-k-red-corridor-skin-kick) | — |
| 808 | [Red Corridor Hammer 808](#03-b-red-corridor-hammer-808) | `1/29/110/326` · `6/29/103/204` · `11/34/109/275` |
| Backbeat | [Red Corridor Steel Snare](#03-s-red-corridor-steel-snare) | `9/57/110/145` |
| Hat role | [Red Corridor Staple](#03-h-red-corridor-staple) | `3/69/85/48` · `4/69/62/42` · `7/68/78/44` · `8-8/70/51/39` · `12/69/70/42` · `13/70/85/46` · `14/72/61/37` |
| Percussion | [Red Corridor Spring](#03-p-red-corridor-spring) | `15/62/89/205` |

**Hook low-end substitute.** Keep the other lanes, set the 808’s Impact macro to 18 and use these low lanes.

| Role | Step / MIDI note / velocity / gate ms |
| --- | --- |
| Kick | `1/41/110/95` · `11/41/106/95` |
| 808 | `1+45/29/110/326` · `6/29/103/204` · `11+45/34/109/275` |

### 03-B Red Corridor Hammer 808

**808 that supplies the kick**. A hard pitch strike and a folding octave over a steady root. Impact scales the pitch transient and the separately enveloped upper layer.

**Play.** MIDI 28–36. Demo root 29. Impact 75 for kickless, 18 with the kick.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.83` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=fold` · `warp_amount=0.3` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.72 | 0.26 | 0.056 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.042 | 0 | 0.01 |
| ENV 3 · `env2` | 0.0008 | 0 | 0.106 | 0 | 0.018 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+40` | `false` | `macro0` | `false` |
| `env2` | `oscillator1.volume` | `+35` | `false` | `macro0` | `false` |
| `env2` | `oscillator1.warp_amount` | `+24` | `false` | `macro0` | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Impact | 75 | Small tuned onset and little folded octave | Larger pitch hit and louder folded octave |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 67 | `kParamMode=kHardClip` · `kParamDrive=65` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=335` · `kParamGain1=-2.2` · `kParamFreq2=3100` · `kParamGain2=-2` |
| `fx2` | `FXComp` | 0 | 66 | `kParamThresh=0.47` · `kParamRatio=3.1` · `kParamAttack=13` · `kParamRelease=81` · `kParamMakeup=1` |

The upper voice provides more strike under hard clipping, while the main oscillator remains the root.

**Global.** `master_volume=0.43` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check both modes on repeated notes, and confirm the harmonic strike shrinks at the lower macro while the root remains.

### 03-K Red Corridor Skin Kick

**Optional kick for paired hook**. Very short pitched body and a band-limited front. Acts as the stronger replacement transient when the 808’s Impact is lowered.

**Play.** MIDI 41, gate 95 ms. Hook-only lane.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.71` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.6` · `resonance=14` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0012 | 0 | 0.07 | 0 | 0.013 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.023 | 0 | 0.007 |
| ENV 3 · `env2` | 0.0005 | 0 | 0.01 | 0 | 0.007 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+30` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+19` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 61 | `kParamMode=kHardClip` · `kParamDrive=48` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=205` · `kParamGain1=-2.7` · `kParamFreq2=3600` · `kParamGain2=-1.8` |

Keep the shortest envelope of the low-end pair and shave the abrasive upper band ahead of the snare.

**Global.** `master_volume=0.48` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check with the 808 entering 45 ms later at Impact 18, and test a small range of offsets.

### 03-S Red Corridor Steel Snare

**Cracking trap snare**. A short two-mode shell under a rush of band-passed white noise. Strong intentional clipping makes the snare stand up to the 808.

**Play.** MIDI 57, gate 145 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=7` · `fine=25` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.5` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.65` · `resonance=22` · `drive=8` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0009 | 0 | 0.123 | 0 | 0.026 |
| ENV 2 · `env1` | 0.001 | 0 | 0.064 | 0 | 0.013 |
| ENV 3 · `env2` | 0.0005 | 0 | 0.022 | 0 | 0.008 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+46` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+34` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+15` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 65 | `kParamMode=kHardClip` · `kParamDrive=56` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=505` · `kParamGain1=-2.1` · `kParamFreq2=3550` · `kParamGain2=1.4` |
| `fx2` | `FXComp` | 0 | 71 | `kParamThresh=0.43` · `kParamRatio=4` · `kParamAttack=7` · `kParamRelease=62` · `kParamMakeup=1` |

Keep the crunch close and preserve separation from the short hats.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Dry onset must project over the bass, with the wire finished ahead of the next roll.

### 03-H Red Corridor Staple

**Roll hat**. Thin white band over one almost instantaneous folded tone. It is compact enough for a rush of short notes.

**Play.** MIDI 67–72. Demo 69, gate 38–54 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=7` · `fine=-15` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.36` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.45` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.72` · `resonance=8` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0009 | 0 | 0.036 | 0 | 0.013 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.012 | 0 | 0.007 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+28` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+20` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+7` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 42 | `kParamMode=kSoftClip` · `kParamDrive=29` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3400` · `kParamGain1=-2.5` · `kParamFreq2=10500` · `kParamGain2=0.8` |

The hat peak is compact and the middle of the spectrum stays clear of the backbeat.

**Global.** `master_volume=0.47` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Set quiet doubles below the snare, and test the loudest pitch on small speakers.

### 03-P Red Corridor Spring

**Industrial transition percussion**. Bent upper tone rises into an unstable descending second contact. Short modulated flanging suggests vibrating metal.

**Play.** MIDI 58–65. Demo 62, gate 205 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=5` · `fine=16` · `volume=0.4` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.28` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=0` · `fine=-27` · `volume=0` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.34` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.59` · `resonance=21` · `drive=9` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0015 | 0 | 0.172 | 0 | 0.028 |
| ENV 2 · `env1` | 0.001 | 0 | 0.073 | 0 | 0.014 |
| ENV 3 · `env2` | 0.006 | 0 | 0.06 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `-27` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+37` | `false` | None | `false` |
| `env2` | `oscillator1.pitch` | `+31` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXFlanger` | 0 | 24 | `kParamRate=0.63` · `kParamDepth=24` · `kParamFeedback=18` · `kParamWidth=105` |
| `fx1` | `FXDistortion` | 0 | 53 | `kParamMode=kAsym` · `kParamDrive=46` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=3500` · `kParamGain1=-2.4` · `kParamFreq2=9000` · `kParamGain2=-1.6` |

The flanger precedes cutting and drive. This keeps the metallic tail close to the sound of the other drums.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Spring should cut across a gap with a strong front and no whistle left beyond the next downbeat.

## 04 Static Organ

**Glitch cloud and object percussion · 142 BPM**

A low soft throb, a dull paper contact for the backbeat, and a curled foil scrape in the hat slot. One relay chirp sits in the gaps and acts as a change in lighting.

[EXETER review](https://pitchfork.com/reviews/albums/bladee-exeter/) · [Spiderr review](https://pitchfork.com/reviews/albums/bladee-spiderr/) · [Modal and contact models for footsteps](https://dafx10.iem.at/proceedings/papers/TurchetSerafinDimitrovNordahl_DAFx10_P50.pdf)

**Kick and 808.** One kick drops to MIDI 34 (58.27 Hz) and stays short. The rounded 808 root is MIDI 29 (43.65 Hz) in the grid. Beat 1 bass begins 73 ms after the kick. Elsewhere they mostly alternate.

**Hat and backbeat.** The snare has a visible single center, with a smaller second contact inside the note. Filtered foil takes the hat lane and has a softened two-part scrape with no added bright metal oscillator. Leave gaps around the snare’s two contacts.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Keeps low head noise below the paper contact. |
| Kick + hat | Leaves the broad top of the kick empty for the foil. |
| Kick + perc | Uses the high relay chirp in free space. |
| 808 + snare | Places the paper above the rounded sub. |
| 808 + hat | Uses foil accents as the main movement over held bass. |
| 808 + perc | Avoids coincident pitch sweeps. |
| Snare + perc | Leaves the relay away from paper. |
| Hat + perc | Removes a foil strike to make that chirp read. |

**Arrangement.** Start with kick, bass and dry paper. Add foil in the verse as the hat line. Use the relay chirp at one structural turn instead of triggering it every bar.

**Starting balance.** Anchor the stomp. Start bass around 1–3 dB below it, paper 3–5 dB below, foil 9–13 dB below and relay 9–12 dB below. Use the foil as the moving part of the kit and keep the relay as a discrete accent.

**Kit check.** First verify two audible skirt contacts from the backbeat and foil curves, then lower monitors and make sure the hat role still marks the rhythm. Check mono with the relay reflection at stock settings.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Static Organ Damp Stomp](#04-k-static-organ-damp-stomp) | `1/34/103/160` · `10/34/94/145` |
| 808 | [Static Organ Damped 808](#04-b-static-organ-damped-808) | `1+73/29/101/535` · `12/32/89/325` |
| Backbeat | [Static Organ Folded Paper](#04-s-static-organ-folded-paper) | `9/57/105/188` |
| Hat role | [Static Organ Foil Drag](#04-h-static-organ-foil-drag) | `3/60/75/82` · `6/60/56/76` · `8/60/68/80` · `12/60/74/82` · `14/60/61/76` · `15/60/77/80` |
| Percussion | [Static Organ Relay](#04-p-static-organ-relay) | `5/72/80/126` |

### 04-B Static Organ Damped 808

**Quiet bass body**. Long rounded 808 with a brief second harmonic and a slow gain onset.

**Play.** MIDI 28–37. Demo root 29. Use about 250–540 ms gates.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.77` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.42` · `resonance=12` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.014 | 0 | 0.68 | 0.22 | 0.081 |
| ENV 2 · `env1` | 0.005 | 0 | 0.25 | 0 | 0.036 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+19` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 39 | `kParamMode=kTapeSat` · `kParamDrive=21` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=250` · `kParamGain1=-1.7` · `kParamFreq2=1750` · `kParamGain2=-1.6` |

Keep the fundamental smooth and quiet onsets available for foil punctuation.

**Global.** `master_volume=0.53` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The note must stay soft at the beginning and even through short rests.

### 04-K Static Organ Damp Stomp

**Soft rubber kick**. One low pitch drop, plus a dull noisy impact that flickers and recedes quickly.

**Play.** MIDI 34, gate 160 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.75` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Brown` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.47` · `resonance=22` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.128 | 0 | 0.02 |
| ENV 2 · `env1` | 0.001 | 0 | 0.041 | 0 | 0.009 |
| ENV 3 · `env2` | 0.001 | 0 | 0.014 | 0 | 0.008 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+24` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+31` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 46 | `kParamMode=kTapeSat` · `kParamDrive=23` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=340` · `kParamGain1=-1.8` · `kParamFreq2=2850` · `kParamGain2=-2` |

Soften the noise at the same time as the pitch drop firms the front.

**Global.** `master_volume=0.53` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The hit should land as round pressure with the noise almost hidden underneath.

### 04-S Static Organ Folded Paper

**Foley snare**. A short, hollow center and pink-noise contacts suggesting a folded sheet. Most of the backbeat is dry.

**Play.** MIDI 57, gate 188 ms.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=2` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.15` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.57` · `resonance=23` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.138 | 0 | 0.025 |
| ENV 2 · `env1` | 0.001 | 0 | 0.047 | 0 | 0.011 |

**LFOs**

LFO 1 · `lfo0` · `rate=10` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.96, 0.5), (0.07, 0.51, 0.5), (0.12, 0, 0.5), (0.19, 0, 0.5), (0.25, 0.62, 0.5), (0.34, 0.26, 0.5), (0.54, 0.17, 0.5), (0.65, 0, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+46` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+52` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 49 | `kParamMode=kAsym` · `kParamDrive=30` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=520` · `kParamGain1=-1.4` · `kParamFreq2=4100` · `kParamGain2=-1.6` |

The paper gets the center and the small fold tail stays behind it.

**Global.** `master_volume=0.51` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Check one loud paper hit and a lower second contact in the single note.

### 04-H Static Organ Foil Drag

**Foley in the closed-hat slot**. A bright but narrow scrape built from two shorter filtered contacts. Soft noise takes the place of metal tone.

**Play.** MIDI 60, gates 75–86 ms. Ghosts at velocity 45–60.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.18` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.68` · `resonance=21` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.076 | 0 | 0.02 |

**LFOs**

LFO 1 · `lfo0` · `rate=20` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.24, 0.5), (0.11, 0.91, 0.5), (0.31, 0.23, 0.5), (0.44, 0.14, 0.5), (0.58, 0.65, 0.5), (0.82, 0.18, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+48` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+9` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+15` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+10` | `true` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 43 | `kParamMode=kTapeSat` · `kParamDrive=24` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3470` · `kParamGain1=-2.1` · `kParamFreq2=8400` · `kParamGain2=-1.5` |

Dampen the top slightly so it can carry subdivisions without getting bright like a second snare.

**Global.** `master_volume=0.48` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** Confirm the weaker contact is audible on held gates and the rhythm remains clear with shorter ghosts.

### 04-P Static Organ Relay

**Digital relay percussion**. A quick quantized tone, a briefly delayed smaller high mode, and a short reflective edge.

**Play.** MIDI 68–77. Demo 72, gate 126 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=9` · `fine=17` · `volume=0.41` · `pan=-7` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=quantize` · `warp_amount=0.31` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=4` · `fine=-24` · `volume=0` · `pan=10` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0009 | 0 | 0.068 | 0 | 0.019 |
| ENV 2 · `env1` | 0.014 | 0 | 0.022 | 0 | 0.011 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+35` | `false` | None | `false` |
| `velocity` | `oscillator0.warp_amount` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 37 | `kParamMode=kSoftClip` · `kParamDrive=28` |
| `fx1` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=15` · `kParamDelay=15` · `kParamWidth=74` |

Use a small diffuse reflection to finish the relay instead of adding more dry clicks.

**Global.** `master_volume=0.47` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Check the ticks feel like two contacts of one object and occupy a different band from the foil.

## 05 UV Steps

**Four-on-the-floor trance pop · 136 BPM**

A consistent four-on-the-floor kick and breathing offbeat 808. The clap belongs in the center of a bright stereo wash, and a small tuned flash and a crash define entrances.

[Good Luck artist interview](https://www.thecrimson.com/article/2021/1/3/bladee-mechatok-interview-2020-article-piece/) · [Crest review](https://pitchfork.com/reviews/albums/bladee-ecco2k-crest/) · [BLOMSTERTID official video](https://www.youtube.com/watch?v=ftcFKr8nXmk) · [Evian Christ’s Revanchist review](https://pitchfork.com/reviews/albums/evian-christ-revanchist/)

**Kick and 808.** The center kick settles near MIDI 36 (65.41 Hz), with a relatively dry short punch. The 808 starts on the offbeats and settles at MIDI 29 (43.65 Hz). Its 128 ms gates plus 39 ms envelope release leave a nominal 53 ms before the next kick at 136 BPM.

**Hat and backbeat.** The clap has a dry burst cluster in front of a predelayed hall. The open hat sits mainly on the offbeats and keeps its metal above the dry clap band. Use the hat after each kick, on the same offbeat as the bass.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Aligns the two central onsets on beats 2 and 4, using different frequency bands. |
| Kick + hat | Alternates downbeat and offbeat. |
| Kick + perc | Leaves the tuned flash in the last subdivision. |
| 808 + snare | Keeps the bass tail short ahead of the clap. |
| 808 + hat | Co-accents the offbeat while splitting the low and airy bands. |
| 808 + perc | Gives the tuned flash its own small space over a weak bass tail. |
| Snare + perc | Keeps the flash clear of the clap cluster. |
| Hat + perc | Uses a shorter last hat. |
| Additional voice | The crash can layer with the first kick. Mute hats as that wash blooms, keep its low band clear of the 808 and leave its tail quieter than the clap. |

**Arrangement.** Run the four-bar groove with the crash on the first downbeat only. Use the flash at the final subdivision. In a lighter verse use a shorter open-hat gate.

**Starting balance.** Anchor the floor kick. Start offbeat 808 1–4 dB below, clap 3–5 dB below, open hat 8–12 dB below, lamp 11–15 dB below and crash 8–12 dB below. Check that kick and clap share beats 2 and 4 without giving the bus a sharp new ceiling.

**Kit check.** Verify four low-pocket resets per bar. At the drop the clap should remain readable above the crash when the kick and clap coincide.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [UV Steps Floor Kick](#05-k-uv-steps-floor-kick) | `1/36/108/185` · `5/36/107/185` · `9/36/108/185` · `13/36/107/185` |
| 808 | [UV Steps Offbeat 808](#05-b-uv-steps-offbeat-808) | `3/29/99/128` · `7/29/97/128` · `11/32/100/128` · `15/29/97/116` |
| Backbeat | [UV Steps White Hall Clap](#05-s-uv-steps-white-hall-clap) | `5/60/104/177` · `13/60/108/177` |
| Hat role | [UV Steps Airfoil](#05-h-uv-steps-airfoil) | `3/64/86/114` · `7/64/80/104` · `11/64/89/120` · `15/64/72/92` |
| Percussion | [UV Steps Lamp](#05-p-uv-steps-lamp) | `16/72/72/252` |
| Crash | [UV Steps Chrome Lift](#05-x-uv-steps-chrome-lift) | — |

### 05-B UV Steps Offbeat 808

**Offbeat 808**. Sine-centered body and a short higher harmonic to give each offbeat a distinct fingered edge.

**Play.** MIDI 29–36. Demo 29, gate 128 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.79` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.17` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.007 | 0 | 0.42 | 0.2 | 0.039 |
| ENV 2 · `env1` | 0.001 | 0 | 0.027 | 0 | 0.009 |
| ENV 3 · `env2` | 0.004 | 0 | 0.106 | 0 | 0.025 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+11` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+20` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 58 | `kParamMode=kSoftSat` · `kParamDrive=28` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=330` · `kParamGain1=-1.5` · `kParamFreq2=1400` · `kParamGain2=1` |

Quiet short-band harmonics give offbeat definition beside bright hats.

**Global.** `master_volume=0.52` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Bass stops before the following kick and is legible during the open hat.

### 05-K UV Steps Floor Kick

**Repeated club kick**. Stable-centered sine body with an upper beater that decays before the lower punch.

**Play.** MIDI 36, gate 185 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.79` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=1` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=soft_clip` · `warp_amount=0.23` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0013 | 0 | 0.151 | 0 | 0.018 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.034 | 0 | 0.007 |
| ENV 3 · `env2` | 0.0006 | 0 | 0.012 | 0 | 0.009 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+38` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+21` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 62 | `kParamMode=kSoftClip` · `kParamDrive=37` |
| `fx1` | `FXComp` | 0 | 64 | `kParamThresh=0.44` · `kParamRatio=3.1` · `kParamAttack=10` · `kParamRelease=76` · `kParamMakeup=1` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=310` · `kParamGain1=-2.7` · `kParamFreq2=3300` · `kParamGain2=1.2` |

Compress behind the onset, and clear the lower midrange to leave room for the clap.

**Global.** `master_volume=0.5` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Kick repeats should keep consistent weight under the chorus clap.

### 05-S UV Steps White Hall Clap

**Club clap**. A three-contact noise attack over a lower noise bed and bright but short stereo room.

**Play.** MIDI 60, gate 177 ms.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.14` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.65` · `resonance=19` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0013 | 0 | 0.132 | 0 | 0.031 |

**LFOs**

LFO 1 · `lfo0` · `rate=10` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.88, 0.5), (0.06, 0.55, 0.5), (0.095, 0, 0.5), (0.145, 0, 0.5), (0.169, 0.78, 0.5), (0.23, 0.36, 0.5), (0.27, 0, 0.5), (0.31, 0, 0.5), (0.34, 1, 0.5), (0.44, 0.52, 0.5), (0.55, 0, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+52` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+17` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Room | 28 | Short clap reflection | Wider hall presence |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 60 | `kParamMode=kSoftSat` · `kParamDrive=32` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=610` · `kParamGain1=-1.8` · `kParamFreq2=4100` · `kParamGain2=1.8` |
| `fx2` | `FXReverb` | 0 | 12 | `kParamType=kHall` · `kParamSize=28` · `kParamDelay=21` · `kParamWidth=88` |

Give the first edge some brightness and the same center on both stereo fold-down and full playback.

**Global.** `master_volume=0.5` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The first impact remains distinct and its hall emerges after the kick-clap onset.

### 05-H UV Steps Airfoil

**Offbeat open hat**. White fizz and two gently folded upper partials into a high-pass. Opening and closing come from gate length.

**Play.** MIDI 64, gate 90–120 ms for the grid. Open further with a 200 ms gate when space allows.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=4` · `fine=-22` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.34` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=9` · `fine=31` · `volume=0.15` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.27` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.46` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.69` · `resonance=8` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.236 | 0 | 0.045 |
| ENV 2 · `env1` | 0.001 | 0 | 0.058 | 0 | 0.013 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+34` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+15` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 46 | `kParamMode=kSoftSat` · `kParamDrive=26` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3400` · `kParamGain1=-2.1` · `kParamFreq2=9700` · `kParamGain2=0.9` |

Put the hat mostly above the clap and retain note-off contrast.

**Global.** `master_volume=0.47` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The offbeat should sound open at the longer gate but leave the center of the next clap clear.

### 05-P UV Steps Lamp

**Tuned accent**. A short bright tuned flash that opens as a high partial falls out, then sits in the room shared with the clap.

**Play.** MIDI 65–77. Demo 72, gate 252 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.37` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=6` · `fine=24` · `volume=0` · `pan=10` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.177 | 0 | 0.055 |
| ENV 2 · `env1` | 0.001 | 0 | 0.063 | 0 | 0.016 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+35` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=2600` · `kParamGain1=-1.5` · `kParamFreq2=6100` · `kParamGain2=0.9` |
| `fx1` | `FXReverb` | 0 | 13 | `kParamType=kHall` · `kParamSize=28` · `kParamDelay=21` · `kParamWidth=88` |

Match the clap’s hall size and predelay while keeping the dry timbre tuned.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Check the accent plays through the bar line without becoming a competing clap.

### 05-X UV Steps Chrome Lift

**Section-entry crash**. Broad noise and two upper metallic pitches provide a wide burst after a short warm-up.

**Play.** MIDI 64, gate 750 ms, use at section entry.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=1` · `fine=26` · `volume=0` · `pan=-15` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.38` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=9` · `fine=-19` · `volume=0` · `pan=15` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.29` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.42` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.65` · `resonance=9` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.013 | 0 | 0.69 | 0 | 0.125 |
| ENV 2 · `env1` | 0.004 | 0 | 0.245 | 0 | 0.04 |
| ENV 3 · `env2` | 0.005 | 0 | 0.345 | 0 | 0.06 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+36` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+29` | `false` | None | `false` |
| `env1` | `filter0.cutoff` | `+7` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 37 | `kParamMode=kSoftClip` · `kParamDrive=23` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3890` · `kParamGain1=-2.5` · `kParamFreq2=9700` · `kParamGain2=0.7` |
| `fx2` | `FXReverb` | 0 | 15 | `kParamType=kHall` · `kParamSize=42` · `kParamDelay=24` · `kParamWidth=91` |

Let the crash fill the sides and leave the kick’s initial attack in front.

**Global.** `master_volume=0.42` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Check the splash fades across the first clap and keeps the downbeat center clear.

## 06 Afterhours Platform

**Skippy two-step and garage-pop · 134 BPM**

A syncopated kick and stubby bass, with a narrow snappy clap center. A dark shuffled hat and high rim break up the subdivisions. A small open hat lifts the end of the bar.

[Stateside + Bladee official audio](https://www.youtube.com/watch?v=uZ4yjE4t2Ps) · [MusicRadar on 2-step kick and hat placement](https://www.musicradar.com/how-to/uk-garage-tutorial)

**Kick and 808.** Kick body settles near MIDI 38 (73.42 Hz). Demo 808 is MIDI 31 (49 Hz), with a quick note-off. The beat-1 bass waits 51 ms. A short bass answer at step 8 clears the second kick. The step 12 bass starts 130 ms after that kick at the displayed tempo and can sustain under the second clap.

**Hat and backbeat.** The main clap is dry midrange noise at first and then a narrow little stereo reflection. The shuffled hat is quieter with a high-passed band. The open accent waits for the last offbeat and gives the backbeat attack space.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Keeps the two-step kick away from the clap hits in this grid. |
| Kick + hat | Coexists on only a few steps and receives less treble. |
| Kick + perc | Gives a soft rim ghost between kicks. |
| 808 + snare | Leaves an early bass gap before the first clap. |
| 808 + hat | Assigns movement to hat timing on the held note. |
| 808 + perc | Uses a high rim away from the kick-thud. |
| Snare + perc | Uses the rim as a pickup. |
| Hat + perc | Deletes the closed hit where the rim plays. |
| Additional voice | The open hat takes the final closed-hat slot, clears the clap via its later timing and stays clear of the kick and bass in the high band. |

**Arrangement.** Use the open accent only every second bar for a restrained verse. A heavier hook can add the open accent to each final offbeat.

**Starting balance.** Anchor the skipper. Start 808 and clap around 2–5 dB below it, closed hat and rim 9–13 dB below, and vent 8–12 dB below. Keep the open accent only a little louder than the closed hat. Its duration adds apparent weight.

**Kit check.** Compare a straight version and the listed offsets, level-matched. The swung top should skip audibly while each bass note remains distinct in mono.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Afterhours Platform Skipper](#06-k-afterhours-platform-skipper) | `1/38/108/116` · `11/38/104/116` |
| 808 | [Afterhours Platform Step 808](#06-b-afterhours-platform-step-808) | `1+51/31/98/202` · `8/34/91/127` · `12+18/31/99/184` |
| Backbeat | [Afterhours Platform Knuckle Clap](#06-s-afterhours-platform-knuckle-clap) | `5/59/105/133` · `13/59/108/133` |
| Hat role | [Afterhours Platform Lace](#06-h-afterhours-platform-lace) | `3/65/82/55` · `4+17/65/66/45` · `7/65/76/55` · `8+17/65/61/47` · `10+15/65/57/45` · `14+17/65/66/49` |
| Percussion | [Afterhours Platform Rail](#06-p-afterhours-platform-rail) | `6+17/67/75/99` · `12+17/67/68/94` |
| Open hat | [Afterhours Platform Vent](#06-o-afterhours-platform-vent) | `15+9/64/84/145` |

### 06-B Afterhours Platform Step 808

**Short garage 808**. A warm triangle root and a fleeting octave flick. Leaves headroom for the kick and skips cleanly during short patterns.

**Play.** MIDI 29–41. Demo 31, gates 112–210 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.3` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=triangle` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.74` · `pan=0` · `filter_routing=master` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=9` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Sub → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.265 | 0.12 | 0.033 |
| ENV 2 · `env1` | 0.001 | 0 | 0.044 | 0 | 0.012 |
| ENV 3 · `env2` | 0.002 | 0 | 0.063 | 0 | 0.015 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator4.pitch` | `+12` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+23` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 55 | `kParamMode=kTapeSat` · `kParamDrive=29` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=230` · `kParamGain1=-1.4` · `kParamFreq2=1280` · `kParamGain2=1.2` |

The upper flick reads at low level without getting mistaken for a second kick.

**Global.** `master_volume=0.52` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Bass note 34 must cut cleanly when played at the shorter outing.

### 06-K Afterhours Platform Skipper

**Dry two-step kick**. A firm dry body comes down quickly to a higher bass-drum pitch, with a tiny noise front.

**Play.** MIDI 38, gate 116 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.77` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.59` · `resonance=11` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0015 | 0 | 0.094 | 0 | 0.016 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.026 | 0 | 0.009 |
| ENV 3 · `env2` | 0.0005 | 0 | 0.009 | 0 | 0.006 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+31` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+17` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 58 | `kParamMode=kSoftClip` · `kParamDrive=28` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=270` · `kParamGain1=-1.8` · `kParamFreq2=3000` · `kParamGain2=-0.9` |

The tiny contact and short decay let it skip independently of the 808.

**Global.** `master_volume=0.52` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** A short kick with body should remain up front against the bright clap.

### 06-S Afterhours Platform Knuckle Clap

**Dry garage clap**. One fast noise handclap cluster and a short tonal knuckle center. Its width arrives as a shallow reflection.

**Play.** MIDI 59, gate 133 ms.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=3` · `fine=13` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.11` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.64` · `resonance=17` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0012 | 0 | 0.095 | 0 | 0.026 |
| ENV 2 · `env1` | 0.001 | 0 | 0.03 | 0 | 0.01 |

**LFOs**

LFO 1 · `lfo0` · `rate=20` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.95, 0.5), (0.11, 0.69, 0.5), (0.16, 0, 0.5), (0.22, 0, 0.5), (0.27, 0.75, 0.5), (0.4, 0.27, 0.5), (0.45, 0, 0.5), (0.52, 0, 0.5), (0.56, 0.48, 0.5), (0.78, 0.12, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+37` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+47` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 51 | `kParamMode=kSoftClip` · `kParamDrive=29` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=470` · `kParamGain1=-1.6` · `kParamFreq2=4110` · `kParamGain2=1.4` |
| `fx2` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=17` · `kParamDelay=11` · `kParamWidth=75` |

Keep the room compact for the swung pocket.

**Global.** `master_volume=0.52` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** On the backbeats the center should read before the room and the hats.

### 06-H Afterhours Platform Lace

**Shuffled closed hat**. A quiet high-passed pink burst with a soft attack. A small resonant lift helps quieter subdivisions read.

**Play.** MIDI 65, gates 44–59 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.49` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.66` · `resonance=12` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0026 | 0 | 0.051 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `oscillator3.volume` | `+21` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+10` | `true` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 38 | `kParamMode=kTapeSat` · `kParamDrive=17` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3810` · `kParamGain1=-1.7` · `kParamFreq2=8200` · `kParamGain2=0.8` |

Controlled high end gives the clap priority.

**Global.** `master_volume=0.48` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Quiet ghost hits should still speak over the bass without becoming a second clap.

### 06-P Afterhours Platform Rail

**Rim and ghost percussion**. A dry small knock with a higher click and a softer low partial. Useful at the displaced subdivision before a stronger note.

**Play.** MIDI 63–69. Demo 67, gate 99 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=9` · `fine=-11` · `volume=0.35` · `pan=6` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=2` · `fine=21` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0014 | 0 | 0.068 | 0 | 0.016 |
| ENV 2 · `env1` | 0.0006 | 0 | 0.025 | 0 | 0.008 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+28` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+15` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 41 | `kParamMode=kTapeSat` · `kParamDrive=20` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=710` · `kParamGain1=-2` · `kParamFreq2=3100` · `kParamGain2=0.9` |

Keep the rim short and dry with just enough upper-mid shape.

**Global.** `master_volume=0.46` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The dry upper click should carry the ghost without making it sound like another clap.

### 06-O Afterhours Platform Vent

**Short open-hat accent**. Bright pink noise and a quiet metallic midtone for a lightly gated open accent on the last offbeat.

**Play.** MIDI 64, use gates of 85–155 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=8` · `fine=-22` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.27` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.49` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.68` · `resonance=10` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.204 | 0 | 0.039 |
| ENV 2 · `env1` | 0.001 | 0 | 0.047 | 0 | 0.014 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+27` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+15` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=3550` · `kParamGain1=-1.7` · `kParamFreq2=8750` · `kParamGain2=1.2` |
| `fx1` | `FXReverb` | 0 | 7 | `kParamType=kVintage` · `kParamSize=17` · `kParamDelay=11` · `kParamWidth=75` |

Share the clap’s room dimensions at a lower mix and retain a separately gated open tail.

**Global.** `master_volume=0.46` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Check the open accent lifts the groove without an abrupt tail cutoff.

## 07 Service Entrance

**Post-punk and guitar-led rap · 122 BPM**

A synthetic dry-room kit with a realistic division between beater, shell, pedal and floor tom. A lightly amplified 808 keeps its pitch during the sections where bass guitar might normally sit.

[Psykos review](https://pitchfork.com/reviews/albums/yung-lean-bladee-psykos/) · [Spiderr label credits](https://year0001.com/yr0168) · [Sound On Sound on multitracked drums](https://www.soundonsound.com/techniques/mixing-multitracked-drums)

**Kick and 808.** Kick is set at MIDI 47 with octave −1, giving a nominal body at MIDI 35 (61.74 Hz). In the verse grid the 808 roots at 31 (49 Hz) and starts 55 ms behind beat 1. The bass leaves the second kick a gap. The gentle upper bass layer makes pitch audible through guitar.

**Hat and backbeat.** The snare has real head weight in the center, and its wire carries across guitar. A foot-hat texture with a short two-contact gesture marks smaller beats. At the backbeat the foot-hat plays a deliberately quiet ghost.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Shares room dimensions, with stronger snare room level. |
| Kick + hat | Keeps the pedal click shorter than the beater. |
| Kick + perc | Leaves the low floor tom to the fill. |
| 808 + snare | Stays dry and centered under the faster-moving snare. |
| 808 + hat | Asks the foot hat to do subdivisions while bass sustains. |
| 808 + perc | Leaves a gap for the tom to speak. |
| Snare + perc | Plays the tom fill after the backbeat. |
| Hat + perc | Stops the busy foot pattern when the tom enters. |
| Additional voice | The optional crash sits on a kick, in the sides, with the main backbeat clear in the center and no new low note on the bass. |

**Arrangement.** Verse uses just the dry setup. Add the crash on the first kick of a louder section. On the last bar before a change replace the final foot-hat with the soft tom.

**Starting balance.** Anchor the beater and bring the snare within roughly 0–3 dB of it. Start bass 4–7 dB below, foot-hat 10–15 dB below, tom 6–9 dB below and crash 8–12 dB below. Check the darker tails against the guitar arrangement.

**Kit check.** Check a quiet-to-loud snare fill and confirm the pedal stays behind it. Test the crash and tom in mono with a doubled guitar part or an equivalently dense midrange bed.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Service Entrance Beater](#07-k-service-entrance-beater) | `1/47/108/195` · `10/47/98/159` · `12/47/105/170` |
| 808 | [Service Entrance Amp 808](#07-b-service-entrance-amp-808) | `1+55/31/101/545` · `13+32/34/92/145` |
| Backbeat | [Service Entrance Skin](#07-s-service-entrance-skin) | `5/56/108/190` · `8+6/56/51/105` · `13/56/110/185` |
| Hat role | [Service Entrance Pedal](#07-h-service-entrance-pedal) | `3/64/72/70` · `5+10/64/52/66` · `7/64/77/75` · `9/64/69/70` · `11/64/75/73` · `13+10/64/49/66` |
| Percussion | [Service Entrance Floor Tom](#07-p-service-entrance-floor-tom) | `15/53/84/212` |
| Crash | [Service Entrance Crash](#07-x-service-entrance-crash) | — |

### 07-B Service Entrance Amp 808

**Post-punk support 808**. A steady sine root with a short, lightly bent octave and tape grit. Gives the line a bass-amp suggestion.

**Play.** MIDI 29–38. Demo 31, gate 545 ms for the bed and 145 ms before the tom fill.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.79` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.13` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.19` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=10` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.009 | 0 | 0.67 | 0.26 | 0.061 |
| ENV 2 · `env1` | 0.001 | 0 | 0.048 | 0 | 0.013 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+8` | `false` | None | `false` |
| `env1` | `oscillator1.warp_amount` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 57 | `kParamMode=kTapeSat` · `kParamDrive=38` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=290` · `kParamGain1=-1.8` · `kParamFreq2=1240` · `kParamGain2=1` |

Use enough amp-like overtones for the root to stay visible beside guitars.

**Global.** `master_volume=0.51` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The pitched body should sit inside a guitar chord without making the kick feel slower.

### 07-K Service Entrance Beater

**Synthetic kit kick**. A damped low body, small shell and shorter bright beater. Dry room binds it into the kit.

**Play.** MIDI 47, gate 195 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=0` · `fine=0` · `volume=0.66` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=7` · `fine=22` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.63` · `resonance=15` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0022 | 0 | 0.141 | 0 | 0.025 |
| ENV 2 · `env1` | 0.001 | 0 | 0.039 | 0 | 0.013 |
| ENV 3 · `env2` | 0.0006 | 0 | 0.013 | 0 | 0.007 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+21` | `false` | None | `false` |
| `env1` | `oscillator1.volume` | `+22` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+29` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXComp` | 0 | 65 | `kParamThresh=0.43` · `kParamRatio=2.8` · `kParamAttack=11` · `kParamRelease=71` · `kParamMakeup=1` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=310` · `kParamGain1=-2.3` · `kParamFreq2=2380` · `kParamGain2=1.2` |
| `fx2` | `FXReverb` | 0 | 5 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=8` · `kParamWidth=56` |

A small room is audible above the punch and matches the kit’s space.

**Global.** `master_volume=0.51` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Play on its own and compare the guitar-facing beater at velocities 50 and 110.

### 07-S Service Entrance Skin

**Dry room snare**. Three independently decaying shell tones under a changing noise wire. The dry center survives fast ghosts and flams.

**Play.** MIDI 56, gate 175–206 ms for accents and 105 ms for ghosts.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=2` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=10` · `fine=24` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=5` · `fine=-17` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.35` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.6` · `resonance=16` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, C → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0013 | 0 | 0.158 | 0 | 0.032 |
| ENV 2 · `env1` | 0.001 | 0 | 0.083 | 0 | 0.017 |
| ENV 3 · `env2` | 0.001 | 0 | 0.049 | 0 | 0.014 |
| ENV 4 · `env3` | 0.0006 | 0 | 0.023 | 0 | 0.009 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+38` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+29` | `false` | None | `false` |
| `env3` | `oscillator2.volume` | `+22` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+22` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+10` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXComp` | 0 | 72 | `kParamThresh=0.43` · `kParamRatio=3.2` · `kParamAttack=9` · `kParamRelease=70` · `kParamMakeup=1` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=600` · `kParamGain1=-2.1` · `kParamFreq2=3380` · `kParamGain2=1.5` |
| `fx2` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=8` · `kParamWidth=56` |

Keep the room short and let the compressor bring low-velocity wire texture forward without squashing the transient.

**Global.** `master_volume=0.5` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** At quieter velocities the noise should recede and leave a small head hit.

### 07-H Service Entrance Pedal

**Foot-pedal hat**. Two pink-noise closures and a barely audible bright mode. Dry level tracks velocity while the overall pitch edge stays stable.

**Play.** MIDI 64, gate 68–83 ms.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=7` · `fine=21` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.19` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.19` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.69` · `resonance=16` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.091 | 0 | 0.021 |
| ENV 2 · `env1` | 0.0006 | 0 | 0.018 | 0 | 0.008 |

**LFOs**

LFO 1 · `lfo0` · `rate=20` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.91, 0.5), (0.11, 0.23, 0.5), (0.25, 0.06, 0.5), (0.4, 0.54, 0.5), (0.64, 0.19, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+19` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+37` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+18` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXComp` | 0 | 54 | `kParamThresh=0.46` · `kParamRatio=2.2` · `kParamAttack=7` · `kParamRelease=53` · `kParamMakeup=1` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3600` · `kParamGain1=-1.9` · `kParamFreq2=8600` · `kParamGain2=-1` |

Very light parallel compression gives the contact and closure one gesture.

**Global.** `master_volume=0.49` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** Check lower-velocity foot motions remain distinct, especially on beat 2.

### 07-P Service Entrance Floor Tom

**Dry tuned tom**. A drooping lower head and another shell mode ending early, with a quiet noise strike.

**Play.** MIDI 48–56. Demo 53, gate 212 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=0` · `fine=0` · `volume=0.58` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=9` · `fine=19` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.6` · `resonance=13` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.176 | 0 | 0.035 |
| ENV 2 · `env1` | 0.001 | 0 | 0.061 | 0 | 0.016 |
| ENV 3 · `env2` | 0.0009 | 0 | 0.027 | 0 | 0.01 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+25` | `false` | None | `false` |
| `env1` | `oscillator1.volume` | `+30` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+22` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+11` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXComp` | 0 | 58 | `kParamThresh=0.45` · `kParamRatio=2.4` · `kParamAttack=10` · `kParamRelease=75` · `kParamMakeup=1` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=315` · `kParamGain1=-2` · `kParamFreq2=2940` · `kParamGain2=1` |
| `fx2` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=8` · `kParamWidth=56` |

The same pan-neutral room dimensions give the tom a related distance.

**Global.** `master_volume=0.49` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The lower tone should taper off before the next kick or bass entrance.

### 07-X Service Entrance Crash

**Short kit crash**. A dry bright contact and an inharmonic decay with the same close room as the kit.

**Play.** MIDI 64, gate 550 ms. Trigger at the start of the louder section.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=3` · `fine=21` · `volume=0` · `pan=-11` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.37` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=9` · `fine=-24` · `volume=0` · `pan=12` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.26` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.45` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.65` · `resonance=9` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.61 | 0 | 0.11 |
| ENV 2 · `env1` | 0.001 | 0 | 0.103 | 0 | 0.029 |
| ENV 3 · `env2` | 0.003 | 0 | 0.24 | 0 | 0.043 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+31` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+27` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 36 | `kParamMode=kSoftSat` · `kParamDrive=24` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=4150` · `kParamGain1=-2.4` · `kParamFreq2=9900` · `kParamGain2=0.9` |
| `fx2` | `FXReverb` | 0 | 13 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=8` · `kParamWidth=56` |

Use the small room and a quieter level than the main snare so the kit reads as a performance.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** In mono the dry contact should survive while the room is smaller than the crash body.

## 08 Copper Procession

**Martial industrial cloud · 124 BPM**

A low felt-and-metal stomp and copper shell cadence, with a small chain rustle carrying subdivisions. A resonant bell answers the final phrase, and the sub stays slow and centered.

[Sulfur Surfer review and the martial drums of Dolor](https://pitchfork.com/reviews/albums/bladee-sulfur-surfer/) · [Sulfur Surfer 3Dlux](https://www.thefader.com/2026/12/04/bladee-sulfur-surfer-3dlux-surprise-new-songs) · [Këkht Aräkh collaboration in Morning Star](https://pitchfork.com/reviews/albums/kekht-arakh-morning-star/)

**Kick and 808.** Kick low mode is nominal MIDI 36 (65.41 Hz), with a separate higher metallic transient. The 808 is MIDI 28 (41.20 Hz) with a soft front and a single principal long entry delayed 76 ms from the first stomp. Later kick uses a gap before the last bass note.

**Hat and backbeat.** The snare carries a low head and the ruff has a higher filtered noise band. Chain hat uses short taps with a lower noise level and smaller stereo width. Avoid a chain strike on the snare’s loudest accent.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Shares a small dark room without stacking ring in the center. |
| Kick + hat | Separates slow stomp from chain subdivisions. |
| Kick + perc | Leaves bell for the end of phrase. |
| 808 + snare | Gives sub a narrow center under the cadential ruffs. |
| 808 + hat | Uses a short top pulse over long sustain. |
| 808 + perc | Leaves the bell pitched away from the sub range and out of long overlaps. |
| Snare + perc | Keeps the bell ring above the shell and saves it for the gap. |
| Hat + perc | Leaves a hole for the bell’s first attack. |

**Arrangement.** Use small ruff ghosts to imply a march. Bring in the bell once in four bars and leave only the short final bass note below its tail.

**Starting balance.** Anchor the stomp. Start bass and ruff 2–5 dB below, chain 10–14 dB below and bell 8–12 dB below. Compare the ruff with its room bypassed at matched loudness. Wide bell and chain tail should stay easier to hear between ruffs.

**Kit check.** Measure the long tails on the bar line and check mono. The low kick and bass should feel like one entrance; after the snare the room remains audible without burying the next chain hit.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Copper Procession Stomp](#08-k-copper-procession-stomp) | `1/36/108/178` · `11/36/102/165` |
| 808 | [Copper Procession Foundation](#08-b-copper-procession-foundation) | `1+76/28/104/660` · `13+34/31/92/280` |
| Backbeat | [Copper Procession Ruff](#08-s-copper-procession-ruff) | `5/54/105/188` · `6+9/54/65/152` · `7/54/76/160` · `13/54/110/211` |
| Hat role | [Copper Procession Chain](#08-h-copper-procession-chain) | `3/66/74/79` · `8/66/63/74` · `9/66/75/81` · `12/66/64/73` · `14/66/71/78` |
| Percussion | [Copper Procession Foundry Bell](#08-p-copper-procession-foundry-bell) | `16/55/81/350` |

### 08-B Copper Procession Foundation

**Slow saturated 808**. A low mostly pure note through quiet asymmetric drive, with a fast damping upper harmonic.

**Play.** MIDI 28–35. Demo 28, gates 320–680 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.8` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.48` · `resonance=11` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.016 | 0 | 0.88 | 0.26 | 0.078 |
| ENV 2 · `env1` | 0.005 | 0 | 0.212 | 0 | 0.037 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+20` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 48 | `kParamMode=kAsym` · `kParamDrive=34` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=280` · `kParamGain1=-2.2` · `kParamFreq2=1750` · `kParamGain2=-1.8` |

Use a little edge under the snare without dragging the gritty sounds into the bass.

**Global.** `master_volume=0.5` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The bass should feel steady under the snare roll and maintain its root in mono.

### 08-K Copper Procession Stomp

**Metal-edged kick**. A short, solid low kick under a smaller metal flash and an understated dark room.

**Play.** MIDI 36, gate 178 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.72` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=7` · `fine=19` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.31` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Brown` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.51` · `resonance=23` · `drive=10` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0027 | 0 | 0.145 | 0 | 0.026 |
| ENV 2 · `env1` | 0.001 | 0 | 0.042 | 0 | 0.01 |
| ENV 3 · `env2` | 0.001 | 0 | 0.065 | 0 | 0.016 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+26` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+31` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+25` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 54 | `kParamMode=kOverdrive` · `kParamDrive=42` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=335` · `kParamGain1=-2.2` · `kParamFreq2=3300` · `kParamGain2=-1.1` |
| `fx2` | `FXReverb` | 0 | 6 | `kParamType=kVintage` · `kParamSize=26` · `kParamDelay=20` · `kParamWidth=64` |

Add bite to the strike, choose a quiet shared room and leave the sub near the center.

**Global.** `master_volume=0.49` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Kick body should project before metal, with a controlled tail into the 808.

### 08-S Copper Procession Ruff

**Martial snare**. A low head mode and a higher shell ring with a three-peak ruff under the same dark room.

**Play.** MIDI 54, velocity 65–110. Hold 155–230 ms.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=2` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=4` · `fine=18` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.17` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.61` · `resonance=20` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0014 | 0 | 0.188 | 0 | 0.036 |
| ENV 2 · `env1` | 0.001 | 0 | 0.072 | 0 | 0.016 |
| ENV 3 · `env2` | 0.0006 | 0 | 0.041 | 0 | 0.011 |

**LFOs**

LFO 1 · `lfo0` · `rate=10` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.68, 0.5), (0.055, 0, 0.5), (0.12, 0, 0.5), (0.145, 0.81, 0.5), (0.21, 0.12, 0.5), (0.25, 0, 0.5), (0.29, 0, 0.5), (0.32, 1, 0.5), (0.44, 0.44, 0.5), (0.63, 0, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+38` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+30` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+48` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 52 | `kParamMode=kTapeSat` · `kParamDrive=30` |
| `fx1` | `FXComp` | 0 | 73 | `kParamThresh=0.44` · `kParamRatio=3.1` · `kParamAttack=12` · `kParamRelease=77` · `kParamMakeup=1` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=480` · `kParamGain1=-2.3` · `kParamFreq2=3000` · `kParamGain2=1.2` |
| `fx3` | `FXReverb` | 0 | 13 | `kParamType=kVintage` · `kParamSize=26` · `kParamDelay=20` · `kParamWidth=64` |

Predelay leaves the low ruff and quick shell before the dark room.

**Global.** `master_volume=0.49` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Three contact peaks should feel like one snare ruff. Check two successive notes at steps 6 and 7.

### 08-H Copper Procession Chain

**Metal foley hat**. Two individually audible chain details over filtered noise. Dry and slightly softened to carry the rhythm.

**Play.** MIDI 66, gate 72–82 ms.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=4` · `fine=-17` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.29` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.24` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.69` · `resonance=21` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.076 | 0 | 0.019 |
| ENV 2 · `env1` | 0.0007 | 0 | 0.022 | 0 | 0.008 |

**LFOs**

LFO 1 · `lfo0` · `rate=20` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.8, 0.5), (0.13, 0.26, 0.5), (0.24, 0.08, 0.5), (0.37, 0.14, 0.5), (0.49, 0.57, 0.5), (0.7, 0.12, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+24` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+37` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+13` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 40 | `kParamMode=kTapeSat` · `kParamDrive=23` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3850` · `kParamGain1=-2` · `kParamFreq2=9000` · `kParamGain2=-0.6` |

Keep chain definition in the small waveforms before adding any EQ.

**Global.** `master_volume=0.46` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** Check the two gestures feel like one shake and remain quieter than the ruff’s noise.

### 08-P Copper Procession Foundry Bell

**Midrange bell percussion**. A lower bell tone and two faster inharmonic modes. There is a brief harder strike before it falls into the shared room.

**Play.** MIDI 53–60. Demo 55, gate 350 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.4` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=25` · `volume=0` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=5` · `fine=-32` · `volume=0` · `pan=10` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B, C → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.391 | 0 | 0.077 |
| ENV 2 · `env1` | 0.0009 | 0 | 0.095 | 0 | 0.023 |
| ENV 3 · `env2` | 0.0007 | 0 | 0.038 | 0 | 0.015 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+40` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+33` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+18` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Distance | 20 | Near bell | Bell with more reflected tail |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 49 | `kParamMode=kDiode1` · `kParamDrive=35` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=484` · `kParamGain1=-1.9` · `kParamFreq2=3900` · `kParamGain2=-1.1` |
| `fx2` | `FXReverb` | 0 | 16 | `kParamType=kVintage` · `kParamSize=26` · `kParamDelay=20` · `kParamWidth=64` |

The same dark room pulls the harder surface into the march kit.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The ringing pitch should read above the bass and stay quieter than the backbeat.

## 09 Blue Sodium

**Weightless melodic rap and ambient pop · 116 BPM**

A soft album-closer pulse. A clean bed follows a felt kick, the clap sounds like brushes meeting, the hat is breath-sized, and the glassy note is a small melodic response.

[333 label credits](https://year0001.com/yr0115) · [Crest review](https://pitchfork.com/reviews/albums/bladee-ecco2k-crest/) · [Oklou and Bladee’s take me by the hand](https://pitchfork.com/reviews/tracks/oklou-take-me-by-the-hand-ft-bladee/)

**Kick and 808.** This kick sits near MIDI 36 (65.41 Hz) with scarce high-end attack. The 808 uses MIDI 29 (43.65 Hz) and deliberately enters one full sixteenth later. The low sustain comes from the bass, and the second kick lands after bass note-off and most of the specified release.

**Hat and backbeat.** A close dull clap leaves the top airy. Pink-noise breath waits between brush accents and uses a very low amount of pan deviation. The glass sits higher and plays when the hat is quiet.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Separates low thud and midrange brush. |
| Kick + hat | Keeps both early transients soft and avoids peak stacking. |
| Kick + perc | Leaves the pitched halo clear of the front. |
| 808 + snare | Keeps wet low tails off the bass. |
| 808 + hat | Gives a little movement against its sustain. |
| 808 + perc | Shares the key across registers. |
| Snare + perc | Opens the longer space away from the backbeat. |
| Hat + perc | Leaves silence underneath the glass’s first front edge. |

**Arrangement.** Give the first verse full low sustains and very few hats. Let the higher glass enter at the end of a line. Use the second quiet kick in the hook where the bass leaves a gap.

**Starting balance.** Anchor the felt drop, with the bass about 0–3 dB below, clap 4–7 dB below, breath 12–16 dB below and glass 10–14 dB below. Bring the clap up until it reads quietly. Leave the smoother bass sustain fairly steady.

**Kit check.** At a quiet level the clap and soft hat must still mark the meter. Check that the glass can use a longer reverb mix without making the 808 seem wider in the kit.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Blue Sodium Felt Drop](#09-k-blue-sodium-felt-drop) | `1/36/104/173` · `10/36/94/160` |
| 808 | [Blue Sodium Bed 808](#09-b-blue-sodium-bed-808) | `2/29/99/705` · `12/33/88/450` |
| Backbeat | [Blue Sodium Brush Clap](#09-s-blue-sodium-brush-clap) | `9/59/101/177` |
| Hat role | [Blue Sodium Breath](#09-h-blue-sodium-breath) | `3/64/55/69` · `5/64/71/83` · `7/64/58/71` · `11/64/72/87` · `14/64/51/73` |
| Percussion | [Blue Sodium Light Glass](#09-p-blue-sodium-light-glass) | `15/69/74/430` |

### 09-B Blue Sodium Bed 808

**Soft low sustain**. A soft opening and limited second harmonic under a clean bass note. The deliberate slow start stays behind the vocal.

**Play.** MIDI 29–36. Demo 29, gates 420–705 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.78` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.09` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.47` · `resonance=9` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.022 | 0 | 1.05 | 0.38 | 0.09 |

**LFOs.** None.

**Modulation matrix.** None.

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 36 | `kParamMode=kTapeSat` · `kParamDrive=15` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=255` · `kParamGain1=-1.5` · `kParamFreq2=1850` · `kParamGain2=-1.2` |

A gentle tape touch helps the bass translate while keeping the synth’s face soft.

**Global.** `master_volume=0.53` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check for a smooth note-off at the long-to-short transition and settled pitch at low volume.

### 09-K Blue Sodium Felt Drop

**Soft sparse kick**. A round thud with a fast disappearing upper partial and no long brighter tail.

**Play.** MIDI 36, gate 173 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.74` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.46` · `resonance=10` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0045 | 0 | 0.133 | 0 | 0.023 |
| ENV 2 · `env1` | 0.001 | 0 | 0.028 | 0 | 0.009 |
| ENV 3 · `env2` | 0.002 | 0 | 0.022 | 0 | 0.01 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+23` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+18` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 41 | `kParamMode=kSoftSat` · `kParamDrive=17` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=295` · `kParamGain1=-1.9` · `kParamFreq2=3300` · `kParamGain2=-1.3` |

A slower onset and soft saturation keep it quiet without losing pulse.

**Global.** `master_volume=0.53` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The pop should remain round under a vocal and leave an obvious gap before the bass root connects.

### 09-S Blue Sodium Brush Clap

**Muted organic clap**. Two pink-noise brushed contacts over a lightly resonant center. The whole clap stays behind the voice.

**Play.** MIDI 59, gate 177 ms.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=1` · `fine=-18` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.14` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.56` · `resonance=21` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0025 | 0 | 0.125 | 0 | 0.039 |
| ENV 2 · `env1` | 0.002 | 0 | 0.044 | 0 | 0.012 |

**LFOs**

LFO 1 · `lfo0` · `rate=10` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.78, 0.5), (0.075, 0.29, 0.5), (0.17, 0.05, 0.5), (0.22, 0.05, 0.5), (0.28, 0.78, 0.5), (0.39, 0.42, 0.5), (0.58, 0.09, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+30` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+50` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+13` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 44 | `kParamMode=kTapeSat` · `kParamDrive=18` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=540` · `kParamGain1=-1.4` · `kParamFreq2=5200` · `kParamGain2=-1.4` |
| `fx2` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=21` · `kParamDelay=12` · `kParamWidth=70` |

Expose the brush movement with warm tape and short room.

**Global.** `master_volume=0.51` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The lower contact should speak distinctly at low volume and never sound like a bright snare.

### 09-H Blue Sodium Breath

**Breath-sized closed hat**. A short soft band of filtered noise, like a tiny inhaled sound without a real voice sample.

**Play.** MIDI 64, gate 68–92 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.48` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.65` · `resonance=14` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.005 | 0 | 0.07 | 0 | 0.025 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `oscillator3.volume` | `+20` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+7` | `true` | None | `false` |
| `macro0` | `filter0.cutoff` | `+11` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Air | 25 | Lower and softer band | Thin breath with a higher center band |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 34 | `kParamMode=kSoftSat` · `kParamDrive=12` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=4200` · `kParamGain1=-1.3` · `kParamFreq2=9500` · `kParamGain2=-1.1` |

Leave most of the hat dry and keep the brightest band reserved for the glass.

**Global.** `master_volume=0.47` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** Gentle articulations should mark time without stepping on the clap.

### 09-P Blue Sodium Light Glass

**Reverberant glass percussion**. A tuned main ring and two unequal short partials. Stereo harmonic motion stays late behind the dry strike.

**Play.** MIDI 65–76. Demo 69, gate 430 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.36` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=27` · `volume=0` · `pan=-11` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=7` · `fine=-31` · `volume=0` · `pan=12` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B, C → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.37 | 0 | 0.107 |
| ENV 2 · `env1` | 0.002 | 0 | 0.108 | 0 | 0.032 |
| ENV 3 · `env2` | 0.0008 | 0 | 0.047 | 0 | 0.016 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+31` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+24` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+24` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Glow | 20 | Mostly close pitched glass | More audible wide tail |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 13 | `kParamRate=0.36` · `kParamDepth=3.3` · `kParamDelay=6.7` · `kParamFeedback=6` · `kParamFilt=6700` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=2120` · `kParamGain1=-1.8` · `kParamFreq2=6300` · `kParamGain2=1.1` |
| `fx2` | `FXReverb` | 0 | 16 | `kParamType=kHall` · `kParamSize=38` · `kParamDelay=25` · `kParamWidth=87` |

A reflective tail extends the single hit, with a stable center pitch before the late field.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Check for a clear glass contact, unambiguous song pitch and soft decay.

## 10 No Return

**Sliding 808, drill-adjacent dark trap · 144 BPM**

A high impact kick and a narrower, sliding bass line, with a dry rim snare and tight high chatter. A reverse-style scrape sets up the next bar. This kit is built for the negative space around the slides.

[Cold Visions review](https://pitchfork.com/reviews/albums/bladee-cold-visions/) · [Mixmag on sliding 808s and reverse textures in UK drill](https://mixmag.net/feature/uk-drill-producers-chicago-us-rap) · [Evian Christ’s transition contrasts](https://pitchfork.com/reviews/albums/evian-christ-revanchist/)

**Kick and 808.** Kick uses MIDI 40 (82.41 Hz) with an intentionally very short body. Bass reference MIDI 31 (49 Hz). Start 48 ms behind the beat-1 kick, then use a gap of about 37 ms before the first glide target. The kick stays off the transition to MIDI 36. Bass glides continue on separated notes with fixed portamento, so verify the settling time at both the fourth and the larger jump.

**Hat and backbeat.** The snare is dry, rim-forward and midrangey. Hats sit high with hard gaps around the backbeat and can move from straight hits to doubles. The scrape acts as the hat substitute on its own final subdivision.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Leaves the kick’s tiny click below the rim-bright attack. |
| Kick + hat | Separates a dry low knock from a high click. |
| Kick + perc | Places the scrape leading toward a new kick. |
| 808 + snare | Uses a modest EQ cut around the sharp rim zone. |
| 808 + hat | Leaves a dry narrow noise band above the sliding notes. |
| 808 + perc | Keeps the sweep low enough to hear the slide. |
| Snare + perc | Uses the scrape after the second rim with its attack tucked. |
| Hat + perc | Removes the last two closed hits over the rising texture. |

**Arrangement.** The grid gives a starting glide line. Keep the scrape off alternate bars, and reserve bigger kicks for sections where the bass exits or starts after the kick.

**Starting balance.** Anchor the knock. Start the sliding bass 1–4 dB below it, rim 2–4 dB below, hat 9–13 dB below and timed scrape peak 9–13 dB below. Check the quieter glides by ear through the pad. The scrape should leave headroom for the downbeat it announces.

**Kit check.** Verify detached glides and check settled pitches on held notes. Print at least eight kick/bass repetitions in mono. The scrape should peak near the next downbeat, so verify the real envelope timing and position its crest for the section.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [No Return Knock](#10-k-no-return-knock) | `1/40/108/98` · `7/40/97/98` |
| 808 | [No Return Slide 808](#10-b-no-return-slide-808) | `1+48/31/104/333` · `5/36/98/150` · `10+14/29/100/320` |
| Backbeat | [No Return Rim Snare](#10-s-no-return-rim-snare) | `8+10/58/108/120` · `12/58/103/118` |
| Hat role | [No Return Wiretick](#10-h-no-return-wiretick) | `3/69/82/50` · `4/70/63/45` · `6/69/73/47` · `7+32/72/53/36` · `10/69/80/49` · `11/71/65/41` |
| Percussion | [No Return Updraft](#10-p-no-return-updraft) | `12+86/60/84/600` |

### 10-B No Return Slide 808

**Sliding 808**. Dry main root and a quieter upper harmonic for audible motion. Mono plus always-portamento carries detached glides.

**Play.** MIDI 29–39. Demo 31→36→29. Gate 230–355 ms.

**Compatibility.** Tier 1, schema-targeted. Verify forced glide between detached notes.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.8` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.16` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.19` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=15` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.005 | 0 | 0.68 | 0.3 | 0.054 |
| ENV 2 · `env1` | 0.001 | 0 | 0.031 | 0 | 0.009 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+8` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `+8` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 61 | `kParamMode=kDiode1` · `kParamDrive=46` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=320` · `kParamGain1=-2.3` · `kParamFreq2=2930` · `kParamGain2=-2.1` |
| `fx2` | `FXComp` | 0 | 62 | `kParamThresh=0.47` · `kParamRatio=2.6` · `kParamAttack=13` · `kParamRelease=85` · `kParamMakeup=1` |

Clip the upper harmonic for glide audibility and leave the sharpest part of the rim’s range vacant.

**Global.** `master_volume=0.47` · `mono=true` · `poly_count=1` · `portamento_time=0.076` · `porta_always=true`.

**Verify.** Verify detached and overlapping glides, with enough hold to reach each settled pitch.

### 10-K No Return Knock

**Upper-punch kick**. Pitch bends rapidly into a compact higher bass-drum body with a small transient for sparse placement.

**Play.** MIDI 40, gate 98 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.76` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=8` · `fine=3` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0013 | 0 | 0.068 | 0 | 0.013 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.022 | 0 | 0.007 |
| ENV 3 · `env2` | 0.0005 | 0 | 0.011 | 0 | 0.007 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+35` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+19` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 57 | `kParamMode=kHardClip` · `kParamDrive=44` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=231` · `kParamGain1=-2.3` · `kParamFreq2=3020` · `kParamGain2=-1.2` |

Short body and small upper click leave the slide and rim easy to follow.

**Global.** `master_volume=0.5` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check the beat-1 kick is distinct at the 48 ms bass offset and the next hit stands alone.

### 10-S No Return Rim Snare

**Dry syncopated rim snare**. A dry pitched rim click and small shell with a quick narrow flash of filtered white noise.

**Play.** MIDI 58, gate 98–126 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=4` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=6` · `fine=-16` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.35` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.65` · `resonance=20` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0011 | 0 | 0.094 | 0 | 0.02 |
| ENV 2 · `env1` | 0.001 | 0 | 0.045 | 0 | 0.012 |
| ENV 3 · `env2` | 0.0005 | 0 | 0.017 | 0 | 0.007 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+45` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+36` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+14` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 52 | `kParamMode=kAsym` · `kParamDrive=41` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=510` · `kParamGain1=-1.8` · `kParamFreq2=3750` · `kParamGain2=1.5` |
| `fx2` | `FXComp` | 0 | 59 | `kParamThresh=0.43` · `kParamRatio=3.2` · `kParamAttack=7` · `kParamRelease=57` · `kParamMakeup=1` |

Keep a little shell impact in front of the drive so it remains a snare on smaller speakers.

**Global.** `master_volume=0.49` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The main crack should lead at the late syncopation without outstaying a short slide.

### 10-H No Return Wiretick

**Thin rapid hat**. A white hiss with a pinched pitch mode that lasts only the first part of the tick.

**Play.** MIDI 67–74. Demo 69, short gates 36–52 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=6` · `fine=19` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.36` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.45` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.74` · `resonance=8` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0009 | 0 | 0.037 | 0 | 0.011 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.012 | 0 | 0.006 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+25` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+21` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 44 | `kParamMode=kSoftClip` · `kParamDrive=25` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=4070` · `kParamGain1=-2` · `kParamFreq2=10500` · `kParamGain2=1` |

The thin top has enough short-band detail for doubles, leaving a dry pocket for the rim.

**Global.** `master_volume=0.47` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Pitch accents should differ at the very front and the small dry center stays consistent.

### 10-P No Return Updraft

**Reverse-style entry percussion**. Noise widens in brightness during an upward amplitude contour and stops abruptly. A small stereo tail frames the peak.

**Play.** MIDI 60, gate 600 ms. Grid starts on step 12 with +86 ms offset. Align the rendered crest against the desired kick.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.49` · `resonance=23` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.56 | 0.52 | 0.033 |

**LFOs**

LFO 1 · `lfo0` · `rate=2` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0, 0.5), (0.1, 0.04, 0.5), (0.35, 0.12, 0.5), (0.57, 0.34, 0.5), (0.75, 0.54, 0.5), (0.87, 1, 0.5), (0.91, 0.78, 0.5), (0.97, 0, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+56` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+24` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+16` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Tail | 17 | Sharper cut | More reflection following the sweep |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=3050` · `kParamGain1=-2.5` · `kParamFreq2=9200` · `kParamGain2=-0.8` |
| `fx1` | `FXReverb` | 0 | 10 | `kParamType=kSpace` · `kParamSize=31` · `kParamDelay=15` · `kParamWidth=85` |

Use a narrow initial band and keep the peak dry enough to announce the next kick.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Curve crest should occur near the end of the bar at nominal settings. Read back timing and align the rendered peak rather than assuming a fixed offset.

## 11 Fault Line

**Fast breaks and clipped digital drums · 168 BPM**

A compact synthetic break kit with a loud dry beat at full speed. A briefly driven bass turns the gaps into a groove, the snare bursts like a chopped break, and the small plastic percussion acts as a fill.

[Drain Story and stuttering percussion](https://pitchfork.com/reviews/albums/bladee-spiderr/) · [Evian Christ’s breakbeat and trance contrast](https://pitchfork.com/reviews/albums/evian-christ-revanchist/) · [Sound On Sound, mixing drums](https://www.soundonsound.com/techniques/mixing-multitracked-drums)

**Kick and 808.** Kick settles near MIDI 37 (69.30 Hz), designed for a short double on a quick grid. The demo 808 starts at MIDI 31 (49 Hz) on step 2. Keep each bass gate short enough to leave space for the next kick. The last kick window is filled by the high-contact percussion instead.

**Hat and backbeat.** Snare accent has a loud shell and narrowed wire; lower velocities leave the same shell articulating ghost notes. Hi-hat stays dry and very short so it can put accents between the snare ghosts.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Favors body and clears snap in the kick. |
| Kick + hat | Keeps the longest kick body below the dry chatter. |
| Kick + perc | Reserves the double-contact fill for gaps. |
| 808 + snare | Gives the shell a separate midrange area from the driven bass. |
| 808 + hat | Leaves dry chatter above the bass sustain. |
| 808 + perc | Places the pitched click above the pitch of the whole line. |
| Snare + perc | Keeps the fill away from the loud snare. |
| Hat + perc | Replaces the final closed tick with the double-contact fill. |

**Arrangement.** At full speed leave the note grid dry. For a breakdown run the same set at half-time and add more plastic hits in the empty subdivisions.

**Starting balance.** Start main snare and kick within about 2 dB. Relative to kick start the 808 3–6 dB below, hat 10–14 dB below and plastic fill 8–12 dB below. Balance the snare lane with backbeats first, then judge the built-in velocity contrast at the ghost hits.

**Kit check.** Check that soft snare ghosts remain soft when the kit plays at 168 BPM and every kick transient survives. Repeat the test with a synth pad in the mids and confirm the downbeat remains audible on one small speaker.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Fault Line Fast Beater](#11-k-fault-line-fast-beater) | `1/37/108/97` · `9/37/103/73` · `10/37/95/67` |
| 808 | [Fault Line Chopped 808](#11-b-fault-line-chopped-808) | `2/31/99/146` · `6/34/96/122` · `12/31/97/141` |
| Backbeat | [Fault Line Split Snare](#11-s-fault-line-split-snare) | `5/56/110/140` · `8/56/52/63` · `13/56/109/140` · `15/56/55/62` |
| Hat role | [Fault Line Tight Hat](#11-h-fault-line-tight-hat) | `3/68/82/48` · `4+8/68/61/37` · `7/68/86/48` · `8+41/68/59/34` · `11/68/74/42` · `14/68/66/39` |
| Percussion | [Fault Line Split Button](#11-p-fault-line-split-button) | `16/67/86/105` |

### 11-B Fault Line Chopped 808

**Short break-friendly 808**. A tuned root with an upper distorted flick that decays well ahead of the main body.

**Play.** MIDI 29–37. Demo 31 with 110–146 ms gates.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.79` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=soft_clip` · `warp_amount=0.26` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0036 | 0 | 0.25 | 0.13 | 0.03 |
| ENV 2 · `env1` | 0.0008 | 0 | 0.03 | 0 | 0.01 |
| ENV 3 · `env2` | 0.001 | 0 | 0.069 | 0 | 0.016 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+16` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+24` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 56 | `kParamMode=kSoftClip` · `kParamDrive=38` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=315` · `kParamGain1=-2` · `kParamFreq2=1460` · `kParamGain2=1` |

The upper flick suggests a chopped sample hit and leaves the main note tuned.

**Global.** `master_volume=0.51` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** End notes at the grid gates and check low tails between the fast kicks.

### 11-K Fault Line Fast Beater

**Short break kick**. A fast kick body and midrange beater with a deliberately short tail for doubles.

**Play.** MIDI 37, gate 97 ms for single hits and 67 ms for the short double.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.73` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=5` · `fine=11` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Brown` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.53` · `resonance=16` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0016 | 0 | 0.076 | 0 | 0.013 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.022 | 0 | 0.008 |
| ENV 3 · `env2` | 0.0006 | 0 | 0.015 | 0 | 0.006 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+34` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+22` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+21` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 59 | `kParamMode=kSoftClip` · `kParamDrive=36` |
| `fx1` | `FXComp` | 0 | 56 | `kParamThresh=0.44` · `kParamRatio=2.7` · `kParamAttack=8` · `kParamRelease=50` · `kParamMakeup=1` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=295` · `kParamGain1=-2.2` · `kParamFreq2=2750` · `kParamGain2=0.9` |

The compressor finishes its grip quickly enough for the second onset.

**Global.** `master_volume=0.5` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The second hit of the double should stand apart and stay present under the ghost snare.

### 11-S Fault Line Split Snare

**Breakbeat snare and ghosts**. A synthetic head with two fast shell modes and a narrow noisy wire. Velocity brings in the wire at stronger backbeats.

**Play.** MIDI 56, gate 65–143 ms depending on velocity.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=3` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=5` · `fine=-13` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=3` · `fine=21` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.31` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.63` · `resonance=17` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, C → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0012 | 0 | 0.108 | 0 | 0.022 |
| ENV 2 · `env1` | 0.001 | 0 | 0.065 | 0 | 0.014 |
| ENV 3 · `env2` | 0.0008 | 0 | 0.035 | 0 | 0.01 |
| ENV 4 · `env3` | 0.0005 | 0 | 0.016 | 0 | 0.006 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+32` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+29` | `false` | None | `false` |
| `env3` | `oscillator2.volume` | `+25` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+29` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 52 | `kParamMode=kTapeSat` · `kParamDrive=36` |
| `fx1` | `FXComp` | 0 | 68 | `kParamThresh=0.44` · `kParamRatio=3.2` · `kParamAttack=8` · `kParamRelease=59` · `kParamMakeup=1` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=610` · `kParamGain1=-2.1` · `kParamFreq2=3460` · `kParamGain2=1.4` |

Retain quick ghost response in the dry signal and let parallel compression support accents.

**Global.** `master_volume=0.51` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The ghost note must stay a light head-tap and a main hit should have extra wire and body.

### 11-H Fault Line Tight Hat

**Breakbeat closed hat**. A very short pink-noise shell with a little high metallic definition, giving uneven velocities clear roles.

**Play.** MIDI 68, gates 33–50 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=8` · `fine=20` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.33` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.5` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.67` · `resonance=10` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0013 | 0 | 0.036 | 0 | 0.012 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.012 | 0 | 0.007 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+27` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+23` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+7` | `true` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 36 | `kParamMode=kSoftSat` · `kParamDrive=20` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3800` · `kParamGain1=-1.9` · `kParamFreq2=9850` · `kParamGain2=1` |

The noise band stays above the snare wire and avoids long stereo buildup.

**Global.** `master_volume=0.48` · `mono=false` · `poly_count=9` · `portamento_time=0`.

**Verify.** Check 1/32 doubles and leave a dry gap after hat accents.

### 11-P Fault Line Split Button

**Double-contact plastic percussion**. A fast high plastic tone and a second, lower pitched impact with separate stage timing, plus a soft diffuse room.

**Play.** MIDI 64–71. Demo 67, gate 105 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=5` · `fine=16` · `volume=0.35` · `pan=7` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.26` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=10` · `fine=-18` · `volume=0` · `pan=3` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.001 | 0 | 0.079 | 0 | 0.019 |
| ENV 2 · `env1` | 0.012 | 0 | 0.016 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+34` | `false` | None | `false` |
| `velocity` | `oscillator0.warp_amount` | `+14` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 43 | `kParamMode=kAsym` · `kParamDrive=32` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=660` · `kParamGain1=-1.8` · `kParamFreq2=3750` · `kParamGain2=1` |
| `fx2` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=15` · `kParamDelay=12` · `kParamWidth=66` |

Two related physical contacts allow one MIDI note to serve as a brief fill.

**Global.** `master_volume=0.47` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** With the rhythm at speed, check that the button feels like a single rolling gesture.

## 12 Tinted Tail Lights

**Red Light-era melodic trap · 144 BPM**

A dry upper-bass kick and a soft, clearly tuned 808 that seems to follow its weight. The backbeat is compact, with a rounded center and a close, brushed edge. A thin silk hat marks the subdivisions, and two small accents let the melody stay foregrounded. Use “Obedient” as a reference for leaving the center of the song open, “College Boy” for the lighter bounce, and “Decay” for the distance between bright melody and close drums.

[Red Light label credits and track list](https://year0001.com/yr0048) · [Obedient video](https://www.youtube.com/watch?v=2KkMyDSrBVI) · [College Boy label audio](https://www.youtube.com/watch?v=DD9EPwMTAQw) · [The FADER on Decay](https://www.thefader.com/2018/05/02/bladee-decay-video-red-light-album)

**Kick and 808.** Kick body settles near MIDI 37 (69.30 Hz). The demo 808 uses MIDI 29 (43.65 Hz) for F and MIDI 32 (51.91 Hz) for a short A-flat answer. Bass enters 52 ms after the first kick and 62 ms after the second, with a softened onset and an octave layer that recedes before the root. Step 12 gives the kick a standalone low-end strike and its next bass note waits until step 13 +22 ms. Keep the same bass register if transposing the melodic phrase.

**Hat and backbeat.** The snare’s weight comes from two centered shell modes. Its pink wire sits primarily in a lower band than the hat. A tiny metal partial gives the hat a clear edge on strong hits, and its near-silent hat ghost starts 28 ms after the backbeat. On a brighter hook, keep the hat accents in the gaps and let the snare carry the first attack.

**Other pairings**

| Pairing | Design intent |
| --- | --- |
| Kick + snare | Keeps the kick’s upper click small and the shell in front. |
| Kick + hat | Lets softly filtered tick energy do the upper articulation without a bright beater. |
| Kick + perc | Places the dry right-hand rim on empty subdivisions. |
| 808 + snare | Lets the short A-flat tail sit under the backbeat at a low level. |
| 808 + hat | Keeps the held bass still while hat accents shift around it. |
| 808 + perc | Puts the woody rim above the fundamental and stays away from long low ring. |
| Snare + perc | Places both rim pickups off the main backbeat. |
| Hat + perc | Leaves the rim slots quiet and keeps the waterdrop’s first attack clear. |
| Additional voice | The left-leaning waterdrop answers the right-hand rim, lands away from the kick and center snare fronts, and uses the snare’s room with a slightly higher mix. |

**Arrangement.** The default grid gives the verse palette, with one waterdrop on the last step. Use the waterdrop once every two or four bars for more space. For a brighter hook move the 808 Glow macro from 24 to 43, raise the strong hat velocities by about 7, and keep the low-end offsets. For the more distant “Decay” mood, leave the rim out and lower the hat ghosts by around 8 velocity.

**Starting balance.** Anchor the Dash Kick. Start the Glow 808 about 2–4 dB below that peak and Velvet Wire 2–5 dB below. Start Silk Tick 10–14 dB below, Latch Rim 9–13 dB below, and Rain Drop 11–15 dB below. Give the waterdrop a little more tail than the rim so its depth comes from space rather than gain. Compare the grid with and without both percussion accents and check that the snare still leads the top end.

**Kit check.** At matching listening level, compare the first paired hit to the kick-only hit on step 12. The paired hit should gain depth while retaining the same short front. Fold the kit to mono and verify the snare stays centered and that the higher hat edge at +28 ms sounds like a quiet tick behind one backbeat. Test rim and waterdrop in the same mix section to check left and right balance.

**One-bar audition grid**

| Role | Preset | Step / MIDI note / velocity / gate ms |
| --- | --- | --- |
| Kick | [Tinted Tail Lights Dash Kick](#12-k-tinted-tail-lights-dash-kick) | `1/37/106/134` · `7/37/97/126` · `12/37/102/129` |
| 808 | [Tinted Tail Lights Glow 808](#12-b-tinted-tail-lights-glow-808) | `1+52/29/101/353` · `7+62/32/95/146` · `13+22/29/98/281` |
| Backbeat | [Tinted Tail Lights Velvet Wire](#12-s-tinted-tail-lights-velvet-wire) | `6+12/56/52/83` · `9/56/106/161` |
| Hat role | [Tinted Tail Lights Silk Tick](#12-h-tinted-tail-lights-silk-tick) | `3/66/79/57` · `5/66/70/52` · `8/66/60/44` · `9+28/66/46/43` · `12+27/66/55/48` · `14/66/81/57` · `15+16/66/61/48` |
| Percussion | [Tinted Tail Lights Latch Rim](#12-p-tinted-tail-lights-latch-rim) | `4+14/63/77/105` · `11+14/63/67/93` |
| Pitched percussion | [Tinted Tail Lights Rain Drop](#12-r-tinted-tail-lights-rain-drop) | `16/65/78/218` |

### 12-B Tinted Tail Lights Glow 808

**Soft melodic-trap 808**. A stable sine root with a quick rounded strike and a separately damped octave. Glow brightens the octave without raising the root or widening the bass.

**Play.** MIDI 29–36. Demo starts at MIDI 29. Gates 146–353 ms. Default Glow 24 and hook audition 43.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.79` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.2` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.52` · `resonance=11` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.007 | 0 | 0.47 | 0.23 | 0.061 |
| ENV 2 · `env1` | 0.001 | 0 | 0.036 | 0 | 0.011 |
| ENV 3 · `env2` | 0.004 | 0 | 0.147 | 0 | 0.027 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+12` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+23` | `false` | None | `false` |
| `macro0` | `oscillator1.warp_amount` | `+25` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Glow | 24 | Soft octave accent | More bent harmonics in the short octave accent |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 50 | `kParamMode=kTapeSat` · `kParamDrive=26` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=277` · `kParamGain1=-1.8` · `kParamFreq2=1710` · `kParamGain2=-1.1` |

The quiet octave supplies the front edge and the low mid cut keeps the rounded snare body easy to hear.

**Global.** `master_volume=0.53` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check that the octave leaves before the root, and listen for an audible difference between Glow 24 and 43 without a level jump under the kick.

### 12-K Tinted Tail Lights Dash Kick

**Short felt kick**. A rounded moving pitch body and a separately damped upper strike. The shorter decay makes room for the following 808.

**Play.** MIDI 37. Gate 126–134 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.76` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=3` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.23` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.54` · `resonance=10` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0024 | 0 | 0.109 | 0 | 0.018 |
| ENV 2 · `env1` | 0.0008 | 0 | 0.029 | 0 | 0.008 |
| ENV 3 · `env2` | 0.001 | 0 | 0.019 | 0 | 0.009 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+27` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+22` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 53 | `kParamMode=kSoftClip` · `kParamDrive=27` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=302` · `kParamGain1=-2.1` · `kParamFreq2=3580` · `kParamGain2=-1.4` |

Cut the low-mid cloud after the internal clip. Leave the very top to the hats and the snare.

**Global.** `master_volume=0.52` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check the felt edge at velocity 97 and confirm the full note still stays compact when the bass starts 52 ms in.

### 12-S Tinted Tail Lights Velvet Wire

**Melodic trap snare**. Two damped head tones support a short filtered pink wire. The backbeat stays dry through its first contact and trails into a modest close room.

**Play.** MIDI 56. Gate 83 ms for the quiet pickup or 161 ms for the main backbeat.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=1` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=9` · `fine=-16` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.34` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.59` · `resonance=15` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0015 | 0 | 0.124 | 0 | 0.025 |
| ENV 2 · `env1` | 0.001 | 0 | 0.069 | 0 | 0.016 |
| ENV 3 · `env2` | 0.0007 | 0 | 0.035 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+43` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+29` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+20` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+6` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 46 | `kParamMode=kTapeSat` · `kParamDrive=25` |
| `fx1` | `FXComp` | 0 | 64 | `kParamThresh=0.44` · `kParamRatio=2.7` · `kParamAttack=9` · `kParamRelease=61` · `kParamMakeup=1` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=470` · `kParamGain1=-1.7` · `kParamFreq2=3450` · `kParamGain2=1.1` |
| `fx3` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=19` · `kParamDelay=13` · `kParamWidth=66` |

Keep shell weight through a moderate parallel compression blend and the bright wire near the front.

**Global.** `master_volume=0.51` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Check velocity 52 against 106. The pickup should feel like a little shell tap. Main wire should speak before the quiet hat ghost.

### 12-H Tinted Tail Lights Silk Tick

**Soft pocket hat**. Pink noise has a faint metallic tick at the front and a lightly variable pan. Hard accents increase the noise level while the brief edge stays small.

**Play.** MIDI 66. Gate 43–57 ms. The backbeat ghost uses velocity 46.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=7` · `fine=16` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.22` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.49` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.66` · `resonance=9` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0027 | 0 | 0.058 | 0 | 0.016 |
| ENV 2 · `env1` | 0.0008 | 0 | 0.014 | 0 | 0.006 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+20` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+19` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+7` | `true` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 38 | `kParamMode=kTapeSat` · `kParamDrive=18` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3610` · `kParamGain1=-1.8` · `kParamFreq2=9200` · `kParamGain2=0.6` |

Trim the wire band while keeping enough fine top to place the ticks against a bright melody.

**Global.** `master_volume=0.48` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The full hit should read at low playback levels, and the late ghost should sit behind the wire rather than doubling its attack.

### 12-P Tinted Tail Lights Latch Rim

**Dry woody pickup**. Two short, closely panned tones define a woody rim with very little pink noise. Its middle register and dry attack separate it from the higher, wetter response.

**Play.** MIDI 61–67. Demo 63, gate 93–105 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=5` · `fine=-11` · `volume=0.37` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=3` · `fine=16` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.17` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=4` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.62` · `resonance=17` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0011 | 0 | 0.066 | 0 | 0.017 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.018 | 0 | 0.007 |
| ENV 3 · `env2` | 0.0007 | 0 | 0.024 | 0 | 0.01 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+30` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+20` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 41 | `kParamMode=kTapeSat` · `kParamDrive=21` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=690` · `kParamGain1=-1.5` · `kParamFreq2=3100` · `kParamGain2=1.1` |

Keep the latch dry with a small upper-mid presence and no shared room.

**Global.** `master_volume=0.46` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The dry contact should remain distinct in mono and its small pan offset should read as near-center.

### 12-R Tinted Tail Lights Rain Drop

**Pitched rubber answer**. A clean falling pop, a brighter bent chirp that clears first, and the velvet snare’s small room. It responds from slightly left of the center.

**Play.** MIDI 65–72. Demo 65, gate 218 ms, velocity 78. Play as a rare phrase end.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=0` · `fine=0` · `volume=0.46` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=4` · `fine=18` · `volume=0` · `pan=-11` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.34` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.64` · `resonance=12` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.185 | 0 | 0.047 |
| ENV 2 · `env1` | 0.0009 | 0 | 0.076 | 0 | 0.016 |
| ENV 3 · `env2` | 0.002 | 0 | 0.06 | 0 | 0.015 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+14` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `+36` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+34` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 43 | `kParamMode=kSoftSat` · `kParamDrive=21` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=440` · `kParamGain1=-2` · `kParamFreq2=2580` · `kParamGain2=1.2` |
| `fx2` | `FXReverb` | 0 | 14 | `kParamType=kVintage` · `kParamSize=19` · `kParamDelay=13` · `kParamWidth=66` |

Use the snare’s room dimensions, but leave more of the tail audible for the pitched answer.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** The F-root pop should still sing at the end of the pitch drop and sound smaller than the kick when the downbeat arrives under its tail.

## Bonus sounds

These 19 standalone recipes keep their original Glass & Concrete IDs. Use the index to choose a swap, an alternate texture or a transition for a kit.

| Bonus preset | Role | Where it fits |
| --- | --- | --- |
| [K01 Blacktop Punch](#k01-blacktop-punch) | Full-bodied hard trap kick | Swap for the short Skin Kick in Red Corridor when the kick should carry more weight. Let the 808 enter after the longer body. |
| [B01 Clear Ice](#b01-clear-ice) | Minimal single-oscillator long 808 | Try with Snow Glass for a more immediate, simpler sine bass. Check same-note repeats and small-speaker translation. |
| [B04 Redline Floor](#b04-redline-floor) | Sustained hard-clip 808 | Swap into Red Corridor with a separate kick. The upper octave holds through the note, giving the root a more continuous distorted texture. |
| [B05 Skate Rail](#b05-skate-rail) | Smoother glide 808 | Swap into No Return when the slide should stay rounder and the octave less gritty. Verify forced glide across the same bass notes. |
| [S03 Frosted Wire](#s03-frosted-wire) | Metallic flanged snare | Swap for Snow Glass Wire when the backbeat needs a clearly metallic late wash. Leave more room around it. |
| [S04 Three Palms](#s04-three-palms) | Dry standalone three-burst clap | Use in Arcade Carpet as a complete dry backbeat with a smooth, short noise tail. Use the kit’s snare and clap for the layered option. |
| [H04 Rain Hat](#h04-rain-hat) | Long soft open hat | Use with Blue Sodium as a broad offbeat wash or shorten the gate for a small pickup. Place the open hit in a gap in the breath-hat line. |
| [H05 Seed Packet](#h05-seed-packet) | Grain shaker | Use as a second rhythm voice in Afterhours Platform. Replace a few Lace hits; the two uneven grain contacts carry the subdivision. |
| [H07 Brass Needle](#h07-brass-needle) | Pitched ride bell | Use as an alternate timekeeper in the louder Service Entrance section. Leave the dry backbeat in the center and check pitch against the guitars. |
| [P03 Folding Keychain](#p03-folding-keychain) | Three-contact loose metal fill | Use as an occasional longer answer to the short chain hat in Copper Procession. Space it away from Foundry Bell. |
| [P04 Paper Tear](#p04-paper-tear) | Pressure-shaped paper scrape | Audition as a longer turn-around for Static Organ or underneath a quiet Velvet Wire pickup in Tinted Tail Lights. Give the moving scrape a gap after its onset. |
| [P05 Slush Tread](#p05-slush-tread) | Heel-to-grit footstep | Use as a sparse fill in Static Organ. Its quickly damped heel adds a low contact, so leave the kick lane clear for that hit. |
| [P07 Game Token](#p07-game-token) | Tuned digital fold-to-ping | Use where Arcade Carpet needs an upper melodic answer instead of the low wooden knock. Match the settled note to the song. |
| [P09 Gate Bell](#p09-gate-bell) | Long low bell impact | Use at a Copper Procession section boundary. Its pitch sits much lower and its room runs longer than the kit’s Foundry Bell. Clear a gap in the bass for the entrance. |
| [X02 Buffer Teeth](#x02-buffer-teeth) | Four-contact single-note stutter | Use as a last-beat fill in Fault Line. Remove nearby hat subdivisions to hear all four contacts. |
| [X03 Flare Down](#x03-flare-down) | Long downward laser bend | Use as an isolated pitch sweep before a new Red Corridor phrase. Leave the two-part spring for quicker hits. |
| [X04 Signal Debris](#x04-signal-debris) | Upward digital accent in stepping static | Use in the gap after a Static Organ lyric. This gesture extends past the relay’s two short contacts. |
| [X05 Sinkhole](#x05-sinkhole) | Two-stage sub impact | Use on a section entry in Red Corridor or Copper Procession. Let this hit own the sub while its pitch settles. |
| [X06 Glass Stairwell](#x06-glass-stairwell) | Opposing-tone shimmer tail | Use behind a transition in Blue Sodium or UV Steps. Trigger for the bloom and leave a gap for the stereo tail. |

### K01 Blacktop Punch

**Hard trap kick**. A short, centered punch with a sharp front edge and a fast-settling low body. The filtered white transient dies before the body.

**Play.** MIDI 34, hold 200 ms. Pair with B01 or a later-entering B04.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.78` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.65` · `resonance=11` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.001 | 0 | 0.145 | 0 | 0.025 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.024 | 0 | 0.007 |
| ENV 3 · `env2` | 0.0005 | 0 | 0.01 | 0 | 0.006 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+46` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+27` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 69 | `kParamMode=kSoftClip` · `kParamDrive=46` |
| `fx1` | `FXComp` | 0 | 73 | `kParamThresh=0.43` · `kParamRatio=3.4` · `kParamAttack=9` · `kParamRelease=62` · `kParamMakeup=1` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=275` · `kParamGain1=-2.2` · `kParamFreq2=2850` · `kParamGain2=1` |

Clip for density, leave the compressor attack slow enough to preserve the strike, then clear low-mid buildup.

**Global.** `master_volume=0.5` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Alternate it against the 808 and check that the attack stays audible without a second low note.

### B01 Clear Ice

**Clean long 808**. A centered sine with a short strike and a clear, decaying tuned sustain. Very light saturation adds translation.

**Play.** MIDI 29–35. Start at 29 and compare 180 ms taps with 850 ms holds.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.81` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 1.15 | 0.13 | 0.095 |
| ENV 2 · `env1` | 0.0008 | 0 | 0.043 | 0 | 0.013 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+16` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 37 | `kParamMode=kSoftSat` · `kParamDrive=17` |

Keep the fundamental centered and leave space around the decay.

**Global.** `master_volume=0.55` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Tune against the settled tail and confirm no sustained pitch displacement from the transient contour.

### B04 Redline Floor

**Hard clipped rage 808**. Dense bass with a longer harmonic edge fed by a folded octave layer. A stable root carries the weight.

**Play.** MIDI 28–36. Start at 31. Use 240–750 ms holds beside K01.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.81` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.22` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=fold` · `warp_amount=0.33` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.83 | 0.2 | 0.084 |
| ENV 2 · `env1` | 0.0005 | 0 | 0.047 | 0 | 0.012 |
| ENV 3 · `env2` | 0.002 | 0 | 0.135 | 0 | 0.02 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+23` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `+16` | `false` | None | `false` |
| `env2` | `oscillator1.warp_amount` | `+24` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 67 | `kParamMode=kHardClip` · `kParamDrive=64` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=335` · `kParamGain1=-2.1` · `kParamFreq2=2950` · `kParamGain2=-1.8` |
| `fx2` | `FXComp` | 0 | 60 | `kParamThresh=0.47` · `kParamRatio=2.7` · `kParamAttack=19` · `kParamRelease=90` · `kParamMakeup=1` |

Hard clip creates deliberate grind. A post-clip EQ cut restrains the buzz and slower compression evens the hold.

**Global.** `master_volume=0.41` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** At the loudest note, verify the low fundamental still leads and that the clip lives inside the FX rather than at output.

### B05 Skate Rail

**Gliding 808**. Smooth note-to-note glides with enough octave content to hear the movement in a dense beat.

**Play.** MIDI 29–39. Try 31→36 both separated by 25 ms and with 35 ms overlap.

**Compatibility.** Tier 1, schema-targeted. Verify forced glide between detached notes.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.78` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.13` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.15` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.72 | 0.28 | 0.091 |
| ENV 2 · `env1` | 0.001 | 0 | 0.035 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+12` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 56 | `kParamMode=kSoftClip` · `kParamDrive=34` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=235` · `kParamGain1=-1.8` · `kParamFreq2=1150` · `kParamGain2=1.1` |

Mild clipping makes the glide audible above the sub.

**Global.** `master_volume=0.5` · `mono=true` · `poly_count=1` · `portamento_time=0.083` · `porta_always=true`.

**Verify.** Verify forced glide on separated notes, settled pitch at the destination and smooth level through overlaps. Glide duration varies with the interval.

### S03 Frosted Wire

**Cold industrial snare**. A compact shell under a thinner, icy wash. A gently flanged noise spectrum gives the tail a metallic edge.

**Play.** MIDI 57, hold 280 ms. Place on backbeats in sparse arrangements.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=2` · `fine=8` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=1` · `fine=-22` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.29` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.48` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.59` · `resonance=24` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.001 | 0 | 0.225 | 0 | 0.044 |
| ENV 2 · `env1` | 0.001 | 0 | 0.063 | 0 | 0.013 |
| ENV 3 · `env2` | 0.001 | 0 | 0.111 | 0 | 0.02 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+36` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+30` | `false` | None | `false` |
| `env2` | `filter0.cutoff` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXFlanger` | 0 | 21 | `kParamRate=0.41` · `kParamDepth=23` · `kParamFeedback=18` · `kParamWidth=105` |
| `fx1` | `FXDistortion` | 0 | 42 | `kParamMode=kAsym` · `kParamDrive=32` |
| `fx2` | `FXReverb` | 0 | 11 | `kParamType=kSpace` · `kParamSize=28` · `kParamDelay=18` · `kParamWidth=78` |

Flange at low blend for metallic motion, then give the dry strike a small amount of space.

**Global.** `master_volume=0.48` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The shell should remain centered in mono and the metallic wash should recede without a dominant whistle.

### S04 Three Palms

**Short drum-machine clap**. Three close, descending hits excite a band-passed white-noise layer. A lower continuous level makes the separate bursts read as hands with a short tail.

**Play.** MIDI 60, hold 170 ms. Test accents and ghost claps.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.13` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.65` · `resonance=21` · `drive=9` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.001 | 0 | 0.124 | 0 | 0.03 |

**LFOs**

LFO 1 · `lfo0` · `rate=10` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 1, 0.5), (0.043, 0.92, 0.5), (0.08, 0, 0.5), (0.125, 0, 0.5), (0.146, 0.82, 0.5), (0.182, 0.76, 0.5), (0.221, 0, 0.5), (0.258, 0, 0.5), (0.279, 0.69, 0.5), (0.32, 0.56, 0.5), (0.389, 0, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+56` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+12` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+18` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Room | 17 | Short close clap | More late hand-slap ambience |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 49 | `kParamMode=kSoftClip` · `kParamDrive=34` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=520` · `kParamGain1=-1.9` · `kParamFreq2=3650` · `kParamGain2=1.4` |
| `fx2` | `FXReverb` | 0 | 6 | `kParamType=kVintage` · `kParamSize=22` · `kParamDelay=9` · `kParamWidth=76` |

Stay dry at the default so the three bursts remain distinct.

**Global.** `master_volume=0.53` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Confirm a quick triplet-like cluster and a continuous, fading tail. The three maxima should arrive in order during the first part of the hit.

### H04 Rain Hat

**Soft open hat**. Longer band-limited pink-noise hat with a lightly beating high pair and a damped stereo tail.

**Play.** MIDI 62, hold 340 ms. Play behind soft claps or shorten the note to 90 ms for a tuck.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=4` · `fine=-18` · `volume=0.13` · `pan=-12` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.2` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=9` · `fine=20` · `volume=0.11` · `pan=12` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.52` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.69` · `resonance=12` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.33 | 0 | 0.083 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `oscillator3.volume` | `+19` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+16` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Mist | 20 | Closer rhythmic wash | More diffuse stereo tail |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=2750` · `kParamGain1=-1.1` · `kParamFreq2=8100` · `kParamGain2=-1.2` |
| `fx1` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=30` · `kParamDelay=18` · `kParamWidth=78` |

Keep the diffuse tail low by default so the hi-hat can sit under bright pads.

**Global.** `master_volume=0.49` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Listen for soft air ahead of the ambience specifically at the lower velocity. The metal pair should stay secondary to the noise.

### H05 Seed Packet

**Shaker**. A two-stroke filtered-noise contour suggests grains striking the front and rear of a small container.

**Play.** MIDI 60, hold 180 ms. Alternate velocities 50 and 96 on the subdivisions.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.15` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.67` · `resonance=17` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.146 | 0 | 0.031 |

**LFOs**

LFO 1 · `lfo0` · `rate=10` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.25, 0.5), (0.075, 1, 0.5), (0.2, 0.27, 0.5), (0.34, 0.07, 0.5), (0.5, 0.1, 0.5), (0.61, 0.72, 0.5), (0.84, 0.25, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+53` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+17` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+12` | `true` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 42 | `kParamMode=kTapeSat` · `kParamDrive=22` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=2150` · `kParamGain1=-1.8` · `kParamFreq2=7000` · `kParamGain2=1.2` |

Keep processing close and let velocity do most of the articulation.

**Global.** `master_volume=0.48` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Two contacts should be audible from a single held note, with the second quieter and broader.

### H07 Brass Needle

**Ride bell**. A short high ping with two non-octave partials and quiet noise underneath. A very shallow chorus adds a second impression of metal.

**Play.** MIDI 69, hold 440 ms. Alternate ride accents and lower-velocity ghosts.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=3` · `fine=2` · `volume=0.35` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=4` · `fine=-19` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=10` · `fine=24` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.63` · `resonance=10` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, C → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0015 | 0 | 0.372 | 0 | 0.088 |
| ENV 2 · `env1` | 0.001 | 0 | 0.092 | 0 | 0.025 |
| ENV 3 · `env2` | 0.001 | 0 | 0.207 | 0 | 0.037 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+31` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+25` | `false` | None | `false` |
| `env1` | `oscillator3.volume` | `+18` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+13` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 11 | `kParamRate=0.39` · `kParamDepth=2.4` · `kParamDelay=4.5` · `kParamFeedback=8` · `kParamFilt=5700` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=2600` · `kParamGain1=-2.2` · `kParamFreq2=8600` · `kParamGain2=-0.8` |

Use the chorus lightly so pitch identity survives rolls.

**Global.** `master_volume=0.49` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The strike should stay pointed on eighth notes. Fold to mono and check none of the first hit disappears.

### P03 Folding Keychain

**Metal object rattle**. Filtered white noise and two folded metal tones. Three irregular contacts with widening gaps make one hit suggest loose metal.

**Play.** MIDI 65, hold 280 ms. Use as a pickup or a one-note fill.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=8` · `fine=-31` · `volume=0` · `pan=-11` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.35` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=3` · `fine=25` · `volume=0` · `pan=13` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.42` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.07` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.69` · `resonance=23` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.001 | 0 | 0.248 | 0 | 0.041 |

**LFOs**

LFO 1 · `lfo0` · `rate=5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.86, 0.5), (0.034, 1, 0.5), (0.102, 0, 0.5), (0.208, 0, 0.5), (0.236, 0.77, 0.5), (0.33, 0, 0.5), (0.497, 0, 0.5), (0.522, 0.6, 0.5), (0.656, 0.14, 0.5), (0.765, 0, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.volume` | `+40` | `false` | None | `false` |
| `lfo0` | `oscillator1.volume` | `+32` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+37` | `false` | None | `false` |
| `random1` | `oscillator1.pan` | `+9` | `true` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXFlanger` | 0 | 26 | `kParamRate=0.61` · `kParamDepth=30` · `kParamFeedback=22` · `kParamWidth=145` |
| `fx1` | `FXDistortion` | 0 | 46 | `kParamMode=kSoftClip` · `kParamDrive=32` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=5200` · `kParamGain1=-2.7` · `kParamFreq2=10500` · `kParamGain2=-0.8` |

A frequency cut after flanging and clipping keeps the little impacts from turning piercing.

**Global.** `master_volume=0.47` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Confirm you can hear separate contacts and that the flanger stays behind the metal.

### P04 Paper Tear

**Scraped foley backbeat**. An onset, a gathering scrape and a small tuck at the end. Filter motion makes one pink-noise source suggest changing pressure on paper.

**Play.** MIDI 60, hold 480 ms. Use on an empty upbeat or below 12-S Velvet Wire.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.18` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.48` · `resonance=28` · `drive=8` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.385 | 0 | 0.048 |

**LFOs**

LFO 1 · `lfo0` · `rate=5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.43, 0.5), (0.05, 0.18, 0.5), (0.13, 0.47, 0.5), (0.19, 0.29, 0.5), (0.31, 0.68, 0.5), (0.38, 0.43, 0.5), (0.49, 0.83, 0.5), (0.55, 0.58, 0.5), (0.62, 1, 0.5), (0.76, 0.46, 0.5), (0.8, 0.54, 0.5), (0.89, 0.14, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+58` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+17` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 60 | `kParamMode=kTapeSat` · `kParamDrive=41` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3100` · `kParamGain1=-2.2` · `kParamFreq2=8500` · `kParamGain2=-1.1` |

Firmer saturation brings out the scrape while the dry ending preserves timing.

**Global.** `master_volume=0.48` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Listen for the scrape building after the first grain and stopping cleanly. Use quieter velocities for a softer scrape.

### P05 Slush Tread

**Synthetic footstep**. A soft heel thump meets a double pink-noise crust. Subtle pan variation gives repeated steps some movement.

**Play.** MIDI 43, hold 480 ms. Try alternating velocities 57, 88 and 102.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=4` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.09` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.49` · `resonance=22` · `drive=6` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.37 | 0 | 0.05 |
| ENV 2 · `env1` | 0.002 | 0 | 0.094 | 0 | 0.022 |

**LFOs**

LFO 1 · `lfo0` · `rate=5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.16, 0.5), (0.055, 0.82, 0.5), (0.17, 0.24, 0.5), (0.26, 0.08, 0.5), (0.4, 0.15, 0.5), (0.45, 1, 0.5), (0.59, 0.43, 0.5), (0.72, 0.62, 0.5), (0.91, 0.11, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+48` | `false` | None | `false` |
| `env1` | `oscillator0.pitch` | `+18` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+58` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+14` | `true` | None | `false` |
| `velocity` | `oscillator3.volume` | `+11` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 48 | `kParamMode=kSoftSat` · `kParamDrive=33` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=185` · `kParamGain1=-2.2` · `kParamFreq2=2900` · `kParamGain2=1.4` |
| `fx2` | `FXReverb` | 0 | 7 | `kParamType=kVintage` · `kParamSize=20` · `kParamDelay=7` · `kParamWidth=60` |

Keep the heel solid and the ground texture just behind it.

**Global.** `master_volume=0.5` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The heel should lead, with two less forceful noise contacts. Check repeated steps for balance and excess rumble.

### P07 Game Token

**Arcade percussion**. A small hit whose upper spectrum starts folded and resolves to a clear tuned ping. A contrasting lower partial keeps it percussive.

**Play.** MIDI 64–76. Start at 69, hold 280 ms, and play a short answer figure.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.48` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=fold` · `warp_amount=0.17` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=7` · `fine=-17` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=7` · `fine=20` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B, C → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0015 | 0 | 0.232 | 0 | 0.071 |
| ENV 2 · `env1` | 0.001 | 0 | 0.052 | 0 | 0.015 |
| ENV 3 · `env2` | 0.004 | 0 | 0.112 | 0 | 0.024 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.warp_amount` | `+26` | `false` | None | `false` |
| `env1` | `oscillator1.volume` | `+31` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+24` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+24` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Trail | 24 | Close tuned token | More stereo decay around the ping |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=1900` · `kParamGain1=-1.6` · `kParamFreq2=6900` · `kParamGain2=1.1` |
| `fx1` | `FXReverb` | 0 | 10 | `kParamType=kSpace` · `kParamSize=24` · `kParamDelay=20` · `kParamWidth=85` |

Predelay leaves the tonal resolve and contact exposed before the stereo tail arrives.

**Global.** `master_volume=0.47` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** At the macro maximum, confirm the pitch still becomes clear and the room leaves gaps for vocals.

### P09 Gate Bell

**Dark martial impact**. Large, low bell with two increasingly inharmonic modes and a short grit layer. The strike descends into a darker tail.

**Play.** MIDI 48, hold 1100 ms. Use for an isolated accent or as the final hit of a fill.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=0` · `fine=0` · `volume=0.54` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=1` · `fine=34` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.2` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=2` · `fine=-34` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Brown` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.49` · `resonance=23` · `drive=10` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, C → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.97 | 0 | 0.17 |
| ENV 2 · `env1` | 0.001 | 0 | 0.139 | 0 | 0.03 |
| ENV 3 · `env2` | 0.002 | 0 | 0.335 | 0 | 0.072 |
| ENV 4 · `env3` | 0.001 | 0 | 0.047 | 0 | 0.013 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+14` | `false` | None | `false` |
| `env1` | `oscillator1.volume` | `+37` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+29` | `false` | None | `false` |
| `env3` | `oscillator3.volume` | `+43` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 55 | `kParamMode=kDiode2` · `kParamDrive=45` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=295` · `kParamGain1=-2.7` · `kParamFreq2=2700` · `kParamGain2=-1.4` |
| `fx2` | `FXReverb` | 0 | 20 | `kParamType=kHall` · `kParamSize=48` · `kParamDelay=27` · `kParamWidth=74` |

Distort the short strike, shave excess ring and place the result in a darker space.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Check that the large tail stays distinct from the 808 and that the longest notes leave enough space after the strike.

### X02 Buffer Teeth

**Stutter fill**. Four uneven, increasingly digital contacts from clipped tonal edges and filtered noise. Each strike gets more space as it falls away.

**Play.** MIDI 68, hold 520 ms. Trigger once in the last part of a phrase.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=6` · `fine=-19` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=quantize` · `warp_amount=0.31` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.035` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.6` · `resonance=19` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.001 | 0 | 0.45 | 0.25 | 0.041 |

**LFOs**

LFO 1 · `lfo0` · `rate=2` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.88, 0.5), (0.045, 0.73, 0.5), (0.073, 0, 0.5), (0.133, 0, 0.5), (0.151, 1, 0.5), (0.191, 0.67, 0.5), (0.216, 0, 0.5), (0.335, 0, 0.5), (0.355, 0.84, 0.5), (0.415, 0.56, 0.5), (0.446, 0, 0.5), (0.65, 0, 0.5), (0.671, 0.71, 0.5), (0.752, 0.33, 0.5), (0.8, 0, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.volume` | `+52` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+39` | `false` | None | `false` |
| `lfo0` | `oscillator0.warp_amount` | `+27` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+14` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 62 | `kParamMode=kHardClip` · `kParamDrive=47` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3900` · `kParamGain1=-2.9` · `kParamFreq2=9800` · `kParamGain2=-2` |
| `fx2` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=13` · `kParamDelay=21` · `kParamWidth=81` |

Clip for the digital edge, then tame the bright range before the short room.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Confirm four clear attacks when the note is held. Check whether the last two contacts need air from neighboring hats.

### X03 Flare Down

**Laser-zap drum effect**. A falling main tone over a faster upper chirp. The dry impact leads a broad reflection.

**Play.** MIDI 55–67. Start at 60, hold 400 ms, and space full sweeps at least a beat apart.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=-1` · `semitone=7` · `fine=0` · `volume=0.51` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=fold` · `warp_amount=0.26` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=8` · `fine=18` · `volume=0` · `pan=-7` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.31` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.61` · `resonance=11` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0015 | 0 | 0.296 | 0 | 0.066 |
| ENV 2 · `env1` | 0.0007 | 0 | 0.184 | 0 | 0.03 |
| ENV 3 · `env2` | 0.001 | 0 | 0.079 | 0 | 0.024 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+51` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+38` | `false` | None | `false` |
| `env2` | `oscillator1.pitch` | `+36` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+20` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Shadow | 18 | Closer falling hit | Broader reflective tail |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 51 | `kParamMode=kOverdrive` · `kParamDrive=46` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=440` · `kParamGain1=-1.8` · `kParamFreq2=3300` · `kParamGain2=-2.2` |
| `fx2` | `FXReverb` | 0 | 13 | `kParamType=kSpace` · `kParamSize=33` · `kParamDelay=32` · `kParamWidth=85` |

The overdrive gives the pitch bend edge and the post-drive EQ restrains the chirp.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The body should fall through the chirp rather than linger as a static note. Use the end note as the pitch reference.

### X04 Signal Debris

**Fractured static accent**. A narrow-band pink-noise burst opens in steps while a quiet digital pitch starts low and flicks upward.

**Play.** MIDI 60, hold 410 ms. Use where a line ends or when a drum pattern drops out.

**Compatibility.** Tier 1, schema-targeted. Verify the note-triggered LFO shape and timing.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=5` · `fine=12` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=quantize` · `warp_amount=0.4` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.15` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.53` · `resonance=28` · `drive=10` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.325 | 0 | 0.053 |
| ENV 2 · `env1` | 0.001 | 0 | 0.095 | 0 | 0.026 |
| ENV 3 · `env2` | 0.003 | 0 | 0.151 | 0 | 0.041 |

**LFOs**

LFO 1 · `lfo0` · `rate=5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.57, 0.5), (0.062, 0, 0.5), (0.17, 0, 0.5), (0.19, 0.7, 0.5), (0.25, 0.33, 0.5), (0.32, 0.33, 0.5), (0.34, 0.94, 0.5), (0.41, 0.08, 0.5), (0.55, 0.08, 0.5), (0.58, 0.62, 0.5), (0.76, 0.25, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `-30` | `false` | None | `false` |
| `env2` | `oscillator0.volume` | `+32` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+47` | `false` | `macro0` | `false` |
| `lfo0` | `filter0.cutoff` | `+19` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+10` | `true` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Fragments | 80 | Stepped filtering with a quieter noise layer | Strong stepped noise bursts |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 57 | `kParamMode=kAsym` · `kParamDrive=52` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=3300` · `kParamGain1=-2.7` · `kParamFreq2=8800` · `kParamGain2=-1.7` |
| `fx2` | `FXReverb` | 0 | 14 | `kParamType=kSpace` · `kParamSize=32` · `kParamDelay=23` · `kParamWidth=87` |

Asymmetrical distortion adds grain, with a cut after it to leave room for adjacent cymbals.

**Global.** `master_volume=0.46` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The upward tone should read as an accent inside the static, with a quieter textured tail after the hit.

### X05 Sinkhole

**Sub impact**. A falling low body with a slow, shallow pitch component and a short filtered strike above it.

**Play.** MIDI 31–36. Start at 33 and hold 1200 ms. Use as an isolated section-entry effect.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.78` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=6` · `fine=15` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.22` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Brown` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.52` · `resonance=18` · `drive=9` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 1.04 | 0 | 0.17 |
| ENV 2 · `env1` | 0.001 | 0 | 0.108 | 0 | 0.027 |
| ENV 3 · `env2` | 0.003 | 0 | 0.44 | 0 | 0.05 |
| ENV 4 · `env3` | 0.001 | 0 | 0.094 | 0 | 0.022 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+28` | `false` | None | `false` |
| `env2` | `oscillator0.pitch` | `+8` | `false` | None | `false` |
| `env3` | `oscillator1.volume` | `+42` | `false` | None | `false` |
| `env3` | `oscillator3.volume` | `+37` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 62 | `kParamMode=kSoftClip` · `kParamDrive=55` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=255` · `kParamGain1=-1.8` · `kParamFreq2=3600` · `kParamGain2=-1.7` |
| `fx2` | `FXComp` | 0 | 69 | `kParamThresh=0.44` · `kParamRatio=3` · `kParamAttack=14` · `kParamRelease=112` · `kParamMakeup=1` |

Keep all the space in the envelope. Clip and compress inside the preset to keep the long transient in proportion.

**Global.** `master_volume=0.43` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Confirm two-stage settling, no release click and a centered low body. Check the tail together with any active 808.

### X06 Glass Stairwell

**Shimmer and transition tail**. A pair of detuned high tones approach their final pitch from opposite directions. A slow lift of pink air connects the tones to a wide hall.

**Play.** MIDI 60–69. Start at 64, hold 900 ms and audition the decay without a following hit.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=-18` · `volume=0.39` · `pan=-14` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=20` · `volume=0.29` · `pan=14` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.62` · `resonance=14` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.105 | 0 | 0.7 | 0.12 | 0.32 |
| ENV 2 · `env1` | 0.003 | 0 | 0.29 | 0 | 0.11 |
| ENV 3 · `env2` | 0.082 | 0 | 0.49 | 0 | 0.16 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+25` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `-22` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+39` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+21` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Distance | 40 | Clearer moving tones | More distant hall around the tones |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 17 | `kParamRate=0.48` · `kParamDepth=5.4` · `kParamDelay=8` · `kParamFeedback=10` · `kParamFilt=7800` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=850` · `kParamGain1=-2.3` · `kParamFreq2=5600` · `kParamGain2=1.3` |
| `fx2` | `FXReverb` | 0 | 30 | `kParamType=kHall` · `kParamSize=59` · `kParamDelay=32` · `kParamWidth=93` |

Chorus adds slight motion before the hall. The dry layers carry the opposing pitch gestures.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Check for a soft bloom without a hard onset, an audible pitch crossing or approach, and a stereo tail that stays clear in mono.

## Additional Bladee listening references

| Records or recordings | What to try in the combined pack | Sources |
| --- | --- | --- |
| **Gluee**, **AvP** and **D&G**. Start with “Deletee,” “Spellbound,” “First Crush,” and “Numb/Beverly Hills.” | **Snow Glass** for a soft-focus center. Try **B01 Clear Ice** for a simpler bass or **S03 Frosted Wire** for the colder part of the early palette. | [Gluee tracks and credits](https://www.drainarchive.com/discography/gluee) · [AvP and D&G discography](https://www.drainarchive.com/artists/bladee) · [D&G label credits](https://year0001.com/yr0037) |
| **Trash Island**. Use “Western Union” and “Victim” for melodic bounce and the balance between rhythmic parts. | **Arcade Carpet** with the dry Thumb Snap and **P07 Game Token** for a tuned answer. Use **Tinted Tail Lights** for a rounder center. | [Trash Island label credits](https://year0001.com/yr0092) |
| **Ste the Beautiful Martyr 1st Attempt**, **Ingen hör / Förstelnad**, and **Love Is A State / Eyelash**. These offer later Lusi, Woesum, Yung Sherman and Felix Lee touchstones. | **Tinted Tail Lights** or **Arcade Carpet** for the melodic side. Try **Blue Sodium** and **X06 Glass Stairwell** where the beat needs to leave more room. | [Ste the Beautiful Martyr credits](https://www.thefader.com/2025/04/30/bladee-new-ep-ste-the-beautiful-martyr-1st-attempt/) · [Ingen hör / Förstelnad](https://stereogum.com/2482122/bladee-ingen-hor-forstelnad/music) · [Love Is A State / Eyelash](https://pitchfork.com/news/listen-to-two-new-bladee-songs/) |
| **Varg²™**, DJ Billybool and Skrillex collaborations. Compare “C2E” and “SHINIE” with “BLOMSTERTID” and “Real Spring.” | **Copper Procession** with **X04 Signal Debris** supplies a darker club palette. **UV Steps** fits the brighter entrance-and-release idea. | [Varg²™ on Resident Advisor](https://ra.co/dj/varg2tm) · [SHINIE release](https://cease2exist.bandcamp.com/track/shinie) · [BLOMSTERTID official video](https://www.youtube.com/watch?v=ftcFKr8nXmk) · [Real Spring](https://pitchfork.com/news/skrillex-and-bladee-share-video-for-new-song-real-spring-watch/) |
| **Sulfur Surfer 3Dlux**, “Eternal Martyr,” and “ØPHELIAS II.” Compare the recent martial material with the guitar-led collaborations. | **Copper Procession** for the martial pulse and **Service Entrance** for the guitar setting. **P09 Gate Bell** and **X05 Sinkhole** work as isolated section entrances. | [Sulfur Surfer 3Dlux](https://www.thefader.com/2026/12/04/bladee-sulfur-surfer-3dlux-surprise-new-songs) · [Këkht Aräkh collaboration](https://pitchfork.com/reviews/albums/kekht-arakh-morning-star/) · [ØPHELIAS II official video](https://www.youtube.com/watch?v=NfVH-3_HrNU) |
