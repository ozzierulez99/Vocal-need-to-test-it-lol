# Serum 2 Resampling Recipes

| Preset | Musical role | Drop-in slot and engine | Spectrum position |
| --- | --- | --- | --- |
| Close Print | Expressive chop keys | A · Sample | Universally usable |
| Kick Veneer | Pitched kick and low percussion | B · Sample | Universally usable |
| Soft Relay | Slow chord pad | C · Granular | Universally usable |
| Offset Loom | Asymmetric gated ostinato | A · Sample | Characterful |
| Copper Reed | Gliding mono lead | B · Wavetable | Characterful |
| Window Runoff | Falling transition and dub fill | C · Sample | Characterful |
| Moth Alphabet | Breathy spectral vox | A · Spectral | Transformative |
| Carbon Clock | Crushed pitched percussion | C · Wavetable | Transformative |
| Null Elevator | Reverse-grain swell and low drone | B · Granular | Transformative |
| Ion Sieve | Inharmonic impact and tuned clang | C · Spectral | Super experimental |
| Splinter Census | Scattered percussion and noise gestures | A · Granular | Super experimental |
| Impossible Stamp | Mutating wavetable stabs | A · Wavetable | Super experimental |

## Close Print

### 1. Preset

**Close Print** · Expressive chop keys · Universally usable

A near-dry polyphonic instrument for playable chops and found-sound keys. Work around MIDI 60–84. Soft notes stay rounded, while harder notes bring out the attack without appreciably changing the stereo position.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers one low-pass voice filter, ADSR, a shallow free LFO, velocity, EQ and ordinary compression. Tier 2 is conditional and covers sample playback, shared Osc A gain modulation and the slot's stereo-import behavior. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc A (Sample, index 0).** At compile time, set `sample_playback_source` to a real, compiler-accessible PCM WAV path. Choose a non-silent, moderately leveled 1–4 second seed using stock sample inspection. See Compiler handoff for full seed criteria and a stock fallback. Drop the replacement WAV onto that oscillator’s Sample display.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `true` | Sample, `sample_playback_source=SOURCE_WAV` **(drop-in)** | `0` / `0` / `0` | `0.4` | `0` | — | `sample_center_pan=false`, `sample_loop=off`, `filter_routing=filter` |
| B | `false` | — | — | — | — | — | — |
| C | `false` | — | — | — | — | — | — |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `lowpass_12` | `0.68` | `9` | `3` | `100` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

