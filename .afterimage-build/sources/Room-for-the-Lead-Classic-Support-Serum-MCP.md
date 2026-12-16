# Room for the Lead

## 32 classic support sounds for Serum 2 and serum-mcp

**8 pads and sustained layers · 7 keys and stabs · 6 leads and doubles · 6 plucks and rhythmic layers · 5 basses.** Each patch has a clear mix job, exact synthesis and finishing settings, a short MIDI audition and checks for the details that can change in a full arrangement. This is the melodic companion to the character bank and the twelve drum kits.

The attached *GOATED RECIPES* has 80 patches across hooks, plucks, keys, bass, rhythm, pads and resampling. It already covers unusual playing responses and sounds that move through several distinct timbres. For example, **Late Cry** uses a flute and analog layer with overlap glide and delayed vibrato, **Glass With Fingerprints** adds a dry pulse edge to FM-style keys, and **Afterimage Choir** brings a high fifth in over the chord. This bank deliberately fills other jobs. **Slow-Bloom Sine** gives you a centered sine double and a different glide behavior. **Tine After Hours** puts a mild tremolo under an ordinary chord sound. **Three Drawbars** gives you a steady organ. The quiet pads, dry stabs, low bass and band-limited mid-bass give the existing sounds somewhere to sit.

**Verification.** All 32 recipes passed structural and parameter checks against the supplied *Serum Sound Design Standard*, serum-mcp 0.1.0 snapshot `eada85a87f529e39f0c735d403c1067e00bbcc6c`. There are **31 Tier 1 recipes and one conditional factory-piano recipe**. Native generation, load and audio audition have yet to be verified. The supporting sounds use installed factory assets and in-patch processing.

