# Between Sections

## 28 playable Serum 2 transitions for the space around the song

Most patches are designed to be felt when they disappear. A high tone comes in behind the end of a line, a short tap pulls the listener into the chorus, or the last chord leaves a little air across the beat switch. The louder patches supply a deliberate change of scale when the arrangement needs one.

**20 atmospheric underlays and eight foreground accents**, plus three conditional variants for a clocked riser, a split-band impact and a clocked pickup roll. The designs are original. Bladee and his collaborators inform the range of dynamics, vocal space and transitions, from the spare edges of *Eversince* through the luminous space of *333* and *Crest* to the stutters of *Spiderr* and the sharp switches in *Cold Visions*.

**[Patch index](#patch-index) · [Choose by the seam](#choose-by-the-seam) · [Timing and placement](#timing-and-placement) · [Compiler handoff](#compiler-handoff) · [Research](#research-and-listening-references)**

| Job | Start here | Where to put it |
| --- | --- | --- |
| Make the chorus lift almost imperceptibly | R01 Dim Halo or R04 Thread of Light | Under the last syllable or chord, above the bass |
| Build toward the drop | R06 Whiteout or R07 Blown Fuse | In a widening gap before the downbeat |
| Give the new section a soft edge | I01 Cloth Landing or I03 Wide Hush | On the incoming hit, with room for the kick and voice |
| Put weight under an empty downbeat | I06 Soft Collision or I07 Basement Drop | Use the low end there, then leave space before the next kick or 808 |
| Pull into a hard cut | P01 Inhale to Black or P06 Vacuum Seal | Finish the dry gate and its short release before beat 1 |
| Mark the last beat with rhythm | P03 Quiet Ratchet or P04 Parallel Dots | Sequence a one- or two-beat pickup with the given MIDI offsets |
| Carry over a new key or tempo | B01 Beyond the Last Word or B05 Side Door | Across the seam, with noise filling the space and both tonal sections free to move |
| Put a clear timestamp on a switch | B06 Tape Gravity or B07 Tear Line | Expose the falling contour or scrape in the last gap |

Recipes are schema-targeted against the supplied *Serum Sound Design Standard* and serum-mcp 0.1.0 snapshot `eada85a87f529e39f0c735d403c1067e00bbcc6c`. All 31 pass the embedded client schema and offline checks for aliases, module eligibility, routes, LFO curves and insert parameters. Stock generation, native readback, loading and listening remain pending.

## Patch index

**[Risers and uplifters](#risers-and-uplifters)**

| Preset | Role | Default use |
| --- | --- | --- |
| [R01 Dim Halo](#r01-dim-halo) | Tuned swell | Underlay |
| [R02 Breath Through Mesh](#r02-breath-through-mesh) | Atonal noise rise | Underlay |
| [R03 Up a Floor](#r03-up-a-floor) | Tuned pitch rise | Underlay |
| [R04 Thread of Light](#r04-thread-of-light) | High harmonic swell | Underlay |
| [R05 Clouds in the Stairwell](#r05-clouds-in-the-stairwell) | Chordal swell | Underlay |
| [R06 Whiteout](#r06-whiteout) | Accelerating uplifter | Accent |
| [R07 Blown Fuse](#r07-blown-fuse) | Distorted noise riser | Accent |

**[Section-entry impacts](#section-entry-impacts)**

| Preset | Role | Default use |
| --- | --- | --- |
| [I01 Cloth Landing](#i01-cloth-landing) | High-passed entry hit | Underlay |
| [I02 Floor Felt](#i02-floor-felt) | Light centered low hit | Underlay |
| [I03 Wide Hush](#i03-wide-hush) | Stereo upper splash | Underlay |
| [I04 Tin Halo](#i04-tin-halo) | Soft tuned metal hit | Underlay |
| [I05 Empty Hit](#i05-empty-hit) | Distant midrange entry | Underlay |
| [I06 Soft Collision](#i06-soft-collision) | Two-stage impact | Accent |
| [I07 Basement Drop](#i07-basement-drop) | Pitched sub drop | Accent |

**[Turnaround fills and pickups](#turnaround-fills-and-pickups)**

| Preset | Role | Default use |
| --- | --- | --- |
| [P01 Inhale to Black](#p01-inhale-to-black) | Dry reverse-contour pickup | Underlay |
| [P02 Needle Return](#p02-needle-return) | Tuned reverse-contour pickup | Underlay |
| [P03 Quiet Ratchet](#p03-quiet-ratchet) | One-beat noise roll | Underlay |
| [P04 Parallel Dots](#p04-parallel-dots) | Two-beat tuned roll | Underlay |
| [P05 Frame Drag](#p05-frame-drag) | Short tape-snag pickup | Underlay |
| [P06 Vacuum Seal](#p06-vacuum-seal) | Hard-stop pickup | Accent |
| [P07 Loose Teeth](#p07-loose-teeth) | Accelerating glitch fill | Accent |

**[Beat-switch bridges and downlifters](#beat-switch-bridges-and-downlifters)**

| Preset | Role | Default use |
| --- | --- | --- |
| [B01 Beyond the Last Word](#b01-beyond-the-last-word) | Atonal wash-out | Underlay |
| [B02 Old Key Leaves](#b02-old-key-leaves) | Common-tone bridge | Underlay |
| [B03 Room Under the Room](#b03-room-under-the-room) | Low-mid room tone | Underlay |
| [B04 Glass Dilute](#b04-glass-dilute) | Harmonic tail | Underlay |
| [B05 Side Door](#b05-side-door) | Atonal tempo bridge | Underlay |
| [B06 Tape Gravity](#b06-tape-gravity) | Pitched tape-stop illusion | Accent |
| [B07 Tear Line](#b07-tear-line) | Metallic downlifter | Accent |

**Conditional alternates.** [R06B Whiteout Clocked](#r06b-whiteout-clocked) · [I06B Soft Collision Split Tail](#i06b-soft-collision-split-tail) · [P04B Parallel Dots Clocked](#p04b-parallel-dots-clocked)

## Choose by the seam

| Arrangement | MIDI and placement | What to hear in the full mix |
| --- | --- | --- |
| Quiet verse into a brighter hook | At 144 BPM hold R01 MIDI 65 low under the last two beats. Place I01 on the first hook hit, or use P01 alone if the verse needs a breath. | Mute the transition tracks at low playback level. The hook should lose a little lift or definition when they disappear. The dry lead keeps its position either way. |
| One-bar intro into an intimate entrance | Start R02 one bar before the vocal. Release it early and leave the first sung attack dry. Use I05 only if an almost empty downbeat needs a reflection. | The listener hears attention move to the voice. Match the room to the space around the vocal and compare on a small speaker. |
| Melodic trap turnaround | At 148 BPM put P04 on the last two beats. Use the four pitches in the audition phrase or adapt them to notes shared by the outgoing chord and the hook. Pick P03 for a quieter source under busy drums. | Hear the fill near the back of the groove. It should make the entry feel inevitable without adding an independent hook. |
| Bright hook into a rough beat switch | Let B06 drag the last slot down. Put I06 on the incoming downbeat if it has room at the bottom. Give the next bass note its own slot, or use I03 if the bass already enters hard on beat 1. | The sudden difference in pitch and density does most of the work. One foreground gesture is often enough. |
| Unrelated key and new grid | Tail the old beat out with B05 at the stated relative millisecond offsets. Start a sparse new grid at 174 BPM, then add I01 on the first fuller return. | Noise can connect both sides without a leftover root. Keep the previous tempo's rhythmic rolls entirely on its side of the edit. |
| Common-note switch | For A minor into C minor, hold B02 on G across the change. Make the old chords end and the new chord speak around the stable note. | The shared pitch keeps a thread through the transition while the high layers get darker. |
| Loud section into a quiet outro | In the last gap play B07, then bring in B03 alone behind the first quiet notes. Start with the scrape's Wash low if the ending needs strong contrast. | The scrape should surrender the high end as the room tone takes over. The outro should have a different floor and less attack. |

**Mix the underlays by muting them.** Find the level at which the boundary seems weaker with the cue muted. If you can trace its melody or rhythms during a dense vocal, lower it or move its pitch away from the vocal line. As a starting move, pull an underlay track down 8–14 dB from its comfortable solo level before tuning it in context. Use the patch's Wash or Edge control when space or brightness is the actual conflict. Use the 808 or the effect as the main low-end event in each brief window.

## Timing and placement

Beat counts are quarter notes throughout this document. Use the earlier section's tempo to lay out a pickup and the incoming section's grid to place its first impact. An envelope set in seconds stays in seconds. The length of a core MIDI gate controls how much of the shape plays and when it releases. It leaves envelope and one-shot rates intact. For a longer build, use the sustained part of a recipe, begin it earlier, or use the clocked Whiteout after verification. For a shorter one, start later, let a smaller portion of the contour play or choose one of the short pickup voices.

| Incoming tempo for comparison | One beat (quarter note) | Two beats | One eighth note |
| --- | --- | --- | --- |
| 112 BPM | 536 ms | 1,071 ms | 268 ms |
| 144 BPM | 417 ms | 833 ms | 208 ms |
| 174 BPM | 345 ms | 690 ms | 172 ms |

- **A dry landing uses MIDI note-off.** End P01, P02 or P06 ahead of beat 1 by the recipe's initial margin. Bring the onset forward or back to control how much of the attack is heard. Check the last 50 ms against the kick or first sung word. A click-free nominal 8–10 ms release is brief but audible in isolation at some phase and level settings. Time the last audible sample in the target mix before calling the landing tight.
- **A clocked roll can be written as ordinary MIDI.** At 144 BPM P03's offsets of 0, 0.50 and 0.75 beats begin at about 0, 208 and 313 ms after the start of its one-beat clip. P04 uses the same system for its two-beat pattern, with shorter gates toward the end. Re-sequence from these offsets at the host tempo to preserve the rhythm. Both work with any tempo map the MIDI follows. The conditional variants R06B and P04B request a native eighth-note pulse and need verification in Serum.
- **A one-shot acceleration is a musical gesture.** The drawn curve in R06 and P07 has spaced peaks that get closer together. Its shape starts at note-on. Use its audible last peak to place the clip. A macro on Arc adjusts the amount of the motion or pulse, and the macro on Length in R01 alters the amp attack. Length is qualitative at the endpoints and does not retime a scan or change the host tempo.
- **A wash is allowed to cross beat 1.** The room's predelay and decay live separately from the dry MIDI gate. With a busy first word or hat, rehearse B01 or I05 around that event at the default Wash and at 0. For unrelated keys use the noise bridges. For related sections give the old tail a shared root or shorten the overlap.
- **Pitch the patches in context.** Audition a stable pitched transition on the destination root, fifth, or a common tone. The deeper sweeps may pass through dissonant pitches. For exposed sub drops use a register that keeps pitch and weight audible during the fall. The matrix depths in the recipes use signed control amounts. Measure a contour if a specific interval is needed.

## Compiler handoff

1. Inspect the installed schema and `list_parameters()`. Match the supplied snapshot where applicable. Resolve table paths, frame contents and the FX destination resolver. Pilot R01 for underlay level, R06 for the accelerating curve, I06 for staged low-end decay, P01 for the clean gap, P04 for MIDI timing and B05 for crossing a tempo edit. Build the conditional recipes separately.
2. Use a fresh initialized fixture per recipe. Index physical oscillators A/B/C/Noise/Sub as 0–4, Filter 1 as 0 and Filter 2 as 1. Explicitly disable every written off slot. All enabled sources in a given recipe follow the listed voice-filter path or enter the main chain directly. Filter 1's `output_routing=parallel` feeds the main path. Use rack 0 in written order and leave other racks and arps inactive. Follow the branch notes for I06B.
3. Preserve signed matrix depths, flags and exact source aliases. Envelope time and LFO rise and delay are seconds. Oscillator volume, warp and cutoff follow normalized scales. WT position is 0–256. Free-mode LFO rates are nominal Hz, Envelope and Retrig rate numbers are written with their flags, and the only explicitly synced rate is the eighth-note anchor `10.66`. Reverb `kParamDelay` is predelay in milliseconds. Preserve effect-specific wet values once, using the eligible unit's wet field. EQ and the splitter omit a wet field.
4. Generate the native files through the stock tool, then inspect readback. Confirm exact factory paths and frame ranges, levels, active sources, filter and effect routes, macro mappings and all LFO points. Check passage of explicit false and zero where they matter. On P04 and P04B, confirm the zero-wet insert stays dry at Wash 0. Compare macro positions with their designated test phrases. Report generation/readback, native loading and audio audition as separate statuses.
5. Use the written synthesis and MIDI placement for the transition. Dry cutoff pickups use an amplitude contour, filter movement and MIDI placement. The pitch-sinking stops model the gesture with synthesis, and the upper debris of the core impacts relies on layered timing and pan. Use I06B only after confirming its specific band split and low-end behavior. P04B and R06B have separate timing tests because note-triggered and tempo-synced behavior can differ on the installed tool.

## Risers and uplifters

### R01 Dim Halo

**Tuned swell · Underlay.** A soft high flute color fades in behind a steady root. The upper octave shimmers at the edge of a sung line.

**Play.** In F minor at 144 BPM, hold MIDI 65 at velocity 62 from two beats before the chorus. Release on beat 1 if the first word leaves room, or 120 ms early to leave more space.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.24` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=flute` · `table_position=142` · `octave=1` · `semitone=0` · `fine=3` · `volume=0.3` · `pan=10` · `unison=2` · `detune=0.024` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.32` · `resonance=4` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.62 | 0 | 0.66 | 0.76 | 0.17 |
| ENV 2 · `env1` | 0.8 | 0 | 0.4 | 0.75 | 0.11 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+11` | `false` | None | `false` |
| `macro0` | `env0.attack` | `+2.5` | `false` | None | `false` |
| `macro1` | `fx1.wet` | `+22` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Length | 10 | Base fade-in | Slower fade-in |
| `macro1` | Wash | 15 | Close air | More halo after the note |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 14 | `kParamRate=0.34` · `kParamDepth=6` · `kParamDelay=8` · `kParamFeedback=4` · `kParamFilt=7400` |
| `fx1` | `FXReverb` | 0 | 9 | `kParamType=kHall` · `kParamSize=46` · `kParamDelay=38` · `kParamWidth=78` |

**Global.** `master_volume=0.26` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Mute and restore at low playback level with the vocal present. The seam should feel wider while the top edge stays soft. Check both macros together at 100 for buildup.

### R02 Breath Through Mesh

**Atonal noise rise · Underlay.** A soft strip of pink noise opens upwards and breathes sideways. It can rise over a full chord or cross a key change.

**Play.** Hold MIDI 60 at velocity 58 for one bar at 136 BPM, beginning under the last words of the verse. End the note 90–140 ms before beat 1 for a breath break.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.27` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.47` · `resonance=11` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.84 | 0 | 0.92 | 0.86 | 0.079 |
| ENV 2 · `env1` | 1.36 | 0 | 0.38 | 0.72 | 0.065 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.47` · `mode=Free` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.125, 0.85), (0.25, 1), (0.375, 0.85), (0.5, 0.5), (0.625, 0.15), (0.75, 0), (0.875, 0.15), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+21` | `false` | None | `false` |
| `lfo0` | `oscillator3.pan` | `+13` | `true` | None | `false` |
| `macro0` | `filter0.resonance` | `+16` | `false` | None | `false` |
| `macro1` | `fx0.wet` | `+18` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 20 | Diffuse breath | More resonant focus |
| `macro1` | Wash | 12 | Near breath | A little space around it |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 6 | `kParamType=kVintage` · `kParamSize=26` · `kParamDelay=13` · `kParamWidth=52` |

**Global.** `master_volume=0.28` · `mono=false` · `poly_count=3` · `portamento_time=0`.

**Verify.** Check the cutoff pass and resonance at Edge 100 using headphones and a small mono speaker. Confirm the note click is absent and fricatives stay in front.

### R03 Up a Floor

**Tuned pitch rise · Underlay.** A steady note holds the key while a distant overtone climbs in two stages. The pitch motion comes from the smaller voice.

**Play.** Use MIDI 62 in D minor, velocity 66, with a 1.6–2.3 s gate across the end of a verse. Try a short 650 ms gate for the first portion of the lift.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.27` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=104` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.05` · `pan=12` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.57` · `resonance=6` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.21 | 0 | 0.88 | 0.72 | 0.12 |
| ENV 2 · `env1` | 0.73 | 0 | 0.42 | 0.78 | 0.08 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.54` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One pass from note-on. Check the final level and note release. Curve (x, y) with `tension=0.5` on every point. (0, 0), (0.17, 0.04), (0.45, 0.48), (0.59, 0.48), (0.84, 0.82), (1, 1).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+24` | `false` | None | `false` |
| `lfo0` | `oscillator1.pitch` | `+28` | `false` | `macro0` | `false` |
| `macro1` | `fx0.wet` | `+20` | `false` | None | `false` |
| `key_track` | `filter0.cutoff` | `+10` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 46 | Root and stable octave color | Wider two-stage pitch lift |
| `macro1` | Wash | 14 | Mainly direct | A softer pitched reflection |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 9 | `kParamType=kSpace` · `kParamSize=40` · `kParamDelay=25` · `kParamWidth=69` |

**Global.** `master_volume=0.27` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Check that Arc adds motion to B only and that the stable root remains audible. At the shortest gate listen for a clean cutoff of the moving note.

### R04 Thread of Light

**High harmonic swell · Underlay.** A thin supported octave brightens late, then disappears quickly. This is a small lift for a chord change that already has enough bass and snare.

**Play.** Use MIDI 69 at velocity 58 over an A minor passage. Start one quarter note before the change at 140 BPM and release 20 ms before the downbeat.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.31` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=7` · `volume=0` · `pan=10` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.39` · `resonance=7` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.27 | 0 | 0.3 | 0.72 | 0.023 |
| ENV 2 · `env1` | 0.33 | 0 | 0.28 | 0.63 | 0.021 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+22` | `false` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+9` | `false` | None | `false` |
| `macro1` | `fx0.wet` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 40 | Soft single tone | More thin upper light |
| `macro1` | Wash | 5 | A dry exit | More short reflection |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 3 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=11` · `kParamWidth=47` |

**Global.** `master_volume=0.25` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The register should feel airy through a vocal. Test MIDI 64–76 at Edge 100 and keep the overtone below the sibilance of the lead.

### R05 Clouds in the Stairwell

**Chordal swell · Underlay.** A dim, choir-like color rises under held notes. Slow movement changes the upper harmonics and leaves space for the lead's melody.

**Play.** Play MIDI [60,67,74] at velocity 55 for two bars at 80 BPM. For a sparse trap setting use just MIDI 67 on the last half bar at 160 BPM.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=84` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.29` · `pan=0` · `unison=3` · `detune=0.036` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=flute` · `table_position=145` · `octave=1` · `semitone=0` · `fine=-4` · `volume=0.16` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.52` · `resonance=13` · `drive=1` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 1.17 | 0 | 1.38 | 0.78 | 0.56 |
| ENV 2 · `env1` | 1.6 | 0 | 0.68 | 0.66 | 0.32 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.28` · `mode=Free` · `beat_sync=false` · `mono=true` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.16, 0.91), (0.34, 0.68), (0.59, 0.12), (0.78, 0.35), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+13` | `false` | None | `false` |
| `lfo0` | `oscillator0.table_position` | `+9` | `true` | `macro0` | `false` |
| `key_track` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `macro1` | `fx0.wet` | `+28` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 30 | Steady held chord | More harmonic drift |
| `macro1` | Wash | 19 | Clearer direct impact | Wider sense of distance |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 14 | `kParamType=kHall` · `kParamSize=55` · `kParamDelay=46` · `kParamWidth=86` |

**Global.** `master_volume=0.24` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** In mono the chord should keep a recognisable center. At Wash 100 shorten the incoming gate or leave room for the hall if the lead is dense.

### R06 Whiteout

**Accelerating uplifter · Accent.** A rising pitched current with increasingly close accents. The sustained center carries the key as the faster pulses gather across the sides.

**Play.** Hold MIDI 57 at velocity 87 for about 2.0 s. At 150 BPM use the written one-shot for the overall build, then move the whole MIDI note earlier or later to place the last pulse against the drop.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.24` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=76` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=3` · `detune=0.057` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.044` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.44` · `resonance=14` · `drive=3` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.21 | 0 | 0.53 | 0.83 | 0.064 |
| ENV 2 · `env1` | 1.52 | 0 | 0.24 | 0.8 | 0.06 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One pass from note-on. Check the final level and note release. Curve (x, y) with `tension=0.5` on every point. (0, 0), (0.12, 0.16), (0.24, 0), (0.35, 0.37), (0.46, 0.03), (0.54, 0.53), (0.626, 0.05), (0.69, 0.67), (0.747, 0.06), (0.793, 0.78), (0.837, 0.1), (0.876, 0.92), (0.911, 0.17), (0.941, 1), (0.964, 0.13), (0.985, 0.74), (1, 0).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+33` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `+25` | `false` | None | `false` |
| `lfo0` | `oscillator1.volume` | `+58` | `false` | `macro0` | `false` |
| `macro1` | `fx1.wet` | `+27` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 63 | Sustained lift and air | Pronounced accelerating pulses |
| `macro1` | Wash | 19 | Focused climb | More trailing space |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 20 | `kParamRate=0.63` · `kParamDepth=8` · `kParamDelay=8` · `kParamFeedback=6` · `kParamFilt=9400` |
| `fx1` | `FXReverb` | 0 | 10 | `kParamType=kHall` · `kParamSize=49` · `kParamDelay=21` · `kParamWidth=83` |

**Global.** `master_volume=0.34` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Count clear early and late pulses on held notes. At Arc 100 verify the faster cluster stays legible in mono. The point spacings shape acceleration and the audible duration needs checking.

### R07 Blown Fuse

**Distorted noise riser · Accent.** A narrow current opens into a fizzy, torn upper band. The little pitch trace leaves a contour through the static as a direct setup for a drop.

**Play.** At 156 BPM try MIDI 62 at velocity 96 for two beats. End the MIDI gate 70 ms before the first kick if you want a gap. Check Edge at 0 and 85.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=112` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.29` · `pan=0` · `unison=1` · `detune=0` · `warp_mode=bend` · `warp_amount=0.18` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.27` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.43` · `resonance=22` · `drive=4` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.24 | 0 | 0.38 | 0.82 | 0.04 |
| ENV 2 · `env1` | 0.69 | 0 | 0.23 | 0.76 | 0.035 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+34` | `false` | None | `false` |
| `env1` | `oscillator0.pitch` | `+36` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `+39` | `false` | None | `false` |
| `macro1` | `filter0.resonance` | `+16` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 48 | Bright focused sweep | More folded grain |
| `macro1` | Focus | 16 | Broad static | Narrower-feeling resonant trace |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 20 | `kParamMode=kLinFold` · `kParamDrive=39` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=300` · `kParamGain1=-2.5` · `kParamFreq2=6800` · `kParamGain2=-2.8` |

**Global.** `master_volume=0.34` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Shape the end first. At Edge 85 a high strike should stay distinct from alias whistles and from the first chord after the drop.

## Section-entry impacts

### I01 Cloth Landing

**High-passed entry hit · Underlay.** A padded snap puts a soft rim around the first note of a section. A trace of tuned pitch sits beneath the cloth-like noise.

**Play.** At 144 BPM play MIDI 65 at velocity 60 for 90 ms on beat 1, on top of the first chord and kick.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.24` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.36` · `resonance=5` · `drive=1` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.013 | 0 | 0.18 | 0.05 | 0.06 |
| ENV 2 · `env1` | 0.002 | 0 | 0.061 | 0 | 0.041 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator3.volume` | `+23` | `false` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+10` | `false` | None | `false` |
| `macro1` | `fx0.wet` | `+18` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 51 | Rounded tuned puff | More pink-noise contact |
| `macro1` | Wash | 13 | Small hit | Subtle short room |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 7 | `kParamType=kVintage` · `kParamSize=19` · `kParamDelay=8` · `kParamWidth=49` |

**Global.** `master_volume=0.28` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Check the attack without the kick, then together. Edge at 100 should expose texture without becoming a second snare. The first vowel of the chorus should remain clear.

### I02 Floor Felt

**Light centered low hit · Underlay.** A compact triangle thud with a small octave tick. It marks a new section when the first kick is absent or delayed.

**Play.** Use MIDI 39 at velocity 74 with an 85 ms gate. At 146 BPM audition it alone at beat 1, then with the first 808 delayed by one eighth note.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=triangle` · `octave=0` · `volume=0.32` · `pan=0` · `filter_routing=master` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

Enabled sources → main output.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.113 | 0 | 0.032 |
| ENV 2 · `env1` | 0.003 | 0 | 0.033 | 0 | 0.02 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+17` | `false` | None | `false` |
| `macro0` | `oscillator4.volume` | `+21` | `false` | None | `false` |
| `macro1` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Weight | 19 | Light low hit | Fuller triangle |
| `macro1` | Edge | 15 | Only a brief octave tick | More octave body in the short hit |

**FX.** None.

**Global.** `master_volume=0.34` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check the root at MIDI 36, 39 and 43. The low hit should be brief enough to vacate the 808's entry at the chosen spacing.

### I03 Wide Hush

**Stereo upper splash · Underlay.** A thin cap of silvery debris spreads over the new chord. A short pink-noise center keeps the cue present at low level.

**Play.** Place MIDI 70 at velocity 62 on a hook downbeat and gate for 130 ms. Layer with the real kick and bass.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=107` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.15` · `pan=-22` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=dying_sine` · `table_position=104` · `octave=1` · `semitone=0` · `fine=6` · `volume=0.13` · `pan=22` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.17` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.4` · `resonance=6` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.009 | 0 | 0.16 | 0.09 | 0.11 |
| ENV 2 · `env1` | 0.02 | 0 | 0.15 | 0 | 0.055 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.table_position` | `+15` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `+23` | `false` | None | `false` |
| `macro1` | `filter0.cutoff` | `+10` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Wash | 23 | Short stereo splash | Longer-feeling high haze |
| `macro1` | Edge | 13 | More body in the splash | A thinner top-side accent |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 16 | `kParamType=kSpace` · `kParamSize=41` · `kParamDelay=24` · `kParamWidth=90` |

**Global.** `master_volume=0.27` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** At Wash 100, check that the sides never mask the first sung consonant. Listen in mono for enough of the center puff to mark the entry.

### I04 Tin Halo

**Soft tuned metal hit · Underlay.** A small inharmonic strike dissolves into a cleaner ring. The quick decay makes it work as punctuation behind a sung cadence.

**Play.** In B minor play MIDI 71 at velocity 58 on a bridge entry. Start with a 120 ms gate. Play a second at MIDI 66 after one bar.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.36` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=6` · `fine=17` · `volume=0` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=1` · `fine=-19` · `volume=0` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.65` · `resonance=5` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.32 | 0 | 0.12 |
| ENV 2 · `env1` | 0.002 | 0 | 0.059 | 0 | 0.03 |
| ENV 3 · `env2` | 0.002 | 0 | 0.11 | 0 | 0.04 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+26` | `false` | `macro0` | `false` |
| `env2` | `oscillator2.volume` | `+16` | `false` | None | `false` |
| `macro1` | `fx0.wet` | `+19` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 37 | Soft ring and faint higher partial | Together the partials read as metal |
| `macro1` | Wash | 16 | Focused note | A little hall around the ring |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 9 | `kParamType=kHall` · `kParamSize=36` · `kParamDelay=19` · `kParamWidth=71` |

**Global.** `master_volume=0.29` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The upper partials should vanish before the ring. At Edge 100 check for a pitch clash on dense chords or an abrasive high whistle.

### I05 Empty Hit

**Distant midrange entry · Underlay.** A narrow little knock sits low in the mix, followed by a wider delayed reflection. The room makes a sectional entry feel larger.

**Play.** Play MIDI 64 at velocity 60 exactly on beat 1, gate 105 ms. Try this in an arrangement where the new section opens on one lead note or one vocal.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_mini` · `table_position=98` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.34` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.16` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Brown` · `volume=0.04` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.52` · `resonance=16` · `drive=2` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.012 | 0 | 0.18 | 0.06 | 0.077 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `macro0` | `filter0.cutoff` | `+14` | `false` | None | `false` |
| `macro1` | `fx0.wet` | `+24` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+10` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 20 | Muted knock | Brighter, thinner strike |
| `macro1` | Wash | 28 | Quiet reflection | More room after the hit |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 17 | `kParamType=kHall` · `kParamSize=54` · `kParamDelay=70` · `kParamWidth=87` |

**Global.** `master_volume=0.26` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Check that the room arrives after the hit at default. With Edge at 100 make sure the moving passband keeps the fundamental region audible across MIDI 57–69.

### I06 Soft Collision

**Two-stage impact · Accent.** A brief centered low boom leads into upper fragments panned around it. Independent layer contours leave the top audible after the low hit.

**Play.** Trigger MIDI 38 at velocity 94 from beat 1 of a 150 BPM switch. Use a 155 ms gate for a clipped hit or ~300 ms for more room in the upper layer. Audition the next 808 one eighth note later.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=93` · `octave=2` · `semitone=0` · `fine=0` · `volume=0.24` · `pan=-23` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=119` · `octave=2` · `semitone=0` · `fine=9` · `volume=0.15` · `pan=23` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=master` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

Enabled sources → main output.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.31 | 0.07 | 0.085 |
| ENV 2 · `env1` | 0.002 | 0 | 0.081 | 0 | 0.032 |
| ENV 3 · `env2` | 0.005 | 0 | 0.15 | 0 | 0.048 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+69` | `false` | `macro0` | `false` |
| `env1` | `oscillator0.pitch` | `+23` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+27` | `false` | `macro1` | `false` |
| `env2` | `oscillator1.table_position` | `+22` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Weight | 72 | Upper debris by itself | Strongest short centered boom |
| `macro1` | Edge | 60 | Mostly pitched fragments | More noise contact |

**FX.** None.

**Global.** `master_volume=0.46` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Read the low-band decay and listen at Weight 100. Check that the high layer persists as the root recedes, that the center stays intact in mono and that the kick or 808 has room at its actual entry.

### I07 Basement Drop

**Pitched sub drop · Accent.** A two-stage descending sine slips below the new rhythm. A quiet second harmonic gives the first part of the bend enough definition to translate.

**Play.** Use MIDI 43 on the last eighth before beat 1 in a 140 BPM session. Gate for 140 ms if the new kick starts on beat 1, or keep it to ~340 ms when the drop has a low-end gap.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.57` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

Enabled sources → main output.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.009 | 0 | 0.35 | 0.04 | 0.047 |
| ENV 2 · `env1` | 0.003 | 0 | 0.088 | 0 | 0.039 |

**LFOs**

- LFO 1 · `lfo0` · `rate=2.6` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One pass from note-on. Check the final level and note release. Curve (x, y) with `tension=0.5` on every point. (0, 0), (0.17, 0.28), (0.34, 0.48), (0.66, 0.77), (0.89, 0.98), (1, 1).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.pitch` | `-46` | `false` | `macro0` | `false` |
| `lfo0` | `oscillator1.pitch` | `-46` | `false` | `macro0` | `false` |
| `env1` | `oscillator1.volume` | `+24` | `false` | `macro1` | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 62 | Short stable low thump | Deepest glide |
| `macro1` | Edge | 41 | Fundamental alone | More definition near the strike |

**FX.** None.

**Global.** `master_volume=0.44` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check Arc 100 with a tuner or spectrum through the pitch fall. Avoid unreliable notes below the usable playback range. Measure residual low energy before allowing a simultaneous 808.

## Turnaround fills and pickups

### P01 Inhale to Black

**Dry reverse-contour pickup · Underlay.** Filtered pink air gathers just late enough to sound like a pull toward beat 1. The short dry release leaves the new section's transient exposed.

**Play.** At 144 BPM place MIDI 60 one beat before the landing, velocity 60. End the gate 20 ms ahead of beat 1. At 112 BPM try the same end point and move the onset later to keep ~400 ms of build.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.29` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.45` · `resonance=13` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.365 | 0 | 0.16 | 0.94 | 0.009 |
| ENV 2 · `env1` | 0.38 | 0 | 0.19 | 0.9 | 0.008 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+24` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+10` | `false` | None | `false` |
| `macro0` | `filter0.resonance` | `+16` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 24 | Diffuse pull | More focused air |

**FX.** None.

**Global.** `master_volume=0.29` · `mono=false` · `poly_count=3` · `portamento_time=0`.

**Verify.** On the rendered track, confirm the sound has fallen below the chosen audibility floor before the kick or vocal enters. Check differing velocities and Edge positions for spikes.

### P02 Needle Return

**Tuned reverse-contour pickup · Underlay.** A nearly bare tone starts below pitch and comes up from behind the last chord. An overtone briefly appears at the top of the inhale.

**Play.** In C-sharp minor use MIDI 61 at velocity 57 from 360 ms before beat 1 to 18 ms before beat 1. Use the same pitch as the new melody's first held note.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.38` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.36` · `resonance=6` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.31 | 0 | 0.17 | 0.88 | 0.01 |
| ENV 2 · `env1` | 0.004 | 0 | 0.22 | 0 | 0.02 |
| ENV 3 · `env2` | 0.28 | 0 | 0.12 | 0.52 | 0.011 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `-22` | `false` | `macro0` | `false` |
| `env1` | `oscillator1.pitch` | `-22` | `false` | `macro0` | `false` |
| `env2` | `oscillator1.volume` | `+27` | `false` | `macro1` | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 39 | Stable note under the inhale | More of the upward return to pitch |
| `macro1` | Edge | 29 | Soft sine | Briefly brighter overtone |

**FX.** None.

**Global.** `master_volume=0.28` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Confirm the root approaches a stable pitch near the end at Arc 100. Keep enough overlap to hear the sweep and enough silence to hear the downbeat separately.

### P03 Quiet Ratchet

**One-beat noise roll · Underlay.** Soft, finely spaced taps give the last beat a shuffle. Narrower noise up high reads like contact under the drums.

**Play.** At 144 BPM, one beat before the boundary, place MIDI 60 at quarter-note beat offsets 0, 0.50 and 0.75, with gates 42/41/32 ms and velocities 53/64/58. End all notes before beat 1.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.3` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_24` · `cutoff=0.52` · `resonance=18` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.052 | 0.02 | 0.018 |
| ENV 2 · `env1` | 0.002 | 0 | 0.036 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+13` | `false` | None | `false` |
| `velocity` | `oscillator3.volume` | `+18` | `false` | None | `false` |
| `macro0` | `filter0.resonance` | `+17` | `false` | None | `false` |
| `macro1` | `filter0.cutoff` | `-14` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 25 | Soft paper contact | More resonant tap |
| `macro1` | Muffle | 20 | Brighter tap | Lower passband center |

**FX.** None.

**Global.** `master_volume=0.27` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Check separated taps at 112 and 174 BPM. The last hit should stay out of the downbeat's transient and remain a quieter gesture than the snare.

### P04 Parallel Dots

**Two-beat tuned roll · Underlay.** A muted pitched bead can outline a last chord before a switch. The fast end of the roll is played as separate notes and responds to velocity.

**Play.** At 148 BPM use a two-beat clip starting two beats before the boundary. Quarter-note offsets 0, 0.50, 1.00, 1.50, 1.75. MIDI 64/67/71/67/64 at velocities 54/64/69/59/71, with gates 55/62/50/42/30 ms.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.36` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=89` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.58` · `resonance=6` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.12 | 0.06 | 0.041 |
| ENV 2 · `env1` | 0.002 | 0 | 0.052 | 0 | 0.031 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+25` | `false` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+14` | `false` | None | `false` |
| `macro1` | `fx0.wet` | `+14` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 37 | Round muted bead | More short harmonic contact |
| `macro1` | Wash | 7 | Dry close feel | Small halo around the roll |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 0 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=9` · `kParamWidth=55` |

**Global.** `master_volume=0.29` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Check that all notes speak distinctly over an active hi-hat and that the final tail stays clear of the next transient at 174 BPM. Reduce Wash to 0 for the shortest default tail.

### P05 Frame Drag

**Short tape-snag pickup · Underlay.** A small pitched event sags and kinks upward once. The gesture can fill the breath between two syllables.

**Play.** At 150 BPM use MIDI 68 at velocity 59 about one eighth note before the boundary. Try gates of 90 and 150 ms. Allow at least 35 ms after note-off before the next attack on the dry setting.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_warm` · `table_position=93` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.31` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=-2` · `volume=0.16` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.53` · `resonance=12` · `drive=6` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.014 | 0 | 0.24 | 0.12 | 0.031 |

**LFOs**

- LFO 1 · `lfo0` · `rate=5` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One pass from note-on. Check the final level and note release. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.11, 0.24), (0.3, 0), (0.48, 0.28), (0.72, 0.83), (0.87, 0.65), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.pitch` | `+20` | `true` | `macro0` | `false` |
| `lfo0` | `oscillator1.pitch` | `+20` | `true` | `macro0` | `false` |
| `macro1` | `fx0.wet` | `+30` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 40 | Straight pitched flick | More dip and rebound |
| `macro1` | Edge | 19 | Clean, softened shape | More tape color |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 13 | `kParamMode=kTapeSat` · `kParamDrive=26` |

**Global.** `master_volume=0.3` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** On a held note, inspect the dip and return as distinct stages. At short gates the rise can truncate. Arc 100 should stay recognizably tied to the note you played.

### P06 Vacuum Seal

**Hard-stop pickup · Accent.** A larger intake builds through two timbral stages and cuts to a dry gap. A stable upper tone supports the final rush of air.

**Play.** At 144 BPM hold MIDI 57 at velocity 90 for roughly two beats, ending the note 25 ms before beat 1. Test the same 25 ms gap under the first kick at session tempo.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=66` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.28` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.29` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.47` · `resonance=18` · `drive=1` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.72 | 0 | 0.45 | 0.94 | 0.008 |
| ENV 2 · `env1` | 0.36 | 0 | 0.16 | 0.65 | 0.006 |
| ENV 3 · `env2` | 0.78 | 0 | 0.17 | 0.86 | 0.007 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+15` | `false` | None | `false` |
| `env2` | `filter0.cutoff` | `+18` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+25` | `false` | None | `false` |
| `macro0` | `filter0.resonance` | `+19` | `false` | None | `false` |
| `macro1` | `oscillator0.volume` | `+17` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 35 | Broad intake | Sharper resonance |
| `macro1` | Tone | 21 | Air carries the rush | More pitched body at the top |

**FX.** None.

**Global.** `master_volume=0.39` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Measure the last 50 ms at Edge 100 and decide how much actual silence the drop needs. Strong resonance should avoid a squeal, and dry release should avoid a click.

### P07 Loose Teeth

**Accelerating glitch fill · Accent.** Four uneven pulses of hard digital color gather at the end of a short held note. It leaves a cold interruption between otherwise smooth sections.

**Play.** Hold MIDI 69 at velocity 88 for about 0.75 s just before the switch. Align by ear using its last pulse. Shortening the gate makes a chopped fill.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=91` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `warp_mode=quantize` · `warp_amount=0.19` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.56` · `resonance=16` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.008 | 0 | 0.8 | 0.78 | 0.025 |

**LFOs**

- LFO 1 · `lfo0` · `rate=1.32` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One pass from note-on. Check the final level and note release. Curve (x, y) with `tension=0.5` on every point. (0, 0), (0.04, 0.53), (0.13, 0.08), (0.3, 0), (0.34, 0.73), (0.41, 0.11), (0.55, 0), (0.58, 0.84), (0.65, 0.13), (0.74, 0), (0.77, 1), (0.83, 0.12), (0.91, 0), (1, 0).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.volume` | `+49` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+20` | `false` | `macro0` | `false` |
| `macro1` | `oscillator0.warp_amount` | `+20` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 42 | Dry pitched steps | More noise on each step |
| `macro1` | Grain | 31 | Less waveform grit | More stepped waveform color |

**FX.** None.

**Global.** `master_volume=0.4` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Count four main pulses and confirm their gaps contract. Check follow-up notes for retrigger and confirm the volume goes quiet at the contour's last point.

## Beat-switch bridges and downlifters

### B01 Beyond the Last Word

**Atonal wash-out · Underlay.** A soft breath enters after the line and falls away in a dim hall. Its noise-only source can carry the handoff between unrelated chords.

**Play.** Tap MIDI 60 at velocity 62 about 250 ms before the switch, with a 200 ms gate. Let its wet tail cross the line where there is room in the incoming section.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.26` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.5` · `resonance=10` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.067 | 0 | 0.66 | 0.14 | 0.24 |
| ENV 2 · `env1` | 0.002 | 0 | 0.41 | 0 | 0.13 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+18` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `+41` | `false` | None | `false` |
| `macro1` | `filter0.cutoff` | `-13` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Wash | 33 | A little room behind the breath | More space across the boundary |
| `macro1` | Muffle | 24 | More open air | Darker passband |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 16 | `kParamType=kHall` · `kParamSize=62` · `kParamDelay=34` · `kParamWidth=85` |

**Global.** `master_volume=0.26` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** With the entrance vocal and synth present, compare Wash 0 and its default. The gap should feel less empty without the bright part of the breath drawing focus.

### B02 Old Key Leaves

**Common-tone bridge · Underlay.** A quiet stable tone narrows as the higher layer falls away. It can hold a shared note through a switch from one harmony to another.

**Play.** Use MIDI 67 for A minor into C minor at velocity 53. Begin one beat before and release one beat after the change. For unrelated harmonies without a suitable common tone use B01 or B05.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.29` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=fm_piano` · `table_position=86` · `octave=1` · `semitone=0` · `fine=-3` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=6` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.17 | 0 | 0.93 | 0.58 | 0.27 |
| ENV 2 · `env1` | 0.1 | 0 | 0.51 | 0 | 0.15 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.57` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One pass from note-on. Check the final level and note release. Curve (x, y) with `tension=0.5` on every point. (0, 1), (0.23, 0.83), (0.6, 0.3), (0.85, 0.08), (1, 0).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+24` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+20` | `false` | `macro0` | `false` |
| `macro1` | `fx0.wet` | `+21` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 48 | Near-steady tone color | A clearer retreat from brightness |
| `macro1` | Wash | 14 | Dry link between chords | More halo at the handoff |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 11 | `kParamType=kSpace` · `kParamSize=49` · `kParamDelay=34` · `kParamWidth=73` |

**Global.** `master_volume=0.27` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Play the patch across both progressions. Verify that the root remains steady and that the retreating upper layer preserves the incoming chord and its singer.

### B03 Room Under the Room

**Low-mid room tone · Underlay.** Brown noise suggests faint air through a wall. Its slow movement supplies a background during a drumless breakdown.

**Play.** Hold MIDI 48 at velocity 57 from one bar before the pads take over. Try four seconds in an ambient interlude and release before the bass returns.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Brown` · `volume=0.26` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.42` · `resonance=13` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.66 | 0 | 1.18 | 0.82 | 0.79 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.25` · `mode=Free` · `beat_sync=false` · `mono=true` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.16, 0.91), (0.34, 0.68), (0.59, 0.12), (0.78, 0.35), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `filter0.cutoff` | `+8` | `true` | `macro0` | `false` |
| `lfo0` | `oscillator3.volume` | `+6` | `true` | `macro0` | `false` |
| `macro1` | `fx0.wet` | `+22` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 27 | Still air | A slow change in color and level |
| `macro1` | Wash | 24 | Near room tone | An audible faint interior |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 15 | `kParamType=kVintage` · `kParamSize=38` · `kParamDelay=22` · `kParamWidth=72` |

**Global.** `master_volume=0.25` · `mono=false` · `poly_count=2` · `portamento_time=0`.

**Verify.** Check accumulation with your pad and 808. The movement should sit quietly behind the instruments and the bandpass should remove unnecessary deep rumble.

### B04 Glass Dilute

**Harmonic tail · Underlay.** A soft upper chord loses definition as its bright stroke falls away. A long, late return gives the outgoing harmony a distant afterimage.

**Play.** In A minor play MIDI [60,64,71] at velocity 55 for 800 ms and release before the new section. For a pitch change that clashes with the old chord, play a shared tone alone or end the event earlier.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=flute` · `table_position=144` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.24` · `pan=0` · `unison=2` · `detune=0.039` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=119` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=-13` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.09` · `pan=11` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.34` · `resonance=5` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.13 | 0 | 0.98 | 0.35 | 0.37 |
| ENV 2 · `env1` | 0.09 | 0 | 0.48 | 0 | 0.14 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+28` | `false` | `macro0` | `false` |
| `macro1` | `fx1.wet` | `+35` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 30 | Soft passing chord | More glass at the front |
| `macro1` | Wash | 35 | Defined dry notes | More delayed hall |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 13 | `kParamRate=0.3` · `kParamDepth=7` · `kParamDelay=10` · `kParamFeedback=4` · `kParamFilt=10500` |
| `fx1` | `FXReverb` | 0 | 15 | `kParamType=kHall` · `kParamSize=65` · `kParamDelay=86` · `kParamWidth=92` |

**Global.** `master_volume=0.24` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** At Wash 100 listen for retained old notes against the new harmony. Check that the low band stays clear. Time the dry note and the tail as separate parts of the arrangement.

### B05 Side Door

**Atonal tempo bridge · Underlay.** A narrow band of soft static drifts downward, making a short gap feel continuous while the rhythmic grid changes.

**Play.** Between 142 and 174 BPM sections, start one MIDI 60 note at velocity 62 about 450 ms before the cut and end it about 120 ms after. Place by the feel of the seam in seconds.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.27` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.61` · `resonance=16` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.14 | 0 | 0.51 | 0.45 | 0.24 |

**LFOs**

- LFO 1 · `lfo0` · `rate=1.16` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One pass from note-on. Check the final level and note release. Curve (x, y) with `tension=0.5` on every point. (0, 0), (0.21, 0.08), (0.5, 0.38), (0.76, 0.87), (1, 1).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `filter0.cutoff` | `-27` | `false` | `macro0` | `false` |
| `macro1` | `fx0.wet` | `+25` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 57 | Nearly still filtered noise | More downward motion |
| `macro1` | Wash | 21 | Close static | More air into the new section |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 11 | `kParamType=kSpace` · `kParamSize=44` · `kParamDelay=23` · `kParamWidth=73` |

**Global.** `master_volume=0.265` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Compare against both grids. At Arc 100 the filtered noise should still avoid a fixed pitched whistle. At Wash 100 make sure the old space leaves room for the incoming hats.

### B06 Tape Gravity

**Pitched tape-stop illusion · Accent.** A solid tone slows in two descending stages as the filter closes. The sense of transport drag comes from pitch and tone together.

**Play.** Play MIDI 60 at velocity 83 about 700–900 ms before the change. Gate until the chosen stop point. Use the released tail as part of the outgoing section.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_warm` · `table_position=107` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.43` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=-2` · `volume=0.23` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.63` · `resonance=12` · `drive=6` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.012 | 0 | 0.83 | 0.53 | 0.035 |
| ENV 2 · `env1` | 0.008 | 0 | 0.31 | 0.11 | 0.047 |

**LFOs**

- LFO 1 · `lfo0` · `rate=1.15` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One pass from note-on. Check the final level and note release. Curve (x, y) with `tension=0.5` on every point. (0, 0), (0.17, 0.03), (0.41, 0.29), (0.52, 0.44), (0.71, 0.49), (0.91, 0.92), (1, 1).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.pitch` | `-68` | `false` | `macro0` | `false` |
| `lfo0` | `oscillator1.pitch` | `-68` | `false` | `macro0` | `false` |
| `lfo0` | `filter0.cutoff` | `-29` | `false` | None | `false` |
| `env1` | `oscillator1.volume` | `+18` | `false` | None | `false` |
| `macro1` | `fx0.wet` | `+28` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 64 | Filter darkening and volume taper | Deep staged pull down |
| `macro1` | Edge | 36 | Soft edges | More tape coloration |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 26 | `kParamMode=kTapeSat` · `kParamDrive=38` |

**Global.** `master_volume=0.42` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Check that the two oscillators fall together and that the final pitch plateaus before the tail vanishes on a long gate. At maximum Arc verify you still hear a defined initial pitch before the descent.

### B07 Tear Line

**Metallic downlifter · Accent.** An upper-band scrape disintegrates through a short flange and a little folding. The start is a brief hard edge followed by a wider upper tail.

**Play.** Use MIDI 62 at velocity 90 on the last eighth of the old beat. Hold for 350–625 ms according to how much of the next section can carry the scrape.

**Compatibility.** Tier 1, schema-targeted. Factory sources and documented native controls.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=134` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.34` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=6` · `fine=-16` · `volume=0` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0.19` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.39` · `resonance=10` · `drive=3` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.005 | 0 | 0.62 | 0.12 | 0.095 |
| ENV 2 · `env1` | 0.002 | 0 | 0.09 | 0 | 0.042 |

**LFOs**

- LFO 1 · `lfo0` · `rate=1.4` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One pass from note-on. Check the final level and note release. Curve (x, y) with `tension=0.5` on every point. (0, 1), (0.08, 0.89), (0.25, 0.64), (0.43, 0.69), (0.7, 0.29), (1, 0).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.pitch` | `+44` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+23` | `false` | None | `false` |
| `env1` | `oscillator1.volume` | `+19` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `+33` | `false` | None | `false` |
| `macro1` | `fx2.wet` | `+27` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 50 | Metallic scrape with slight folding | Rougher fractured harmonics |
| `macro1` | Wash | 15 | Tight release | More suspended reflection |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 14 | `kParamMode=kLinFold` · `kParamDrive=38` |
| `fx1` | `FXFlanger` | 0 | 26 | `kParamRate=0.46` · `kParamDepth=41` · `kParamFeedback=22` · `kParamWidth=148` |
| `fx2` | `FXReverb` | 0 | 9 | `kParamType=kHall` · `kParamSize=42` · `kParamDelay=22` · `kParamWidth=76` |

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** At Edge 100 sweep MIDI 55–74 for harsh resonances and test mono around the entrance. Use the foreground version in a break with enough room around the hats.

## Conditional alternates

### R06B Whiteout Clocked

**Host-synced uplifter · Accent.** Soft eighth-note pulses rise through a brighter filter as the gate continues. The pulses stay on the musical grid at different session tempos, with a held root below them.

**Play.** At 120 and 150 BPM, try MIDI 57 at velocity 83 with a two-beat gate, then one full bar. Let the last dry pulse finish before beat 1 if a kick follows.

**Compatibility.** Tier 2 conditional, schema-targeted. Eighth-note pulse using the observed raw synced rate 10.66. Confirm note-on phase and host-tempo spacing. R06 is the unsynced accelerating one-shot.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.27` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=78` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=2` · `detune=0.048` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.038` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.46` · `resonance=13` · `drive=1` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.1 | 0 | 0.64 | 0.87 | 0.055 |
| ENV 2 · `env1` | 1.1 | 0 | 0.46 | 0.78 | 0.06 |

**LFOs**

- LFO 1 · `lfo0` · `rate=10.66` · `mode=Retrig` · `beat_sync=true` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Restarts the curve on each note. Curve (x, y) with `tension=0.5` on every point. (0, 0), (0.047, 0.85), (0.2, 0.58), (0.49, 0.13), (0.72, 0), (1, 0).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator1.volume` | `+49` | `false` | `macro0` | `false` |
| `env1` | `filter0.cutoff` | `+29` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `+15` | `false` | None | `false` |
| `macro1` | `fx1.wet` | `+24` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Arc | 60 | Smooth sustained riser | More defined eighth-note pulses |
| `macro1` | Wash | 16 | Close pulse | More reflected pulse trail |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 18 | `kParamRate=0.52` · `kParamDepth=7` · `kParamDelay=7` · `kParamFeedback=7` · `kParamFilt=8700` |
| `fx1` | `FXReverb` | 0 | 9 | `kParamType=kHall` · `kParamSize=43` · `kParamDelay=21` · `kParamWidth=78` |

**Global.** `master_volume=0.34` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Verify eighth-note spacing and note-on phase at both test tempos. The amplitude arc lifts with time in seconds. A short gate should take a slice of the climb and a long gate should reach the bright sustain. If the synced shape cannot be verified, use R06 as the one-shot or sequence P04 on-grid.

### I06B Soft Collision Split Tail

**Upper-band impact · Accent.** A low boom recedes at the center while chorus and hall act on the band above a 180 Hz crossover. The upper debris can spread further while the low branch stays dry.

**Play.** Use MIDI 38, velocity 90 and a 150–280 ms gate. Compare with I06 in mono, then add the next 808 after an eighth note at 150 BPM.

**Compatibility.** Tier 2 conditional, schema-targeted. Uses a 180 Hz two-band insert split. Generate only after the installed stock mapping is confirmed. I06 uses independently timed layers through the main output.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=96` · `octave=2` · `semitone=0` · `fine=0` · `volume=0.21` · `pan=-14` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=121` · `octave=2` · `semitone=0` · `fine=6` · `volume=0.14` · `pan=14` · `unison=1` · `detune=0` · `filter_routing=master` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=master` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=false` |
| 1 | `enabled=false` |

Enabled sources → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.33 | 0.08 | 0.087 |
| ENV 2 · `env1` | 0.002 | 0 | 0.081 | 0 | 0.032 |
| ENV 3 · `env2` | 0.004 | 0 | 0.17 | 0 | 0.061 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+66` | `false` | `macro0` | `false` |
| `env1` | `oscillator0.pitch` | `+22` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+18` | `false` | None | `false` |
| `macro1` | `fx2.wet` | `+34` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Weight | 71 | High debris only | More direct short boom |
| `macro1` | Wrap | 25 | Short upper reflection | More high band in the hall |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXSplit` | 0 | — | `kParamFreq=180` · `kParamModuleCount1=0` · `kParamModuleCount2=2` |
| `fx1` | `FXChorus` | 0 | 25 | `kParamRate=0.41` · `kParamDepth=9` · `kParamDelay=11` · `kParamFeedback=6` · `kParamFilt=8700` |
| `fx2` | `FXReverb` | 0 | 14 | `kParamType=kHall` · `kParamSize=53` · `kParamDelay=29` · `kParamWidth=91` |

**Branch order.** `fx0` consumes zero Low entries and two High entries, `fx1` then `fx2`. The two bands recombine at the main output. The tail belongs to the High branch.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** Read back the exact splitter and two High entries. Compare below and above the split while auditioning a fresh native file and test for bass spill through the crossover. At Wrap max the low window should stay close to I06. If it does not, keep the dry core version.

### P04B Parallel Dots Clocked

**Host-synced tuned roll · Underlay.** A soft bead repeats on a held note with a drawn eighth-note pulse. The gate determines how many pulses are heard.

**Play.** Hold MIDI 67 at velocity 64 for two beats at 120 and 150 BPM. Begin two beats before the landing and end the gate 25 ms before the boundary. For the one-beat version begin one beat before it instead.

**Compatibility.** Tier 2 conditional, schema-targeted. Uses an eighth-note synced, note-retriggered LFO at the observed raw anchor 10.66. Confirm the actual division, phase behavior and repeat times in Serum before release. P04 works with separately sequenced gates.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=91` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.59` · `resonance=7` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.23 | 0.9 | 0.019 |

**LFOs**

- LFO 1 · `lfo0` · `rate=10.66` · `mode=Retrig` · `beat_sync=true` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Restarts the curve on each note. Curve (x, y) with `tension=0.5` on every point. (0, 0), (0.026, 1), (0.14, 0.58), (0.35, 0.09), (0.52, 0), (1, 0).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.volume` | `+47` | `false` | None | `false` |
| `lfo0` | `oscillator1.volume` | `+29` | `false` | `macro0` | `false` |
| `macro1` | `fx0.wet` | `+17` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 41 | Soft sine pulses | More upper color on each pulse |
| `macro1` | Wash | 0 | Dry finish | Very small lingering room |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 0 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=9` · `kParamWidth=48` |

**Global.** `master_volume=0.3` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Onsets should be separated by around 250 ms at 120 BPM and 200 ms at 150 BPM. Expect four pulse onsets in a two-beat gate and two in one beat when started on-grid. Check the first pulse with an off-grid note start and a repeated note. If the shape or phase fails, sequence P04 with separate notes.

## Release audition

| Test | Method | Acceptance |
| --- | --- | --- |
| Vocal space | Match each underlay's audible level in the mix, then alternate it in and out of a full arrangement at low monitoring volume. Test a dry vocal and a voice with an existing tail. | The change of section feels weaker without the underlay. The words, pitch and transient of the voice remain clear. |
| Dry downbeat | Render P01, P02 and P06 at 112/144/174 BPM with the note-off margin in each recipe. Overlay an incoming kick or sharp cue. Test velocities 50, 80 and 110. | The desired gap is audible without an unwanted tick or a cloud over the first transient. Keep the measured final audible time with each release note. |
| Tempo and retrigger | Move P03 and P04 across tempo changes and check placement of the final taps from the MIDI offsets. For P04B and R06B verify 250 ms eighth-note spacing at 120 BPM and 200 ms at 150 BPM with the actual host. | MIDI-sequenced versions follow the arrangement. The optional clocked versions start predictably from the note and maintain their division. |
| One-shot shape | Audition R03, R06, P07, I07, B05 and B06 with short and long gates. Trigger twice with clear silence between notes and repeat notes in a test of the shortest gates. | Short gates give a clean excerpt. Held notes progress through the point list once. The next note starts its own gesture. |
| Low end | Compare I02, I06, I07 and I06B in mono and against a real 808 at the intended beat offset. Solo the region roughly below 100 Hz in a verification render and check overlap where the new bass enters. | The lowest layer stays centered and hands off before the competing bass takes over. The conditional split's low branch stays dry when the upper tail is raised. |
| Key handoff | Try B02 on a shared note and B01 or B05 across unrelated chords. Play the old voice and new voice on different tracks while matching loudness. | The pitched bridge supports both chords. The unpitched bridge leaves no obvious lingering old note. |
| Tail and peak | Compare stereo, mono and small-speaker playback. Run each macro at 0, default and 100. Test paired maxima on the noisy riser and the split impact. | Air layers remain subordinate at default, accents survive mono, and the strongest settings avoid clipping, painful resonance and a buried downbeat. |

## Research and listening references

### Bladee and collaborators

- **Space around the voice.** Contemporary coverage of *Eversince* singles out the restraint and breath of “Skin” and “Xd Out” alongside bigger arrangements elsewhere on the same record. This is the starting point for the quiet high partial in R04, the narrow filtered breath of R02, and the post-vocal space in B01. Those patches can deepen a pocket without adding a melodic phrase. [The FADER, Eversince](https://www.thefader.com/2016/05/25/bladee-eversince-album-stream) · [Pitchfork interview with Bladee](https://pitchfork.com/features/cover-story/bladee-interview/)
- **Light held through change.** *333* credits Whitearmor alongside Lusi, Gud, Mechatok and Joakim Benon. The open production palette leaves room for the wash, the bright edge or the pulse to be the focus of a section. Its brighter side informed R01 and B04, where a high color can carry depth at low level. *Crest* extends the idea into sectional composition. Coverage of “5 Star Crest” describes several beat switches linked with repeating vocal ideas. B02 makes a shared pitch do that structural work and I05 lets a distant reflection mark an entrance on its own. [YEAR0001, 333 credits](https://year0001.com/yr0115) · [Cherwell, 333 review](https://www.cherwell.org/2020/08/04/review-bladees-333/) · [Pitchfork, Crest](https://pitchfork.com/reviews/albums/bladee-ecco2k-crest/) · [Apple Music, Crest](https://music.apple.com/us/album/crest/1613300234)
- **Soft color against moving drums.** *The Fool* pairs trance-like synth figures with bass and drum impact. *Spiderr* includes stuttering percussion, breathy details and more abrasive shifts within the same palette. That leads to the muted beads of P04, the tiny offbeat contacts of P03, and P07's more exposed glitch. The MIDI patterns and oscillator shapes are original. [Pitchfork, The Fool](https://pitchfork.com/reviews/albums/bladee-the-fool/) · [Pitchfork, Spiderr](https://pitchfork.com/reviews/albums/bladee-spiderr/)
- **Contrast across the seam.** In *Cold Visions*, aggressive contributions from producers including F1LTHY and Warpstr sit alongside quieter work by Whitearmor, Yung Sherman, Lusi and Woesum. The production shifts quickly from pressure to haze. I06, R07 and B07 take the pressure side, while B03 and B05 handle the quieter reset. The later *Sulfur Surfer* again puts bright arpeggios and rougher textures in the same sound world, reinforcing the decision to let one bank cover both extremes. [Pitchfork, Cold Visions](https://pitchfork.com/reviews/albums/bladee-cold-visions/) · [The FADER, Cold Visions coverage](https://www.thefader.com/2024/04/01/songs-you-need-in-your-life-april-2024) · [Pitchfork, Sulfur Surfer](https://pitchfork.com/reviews/albums/bladee-sulfur-surfer/)

### Synthesis, dynamics and timing

- **Reverse contour and offset.** Traditional reverse reverb builds toward a source. A separate note with a long attack and short release can put a related contour immediately before a downbeat in real time. P01 makes it unpitched, P02 adds a tuning trajectory and P06 uses overlapping filter envelopes with a dry cutoff. The wet bridge patches are designed separately so the layer can continue behind the new section. [Sound On Sound, Creating Reverse Reverb](https://www.soundonsound.com/techniques/creating-reverse-reverb) · [Sound On Sound, Advanced Reverberation](https://www.soundonsound.com/techniques/advanced-reverberation-part-1)
- **Distance without a louder cue.** Reflections, spectrum and direct-to-wet balance can put an event behind the lead. I05 and B04 let the direct hit arrive first, with more predelay than the tight hits. R02 and B05 use narrow noise bands to avoid occupying the entire mix. Solo tuning is followed by a vocal-present mute test. [Sound On Sound, Creating a Sense of Depth in Your Mix](https://www.soundonsound.com/techniques/creating-sense-depth-your-mix) · [Sound On Sound, reverb controls](https://www.soundonsound.com/techniques/reverb-what-do-all-those-knobs-do)
- **Decouple the impact from the wash.** Low-frequency overlap can mask kick and bass and spend headroom quickly. I06 gives the boom its own short amplitude envelope and keeps spatial movement above it. I06B goes further with an upper-only processing branch. The compiler must verify the actual crossover and the depth of the incoming 808 before relying on that split. [Sound On Sound, Mixing Bass](https://www.soundonsound.com/techniques/mixing-bass) · [Upstream FX splitter behavior](https://github.com/Celian-mrc/serum-mcp/blob/main/docs/PARAMETER_SCHEMA.md)
- **Build around exposed Serum behavior.** Xfer documents the oscillators, filters and routings. The supplied standard defines which settings the stock generator can make. The upstream measurements establish free-running LFO anchors and report a readback of 10.66 for an eighth-note rate. R06 and P07 use one-shot point curves for acceleration by changing peak spacing. R06B and P04B deliberately use only the reported synced anchor and have dedicated native verification for timing and phase. All four include a timed MIDI audition that exercises their written LFO modes. [Xfer Serum 2 manual](https://xferrecords.com/web-manual/serum-2/welcome) · [Xfer routing reference](https://xferrecords.com/web-manual/serum-2/routing-an-oscillator-or-filter) · [serum-mcp parameter notes](https://github.com/Celian-mrc/serum-mcp/blob/main/docs/PARAMETER_SCHEMA.md)

## Factory dependencies

| Alias | Relative to Serum Tables |
| --- | --- |
| `analog_basic` | `Analog/Basic Shapes.wav` |
| `analog_mini` | `Analog/Basic Mini.wav` |
| `analog_warm` | `S2 Tables/Analog/DM - OSCAR.wav` |
| `digital_fm` | `S2 Tables/Digital/Basic OPL.wav` |
| `dying_sine` | `S2 Tables/Digital/Dying Sine.wav` |
| `flute` | `S2 Tables/Digital/JF Flute.wav` |
| `fm_piano` | `S2 Tables/Digital/FM Piano.wav` |
| `harmonic_smooth` | `S2 Tables/Digital/Harmonic Series Smooth.wav` |

Use built-in Noise choices `Pink`, `White` and `Brown` and the built-in Sub alias `triangle` where written. Confirm the expected sine in `analog_basic` at position 0 and the audible `flute` frames at 142–145. The other WT positions are nominal sound-design choices. Check their timbre and the full span of any modulation. All recipes use the installed factory library.