A → Filter 1 → main rack → master. This source stays centered at the oscillator. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.002` | `0.023` | `0.46` | `0.73` | `0.11` |
| ENV 2 · `env1` | `0.001` | `0.007` | `0.095` | `0` | `0.055` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Free` | `false` | `0.8` nominal Hz | `false` | Continuous cycling | `(0, 0.5, 0.5)` `(0.3, 1, 0.5)` `(0.55, 0.5, 0.5)` `(0.82, 0, 0.5)` `(1, 0.5, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `env1` | `filter0.cutoff` | +8 | `false` | — | — |
| 2 | `velocity` | `filter0.cutoff` | +9 | `false` | — | — |
| 3 | `macro0` | `oscillator0.volume` | +32 | `true` | — | — |
| 4 | `macro1` | `filter0.cutoff` | +12 | `false` | — | — |
| 5 | `lfo0` | `filter0.cutoff` | +4 | `true` | `macro2` | `false` |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Input | 50 | Attenuated input | More sample level for quiet recordings | 3 |
| `macro1` | Detail | 30 | Rounder attack and body | More open low-pass setting | 4 |
| `macro2` | Drift | 15 | Steady cutoff between note events | Subtle free-running cutoff motion | 5 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXEQ` | — | `kParamFreq1=135` (Hz), `kParamGain1=-2` (dB), `kParamReso1=18` (0–100 scale, approximate Q control), `kParamFreq2=3600` (Hz), `kParamGain2=0` (dB), `kParamReso2=12` (0–95 scale, approximate Q control) |
| `fx1` | 0 | `FXComp` | `78` | `kParamThresh=0.51` (normalized), `kParamRatio=2.1` (:1), `kParamAttack=13` (ms), `kParamRelease=88` (ms), `kParamMakeup=1` (gain factor) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=7`, `master_volume=0.49`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Check one-shot playback and transients at soft and hard velocity. Confirm the compiler preserves the seed’s recorded channel levels with sample_center_pan=false and check the stereo image of a later drop separately. Play seven concurrent voices with a loud stereo loop and sweep Input. Check initial dry transients through the compressor.

## Kick Veneer

### 1. Preset

**Kick Veneer** · Pitched kick and low percussion · Universally usable

A short triangle-sub thump with a replaceable upper attack for low-register finger drumming. MIDI 36–48 tunes the body. A transient-light source can still add color over the pitched hit.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers triangle Sub, high-pass voice filter, amp and body envelopes, short point LFO and soft clipping. Tier 2 is conditional and covers sample one-shot playback, shared gain routes, note-triggered LFO timing and Sub-to-master bypass of the voice filter. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc B (Sample, index 1).** At compile time, set `sample_playback_source` to a real, compiler-accessible PCM WAV path. Choose a non-silent, moderately leveled 1–4 second seed using stock sample inspection. See Compiler handoff for full seed criteria and a stock fallback. Drop the replacement WAV onto that oscillator’s Sample display.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `false` | — | — | — | — | — | — |
| B | `true` | Sample, `sample_playback_source=SOURCE_WAV` **(drop-in)** | `1` / `0` / `0` | `0.21` | `0` | — | `sample_center_pan=false`, `sample_loop=off`, `filter_routing=filter` |
| C | `false` | — | — | — | — | — | — |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `true` | Sub, `sub_shape=triangle` | `0` / — / — | `0.08` | `0` | — | `filter_routing=master` |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `highpass_12` | `0.37` | `7` | `2` | `100` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

B → Filter 1 → main rack. Sub → master path around the voice filter → main rack. The two meet before soft clipping. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.0015` | `0.013` | `0.24` | `0` | `0.063` |
| ENV 2 · `env1` | `0.001` | `0.008` | `0.108` | `0` | `0.04` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Envelope` | `false` | `5` unsynced encoding | `false` | One pass from note-on | `(0, 0.14, 0.5)` `(0.065, 1, 0.5)` `(0.22, 0.66, 0.5)` `(0.56, 0.12, 0.5)` `(1, 0, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `env1` | `oscillator4.volume` | +24 | `false` | — | — |
| 2 | `lfo0` | `oscillator1.volume` | +18 | `false` | — | — |
| 3 | `macro0` | `oscillator1.volume` | +33 | `false` | — | — |
| 4 | `macro0` | `oscillator4.volume` | -8 | `false` | — | — |
| 5 | `macro1` | `env1.decay` | +14 | `false` | — | — |
| 6 | `velocity` | `oscillator1.volume` | +7 | `false` | — | — |
| 7 | `macro2` | `filter0.cutoff` | -14 | `false` | — | — |
| 8 | `macro2` | `fx0.wet` | +13 | `false` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Overlay | 33 | Triangle-forward percussion | Louder sample attack over a leaner tonal body | 3, 4 |
| `macro1` | Weight | 22 | Short tonal tail | Longer triangle decay | 5 |
| `macro2` | Knock | 20 | Thin, lightly clipped upper layer | More low-mid sample content and clipping blend | 7, 8 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXDistortion` | `9` | `kParamMode=kSoftClip`, `kParamDrive=17` (%) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=true`, `poly_count=1`, `master_volume=0.52`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Solo each source during verification and confirm the triangle stays full when Knock is changed. Check the LFO starts its short level contour on successive notes, the bass does not pile up on fast repeats, and Overlay max keeps the Sub audible. Use both a very short click and a bass-heavy sample.

## Soft Relay

### 1. Preset

**Soft Relay** · Slow chord pad · Universally usable

A quiet pitched wavetable layer carries the chord while the drop-in audio supplies its surface. Play three- or four-note voicings around MIDI 53–76 and hold into the grain cloud.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers factory wavetable, mild low-pass, opposite stereo modulation, chorus and Hall reverb. Tier 2 is conditional and covers basic granular playback, looping, conservative randomization and shared volume/pan modulation on C. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc C (Granular, index 2).** At compile time, set `granular_source` to a real, compiler-accessible PCM WAV path. Choose a non-silent, moderately leveled 1–4 second seed using stock sample inspection. See Compiler handoff for full seed criteria and a stock fallback. Drop the replacement WAV onto that oscillator’s Granular display.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `true` | Wavetable, `wavetable=harmonic_smooth` | `0` / `0` / `0` | `0.16` | `-7` | `3` / `0.045` | `table_position=30` (0–256), `filter_routing=filter` |
| B | `false` | — | — | — | — | — | — |
| C | `true` | Granular, `granular_source=SOURCE_WAV` **(drop-in)** | `0` / `0` / `0` | `0.28` | `7` | — | `granular_density=13` (0–30 UI), `granular_grain_length=185` (ms), `granular_random_pitch=0.2` (st), `granular_random_pan=18` (%), `granular_random_grain_length=8` (%), `granular_random_offset=9` (%), `granular_loop=true`, `filter_routing=filter` |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `lowpass_12` | `0.63` | `10` | `2` | `100` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

A and C → Filter 1 → main rack → master. The wavetable remains audible at Cloud max. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.23` | `0.06` | `1.3` | `0.78` | `1.42` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Free` | `false` | `0.29` nominal Hz | `false` | Continuous cycling | `(0, 0.5, 0.5)` `(0.25, 0.94, 0.44)` `(0.51, 0.5, 0.5)` `(0.76, 0.06, 0.55)` `(1, 0.5, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `lfo0` | `oscillator0.pan` | -10 | `true` | — | — |
| 2 | `lfo0` | `oscillator2.pan` | +14 | `true` | — | — |
| 3 | `macro0` | `oscillator2.volume` | +32 | `true` | — | — |
| 4 | `macro0` | `oscillator0.volume` | -8 | `true` | — | — |
| 5 | `macro1` | `env0.attack` | +16 | `false` | — | — |
| 6 | `macro1` | `fx1.wet` | +20 | `false` | — | — |
| 7 | `macro2` | `filter0.cutoff` | +17 | `false` | — | — |
| 8 | `macro2` | `fx0.wet` | -9 | `false` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Cloud | 52 | Wavetable-forward chords | Grain-forward chords with a quieter pitch anchor | 3, 4 |
| `macro1` | Bloom | 35 | Quicker fade-in and shorter apparent ambience | Slower onset and more Hall return | 5, 6 |
| `macro2` | Clear | 27 | Darker and more chorused | Open and less chorused | 7, 8 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXChorus` | `19` | `kParamRate=0.23` (nominal Hz), `kParamDepth=4.1` (approx. ms), `kParamDelay=5.5` (approx. ms), `kParamFeedback=5` (%), `kParamFilt=3900` (Hz) |
| `fx1` | 0 | `FXReverb` | `14` | `kParamType=kHall`, `kParamSize=58` (%), `kParamDelay=27` (ms), `kParamWidth=82` (%) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=6`, `master_volume=0.43`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Confirm the wavetable alias and position give a stable audible anchor. Check C loop retention and sustained grain output after swapping in very short and multi-second material. Hold a six-note chord through both amp and reverb tails, check density and CPU, and listen in mono.

## Offset Loom

### 1. Preset

**Offset Loom** · Asymmetric gated ostinato · Characterful

A held note turns sustained audio into three unequal accents per cycle. Play repeated single notes and dyads around MIDI 55–77. Accents restart on each note so they can be phrased against any tempo.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers point LFOs, one band-pass filter with a dry component, and a low-feedback phaser. Tier 2 is conditional and covers forward-loop sample playback, loop crossfade and retention after replacement, shared amplitude modulation, and non-tempo-synced retrigger timing. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc A (Sample, index 0).** At compile time, set `sample_playback_source` to a real, compiler-accessible PCM WAV path. Choose a non-silent, moderately leveled 1–4 second seed using stock sample inspection. See Compiler handoff for full seed criteria and a stock fallback. Drop the replacement WAV onto that oscillator’s Sample display.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `true` | Sample, `sample_playback_source=SOURCE_WAV` **(drop-in)** | `0` / `0` / `0` | `0.32` | `0` | — | `sample_center_pan=false`, `sample_loop=forward`, `sample_loop_start=8` (% of file), `sample_loop_end=92` (% of file), `sample_loop_crossfade=14` (0–100), `filter_routing=filter` |
| B | `false` | — | — | — | — | — | — |
| C | `false` | — | — | — | — | — | — |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `bandpass_12` | `0.52` | `21` | `4` | `68` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

A → Filter 1 → main rack → master. The partially wet band-pass keeps a broad source component alongside the moving accents. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.005` | `0.01` | `0.2` | `0.9` | `0.18` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Retrig` | `false` | `2.2` unsynced encoding | `false` | Cycle restarts at note-on | `(0, 0.08, 0.5)` `(0.08, 0.08, 0.5)` `(0.13, 0.95, 0.5)` `(0.27, 0.95, 0.5)` `(0.3, 0.32, 0.5)` `(0.39, 0.32, 0.5)` `(0.44, 0.95, 0.5)` `(0.61, 0.95, 0.5)` `(0.65, 0.55, 0.5)` `(0.77, 0.55, 0.5)` `(0.84, 0.95, 0.5)` `(0.96, 0.95, 0.5)` `(1, 0.08, 0.5)` |
| LFO 2 / `lfo1` | `Free` | `false` | `0.43` nominal Hz | `false` | Continuous cycling | `(0, 0.32, 0.5)` `(0.24, 0.18, 0.5)` `(0.68, 0.93, 0.63)` `(1, 0.32, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `lfo0` | `oscillator0.volume` | -29 | `false` | `macro0` | `false` |
| 2 | `lfo1` | `filter0.cutoff` | +11 | `true` | — | — |
| 3 | `velocity` | `filter0.resonance` | +9 | `false` | — | — |
| 4 | `macro1` | `oscillator0.volume` | +24 | `true` | — | — |
| 5 | `macro2` | `fx0.wet` | +26 | `false` | — | — |
| 6 | `macro2` | `filter0.wet` | -15 | `false` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Cut | 78 | Continuous bed | Deep, three-accent gating | 1 |
| `macro1` | Thread | 54 | Tucked source | Stronger sample level through the gate | 4 |
| `macro2` | Phase | 28 | Focused voice-filter sound | More phaser and more dry signal around Filter 1 | 5, 6 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXPhaser` | `11` | `kParamRate=0.18` (nominal Hz), `kParamDepth=44` (%), `kParamFeedback=13` (%), `kParamFreq=990` (Hz), `kParamNumPoles=4` (poles) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=5`, `master_volume=0.46`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Confirm the loop spans the documented percentages of each swapped source with Crossfade 14 on the 0–100 control, and that no loop seam dominates. Test Cut max with Thread at minimum for brief audible accents. Verify the short ramps, retrigger and free timing with repeated notes and overlapped dyads.

## Copper Reed

### 1. Preset

**Copper Reed** · Gliding mono lead · Characterful

An articulated lead that reads a sample as a wavetable and adds a short hard-sync flare. Play above MIDI 60 with overlapping notes for glide, then lift between notes to hear the opening edge.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers factory seed wavetable, curated oscillator sync warp, Moog low-pass, envelope, key tracking, free vibrato and ordinary glide. Tier 2 is conditional and covers importing arbitrary audio as a wavetable. Table conversion determines the usable harmonic content. Check glide on the installed mono fixture. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc B (Wavetable, index 1).** Initialize with `wavetable=analog_basic` at `table_position=60`. Drop the audio on Osc B’s main display using a whole-table import option. A multi-frame import is required to hear variation across table position.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `false` | — | — | — | — | — | — |
| B | `true` | Wavetable, `wavetable=analog_basic` **(drop-in)** | `0` / `0` / `0` | `0.36` | `0` | `1` / `0` | `table_position=60` (0–256), `warp_mode=sync`, `warp_amount=0.15` (0–1), `filter_routing=filter` |
| C | `false` | — | — | — | — | — | — |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `moog_lowpass_12` | `0.53` | `16` | `8` | `100` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

B → Filter 1 → main rack → master. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.012` | `0.015` | `0.28` | `0.74` | `0.125` |
| ENV 2 · `env1` | `0.002` | `0.016` | `0.13` | `0` | `0.065` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Free` | `false` | `5` nominal Hz | `false` | Continuous cycling | `(0, 0.5, 0.5)` `(0.22, 1, 0.42)` `(0.5, 0.5, 0.5)` `(0.76, 0, 0.48)` `(1, 0.5, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `env1` | `oscillator1.warp_amount` | +30 | `false` | `macro0` | `true` |
| 2 | `macro0` | `oscillator1.warp_amount` | +22 | `false` | — | — |
| 3 | `key_track` | `filter0.cutoff` | +10 | `true` | — | — |
| 4 | `lfo0` | `oscillator1.fine` | +6 | `true` | `macro1` | `false` |
| 5 | `macro2` | `oscillator1.volume` | +30 | `true` | — | — |
| 6 | `macro3` | `filter0.drive` | +17 | `false` | — | — |
| 7 | `macro3` | `filter0.cutoff` | +12 | `false` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Tongue | 36 | Short, pronounced sync flare above a mild sustain | Stronger sustained sync with a smaller attack flare | 1, 2 |
| `macro1` | Vibrato | 14 | Steady oscillator pitch | Small free-running vibrato | 4 |
| `macro2` | Source | 50 | Lower imported-table level | Higher imported-table level | 5 |
| `macro3` | Brass | 24 | Softer filter and less drive | More open and driven tone | 6, 7 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXEQ` | — | `kParamFreq1=250` (Hz), `kParamGain1=-2.5` (dB), `kParamReso1=24` (0–100 scale, approximate Q control), `kParamFreq2=4700` (Hz), `kParamGain2=-1.5` (dB), `kParamReso2=22` (0–95 scale, approximate Q control) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=true`, `poly_count=1`, `master_volume=0.51`, `portamento_time=0.055`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Use note overlap for glide. Leave other global settings at initialized defaults.

### 11. Verification notes

Audition position 60 on the installed analog_basic file, and confirm sync still operates when B alone is enabled. Import contrasting tonal and noisy audio into B as a wavetable. Confirm the warp, all routes and filters survive replacement. Check glide on overlap and release/restrike without assuming a legato or phase mode.

## Window Runoff

### 1. Preset

**Window Runoff** · Falling transition and dub fill · Characterful

A softly attacked, pitch-drooping fill with a ping-pong source loop and two short offset echoes. Play one or two midrange notes for pickups, then release to leave the echoes behind.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers one high-pass filter, envelopes, flanger and ordinary free-time delay. Tier 2 is conditional and covers sample ping-pong loop, crossfade and retention, envelope-mode free-timed LFO, generic C pitch route and offset stereo delay acceptance on the installed build. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc C (Sample, index 2).** At compile time, set `sample_playback_source` to a real, compiler-accessible PCM WAV path. Choose a non-silent, moderately leveled 1–4 second seed using stock sample inspection. See Compiler handoff for full seed criteria and a stock fallback. Drop the replacement WAV onto that oscillator’s Sample display.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `false` | — | — | — | — | — | — |
| B | `false` | — | — | — | — | — | — |
| C | `true` | Sample, `sample_playback_source=SOURCE_WAV` **(drop-in)** | `0` / `0` / `0` | `0.34` | `0` | — | `sample_center_pan=false`, `sample_loop=ping_pong`, `sample_loop_start=19` (% of file), `sample_loop_end=81` (% of file), `sample_loop_crossfade=10` (0–100), `filter_routing=filter` |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `highpass_12` | `0.3` | `16` | `2` | `86` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

C → Filter 1 → main rack → master. The source loop is ping-pong. The FX delay runs in its initialized mode. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.021` | `0.038` | `0.42` | `0.55` | `0.33` |
| ENV 2 · `env1` | `0.039` | `0.025` | `0.58` | `0` | `0.16` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Envelope` | `false` | `1.7` unsynced encoding | `false` | One pass from note-on | `(0, 0, 0.5)` `(0.11, 0.03, 0.5)` `(0.35, 0.32, 0.63)` `(0.63, 0.83, 0.45)` `(1, 1, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `lfo0` | `oscillator2.pitch` | -24 | `false` | `macro0` | `false` |
| 2 | `env1` | `filter0.cutoff` | +15 | `false` | — | — |
| 3 | `macro1` | `oscillator2.volume` | +34 | `true` | — | — |
| 4 | `macro2` | `fx1.wet` | +27 | `false` | — | — |
| 5 | `macro2` | `fx0.wet` | +12 | `false` | — | — |
| 6 | `macro3` | `filter0.wet` | -26 | `false` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Drop | 58 | Stable pitch along the note | Deeper downward pitch envelope | 1 |
| `macro1` | Feed | 48 | Soft input | More sample level through the rack | 3 |
| `macro2` | Spill | 35 | Mostly upfront, with short repeats | More staggered repeats and flanger texture | 4, 5 |
| `macro3` | Body | 34 | Greater low-end rejection | More unfiltered source beneath the sweep | 6 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXFlanger` | `9` | `kParamRate=0.3` (nominal rate), `kParamDepth=37` (%), `kParamFeedback=17` (%), `kParamWidth=102` (degrees on control) |
| `fx1` | 0 | `FXDelay` | `12` | `kParamTimeL=0.106` (s), `kParamTimeR=0.166` (s), `kParamBeatSync=false`, `kParamFeedback=24` (%), `kParamFreq=4300` (Hz) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=3`, `master_volume=0.45`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Check C's loop reversals, high-pass headroom and the note-on pitch contour. Use sustained audio to hear the full fall. With an impulse verify distinct left/right delay times and literal Boolean false on readback. Verify a short swap still yields audible note-on and echoes with Drop and Spill at default.

## Moth Alphabet

### 1. Preset

**Moth Alphabet** · Breathy spectral vox · Transformative

Slow spectral syllables for upper-middle-register counterlines and narrow chord voicings. Let velocity set the front edge while a lopsided band-pass movement changes the apparent vowel on held material.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers band-pass filter with parallel dry content, envelope and point-based cutoff modulation, Vintage reverb and tape saturation. Tier 2 is conditional and covers spectral playback, static kSmear warp and its frequency window, plus generic Osc A gain. Musical smear and persistence on source swap require a load and audition. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc A (Spectral, index 0).** At compile time, set `spectral_source` to a real, compiler-accessible PCM WAV path. Choose a non-silent, moderately leveled 1–4 second seed using stock sample inspection. See Compiler handoff for full seed criteria and a stock fallback. Drop the replacement WAV onto that oscillator’s Spectral display.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `true` | Spectral, `spectral_source=SOURCE_WAV` **(drop-in)** | `0` / `0` / `0` | `0.33` | `0` | — | `warp_mode=kSmear`, `warp_amount=0.4` (0–1), `spectral_warp_freq_lo=260` (Hz), `spectral_warp_freq_hi=6900` (Hz), `filter_routing=filter` |
| B | `false` | — | — | — | — | — | — |
| C | `false` | — | — | — | — | — | — |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `bandpass_24` | `0.5` | `21` | `3` | `68` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

A → Filter 1 → main rack → master. The filter's own dry component carries residual spectral oscillator output under the moving passband. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.071` | `0.064` | `0.63` | `0.76` | `0.47` |
| ENV 2 · `env1` | `0.018` | `0.035` | `0.36` | `0` | `0.18` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Free` | `false` | `0.66` nominal Hz | `false` | Continuous cycling | `(0, 0.34, 0.5)` `(0.18, 0.82, 0.36)` `(0.39, 0.61, 0.5)` `(0.59, 0.96, 0.64)` `(0.83, 0.19, 0.5)` `(1, 0.34, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `lfo0` | `filter0.cutoff` | +16 | `true` | `macro0` | `false` |
| 2 | `env1` | `filter0.cutoff` | +9 | `false` | — | — |
| 3 | `velocity` | `filter0.wet` | +12 | `false` | — | — |
| 4 | `macro1` | `filter0.wet` | -25 | `false` | — | — |
| 5 | `macro1` | `fx0.wet` | +17 | `false` | — | — |
| 6 | `macro2` | `oscillator0.volume` | +35 | `true` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Diction | 65 | Envelope-shaped onset with a steady passband thereafter | Deeply moving passband on held notes | 1 |
| `macro1` | Halo | 28 | More focused resonant vowel | More unfiltered spectral signal and diffused tail | 4, 5 |
| `macro2` | Breath | 55 | Quieter spectral input | Stronger spectral input | 6 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXReverb` | `17` | `kParamType=kVintage`, `kParamSize=43` (%), `kParamDelay=7` (ms), `kParamWidth=72` (%) |
| `fx1` | 0 | `FXDistortion` | `18` | `kParamMode=kTapeSat`, `kParamDrive=22` (%) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=4`, `master_volume=0.45`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Use a voice-like recording and a cymbal/noise recording. Read back kSmear, the 260–6900 Hz spectral warp window and the native spectral filter state. Verify the static warp remains set after both imports and that Diction max leaves usable output across the note range. Check extreme velocity with Halo at minimum.

## Carbon Clock

### 1. Preset

**Carbon Clock** · Crushed pitched percussion · Transformative

A hit of sample-derived wavetable grain with a compact decay. Use short staccato notes around MIDI 55–84. Each strike begins with a darker core and exposes coarse quantization as the note falls.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers factory seed wavetable, curated quantize warp, high-pass filter, per-note random pan, distortion and Hyper/Dimension. Tier 2 is conditional and covers importing arbitrary audio as a wavetable and verification of meaningful quantize and FX response on replacement frames. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc C (Wavetable, index 2).** Initialize with `wavetable=digital_fm` at `table_position=48`. Drop the audio on Osc C’s main display using a whole-table import option. A multi-frame import is required to hear variation across table position.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `false` | — | — | — | — | — | — |
| B | `false` | — | — | — | — | — | — |
| C | `true` | Wavetable, `wavetable=digital_fm` **(drop-in)** | `0` / `0` / `0` | `0.3` | `0` | `1` / `0` | `table_position=48` (0–256), `warp_mode=quantize`, `warp_amount=0.42` (0–1), `filter_routing=filter` |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `highpass_12` | `0.34` | `8` | `4` | `74` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

C → Filter 1 → main rack → master. Partial high-pass wet leaves some dry body underneath the width effects. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.0015` | `0.009` | `0.135` | `0.035` | `0.087` |
| ENV 2 · `env1` | `0.001` | `0.009` | `0.08` | `0` | `0.05` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Free` | `false` | `10` nominal Hz | `false` | Continuous cycling | `(0, 0.5, 0.5)` `(0.16, 0.95, 0.5)` `(0.4, 0.55, 0.5)` `(0.62, 0.1, 0.5)` `(1, 0.5, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `env1` | `oscillator2.warp_amount` | -24 | `false` | — | — |
| 2 | `random1` | `oscillator2.pan` | +16 | `true` | — | — |
| 3 | `lfo0` | `filter0.cutoff` | +7 | `true` | — | — |
| 4 | `macro0` | `oscillator2.warp_amount` | +21 | `false` | — | — |
| 5 | `macro0` | `fx0.wet` | +19 | `false` | — | — |
| 6 | `macro0` | `oscillator2.volume` | -8 | `false` | — | — |
| 7 | `macro1` | `oscillator2.volume` | +29 | `true` | — | — |
| 8 | `macro2` | `env0.decay` | +13 | `false` | — | — |
| 9 | `macro2` | `fx1.wet` | +16 | `false` | — | — |
| 10 | `velocity` | `filter0.cutoff` | -8 | `false` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Crush | 49 | Smoother oscillator and a low downsample blend | Coarser warp and more downsample, with level compensation | 4, 5, 6 |
| `macro1` | Strike | 52 | Lighter source | Louder source for thin tables | 7 |
| `macro2` | Scatter | 25 | Short, compact hits | Longer decay and more Hyper spread | 8, 9 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXDistortion` | `13` | `kParamMode=kDownsample`, `kParamDrive=24` (%) |
| `fx1` | 0 | `FXHyperD` | `10` | `kParamRate=22` (%), `kParamDetune=16` (%), `kParamUnison=3` (voice setting), `kParamDimESize=13` (%), `kParamDimEWet=8` (%) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=5`, `master_volume=0.44`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Check digital_fm position 48 and replace C with both a single-tone and a percussion-derived table. Compare early and late warp in held notes while sweeping Crush. Confirm the two gain routes add without muting or clipping at combined endpoints, and that random pan plus Hyper/Dimension retains a usable mono hit.

## Null Elevator

### 1. Preset

**Null Elevator** · Reverse-grain swell and low drone · Transformative

A bowed-sounding low texture built from reversed grains with a dark noise undercurrent. Hold one note or a wide dyad around MIDI 43–64. The audio rises into a rough edge, then falls back into the noise.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers moog low-pass, Brown noise, contour envelopes, a slow free LFO, compression and flanging. Tier 2 is conditional and covers basic granular playback with static reverse, looping and randomized lengths and offsets, and the generic Osc B level route. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc B (Granular, index 1).** At compile time, set `granular_source` to a real, compiler-accessible PCM WAV path. Choose a non-silent, moderately leveled 1–4 second seed using stock sample inspection. See Compiler handoff for full seed criteria and a stock fallback. Drop the replacement WAV onto that oscillator’s Granular display.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `false` | — | — | — | — | — | — |
| B | `true` | Granular, `granular_source=SOURCE_WAV` **(drop-in)** | `-1` / `0` / `0` | `0.22` | `0` | — | `granular_density=11` (0–30 UI), `granular_grain_length=61` (ms), `granular_random_pitch=1.6` (st), `granular_random_pan=21` (%), `granular_random_grain_length=24` (%), `granular_random_offset=29` (%), `granular_loop=true`, `granular_reverse=true`, `filter_routing=filter` |
| C | `false` | — | — | — | — | — | — |
| Noise | `true` | Noise, `noise_type=Brown` | — / — / — | `0.057` | `0` | — | `filter_routing=filter` |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `moog_lowpass_24` | `0.49` | `17` | `10` | `100` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

B and Noise → Filter 1 → main rack → master. The noise sits beneath the source during the attack and decay. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.24` | `0.11` | `0.97` | `0.68` | `0.94` |
| ENV 2 · `env1` | `0.5` | `0.09` | `1.11` | `0.19` | `0.5` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Free` | `false` | `0.41` nominal Hz | `false` | Continuous cycling | `(0, 0.28, 0.5)` `(0.16, 0.14, 0.5)` `(0.44, 0.83, 0.67)` `(0.64, 0.91, 0.5)` `(0.84, 0.37, 0.5)` `(1, 0.28, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `env1` | `oscillator1.volume` | +18 | `false` | — | — |
| 2 | `env1` | `oscillator3.volume` | -5 | `false` | — | — |
| 3 | `lfo0` | `filter0.cutoff` | +17 | `true` | `macro0` | `false` |
| 4 | `macro1` | `oscillator1.volume` | +35 | `true` | — | — |
| 5 | `macro1` | `oscillator3.volume` | -4 | `true` | — | — |
| 6 | `macro2` | `filter0.drive` | +19 | `false` | — | — |
| 7 | `macro2` | `fx1.wet` | +20 | `false` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Winch | 66 | Steady low-pass after the envelope swell | Broad, uneven cutoff excursion | 3 |
| `macro1` | Grain | 56 | More audible noise relative to the grain swell | Stronger grain foreground over less noise | 4, 5 |
| `macro2` | Scrape | 41 | Softer and less flanged | More voice-filter drive and flanged edge | 6, 7 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXComp` | `74` | `kParamThresh=0.48` (normalized), `kParamRatio=2.8` (:1), `kParamAttack=7` (ms), `kParamRelease=125` (ms), `kParamMakeup=1` (gain factor) |
| `fx1` | 0 | `FXFlanger` | `12` | `kParamRate=0.21` (nominal rate), `kParamDepth=52` (%), `kParamFeedback=21` (%), `kParamWidth=86` (degrees on control) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=3`, `master_volume=0.42`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Use a recording with a directional transient to verify actual grain reversal and compare against the normal direction. Check for sound after very short and long swaps, and confirm the Brown layer stays low enough for the replacement source to dominate at Grain default. Check output with Scrape max on bass-heavy material.

## Ion Sieve

### 1. Preset

**Ion Sieve** · Inharmonic impact and tuned clang · Super experimental

A spectral strike whose highs take a second frequency shift while the lower band holds the impact together. Play midrange accents or short upper-register pairs. At full Shear, pitch becomes deliberately ambiguous.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers notch filter, envelopes, cutoff and pan modulation, and ordinary compression/EQ. Tier 2 is conditional and covers spectral playback with static kSpectralShift, FXSplit low/high topology, frequency shifting with FXBode and its branch wet destination, and shared C gain and pan. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc C (Spectral, index 2).** At compile time, set `spectral_source` to a real, compiler-accessible PCM WAV path. Choose a non-silent, moderately leveled 1–4 second seed using stock sample inspection. See Compiler handoff for full seed criteria and a stock fallback. Drop the replacement WAV onto that oscillator’s Spectral display.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `false` | — | — | — | — | — | — |
| B | `false` | — | — | — | — | — | — |
| C | `true` | Spectral, `spectral_source=SOURCE_WAV` **(drop-in)** | `0` / `0` / `0` | `0.29` | `0` | — | `warp_mode=kSpectralShift`, `warp_amount=0.38` (0–1), `spectral_warp_freq_lo=180` (Hz), `spectral_warp_freq_hi=8500` (Hz), `filter_routing=filter` |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `notch` | `0.58` | `16` | `3` | `62` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

C → Filter 1 → main rack split at 850 Hz. Low branch → Comp. High branch → Bode. The branches recombine → EQ → master. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.006` | `0.041` | `0.38` | `0.26` | `0.43` |
| ENV 2 · `env1` | `0.002` | `0.019` | `0.22` | `0` | `0.12` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Free` | `false` | `2` nominal Hz | `false` | Continuous cycling | `(0, 0.5, 0.5)` `(0.19, 1, 0.5)` `(0.34, 0.63, 0.5)` `(0.65, 0, 0.5)` `(0.81, 0.31, 0.5)` `(1, 0.5, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `env1` | `filter0.cutoff` | -16 | `false` | — | — |
| 2 | `lfo0` | `oscillator2.pan` | +12 | `true` | `macro0` | `false` |
| 3 | `macro0` | `fx2.wet` | +31 | `false` | — | — |
| 4 | `macro1` | `oscillator2.volume` | +32 | `true` | — | — |
| 5 | `macro2` | `filter0.wet` | -25 | `false` | — | — |
| 6 | `macro2` | `env0.release` | +9 | `false` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Shear | 60 | Less Bode shift in the high band and little pan motion | More shifted high band and stronger pan motion | 2, 3 |
| `macro1` | Charge | 47 | Reduced spectral input | Stronger hit into both FX branches | 4 |
| `macro2` | Residue | 27 | Shorter note-off and more deeply notched sound | Longer release with more full-band source before the split | 5, 6 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXSplit` | — | `kParamFreq=850` (Hz), `kParamModuleCount1=1`, `kParamModuleCount2=1` |
| `fx1` | 0 | `FXComp` | `100` | `kParamThresh=0.51` (normalized), `kParamRatio=2.2` (:1), `kParamAttack=8` (ms), `kParamRelease=103` (ms), `kParamMakeup=1` (gain factor) |
| `fx2` | 0 | `FXBode` | `34` | `kParamShift=39` (approx. % control), `kParamRange=760` (approx. Hz control), `kParamFeedback=12` (%), `kParamBlur=8` (%), `kParamDelayTime=0.028` (approx. s), `kParamOutputWidth=28` (% control) |
| `fx3` | 0 | `FXEQ` | — | `kParamFreq1=170` (Hz), `kParamGain1=-1.8` (dB), `kParamReso1=18` (0–100 scale, approximate Q control), `kParamFreq2=5700` (Hz), `kParamGain2=-2.5` (dB), `kParamReso2=25` (0–95 scale, approximate Q control) |

The splitter consumes the next two entries, one per branch. EQ runs after recombination. Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=3`, `master_volume=0.39`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Audition kSpectralShift and inspect that its warp survives a Spectral replacement. Use test material with separated low and high partials to verify that fx1 consumes the low branch, fx2 consumes the high branch, and fx3 receives the sum. Verify fx2.wet affects only the Bode branch, and check low-frequency retention, stereo and peaks at Shear max.

## Splinter Census

### 1. Preset

**Splinter Census** · Scattered percussion and noise gestures · Super experimental

Short grains and Geiger noise make a scattered percussion instrument. Play one note for isolated ticks or clusters of MIDI 53–84 for bursts. Two unsynced point LFOs vary the breakup and the noise edge.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers point LFOs, conventional filter types, Geiger noise, free stereo delay and rectification. Tier 2 is conditional and covers sparse granular playback with short grains and deliberately broad static randomization; dual-filter parallel balance; shared level modulation and stereo offset delay. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc A (Granular, index 0).** At compile time, set `granular_source` to a real, compiler-accessible PCM WAV path. Choose a non-silent, moderately leveled 1–4 second seed using stock sample inspection. See Compiler handoff for full seed criteria and a stock fallback. Drop the replacement WAV onto that oscillator’s Granular display.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `true` | Granular, `granular_source=SOURCE_WAV` **(drop-in)** | `0` / `0` / `0` | `0.31` | `0` | — | `granular_density=7.8` (0–30 UI), `granular_grain_length=23` (ms), `granular_random_pitch=4.8` (st), `granular_random_pan=55` (%), `granular_random_grain_length=32` (%), `granular_random_offset=48` (%), `granular_loop=true`, `filter_balance=0` (0–100), `filter_routing=filter` |
| B | `false` | — | — | — | — | — | — |
| C | `false` | — | — | — | — | — | — |
| Noise | `true` | Noise, `noise_type=Geiger` | — / — / — | `0.048` | `0` | — | `filter_balance=100` (0–100), `filter_routing=filter` |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `bandpass_12` | `0.6` | `24` | `9` | `75` | `parallel` |
| 2 | `true` | `highpass_24` | `0.49` | `12` | `4` | `100` | `parallel` |

A → Filter 1 via filter_balance=0. Noise → Filter 2 via filter_balance=100. Each filter independently feeds the main rack, then master. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.006` | `0.042` | `0.46` | `0.42` | `0.34` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Free` | `false` | `10` nominal Hz | `false` | Continuous cycling | `(0, 0.9, 0.5)` `(0.07, 0.9, 0.5)` `(0.12, 0.06, 0.5)` `(0.44, 0.06, 0.5)` `(0.49, 0.68, 0.5)` `(0.58, 0.68, 0.5)` `(0.65, 0.14, 0.5)` `(0.94, 0.14, 0.5)` `(1, 0.9, 0.5)` |
| LFO 2 / `lfo1` | `Free` | `false` | `2` nominal Hz | `false` | Continuous cycling | `(0, 0.59, 0.5)` `(0.18, 0.88, 0.5)` `(0.49, 0.27, 0.5)` `(0.72, 0.42, 0.5)` `(0.88, 0.08, 0.5)` `(1, 0.59, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `lfo0` | `oscillator0.volume` | -23 | `false` | `macro0` | `true` |
| 2 | `macro0` | `oscillator0.volume` | +15 | `false` | — | — |
| 3 | `lfo1` | `filter1.cutoff` | +22 | `true` | `macro1` | `false` |
| 4 | `macro1` | `oscillator3.volume` | +17 | `false` | — | — |
| 5 | `macro2` | `fx0.wet` | +22 | `false` | — | — |
| 6 | `macro2` | `env0.release` | +12 | `false` | — | — |
| 7 | `macro3` | `oscillator0.volume` | +26 | `true` | — | — |
| 8 | `random2` | `filter0.cutoff` | +10 | `true` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Fuse | 39 | Deeper amplitude interruptions with lower base level | Steadier, louder grains | 1, 2 |
| `macro1` | Fracture | 28 | Low, steady noise edge | More Geiger texture and wider cut-off movement on Filter 2 | 3, 4 |
| `macro2` | Trail | 41 | Shorter tails and low echo return | Longer note release with more echoes | 5, 6 |
| `macro3` | Grain In | 49 | Tucked sample branch | Stronger sample branch | 7 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXDelay` | `19` | `kParamTimeL=0.047` (s), `kParamTimeR=0.079` (s), `kParamBeatSync=false`, `kParamFeedback=34` (%), `kParamFreq=5400` (Hz) |
| `fx1` | 0 | `FXDistortion` | `22` | `kParamMode=kRectify`, `kParamDrive=28` (%) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=3`, `master_volume=0.41`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Verify that the filter-balance endpoints isolate each branch by listening to the sources separately. Confirm short grains remain audible on tiny material and Geiger does not take over at defaults. Test free delay timing and feedback decay. Check that both delay channels, the granular pan spread and the rectified return sum acceptably in mono.

## Impossible Stamp

### 1. Preset

**Impossible Stamp** · Mutating wavetable stabs · Super experimental

A sample-derived wavetable with independent slow frame travel and fast folding accents. Play sustained single notes around MIDI 48–72 to expose the two movements, or strike clusters for short, unstable bursts.

### 2. Compatibility

**Schema-targeted.** Tier 1 covers factory seed wavetable, two curated WT warp lanes, oscillating frame and warp routes, a low-pass filter, reverb and flanger. Tier 2 is conditional and covers audio-to-wavetable replacement, verification of genuinely differing imported frames, and the exact dual-warp combination and order after replacement. Generation, readback, loading and audio checks are pending on the installed system.

### 3. Oscillators

**Drop-in target · Osc A (Wavetable, index 0).** Initialize with `wavetable=acid` at `table_position=118`. Drop the audio on Osc A’s main display using a whole-table import option. A multi-frame import is required to hear variation across table position.

| Slot | Enabled | Engine and asset | Octave / st / approx. cents | Volume (0–1) | Pan (−50 to +50) | WT voices / detune (0–1) | Engine settings and route |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | `true` | Wavetable, `wavetable=acid` **(drop-in)** | `0` / `0` / `0` | `0.33` | `0` | `3` / `0.052` | `table_position=118` (0–256), `warp_mode=fold`, `warp_amount=0.31` (0–1), `warp_mode2=filter_lpf`, `warp_amount2=0.39` (0–1), `filter_routing=filter` |
| B | `false` | — | — | — | — | — | — |
| C | `false` | — | — | — | — | — | — |
| Noise | `false` | — | — | — | — | — | — |
| Sub | `false` | — | — | — | — | — | — |

### 4. Filters and routing

| Filter | Enabled | Type | Cutoff (0–1) | Resonance (0–100) | Drive (0–100) | Wet (0–100) | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `true` | `lowpass_24` | `0.71` | `10` | `3` | `86` | Initialized main path |
| 2 | `false` | — | — | — | — | — | — |

A → Filter 1 → main rack → master. The flanger processes the blended reverb and the remaining dry component. Leave FX sends unset.

### 5. Envelopes

| Envelope | Attack (s) | Hold (s) | Decay (s) | Sustain (0–1) | Release (s) |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · amp | `0.024` | `0.023` | `0.37` | `0.71` | `0.35` |

### 6. LFOs

| LFO / ID | Mode | Beat sync | Rate setting | Mono | Timing intent | Curve points (x, y, tension) |
| --- | --- | --- | --- | --- | --- | --- |
| LFO 1 / `lfo0` | `Free` | `false` | `0.73` nominal Hz | `false` | Continuous cycling | `(0, 0.51, 0.5)` `(0.14, 0.23, 0.4)` `(0.37, 0.94, 0.65)` `(0.53, 0.44, 0.5)` `(0.74, 0.08, 0.5)` `(0.91, 0.78, 0.5)` `(1, 0.51, 0.5)` |
| LFO 2 / `lfo1` | `Retrig` | `false` | `5` unsynced encoding | `false` | Cycle restarts at note-on | `(0, 0.88, 0.5)` `(0.1, 1, 0.5)` `(0.21, 0.18, 0.5)` `(0.31, 0.72, 0.5)` `(0.43, 0.22, 0.5)` `(0.64, 0.48, 0.5)` `(0.82, 0.07, 0.5)` `(1, 0.88, 0.5)` |

### 7. Matrix

| Row | Source ID | Destination ID | Signed depth | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `lfo0` | `oscillator0.table_position` | +37 | `true` | `macro0` | `false` |
| 2 | `lfo1` | `oscillator0.warp_amount` | +35 | `false` | `macro1` | `false` |
| 3 | `macro1` | `oscillator0.warp_amount2` | +21 | `false` | — | — |
| 4 | `macro1` | `fx1.wet` | +15 | `false` | — | — |
| 5 | `macro2` | `oscillator0.volume` | +31 | `true` | — | — |
| 6 | `macro3` | `fx0.wet` | +28 | `false` | — | — |
| 7 | `macro3` | `env0.release` | +15 | `false` | — | — |

### 8. Macros

| ID | Name | Start (0–100) | At 0 | At 100 | Matrix rows |
| --- | --- | --- | --- | --- | --- |
| `macro0` | Traverse | 79 | Fixed wavetable position | Wider traversal around position 118 | 1 |
| `macro1` | Anvil | 63 | Steadier fold, less LP warp and a milder flanger | Stronger folding accents, more LP warp and more flanging | 2, 3, 4 |
| `macro2` | Contact | 50 | Lower wavetable level | Higher level for thin imported tables | 5 |
| `macro3` | Afterimage | 32 | Drier, shorter notes | More Abyss return and longer note release | 6, 7 |

### 9. FX

| Processing order / flat index | Rack | Effect type | Wet (0–100) | Effect-specific params |
| --- | --- | --- | --- | --- |
| `fx0` | 0 | `FXReverb` | `15` | `kParamType=kAbyss`, `kParamSize=53` (%), `kParamDelay=19` (ms), `kParamWidth=88` (%) |
| `fx1` | 0 | `FXFlanger` | `17` | `kParamRate=0.43` (nominal rate), `kParamDepth=64` (%), `kParamFeedback=23` (%), `kParamWidth=145` (degrees on control) |

Omitted effects are off in the initialized preset.

### 10. Global

`mono=false`, `poly_count=4`, `master_volume=0.37`, `portamento_time=0`. `poly_count` is in voices, `master_volume` uses the normalized 0–1 scale, and `portamento_time` is in seconds. Leave other global settings at initialized defaults.

### 11. Verification notes

Verify acid position 118 and the reachable seed frame range. Confirm Fold operates before the second-lane LP warp and both settings survive import. Listen for meaningful Traverse differences on a heterogeneous multi-frame input. A single-frame or nearly stationary conversion keeps the folding rhythm and rack response, with little frame variation. Stress-test a bright import with Traverse, Anvil and Contact at max.

## Compiler handoff

- **Seed WAV.** `SOURCE_WAV` is a recipe-local placeholder for a real file path, used only as the value of the stated source field. Resolve one compiler-accessible, non-silent PCM WAV for the Sample, Granular and Spectral recipes. Prefer a 1–4 second, mono, moderately leveled, sustained, harmonically broad sound with little leading or trailing silence and clean edges. Use stock `list_sample_files()` and `analyze_sample_file()` on an available source folder. A verified audio-file fixture that meets those conditions is also suitable. If no suitable WAV is available, stock `custom_harmonics` can supply a seed as described below. For Sample patches, check the reported C5 playback reference on the installed system and allow for pitch and duration changing together as you play away from it.
- **Stock seed alternative.** In a disposable initialized generation fixture, use Osc A `custom_harmonics` with 96 identical frames. Each frame has 27 entries, all zero except harmonic 9 = `1.0`, harmonic 18 = `0.33`, and harmonic 27 = `0.16` (harmonics are one-based). Use the actual WAV asset path returned by the generator. Before reuse as `SOURCE_WAV`, verify that it is ordinary readable audio with adequate length, signal and useful level in each target engine. If neither seed method resolves a valid WAV, flag the affected recipes as incomplete. The staging wavetable and preset serve only to obtain the seed. Report the sample paths actually referenced by the final presets and keep those assets alongside the bank.
- **Compiler pass.** For each recipe, inspect the installed `list_parameters()` and generation input schema, confirm the required engine and resolvers, verify asset and frame paths, then generate from a fresh initialized fixture. Oscillator rows map to physical indices 0–4. Filters map to indices 0–1. Use the stated flat rack indices for FX routes and honor explicit false values. FXDelay's documented effect-specific Boolean `kParamBeatSync=false` must survive the installed `params` representation and raw readback. Resolve the generic schema's numeric/string union against the installed effect-specific Boolean support before accepting either delay recipe. Read and apply the individual verification notes along with these bank-wide checks.
- **Readback and replacement.** Read back enabled states, assets, unit conversions, matrix polarity and auxiliaries, parallel/serial paths, rack order and timing. In Serum 2, replace the audio in each designated display and check that the engine, settings and routes remain intact. For Wavetable targets, import the audio as a whole wavetable in the existing oscillator. Tonal sources generally yield more predictable frame spectra. Full-table audio import produces an oscillator source, so original playback timing and transients do not carry over.
- **Audition.** Check individual notes and the stated voice count at soft and hard velocities. Use a quiet sample, a near-full-scale sample, a very short transient, a longer tonal source and a broadband texture. Sweep each macro at minimum, default and maximum, then combine maximum input with maximum drive or wet. Verify audible replacement, note-off and repeat behavior, headroom and mono compatibility. Input controls offer manual compensation. An effectively silent file has no usable source signal, and a short one-shot can end before a contour finishes.
- **Acceptance.** These designs target the attached `serum-mcp 0.1.0` reference snapshot at `eada85a87f529e39f0c735d403c1067e00bbcc6c`. Seed selection, native generation, readback, load, audio and drag-and-drop retention remain compiler checks. Report the highest evidence level reached for each preset. If a defining setting or route fails, mark the preset incomplete and identify the failed dependency or mapping.

[serum-mcp tool and asset documentation](https://github.com/Celian-mrc/serum-mcp) · [Xfer audio-to-wavetable conversion reference](https://support.xferrecords.com/article/59-converting-samples-to-wavetables)
