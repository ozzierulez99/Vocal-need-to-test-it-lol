# Effects Overdrive

## 24 effect-first patch recipes for Serum 2 and serum-mcp

Each patch starts with an extreme effect setting and a source built to feed it. A quiet sine gives a wavefolder room to generate the attack. An understated organ chord gives Dimension room to take over the stereo image. A short pluck makes it possible to hear Bode move the spectrum from one repeat to the next.

There are **16 core recipes and 8 conditional recipes**. The bank covers all 16 FX classes listed in the supplied snapshot, including two Bode designs and all three splitter types. All settings were checked against the supplied *Serum Sound Design Standard* and its serum-mcp 0.1.0 snapshot `eada85a87f529e39f0c735d403c1067e00bbcc6c`. **23 recipes pass the embedded client schema as written.** X03 passes the effect-specific range and type checks and requires a client that accepts an explicit Boolean in Delay parameters. Native generation, readback, loading and audio auditions for these presets are pending.

**[Patch index](#patch-index) · [Audition guide](#how-to-play-the-extremes) · [Compiler handoff](#compiler-handoff)**

## Patch index

[Folding, clipping and drive](#folding-clipping-and-drive) · [Chorus, flange, phase and width](#chorus-flange-phase-and-width) · [Space and late arrivals](#space-and-late-arrivals) · [Compression, EQ and resonance](#compression-eq-and-resonance) · [Conditional effects and split racks](#conditional-effects-and-split-racks)

| Recipe | Effect at the center | Compatibility |
| --- | --- | --- |
| [D01 Folded Tines](#d01-folded-tines) | 100% Linear Fold and input-level articulation | Core |
| [D02 Squashed Wire](#d02-squashed-wire) | 100% Hard Clip with deliberate dyad interaction | Core |
| [D03 Raster Flute](#d03-raster-flute) | 100% Downsample on a narrow flute-like input | Core |
| [D04 Tape Slab](#d04-tape-slab) | 100% high-drive Tape Sat with a clean-root excitation | Core |
| [M01 No Dry Glass](#m01-no-dry-glass) | 100% chorus as a lead | Core |
| [M02 Chorus Room Only](#m02-chorus-room-only) | 100% chorus with heavy feedback on short chords | Core |
| [M03 Feedback Rail](#m03-feedback-rail) | Near-max flanger depth and high feedback | Core |
| [M04 Wide Turning Phase](#m04-wide-turning-phase) | Deep phaser with high feedback and twelve requested poles | Core |
| [M05 Seven from One](#m05-seven-from-one) | Seven Hyper voices, wide detune and high wet mix | Core |
| [M06 Side Door Organ](#m06-side-door-organ) | Maximum Dimension Size and 97% Dimension Wet | Core |
| [S01 Hall with No Source](#s01-hall-with-no-source) | 100% Hall from brief pitched impulses | Core |
| [S02 Abyss Pedal](#s02-abyss-pedal) | 100% Abyss around a longer note | Core |
| [S03 Room Lands Late](#s03-room-lands-late) | 218 ms predelay makes a late second arrival | Core |
| [A01 After the Squeeze](#a01-after-the-squeeze) | 100% compressor with fast attack and strong recovery | Core |
| [A02 White Cutout](#a02-white-cutout) | Two wide EQ moves produce a thin accent | Core |
| [A03 Filter Pressure](#a03-filter-pressure) | 100% wet insert filter with high resonance and drive | Core |
| [X01 Bell at the Wrong Frequency](#x01-bell-at-the-wrong-frequency) | 100% frequency shift for an inharmonic strike | Conditional |
| [X02 Steps out of Tune](#x02-steps-out-of-tune) | Bode regeneration and displaced reflections | Conditional |
| [X03 All Repeats](#x03-all-repeats) | 100% free-time stereo Delay with heavy feedback | Conditional |
| [X04 Stretched Room Skin](#x04-stretched-room-skin) | 100% Convolve with large stretch of the verified default IR | Conditional |
| [X05 Wide with a Spine](#x05-wide-with-a-spine) | Utility Width 500 around a quiet side input | Conditional |
| [X06 Clean Root Broken Top](#x06-clean-root-broken-top) | Two bands, with hard fold and chorus on the highs | Conditional |
| [X07 Broken Edges](#x07-broken-edges) | Mid/Side, with heavy drive and chorus on the sides | Conditional |
| [X08 Three Floors](#x08-three-floors) | Three bands, with high wet hall and mid fold | Conditional |

## How to play the extremes

| If you want | Start with | How the input and output are designed |
| --- | --- | --- |
| An entire lead made out of chorus taps | **M01 No Dry Glass** | The source is intentionally narrow and mostly sinusoidal. A softened attack keeps the delay taps from spraying clicks. Center starts at zero for a full-wet chorus. |
| Short chords with a large stereo footprint | **M02 Chorus Room Only** or **M06 Side Door Organ** | A short input lets the feedback or Dimension carry width. Listen to a dyad and a triad at the same perceived level before reaching for a denser chord. |
| New harmonics that evolve through a note | **D01 Folded Tines** or **D04 Tape Slab** | Independent attack harmonics and envelope changes feed less or more energy into the nonlinear stage over the note. Keep the dry excitation and effect order intact when comparing settings. |
| A texture that becomes an accent | **M03 Feedback Rail**, **A03 Filter Pressure**, or **X01 Bell at the Wrong Frequency** | A short transient exposes the resonant color. Use a few empty subdivisions to hear what happens after the initial sound. |
| Rhythm from the tail | **S03 Room Lands Late** or **X03 All Repeats** | Very short gates leave between-event space. S03 has a direct hit and delayed hall onset. X03 waits for two channel delays and then repeats. |
| A large sound with a steady bass or center | **X06 Clean Root Broken Top** or **X07 Broken Edges** | The aggressive effects work on a selected part of the signal. Audition in mono and inspect the split before comparing it with a serial stack. |
| A non-diatonic return that grows out of a clean note | **X02 Steps out of Tune** | The played note supplies an anchor, and each trip through Bode can change the frequency spacing you hear. Put the tail in a gap so the changing resonances have time to read. |

## Sound design and production references

| Technique | What the recipes take from it | Sources |
| --- | --- | --- |
| Chorus, flanging, phasing and Hyper/Dimension | Modulated copies can supply an entire voice or interact with a direct signal. M01 and M02 remove the original from the chorus blend. M03 and M04 keep some direct tone for the swept notches. M05 delegates the density to Hyper, and M06 pushes Dimension’s size and its own mix. | [Sound On Sound on modulation effects](https://www.soundonsound.com/sound-advice/modulation-effects) · [Xfer Serum 2 manual](https://xferrecords.com/web-manual/serum-2/welcome) · [Xfer Serum 2 FX overview](https://static.xferrecords.com/Serum%202%20What%27s%20New.pdf) |
| Nonlinear processing and downsampling | Drive changes both tone and dynamics. Pitches played into a common nonlinear stage can add audible intermodulation. D02 makes that part of a sparse dyad; D03 starts with narrower input to make the alias color easier to control. | [Sound On Sound on clipping and harmonics](https://www.soundonsound.com/techniques/new-harmonics) · [Sound On Sound on aliases and intermodulation](https://www.soundonsound.com/techniques/when-should-you-use-oversampling) |
| Reverb predelay and impulse response | A full-wet hall can carry the note on its own. Long predelay separates the strike from the room onset. Convolution imposes a specific impulse response on the input, which is why X04 needs the installed default IR identified and verified. | [Sound On Sound on reverb controls](https://www.soundonsound.com/techniques/reverb-what-do-all-those-knobs-do) · [Sound On Sound on creative convolution](https://www.soundonsound.com/techniques/creative-convolution-new-sounds-impulse-responses) |
| Compression as envelope shaping | A fast attack and longer release can change which part of a note feels loud. A01 uses a separately enveloped transient to push into the compressor, then lets the quieter held note show through during recovery. | [Sound On Sound mix-compression guide](https://www.soundonsound.com/techniques/sos-guide-mix-compression) |
| Additive frequency shifting | A Bode-style shift adds an offset in Hz to spectral components, so the original intervals can become inharmonic. X01 treats this as tuned-input percussion. X02 lets shifting and feedback color each return. | [Apple’s frequency-shifter reference](https://help.apple.com/logicpro/mac/9.1.6/en/logicpro/effects/chapter_9_section_7.html) · [Xfer Serum 2 FX overview](https://static.xferrecords.com/Serum%202%20What%27s%20New.pdf) |
| Compiler behavior | Fixed parameter units need readback. The upstream tool shows a successful off-sync Delay test with a literal Boolean. It also documents how the flat rack list is consumed by splitter branch counts. | [serum-mcp parameter notes and calibration](https://github.com/Celian-mrc/serum-mcp/blob/main/docs/PARAMETER_SCHEMA.md) · [serum-mcp generation guidance](https://github.com/Celian-mrc/serum-mcp/blob/main/src/serum_mcp/server.py) |

### Three arrangement tests

| Setting | Pairing | Test |
| --- | --- | --- |
| Melodic cloud rap | **Tinted Tail Lights** drums, a short classic key and **M01 No Dry Glass** | Play the chorus lead only in a vocal gap. Hold one note and then shorten its gate. Check which version leaves the vocal and snare the clearer entrance. |
| Industrial trap | **Red Corridor** drums with **D02 Squashed Wire** or **D04 Tape Slab** | Use a clipped stab over a bass rest, or trial Tape Slab as the sustained bass on its own. A/B the finished clipping at the same listening level and compare the hardest two hits in mono. |
| Club or wide melodic hook | **UV Steps** drums with **M05 Seven from One** and an isolated **S03 Room Lands Late** | Put the Hyper on the hook note. Place the late-room strike so the reverb arrives in an empty subdivision, and check the wet tail across the bar boundary at the actual BPM. |

## Compiler handoff

- Build each recipe from a fresh initialized fixture. Use the title and sonic description for the preset fields. A/B/C, Noise and Sub are physical slots 0–4. Filter 1 is index 0 and Filter 2 remains off. `master` bypasses the voice filter into the main FX rack. `filter` passes through Filter 1 and into the same rack. Use the exact order on rack 0. The three conditional split recipes include branch counts and post-recombination FX placement. Any later rack units beyond the counted branch entries process the combined signal.
- Factory dependencies are the standard’s table aliases and exact listed frame values. **Analog/Basic Shapes.wav** at position 0 is the expected sine. The other requested aliases are **Analog/Basic Mini.wav**, **Analog/PWM Juno.wav**, **S2 Tables/Analog/DM - OSCAR.wav** and **S2 Tables/Digital/JF Flute.wav**. Verify installed assets and frame audibility before generating. The bank uses built-in Sub shapes and factory White or Pink noise where shown. X04 also depends on a verified built-in default impulse response.
- Preserve amount scales and flags as written. FX wet is 0–100, cutoff for the voice filter and FX Filter is normalized, and envelope timings are seconds. Delay times use seconds in verified off-sync mode. Reverb predelay and compressor attack and release use milliseconds. Threshold is normalized and makeup is a gain factor. Chorus delay and depth are approximate ms on the supplied interface. Chorus, flanger and phaser rate values are raw recipe controls. Bode Shift, Range, DelayTime and Width need verification with the native preset. Preserve each listed `kParam` field and keep unlisted controls at the initialized native values.
- Keep the FX Filter type supplied by the initialized insert. A03 requests cutoff, resonance, drive and wet only. EQ uses the initialized band shapes and gains or frequencies listed in the recipe. The recipe tables show a dash for modules that omit `wet`. In X05 specifically, verify the absence of an unintended Utility wet override. The compressor setting throughout is conventional. No alternate routing needs a custom transfer curve or binary edit.
- For X03 verify that the installed public tool accepts Boolean `false` inside the Delay parameter dictionary and that readback preserves the native off-sync state. Using a number or string changes the meaning of the recipe. If the available client rejects the Boolean, report X03 as blocked on that client. For X04 verify and document the actual fixture’s default IR identity and its playback. The splitters and Bode have individual checks in their recipes. When a conditional control fails its check, keep that recipe’s verification status conditional. [Upstream Delay and splitter notes](https://github.com/Celian-mrc/serum-mcp/blob/main/docs/PARAMETER_SCHEMA.md)

## Release audition

1. **Compare the excitation and the finished patch.** Solo one note with the rack bypassed, then restore the hero effect and match perceived output level before judging the difference. Try the written quick gate and a longer one. Play louder velocity and a tighter voicing to see where the effect becomes too dense for the song.
2. **Measure recovery or ring-out.** For a compressor or feedback recipe, hear one full decay, then try a fast repeated pair and a denser bar. Check the loudest accent and the summed output for clipping, hard whistles or tails that crowd the next phrase. Keep the written extreme setting for the initial test and trim the listening level first.
3. **Fold to mono.** Compare the wet onset, tonal center and long tail. For the splitter presets, verify branch order and audition bands independently with supported inspection or testing before judging the rejoined patch.
4. **Record validation separately.** Generate a native preset and compare readback against the recipe. Check that the plugin loads, then test the MIDI audition and macro endpoints in Serum. The gain, width, time and other audible outcomes become verified when those tests pass.

## Folding, clipping and drive

### D01 Folded Tines

**Effect first.** Linear Fold at 100% wet and Drive 81. A sine with a changing input level lets the fold determine the attack and decay colors.

**Wavefold mallet**. The tone arrives nearly bare, blooms briefly into bright folded harmonics, then winds back to a relatively pure pitch as the input falls. A quiet octave supports the hammer.

**In the mix.** Use as a tuned percussion hook over soft cloud drums or as a few bright answering strikes around a pad.

**Play.** MIDI 60→65→69 at velocity 73/95/82, with 110–260 ms gates. Compare Pressure 0, 43 and 100.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.54` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=3` · `volume=0` · `pan=4` · `unison=1` · `detune=0` · `filter_routing=master` |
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
| ENV 1 · `env0` | 0.0035 | 0 | 0.38 | 0.18 | 0.082 |
| ENV 2 · `env1` | 0.002 | 0 | 0.075 | 0 | 0.018 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+23` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+20` | `false` | None | `false` |
| `macro0` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Pressure | 43 | Less level into Linear Fold | More excitation and harmonic motion into Linear Fold |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 100 | `kParamMode=kLinFold` · `kParamDrive=81` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=430` · `kParamGain1=-2.2` · `kParamFreq2=4900` · `kParamGain2=-4.3` |
| `fx2` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=12` · `kParamWidth=63` |

The post-fold cut damps the new upper harmonics. Leave the fold fully wet and adjust the excitation with Pressure.

**Global.** `master_volume=0.4` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** The brighter fold should be strongest at the front of accented hits and decay to a clear pitch. Check high notes for harsh aliases and low notes for excessive wool.

### D02 Squashed Wire

**Effect first.** Hard Clip at Drive 91 and 100% wet. Two notes into the same clipper create the rough chord edge.

**Hard-clip dyad stab**. A saw-based dyad stab with a shorter pure octave accent. The top-mode decay makes the follow-through less dense.

**In the mix.** A clipped answer between snare hits or a short rage hook accent. Keep the voicing to one note or a fifth in the displayed register.

**Play.** MIDI 55/62 for 155 ms at velocity 88, then 58/65 at 103. Compare an isolated MIDI 62. Use up to two overlapping voices.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=7` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.56` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.57` · `resonance=13` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.189 | 0.006 | 0.056 |
| ENV 2 · `env1` | 0.0011 | 0 | 0.045 | 0 | 0.013 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+34` | `false` | None | `false` |
| `velocity` | `oscillator4.volume` | `+18` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 100 | `kParamMode=kHardClip` · `kParamDrive=91` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=290` · `kParamGain1=-3.4` · `kParamFreq2=4320` · `kParamGain2=-4` |
| `fx2` | `FXComp` | 0 | 43 | `kParamThresh=0.52` · `kParamRatio=2.1` · `kParamAttack=13` · `kParamRelease=71` · `kParamMakeup=1` |

Each voice is filtered before the notes sum into the clipper. Take out excess sub and high grit after it.

**Global.** `master_volume=0.36` · `mono=false` · `poly_count=2` · `portamento_time=0`.

**Verify.** Listen for clear pitches and controlled difference tones. Compare the bypassed and clipped chord at matched output and check the high notes at accent velocity.

### D03 Raster Flute

**Effect first.** Downsample mode at Drive 77 and 100% wet. A narrow source gives the rate reduction a stable pitch to work over.

**Sample-rate-collapse lead**. A flute-like center and small octave-tip transient become a rough digital lead. Upper details turn into artifacts that move with the played pitch.

**In the mix.** Use as a low-level melodic answer in Spiderr or Cold Visions territory. Sparse notes give the digital edge a clear rhythm.

**Play.** Test MIDI 59→64→67 with 0.18–0.32 s notes at velocity 80/96/85. Compare MIDI 72 briefly for brightness.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=flute` · `table_position=142` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.55` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=11` · `volume=0` · `pan=-7` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.52` · `resonance=11` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.012 | 0 | 0.38 | 0.63 | 0.12 |
| ENV 2 · `env1` | 0.002 | 0 | 0.09 | 0 | 0.028 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+28` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+13` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-32` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Restore | 0 | Full downsample block | Some clean tone blended back in |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 100 | `kParamMode=kDownsample` · `kParamDrive=77` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=730` · `kParamGain1=-1.8` · `kParamFreq2=4810` · `kParamGain2=-5.6` |
| `fx2` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=17` · `kParamDelay=14` · `kParamWidth=65` |

Pre-filter to let the effect create the grit. Use post EQ to trim the result while preserving the input that feeds it.

**Global.** `master_volume=0.39` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Confirm the Downsample mode has loaded and check how the grit changes with Drive on the installed build. At default, the pitch should stay clearer than the sharpest aliases.

### D04 Tape Slab

**Effect first.** Tape Sat at Drive 94 and 100% wet. A short higher harmonic pushes the drive harder at the attack.

**Driven tape bass pedal**. A narrow centered bass with substantial tape-driven midrange. The upper tone quickly fades, leaving the underlying triangle as the foundation.

**In the mix.** Use as a bass feature under a sparse kick. A steady note in the upper sub register keeps the overdrive rhythmic and legible.

**Play.** MIDI 32→35→37, at velocity 83, 92 and 98. Use 240–560 ms gates and audition in mono alongside the kick.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.24` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=triangle` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.6` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.5` · `resonance=11` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0045 | 0 | 0.62 | 0.44 | 0.066 |
| ENV 2 · `env1` | 0.0016 | 0 | 0.082 | 0 | 0.026 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+42` | `false` | None | `false` |
| `velocity` | `oscillator4.volume` | `+16` | `false` | None | `false` |
| `macro0` | `oscillator0.volume` | `+14` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Strike | 23 | Less octave excitation | A denser saturated front |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 100 | `kParamMode=kTapeSat` · `kParamDrive=94` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=252` · `kParamGain1=-2.8` · `kParamFreq2=3480` · `kParamGain2=-3.1` |
| `fx2` | `FXComp` | 0 | 60 | `kParamThresh=0.48` · `kParamRatio=2.7` · `kParamAttack=16` · `kParamRelease=105` · `kParamMakeup=1` |

Compress lightly after distortion and leave the focused root in the center.

**Global.** `master_volume=0.38` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check the low pitch settles cleanly and the effect stays controlled under longer notes. Compare on small speakers as well as full-range playback.

## Chorus, flange, phase and width

### M01 No Dry Glass

**Effect first.** Chorus at 100% wet, Depth 23 and Delay 16. The moving delay voices are the lead.

**Fully wet chorus lead**. A near-sine tone with one quiet bent upper note feeds the modulated stereo copies. Mild attack softening prevents a naked click across the delayed voices.

**In the mix.** Use a single melodic answer after a vocal phrase, around MIDI 61–74. The effect gives a larger melody a softer, less centered reflection.

**Play.** Hold MIDI 64 for 1.3 s, then play 67→72 on 0.33 s gates at velocity 85. Center 0 leaves the chorus fully wet. Compare mono and stereo at both macro endpoints.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.63` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=4` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.28` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.58` · `resonance=9` · `drive=1` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.02 | 0 | 0.39 | 0.72 | 0.16 |
| ENV 2 · `env1` | 0.018 | 0 | 0.15 | 0 | 0.06 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+31` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+10` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-24` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Center | 0 | Fully wet delayed voices | More dry centered tone |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 100 | `kParamRate=0.37` · `kParamDepth=23` · `kParamDelay=16` · `kParamFeedback=17` · `kParamFilt=6100` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=360` · `kParamGain1=-2.1` · `kParamFreq2=4300` · `kParamGain2=-2` |
| `fx2` | `FXDistortion` | 0 | 36 | `kParamMode=kTapeSat` · `kParamDrive=17` |

Run the high-depth chorus after a narrow input. Center adds back a little oscillator signal when the lead needs a firmer position.

**Global.** `master_volume=0.4` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** At full wet the onset should have a small delay and movement should be obvious through the hold. Check that the delayed attack stays audible and the pitch survives mono.

### M02 Chorus Room Only

**Effect first.** Chorus at 100% wet and Feedback 54, with a small slow rate and substantial depth.

**Fully wet chord key**. Short pulse chords feed resonant chorus taps. The gated source leaves the impression of a soft chord suspended in a moving room.

**In the mix.** Use to fill gaps under a strong hook in the Red Light or 333 pocket. Ninths and open inversions give the taps more room.

**Play.** Play MIDI 57/64/67 for 0.23 s at velocity 76, then 60/67/72 on 0.27 s gates at 84. Listen to the trails and test a quick next chord.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=pwm` · `table_position=103` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.45` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=3` · `volume=0.22` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.61` · `resonance=14` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.28 | 0.2 | 0.11 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `filter0.cutoff` | `+15` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-19` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Contact | 0 | Delayed chorus chord dominates | Some dry chord onset returns |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 100 | `kParamRate=0.15` · `kParamDepth=20` · `kParamDelay=17` · `kParamFeedback=54` · `kParamFilt=4800` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=310` · `kParamGain1=-3` · `kParamFreq2=3520` · `kParamGain2=-2.7` |

Use short pitched input and trim the bands the feedback makes prominent.

**Global.** `master_volume=0.37` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** Verify the full-wet delay and rising width. At the given feedback the trail should die out. Compare the two chord voicings in mono and check the post-chorus EQ against the driest macro setting.

### M03 Feedback Rail

**Effect first.** Flanger Depth 96 and Feedback 84. Wet 57 preserves the mix of direct and delayed audio that creates the comb notches.

**High-feedback flanger texture**. Narrowed white noise and a woody tone create a short metallic sweep. A tuned impulse makes the moving resonances audible around a dry break.

**In the mix.** Use as an industrial fill or a short held rise in a trap beat. Leave room in the neighboring hat lane as the metal passes.

**Play.** MIDI 62, velocity 93 and 0.54 s hold; compare a 0.22 s hold. Raise Rail if the insert tail is stronger than the source.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.36` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.26` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.61` · `resonance=17` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.43 | 0.2 | 0.126 |
| ENV 2 · `env1` | 0.001 | 0 | 0.16 | 0 | 0.052 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator3.volume` | `+52` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+14` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-22` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Rail | 0 | Prominent comb movement | Less wet comb contribution |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXFlanger` | 0 | 57 | `kParamRate=0.41` · `kParamDepth=96` · `kParamFeedback=84` · `kParamWidth=150` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=1830` · `kParamGain1=-4.3` · `kParamFreq2=4800` · `kParamGain2=-5.3` |
| `fx2` | `FXComp` | 0 | 75 | `kParamThresh=0.41` · `kParamRatio=4.1` · `kParamAttack=2.7` · `kParamRelease=114` · `kParamMakeup=1` |

Pre-filter the noise and follow the feedback effect with broad peak control and fast compression.

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Check the native feedback and the depth at low playback level. The pronounced peaks should move and decay with note-off. Compare stereo and mono for a usable transient.

### M04 Wide Turning Phase

**Effect first.** Phaser Depth 92, Feedback 78 and 12 requested poles. The source has a broad upper spectrum for the moving notches.

**Regenerative phaser lead**. A steady saw remains audible while the strongest midrange color changes through a held note.

**In the mix.** Try as a held counterline under an arpeggio or as a sustained second color during an industrial transition.

**Play.** MIDI 58, 63 and 67 at velocity 83, hold each 1.15 s. Compare Angle with a single 0.22 s gate.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_mini` · `table_position=96` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.2` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.49` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.64` · `resonance=13` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.013 | 0 | 0.51 | 0.69 | 0.14 |
| ENV 2 · `env1` | 0.012 | 0 | 0.18 | 0 | 0.054 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+14` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-27` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Angle | 0 | Large phase movement and strong texture | More direct held pitch |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXPhaser` | 0 | 64 | `kParamRate=0.46` · `kParamDepth=92` · `kParamFeedback=78` · `kParamFreq=1200` · `kParamNumPoles=12` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=325` · `kParamGain1=-2.2` · `kParamFreq2=3390` · `kParamGain2=-3.1` |
| `fx2` | `FXComp` | 0 | 51 | `kParamThresh=0.48` · `kParamRatio=2.5` · `kParamAttack=12` · `kParamRelease=94` · `kParamMakeup=1` |

Give the filter a small onset so the first sweep has harmonics to work over. The post-chain reins in the loudest midrange.

**Global.** `master_volume=0.4` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Verify the native pole setting and confirm moving bands through the hold. With small voicings and mono check the primary pitch stays strong while the color turns.

### M05 Seven from One

**Effect first.** Hyper at 7 voices, Detune 77 and 94% wet. It receives a narrow core, with the source oscillator unison set to one.

**Hyper unison ribbon**. A compact analog tone grows into a restless wide sustain. A quiet octave flicker expires early enough for a long ribbon to blossom.

**In the mix.** Good Luck, Crest and loud melodic hooks. Use one note high, or one interval only, over a dry low end and transient-rich drums.

**Play.** Play MIDI 65/67/72 as separate notes at velocity 83. Hold the last for 1.4 s. Check a two-note MIDI 64/71 voicing.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_warm` · `table_position=93` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.57` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.64` · `resonance=11` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.026 | 0 | 0.49 | 0.72 | 0.18 |
| ENV 2 · `env1` | 0.007 | 0 | 0.115 | 0 | 0.036 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+26` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+13` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-26` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Anchor | 0 | The Hyper voices dominate | More of the narrow initial tone |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXHyperD` | 0 | 94 | `kParamRate=47` · `kParamDetune=77` · `kParamUnison=7` · `kParamDimESize=10` · `kParamDimEWet=0` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=290` · `kParamGain1=-2.9` · `kParamFreq2=3940` · `kParamGain2=-2.4` |
| `fx2` | `FXReverb` | 0 | 9 | `kParamType=kHall` · `kParamSize=24` · `kParamDelay=21` · `kParamWidth=72` |

Hyper supplies the density. Use limited chord polyphony, then soften the crowded upper band.

**Global.** `master_volume=0.36` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Read back the seven-voice setting and check center stability on a mono sum. At the listed wet mix the source body should stay recognizable under the moving copies.

### M06 Side Door Organ

**Effect first.** Dimension Size 100 and Dimension Wet 97. Hyper runs with one voice and shallow detune.

**Maximum-Size Dimension stab**. A small centered organ-style chord sends a wide delayed outline around its notes. The source has a firm core to help protect mono sum.

**In the mix.** Use as a garage or dance-pop offbeat chord. The vocal and kick can stay in the middle while the stab appears near the sides.

**Play.** Play MIDI 60/67/72 with a 0.15 s gate at velocity 87. Repeat in mono, then play 62/69 at velocity 76 for 0.25 s.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.43` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=3` · `volume=0.29` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=square` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.21` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.59` · `resonance=14` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.005 | 0 | 0.26 | 0.17 | 0.079 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `filter0.cutoff` | `+15` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXHyperD` | 0 | 64 | `kParamRate=9` · `kParamDetune=4` · `kParamUnison=1` · `kParamDimESize=100` · `kParamDimEWet=97` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=300` · `kParamGain1=-2.7` · `kParamFreq2=4010` · `kParamGain2=-2` |
| `fx2` | `FXDistortion` | 0 | 43 | `kParamMode=kSoftSat` · `kParamDrive=19` |

A short dry register and cut low midrange make very wide Dimension useful on a rhythmic chord.

**Global.** `master_volume=0.41` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Read back Dimension and Hyper’s separate controls. Check that the center reads and that note-off remains distinct at the project tempo.

## Space and late arrivals

### S01 Hall with No Source

**Effect first.** Hall at 100% wet, Size 89 and 38 ms predelay. Short pitched impulses let the room become the instrument.

**Fully wet melodic hall**. Each key excites a short sine and a little tuned octave. Their brief contour feeds a long, pitched space that keeps ringing after release.

**In the mix.** Use as a held harmony in the 333 or Crest palette, or leave one note in the gap before the verse. Let the next dry instrument carry the attack.

**Play.** Tap MIDI 60/67 at velocity 78 for 130 ms. Leave two seconds after note-off. Repeat with only MIDI 67 at velocity 96.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.53` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=6` · `volume=0` · `pan=7` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.59` · `resonance=9` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.005 | 0 | 0.12 | 0 | 0.051 |
| ENV 2 · `env1` | 0.003 | 0 | 0.065 | 0 | 0.024 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+29` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+16` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-21` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Presence | 0 | Wet hall supplies the entire first sound | Some of the original key attack returns |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 100 | `kParamType=kHall` · `kParamSize=89` · `kParamDelay=38` · `kParamWidth=94` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=310` · `kParamGain1=-3.6` · `kParamFreq2=3820` · `kParamGain2=-2.7` |
| `fx2` | `FXComp` | 0 | 44 | `kParamThresh=0.53` · `kParamRatio=2.1` · `kParamAttack=19` · `kParamRelease=116` · `kParamMakeup=1` |

Shape the finished room after it is generated. Keep the short excitation exact so the reverb has a clear chord to distribute.

**Global.** `master_volume=0.42` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The first clearly audible event should be the room. The two-tone voicing should remain intelligible and the wet field should fade far enough before a second chord.

### S02 Abyss Pedal

**Effect first.** Abyss at 100% wet and Size 95 with zero predelay. A long, narrow drone feeds the room until the end of a vocal line.

**Fully wet low-middle drone**. A mellow pulse and a quiet higher mode build a sustained field. A brief filter opening lets the notes appear and then sink back into the wet signal.

**In the mix.** Use one note before a section opens, or a fifth above a long 808 when the sub has a separate, clean register. Save this for choruses and transitions with time for the tail.

**Play.** Hold MIDI 55 for 1.7 s at velocity 80, check MIDI 60 for a second test. Leave three seconds after the note-off to measure how long the tail actually rings.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=pwm` · `table_position=96` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.48` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=-7` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.5` · `resonance=11` · `drive=1` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.16 | 0 | 0.74 | 0.58 | 0.25 |
| ENV 2 · `env1` | 0.2 | 0 | 0.52 | 0.37 | 0.23 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+28` | `false` | None | `false` |
| `env1` | `filter0.cutoff` | `+14` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+10` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 100 | `kParamType=kAbyss` · `kParamSize=95` · `kParamDelay=0` · `kParamWidth=86` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=235` · `kParamGain1=-4.4` · `kParamFreq2=3400` · `kParamGain2=-2.9` |

Use the EQ entirely on the wet field. A slow pitch-stable source gives the long tail a harmonic anchor.

**Global.** `master_volume=0.39` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Verify the Abyss algorithm and full wet mix. The held tone should stay legible and the tail should have a usable fade in stereo and mono. Check the lower register against the song bass.

### S03 Room Lands Late

**Effect first.** Hall with 218 ms predelay, Size 24 and 73% wet. The short first hit leaves a gap before the room arrives.

**Long-predelay rhythmic chop**. A dry high wood-like knock appears first. A second, diffuse wave enters when the gated source has almost finished.

**In the mix.** Arrange the room arrival between drum hits in a sparse hook. At 138 BPM, 218 ms is close to an eighth note. Place the trigger to suit the actual rendered gap.

**Play.** MIDI 67 at velocity 89 with a 92 ms gate, then MIDI 72 with a 78 ms gate. Trigger one event and hear both arrivals before trying it against the grid.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.55` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=16` · `volume=0` · `pan=4` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.63` · `resonance=14` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0015 | 0 | 0.073 | 0 | 0.034 |
| ENV 2 · `env1` | 0.0006 | 0 | 0.024 | 0 | 0.009 |
| ENV 3 · `env2` | 0.0007 | 0 | 0.013 | 0 | 0.008 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+27` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+24` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-25` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Direct | 0 | Large late response | Closer attack and quieter room |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 73 | `kParamType=kHall` · `kParamSize=24` · `kParamDelay=218` · `kParamWidth=81` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=470` · `kParamGain1=-2` · `kParamFreq2=3930` · `kParamGain2=-2.6` |

Peak control comes from the clean short source and a moderate overall level. Predelay supplies the second attack.

**Global.** `master_volume=0.45` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The early knock and later room should sound like two usable gestures. Check predelay with a waveform and verify the room starts away from the next main snare.

## Compression, EQ and resonance

### A01 After the Squeeze

**Effect first.** Compressor at 25:1, 0.8 ms attack, 178 ms release and 100% wet. A short bright burst pushes the gain down so the tail can rise as the compressor recovers.

**Compressor-shaped stab**. A fast noise and octave strike sit over a quieter pitched hold. Strong hits should recede at first and then open the steady middle of the note.

**In the mix.** Play a stuttering synth part between trap backbeats or put a loud note in front of a series of quiet ones.

**Play.** MIDI 57 (velocity 110, 0.30 s), then MIDI 62 (velocity 67, 0.22 s) with around 65 ms of space. Follow with a 240 ms gap and try the quiet note again.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.48` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=5` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.21` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.62` · `resonance=16` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0018 | 0 | 0.42 | 0.37 | 0.11 |
| ENV 2 · `env1` | 0.0007 | 0 | 0.087 | 0 | 0.023 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+44` | `false` | None | `false` |
| `env1` | `oscillator3.volume` | `+27` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+18` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-28` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Transient | 0 | Entire signal compressed | Some dry contact returns |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXComp` | 0 | 100 | `kParamThresh=0.27` · `kParamRatio=25` · `kParamAttack=0.8` · `kParamRelease=178` · `kParamMakeup=1.35` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=335` · `kParamGain1=-2.2` · `kParamFreq2=4090` · `kParamGain2=-1.7` |

Keep the transient capable of pushing the compressor, then use mild post EQ. The recorded output should leave ample room for the stronger drum hits.

**Global.** `master_volume=0.39` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** At matched output, check that the fast side of the envelope is compressed and recovery is audible. Two loud hits must remain separate at the intended tempo. Confirm threshold is treated as a normalized control.

### A02 White Cutout

**Effect first.** EQ Band 1 at −22 dB and Band 2 at +16 dB using the initialized band shapes. The broad level difference supplies the character.

**EQ-carved melodic accent**. A quiet sine and a short bright saw-like layer have enough spectrum to remain playable through the large EQ moves. The after-image is much thinner than the muted source.

**In the mix.** Use as a bright hollow signal in a narrow opening. Keep it clear of splashy hats and place the pitch a register above a vocal.

**Play.** MIDI 64 at velocity 82 for 0.25 s, then MIDI 69 at 95. Compare the dry tuning and the EQ-carved shape at a matched perceived level.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.41` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_mini` · `table_position=96` · `octave=0` · `semitone=0` · `fine=7` · `volume=0` · `pan=4` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.61` · `resonance=13` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.005 | 0 | 0.24 | 0.18 | 0.086 |
| ENV 2 · `env1` | 0.0018 | 0 | 0.14 | 0 | 0.034 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+26` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=420` · `kParamGain1=-22` · `kParamFreq2=2720` · `kParamGain2=16` |
| `fx1` | `FXComp` | 0 | 61 | `kParamThresh=0.45` · `kParamRatio=2.5` · `kParamAttack=6` · `kParamRelease=65` · `kParamMakeup=1` |

Feed the EQ conservatively and use a low master setting. Let the dramatic frequency-to-frequency difference remain obvious.

**Global.** `master_volume=0.3` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Confirm initialized EQ band shapes and the actual high emphasis. Check output headroom at MIDI 69 and keep boosted peaks below clipping. The apparent pitch should survive the low cut.

### A03 Filter Pressure

**Effect first.** FX Filter at 100% wet, Resonance 78 and Drive 66. The stock insert’s initialized type supplies the contour.

**Resonant FX-filter strike**. A narrow body and a brief noise pulse feed the resonant insert. A bright octave vanishes from the source while the filter’s ringing becomes the longer part of the gesture.

**In the mix.** Use as an industrial percussion answer or a short sweep under a bright pad. Choose pitches by ear since the insert has its own resonance.

**Play.** Play MIDI 53 and then MIDI 58 at velocity 82 with 195 ms gates. Compare Pressure at 0, 35 and 100.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.4` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.29` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=8` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0` · `pan=0` · `filter_routing=master` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

A, B, Noise → main FX rack.


**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.27 | 0.07 | 0.087 |
| ENV 2 · `env1` | 0.001 | 0 | 0.081 | 0 | 0.021 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+30` | `false` | None | `false` |
| `env1` | `oscillator3.volume` | `+35` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-26` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Pressure | 0 | All signal through the resonant insert | Clearer dry body in the mix |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXFilter` | 0 | 100 | `kParamFreq=0.38` · `kParamReso=78` · `kParamDrive=66` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=430` · `kParamGain1=-2.4` · `kParamFreq2=3380` · `kParamGain2=-2.8` |
| `fx2` | `FXComp` | 0 | 67 | `kParamThresh=0.43` · `kParamRatio=3.3` · `kParamAttack=3.5` · `kParamRelease=89` · `kParamMakeup=1` |

Feed the effect with a short, spectrally broad event. Keep its strongest peak inside the preset using the downstream compressor and moderate master level.

**Global.** `master_volume=0.37` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Read back the active native insert and its response at default. Confirm the ring stays audible after the short contact, then test the resonant peaks at the lowest register and strongest velocity. The insert type should be supplied by the fixture.

## Conditional effects and split racks

### X01 Bell at the Wrong Frequency

**Effect first.** Bode at 100% wet, Shift 78 with Range 480 and Feedback 0. A pair of pitches becomes an inharmonic metal strike.

**Fully frequency-shifted percussion**. Two damped upper modes excite Bode from a sparse input. The shifted sound becomes the entire strike, with a small independent room after it.

**In the mix.** Use as a non-diatonic accent after an industrial snare or to announce a scene change. Audition the chosen key for timbre and the following chord.

**Play.** MIDI 67 at velocity 86 with a 230 ms gate. Repeat at MIDI 71 to hear how the input register changes the result.

**Compatibility.** Tier 2 conditional. Prove the native Bode shift, output width and full wet behavior on a test note. Record the actual direction and Hz offset from the loaded preset. The written Shift and Range are raw controls.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.52` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=5` · `fine=16` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.53` · `resonance=9` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0025 | 0 | 0.3 | 0.06 | 0.09 |
| ENV 2 · `env1` | 0.001 | 0 | 0.111 | 0 | 0.028 |
| ENV 3 · `env2` | 0.001 | 0 | 0.032 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+29` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+16` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXBode` | 0 | 100 | `kParamShift=78` · `kParamRange=480` · `kParamFeedback=0` · `kParamBlur=8` · `kParamDelayTime=0` · `kParamOutputWidth=54` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=730` · `kParamGain1=-2.9` · `kParamFreq2=4980` · `kParamGain2=-3.2` |
| `fx2` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=20` · `kParamDelay=13` · `kParamWidth=73` |

Give the shifter individual partials and a little noise. The post EQ leaves the transformed modes prominent while cutting the hottest upper region.

**Global.** `master_volume=0.39` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Read back both shift controls and verify a measurable additive displacement in the rendered spectrum. The effect should generate distinct modal metal without a delayed feedback tail from Bode.

### X02 Steps out of Tune

**Effect first.** Bode Feedback 68, Shift −54 and DelayTime 0.137 at 69% wet. Each regeneration is intended to carry an additive frequency offset.

**Bode feedback drift**. A short upper pluck gives one clear reference strike. A diffuse series of displaced reflections trails behind it. Long melody gates are unnecessary.

**In the mix.** Use as an unstable tail after a line in an ambient or industrial passage. Give each event a little space so the shifted reflections can be heard.

**Play.** MIDI 72 at velocity 88 with a 100 ms gate. Wait two seconds before triggering MIDI 76. Compare with Trail at 100.

**Compatibility.** Tier 2 conditional. Verify Bode’s native DelayTime and Feedback behavior at low output, then confirm the shift direction, wet mix, blur and stereo response. Inspect the native readback and audition the tail.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.46` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=4` · `fine=-7` · `volume=0` · `pan=6` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.21` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.61` · `resonance=14` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.095 | 0.02 | 0.043 |
| ENV 2 · `env1` | 0.001 | 0 | 0.045 | 0 | 0.018 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+26` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-32` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Trail | 0 | Longer audible shifted repeats | Smaller shifted share and a clearer initial note |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXBode` | 0 | 69 | `kParamShift=-54` · `kParamRange=225` · `kParamFeedback=68` · `kParamBlur=23` · `kParamDelayTime=0.137` · `kParamOutputWidth=78` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=650` · `kParamGain1=-3` · `kParamFreq2=5340` · `kParamGain2=-3.2` |
| `fx2` | `FXComp` | 0 | 64 | `kParamThresh=0.47` · `kParamRatio=3` · `kParamAttack=7` · `kParamRelease=112` · `kParamMakeup=1` |

Feed the loop bright, brief notes, then shave the densest area after the shifter. Trail reduces the regenerated share in a crowded arrangement.

**Global.** `master_volume=0.36` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Verify the direction, recurrence and decay of the regeneration. The initial note should be audible through the dry share. Confirm the feedback falls away under both a single hit and a short cluster.

### X03 All Repeats

**Effect first.** Delay at 100% wet and Feedback 63. Off-sync times request 0.130 s left and 0.247 s right.

**Fully wet free-time delay key**. Two low-level pitched modes excite the delay. The short dry shape keeps each repeat distinct, and the longer side trails behind without a sustained voice feeding it.

**In the mix.** Use as a late keyboard answer in an empty lyric pocket. The source’s trigger can precede the beat where the first repeat should be heard.

**Play.** Tap MIDI 67 at velocity 90 for 95 ms. Leave 1.8 s to hear decay. Try MIDI 71 at 80 and measure the two channels separately.

**Compatibility.** Client-schema conditional. This is an ordinary Delay recipe that needs literal Boolean false for kParamBeatSync. Verify the installed public tool accepts it and preserves native Boolean false. The supplied Appendix B rejects this value. S03 gives a separate late-room gesture with one reflected arrival.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.52` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=5` · `fine=10` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.62` · `resonance=10` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.002 | 0 | 0.09 | 0 | 0.03 |
| ENV 2 · `env1` | 0.001 | 0 | 0.04 | 0 | 0.014 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+24` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `-23` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Drier | 0 | Only the delayed key | Adds a small amount of immediate key |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDelay` | 0 | 100 | `kParamTimeL=0.13` · `kParamTimeR=0.247` · `kParamBeatSync=false` · `kParamFeedback=63` · `kParamFreq=4300` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=370` · `kParamGain1=-2.7` · `kParamFreq2=4110` · `kParamGain2=-1.9` |

Keep the signal sparse and the repeats dark enough to clear a vocal. The delay times only become seconds with the required off-sync state.

**Global.** `master_volume=0.39` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Confirm the first event is delayed and both requested times remain close at two different DAW tempos. Listen for a finite fade under rapid triggers. Drier reduces the delay contribution.

### X04 Stretched Room Skin

**Effect first.** Convolve at 100% wet, Size 390 and Decay 6.2. The verified native default impulse supplies the resonances.

**Convolution as a percussion body**. A tiny pitched impulse and a fast pink contact excite the stretched impulse response. A modest post filter shape keeps the late return from swallowing the beat.

**In the mix.** Use as an exposed hit at a chorus boundary. Play the short MIDI note and let the transformed body ring.

**Play.** MIDI 67 at velocity 86 with a 95 ms gate. Leave four seconds. Repeat on MIDI 72 and compare the two wet responses without overlapping them.

**Compatibility.** Tier 2 conditional. Verify a nonempty stock Convolve default IR on the installed fixture, confirm it survives generation and document the actual name or ID. S01 offers a factory hall with long wet behavior when a default IR cannot be verified.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.47` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.58` · `resonance=15` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0014 | 0 | 0.084 | 0 | 0.026 |
| ENV 2 · `env1` | 0.0006 | 0 | 0.023 | 0 | 0.008 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator3.volume` | `+27` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXConv` | 0 | 100 | `kParamSize=390` · `kParamDecay=6.2` · `kParamTone=-26` · `kParamIpTrim=-13` · `kParamDamping=64` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=470` · `kParamGain1=-3` · `kParamFreq2=4400` · `kParamGain2=-2.2` |

Use a sparse source and the impulse response’s own transient. Pull down the convolution input trim to leave room for resonant peaks.

**Global.** `master_volume=0.41` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** The verified default impulse must produce a nonempty output. Document its identity before and after generation and check the stretch when the direct impulse is bypassed. Check the decay against the next note.

### X05 Wide with a Spine

**Effect first.** Utility Width 500. The quiet side input is built in at the oscillator level so the high width setting has a defined center to work around.

**Extreme Utility width pad**. One plain centered tone supplies the chord. Two smaller chord colors have separate fine offsets and mirror pan positions, feeding the widening stage at low levels.

**In the mix.** Use as a hook-only air layer. Play two or three chord notes above the bass and keep the featured singer or synth in the foreground.

**Play.** MIDI 60/67 at velocity 75 for 1.2 s, then 62/69 at velocity 85 for 1.1 s. Compare against Utility bypass at matching perceived loudness in stereo and mono.

**Compatibility.** Tier 2 conditional. Verify the native Utility Width and HPF make their intended changes. This recipe leaves Utility wet unset. Check the installed generator does not inject an unexpected blend and record the loaded state.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.44` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=-8` · `volume=0.075` · `pan=-24` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.2` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=9` · `volume=0.075` · `pan=24` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.2` |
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
| ENV 1 · `env0` | 0.12 | 0 | 0.67 | 0.69 | 0.25 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `oscillator0.volume` | `+13` | `false` | None | `false` |
| `macro0` | `oscillator1.volume` | `+5` | `false` | None | `false` |
| `macro0` | `oscillator2.volume` | `+5` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edges | 18 | Very quiet outer inputs | More harmonic level into the wide sides |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXUtils` | 0 | — | `kParamWidth=500` · `kParamHPF=145` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=345` · `kParamGain1=-2.9` · `kParamFreq2=4530` · `kParamGain2=-1.6` |
| `fx2` | `FXReverb` | 0 | 9 | `kParamType=kSpace` · `kParamSize=20` · `kParamDelay=16` · `kParamWidth=74` |

Keep the side voices quiet ahead of the big multiplier. Leave the core’s tuning and pan steady.

**Global.** `master_volume=0.33` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** Verify actual Width behavior and check there is no unexpected native mix override. The centered sine component should hold in mono and channel peaks should stay under control with wide stereo.

### X06 Clean Root Broken Top

**Effect first.** Split into two bands at 220 Hz. The upper band gets Linear Fold at 100% wet and Drive 89, then a wide, slow chorus.

**Two-band fold bass**. Sine root and bright upper tones enter a shared split. The kept low branch supplies the bass while the upper branch distorts and moves.

**In the mix.** Use as a distorted bass head over a short separate kick. Its upper band should project on smaller playback while the low note stays centered.

**Play.** MIDI 32, 35 and 37 at velocity 91 for 0.42 s each. Listen to the rendered region below and above the crossover, then evaluate the whole preset in mono.

**Compatibility.** Tier 2 conditional. Verify native low/high branch order, the zero-length low branch, 220 Hz crossover, preset load and recombined output. M05 and D04 offer separate stereo lead and centered bass options.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.68` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_mini` · `table_position=96` · `octave=2` · `semitone=0` · `fine=0` · `volume=0.29` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.64` · `resonance=13` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.49 | 0.46 | 0.075 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `oscillator1.volume` | `+15` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXSplit` | 0 | — | `kParamFreq=220` · `kParamModuleCount1=0` · `kParamModuleCount2=2` |
| `fx1` | `FXDistortion` | 0 | 100 | `kParamMode=kLinFold` · `kParamDrive=89` |
| `fx2` | `FXChorus` | 0 | 76 | `kParamRate=0.31` · `kParamDepth=14` · `kParamDelay=12` · `kParamFeedback=13` · `kParamFilt=4800` |
| `fx3` | `FXEQ` | 0 | — | `kParamFreq1=295` · `kParamGain1=-2.7` · `kParamFreq2=3350` · `kParamGain2=-2.1` |

**Branch order.** fx0 consumes zero Low entries and two High entries, fx1 then fx2. fx3 is after recombination. All entries are on rack 0.

Apply the post EQ to the recombined signal. The high branch can do more work because the low branch carries the pitch.

**Global.** `master_volume=0.38` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Verify the lower branch passes through and only the upper branch receives the fold and chorus. Check the crossover near the bass octave changes and inspect the mono root like a regular 808.

### X07 Broken Edges

**Effect first.** Mid/Side split with a dry Mid branch. Side gets 100% wet Asym distortion at Drive 77, then chorus at 91% wet.

**Mid/Side drive and chorus**. A stable center tone and two smaller offset side voices feed the split. The most abrasive detail is reserved for the side response. The note remains in the middle.

**In the mix.** Use as an upper hook double behind a lead or a bright accent on a sparse beat. The dense side signal can be quieter in the mix than the center synth.

**Play.** MIDI 64 at velocity 87 for 0.58 s, then MIDI 67 and MIDI 71 separately. Try mono and stereo with the same notes, then the two-note voicing 64/71.

**Compatibility.** Tier 2 conditional. Verify branch 1 is Mid and branch 2 is Side on the installed version. Confirm stereo is present before the split and validate the mono-summed center after the two side effects.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.51` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=-9` · `volume=0.16` · `pan=-23` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.25` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=10` · `volume=0.145` · `pan=23` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.25` |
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
| ENV 1 · `env0` | 0.035 | 0 | 0.52 | 0.66 | 0.148 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXSplitMS` | 0 | — | `kParamModuleCount1=0` · `kParamModuleCount2=2` |
| `fx1` | `FXDistortion` | 0 | 100 | `kParamMode=kAsym` · `kParamDrive=77` |
| `fx2` | `FXChorus` | 0 | 91 | `kParamRate=0.36` · `kParamDepth=15` · `kParamDelay=12` · `kParamFeedback=13` · `kParamFilt=4600` |
| `fx3` | `FXEQ` | 0 | — | `kParamFreq1=470` · `kParamGain1=-2.2` · `kParamFreq2=4400` · `kParamGain2=-3.1` |

**Branch order.** fx0 consumes zero Mid entries and two Side entries, fx1 then fx2. fx3 is post-recombine EQ. All entries are on rack 0.

Drive the side information heavily while keeping the reference pitch near the middle. Control the recombined upper bandwidth.

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Confirm the Mid channel is intact and distortion and chorus occupy Side. Compare centered material and side content in readback or renders, and check that mono keeps the central signal.

### X08 Three Floors

**Effect first.** Split at 260 Hz and 2500 Hz. The mids use Sine Fold at 100% wet and Drive 78. The highs use Hall at 100% wet.

**Three-band chord processor**. A mostly centered note and saw tone supply the lower chord and enough overtones to excite both branches. A short air pulse sends a small upper image into the long wet branch.

**In the mix.** Use as a hard melodic chord with a floating top on a transition. Start with one or two voices and test a busier voicing after the split is verified.

**Play.** MIDI 55/62 for 0.31 s at velocity 89, then MIDI 58/65 for 0.27 s at 78. Listen to the three frequency regions and mono fold-down.

**Compatibility.** Tier 2 conditional. Verify both native crossover frequencies and ordered Low/Mid/High consumption, then check that each branch contributes the intended response before judging the combined sound.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.48` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=4` · `filter_routing=filter` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.38` · `pan=0` · `filter_routing=master` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.58` · `resonance=8` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Sub → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.008 | 0 | 0.34 | 0.29 | 0.126 |
| ENV 2 · `env1` | 0.002 | 0 | 0.123 | 0 | 0.033 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator3.volume` | `+31` | `false` | None | `false` |
| `velocity` | `oscillator4.volume` | `+13` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXSplit3` | 0 | — | `kParamFreq=260` · `kParamFreq2=2500` · `kParamModuleCount1=1` · `kParamModuleCount2=1` · `kParamModuleCount3=1` |
| `fx1` | `FXComp` | 0 | 58 | `kParamThresh=0.48` · `kParamRatio=2.1` · `kParamAttack=12` · `kParamRelease=84` · `kParamMakeup=1` |
| `fx2` | `FXDistortion` | 0 | 100 | `kParamMode=kSinFold` · `kParamDrive=78` |
| `fx3` | `FXReverb` | 0 | 100 | `kParamType=kHall` · `kParamSize=55` · `kParamDelay=31` · `kParamWidth=93` |
| `fx4` | `FXEQ` | 0 | — | `kParamFreq1=310` · `kParamGain1=-2.5` · `kParamFreq2=4120` · `kParamGain2=-2` |

**Branch order.** fx0 consumes fx1 for Low, fx2 for Mid and fx3 for High, one entry each. fx4 is EQ after all three rejoin. All entries are on rack 0.

Let the three branches handle dynamics, crunch and air independently. Save some upper-band space before adding another cymbal or lead.

**Global.** `master_volume=0.34` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Verify the numeric crossover order, each branch’s effects and the final EQ position. Check that the high trail stays airy and the strongest distortion remains within the mid branch.

