# Idle Signals

## A three-volume Serum 2 preset collection for screens left on

A television fills the gap between programs. A console waits for a selection. A bright shopping concourse keeps its air and lights running after the people have gone. **Idle Signals** follows that progression from the early 1990s to the mid-2000s through playable instruments, short interface cues and held room tones.

**36 factory-based recipes**, 12 per volume, plus **two conditional alternates** for cross-oscillator FM and a generated harmonic wavetable. Each volume can score its own scene or supply the harmony, low end and accents for an arrangement. The recipes target the supplied *Serum Sound Design Standard* and serum-mcp 0.1.0 snapshot `eada85a87f529e39f0c735d403c1067e00bbcc6c`. The supplied client schema, effect-specific parameters and documented modulation mappings were checked offline. Generation, readback, native loading and audio audition remain pending.

**[Patch index](#patch-index) · [How to play the trilogy](#how-to-play-the-trilogy) · [Compiler handoff](#compiler-handoff) · [Research](#research-and-listening-references)**

| | I · End of Transmission | II · Memory Card Lobby | III · Atrium Screensaver |
| --- | --- | --- | --- |
| Scene | Early-’90s late-night cable, local information and teletext | Late-’90s console interfaces, car-select music and atmospheric jungle | Mid-’00s glossy interfaces, weather graphics and empty public interiors |
| Front of the note | Softened brass, tape-sagging lead and muted tines | Compact LED-like pings, bright hits and tight stabs | Clean tines, soft glass contact and curved droplet attacks |
| Held sound | Shared slow wow, narrow strings and faint pink hiss | Repeating wavetable movement, clean bass and traces of pitch-dependent grain | Steady center, PWM or breath up high, long space behind the note |
| Room | Close, narrow Vintage reverb and dry textures | Shallow chorus or flange into compact digital space | Wide chorus and a separately audible hall arrival |
| Low end | Rounded centered triangle or filtered analog tone | Dry sine and restrained upper-band motion over triangle | Clean center with modest attack harmonics |
| Suggested home | 72–98 BPM for lounge, lo-fi or vaporwave comping | 158–172 BPM for atmospheric jungle and DnB | 82–116 BPM for downtempo, mall ambience or glossy pop |

## Patch index

**[Volume I — End of Transmission](#end-of-transmission)** · Early 1990s · Late-night cable and teletext

| Preset | Role |
| --- | --- |
| [I01 Isobars After Midnight](#i01-isobars-after-midnight) | Pad |
| [I02 Regional Strings](#i02-regional-strings) | Pad |
| [I03 Page 204](#i03-page-204) | Keys |
| [I04 Local Forecast Mallet](#i04-local-forecast-mallet) | Pluck |
| [I05 Community Bulletin](#i05-community-bulletin) | Keys / Brass |
| [I06 Hotel Channel Bass](#i06-hotel-channel-bass) | Bass |
| [I07 Coax Low End](#i07-coax-low-end) | Bass |
| [I08 Tape-Sag Caption](#i08-tape-sag-caption) | Lead |
| [I09 Before the Station ID](#i09-before-the-station-id) | Chime / Ident |
| [I10 Cabinet Hum](#i10-cabinet-hum) | Drone / Texture |
| [I11 Raster Search](#i11-raster-search) | Noise / Transition |
| [I12 Bars Without Picture](#i12-bars-without-picture) | Poly Keys / Organ |

**[Volume II — Memory Card Lobby](#memory-card-lobby)** · Late 1990s · 32-bit menus and atmospheric jungle

| Preset | Role |
| --- | --- |
| [II01 Save Slot Weather](#ii01-save-slot-weather) | Pad |
| [II02 Lobby Without a Player](#ii02-lobby-without-a-player) | Pad / Choir |
| [II03 Car Select After Rain](#ii03-car-select-after-rain) | Pad / Strings |
| [II04 Memory Card Glass](#ii04-memory-card-glass) | Keys |
| [II05 Cursor Step](#ii05-cursor-step) | UI / Percussion |
| [II06 Invalid Slot](#ii06-invalid-slot) | UI / Alert |
| [II07 Rubber Checkpoint](#ii07-rubber-checkpoint) | Pluck / Arp voice |
| [II08 Breakwater Sine](#ii08-breakwater-sine) | Sub Bass |
| [II09 Slip Road](#ii09-slip-road) | Rolling Bass |
| [II10 Bypass Chord](#ii10-bypass-chord) | Jungle Stab |
| [II11 Sector Lid](#ii11-sector-lid) | Pitched Percussion |
| [II12 Drive Bay Pending](#ii12-drive-bay-pending) | Sweep / Ident |

**[Volume III — Atrium Screensaver](#atrium-screensaver)** · Mid-2000s · Liminal mall and Frutiger Aero

| Preset | Role |
| --- | --- |
| [III01 Atrium Tines](#iii01-atrium-tines) | Keys |
| [III02 Directory Vibraphone](#iii02-directory-vibraphone) | Keys / Mallet |
| [III03 Sun Through the Directory](#iii03-sun-through-the-directory) | Lead / Flute |
| [III04 Waterline Contact](#iii04-waterline-contact) | Pluck / Droplet |
| [III05 Glass Beads in Sequence](#iii05-glass-beads-in-sequence) | Pluck / Arp voice |
| [III06 Airlock Bubbles](#iii06-airlock-bubbles) | Pluck / Resonant FX |
| [III07 Skybridge Horizon](#iii07-skybridge-horizon) | Pad |
| [III08 Aquarium Screensaver](#iii08-aquarium-screensaver) | Pad / Air Bed |
| [III09 Welcome Screen at Noon](#iii09-welcome-screen-at-noon) | Startup Chime |
| [III10 Air Handler over Tiles](#iii10-air-handler-over-tiles) | Drone / Room Tone |
| [III11 Carpark Announcement](#iii11-carpark-announcement) | FX / Intercom Key |
| [III12 Concourse Underlight](#iii12-concourse-underlight) | Bass |

**Conditional alternates.** [I03B Page 204 Two-Operator FM](#i03b-page-204-two-operator-fm) · [III04B Waterline Contact Harmonic Table](#iii04b-waterline-contact-harmonic-table)

## How to play the trilogy

The returning roles make the chronology audible. Compare **I03 → II04 → III01** with the same keyboard part to hear the note change from a soft tine behind a small speaker to a clipped digital glint and then a direct, glossy strike with a late reflection. Compare **I09 → II12 → III09** for three kinds of idle-screen announcement. For each volume's quietest part, try **I10**, a held **II01** chord with the Grain and Space macros low, and **III10**. Leave real silence after each gesture so the environment is part of the arrangement.

| Session | Starting arrangement | Listen for |
| --- | --- | --- |
| Three-era A/B at 92 BPM | Play MIDI `[53,60,64,67]` → `[55,62,65,69]` on I03, II04 and III01 separately. Use one chord per bar, velocity 72, 400 ms gates, followed by a bar of silence. Match perceived dry-note level. | I is closest and warmest, II has the clearest short upper strike, and III has a new sense of distance after the attack. |
| Tape-haze lo-fi or vaporwave at 82 BPM | Build the bass with I06 and answer each I03 chord with I08. Lay I11 across the turn into bar 5, then return to dry keys. | Let one texture own the noise floor. Start with I11 quiet when I08's flutter is up or the arrangement has vinyl/tape noise of its own. |
| Atmospheric jungle at 164 BPM | Put II08 under the break, place II10 on the offbeat, and let II01 hang across a two-bar space. Use II05 or II11 as a single punctuation voice. | A tight bass stop gives the kick a slot. The minor-ninth stab's release, digital grain and break's cymbal energy should remain distinct. |
| Liminal mall and downtempo at 94 BPM | Play III01 on `[53,60,64,67,69]` and III02 as a two-note reply. Place III10 low in the gaps and let III11 announce an empty section. | III01's direct chord should stay intelligible before its hall arrives. The room tone should be most apparent when muted during a pause. |
| Cross-era cloud rap or glossy pop at 106 BPM, or 53 BPM half-time | Start with I06 at MIDI 36–43, manually sequence II07 at MIDI 67–79, and voice III07 at MIDI 60 and above. Use III04 in a vocal gap. | Give the bass the center, give the arpeggio the attack, and put the high pad behind both. If the chorus stacks up, reduce the pad's Skylight or Atrium before raising the arp. |
| Dreampunk scene transition | Set II12 under a sustained III08 upper dyad. After both releases, play a single I09 cue quietly on a fresh downbeat. | Keep one tail in the foreground. The transition comes from the space between sources and their different decay shapes. |

For harmony, start with open major sevenths and add9 voicings in I and III, and minor sevenths, minor ninths or suspended voicings in II. With extended chords, distribute voices across registers and use one instrument in the true sub range at a time. UI and pitched-FX voices follow the notes you play. Any arpeggio, chord and cue sequence in this document is audition MIDI you can play or sequence. The presets themselves need only a held or triggered MIDI note.

## Compiler handoff

1. **Confirm the installed implementation.** Inspect `list_parameters()` and the installed generation schema. Match the supplied snapshot where applicable and confirm the selected aliases, destination resolver and effect types. Validate asset paths, wavetable metadata and expected frame regions before batch generation. Folder structure for the eventual bank can follow the three volumes as written, with optional alternates beside their parents.
2. **Start from init.** Use a new initialized fixture per preset, with all unlisted effects, arps and modulation routes inactive. The slot rows are physical slots 0–4. Use the rows for both filters. `filter_routing=filter` feeds the enabled voice filter. Filter 1's `output_routing=parallel` sends its output into the main path. `filter_routing=master` feeds the main path directly when the voice filters are off. All inserts run in order on rack 0. Preserve all module enable flags, listed zero-volume layers and the written booleans. Supply only fields that apply to the engine.
3. **Keep the scales as written.** Oscillator volume, detune, warp and filter cutoff are normalized 0–1. Fine is approximate cents. WT position uses 0–256. Filter resonance, drive, wet, macros and eligible insert wet use 0–100. Matrix amounts are signed depth units. Envelope times including hold and portamento are seconds. Reverb `kParamDelay` is predelay in milliseconds. Chorus delay and depth are nominal milliseconds, and chorus and flanger rates are raw recipe settings. Free-mode LFO rates are nominal Hz. Retrig and Envelope rate numbers are explicit off-sync recipe settings with behavior to verify. Use the exact point lists and timing flags. An LFO with `mono=true` requests shared movement. Where `mono=false`, voice movement follows the mode. An empty or unlisted auxiliary source is null. For `fxN.wet`, N is the zero-based FX index in the written chain. Use the unit's `wet` field once and omit wet on EQ. EQ uses the initialized band shapes. Values and modulation depths are starting points for verification in the installed instrument.
4. **Generate and compare.** Pilot I01 and I04 for drift and layered decay, II01 and II08 for downsample texture and sine fundamentals, and III01 and III04 for long predelay and pitch motion. Generate, inspect readback and compare field by field. Include table metadata, static controls, all routing flags, modulation endpoints and effect order. Review values that serialize through native defaults before reporting a discrepancy. If a requested behavior is blocked, report its status and the exact affected control. Both conditional alternates already have complete core equivalents in the bank.
5. **Audition through Serum when available.** Use the native files to confirm the sound and behavior. Use the release checks below and each recipe's test. Record the highest evidenced state for every preset. The progression is schema-targeted, generated with readback verified, load verified, then audio verified. Mark a blocking mismatch incomplete.

**Implementation choices.** Volume I treats the TV and tape transport as part of the sound. Pitch shifts use fine or pitch modulation, with Pink noise, filtered tone and low Tape Sat blends alongside them. Cabinet Hum uses pitched musical approximations of electrical hum. Volume II uses `kDownsample` on two recipes as a color and repeats wavetable motion for a compact loop impression. The cues are original synthesis, with the hardware and menus supplying the period references. Several electric keys use FM-colored factory spectra and additive decay layers. The two-operator preset is conditional. Volume III uses synthetic room tone and algorithmic spaces, with a conventional swept bandpass for the vowel-like pluck. The architecture comes from note spacing and predelay as well as reverb width. The core bank requires factory assets only.

## Factory dependencies

| Alias | Relative to Serum Tables |
| --- | --- |
| `analog_basic` | `Analog/Basic Shapes.wav` |
| `analog_mini` | `Analog/Basic Mini.wav` |
| `analog_warm` | `S2 Tables/Analog/DM - OSCAR.wav` |
| `digital_fm` | `S2 Tables/Digital/Basic OPL.wav` |
| `flute` | `S2 Tables/Digital/JF Flute.wav` |
| `fm_piano` | `S2 Tables/Digital/FM Piano.wav` |
| `harmonic_smooth` | `S2 Tables/Digital/Harmonic Series Smooth.wav` |
| `pwm` | `Analog/PWM Juno.wav` |

The built-in Noise choices are `Pink`, `White` and `Brown`. The only Sub shape used is `triangle`. `analog_basic` at position 0 is the expected sine and must be verified. The `flute` recipes use positions 139–148 to avoid the nearly silent starting frame. Other table positions are nominal sound-design choices. Verify the timbre at each written position and over every modulated range. Log any material mismatch before generation. The FM alternate uses the same installed sines as its core recipe. The harmonic-table alternate is the only recipe with a generated dependency.

## End of Transmission

*Volume I · Early 1990s · Late-night cable and teletext.*

### I01 Isobars After Midnight

**Pad**. A softly bowed weather-map bed. Two close, slightly offset voices open slowly, then drift together like one tape transport.

**Play.** MIDI [53, 60, 64, 67] at velocity 70 for 6 s. Hold the chord through one slow drift cycle, then leave 2 s for its release.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_warm` · `table_position=76` · `octave=0` · `semitone=0` · `fine=-3` · `volume=0.44` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=pwm` · `table_position=96` · `octave=0` · `semitone=0` · `fine=4` · `volume=0.24` · `pan=8` · `unison=2` · `detune=0.035` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.011` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.43` · `resonance=10` · `drive=7` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.95 | 0 | 1.8 | 0.77 | 1.45 |
| ENV 2 · `env1` | 1.42 | 0 | 2.4 | 0.35 | 0.78 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.29` · `mode=Free` · `beat_sync=false` · `mono=true` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.16, 0.91), (0.34, 0.68), (0.59, 0.12), (0.78, 0.35), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `lfo0` | `oscillator0.fine` | `+5` | `true` | `macro0` | `false` |
| `lfo0` | `oscillator1.fine` | `+5` | `true` | `macro0` | `false` |
| `macro1` | `oscillator3.volume` | `+8` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Tracking | 36 | Steady pitch | Shared slow pitch drift |
| `macro1` | Hiss | 12 | Buried pink noise | Audible filtered hiss |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 22 | `kParamMode=kTapeSat` · `kParamDrive=22` |
| `fx1` | `FXReverb` | 0 | 13 | `kParamType=kVintage` · `kParamSize=20` · `kParamDelay=11` · `kParamWidth=38` |

**Global.** `master_volume=0.32` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** With Tracking at 100 the chord should wander as a unit. Listen for repeated vibrato or detuning strong enough to blur the fourth voice.

### I02 Regional Strings

**Pad**. Soft, muted broadcast strings with a pulse edge that slowly changes shape. Keep the chord distinct enough to voice under a spoken line.

**Play.** MIDI [55, 62, 65, 69] at velocity 66 for 3 s. Try the same chord an octave up and stagger the upper notes by 40 ms.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=pwm` · `table_position=83` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.46` · `pan=0` · `unison=3` · `detune=0.055` · `warp_mode=pwm` · `warp_amount=0.13` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_mini` · `table_position=95` · `octave=1` · `semitone=0` · `fine=-3` · `volume=0.18` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.48` · `resonance=7` · `drive=4` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.39 | 0 | 1.36 | 0.79 | 1.02 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.46` · `mode=Free` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.125, 0.85), (0.25, 1), (0.375, 0.85), (0.5, 0.5), (0.625, 0.15), (0.75, 0), (0.875, 0.15), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.warp_amount` | `+9` | `true` | None | `false` |
| `key_track` | `filter0.cutoff` | `+9` | `false` | None | `false` |
| `macro0` | `filter0.cutoff` | `+16` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Sweep | 22 | Dark reeds | More top on the strings |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 12 | `kParamRate=0.37` · `kParamDepth=5` · `kParamDelay=7` · `kParamFeedback=4` · `kParamFilt=3700` |
| `fx1` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=16` · `kParamDelay=8` · `kParamWidth=33` |

**Global.** `master_volume=0.31` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Compare both registers. The Sweep endpoint should lift the muted string color while leaving consonants room above the patch.

### I03 Page 204

**Keys**. A small electric piano with a hard tine that softens into a dry, almost hollow body. The high harmonic only visits the attack.

**Play.** Play MIDI [52, 59, 62, 66] at velocities 48 and 94 with 300 ms gates. Use an 80–94 BPM lounge comp.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=fm_piano` · `table_position=84` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.57` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=7` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=8` · `drive=2` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.88 | 0.3 | 0.19 |
| ENV 2 · `env1` | 0.002 | 0 | 0.075 | 0 | 0.04 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+18` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+13` | `false` | None | `false` |
| `macro0` | `oscillator1.volume` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Tine | 10 | Decaying attack overtone | More tine carried into the body |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 14 | `kParamMode=kTapeSat` · `kParamDrive=16` |
| `fx1` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=15` · `kParamDelay=7` · `kParamWidth=31` |

**Global.** `master_volume=0.36` · `mono=false` · `poly_count=10` · `portamento_time=0`.

**Verify.** The held body should stay stable when played softly. At Tine 100 check hard octaves for a brittle double hit.

### I04 Local Forecast Mallet

**Pluck**. Dry, wooden-sounding strikes with a brief metallic partial that disappears into the fundamental. The pitches stay centered through fast chord fills.

**Play.** Play MIDI 63–67–70–74 at 92 BPM in straight eighths, with gates of 120 ms. Alternate velocity 52 and 98.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.57` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=26` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.57` · `resonance=5` · `drive=3` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.32 | 0 | 0.09 |
| ENV 2 · `env1` | 0.002 | 0 | 0.043 | 0 | 0.019 |
| ENV 3 · `env2` | 0.003 | 0 | 0.13 | 0 | 0.06 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+24` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+17` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+15` | `false` | None | `false` |
| `macro0` | `filter0.cutoff` | `+22` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Strike | 28 | Soft wood | More upper partials audible |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=13` · `kParamDelay=6` · `kParamWidth=24` |

**Global.** `master_volume=0.39` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The upper partial should read as contact. At Strike 100, hold MIDI 76 and check that the clang still ends before the body.

### I05 Community Bulletin

**Keys / Brass**. A mellow synth-brass swell for short, jazzy chord pushes. A filter attack lets the chord speak after its onset, then settles into a small speaker.

**Play.** At 88 BPM, stab MIDI [55, 58, 62, 65] for 210 ms. Repeat with a 600 ms gate to hear the filter settle.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_mini` · `table_position=104` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.52` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_warm` · `table_position=91` · `octave=1` · `semitone=0` · `fine=-4` · `volume=0.2` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.38` · `resonance=14` · `drive=8` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.027 | 0 | 0.36 | 0.58 | 0.17 |
| ENV 2 · `env1` | 0.085 | 0 | 0.26 | 0.28 | 0.095 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+30` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `+25` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Brass | 22 | Soft round swell | Stronger tape harmonics |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 13 | `kParamMode=kTapeSat` · `kParamDrive=26` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=220` · `kParamGain1=-1.5` · `kParamFreq2=5900` · `kParamGain2=-2.5` |

**Global.** `master_volume=0.33` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The short notes must speak without a click. Play an extended chord at Brass 100 and check that the distortion still feels like warmth.

### I06 Hotel Channel Bass

**Bass**. Centered triangle with a brief pulse attack under the finger. The low note hangs together on TV-sized speakers and in a modern low end.

**Play.** MIDI 36–39–43 at velocity 80, with 200–440 ms gates and no overlap. Check the same pattern beneath I03.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_mini` · `table_position=103` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=triangle` · `octave=0` · `volume=0.56` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.37` · `resonance=8` · `drive=6` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.008 | 0 | 0.38 | 0.75 | 0.105 |
| ENV 2 · `env1` | 0.004 | 0 | 0.071 | 0 | 0.042 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+16` | `false` | `macro0` | `false` |
| `velocity` | `filter0.cutoff` | `+9` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 48 | Triangle alone | Brief upper pulse color |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 23 | `kParamMode=kSoftSat` · `kParamDrive=20` |

**Global.** `master_volume=0.43` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** In mono, Edge should emphasize the attack layer and leave the triangle pitch intact. Check the lowest intended root against a kick.

### I07 Coax Low End

**Bass**. A slightly nasal saw-style bass with softened peaks. Brief cutoff motion gives it enough articulation to carry a two-note loop.

**Play.** MIDI 33–36–38 at 84 BPM with 180 ms gaps between gates. Compare short strikes and one 900 ms sustain.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_warm` · `table_position=116` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.44` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.19` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=moog_lowpass_24` · `cutoff=0.39` · `resonance=17` · `drive=11` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.012 | 0 | 0.26 | 0.67 | 0.11 |
| ENV 2 · `env1` | 0.004 | 0 | 0.14 | 0 | 0.036 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+22` | `false` | None | `false` |
| `macro0` | `filter0.cutoff` | `-15` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Dull | 24 | Firmer low-mid note | Softer edge and rounder attack |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 23 | `kParamMode=kTapeSat` · `kParamDrive=27` |

**Global.** `master_volume=0.4` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The layer below should reinforce the root without making MIDI 33 boomy. At Dull 100 the notes should still be readable on a small speaker.

### I08 Tape-Sag Caption

**Lead**. A rounded mono line enters a little flat and settles into pitch. A quieter octave and a second, much smaller flutter lift the upper trace.

**Play.** Play MIDI 60, 64, 67 and 69 at velocity 78 with gates around 420 ms. Put a 180 ms gap between the first two notes.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_mini` · `table_position=66` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.47` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=3` · `volume=0.18` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.51` · `resonance=11` · `drive=4` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.022 | 0 | 0.28 | 0.71 | 0.18 |
| ENV 2 · `env1` | 0.002 | 0 | 0.09 | 0 | 0.04 |

**LFOs**

- LFO 1 · `lfo0` · `rate=5` · `mode=Free` · `beat_sync=false` · `mono=false` · `rise=0.33` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.125, 0.85), (0.25, 1), (0.375, 0.85), (0.5, 0.5), (0.625, 0.15), (0.75, 0), (0.875, 0.15), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `-4` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `-4` | `false` | None | `false` |
| `lfo0` | `oscillator0.fine` | `+2.5` | `true` | `macro0` | `false` |
| `velocity` | `filter0.cutoff` | `+11` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Flutter | 24 | Only the onset sag | Small flutter on the held lead |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 16 | `kParamMode=kTapeSat` · `kParamDrive=19` |
| `fx1` | `FXReverb` | 0 | 13 | `kParamType=kVintage` · `kParamSize=24` · `kParamDelay=13` · `kParamWidth=43` |

**Global.** `master_volume=0.36` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Every onset should settle in tune. At Flutter 100 the late movement should remain smaller than the deliberate opening sag.

### I09 Before the Station ID

**Chime / Ident**. A compact two-stage ident with an initial clear bell and a lower body that stays on after the overtones die. Play your own notes for the station melody.

**Play.** Play MIDI 66, 71, 68 with onsets at 0, .24 and .56 s, velocity 73/86/68 and gates .18/.20/.44 s.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.47` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=4` · `fine=9` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=45` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.53` · `resonance=11` · `drive=4` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.62 | 0.19 | 0.21 |
| ENV 2 · `env1` | 0.002 | 0 | 0.068 | 0 | 0.03 |
| ENV 3 · `env2` | 0.05 | 0 | 0.28 | 0 | 0.08 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+24` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+20` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `+26` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Room | 28 | Small dry ident | A little more room after the cue |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 12 | `kParamType=kVintage` · `kParamSize=28` · `kParamDelay=16` · `kParamWidth=40` |

**Global.** `master_volume=0.36` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The opposing decays should read clearly on a small mono speaker. Leave enough room for an original three-note contour to be recognizable.

### I10 Cabinet Hum

**Drone / Texture**. A low electrical fundamental and second harmonic underneath a dusty air layer. Designed as a held cue with no chord voicing.

**Play.** Hold MIDI 31 for a roughly 49 Hz fundamental or MIDI 34 for roughly 58 Hz at A4 = 440 Hz, velocity 60. Hold for 8 s and leave 1 s between cues.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.35` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.19` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.018` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.37` · `resonance=5` · `drive=2` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.33 | 0 | 1.6 | 0.88 | 0.62 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.24` · `mode=Free` · `beat_sync=false` · `mono=true` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.16, 0.91), (0.34, 0.68), (0.59, 0.12), (0.78, 0.35), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+3` | `true` | None | `false` |
| `macro0` | `oscillator1.volume` | `+23` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Coil | 20 | Deeper, smoother hum | More audible upper buzz |

**FX.** None.

**Global.** `master_volume=0.32` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check that the hum stays centered and the second harmonic survives on a small speaker. These are musical stand-ins for 50/60 Hz mains cues. Confirm the actual note frequencies if calibration matters.

### I11 Raster Search

**Noise / Transition**. A band-limited opening of pink static with a quick dropout after the strongest burst. This is the gap between channels.

**Play.** Trigger MIDI 60 at velocity 68 for 2.4 s. Try a second take cut off after 460 ms to turn it into a fill.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.34` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.48` · `resonance=19` · `drive=6` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.085 | 0 | 0.62 | 0.49 | 0.21 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.58` · `mode=Retrig` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Restarts the curve on each note. Curve (x, y) with `tension=0.5` on every point. (0, 0.13), (0.16, 0.32), (0.28, 0.88), (0.42, 0.64), (0.53, 0.19), (0.67, 0.69), (0.86, 0.29), (1, 0.13).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `filter0.cutoff` | `+24` | `false` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+29` | `false` | None | `false` |
| `macro0` | `filter0.resonance` | `+18` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Tuning | 20 | Diffuse static | More focused noise peaks |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 15 | `kParamMode=kTapeSat` · `kParamDrive=16` |

**Global.** `master_volume=0.34` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The irregular drop should be audible in the sustained version, and the BP sweep should avoid a loud whistling peak.

### I12 Bars Without Picture

**Poly Keys / Organ**. An almost still organ with clean lower intervals and a slowly wavering higher rank. It ties the foreground melody to a cue that could play indefinitely.

**Play.** At 76 BPM play MIDI [53, 60, 65, 69] for one bar, then [55, 62, 65, 70]. Change only two fingers if playing legato between chords.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.42` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=3` · `volume=0.16` · `pan=-6` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=-2` · `volume=0.075` · `pan=6` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.54` · `resonance=7` · `drive=3` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.037 | 0 | 0.68 | 0.86 | 0.29 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.41` · `mode=Free` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.125, 0.85), (0.25, 1), (0.375, 0.85), (0.5, 0.5), (0.625, 0.15), (0.75, 0), (0.875, 0.15), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator1.fine` | `+4` | `true` | None | `false` |
| `macro0` | `oscillator2.volume` | `+18` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Drawbar | 24 | Soft octaves | More third harmonic |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 11 | `kParamType=kVintage` · `kParamSize=19` · `kParamDelay=10` · `kParamWidth=33` |

**Global.** `master_volume=0.34` · `mono=false` · `poly_count=10` · `portamento_time=0`.

**Verify.** Check sustained seconds for manageable beating and fair mono balance. The upper rank should never sound like a separate hidden chord.

## Memory Card Lobby

*Volume II · Late 1990s · 32-bit menus and atmospheric jungle.*

### II01 Save Slot Weather

**Pad**. A crisp digital chord bed with a short repeating change in decay color. A small downsample blend leaves grain at the fringe while the chord stays legible.

**Play.** MIDI [50, 57, 60, 64] at velocity 69 for 4 s. Repeat the chord an octave up, then compare Grain 0 and 100 over a 164 BPM break.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=66` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.38` · `pan=-7` · `unison=2` · `detune=0.045` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=78` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.23` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.115` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.63` · `resonance=9` · `drive=3` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.23 | 0 | 0.86 | 0.7 | 0.66 |

**LFOs**

- LFO 1 · `lfo0` · `rate=1.4` · `mode=Free` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.3), (0.05, 0.69), (0.15, 0.64), (0.44, 0.45), (0.83, 0.28), (1, 0.3).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator1.table_position` | `+10` | `true` | None | `false` |
| `macro0` | `fx0.wet` | `+21` | `false` | None | `false` |
| `macro1` | `fx2.wet` | `+22` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Grain | 30 | Clean digital edge | Audible downsample fringe |
| `macro1` | Space | 24 | Compact halo | More cold reverb behind the chord |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 2 | `kParamMode=kDownsample` · `kParamDrive=28` |
| `fx1` | `FXChorus` | 0 | 20 | `kParamRate=0.63` · `kParamDepth=5` · `kParamDelay=7` · `kParamFeedback=8` · `kParamFilt=7900` |
| `fx2` | `FXReverb` | 0 | 12 | `kParamType=kHall` · `kParamSize=40` · `kParamDelay=17` · `kParamWidth=76` |

**Global.** `master_volume=0.31` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** At Grain 100, listen for a little more note-dependent grit up high. Lower voices should remain pitched and the moving table should avoid abrupt edges.

### II02 Lobby Without a Player

**Pad / Choir**. A synthetic vowel-like bed with a clear center and an upper layer that arrives slowly. Its breath comes from noise through a fixed bandpass shared by the pitched layers.

**Play.** Hold MIDI [55, 62, 67, 69] at velocity 74 for 5 s. Try MIDI [60, 67, 72, 74] at the same level.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=89` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.42` · `pan=0` · `unison=3` · `detune=0.065` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=flute` · `table_position=139` · `octave=1` · `semitone=0` · `fine=5` · `volume=0` · `pan=11` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.01` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.53` · `resonance=14` · `drive=2` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.67 | 0 | 1.3 | 0.83 | 0.86 |
| ENV 2 · `env1` | 1.12 | 0 | 1.7 | 0.52 | 0.57 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.37` · `mode=Free` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.125, 0.85), (0.25, 1), (0.375, 0.85), (0.5, 0.5), (0.625, 0.15), (0.75, 0), (0.875, 0.15), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+33` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+5` | `true` | None | `false` |
| `macro0` | `oscillator3.volume` | `+12` | `false` | None | `false` |
| `key_track` | `filter0.cutoff` | `+11` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Breath | 24 | Focused vowel | Audible air through the passband |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 20 | `kParamRate=0.71` · `kParamDepth=6` · `kParamDelay=6` · `kParamFeedback=9` · `kParamFilt=8200` |
| `fx1` | `FXReverb` | 0 | 17 | `kParamType=kSpace` · `kParamSize=38` · `kParamDelay=21` · `kParamWidth=78` |

**Global.** `master_volume=0.34` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Both positions should carry enough stable pitch to imply the chord. Check Breath 100 for a hiss ceiling and compare the stereo side in mono.

### II03 Car Select After Rain

**Pad / Strings**. Breezy upper-register strings with a small metallic sweep along the sides. The short release leaves the onset of the next break intact.

**Play.** At 168 BPM, play [57, 64, 69, 71] for one bar, then [55, 62, 67, 69]. Try Dial 0 and 100 at matched level.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=106` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.35` · `pan=0` · `unison=3` · `detune=0.07` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=pwm` · `table_position=108` · `octave=0` · `semitone=0` · `fine=-5` · `volume=0.24` · `pan=-12` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.18` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.24` · `resonance=8` · `drive=1` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.28 | 0 | 0.94 | 0.75 | 0.47 |
| ENV 2 · `env1` | 0.39 | 0 | 1.19 | 0.6 | 0.36 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.table_position` | `+17` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `+24` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Dial | 29 | Faint metallic movement | A more visible flange sweep |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXFlanger` | 0 | 7 | `kParamRate=0.22` · `kParamDepth=36` · `kParamFeedback=21` · `kParamWidth=149` |
| `fx1` | `FXReverb` | 0 | 15 | `kParamType=kHall` · `kParamSize=37` · `kParamDelay=14` · `kParamWidth=69` |

**Global.** `master_volume=0.31` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The flanger should trace the chord without flattening the root in mono. Check how much tail remains at the next snare.

### II04 Memory Card Glass

**Keys**. A bell-tipped electric key with a compact, clean body. A high sine overtone contributes a hard edge for a few frames of the note.

**Play.** Play MIDI 59, 64, 66, 71 at velocities 51/72/101/85 with 220 ms gates, then a sustained dyad [64, 69].

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=fm_piano` · `table_position=120` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.49` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=4` · `fine=-7` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.17` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.7` · `resonance=5` · `drive=1` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.59 | 0.24 | 0.145 |
| ENV 2 · `env1` | 0.002 | 0 | 0.059 | 0 | 0.031 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+26` | `false` | `macro0` | `false` |
| `velocity` | `filter0.cutoff` | `+14` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Glass | 49 | Smooth digital key | Harder bell-tipped accent |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 15 | `kParamRate=0.72` · `kParamDepth=4` · `kParamDelay=6` · `kParamFeedback=7` · `kParamFilt=9200` |
| `fx1` | `FXReverb` | 0 | 10 | `kParamType=kHall` · `kParamSize=29` · `kParamDelay=11` · `kParamWidth=62` |

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=10` · `portamento_time=0`.

**Verify.** At Glass 100, accents should brighten the onset while the high layer decays quickly. Check that repeated notes remain distinct against a break.

### II05 Cursor Step

**UI / Percussion**. One dry navigation click with a tuned body beneath a short, bright ping. It can mark rhythm at sixteenth-note speeds.

**Play.** At 168 BPM repeat MIDI 77 four times in sixteenths, velocity 62/80/91/62 and gates of 40–65 ms. Transpose down an octave for a lower cue.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.44` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.35` · `resonance=5` · `drive=1` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0015 | 0 | 0.081 | 0 | 0.043 |
| ENV 2 · `env1` | 0.001 | 0 | 0.018 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+19` | `false` | None | `false` |
| `env1` | `oscillator3.volume` | `+16` | `false` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+15` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Tick | 52 | Clean ping | More fingertip click |

**FX.** None.

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The repetitions should stay clearly divided and the noise transient should keep its click identity without a pop or excess width.

### II06 Invalid Slot

**UI / Alert**. A rounded initial confirmation tone sours briefly as an adjacent overtone emerges. One keypress provides the gesture, with no pitch sequence encoded.

**Play.** Tap MIDI 69 at velocity 77 with a 310 ms gate. Try 100 ms followed by 420 ms to hear how the later layer responds to release.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.54` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=1` · `fine=0` · `volume=0` · `pan=5` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=60` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=-5` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.64` · `resonance=11` · `drive=2` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.46 | 0.16 | 0.12 |
| ENV 2 · `env1` | 0.082 | 0 | 0.13 | 0 | 0.08 |
| ENV 3 · `env2` | 0.002 | 0 | 0.047 | 0 | 0.027 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+29` | `false` | `macro0` | `false` |
| `env2` | `oscillator2.volume` | `+18` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Warning | 56 | Plain acknowledgment | Delayed dissonant upper tone |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 9 | `kParamType=kHall` · `kParamSize=23` · `kParamDelay=9` · `kParamWidth=51` |

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=4` · `portamento_time=0`.

**Verify.** The dissonant layer should arrive after the opening. At Warning 100 it should still be much quieter than the main tone.

### II07 Rubber Checkpoint

**Pluck / Arp voice**. A tuned synthetic mallet with a descending resonant filter and a momentary downward pitch settle. It will carry a quick arpeggio without filling the whole bar.

**Play.** Program MIDI 60–67–74–70 as sixteenth notes at 164 BPM, gate 65 ms, velocity 80/68/93/74.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.44` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=63` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.28` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.47` · `resonance=18` · `drive=3` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.003 | 0 | 0.23 | 0.05 | 0.08 |
| ENV 2 · `env1` | 0.002 | 0 | 0.09 | 0 | 0.033 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+23` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `+15` | `false` | `macro0` | `false` |
| `key_track` | `filter0.cutoff` | `+10` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Spring | 48 | Resonant mallet | More bend on the upper strike |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 8 | `kParamType=kSpace` · `kParamSize=26` · `kParamDelay=12` · `kParamWidth=57` |

**Global.** `master_volume=0.36` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** At Spring 100 the sweep should read as rubber on each strike. If short gates leave a click, verify ENV 1 timing and the native release.

### II08 Breakwater Sine

**Sub Bass**. A nearly pure centered oscillator with an understated transient shaped by the amp alone. This is the low end that can sit under a fast drum break.

**Play.** At 170 BPM play MIDI 33, 36, 38 with gates of 95, 145 and 185 ms, velocity 78. Try each root against the kick in mono.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.68` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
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
| ENV 1 · `env0` | 0.014 | 0 | 0.26 | 0.86 | 0.073 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `macro0` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Weight | 16 | Lighter output | Fuller sine level |

**FX.** None.

**Global.** `master_volume=0.46` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Verify the Basic Shapes frame is sinusoidal by spectrum. Check Weight 100 against the kick and confirm that short gates stay intelligible.

### II09 Slip Road

**Rolling Bass**. Centered triangle depth plus a soft, moving higher band. It glides on intentional overlaps and keeps the spaces between separately gated notes.

**Play.** At 166 BPM sequence 36–36–39–34. Overlap the second and third notes by 28 ms, then leave the rest detached. Try velocities 72–91.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=52` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.18` · `pan=0` · `unison=1` · `detune=0` · `warp_mode=filter_lpf` · `warp_amount=0.23` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=triangle` · `octave=0` · `volume=0.58` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.48` · `resonance=8` · `drive=5` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.011 | 0 | 0.25 | 0.79 | 0.075 |

**LFOs**

- LFO 1 · `lfo0` · `rate=2` · `mode=Free` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.125, 0.85), (0.25, 1), (0.375, 0.85), (0.5, 0.5), (0.625, 0.15), (0.75, 0), (0.875, 0.15), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.volume` | `+12` | `true` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+13` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Motor | 45 | Steady upper band | Rolling upper-band amplitude |

**FX.** None.

**Global.** `master_volume=0.39` · `mono=true` · `poly_count=1` · `portamento_time=0.073` · `porta_always=false`.

**Verify.** Verify the overlap behavior on the installed instrument. Center the bass, and check that Motor 100 animates mostly the audible midrange.

### II10 Bypass Chord

**Jungle Stab**. A compact, chorused minor-ninth stab with tight note-off. The bright upper layer is trimmed with an amp decay and sits above the break's low end.

**Play.** At 164 BPM, play [53, 60, 63, 67, 68] for 95 ms on the offbeat. To spread the voicing, lift 67 to 79.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=128` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.36` · `pan=0` · `unison=2` · `detune=0.045` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_mini` · `table_position=133` · `octave=0` · `semitone=0` · `fine=-5` · `volume=0.22` · `pan=-10` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.34` · `resonance=8` · `drive=2` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.009 | 0 | 0.26 | 0.17 | 0.089 |
| ENV 2 · `env1` | 0.003 | 0 | 0.105 | 0 | 0.032 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.table_position` | `+14` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+13` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+25` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Tail | 17 | Tight stab with a short halo | More cold room in gaps |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 27 | `kParamRate=0.78` · `kParamDepth=6` · `kParamDelay=6` · `kParamFeedback=8` · `kParamFilt=9000` |
| `fx1` | `FXReverb` | 0 | 7 | `kParamType=kHall` · `kParamSize=42` · `kParamDelay=16` · `kParamWidth=71` |

**Global.** `master_volume=0.3` · `mono=false` · `poly_count=10` · `portamento_time=0`.

**Verify.** Confirm all five held pitches are heard. The next snare should stay defined with Tail at its default. At 100 audition more space between stabs.

### II11 Sector Lid

**Pitched Percussion**. A short metallic hit with separate pitch and noise decays. A touch of downsample emphasizes the brittle rim at high pitches.

**Play.** Use MIDI 64 as a rim accent at 168 BPM. Try velocity 62/100 and transpose it to MIDI 76. Keep gates around 100 ms.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.49` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=113` · `octave=1` · `semitone=5` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.56` · `resonance=20` · `drive=2` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0025 | 0 | 0.18 | 0 | 0.061 |
| ENV 2 · `env1` | 0.001 | 0 | 0.039 | 0 | 0.02 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+22` | `false` | None | `false` |
| `env1` | `oscillator1.volume` | `+23` | `false` | None | `false` |
| `env1` | `oscillator3.volume` | `+21` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `+28` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Raster | 20 | Mostly clean edge | More brittle downsample color |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 5 | `kParamMode=kDownsample` · `kParamDrive=37` |
| `fx1` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=17` · `kParamDelay=8` · `kParamWidth=50` |

**Global.** `master_volume=0.36` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The high-note grain should be brief. Play a low hit next to the kick and make sure the swept body still ends promptly.

### II12 Drive Bay Pending

**Sweep / Ident**. A single held note starts as a stable tone, then adds an upper cue and a cold wash. It suggests an interface state change while leaving the melody to the player.

**Play.** Hold MIDI 55 at velocity 72 for 2.2 s. Add MIDI 67 after the first gate finishes if a second cue is needed.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.5` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=93` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=10` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.49` · `resonance=11` · `drive=3` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.09 | 0 | 0.71 | 0.67 | 0.42 |
| ENV 2 · `env1` | 0.41 | 0 | 0.74 | 0.2 | 0.26 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.52` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. One rise on note-on, then holds the final point. Curve (x, y) with `tension=0.5` on every point. (0, 0), (0.14, 0.06), (0.44, 0.38), (0.75, 0.85), (1, 1).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+33` | `false` | None | `false` |
| `lfo0` | `filter0.cutoff` | `+26` | `false` | None | `false` |
| `env1` | `oscillator3.volume` | `+13` | `false` | None | `false` |
| `macro0` | `fx0.wet` | `+21` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Reflection | 32 | Subdued response | Longer-feeling cold space from more wet signal |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 16 | `kParamType=kSpace` · `kParamSize=54` · `kParamDelay=26` · `kParamWidth=83` |

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** The bright layer should arrive after the dry pitch, and the sweep should build once with no jump back before note-off.

## Atrium Screensaver

*Volume III · Mid-2000s · Liminal mall and Frutiger Aero.*

### III01 Atrium Tines

**Keys**. A glossy tine piano with a centered body and a wide sheen. The chord lands cleanly before its reflection comes back from the room.

**Play.** At 92 BPM play MIDI [53, 60, 64, 67, 69] at velocities 58 and 92 with 430 ms gates. Leave a full beat after the second chord.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=fm_piano` · `table_position=142` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.51` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.16` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=7` · `fine=4` · `volume=0` · `pan=5` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.76` · `resonance=5` · `drive=1` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 1.15 | 0.31 | 0.28 |
| ENV 2 · `env1` | 0.002 | 0 | 0.099 | 0 | 0.052 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator2.volume` | `+23` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+31` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Atrium | 27 | Close tine piano | More late hall around the dry chord |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 30 | `kParamRate=0.38` · `kParamDepth=8` · `kParamDelay=11` · `kParamFeedback=7` · `kParamFilt=12000` |
| `fx1` | `FXReverb` | 0 | 10 | `kParamType=kHall` · `kParamSize=72` · `kParamDelay=88` · `kParamWidth=89` |

**Global.** `master_volume=0.32` · `mono=false` · `poly_count=12` · `portamento_time=0`.

**Verify.** Hear the dry strike before the hall. On a dense chord at Atrium 100 check that the bright tail stays comfortably behind the direct note.

### III02 Directory Vibraphone

**Keys / Mallet**. A clear vibraphone-like struck tone where upper partials die sooner than the body. A slow amplitude motion suggests a motor after the attack.

**Play.** Play MIDI [60, 64, 67, 71] at velocity 72 and let the chord ring for 2 s. Test one melody note against the full chord.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.54` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=3` · `semitone=3` · `fine=14` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.8` · `resonance=4` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 1.68 | 0.12 | 0.27 |
| ENV 2 · `env1` | 0.002 | 0 | 0.34 | 0 | 0.09 |
| ENV 3 · `env2` | 0.002 | 0 | 0.064 | 0 | 0.035 |

**LFOs**

- LFO 1 · `lfo0` · `rate=4.2` · `mode=Free` · `beat_sync=false` · `mono=true` · `rise=0.26` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.125, 0.85), (0.25, 1), (0.375, 0.85), (0.5, 0.5), (0.625, 0.15), (0.75, 0), (0.875, 0.15), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+22` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+15` | `false` | None | `false` |
| `lfo0` | `oscillator0.volume` | `+13` | `true` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Motor | 35 | Steady resonant body | More pronounced tremolo |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 11 | `kParamRate=0.32` · `kParamDepth=4` · `kParamDelay=8` · `kParamFeedback=4` · `kParamFilt=10400` |
| `fx1` | `FXReverb` | 0 | 16 | `kParamType=kHall` · `kParamSize=64` · `kParamDelay=56` · `kParamWidth=83` |

**Global.** `master_volume=0.34` · `mono=false` · `poly_count=10` · `portamento_time=0`.

**Verify.** Motor max should become audible after the strike. Check that the entire chord still has an intelligible center in mono with the chorus active.

### III03 Sun Through the Directory

**Lead / Flute**. A soft synthetic flute enters on a high sliver of air, then develops a clean, slightly resonant note. Play it sparsely over lounge chords.

**Play.** MIDI 69–74–76, gates .50/.32/.78 s, velocity 62/76/69. Hold the last note through the vibrato rise.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=flute` · `table_position=141` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.48` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.15` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.59` · `resonance=13` · `drive=1` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.071 | 0 | 0.42 | 0.73 | 0.22 |
| ENV 2 · `env1` | 0.018 | 0 | 0.092 | 0 | 0.053 |

**LFOs**

- LFO 1 · `lfo0` · `rate=5` · `mode=Free` · `beat_sync=false` · `mono=false` · `rise=0.4` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.125, 0.85), (0.25, 1), (0.375, 0.85), (0.5, 0.5), (0.625, 0.15), (0.75, 0), (0.875, 0.15), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator3.volume` | `+19` | `false` | `macro0` | `false` |
| `lfo0` | `oscillator0.fine` | `+5` | `true` | None | `false` |
| `key_track` | `filter0.cutoff` | `+15` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Air | 35 | Clean flute onset | More filtered breath on the attack |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 15 | `kParamType=kHall` · `kParamSize=61` · `kParamDelay=61` · `kParamWidth=80` |

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Check the flute frame with OSC A isolated during verification. The high notes should stay open and the note onset should carry some breath at Air 100.

### III04 Waterline Contact

**Pluck / Droplet**. Two differently swept sines make a quick liquid contact and leave a clean pitched bead behind. The effect draws on a bubble's short resonance.

**Play.** Play MIDI 69, 76, 71, 74 in eighths at 104 BPM, velocity 73. Compare 50 and 160 ms gates with Ripple at 0 and 100.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.57` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=22` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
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
| ENV 1 · `env0` | 0.003 | 0 | 0.24 | 0.04 | 0.12 |
| ENV 2 · `env1` | 0.0015 | 0 | 0.073 | 0 | 0.031 |
| ENV 3 · `env2` | 0.004 | 0 | 0.091 | 0 | 0.036 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+21` | `false` | None | `false` |
| `env1` | `oscillator1.pitch` | `-13` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+23` | `false` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+11` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Ripple | 46 | One round droplet | A brighter counter-sweep that decays quickly |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 12 | `kParamType=kHall` · `kParamSize=48` · `kParamDelay=46` · `kParamWidth=78` |

**Global.** `master_volume=0.38` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The pitch should settle before the note reads as a separate tone. Check for a papery knock or an upper oscillator that overhangs the fundamental.

### III05 Glass Beads in Sequence

**Pluck / Arp voice**. A little glass transient over a thin clean body, designed to leave space between notes as each reflection arrives. The pattern lives in the played MIDI.

**Play.** At 112 BPM sequence MIDI 64–71–76–78 in sixteenths and gates of 62 ms. Accent only the last note.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=104` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.41` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=1` · `fine=-13` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.19` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.26` · `resonance=8` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.24 | 0.075 | 0.125 |
| ENV 2 · `env1` | 0.0018 | 0 | 0.049 | 0 | 0.025 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+20` | `false` | None | `false` |
| `macro0` | `oscillator0.table_position` | `+18` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+15` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Bevel | 28 | Soft glass body | More upper harmonics in the bead |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 17 | `kParamType=kSpace` · `kParamSize=57` · `kParamDelay=72` · `kParamWidth=87` |

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=10` · `portamento_time=0`.

**Verify.** The pitched middle should remain legible as Bevel opens. Listen for the late space to connect successive notes without making two dry attacks.

### III06 Airlock Bubbles

**Pluck / Resonant FX**. A softly opening bandpass makes a vowel-like bubble over a short pitched signal. The cavity impression comes from resonance sweeping across harmonics.

**Play.** MIDI 57–62–69 with 110–160 ms gates at velocity 72. Compare the order of the tone and vowel on each note.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=98` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.47` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.012` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.43` · `resonance=24` · `drive=3` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.012 | 0 | 0.35 | 0.13 | 0.16 |
| ENV 2 · `env1` | 0.026 | 0 | 0.16 | 0 | 0.059 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+28` | `false` | None | `false` |
| `env1` | `oscillator1.volume` | `+19` | `false` | None | `false` |
| `macro0` | `filter0.resonance` | `+21` | `false` | None | `false` |
| `key_track` | `filter0.cutoff` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Cavity | 24 | Soft resonant pluck | More distinct vowel center |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 14 | `kParamType=kSpace` · `kParamSize=44` · `kParamDelay=40` · `kParamWidth=71` |

**Global.** `master_volume=0.33` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** Listen across MIDI 55–77 at Cavity 100. Reject stinging resonant peaks and any note that loses its pitch completely.

### III07 Skybridge Horizon

**Pad**. A wide, slow PWM chord with a clear middle and a smooth higher layer that opens later. Designed for spread voicings with a visible top note.

**Play.** Hold MIDI [55, 62, 66, 69, 71] for 5 s at velocity 70. Omit 55 when pairing it with a sub patch.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=pwm` · `table_position=98` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.39` · `pan=0` · `unison=3` · `detune=0.062` · `warp_mode=pwm` · `warp_amount=0.17` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=116` · `octave=1` · `semitone=0` · `fine=4` · `volume=0` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.22` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.22` · `resonance=5` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.83 | 0 | 1.7 | 0.78 | 1.52 |
| ENV 2 · `env1` | 1.6 | 0 | 2.0 | 0.55 | 0.91 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.31` · `mode=Free` · `beat_sync=false` · `mono=false` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.125, 0.85), (0.25, 1), (0.375, 0.85), (0.5, 0.5), (0.625, 0.15), (0.75, 0), (0.875, 0.15), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+34` | `false` | None | `false` |
| `lfo0` | `oscillator0.warp_amount` | `+11` | `true` | None | `false` |
| `macro0` | `oscillator1.volume` | `+17` | `false` | None | `false` |
| `macro1` | `fx1.wet` | `+26` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Skylight | 22 | Quiet upper bloom | Brighter held upper band |
| `macro1` | Atrium | 26 | Lighter space around the pad | More late hall |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 27 | `kParamRate=0.29` · `kParamDepth=10` · `kParamDelay=11` · `kParamFeedback=7` · `kParamFilt=12500` |
| `fx1` | `FXReverb` | 0 | 14 | `kParamType=kHall` · `kParamSize=77` · `kParamDelay=99` · `kParamWidth=93` |

**Global.** `master_volume=0.29` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The fifth and upper extensions should survive mono. At Skylight 100 check the late bloom against a vocal or high melodic line.

### III08 Aquarium Screensaver

**Pad / Air Bed**. An upper wash with recorded-air-like movement from filtered noise, a soft flute color and tonal anchor. The sources change balance while the environment feels still.

**Play.** Hold MIDI [60, 67, 74] spread over 4–7 s. Let the note fully release, then try a single MIDI 69 at Halo 100.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=flute` · `table_position=148` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.41` · `pan=0` · `unison=2` · `detune=0.053` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=132` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.24` · `pan=-9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.14` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.018` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.3` · `resonance=6` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 1.25 | 0 | 2.0 | 0.83 | 1.73 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.24` · `mode=Free` · `beat_sync=false` · `mono=true` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.16, 0.91), (0.34, 0.68), (0.59, 0.12), (0.78, 0.35), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator1.volume` | `+8` | `true` | None | `false` |
| `lfo0` | `oscillator3.volume` | `+3` | `true` | None | `false` |
| `macro0` | `fx1.wet` | `+27` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Halo | 28 | Focused tone with air | More reverb around the steady center |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 19 | `kParamRate=0.24` · `kParamDepth=7` · `kParamDelay=10` · `kParamFeedback=5` · `kParamFilt=10800` |
| `fx1` | `FXReverb` | 0 | 18 | `kParamType=kAbyss` · `kParamSize=68` · `kParamDelay=94` · `kParamWidth=90` |

**Global.** `master_volume=0.3` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** Check the Pink layer across three held notes for noise buildup. Listen for a gradual shift in color on the sustained note.

### III09 Welcome Screen at Noon

**Startup Chime**. A soft attack followed by one brief upper light and a much later room arrival. Play an original phrase of two or three notes.

**Play.** Play MIDI 64, 69, 71 with starts 0, .31, .68 s, velocities 69/79/63, gates .27/.23/.65 s.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.51` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=-6` · `volume=0` · `pan=7` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=harmonic_smooth` · `table_position=101` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=-7` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.82` · `resonance=5` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.017 | 0 | 0.68 | 0.2 | 0.4 |
| ENV 2 · `env1` | 0.034 | 0 | 0.18 | 0 | 0.095 |
| ENV 3 · `env2` | 0.23 | 0 | 0.37 | 0 | 0.16 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+27` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+28` | `false` | `macro0` | `false` |
| `macro1` | `fx0.wet` | `+32` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Glow | 43 | Soft bell opening | More delayed upper body |
| `macro1` | Lobby | 32 | Closer cue | Bigger late reflection |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 16 | `kParamType=kHall` · `kParamSize=70` · `kParamDelay=109` · `kParamWidth=91` |

**Global.** `master_volume=0.33` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Make sure the reverb follows the played note and avoids a loud beat between high partials. Compare in mono to the two earlier era idents.

### III10 Air Handler over Tiles

**Drone / Room Tone**. Filtered brown airflow and a faint pair of electrical-like harmonics share a steady room. Its job is to make a long pause feel occupied.

**Play.** Hold MIDI 41 at velocity 60 for 12 s. Bring Airflow to 65 and cut the note before the next chord.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.25` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=2` · `volume=0.092` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Brown` · `volume=0.04` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.44` · `resonance=7` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 1.28 | 0 | 2.4 | 0.88 | 1.55 |

**LFOs**

- LFO 1 · `lfo0` · `rate=0.17` · `mode=Free` · `beat_sync=false` · `mono=true` · `rise=0` · `delay=0` · `smooth=0`. Runs continuously. Curve (x, y) with `tension=0.5` on every point. (0, 0.5), (0.14, 0.6), (0.29, 0.54), (0.5, 0.83), (0.67, 0.33), (0.82, 0.41), (1, 0.5).

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator3.volume` | `+7` | `true` | None | `false` |
| `macro0` | `oscillator3.volume` | `+21` | `false` | None | `false` |
| `macro1` | `fx0.wet` | `+26` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Airflow | 33 | Faint air | More filtered airflow |
| `macro1` | Distance | 26 | More motor at the front | More reverberant surroundings |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 16 | `kParamType=kHall` · `kParamSize=57` · `kParamDelay=99` · `kParamWidth=76` |

**Global.** `master_volume=0.3` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check that the noise stays subordinate and the second harmonic reads softly on a small speaker. Keep this to one note when a bass instrument is playing.

### III11 Carpark Announcement

**FX / Intercom Key**. A small, bandpassed pitched impulse with a speaker-like edge. A long delay before the hall onset makes it sound as though the cue is around a corner.

**Play.** Play MIDI 57 and 64 separately with 120 ms gates and velocity 65. Leave 2 s after the second strike. On a third note hold for 450 ms.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=digital_fm` · `table_position=87` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.43` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.16` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=White` · `volume=0` · `pan=0` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_24` · `cutoff=0.56` · `resonance=17` · `drive=8` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.24 | 0.16 | 0.12 |
| ENV 2 · `env1` | 0.002 | 0 | 0.047 | 0 | 0.029 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator3.volume` | `+13` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+35` | `false` | None | `false` |
| `key_track` | `filter0.cutoff` | `+9` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Return | 34 | Dry speaker band with distant tail | More reflected hall |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 15 | `kParamMode=kSoftClip` · `kParamDrive=18` |
| `fx1` | `FXReverb` | 0 | 19 | `kParamType=kHall` · `kParamSize=74` · `kParamDelay=147` · `kParamWidth=89` |

**Global.** `master_volume=0.35` · `mono=false` · `poly_count=6` · `portamento_time=0`.

**Verify.** Play Return 0 and 100 through a small mono speaker. The effect should evoke a distant PA with abstract tones and no intelligible voice source.

### III12 Concourse Underlight

**Bass**. A clean warm bass with a clear fundamental and a quick second harmonic under the attack. It gives glossy pop or slow lounge parts their own low end.

**Play.** MIDI 36–41–43 at 106 BPM with 190–350 ms gates, velocity 62–94. Put an III01 chord on the offbeat above it.

**Compatibility.** Tier 1, schema-targeted. Factory assets and native controls in the oscillator and FX tables.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.63` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=0` · `fine=-4` · `volume=0.075` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.59` · `resonance=6` · `drive=0` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.014 | 0 | 0.39 | 0.7 | 0.11 |
| ENV 2 · `env1` | 0.007 | 0 | 0.14 | 0 | 0.055 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+27` | `false` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Definition | 43 | Smooth body | More second harmonic on note-on |

**FX.** None.

**Global.** `master_volume=0.42` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The upper layer should help identify the note without doubling the attack audibly. Check roundness against II08 at matched level and in mono.

## Conditional alternates

Build these as separate presets after the corresponding Tier 1 recipes pass.

### I03B Page 204 Two-Operator FM

**Keys**. A two-operator electric piano with a 2:1 modulator-to-carrier frequency ratio. A short modulation envelope supplies a harder attack that relaxes toward a sine body.

**Play.** Play MIDI [52, 59, 62, 66] at velocities 48 and 94 with 300 ms gates. Test a single MIDI 64 at Tine 0 and 100.

**Compatibility.** Tier 2 conditional, schema-targeted. Osc A carries Osc B in its primary FM warp. B is enabled with zero audible output as the intended modulator. Verify that specific behavior before release. The factory-only core recipe is I03.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.53` · `pan=0` · `unison=1` · `detune=0` · `warp_mode=fm` · `warp_amount=0.06` · `filter_routing=filter` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=8` · `drive=2` · `stereo=50` · `wet=100` · `output_routing=parallel` |
| 1 | `enabled=false` |

Enabled sources → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.91 | 0.28 | 0.19 |
| ENV 2 · `env1` | 0.0025 | 0 | 0.127 | 0 | 0.047 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.warp_amount` | `+30` | `false` | None | `false` |
| `velocity` | `oscillator0.warp_amount` | `+12` | `false` | None | `false` |
| `macro0` | `oscillator0.warp_amount` | `+17` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Tine | 20 | Quieter sidebands | Brighter FM attack and sustain |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 14 | `kParamMode=kTapeSat` · `kParamDrive=16` |
| `fx1` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=15` · `kParamDelay=7` · `kParamWidth=31` |

**Global.** `master_volume=0.36` · `mono=false` · `poly_count=10` · `portamento_time=0`.

**Verify.** Read back Osc A primary warp as kFM_OSC and verify it draws from enabled Osc B. With B at zero output, confirm sidebands appear at higher A Warp and go away when B is disabled in a verification copy. Check that B adds no independent tone and that stable pitch remains at soft velocities. Use I03 if any part of the mapping or muted-modulator behavior fails.

### III04B Waterline Contact Harmonic Table

**Pluck / Droplet**. A generated three-frame table moves from a bright ring to an almost pure sine. This changes the color of the cavity as the pitch falls.

**Play.** Use the same MIDI as III04. Compare 55 ms and 160 ms gates at Ripple 0 and 100, then reopen the preset on a second Serum installation with the generated table in place.

**Compatibility.** Tier 2 conditional, schema-targeted. The oscillator uses stock `custom_harmonics` with three amplitude frames. The generated wavetable must travel with the preset. III04 is the factory-only core recipe.

**Oscillators**

| Slot | Engine or source | Settings |
| --- | --- | --- |
| 0 · A | WT | `enabled=true` · `table_position=223` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.55` · `pan=0` · `unison=1` · `detune=0` · `custom_harmonics=[[1, 0.13, 0.38, 0.03, 0.16, 0.02, 0.06], [1, 0.08, 0.16, 0.02, 0.045], [1, 0.026, 0.026]]` · `filter_routing=master` |
| 1 · B | WT | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=22` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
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
| ENV 1 · `env0` | 0.003 | 0 | 0.25 | 0.05 | 0.12 |
| ENV 2 · `env1` | 0.0017 | 0 | 0.076 | 0 | 0.034 |
| ENV 3 · `env2` | 0.004 | 0 | 0.09 | 0 | 0.036 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.pitch` | `+20` | `false` | None | `false` |
| `env1` | `oscillator0.table_position` | `-74` | `false` | None | `false` |
| `env2` | `oscillator1.volume` | `+18` | `false` | `macro0` | `false` |
| `velocity` | `oscillator0.volume` | `+11` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Ripple | 42 | Single tuned droplet | A little counter-sweep on the droplet edge |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXReverb` | 0 | 12 | `kParamType=kHall` · `kParamSize=49` · `kParamDelay=48` · `kParamWidth=78` |

**Global.** `master_volume=0.38` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Read back the generated table path and frame count. Solo A and confirm that the attack visits the first bright frame and the settled state is near the final clean frame. Verify this together with the pitch sweep and with the table installed on the target system. Use III04 for the factory-only version.

## Release audition

| Check | How to run it | What should happen |
| --- | --- | --- |
| Asset and load | Open pilot files in Serum after stock generation and inspection. Repeat on a clean installation for III04B with the generated table installed. | Correct tables and shapes load, with no unexplained default table substitution. The audible frames and their scans match the test in each recipe. |
| Level and polyphony | Try velocities 45, 80 and 110. Play each patch at its written audition register, then hit repeated bass notes, dense five-note chords on the polys, and a chord with its previous tail still ringing. Listen again at matched output level. | Usable level without clipping. Accents remain proportional. Voice stealing, if it occurs above the design voice count, avoids surprising cuts during the intended playing pattern. |
| Routing and motion | Use a verification copy to compare dry with wet, or temporarily compare a hero layer in isolation. Check LFO free, retrig and one-shot behavior where used. On II09 compare detached and overlapped notes. | Sources reach the listed filter and rack. II09 glides on the written overlap. The core arpeggio voices have one pluck per played note. |
| Macro range | Test 0, written default and 100 for each macro. Then test both controls at maximum on I01, II01, III07, III09 and III10. | The named function is audible across the range. No resonant spike, buried dry note, extreme drift or unintended clipping. |
| Spectrum and aliasing | Compare I01, II01 and III07 with the same voicing. Sweep MIDI 48–84 on II01 and II11 with low and high FX mix. Compare II08 against the kick with a spectrum check and in mono. | The eras can be identified from the notes and tails at matched level. Grain varies with register and stays subordinate at default. The sine bass keeps a stable center. |
| Reflection and mono | Compare I09, II12 and III09 as short cues in stereo, mono and on a small speaker. On III01, III09 and III11 isolate the onset and the delayed hall return. | The direct cues survive folding to mono. Volume III's late reflection is audible as depth. Volume I's close room and Volume II's crisp space occupy less of the phrase. |
| Removal from a mix | Use each texture with its recommended layering partner, then mute it. Try the cross-volume arrangement at its intended BPM. | Textures give the scene an audible floor and leave notes, drums and voice intelligible. The sub stays defined and the long hall has room to decay. |

## Research and listening references

The three volumes use period sources for the settings, synthesis and production sources for the methods, and later music for ways to play the bank. The reference material informs original patches, timbres and audition MIDI. The factory bank has no borrowed recording dependencies.

### I · Cable, teletext and tape

- **The broadcast and the viewer's receiver.** An archived BBC One startup from January 1991 documents a test signal and tone giving way to music during Pages from Ceefax. The sequence gives the volume its contrast between an almost stationary signal and a little instrumental cue. A 1992 BBC Two closedown documents a partial teletext signal appearing as transmission winds down. Early WeatherSTAR 4000 display sequences supply the US cable-weather counterpart, with separate screens for conditions, radar and forecasts. This led to the simple intervals of I12, the band-limited change in I11, and the short ident I09. [Rewind, BBC One startup](https://rewind.thetvroom.com/33045/channel-presentation/bbc-one-start-up-13th-january-1991/) · [Rewind, BBC Two closedown](https://rewind.thetvroom.com/48554/channel-presentation/bbc-two-closedown-including-programme-promotion-for-new-drama-on-bbc-two-3rd-january-1992/) · [TWC Classics, WeatherSTAR 4000 screen sequences](https://twcclassics.com/information/weatherstar-4000-flavors.html)
- **Separate the tape faults.** Arturia's manual describes wow and flutter as slower and faster pitch variations from mechanical playback. The slow, irregular-shaped free LFO on I01 moves both carriers in the same direction. I08 uses a deliberate note-on sag with a small faster movement that rises later. Light Tape Sat and the voice LP/BP do their own jobs, with different amounts of hiss and narrow reverb from patch to patch. The recipes use stylized playback cues with no exact broadcast passband or tape calibration. [Arturia, Tape MELLO-FI manual, §6.2.1](https://dl.arturia.net/products/tape-mello-fi/manual/tape-mello-fi_Manual_1_0_0_EN.pdf)
- **Use FM-era harmonic envelopes.** Chowning's FM work describes changing spectral components through variation of the modulation index. I03 uses a decaying high partial over a factory FM-colored body, I04 staggers two separately enveloped sine partials, and I03B applies a dedicated envelope to the modulation depth of a conditional cross-oscillator pair. Each approach puts its brightest spectrum at the front of the note. [John Chowning, AES paper on FM synthesis](https://aes.org/publications/elibrary/elibrary-page/?id=1954)

### II · 32-bit interfaces and breakbeat harmony

- **Start from the actual hardware constraints.** Sony's Net Yaroze documentation describes a 24-voice SPU with a 512 KB buffer, compressed waveform storage, 44.1 kHz regeneration and digital reverb. The original console manual shows the two-option Memory Card and CD Player menu. Those facts suggest short assets, economical tails and clear cues. Use the explicit downsample insert for a small amount of aesthetic grain on II01 and II11. The model leaves the codec and resampler unspecified. Aliasing from sample-rate reduction depends on the input spectrum, so test the grain across pitches. [Sony, Net Yaroze Start-Up Guide](https://www.psxdev.net/downloads/Net%20Yaroze%20Official%20-%20Startup%20Guide.pdf) · [Sony PlayStation SCPH-9001 manual, archived copy](https://db.hfsplay.fr/files/2020/06/20/playstation_scph-9001_english_JIFwvpo.pdf) · [Sound On Sound, aliasing and oversampling](https://www.soundonsound.com/techniques/when-should-you-use-oversampling)
- **Treat the interface like a small composition.** In Sony's interview, Takafumi Fujisawa explains how the startup evolves in stages, how small ROM space mattered, and why he wanted it to translate across TVs. II05 is the quick repeatable action, II06 introduces harmonic tension after the first hit, and II12 is a deliberate long state change. Bandai Namco's reissue of the 1998 game *R4: Ridge Racer Type 4* soundtrack provides a separate musical reference for the racing-lobby setting of II03, where the entire held chord can support a screen. [Fujisawa interview, PlayStation Blog](https://blog.playstation.com/2019/12/05/how-takafumi-fujisawa-created-the-original-playstations-startup-sound/) · [Bandai Namco, R4 soundtrack](https://gamemusic.bn-ent.net/en/release/1266/) · [Bandai Namco, Hiroshi Okubo profile](https://www.bandainamco.co.jp/cgi-bin/releases/index.cgi/en/press/9857?entry_id=6882#page=3)
- **Keep the jungle layers independent.** LTJ Bukem describes a breakbeat-oriented sound around 160 BPM with varied musical influences in a 1996 interview. DJ Mag's account of *Logical Progression* traces the fusion of jazz, ambience and drum & bass. A compact chord stab, a stable mono sine and an evolving upper pad let those functions move separately in a busy break. Fabio's 2000 *Liquid Funk* compilation marks a useful later reference for smooth rolling bass and chord vocabulary. [Bukem's 1996 interview, Lollipop](https://lollipopmagazine.com/1996/10/ltj-bukem-logical-progression-interview/) · [DJ Mag on Logical Progression](https://djmag.com/features/how-ltj-bukems-logical-progression-expressed-his-unique-vision-drum-bass) · [AllMusic, Fabio Presents Liquid Funk](https://www.allmusic.com/album/fabio-presents-liquid-funk-mw0001899364)

### III · Glass, water and indoor distance

- **Translate visual glass into sound.** CARI describes Frutiger Aero through glossy interfaces, transparent surfaces and idealized nature imagery. Microsoft's Aero-era Desktop Window Manager documentation describes the actual translucent blur effect. III07 holds a centered chord beneath slow upper motion, and III09 uses a soft attack, a briefly brighter layer and a much later hall arrival. These are musical readings of the visual treatment. Frutiger Aero is a retrospective design label. [CARI, Frutiger Aero](https://cari.institute/aesthetics/frutiger-aero) · [Microsoft Learn, DWM blur](https://learn.microsoft.com/en-us/windows/win32/dwm/blur-ovw)
- **Give the mall music a foreground and a distance.** Contemporary reporting on the Weather Channel's 2007 smooth-jazz compilation and the official 2004 *When It Falls* release make distinct reference points for broadcast accompaniment and downtempo listening. III01 and III02 retain the clarity of played keys. III10 supplies the empty interior, and III11 gives an abstract PA cue a narrow source and a late hall return. Reverb predelay sets the interval between the direct sound and the reverb response. The recipe controls the scale of the tail with a separate Size value. [Los Angeles Times on the Weather Channel and smooth jazz](https://www.latimes.com/archives/la-xpm-2007-dec-15-et-weather15-story.html) · [Zero 7, When It Falls](https://zero7.bandcamp.com/album/when-it-falls) · [Sound On Sound, reverb controls](https://www.soundonsound.com/techniques/reverb-what-do-all-those-knobs-do)
- **Start from the water resonance.** Phillips, Agarwal and Jordan identify oscillation of entrapped air as the driver of a droplet's characteristic sound. III04 uses short, differently swept sines and a quicker upper decay. III04B adds an evolving short harmonic series to the attack. The pitch envelopes make these musically tunable interpretations. III06 uses a bandpass sweep to create a related vowel impression. [Phillips et al., Scientific Reports](https://pubmed.ncbi.nlm.nih.gov/29934501/)

### Later production uses and the Serum toolchain

- **Use the nostalgia as an arrangement technique.** Greene's research places vaporwave's early releases in 2010–11. The 2015 *Birth of a New Day* and Clams Casino's 2011 *Instrumental Mixtape* are later production references for an enveloping scene and hazy space around a prominent rhythm or voice. These later styles inform the cross-volume play tests. [Tanner Greene, Vaporwave Is Dead](https://libraetd.lib.virginia.edu/downloads/41687j836?filename=1_Greene_Tanner_2022_PHD.pdf) · [2814, Birth of a New Day](https://2814.bandcamp.com/album/birth-of-a-new-day) · [Pitchfork, Instrumental Mixtape](https://pitchfork.com/reviews/albums/15292-instrumental-mixtape/)
- **Use the native tool where the mapping is documented.** Xfer describes the available engines and oscillator routing. The stock generator's interface and implementation set the recipes' bounds. Upstream specifically shows that A's `fm` warp depends on B being enabled and that generated wavetable assets carry their own file metadata. I03B therefore checks the muted B behavior and III04B checks the generated path and frame transitions. [Xfer Serum 2 manual](https://xferrecords.com/web-manual/serum-2/welcome) · [Xfer oscillator routing](https://xferrecords.com/web-manual/serum-2/routing-an-oscillator-or-filter) · [Pinned PresetSpec](https://github.com/Celian-mrc/serum-mcp/blob/eada85a87f529e39f0c735d403c1067e00bbcc6c/src/serum_mcp/generation/spec.py) · [Upstream parameter and implementation notes](https://github.com/Celian-mrc/serum-mcp/blob/main/docs/PARAMETER_SCHEMA.md)