**[Patch index](#patch-index) · [Bladee listening map](#bladee-listening-map) · [Six starter stacks](#six-starter-stacks)**

## Patch index

[Pads and sustained layers](#pads-and-sustained-layers) · [Keys, organs and stabs](#keys-organs-and-stabs) · [Leads, doubles and answers](#leads-doubles-and-answers) · [Plucks and rhythmic layers](#plucks-and-rhythmic-layers) · [Bass support](#bass-support)

| Recipe | Mix job |
| --- | --- |
| [P01 Low-Glow Strings](#p01-low-glow-strings) | Dark bowed chord bed |
| [P02 Window Juno](#p02-window-juno) | Classic PWM and chorus width |
| [P03 Glass Rail](#p03-glass-rail) | Hollow digital chord support |
| [P04 Sidewall Saw](#p04-sidewall-saw) | Wide saw chord with dry center |
| [P05 Vowel Cloth](#p05-vowel-cloth) | Quiet vowel-like sustain |
| [P06 Undercoat Brass](#p06-undercoat-brass) | Envelope-shaped brass support |
| [P07 Quiet Octave](#p07-quiet-octave) | Upper sine and filtered air |
| [P08 Velvet Curtains](#p08-velvet-curtains) | Close muted chord voicing |

| Recipe | Mix job |
| --- | --- |
| [K01 Felt Ledger](#k01-felt-ledger) | Soft hammer and muted key |
| [K02 Tine After Hours](#k02-tine-after-hours) | Rounded electric tines and quiet tremolo |
| [K03 Streetlight Reed](#k03-streetlight-reed) | Reed bite on accents |
| [K04 Three Drawbars](#k04-three-drawbars) | Stable three-partial organ chords |
| [K05 Garage Keybed](#k05-garage-keybed) | Short shuffled organ stabs |
| [K06 Painted Strings](#k06-painted-strings) | Quick analog string chord accent |
| [K07 Small-Room Grand](#k07-small-room-grand) | Close factory grand, conditional |

| Recipe | Mix job |
| --- | --- |
| [L01 Slow-Bloom Sine](#l01-slow-bloom-sine) | Soft glide, delayed vibrato and microshifts |
| [L02 Fifth in the Hall](#l02-fifth-in-the-hall) | Single-note fifth and octave replies |
| [L03 Wire Outline](#l03-wire-outline) | Narrow dry square answer |
| [L04 Amp Trace](#l04-amp-trace) | Audible low-level saw double |
| [L05 Breath Line](#l05-breath-line) | Soft flute and short breath |
| [L06 Second Register](#l06-second-register) | Upper octave from the same MIDI |

| Recipe | Mix job |
| --- | --- |
| [Q01 Soft Clock](#q01-soft-clock) | Quiet sine subdivisions |
| [Q02 Radio Arp](#q02-radio-arp) | Short filtered saw movement |
| [Q03 Palm Harmonics](#q03-palm-harmonics) | Muted string chord support |
| [Q04 Wooden Notes](#q04-wooden-notes) | Short tuned wood mallet |
| [Q05 Small Chime](#q05-small-chime) | Small high bell accents |
| [Q06 Offbeat Pulse](#q06-offbeat-pulse) | Hollow short offbeat keys |

| Recipe | Mix job |
| --- | --- |
| [B01 Clean Floor](#b01-clean-floor) | Sine bottom for 808-free sections |
| [B02 Round Triangle](#b02-round-triangle) | Short warm triangle bass |
| [B03 Phone Shadow](#b03-phone-shadow) | Band-limited 808 translation layer |
| [B04 Offbeat Current](#b04-offbeat-current) | Rounded club offbeat bass |
| [B05 Picked Floor](#b05-picked-floor) | Picked bass for guitar beds |

## What to reach for in the mix

| What the song needs | Start here | How to place it |
| --- | --- | --- |
| The lead is strong and the chord changes feel empty | **P01 Low-Glow Strings**, **P08 Velvet Curtains**, **K01 Felt Ledger** | Hold only the two or three notes that spell the chord above the bass register. Delay the pad’s audible entry by its envelope and keep the main instrument dry enough to speak first. |
| The verse sounds too narrow, or the hook needs width | **P02 Window Juno**, **P04 Sidewall Saw**, **L06 Second Register** | Add width at the hook while keeping the center of the main hook audible in mono. The upper octave can enter on just the final note in every second phrase. |
| You need chords with a natural rhythmic length | **K02 Tine After Hours**, **K04 Three Drawbars**, **K05 Garage Keybed**, **K07 Small-Room Grand** if available | Use a close voicing for steady harmony, then leave space before the backbeat. Each patch’s attack and release control how much chord remains after note-off. |
| The arrangement lacks motion between the lead notes | **Q01 Soft Clock**, **Q02 Radio Arp**, **Q06 Offbeat Pulse** | Put a short note where the lead rests. A quieter alternate subdivision is often enough. At club tempos, test each pluck’s release against the preceding clap and the next kick. |
| An exposed line needs a quiet double | **L01 Slow-Bloom Sine**, **L03 Wire Outline**, **L05 Breath Line** | Try a single-note answer or double a few selected notes. With a long sustain, delay any vibrato or harmonic movement until after the pitch registers. |
| The low end has shape but loses pitch on small playback | **B03 Phone Shadow** around an octave above the existing 808 | Start low enough that you hear the 808 more clearly before you hear the added patch. Solo both, sum to mono, then check against the full track. |
| The verse needs low support while the 808 is resting | **B01 Clean Floor**, **B02 Round Triangle**, **B05 Picked Floor** | Let one source own the low register in each section. Keep a short bass gate where kick timing is busy and allow the quieter sustaining tone in gaps. |

### A/B the layer in the song

1. **Start with the character patch or vocal as the anchor.** Bring in one support layer and temporarily exaggerate it to hear what it adds. Pull it into place before adding a second layer. For pads and octave doubles, a starting trim of roughly 10–16 dB below the featured part can help find the pocket. The different synth structures, registers and MIDI velocities mean there is no universal gain conversion from `master_volume`.
2. **Try the same notes at a different octave or leave a note out before EQ.** An upper dyad can establish the chord without another copy of the root. For a quieter verse, try sustaining one chord tone while your main sound plays the full voicing. In a crowded chorus, shorten the note gates first so the tails leave the bar line clear. 
3. **Level-match while comparing finish.** Check each recipe with the rack bypassed to hear the tone and envelope. Then restore the rack, compare at a similar perceived level and listen once in mono. For delayed vibrato or repeated notes, test notes shorter than the programmed onset as well as longer holds. Pitch should read clearly on both.
4. **Let the meter support your hearing.** Test the loudest notes and chords in the actual arrangement. Listen for clipped or smeared attacks, a long low tail under the kick and reverb encroaching on the next vocal phrase. Prefer level against the anchor as the main decision and use the recipe’s macros to move color or width where needed. [Sound On Sound on arrangement layering](https://www.soundonsound.com/techniques/mix-rescue-strong-arrangements) · [Sound On Sound on kick and bass](https://www.soundonsound.com/techniques/mix-tips-kick-bass)

## Bladee listening map

These are references for arrangement decisions and synth roles. The patches and MIDI auditions are original.

| Era and references | What to listen for | Support choices | Sources |
| --- | --- | --- | --- |
| **Gluee, Eversince and early cloud rap**. “Spellbound,” “Who Goes There” and “Romeo.” Compare Clams Casino’s cloud-rap layering. | Low anchors and thin sustained color leave room for the foreground melody. Use width in the upper layer and let the sub remain centered. | **P01**, **P05**, **L03**, **B01** with **Snow Glass**. | [Gluee discography](https://www.drainarchive.com/discography/gluee) · [Eversince credits](https://year0001.com/yr0014) · [Bladee career interview](https://pitchfork.com/features/cover-story/bladee-interview/) · [Clams Casino interview](https://www.complex.com/music/a/will-schube/clams-casino-im-god-interview) |
| **Red Light and Trash Island**. “Obedient,” “College Boy,” “Decay” and “Western Union.” | Keep a clean pocket under the melody. Put short keys or a gliding answer between foreground notes, and spread the held tones gently. | **K01**, **P08**, **L01**, **Q01** with **Tinted Tail Lights**. | [Red Light credits](https://year0001.com/yr0048) · [The FADER on Decay](https://www.thefader.com/2018/05/02/bladee-decay-video-red-light-album) · [Trash Island credits](https://year0001.com/yr0092) |
| **Icedancer, The Fool and Ste the Beautiful Martyr**. “Be Nice 2 Me,” “Hotel Breakfast” and “One in a Million.” Compare MexikoDro’s plugg lineage. | Let short notes create the bounce, and use longer chord support sparingly underneath. A syncopated key part can do more than another hook synth. | **K02**, **Q01**, **Q04**, **Q06**, **B02** with **Arcade Carpet**. | [Icedancer credits](https://index.year0001.com/article/icedancer) · [The Fool credits](https://index.year0001.com/article/the-fool) · [Ste credits](https://www.thefader.com/2025/04/30/bladee-new-ep-ste-the-beautiful-martyr-1st-attempt/) · [MexikoDro interview](https://pitchfork.com/thepitch/an-interview-with-mexikodro/) |
| **EXETER, 333 and sparse electronic pop**. “DNA RAIN,” “Reality Surf,” “Noblest Strive” and Oklou’s “take me by the hand.” | Let a quiet, stable upper layer carry only the timbre or top chord tone. Give the longer character sounds empty bars to breathe. | **P03**, **P07**, **L05**, **Q05** with **Static Organ** or **Blue Sodium**. | [EXETER review](https://pitchfork.com/reviews/albums/bladee-exeter/) · [333 credits](https://year0001.com/yr0115) · [Oklou collaboration](https://pitchfork.com/reviews/tracks/oklou-take-me-by-the-hand-ft-bladee/) · [Oklou interview](https://pitchfork.com/features/cover-story/oklou-interview/) |
| **Good Luck, Crest and the club collaborations**. “Sun,” “God,” “Faust,” “White Meadow,” “BLOMSTERTID” and “Yxguden.” | The synth can share or reprise a vocal motif. Use a compact verse chord and widen at the hook. Give the offbeat bass its own short section of time. | **P02**, **P04**, **K06**, **Q02**, **B04** with **UV Steps**. | [Bladee and Mechatok in BOMB](https://bombmagazine.org/articles/2021/07/30/bladee-and-mechatok-interviewed-by-alexander-iadarola/) · [Crest review](https://pitchfork.com/reviews/albums/bladee-ecco2k-crest/) · [BLOMSTERTID](https://www.youtube.com/watch?v=ftcFKr8nXmk) · [Evian Christ review](https://pitchfork.com/reviews/albums/evian-christ-revanchist/) |
| **Working on Dying, Cold Visions and the noisier Spiderr material**. “Gatekeeper,” “WODRAINER,” “King Nothingg” and “Drain Story.” | One bright or distorted voice can carry the impact. A quieter octave double or a filtered sub harmonic adds presence without another busy riff. | **L03**, **L04**, **L06**, **B03** with **Red Corridor**, **No Return** or **Fault Line**. | [Working on Dying credits](https://index.year0001.com/article/working-on-dying) · [Cold Visions review](https://pitchfork.com/reviews/albums/bladee-cold-visions/) · [Spiderr review](https://pitchfork.com/reviews/albums/bladee-spiderr/) |
| **Psykos and the guitar-heavy side of Spiderr**. “Sold Out” and “I Am Slowly But Surely Losing Hope.” | Leave guitar body in the middle. Try a dry chord, a quiet plucked double, or a picked bass with just enough upper transient. | **K03**, **K07**, **Q03**, **B05** with **Service Entrance**. | [Psykos review](https://pitchfork.com/reviews/albums/yung-lean-bladee-psykos/) · [Spiderr credits and tracks](https://year0001.com/yr0168) |
| **Garage and the softer dance features**. PinkPantheress’ “Stateside + Bladee,” “Tonight,” and Oklou’s “take me by the hand.” | Place short organs on shuffled offbeats or use a soft tremolo key as a long layer against the shorter drums. | **K02**, **K04**, **K05**, **Q06**, **B02** with **Afterhours Platform**. | [Stateside + Bladee label audio](https://www.youtube.com/watch?v=uZ4yjE4t2Ps) · [PinkPantheress on the Tonight bassline](https://mixmag.net/read/pinkpantheress-created-bassline-on-tonight-using-macbook-keyboard-news/) · [Oklou collaboration](https://pitchfork.com/reviews/tracks/oklou-take-me-by-the-hand-ft-bladee/) |
| **Sulfur Surfer and 3Dlux**. “Dolor,” “The Dark Mirror,” “Under my Umbrella” and “Odin.” | Contrast a dark sustained body with a few bright or moving notes. Save upper register and wide arpeggio for transitions and section changes. | **P06**, **P07**, **L02**, **Q02**, **B03** as a bass double, with **Copper Procession**. | [Sulfur Surfer review](https://pitchfork.com/reviews/albums/bladee-sulfur-surfer/) · [Sulfur Surfer 3Dlux](https://www.thefader.com/2026/12/04/bladee-sulfur-surfer-3dlux-surprise-new-songs) |

## Six starter stacks

The MIDI numbers here refer to **input** pitches before any oscillator octave offset. They are audition exercises and can be transposed with your song. To hear the intended hierarchy, add the suggested layer to the named character patch, then use the second layer only where the arrangement opens.

| Drum kit | Character bank anchor and support | One phrase to audition |
| --- | --- | --- |
| **Tinted Tail Lights** | Try **Glass With Fingerprints** or your own airy keys with **P08 Velvet Curtains** and occasional **L01 Slow-Bloom Sine**. | Over the kit’s F-root pattern, hold MIDI 56/60 through the first bar, then 55/60 on the next harmony where appropriate. Glide 65→68 in a gap near the bar line. Let the character keys have the fuller voicing. |
| **Snow Glass** | Try **Hollow Sun** with the quieter **P01 Low-Glow Strings** or put **Q05 Small Chime** in the gaps. | Hold MIDI 56/60 for 1.2 s at velocity 74. Play a single MIDI 72 chime at velocity 65 after a main snare. Pull it down until only the upper shape announces the gap. |
| **Arcade Carpet** | Try **Car Window** with **Q01 Soft Clock** and a little **K02 Tine After Hours** in the hook. | Set 148 BPM. Play MIDI 62→67→62 as 85 ms syncopated single notes. Add a quiet MIDI 58/62 dyad for one beat when the main keys move out of the register. |
| **UV Steps or Afterhours Platform** | Try **Signal Lantern** with two-note **K05 Garage Keybed** stabs or a hook-only **P04 Sidewall Saw**. | Play MIDI 60/67 for 140 ms on an empty offbeat. Add MIDI 63/70 as a longer pad dyad on the next chord change, with no new low root. |
| **Red Corridor** | Try **Monolith to Mist** with a quiet **L06 Second Register** double or **B03 Phone Shadow**. | For a melodic octave lift, mirror just the closing notes of the main line. For bass translation, copy only the kit’s 808 line up 12 semitones into B03 and turn it up slowly against the vocal. |
| **Service Entrance** | Try **Bent Photograph** or a clean guitar with **Q03 Palm Harmonics** and **B05 Picked Floor** as the bass voice. | Play a quiet MIDI 60/67 dyad on an offbeat. Put a MIDI 43 bass note a little after the kick, and close the bass gate before the next low drum hit. |

## Techniques behind the finishing

| Technique | What it does here | Source |
| --- | --- | --- |
| Delayed vibrato, soft attack and portamento | **L01** uses a literal amp envelope, scoped fine-pitch modulation and an explicit glide mode. Quiet shifted copies and low-wet chorus enlarge the tone while leaving the steady oscillator in the center. | [Roland on SH-101 lead design](https://articles.roland.com/sound-design-legendary-leads-with-the-sh-101/) · [Sound On Sound on modulated delay and chorus](https://www.soundonsound.com/techniques/using-your-plugin-delay-effects) |
| Pulse motion and separated attacks | **P02** uses gentle pulse-table motion around a factory frame; **P01** brings a higher layer in later. On three- and four-note chords the intent is motion that accompanies the harmony. | [Gordon Reid on PWM strings](https://www.soundonsound.com/techniques/synthesizing-strings-pwm-string-sounds) · [JUNO-60 manual](https://cdn.roland.com/assets/media/pdf/JUNO-60_OM.pdf) |
| Separating impact and hold | **K01–K03**, **Q03–Q05** and **B05** have independently damped strike layers. Velocity brightens the filter or contact, with less change in the underlying root. | [Gordon Reid on pianos](https://www.soundonsound.com/techniques/synthesizing-pianos) · [Gordon Reid on bells](https://www.soundonsound.com/techniques/synthesizing-bells) |
| Partial-based organ and spectral role | **K04** uses three sine pitches for a small drawbar-style chord layer. **K05** borrows the direct tone for a shorter, percussive stab. **B03** uses a narrowed higher bass layer for translation. | [Gordon Reid on tonewheel organs](https://www.soundonsound.com/techniques/synthesizing-tonewheel-organs-part-1?page=1) · [Apple on additive synthesis and drawbars](https://support.apple.com/guide/logicpro/additive-synthesis-with-draw-bars-lgsia12e1ef/mac) |
| Tuned answers | **L02** uses two independent oscillator pulses with fixed fifth and octave pitch relationships to the input. Nominal curve peaks are about 210 ms and 375 ms if the installed Envelope LFO maps a rate of 2 to a 500 ms traversal. The perceived effect is a harmonized echo with a single response from each voice. Check those landmarks on a render. | [Xfer Serum 2 manual](https://xferrecords.com/web-manual/serum-2/welcome) · [serum-mcp parameter reference](https://github.com/Celian-mrc/serum-mcp/blob/main/docs/PARAMETER_SCHEMA.md) |

## Compiler handoff

- Start from a fresh initialized preset and use each recipe’s displayed name and sonic description. A/B/C, Noise and Sub are the physical slots 0–4. Preserve the dark or off states. Filter 1 is index 0, Filter 2 is index 1. `master` bypasses the voice filter and still feeds the ordered FX rack. `filter` goes through the enabled voice filter and then that rack. FX are serial in rack 0. Leave unused modulation slots, unlisted FX and unrelated settings at the fixture values.
- Factory tables use the stated semantic aliases and exact positions. **Analog/Basic Shapes.wav** at 0 is the expected sine. **PWM Juno**, **DM - OSCAR**, **Basic Mini**, **Basic OPL**, **FM Piano** and **JF Flute** use the standard’s registered aliases. Verify the installed assets, frame behavior and expected range before calling a patch complete. Pink is the factory noise alias and saw, square, pulse and triangle are built-in Sub shapes. The only multisample is the conditional grand in K07. Confirm its exact path, pitch zone and velocity response before certifying that patch.
- Envelopes use seconds and normalized sustain. Voice-filter cutoff uses a 0–1 scale. Oscillator level, warp and detune use 0–1, fine is approximately cents, and pan runs from −50 to +50. Chorus rate and depth are nominal or approximate as documented. Compressor threshold uses the normalized field, makeup is a gain factor, and compressor times and reverb predelay are in milliseconds. Wet values are the supported values for the displayed FX. Keep EQ topology and Q at initialized values. Matrix depth is signed and independent of polarity. An enabled oscillator at gain zero is often a deliberately shaped voice that opens with modulation.
- LFO points are listed in play order as exact `(x, y, tension)` triples. Preserve mode, off-sync flags, mono flag, delay and rise. Free rates are nominal, and Retrig or Envelope rate and landmarks need readback and audio verification. L01 uses mapped always-portamento in mono. Check detached and overlapped tests. L02 gets pitched answers from oscillator transposition and gain curves with an ordinary reverb tail. The supplied client FX schema declares numeric and string parameters, while its free-time delay instructions request a Boolean. All patches here fit the declared schema and use the listed in-patch modulation, chorus or reverb for timed color.
- Resolve the installed schema and `list_parameters()`, generate native presets, then read back the physical slot states, assets, routes, macro defaults and FX order. Fold to mono and test each audition with the exact note rates and gates. Test macro endpoints in addition to the starting position. Report generation, loading and audio validation separately. [Xfer Serum 2 manual](https://xferrecords.com/web-manual/serum-2/welcome) · [Basic Shapes sine frame reference](https://bpmlab.io/guides/serum-sound-design-basics) · [serum-mcp parameter reference](https://github.com/Celian-mrc/serum-mcp/blob/main/docs/PARAMETER_SCHEMA.md)

## Pads and sustained layers

### P01 Low-Glow Strings

**Dark string cushion**. A restrained saw and warmer top layer bow in at different speeds. The light upper chord becomes clearer after the vocal or key attack.

**In the mix.** Gluee, Eversince and Red Light. Place under a brighter hook, voiced around the third and fifth. Leave the root to the bass.

**Play.** Hold MIDI 53/57/60 for 1.75 s at velocity 76, then 55/58/62. Try single notes at velocity 55.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_warm` · `table_position=96` · `octave=0` · `semitone=0` · `fine=7` · `volume=0` · `pan=11` · `unison=3` · `detune=0.045` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.37` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.46` · `resonance=12` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.19 | 0 | 0.74 | 0.74 | 0.32 |
| ENV 2 · `env1` | 0.36 | 0 | 0.75 | 0.62 | 0.26 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+36` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+10` | `false` | None | `false` |
| `macro0` | `filter0.cutoff` | `+16` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Light | 23 | Darker sustaining strings | More upper-middle chord definition |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 37 | `kParamMode=kTapeSat` · `kParamDrive=16` |
| `fx1` | `FXChorus` | 0 | 17 | `kParamRate=0.27` · `kParamDepth=3` · `kParamDelay=8` · `kParamFeedback=5` · `kParamFilt=4300` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=265` · `kParamGain1=-2.4` · `kParamFreq2=4300` · `kParamGain2=-1.3` |
| `fx3` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=24` · `kParamDelay=16` · `kParamWidth=69` |

Let chorus follow the tone shaping and subtract a little lower midrange before the room.

**Global.** `master_volume=0.41` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The lower tone should remain steady in mono. The high layer should enter after the dry chord and clear by the next voicing.

### P02 Window Juno

**PWM chorus pad**. A pulse-width color wavers gently underneath sparse, close chord inversions. A quiet unmodulated sine keeps the mono center during the chorus motion.

**In the mix.** 333, Red Light and airy club pop. Use an inversion roughly MIDI 57–74 under a vocal. Try two notes where your main keys already carry the thirds.

**Play.** Hold 57/60/64 at velocity 78 for 2.5 s, then 55/62/65; let the first chord end before the second.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=pwm` · `table_position=103` · `octave=0` · `semitone=0` · `fine=-3` · `volume=0.48` · `pan=-7` · `unison=3` · `detune=0.046` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.16` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.5` · `resonance=10` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.072 | 0 | 0.68 | 0.79 | 0.28 |

**LFOs**

LFO 1 · `lfo0` · `rate=0.34` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.5, 0.5), (0.125, 0.854, 0.5), (0.25, 1, 0.5), (0.375, 0.854, 0.5), (0.5, 0.5, 0.5), (0.625, 0.146, 0.5), (0.75, 0, 0.5), (0.875, 0.146, 0.5), (1, 0.5, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.table_position` | `+15` | `true` | `macro0` | `false` |
| `key_track` | `filter0.cutoff` | `+11` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+6` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Movement | 41 | Steady pulse color and gentle stereo chorus | Broader pulse-color movement |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 27 | `kParamRate=0.32` · `kParamDepth=4.4` · `kParamDelay=9` · `kParamFeedback=8` · `kParamFilt=5900` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=255` · `kParamGain1=-2.1` · `kParamFreq2=5400` · `kParamGain2=-1` |
| `fx2` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=27` · `kParamDelay=17` · `kParamWidth=76` |

The quiet center survives the wet chorus and the tone opens modestly in the higher register.

**Global.** `master_volume=0.4` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Check a rounded non-silent pulse frame throughout Modulation and that the pad remains legible in mono at maximum Movement.

### P03 Glass Rail

**Hollow digital poly pad**. A quiet sine center and fine-spaced digital overtone sustain under an independent short upper strike. It supplies the imprint of a chord with a long, restrained hold.

**In the mix.** EXETER, Spiderr or Oklou-adjacent sparse arrangements. Hold the top two notes from a chord while the character patch carries the rhythm.

**Play.** Play 57/62/65 at velocity 72 for 1.8 s. Repeat at 95 and compare the early upper tone.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.41` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=digital_fm` · `table_position=84` · `octave=0` · `semitone=0` · `fine=7` · `volume=0.23` · `pan=12` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=-8` · `volume=0` · `pan=-12` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.55` · `resonance=13` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, C → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.032 | 0 | 0.55 | 0.69 | 0.29 |
| ENV 2 · `env1` | 0.021 | 0 | 0.24 | 0 | 0.1 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator2.volume` | `+23` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+20` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Distance | 20 | Drier chord bed | More distant wet field |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=360` · `kParamGain1=-2` · `kParamFreq2=3650` · `kParamGain2=-1.4` |
| `fx1` | `FXReverb` | 0 | 11 | `kParamType=kSpace` · `kParamSize=34` · `kParamDelay=25` · `kParamWidth=79` |

Leave a thin, well-damped top and a late diffuse space around the small digital body.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=9` · `portamento_time=0`.

**Verify.** A minor or major triad should be clearly identifiable. The upper strike should decay early, and the sustain should feel narrower and quieter.

### P04 Sidewall Saw

**Restrained trance saw support**. A quiet saw core with measured stereo analog doubles. An envelope brightens the front for chord changes and settles into a compact sustain.

**In the mix.** Good Luck, Crest, Blomstertid and Evian Christ-adjacent sections. Switch it in for the hook with two-note inversions around MIDI 60–77. A full wide foreground lead can carry the rest.

**Play.** Play MIDI 60/67/72 for 1.0 s at velocity 82, then 63/70/75. Let each note-off ring before the next.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_warm` · `table_position=93` · `octave=0` · `semitone=0` · `fine=-9` · `volume=0.25` · `pan=-21` · `unison=3` · `detune=0.059` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_warm` · `table_position=93` · `octave=0` · `semitone=0` · `fine=9` · `volume=0.23` · `pan=21` · `unison=3` · `detune=0.059` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.34` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.56` · `resonance=10` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.053 | 0 | 0.49 | 0.73 | 0.235 |
| ENV 2 · `env1` | 0.006 | 0 | 0.19 | 0 | 0.071 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+13` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+8` | `false` | None | `false` |
| `macro0` | `oscillator0.pan` | `-18` | `false` | None | `false` |
| `macro0` | `oscillator1.pan` | `+18` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Spread | 31 | Closer analog doubles | Larger pan separation around the centered saw |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 41 | `kParamMode=kSoftSat` · `kParamDrive=20` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=280` · `kParamGain1=-2.6` · `kParamFreq2=3400` · `kParamGain2=-1.6` |
| `fx2` | `FXReverb` | 0 | 13 | `kParamType=kHall` · `kParamSize=31` · `kParamDelay=23` · `kParamWidth=84` |

Low-mid and vocal-band trimming make the two outer layers sound like a chord width change.

**Global.** `master_volume=0.38` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Mono retains the root and chord shape. At maximum Spread the saw must leave a clear center for the main synth and vocal.

### P05 Vowel Cloth

**Soft synthetic choir bed**. A sine foundation and two high partials color a single resonant band. A slow vocal-shaped swell brings the upper tone in softly enough to sit behind a real voice.

**In the mix.** Eversince, Crest and darker cloud passages. Voice small intervals near MIDI 58–71 above the bass; let word endings lead the movement.

**Play.** Hold 58/62/65 for 2.2 s at velocity 74. Test a single uneventful note at MIDI 69.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.33` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=-5` · `volume=0` · `pan=-12` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.2` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=8` · `volume=0` · `pan=14` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.52` · `resonance=26` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, C → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.21 | 0 | 0.87 | 0.73 | 0.42 |
| ENV 2 · `env1` | 0.35 | 0 | 0.81 | 0.73 | 0.34 |
| ENV 3 · `env2` | 0.56 | 0 | 0.75 | 0.47 | 0.31 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+35` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+25` | `false` | None | `false` |
| `key_track` | `filter0.cutoff` | `+10` | `false` | None | `false` |
| `macro0` | `filter0.cutoff` | `+12` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Vowel | 28 | Darker rounded tone | Higher resonant focus |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXChorus` | 0 | 17 | `kParamRate=0.24` · `kParamDepth=2.6` · `kParamDelay=8` · `kParamFeedback=7` · `kParamFilt=4600` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=420` · `kParamGain1=-2.1` · `kParamFreq2=3750` · `kParamGain2=-1.5` |
| `fx2` | `FXReverb` | 0 | 13 | `kParamType=kHall` · `kParamSize=37` · `kParamDelay=28` · `kParamWidth=78` |

A narrowly colored center makes the synthetic vowels usable under a main vocal.

**Global.** `master_volume=0.42` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Listen for a quiet vowel under the chord rather than a whistle. Verify the shaped band stays present across the displayed register.

### P06 Undercoat Brass

**Soft synth-brass cushion**. A fast filter opening reveals a saw and short octave bloom. The note body sits down under chords with a small, centered shape.

**In the mix.** Sulfur Surfer and the melodic side of Cold Visions. Use an offbeat chord swell behind a stronger lead, two notes at a time around MIDI 54–66.

**Play.** Play 55/62 for 0.43 s at velocity 80 and 58/65 at 104. Compare the opening envelope on both attacks.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=4` · `volume=0` · `pan=6` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.26` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.55` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.48` · `resonance=17` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.036 | 0 | 0.38 | 0.64 | 0.19 |
| ENV 2 · `env1` | 0.026 | 0 | 0.24 | 0 | 0.085 |
| ENV 3 · `env2` | 0.013 | 0 | 0.23 | 0 | 0.09 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+21` | `false` | None | `false` |
| `env2` | `oscillator0.volume` | `+28` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+10` | `false` | None | `false` |
| `macro0` | `filter0.drive` | `+14` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Reed | 24 | Rounder brass body | More voice-filter edge and density |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 46 | `kParamMode=kTapeSat` · `kParamDrive=21` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=285` · `kParamGain1=-2` · `kParamFreq2=2900` · `kParamGain2=-1.9` |
| `fx2` | `FXComp` | 0 | 46 | `kParamThresh=0.47` · `kParamRatio=2.1` · `kParamAttack=18` · `kParamRelease=96` · `kParamMakeup=1` |

The compressor follows the filter movement and keeps louder swells at a useful distance.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** The note should rise promptly with a rounded attack, then let the lead regain the upper mids. The center stays audible at low velocity.

### P07 Quiet Octave

**Floating sine-and-air bed**. A pair of softly pitched sine layers and a tiny band of pink-noise air. The upper sine arrives early enough to blend into the chord, then falls away before the root.

**In the mix.** 333, Oklou and Blue Sodium-style arrangements. Use upper chord tones at MIDI 60–77. Add it only when the main layer leaves the very top of the mix free.

**Play.** Hold 60/64/69 for 2 s at velocity 74. Take Breath from 0 to 100 and listen in stereo and mono.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.34` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=9` · `volume=0` · `pan=10` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0.07` · `pan=-8` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.74` · `resonance=13` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → main FX rack.

Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.14 | 0 | 0.78 | 0.68 | 0.37 |
| ENV 2 · `env1` | 0.19 | 0 | 0.45 | 0.28 | 0.25 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+30` | `false` | None | `false` |
| `macro0` | `oscillator3.volume` | `+15` | `false` | None | `false` |
| `random1` | `oscillator3.pan` | `+6` | `true` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Breath | 22 | Clear pitch with trace air | More filtered air over the same notes |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=390` · `kParamGain1=-2.6` · `kParamFreq2=8100` · `kParamGain2=-1.7` |
| `fx1` | `FXReverb` | 0 | 19 | `kParamType=kSpace` · `kParamSize=42` · `kParamDelay=19` · `kParamWidth=85` |

The hall handles the sides, leaving the pitch center stable and the noise nearly subliminal.

**Global.** `master_volume=0.4` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The noise should stay below the pitch center, and a short note still gives a rounded pure tone.

### P08 Velvet Curtains

**Damped midrange chord hold**. Two pulse-like tones of different width hold softly against each other. A narrow upper-mid cut and small low-drive finish make this a close, almost dry layer.

**In the mix.** Red Light, Trash Island and modern pop-rap. Play dyads a fifth or sixth apart in MIDI 55–71. Let the 808 or keys supply the root.

**Play.** Play MIDI 57/64 at velocity 75, then 60/67 at 92. Hold about 1.2 s per dyad.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=pwm` · `table_position=96` · `octave=0` · `semitone=0` · `fine=-4` · `volume=0.43` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=pwm` · `table_position=122` · `octave=0` · `semitone=0` · `fine=5` · `volume=0.27` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.55` · `resonance=9` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.048 | 0 | 0.64 | 0.79 | 0.19 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `key_track` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+8` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 41 | `kParamMode=kSoftSat` · `kParamDrive=15` |
| `fx1` | `FXChorus` | 0 | 9 | `kParamRate=0.23` · `kParamDepth=2` · `kParamDelay=6.2` · `kParamFeedback=4` · `kParamFilt=4600` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=285` · `kParamGain1=-2.6` · `kParamFreq2=3140` · `kParamGain2=-1.5` |

Keep chords close to the listener with shallow chorus and a dry release.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=9` · `portamento_time=0`.

**Verify.** Listen for steady spelling of both chord tones while the late beating and low-level chorus remain secondary.

## Keys, organs and stabs

### K01 Felt Ledger

**Synthesized felt-style chord keys**. A soft tine body, a small dark contact and a simple high partial that vanishes early. Accents reveal hammer detail then return to the same warm key.

**In the mix.** Red Light, 333 and mellow cloud rap. Use two- or three-note voicings above MIDI 53. Tucked behind a character melody, it supports the harmony without adding another hook.

**Play.** Play MIDI 53/57/60 at velocity 65 for 0.48 s, then 57/60/64 at velocity 93 for 0.55 s. Repeat the same chord four times.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=fm_piano` · `table_position=46` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.51` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=7` · `volume=0` · `pan=-5` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=3` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.49` · `resonance=13` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.007 | 0 | 0.45 | 0.28 | 0.16 |
| ENV 2 · `env1` | 0.001 | 0 | 0.047 | 0 | 0.016 |
| ENV 3 · `env2` | 0.001 | 0 | 0.02 | 0 | 0.014 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+27` | `false` | None | `false` |
| `env2` | `oscillator3.volume` | `+18` | `false` | `macro0` | `false` |
| `velocity` | `filter0.cutoff` | `+13` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Touch | 36 | Pitched strike and almost no noise contact | Clearer dark contact on the front |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 44 | `kParamMode=kTapeSat` · `kParamDrive=22` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=315` · `kParamGain1=-2.6` · `kParamFreq2=3770` · `kParamGain2=-1.5` |
| `fx2` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=17` · `kParamDelay=13` · `kParamWidth=66` |

Keep the contact short and the little room behind the pitched attack.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=10` · `portamento_time=0`.

**Verify.** Check that the quieter notes retain pitch and the strike reads as dull contact on accents. If the transient seems loud in context, compare the Touch macro minimum.

### K02 Tine After Hours

**Tremolo electric keys**. A rounded FM-style table carries the body while an upper tine rings briefly on every note. A gentle volume tremolo is felt mostly on held voicings.

**In the mix.** The Fool, Icedancer, Oklou and late-night garage. Use upper extensions or sparse chord answers while a brighter keys patch marks the downbeats.

**Play.** Voice MIDI 57/64/67/71 for 1.5 s at velocity 73, then 53/60/64/69 at velocity 87. Use one 0.18 s accent to compare the shorter strike.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=fm_piano` · `table_position=112` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.52` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=9` · `volume=0` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.16` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=12` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0045 | 0 | 0.72 | 0.29 | 0.21 |
| ENV 2 · `env1` | 0.0015 | 0 | 0.108 | 0 | 0.028 |

**LFOs**

LFO 1 · `lfo0` · `rate=4.7` · `mode=Free` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.5, 0.5), (0.125, 0.854, 0.5), (0.25, 1, 0.5), (0.375, 0.854, 0.5), (0.5, 0.5, 0.5), (0.625, 0.146, 0.5), (0.75, 0, 0.5), (0.875, 0.146, 0.5), (1, 0.5, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+29` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+16` | `false` | None | `false` |
| `lfo0` | `oscillator0.volume` | `+16` | `true` | `macro0` | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Tremolo | 38 | Stable key level | More audible short-amplitude sway |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 43 | `kParamMode=kTapeSat` · `kParamDrive=18` |
| `fx1` | `FXChorus` | 0 | 14 | `kParamRate=0.31` · `kParamDepth=3.1` · `kParamDelay=7.2` · `kParamFeedback=5` · `kParamFilt=5600` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=295` · `kParamGain1=-2.2` · `kParamFreq2=5600` · `kParamGain2=-1` |
| `fx3` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=19` · `kParamDelay=14` · `kParamWidth=72` |

The tine reads at the front, while the chorus and tremolo sit on the longer key body.

**Global.** `master_volume=0.41` · `mono=false` · `poly_count=10` · `portamento_time=0`.

**Verify.** The modulated tone should get a soft tremolo behind the intact center. Verify that soft strikes stay articulate and that a four-note chord stays balanced.

### K03 Streetlight Reed

**Reed electric piano-style keys**. A pulse core with a softer sine body and a short folded overtone. Accented strikes drive the filter harder for a short bark.

**In the mix.** Psykos-adjacent edits and melodic trap behind a warmer main key. Use as a close offbeat keyboard against the wider character patch.

**Play.** Stab MIDI 57/60/64 at velocities 60, 81 and 108 with 0.28 s gates. Compare the highest hit alone and against bass.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.32` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=13` · `volume=0` · `pan=5` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.22` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=pulse` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.34` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=14` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0052 | 0 | 0.38 | 0.35 | 0.131 |
| ENV 2 · `env1` | 0.0015 | 0 | 0.1 | 0 | 0.022 |
| ENV 3 · `env2` | 0.001 | 0 | 0.085 | 0 | 0.035 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+32` | `false` | None | `false` |
| `env2` | `filter0.cutoff` | `+10` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `velocity` | `filter0.drive` | `+16` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 43 | `kParamMode=kDiode1` · `kParamDrive=28` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=350` · `kParamGain1=-2` · `kParamFreq2=3600` · `kParamGain2=-1.4` |
| `fx2` | `FXComp` | 0 | 51 | `kParamThresh=0.47` · `kParamRatio=2.6` · `kParamAttack=12` · `kParamRelease=77` · `kParamMakeup=1` |

Drive contributes reed-like edge on the loudest voicing and the quieter sine keeps the strike composed.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=9` · `portamento_time=0`.

**Verify.** The harder strike should gain midrange bark without a big loudness leap. Quiet strikes still spell the chord.

### K04 Three Drawbars

**Steady additive organ**. The fundamental, octave and approximate third harmonic are separate oscillators. The highest partial is independently adjustable while the core remains even.

**In the mix.** Cloud rap sustained harmony, light garage, or a verse alternate to the piano. Use an upper rootless shape. It sits well behind a moving, brighter character lead.

**Play.** Play 55/58/62 at velocity 83 for 1.1 s, and repeat in a higher inversion around MIDI 67. Sweep Third Drawbar.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.5` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=-2` · `volume=0.22` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=2` · `volume=0.14` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.58` · `resonance=10` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, C → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.008 | 0 | 0.31 | 0.88 | 0.074 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `macro0` | `oscillator2.volume` | `+21` | `false` | None | `false` |
| `key_track` | `filter0.cutoff` | `+10` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Third Drawbar | 24 | Less upper organ color | More third-harmonic color |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 42 | `kParamMode=kTapeSat` · `kParamDrive=17` |
| `fx1` | `FXChorus` | 0 | 11 | `kParamRate=0.22` · `kParamDepth=2.2` · `kParamDelay=6.4` · `kParamFeedback=3` · `kParamFilt=4700` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=285` · `kParamGain1=-2.2` · `kParamFreq2=4500` · `kParamGain2=-1` |

Give the upper harmonics a little moving space and keep the fundamental centered.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=9` · `portamento_time=0`.

**Verify.** A simple full chord should remain audible at minimum, and the added partial at maximum should feel like organ color.

### K05 Garage Keybed

**Gated organ stab**. A tonewheel-style midrange root with a briefly stronger octave and a hollow square undertone. The rhythm comes from the short amp envelope and note-off.

**In the mix.** Afterhours Platform, Good Luck and garage-pop. Play a chosen chord in two or three notes around MIDI 58–72. Use on skipped steps around the main backbeat.

**Play.** Play MIDI 60/63/67 at velocity 92 for 0.15 s, then 62/65/69 at velocity 80 for 0.11 s. Try both on shuffled offbeats around 134 BPM.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.43` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=3` · `volume=0` · `pan=4` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.23` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=square` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.23` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.54` · `resonance=13` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.24 | 0.21 | 0.083 |
| ENV 2 · `env1` | 0.0017 | 0 | 0.093 | 0 | 0.018 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+34` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+16` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+16` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Room | 27 | Dry rhythmic organ | A little more reflected organ tail |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 52 | `kParamMode=kSoftClip` · `kParamDrive=25` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=275` · `kParamGain1=-2.7` · `kParamFreq2=3010` · `kParamGain2=1` |
| `fx2` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=19` · `kParamDelay=11` · `kParamWidth=72` |

Keep the organ strike close. A low wet floor gives deliberate gaps some air.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=9` · `portamento_time=0`.

**Verify.** The chord has a solid front, repeats cleanly, and clears before the backbeat without becoming a bass note.

### K06 Painted Strings

**Short analog string stab**. A saw stroke, a shorter wide analog shadow and a quick high-pass color form an immediate classic chord stab.

**In the mix.** Use as a short answer in trance-pop, or behind a straightforward Ripsquad-style lead. Two voices around MIDI 61–75 stay clear of an 808 and a vocal.

**Play.** MIDI 60/67/72 for 0.19 s at velocity 89 and 62/69/74 for 0.14 s at 76. Try a soft hit after a louder one.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_warm` · `table_position=88` · `octave=0` · `semitone=0` · `fine=-8` · `volume=0.32` · `pan=-12` · `unison=3` · `detune=0.052` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_warm` · `table_position=88` · `octave=1` · `semitone=0` · `fine=8` · `volume=0` · `pan=12` · `unison=3` · `detune=0.045` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.31` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=highpass_12` · `cutoff=0.39` · `resonance=9` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.014 | 0 | 0.255 | 0.2 | 0.09 |
| ENV 2 · `env1` | 0.008 | 0 | 0.08 | 0 | 0.031 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+37` | `false` | None | `false` |
| `velocity` | `oscillator4.volume` | `+13` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 48 | `kParamMode=kSoftSat` · `kParamDrive=22` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=340` · `kParamGain1=-2.5` · `kParamFreq2=3990` · `kParamGain2=-1.4` |
| `fx2` | `FXReverb` | 0 | 11 | `kParamType=kHall` · `kParamSize=22` · `kParamDelay=14` · `kParamWidth=76` |

Keep the first hit bright enough for offbeats while a small room leaves its tail behind the main instrument.

**Global.** `master_volume=0.42` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The string stab should stay short after note-off, with sharp chord definition and no unstable stereo fundamental.

### K07 Small-Room Grand

**Factory piano for chord support**. A factory baby grand with a short synth release and a lightly softened upper note response. This is the clean piano option before full-production layers.

**In the mix.** Place a two- or three-note piano voicing behind Red Light-inspired melodic trap or guitar-led writing. Keep it above the bass when a melodic hook already occupies the exact octave.

**Play.** Play 55/62/67 at velocity 65 for 0.64 s, followed by 58/62/65 at velocity 100. Try both single notes and repeated accents.

**Compatibility.** Tier 2 conditional. Resolve and load `piano_grand` at `Factory/Keys/Baby Grand Piano.sfz` on the installed system and verify pitch zones and velocity. K01 is a separate synthesized alternative when that factory instrument is unavailable.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Multisample | `enabled=true` · `multisample_source=piano_grand` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.58` · `pan=0` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.64` · `resonance=8` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0028 | 0 | 0.94 | 0.63 | 0.23 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `macro0` | `fx2.wet` | `+14` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Room | 23 | Clean close piano | More room around the hammer and body |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=275` · `kParamGain1=-2.5` · `kParamFreq2=4160` · `kParamGain2=-1.2` |
| `fx1` | `FXComp` | 0 | 42 | `kParamThresh=0.49` · `kParamRatio=2.2` · `kParamAttack=15` · `kParamRelease=88` · `kParamMakeup=1` |
| `fx2` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=14` · `kParamWidth=65` |

Keep piano dynamics and hammer shape, apply light parallel compression and provide just a small room.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=12` · `portamento_time=0`.

**Verify.** Verify the installed grand, velocity expression and tuning across MIDI 48–80. Compare factory-lane dynamics before adjusting the recipe. Check that amp release remains musical.

## Leads, doubles and answers

### L01 Slow-Bloom Sine

**Gliding sine lead**. A central sine glides between notes. Soft attack blunts the click, delayed vibrato grows on held notes, and two quiet fine-shifted copies and a short chorus add dimension.

**In the mix.** Red Light and softer Ripsquad writing. Use as a quiet topline double above MIDI 62 or as a two-note answer under the character lead.

**Play.** Play MIDI 64→67→69 with 0.17 s notes and about 20 ms overlaps, then hold 72 for 1.35 s. Also try 35 ms gaps and confirm whether Always glide suits the pattern.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build. Verify glide behavior with detached and overlapping notes.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.57` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=-5` · `volume=0.13` · `pan=-13` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=6` · `volume=0.12` · `pan=13` · `unison=1` · `detune=0` · `filter_routing=master` |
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
| ENV 1 · `env0` | 0.017 | 0 | 0.44 | 0.78 | 0.141 |

**LFOs**

LFO 1 · `lfo0` · `rate=5.2` · `mode=Retrig` · `beat_sync=false` · `mono=false` · `delay=0.3` · `rise=0.31` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0.5, 0.5), (0.125, 0.854, 0.5), (0.25, 1, 0.5), (0.375, 0.854, 0.5), (0.5, 0.5, 0.5), (0.625, 0.146, 0.5), (0.75, 0, 0.5), (0.875, 0.146, 0.5), (1, 0.5, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator0.fine` | `+23` | `true` | `macro0` | `false` |
| `lfo0` | `oscillator1.fine` | `+20` | `true` | `macro0` | `false` |
| `lfo0` | `oscillator2.fine` | `+20` | `true` | `macro0` | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Voice | 39 | Steady hold after the glide | More audible delayed vibrato |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 47 | `kParamMode=kTapeSat` · `kParamDrive=20` |
| `fx1` | `FXChorus` | 0 | 13 | `kParamRate=0.37` · `kParamDepth=2.2` · `kParamDelay=6.6` · `kParamFeedback=3` · `kParamFilt=6500` |
| `fx2` | `FXEQ` | 0 | — | `kParamFreq1=315` · `kParamGain1=-1.9` · `kParamFreq2=4390` · `kParamGain2=-1.25` |
| `fx3` | `FXReverb` | 0 | 9 | `kParamType=kVintage` · `kParamSize=24` · `kParamDelay=17` · `kParamWidth=72` |

A small amount of tape lets the pure tone translate. Quiet detuned copies add width while the dry core owns the pitch.

**Global.** `master_volume=0.42` · `mono=true` · `poly_count=1` · `portamento_time=0.085` · `porta_always=true`.

**Verify.** Verify the smooth onset, detached and overlapped glide, the delay before vibrato, and that the center holds in mono. At Voice 100 check that vibrato leaves the sustained note easy to identify.

### L02 Fifth in the Hall

**Sine lead with pitched replies**. A dry lead sends a quiet voice-shaped answer at an upper fifth and a later octave. The replies use two oscillator gains and discrete envelope LFO curves.

**In the mix.** Crest, 333 and Sulfur Surfer-like transitions. Give it solo single notes around MIDI 61–72. Match the fixed fifth to the current harmony, or lower Answers to retain only the dry lead.

**Play.** Hold MIDI 64 for 0.72 s at velocity 83 and listen for both replies. Repeat with 0.22 s gates. Then play MIDI 64/67/69 as separate notes.

**Compatibility.** Tier 1, schema-targeted. Verify the LFO motion and timing on the installed build.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.56` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=7` · `fine=-5` · `volume=0` · `pan=-12` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=6` · `volume=0` · `pan=14` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=9` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, C → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.011 | 0 | 0.31 | 0.77 | 0.225 |

**LFOs**

LFO 1 · `lfo0` · `rate=2` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0, 0.5), (0.38, 0, 0.5), (0.42, 1, 0.5), (0.49, 0.48, 0.5), (0.65, 0, 0.5), (1, 0, 0.5)`

LFO 2 · `lfo1` · `rate=2` · `mode=Envelope` · `beat_sync=false` · `mono=false` · `delay=0` · `rise=0` · `smooth=0` · `dotted=false` · `triplets=false` · `rate10x=false`.

Curve `(x, y, tension)` in play order. `(0, 0, 0.5), (0.7, 0, 0.5), (0.75, 1, 0.5), (0.83, 0.4, 0.5), (0.98, 0, 0.5), (1, 0, 0.5)`

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `lfo0` | `oscillator1.volume` | `+36` | `false` | `macro0` | `false` |
| `lfo1` | `oscillator2.volume` | `+30` | `false` | `macro0` | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Answers | 58 | Dry sine and its room only | Both tuned replies more audible |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 45 | `kParamMode=kSoftSat` · `kParamDrive=19` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=310` · `kParamGain1=-1.9` · `kParamFreq2=3210` · `kParamGain2=-1.5` |
| `fx2` | `FXReverb` | 0 | 13 | `kParamType=kHall` · `kParamSize=27` · `kParamDelay=20` · `kParamWidth=78` |

The quieter pitches are filtered ahead of a shared small hall so the dry note still leads.

**Global.** `master_volume=0.42` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Check B arrives first, C follows, both gains return to zero, and the played note remains the front. Short gates may shorten later replies through ENV 1 release.

### L03 Wire Outline

**Thin square countermelody**. A filtered square with a brief high harmonic at the front. Its dry mono body articulates broken motifs without gaining extra width or a long tail.

**In the mix.** Eversince, Spiderr and spacious rage arrangements. Use a short answer in a gap or double the main melody quietly at the same octave.

**Play.** Play MIDI 62→65→67 in 0.14 s notes at velocities 70/91/78. Hold the last note for 0.48 s.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=2` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=square` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.54` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.51` · `resonance=17` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.27 | 0.69 | 0.083 |
| ENV 2 · `env1` | 0.0014 | 0 | 0.059 | 0 | 0.014 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator0.volume` | `+25` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+14` | `false` | None | `false` |
| `macro0` | `filter0.resonance` | `+13` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Edge | 25 | Less peaky square | More filter bite around the square |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 45 | `kParamMode=kSoftClip` · `kParamDrive=23` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=400` · `kParamGain1=-2.3` · `kParamFreq2=3900` · `kParamGain2=-1.4` |
| `fx2` | `FXReverb` | 0 | 7 | `kParamType=kVintage` · `kParamSize=14` · `kParamDelay=9` · `kParamWidth=58` |

Keep a dry click-to-tone ratio. Saturation refines the narrow tone without a stereo halo.

**Global.** `master_volume=0.45` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Hear a defined first click followed by a thin center. The response should stay audible at low level and leave the main lead forward.

### L04 Amp Trace

**Narrow saw melody double**. A held saw with a short bright onset and a little separate analog shadow. The small midrange peak keeps a quiet layer audible in loud instrumentals.

**In the mix.** Cold Visions and louder Spiderr passages. Double your main synth a unison or an octave up at a low level. Avoid thick chords on the same sound.

**Play.** Play MIDI 65→67→70 with a 0.20 s gate at 83 and then lower to 65 velocity. Compare a single-note layer under a wider hook.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_warm` · `table_position=87` · `octave=0` · `semitone=0` · `fine=6` · `volume=0.18` · `pan=6` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.48` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.55` · `resonance=18` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.009 | 0 | 0.32 | 0.66 | 0.093 |
| ENV 2 · `env1` | 0.003 | 0 | 0.15 | 0 | 0.04 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+9` | `false` | None | `false` |
| `macro0` | `filter0.drive` | `+13` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Amp | 25 | Softer saw body | More midrange density |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 43 | `kParamMode=kOverdrive` · `kParamDrive=27` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=345` · `kParamGain1=-2.8` · `kParamFreq2=2780` · `kParamGain2=-1.8` |
| `fx2` | `FXComp` | 0 | 43 | `kParamThresh=0.5` · `kParamRatio=2` · `kParamAttack=18` · `kParamRelease=90` · `kParamMakeup=1` |

Keep drive modest so the octave and note spelling survive the denser chord environment.

**Global.** `master_volume=0.43` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check that the doubled melody stays centered. The filter envelope should provide shape without a long whistle.

### L05 Breath Line

**Soft flute double**. A close flute form with a short pink-noise breath and a faint sine center. Notes start softly, and the breath responds through its own damping envelope.

**In the mix.** Tape-like cloud rap, 333 and Oklou-adjacent pop. Use for an upper answer with spaces between it and the vocal; it also works out of focus as a single sustained note.

**Play.** Play MIDI 67, 69 and 72, alternating 0.22 s and 0.75 s holds at velocity 76. Try Breath at minimum and maximum.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=flute` · `table_position=142` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.48` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.13` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Factory noise | `enabled=true` · `noise_type=Pink` · `volume=0` · `pan=6` · `filter_routing=filter` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.58` · `resonance=13` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

B → main FX rack.

A, Noise → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.026 | 0 | 0.47 | 0.73 | 0.156 |
| ENV 2 · `env1` | 0.009 | 0 | 0.089 | 0 | 0.026 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator3.volume` | `+24` | `false` | `macro0` | `false` |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `random1` | `oscillator0.fine` | `+5` | `true` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Breath | 46 | Pure flute and sine center | More front-edge airflow |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 41 | `kParamMode=kTapeSat` · `kParamDrive=16` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=300` · `kParamGain1=-2.2` · `kParamFreq2=4400` · `kParamGain2=-1.25` |
| `fx2` | `FXReverb` | 0 | 11 | `kParamType=kVintage` · `kParamSize=21` · `kParamDelay=17` · `kParamWidth=70` |

Keep the direct wind tone legible; the short shimmer comes only after it opens.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=5` · `portamento_time=0`.

**Verify.** Confirm the selected flute frame is sounding throughout the range, that the pitch center survives mono, and that the breath remains below the pitched portion.

### L06 Second Register

**Quiet upper-octave double**. Two soft sine-derived voices play an octave above the input, one quieter and a little wide. A brief harmonic crest gives the otherwise steady line enough presence at a very low mix level.

**In the mix.** Keep the source MIDI from your character lead. Use this in the hook where the underlying melody needs a thinner octave trace, or isolate just the last note before a transition.

**Play.** Copy a simple phrase in MIDI 57–67. Try 0.17 s gates and 0.6 s holds, matched against its source one octave down.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0.49` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=8` · `volume=0.15` · `pan=13` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.24` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.63` · `resonance=10` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.023 | 0 | 0.4 | 0.69 | 0.137 |
| ENV 2 · `env1` | 0.008 | 0 | 0.13 | 0 | 0.04 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.warp_amount` | `+22` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+16` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Trace | 25 | Close octave double | More audible late field |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=565` · `kParamGain1=-1.9` · `kParamFreq2=5260` · `kParamGain2=-1.1` |
| `fx1` | `FXReverb` | 0 | 10 | `kParamType=kSpace` · `kParamSize=30` · `kParamDelay=26` · `kParamWidth=79` |

Keep the main tine-like octave centered and send only a little reflected texture around it.

**Global.** `master_volume=0.4` · `mono=false` · `poly_count=7` · `portamento_time=0`.

**Verify.** The octave should disappear gracefully when brought down. In mono at the wettest setting the pitch remains clear without a whistling edge.

## Plucks and rhythmic layers

### Q01 Soft Clock

**Muted sine pulse**. A centered, short sine with a tiny octave tip and a damped touch. Uneven velocities add rhythm without changing the sound’s job.

**In the mix.** Icedancer, The Fool and lighter Red Light. Use quiet eighth notes or sparse sixteenths behind a main melody, playing MIDI 60–76.

**Play.** At 144 BPM play MIDI 60/64/67/64 on eighths with 95 ms gates and velocities 62/86/69/76.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.49` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=5` · `volume=0` · `pan=6` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.54` · `resonance=12` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.155 | 0.07 | 0.053 |
| ENV 2 · `env1` | 0.0018 | 0 | 0.054 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+29` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+15` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 45 | `kParamMode=kTapeSat` · `kParamDrive=18` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=350` · `kParamGain1=-1.9` · `kParamFreq2=4930` · `kParamGain2=-1.3` |
| `fx2` | `FXReverb` | 0 | 7 | `kParamType=kVintage` · `kParamSize=16` · `kParamDelay=10` · `kParamWidth=66` |

A quick pitch-consistent pluck can sit quite low. Use a small room and keep the pitch center dry.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The bottom note should remain audible over the kick and the highest note should stay quieter than the hat in the full mix.

### Q02 Radio Arp

**Filtered saw pulse**. A saw has a short opening envelope and a restrained overtone doubling the input. Held notes still describe chord changes because the filtered tail keeps a small harmonic body.

**In the mix.** Good Luck, Crest and Sulfur Surfer. Use filtered single notes as a rate-of-motion layer under the character hook, voiced mostly above MIDI 62.

**Play.** At 136 BPM play 64/67/72/67 on eighth notes at velocities 80/66/96/71 with gates of 85–103 ms.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_mini` · `table_position=96` · `octave=0` · `semitone=0` · `fine=5` · `volume=0.17` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.49` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.44` · `resonance=18` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0038 | 0 | 0.154 | 0.14 | 0.055 |
| ENV 2 · `env1` | 0.0018 | 0 | 0.076 | 0 | 0.015 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+27` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+12` | `false` | None | `false` |
| `macro0` | `filter0.cutoff` | `+14` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Filter push | 28 | Darker ticking saw | Brighter pointed saw pluck |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 49 | `kParamMode=kSoftSat` · `kParamDrive=21` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=300` · `kParamGain1=-2.1` · `kParamFreq2=3780` · `kParamGain2=-1.2` |
| `fx2` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=18` · `kParamDelay=12` · `kParamWidth=72` |

A short filter decay leaves the end of each note dark enough for bright drums.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The sweep must read on quiet hits and stop behind the next event. At top Filter push listen for competition with the snare.

### Q03 Palm Harmonics

**Muted string-like pluck**. A stable string fundamental, a brief second harmonic and a small upper contact simulate a plucked string in a modest way. Per-note fine drift is limited to the quiet upper layer.

**In the mix.** Psykos and softer rap. Use as a close counter-rhythm behind guitars or to place small chord stabs between character notes.

**Play.** Alternate MIDI 57/64 then 60/67 at velocity 76 for 0.25 s. Try a 0.12 s palm-muted accent at velocity 95.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.43` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.16` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=4` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=0` · `fine=-4` · `volume=0` · `pan=9` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.57` · `resonance=10` · `drive=1` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B, C → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.0047 | 0 | 0.32 | 0.12 | 0.099 |
| ENV 2 · `env1` | 0.0015 | 0 | 0.11 | 0 | 0.029 |
| ENV 3 · `env2` | 0.0011 | 0 | 0.032 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+36` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+27` | `false` | None | `false` |
| `random1` | `oscillator2.fine` | `+6` | `true` | None | `false` |
| `velocity` | `filter0.cutoff` | `+14` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 49 | `kParamMode=kTapeSat` · `kParamDrive=24` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=280` · `kParamGain1=-2` · `kParamFreq2=2800` · `kParamGain2=-1.1` |
| `fx2` | `FXReverb` | 0 | 10 | `kParamType=kVintage` · `kParamSize=19` · `kParamDelay=12` · `kParamWidth=62` |

Light room and tape support the quiet chord while a warm upper-mid cut keeps it below guitars.

**Global.** `master_volume=0.42` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Check that the contact is short, the held tone reads as in tune and soft dyads retain spacing in mono.

### Q04 Wooden Notes

**Small melodic wood mallet**. A strong pitched tone has a short first upper partial and a tiny detuned top tap. Timbre changes mainly from damping and velocity.

**In the mix.** The Fool and sparse EXETER-like arrangements. Add a few notes to an existing arp, or use it for an unobtrusive answer in the lower end of the main melody’s range.

**Play.** Tap MIDI 60/65/67 at velocities 67/86/78 with 0.18 s gates. Try a two-note octave in the quieter verse.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.47` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=7` · `fine=12` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=5` · `fine=-21` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.66` · `resonance=12` · `drive=2` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, C → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.004 | 0 | 0.238 | 0.01 | 0.06 |
| ENV 2 · `env1` | 0.001 | 0 | 0.071 | 0 | 0.015 |
| ENV 3 · `env2` | 0.0008 | 0 | 0.025 | 0 | 0.009 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+33` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+26` | `false` | None | `false` |
| `velocity` | `oscillator0.volume` | `+13` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+9` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 49 | `kParamMode=kTapeSat` · `kParamDrive=18` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=500` · `kParamGain1=-1.7` · `kParamFreq2=3800` · `kParamGain2=-1.1` |
| `fx2` | `FXReverb` | 0 | 8 | `kParamType=kVintage` · `kParamSize=16` · `kParamDelay=9` · `kParamWidth=61` |

Let the pitched mallet decay in a close room and keep the strike short enough for accents.

**Global.** `master_volume=0.43` · `mono=false` · `poly_count=9` · `portamento_time=0`.

**Verify.** Confirm the center is recognizably tuned and the upper transient dies before the next hit. Check that the quiet octave does not become too percussive.

### Q05 Small Chime

**High bell support**. A thin, pitched bell that carries a short inharmonic overtone across the note attack, then settles into an unambiguous note.

**In the mix.** 333, Crest and brighter Red Light arrangements. Repeat one or two notes above a motif as a quiet upper layer and leave a gap at the main drum accents.

**Play.** Play MIDI 72→76→79 at velocity 67, with 0.19 s gates and 0.32 s between starts. Leave the last note for an extra 0.45 s.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.39` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=9` · `fine=23` · `volume=0` · `pan=8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=2` · `semitone=6` · `fine=-15` · `volume=0` · `pan=-8` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.7` · `resonance=10` · `drive=0` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, C → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.005 | 0 | 0.36 | 0.07 | 0.1 |
| ENV 2 · `env1` | 0.001 | 0 | 0.075 | 0 | 0.017 |
| ENV 3 · `env2` | 0.0015 | 0 | 0.037 | 0 | 0.013 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+33` | `false` | None | `false` |
| `env2` | `oscillator2.volume` | `+22` | `false` | None | `false` |
| `macro0` | `fx1.wet` | `+15` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Halo | 23 | Closer note ends | More room around the bell |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXEQ` | 0 | — | `kParamFreq1=650` · `kParamGain1=-1.8` · `kParamFreq2=7200` · `kParamGain2=-1.9` |
| `fx1` | `FXReverb` | 0 | 11 | `kParamType=kHall` · `kParamSize=29` · `kParamDelay=22` · `kParamWidth=80` |

Leave a controlled upper tail that tells the ear the arrangement opened up.

**Global.** `master_volume=0.41` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** Over a chord the immutable root should stay clearer than the attack partial. Reverb should show at phrase endings without a pitch cloud.

### Q06 Offbeat Pulse

**Soft pulse pluck for shuffled keys**. A hollow pulse tone has a short harmonic lip and a warm, dry tail. Velocity adds color on the subdivision accents.

**In the mix.** UK garage, PinkPantheress and the brighter side of Ripsquad. Play simple dyads between vocal phrases or a quiet offbeat single-note line.

**Play.** At 134 BPM play MIDI 62/69, then 65/72 as 92–115 ms dyads. Place the weak subdivision about 13–17 ms late in the audition.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=pwm` · `table_position=112` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.48` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=10` · `volume=0` · `pan=6` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=bend` · `warp_amount=0.19` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Off | `enabled=false` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.55` · `resonance=15` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A, B → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.006 | 0 | 0.19 | 0.13 | 0.063 |
| ENV 2 · `env1` | 0.0019 | 0 | 0.047 | 0 | 0.012 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+32` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+16` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 45 | `kParamMode=kSoftSat` · `kParamDrive=22` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=305` · `kParamGain1=-2.1` · `kParamFreq2=4750` · `kParamGain2=-1.2` |
| `fx2` | `FXChorus` | 0 | 10 | `kParamRate=0.25` · `kParamDepth=2.5` · `kParamDelay=6.7` · `kParamFeedback=4` · `kParamFilt=5300` |

The soft short chorus fattens the pulse slightly while timing and envelope keep weak subdivisions clean.

**Global.** `master_volume=0.44` · `mono=false` · `poly_count=8` · `portamento_time=0`.

**Verify.** The late hits should read as clear individual notes. At harder strikes the harmonic lip should stay under the louder percussion.

## Bass support

### B01 Clean Floor

**Supporting sine sub**. A plain, close sine bottom with a gentle entrance and small tape harmonics. There is one stable pitch center throughout the hold.

**In the mix.** Cloud rap, spacious melodic pop and airy breakdowns. Use this as your bottom voice where the 808 lane is resting. It is designed for a separate kick.

**Play.** Play MIDI 29/32/36 for 0.45–0.8 s at velocity 90. Try 140 ms taps around the dry kick and listen in mono.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.77` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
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
| ENV 1 · `env0` | 0.013 | 0 | 0.84 | 0.76 | 0.075 |

**LFOs.** None.

**Modulation matrix.** None.

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 41 | `kParamMode=kTapeSat` · `kParamDrive=19` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=240` · `kParamGain1=-1.8` · `kParamFreq2=1600` · `kParamGain2=-1.2` |

A quiet tape layer gives the root a little more audibility while keeping the sub clear.

**Global.** `master_volume=0.52` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check settled pitch, block-to-block level, note-off clicks, and low-frequency clarity with the kick. If small playback hides the pitch, use B02 rather than raise the sub excessively.

### B02 Round Triangle

**Rounded melodic bass**. A centered triangle carries the root with a low level of built-in odd harmonics. The low-pass opens slightly under accents and a short octave top falls away.

**In the mix.** Red Light, Icedancer and garage-pop. Use as a shorter pitched bass where the song has a kick but wants less transient than an 808.

**Play.** Play MIDI 31, 34 and 36 as 0.19–0.36 s gates at velocities 78/92/83. Leave at least a small gap after the last note before the kick.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=0` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=triangle` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.69` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.45` · `resonance=11` · `drive=3` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

B, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.009 | 0 | 0.39 | 0.44 | 0.062 |
| ENV 2 · `env1` | 0.003 | 0 | 0.116 | 0 | 0.027 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+24` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+13` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 48 | `kParamMode=kSoftSat` · `kParamDrive=25` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=250` · `kParamGain1=-1.5` · `kParamFreq2=1200` · `kParamGain2=0.85` |

A mild saturation edge supplies note reading without filling the backbeat range.

**Global.** `master_volume=0.49` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The shorter notes should be readable at low volume, and the octave lift should recede before the bass finishes.

### B03 Phone Shadow

**Midrange bass double**. A single narrow, lightly overdriven saw voice concentrates on harmonics above the sub. It makes an existing 808 pattern audible on smaller speakers.

**In the mix.** Cold Visions, darker club and distorted trap. Duplicate the existing bass MIDI and raise the copy by one octave if the input is MIDI 28–35. Keep this layer well below the vocal and the main bass. Listen for its level as a quiet trace.

**Play.** With a main bass on MIDI 31 and 34, audition the shadow at 43 and 46, each with a 0.34 s gate. Compare the bass with and without this layer at matched overall loudness.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Off | `enabled=false` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.56` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=bandpass_12` · `cutoff=0.48` · `resonance=22` · `drive=7` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.012 | 0 | 0.46 | 0.61 | 0.068 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `key_track` | `filter0.cutoff` | `+10` | `false` | None | `false` |
| `macro0` | `filter0.drive` | `+15` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Detail | 24 | Muted midrange trace | Stronger driven presence |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 44 | `kParamMode=kOverdrive` · `kParamDrive=31` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=180` · `kParamGain1=-4.2` · `kParamFreq2=2500` · `kParamGain2=-2.1` |

Bracketing harmonics keeps the quiet double above the sub and out of the strongest vocal band.

**Global.** `master_volume=0.39` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Check that it adds pitch clarity and leaves the main sub balance stable. Verify mono and compare on a small speaker.

### B04 Offbeat Current

**Club offbeat bass**. A saw plus sine body with a softened front. The bass takes a short time to fill its filter range and leaves gaps for four-on-the-floor kicks.

**In the mix.** Good Luck, Crest, and UV Steps. Use short offbeat gates or delayed entries when the kick sits on every beat.

**Play.** At 136 BPM audition MIDI 31 on the eighth-note offbeats with 120–145 ms gates. Compare with a longer 220 ms gate to hear the release under the kick.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.38` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` |
| 1 · B | Off | `enabled=false` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=saw` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.46` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_24` · `cutoff=0.49` · `resonance=17` · `drive=5` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.025 | 0 | 0.33 | 0.42 | 0.048 |
| ENV 2 · `env1` | 0.046 | 0 | 0.33 | 0.19 | 0.069 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `filter0.cutoff` | `+21` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+9` | `false` | None | `false` |
| `macro0` | `filter0.drive` | `+14` | `false` | None | `false` |

**Macros**

| Source | Name | Default 0–100 | At minimum | At maximum |
| --- | --- | --- | --- | --- |
| `macro0` | Current | 30 | Rounder filter opening | More drive as the offbeat fills out |

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 52 | `kParamMode=kSoftClip` · `kParamDrive=26` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=276` · `kParamGain1=-1.8` · `kParamFreq2=2030` · `kParamGain2=-1.1` |
| `fx2` | `FXComp` | 0 | 54 | `kParamThresh=0.48` · `kParamRatio=2.5` · `kParamAttack=13` · `kParamRelease=69` · `kParamMakeup=1` |

The rounded front and measured gate are the pocket. Saturation adds enough presence to hear the bass over a loud pad.

**Global.** `master_volume=0.49` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** Verify the intended gap to the following kick with the shorter gates. Keep the root centered and audible when the filtered saw opens.

### B05 Picked Floor

**Picked synth-bass for guitar arrangements**. A solid triangle and saw bass voice with a small high pick transient. Soft accents retain the pitch, and harder accents add a bit of amp-like edge.

**In the mix.** Psykos and post-punk-influenced rap. Use for the main bass line around MIDI 36–48 with a separate kick, under guitars and a quiet string pad.

**Play.** Try MIDI 40/43/45 and 40 with 0.24 s gates at velocities 75/91/83/104. Test with a low guitar part entering on the same subdivision.

**Compatibility.** Tier 1, schema-targeted.

**Oscillators**

| Physical slot | Engine | Settings |
| --- | --- | --- |
| 0 · A | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.25` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=master` · `warp_mode=bend` · `warp_amount=0.15` |
| 1 · B | Wavetable | `enabled=true` · `wavetable=analog_basic` · `table_position=0` · `octave=1` · `semitone=0` · `fine=3` · `volume=0` · `pan=0` · `unison=1` · `detune=0` · `filter_routing=filter` · `warp_mode=fold` · `warp_amount=0.22` |
| 2 · C | Off | `enabled=false` |
| 3 · Noise | Off | `enabled=false` |
| 4 · Sub | Sub | `enabled=true` · `sub_shape=triangle` · `octave=0` · `semitone=0` · `fine=0` · `volume=0.58` · `pan=0` · `filter_routing=filter` |

**Filters and routing**

| Filter index | Settings |
| --- | --- |
| 0 | `enabled=true` · `type=lowpass_12` · `cutoff=0.59` · `resonance=12` · `drive=4` · `stereo=50` · `wet=100` · `key_track=false` |
| 1 | `enabled=false` |

A → main FX rack.

B, Sub → Filter 1 → main FX rack.

**Envelopes**

| Envelope | Attack s | Hold s | Decay s | Sustain 0–1 | Release s |
| --- | --- | --- | --- | --- | --- |
| ENV 1 · `env0` | 0.008 | 0 | 0.45 | 0.55 | 0.064 |
| ENV 2 · `env1` | 0.0016 | 0 | 0.076 | 0 | 0.024 |

**LFOs.** None.

**Modulation matrix**

| Source | Destination | Amount | Bipolar | Aux source | Aux inverted |
| --- | --- | --- | --- | --- | --- |
| `env1` | `oscillator1.volume` | `+32` | `false` | None | `false` |
| `velocity` | `filter0.cutoff` | `+15` | `false` | None | `false` |
| `velocity` | `oscillator4.volume` | `+12` | `false` | None | `false` |

**Macros.** None.

**FX in serial rack order**

| Index | Type | Rack | Wet 0–100 | Parameters |
| --- | --- | --- | --- | --- |
| `fx0` | `FXDistortion` | 0 | 43 | `kParamMode=kDiode1` · `kParamDrive=30` |
| `fx1` | `FXEQ` | 0 | — | `kParamFreq1=320` · `kParamGain1=-2.6` · `kParamFreq2=2430` · `kParamGain2=1.1` |
| `fx2` | `FXComp` | 0 | 59 | `kParamThresh=0.44` · `kParamRatio=2.4` · `kParamAttack=12` · `kParamRelease=82` · `kParamMakeup=1` |

The short upper transient comes from a separate layer and the EQ leaves room for the guitar body.

**Global.** `master_volume=0.46` · `mono=true` · `poly_count=1` · `portamento_time=0`.

**Verify.** The harder note should sound picked rather than clipped away. Under guitars, the bass line remains legible without adding clouds of low mids.

