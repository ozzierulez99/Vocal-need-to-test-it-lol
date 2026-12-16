# Afterimage – Audition and Usage Notes

Audition instructions, kit BPMs and grids, macro ranges and resampling workflows, carried over from the source recipe books. Preset names below are the names in this pack. Only delivered presets are listed.

## 01 Signature Instruments

### How to use this bank

Start with a sound and a playing gesture. Use the build reference for units, asset paths and automation.

### 1 Build from an initialized preset

Load the named sources into the written slots. Enter filter routing, envelopes, the modulation matrix and effects in order. Set the starting macro values. Resolve unfamiliar aliases in the field and asset reference.

### 2 Play the written audition

Use the stated MIDI notes, velocity, note lengths and spacing. Compare taps, holds or overlaps where the recipe asks for them. Print recipes include separate instructions for the audio after rendering.

### 3 Set the working range

Listen at the starting macro value and at both ends. Set gain in context, check the mono sum where stereo movement matters, and check the patch with the intended chords, register or tempo.

### BUILD LABELS

#### Core

Uses standard oscillators, modulation and effects. Follow the recipe's audition to set final balance.

#### Conditional

Depends on an asset, arp shape, splitter or specific control. Start with the check on the recipe page.

#### Manual

Includes a Serum interface or audio-print workflow with a named source file.

The book provides patch settings and audition cues. Confirm the sound and control ranges in your Serum installation.

By role   A-Z   Build reference   05 / 89

---

**LEADS & HOOKS**   01 / 80

### Presets

#### Two Ways Home
`01 Signature Instruments/Leads & Hooks/Two Ways Home.SerumPreset`

Soft touches slide into the note from below. Firm touches approach it from above.

Repeat E4 (64) for 0.30 s at velocities 30, 62 and 112. Then hold E4 for 1 s at velocities 30 and 112 to check the end of each ornament. Play E4, G4, B4, A4 (64, 67, 71, 69) at velocities 32, 105, 41 and 110 to practice both approaches in a line.

Check opposite velocity weighting and a silent B/C sustain. The ±18 pitch depths are matrix amounts. Calibrate the audible glide toward unison at Lean 65, then check Lean 0 and 100.

*Macros:* **Lean** (default 65): 0 = Level accent only; 100 = Full pitch-approach depth

#### Late Cry
`01 Signature Instruments/Leads & Hooks/Late Cry.SerumPreset`

A legato slide settles before a fragile vibrato arrives on the longer notes.

At velocity 87, play D4, G4, A4 (62, 67, 69) as 0.14 s notes with 0.04 s gaps. Repeat with 0.025 s overlaps to bring in the glide. Hold C5 (72) for 1.50 s to hear the delayed vibrato. Compare Cry at 0, 54 and 100.

Verify porta_always=false. Detached notes should start at pitch and overlapping notes should glide. Confirm the delayed pitch LFO retriggers on detached notes. Check how it behaves through an overlap.

*Macros:* **Cry** (default 54): 0 = Steady pitch after the glide; 100 = Most audible held-note vibrato

#### Lullaby in Two Syllables
`01 Signature Instruments/Leads & Hooks/Lullaby in Two Syllables.SerumPreset`

Short notes stay rounded. Held notes open from an oo-like tone into an ah-like tone.

At velocity 87, tap D4 (62) for 0.10 s twice, then hold D4 for 1.05 s. Repeat on A4 (69) and E5 (76). The opening vowel should arrive on the held notes and stay open at the end of the curve.

Check the one-shot LFO and frame choice across the lead register. Tune the two passband regions by ear for two distinguishable vowel-like colors. The filter is a conventional band-pass and gives an impression of vowels.

*Macros:* **Mouth** (default 30): 0 = Gentle vowel emphasis; 100 = More pointed resonant vowels

#### Keyhole
`01 Signature Instruments/Leads & Hooks/Keyhole.SerumPreset`

A melody moves through one stationary, resonant window.

Play C4-G4-B4-G5 (60/67/71/79) at velocity 89 with 0.50 s holds and 0.17 s gaps. Return to C4 at the same velocity. Compare Slot at 0, 48 and 100 on the same phrase.

Verify the PWM selection supplies sufficiently strong harmonics across MIDI 60-79. Read back the fixed cutoff, disabled filter key tracking and the two active macro destinations. At default Slot 48 the color should remain in the same band as notes change. Check the lowest and highest audition notes for retained pitch at Slot 100, and check the noise level in rests and over quiet notes.

*Macros:* **Slot** (default 48): 0 = the dry pitch is easier to hear and the resonance is softer; 100 = the same stationary band is more prominent and nasal

#### Flare Through Fog
`01 Signature Instruments/Leads & Hooks/Flare Through Fog.SerumPreset`

Fog A soft octave appears only on the longer melody notes.

Play D4-F4-A4 (62/65/69), velocities 91/88/95, with 0.17 s gates and 0.10 s gaps. Then hold G4 (67), velocity 94, for 2.3 s and leave 1.9 s to hear the upper reflection.

Verify that the dying_sine frame at 31 produces a clearly pitched but subordinate octave, and that B is silent at base before ENV2 rises. Check short and sustained notes plus both FX in the stated order. At Flare 100, the octave should still leave the centered melody intelligible.

*Macros:* **Flare** (default 74): 0 = the octave layer stays quiet; 100 = it comes forward further on held notes, with the same rise time

#### Monolith to Mist
`01 Signature Instruments/Leads & Hooks/Monolith to Mist.SerumPreset`

A centered note grows into a glossy mist only when you hold it out.

Play four 0.11 s taps on A4-B4-E5-B4 (69, 71, 76, 71) at velocity 91, then hold E5 for 1.55 s. Release and repeat on A4. Compare the field at attack, 0.4 s, and full hold.

Confirm that both wet slots read back and that the monophonic modulation starts at the base wet values on each detached note. Check stereo growth and the previous tail across retriggers. Existing tails can change when the common wet level retriggers.

*Macros:* **Mist** (default 68): 0 = Close lead with a small residual room; 100 = Widest and longest held-note bloom

#### Sugar Static
`01 Signature Instruments/Leads & Hooks/Sugar Static.SerumPreset`

A clear sweet lead with a little fizz where the chorus copies meet.

At velocities 58 and 105, play C4-E4-G4-A4 (60, 64, 67, 69) in 0.16 s notes. Hold A5 (81) for 1.2 s. Compare the held note with Sparklers low and high at matched level.

Confirm the FX order and the diode mode. Gain-stage the two voices so gentle notes stay smooth and the brighter chorus peaks take on a light fizz. Check that the dry melody stays legible in mono.

*Macros:* **Sparklers** (default 29): 0 = Soft chorus and a trace of diode color; 100 = More fizz on the stronger peaks

#### Sugar Static - Mono Downsample
`01 Signature Instruments/Leads & Hooks/Sugar Static - Mono Downsample.SerumPreset`

Mono variation of Sugar Static: a dry rounded lead with a light downsampled grit on the stronger peaks.

At velocities 58 and 105, play C4-E4-G4-A4 (60, 64, 67, 69) in 0.16 s notes. Hold A5 (81) for 1.2 s. Compare the held note with Sparklers low and high at matched level.

Confirm the FX order and the diode mode. Gain-stage the two voices so gentle notes stay smooth and the brighter chorus peaks take on a light fizz. Check that the dry melody stays legible in mono.

*Macros:* **Pixel** (default 27)

#### Rerun
`01 Signature Instruments/Leads & Hooks/Rerun.SerumPreset`

A repeatable lead figure passes through rounded, hollow, and brighter colors on a slower clock.

Repeat E4, G4, A4, G4 (64, 67, 69, 67) four times at velocity 90. Use 0.14 s notes and 0.10 s gaps. Start the same figure again after a 0.35 s gap and listen for a different entry color.

Confirm the shared free LFO keeps moving between strikes and that the scanned frame region stays audible. Select a region with contrasting spectra while preserving comparable levels.

*Macros:* **Color drift** (default 68): 0 = One table position; 100 = Full scan range

#### Double Exposure
`01 Signature Instruments/Leads & Hooks/Double Exposure.SerumPreset`

Successive strikes trade a warm voice for a glassy double on the other side.

Play C4 (60) eight times at velocity 86 as detached 0.12 s notes. Repeat on E4-G4-A4-G4 (64, 67, 69, 67). After a 0.7 s rest repeat the line and note the new starting side.

Inspect note_on_alt on detached retriggers to establish its polarity and whether it resets after gaps. Verify opposing level changes and similar perceived loudness on the two states. Keep the layer pans narrow enough that either side carries the hook on its own.

#### Neon Hum
`01 Signature Instruments/Leads & Hooks/Neon Hum.SerumPreset`

A narrow, half-human hum with a steady pitch inside the moving vowel.

Play A3, C4, E4 (57, 60, 64) for 0.35 s each at velocity 83, then hold D5 (74) for 3.3 s. Compare the vowel at the center and extremes of the slow sweep.

Verify the formant alias resolves to FormantONE and confirm the actual response of cutoff, var, and filter wet. Retune in the intended register if the partial balance becomes harsh or the fundamental seems to vanish.

*Macros:* **Vowel** (default 52): 0 = Steady filter color; 100 = Clearly moving vowel

#### Zip Wire
`01 Signature Instruments/Plucks & Percussion/Zip Wire.SerumPreset`

A quick upward flick locks onto the played pitch.

Play D5-A4-F5 (74/69/77) at velocities 88/81/94 using 0.27 s holds and 0.13 s gaps. Repeat D5 twice with 0.095 s gates and 0.14 s gaps to confirm the flick retriggers on the same pitch.

Verify analog_mini at 118 and the negative pitch route at Wire 66. Listen for an upward arrival followed by the intended steady pitch on a long note, with a fresh flick on each trigger. Treat the matrix depth as a signed control value.

*Macros:* **Wire** (default 66): 0 = the pitched strike is straight; 100 = it starts lower and travels farther along the same short envelope

#### Cracked Pearl
`01 Signature Instruments/Plucks & Percussion/Cracked Pearl.SerumPreset`

A split stereo strike folds into a small centered pitch.

Hold A4 (69) at velocity 84 for 0.70 s, wait 0.35 s, then play C5-E5 (72/76) as two notes, velocities 91/86, each held 0.19 s with a 0.15 s gap. Compare the attack width and late decay in stereo and mono.

Verify B and C preserve their physical indices and match levels while their pans oppose. A at position 0 should remain audible after ENV2 reaches zero. Check the first strike at Fracture 100 in mono for output peaking or phase loss.

*Macros:* **Fracture** (default 73): 0 = only the centered voice sounds; 100 = the short side layers are most apparent and still die away on the same schedule

#### Window Bead
`01 Signature Instruments/Plucks & Percussion/Window Bead.SerumPreset`

A clear central pitch carries a thin, higher ring.

Play E5-G5-B5 (76/79/83), velocities 87/82/89, each with a 0.32 s hold and 0.19 s silence. On the final B5, hold 0.85 s before leaving 1.2 s to hear what remains.

Verify the smooth starting frame at position 0 and the intended interval on B. At Rim 57, the upper layer should read as a short ring around A, with no excessive peak on B5. Test mono and compare Rim 0, 57 and 100.

*Macros:* **Rim** (default 57): 0 = the main pitch and its room tail play alone; 100 = the high interval rings most clearly

#### Frost Sprinkles
`01 Signature Instruments/Plucks & Percussion/Frost Sprinkles.SerumPreset`

A glassy strike dusted with a short burst of frost crackle.

At velocity 83, play A3-C4-E4 (57, 60, 64) for 0.30 s. Repeat four times. Then tap E5 (76) at velocities 65 and 105. The pitched strike should remain clear with occasional audible crackle at its edge.

Confirm the factory Geiger source and inspect its behavior with repeated notes. Use the listed level envelope to gate it. If the starting noise window turns out sparse, adjust that envelope within the short attack region and recheck.

*Macros:* **Frost** (default 46): 0 = Glass and room alone; 100 = More audible crackle on the attack

#### Raindrop Roulette
`01 Signature Instruments/Plucks & Percussion/Raindrop Roulette.SerumPreset`

A steady droplet attack with adjustable variation in decay and octave glint.

Repeat D5 (74) sixteen times at velocity 85 with 0.15 s between onsets and 0.13 s holds. Compare Scratches at 0, 70 and 100, then play the same rhythm on D4 and A5.

Confirm flat repetition at Scratches 0 and per-note changes as it rises. Check the shortest hits for audibility, the longest for clean spacing and the octave glint in mono. Reduce either random depth independently if it takes focus from the ostinato.

*Macros:* **Scratches** (default 70): 0 = Fixed decay and glint; 100 = Widest range of ring length and glint

#### Spinning Coin
`01 Signature Instruments/Plucks & Percussion/Spinning Coin.SerumPreset`

A held pluck trembles faster as it dies, like a coin about to fall flat.

Tap F5 (77) for 0.13 s, then hold it for 1.18 s at the same velocity 90. Repeat on D5 (74). The tap should stay steady. Listen for the wobble to tighten on each hold.

Confirm a single pass in about 0.91 s and listen for the close cycles before the amp's 1.10 s decay reaches zero. Compare Spin at 0, 60 and 100 in stereo and mono. Keep enough level modulation for the quick cycles to read through the mono sum.

*Macros:* **Spin** (default 60): 0 = Straight crystal pluck; 100 = Most audible late wobble

#### Wind-Up Sprite
`01 Signature Instruments/Plucks & Percussion/Wind-Up Sprite.SerumPreset`

Two quick ticks, a hesitation, then a last small flick of the same pitch.

Hold E5 (76) at velocity 89 for 1.15 s, then tap it for 0.16 s. Repeat on B5 (83). Check that the late flick happens once on the hold and the next note starts back at the first tick.

Verify the Envelope LFO completes once and ends at zero. Check that neither a slow amplitude attack nor a cached fixture value swallows the first strike. Inspect close point spacing for clean articulation.

#### Needle Bloom
`01 Signature Instruments/Plucks & Percussion/Needle Bloom.SerumPreset`

The brightest part of the note arrives just after the initial tap.

Play E4-G4-B4 (64/67/71), velocities 88/95/84, with 0.30 s gates and 0.22 s gaps. Repeat G4, velocity 95, with a 0.035 s gate, then leave 1.5 s clear to compare the shortened sweep and tail.

Verify that a Sub-only voice reaches Filter 1 and that the passband remains audible across MIDI 64-71 at the base and at the envelope peak. Compare the 35 ms and 300 ms taps to check that the bright flash comes from the delayed envelope peak. Check Point 100 for excessive ringing or significant loss of pitch definition.

*Macros:* **Point** (default 33): 0 = the moving passband has a softer edge; 100 = the flash has a more focused, nasal emphasis

#### Salt Fuse
`01 Signature Instruments/Plucks & Percussion/Salt Fuse.SerumPreset`

The pitch burns off first, leaving a short, unpitched scrape.

Play G4 (67), velocity 90, for 0.32 s, leave 0.36 s and repeat the same note with a 0.045 s gate. Finish with Bb4-G4 (70 then 67), velocities 94/86, holding each 0.28 s with a 0.20 s gap.

Verify acid position 80 yields a pitched attack with the high-pass active, and confirm that oscillator3.volume drives the Noise slot's shared module level. Check that the two zero base volumes still allow the envelope-driven peaks. At Scrape 68 the scrape should peak after pitch decay, stay subordinate to the first strike, and shorten audibly on the 45 ms hit.

*Macros:* **Scrape** (default 68): 0 = the pitched tick stands alone; 100 = the short spray of noise is more apparent and its timing is the same

#### Tin Rim
`01 Signature Instruments/Plucks & Percussion/Tin Rim.SerumPreset`

A fixed dry tick picks up a short metallic ring on accented hits.

At 120 BPM, play sixteen C4 (60) sixteenths with 0.08 s gates. Use velocity 46 throughout except steps 5 and 13 at velocity 108. Then move one accent to G4 (67) and compare the ring.

Confirm the Basic Shapes frame is sine. Set the Pink contact to a short, clear tick and trim the high partial at +27 if it dominates. The full tail should clear in roughly 100 ms and the accent should come from the ring, with a consistent tick from soft to hard strikes.

#### Kitchen Table Duet
`01 Signature Instruments/Keys & Chords/Kitchen Table Duet.SerumPreset`

Light touches carry a warm reed. Accented notes ring like a bright tine.

Hold D4 (62) for 0.65 s at velocities 35, 72, and 112. Then strike G3-D4-B4 (55, 62, 71) together at velocities 38, 44, and 112. The top note should ring out and clear while the low reeds keep sounding.

Inspect both layer levels at soft, medium, and hard velocity. The bipolar tine decay should pull the tine to silence after its strike, including at velocity 127. Keep the reed clearly audible at soft velocities.

#### Hush Contact
`01 Signature Instruments/Keys & Chords/Hush Contact.SerumPreset`

Soft strikes stay bright. Hard strikes get darker and fuller.

Play G4 (67) at velocities 44, 80, and 114, each for 0.65 s with 0.23 s between notes. Repeat with G3-D4-A4 (55/62/69) at velocities 51/109/57 for 0.90 s.

Verify that position 76 has enough upper harmonics for the cutoff change, and compare soft and hard strikes at the same pitch. At Window 0 confirm the hardest strike still has a strong pitch center, and at Window 100 confirm the soft strike still has room to open.

*Macros:* **Window** (default 19): 0 = the entire velocity range has a darker ceiling; 100 = extra filter opening reveals more of the upper tone at every velocity

#### Heavy Heart Soft Hand
`01 Signature Instruments/Keys & Chords/Heavy Heart Soft Hand.SerumPreset`

Soft chords linger in warm shade. A hard touch makes a short, bright stab.

Play A3-C4-E4 (57, 60, 64) at velocities 40, 77, and 116 for equal 0.50 s holds. Then make only the E4 velocity 113. The high accent should answer brightly while the lower notes linger.

Check both held and released behavior across velocity, including the high-velocity sustain floor. Balance the time routes so accented notes remain fully articulated and soft taps leave a usable tail.

#### Felt Relay
`01 Signature Instruments/Keys & Chords/Felt Relay.SerumPreset`

A low wooden knock falls away, exposing a soft sustained note.

Play E4 (64) at velocity 67 for 1.25 s, leave 0.35 s, then play E4 at velocity 105 for 1.25 s. Finish with B4-E5 (71/76) at velocity 76 for 0.75 s.

Confirm the soft oscillator contribution at position 0 and that fold gives B enough edge to read as a separate strike. Check that B hits at Hammer 69 and becomes inaudible on the held note, including at Hammer 100. Compare the two velocities for a brighter, firmer high-velocity attack.

*Macros:* **Hammer** (default 69): 0 = the upper note plays alone; 100 = the low strike is much more prominent while its decay stays short

#### Thumbprint
`01 Signature Instruments/Keys & Chords/Thumbprint.SerumPreset`

A dry contact tick precedes the fully formed pitched note.

Play E4 (64), velocity 83, for 0.8 s, then leave 0.28 s. Play E4-G4-B4 (64/67/71) at velocities 83/91/86 with 0.11 s holds and 0.055 s gaps. The contact should remain legible in the run.

Check zero base levels and envelope-controlled signal from both slots. The Pink contact should be audible before the main pitch at Touch 64 and remain quieter than the body. Listen to successive attacks for unintended clicks or a noise pulse that masks pitch.

*Macros:* **Touch** (default 64): 0 = the pitched body fades in cleanly; 100 = the early wooden contact is clearer in a fast run

#### Glass With Fingerprints
`01 Signature Instruments/Keys & Chords/Glass With Fingerprints.SerumPreset`

Glass FM-style keys with a small, dry pulse edge at the same pitch.

Play A3-C4-E4 (57, 60, 64) at velocity 74 for 0.8 s, then E4-G4-B4 (64, 67, 71) at velocity 96 for 0.45 s. Compare Grain at 0 and 100 with loudness matched.

Check that the PWM Juno frame has the narrow pulse color. The pulse should add a tactile edge without taking over the initial key strike or causing a large level jump.

*Macros:* **Grain** (default 34): 0 = FM-style body alone; 100 = Papery pulse clearly audible

#### Tinsel Piano
`01 Signature Instruments/Keys & Chords/Tinsel Piano.SerumPreset`

A grounded piano chord with a brief, brittle glint above it.

Play A3-C4-E4 (57, 60, 64) and F3-A3-C4 (53, 57, 60) at velocity 78, then repeat at 104. Hold for 0.8 s. Check the chord position after the short glint disappears.

Verify the Baby Grand SFZ and sample zones. Confirm that its articulation survives the shared amp and voice filter. Check the quantized wave across octave-high notes and back off its level or warp if it masks the hammer strike.

*Macros:* **Tinsel** (default 46): 0 = Grand piano with a minimal upper trace; 100 = More obvious digital glint

#### Bent Photograph
`01 Signature Instruments/Keys & Chords/Bent Photograph.SerumPreset`

An accented voice gets an aching, slightly flat double while the chord keeps its pitch center.

Hold A3-C4-E4 (57, 60, 64) at velocities 62, 62, and 110. Repeat with velocity 110 on C4 and all other velocities at 62. Listen for the ache to follow the accented note.

Check that the low and medium velocities stay close to unison and that the main oscillator stays at the played pitch. Compare mono and stereo at Ache 100 and keep the double below the stable body.

*Macros:* **Ache** (default 54): 0 = Doubled color in tune; 100 = Most audible flat accent

#### Loose Carbon
`01 Signature Instruments/Keys & Chords/Loose Carbon.SerumPreset`

Two pitches rub at the onset and gradually settle to a near-unison.

Hold A4 (69) at velocity 84 for 1.8 s. After 0.40 s of silence, play A4 twice at velocity 84 with 0.20 s holds and 0.16 s gaps. The short notes should keep more of the unsettled attack.

Verify the negative fine route acts only on B and returns to the written base as ENV2 decays. Listen for a clear slowdown in beating on the held A4 at Slip 63. Compare several retriggers and check that the settled sound remains audible in mono. Initial oscillator phase uses the fixture state.

*Macros:* **Slip** (default 63): 0 = there is a stable near-unison; 100 = B starts farther below A and takes the same envelope contour back toward it

#### Home Video Snag
`01 Signature Instruments/Keys & Chords/Home Video Snag.SerumPreset`

Dry toy keys stay steady on taps and briefly sag like a tape snag on a long note.

At velocity 91, play E4, G4, B4 (64, 67, 71) for 0.12 s each, then hold E5 (76) for 1.35 s. Repeat with Snag at 0 and 100. The long note should dip and recover once.

Check retriggered one-shot timing with both taps and holds. The fine-pitch route sets an approximate sag. Confirm the long note returns to the same pitch before key-up.

*Macros:* **Snag** (default 57): 0 = Steady keys; 100 = Deeper sag and darkening

#### Floor Dial
`01 Signature Instruments/Keys & Chords/Floor Dial.SerumPreset`

The same touch yields a rounded reed low down and a higher, brighter chime up the keyboard.

Play C2, C4, C6 and C4 (36/60/84/60), each at velocity 88 for 0.85 s with a 0.20 s gap. Then hold C3-C5 (48/72) at the same velocity for 1 s. Match your playing velocity so the change comes from register.

Confirm the actual unipolar key_track direction and effective excursion over MIDI 36-84. Compare the layer balance at identical velocity, including Sub audibility at C2, both layers at C4 and the folded WT at C6. Verify that Filter 1 stays open enough to pass the octave-up overtone layer at the high end and that neither layer pins at an endpoint across the audition range.

#### The Top Note Leaves
`01 Signature Instruments/Keys & Chords/The Top Note Leaves.SerumPreset`

A high note sings at the front of a voicing, then melts into the lower notes while the keys stay down.

Hold G2-D3-A4-E5 (43, 50, 69, 76) at velocity 86 for 1.70 s. Revoice A4 (69) as A3 (57) and repeat. Check upper-note levels before and after 0.7 s while the chord is still held.

Read back both key-track routes and compare level over time at G2, A3, and E5. Shape the tracked range to keep the upper register audible on attack and clear the arrangement during the hold.

#### Paper Wings
`01 Signature Instruments/Keys & Chords/Paper Wings.SerumPreset`

The bass of a voicing lands first. The high notes rise in like bowed glass.

Press G2-D3-B4-E5 (43, 50, 71, 76) together at velocity 83 for 1.4 s. Compare the onset with a uniform G3-B3-D4 (55, 59, 62) triad. On the wide chord, the high notes should feel like a small gentle roll.

Verify the key-track polarity and actual attack durations on the four audition notes. The normalized matrix depth is a starting value. Calibrate to retain a prompt low onset and a short, playable high-note swell across the stated register.

#### Farewell Chime
`01 Signature Instruments/Keys & Chords/Farewell Chime.SerumPreset`

A soft sustained note answers with a quiet octave chime when the key lifts.

At velocity 79, hold A3-E4-B4 (57, 64, 71) for 0.85 s. Release the notes one by one with 0.20 s between lifts. Repeat with a 0.09 s tap on E4 (64). The upper chime should follow key-up and stay discreet.

Verify that the fast secondary attack mutes the upper layer before the amp comes forward. At both Answer extremes confirm the chime remains quiet while held and emerges before the amp release falls too far.

*Macros:* **Answer** (default 32): 0 = Small octave glint; 100 = Forward key-up chime

#### Half-Smile
`01 Signature Instruments/Keys & Chords/Half-Smile.SerumPreset`

A bright upper third quietly turns minor above an unchanging root.

Tap A3 (57) twice at velocity 85 for 0.18 s, then hold A3 for 2 s. Repeat on E4 (64). Listen for C-sharp turning into C over A, with the A remaining steady.

Verify the octave and static semitone values for both thirds. Check that the opposing envelope routes trade the thirds, with only a quiet overlap and no lingering major third at full sustain.

#### Summer Through a Screen Door
`01 Signature Instruments/Keys & Chords/Summer Through a Screen Door.SerumPreset`

A bright, dry organ with a slow metallic reflection moving through it.

Alternate A3-C4-E4 (57, 60, 64) and F3-A3-C4 (53, 57, 60) at velocity 86. Hold each for 1.7 s. Compare Screen at 0, 26, and 100, then sum to mono.

Check that the flanger runs slowly at the written nominal rate. Listen for ringing or level loss in mono and at Screen 100, and keep the steady organ as the loudest part.

*Macros:* **Screen** (default 26): 0 = Mostly direct; 100 = More moving metal

#### Moth Clock
`01 Signature Instruments/Keys & Chords/Moth Clock.SerumPreset`

Same-register pairs swell slowly down low and tremble more quickly up high.

Hold A3 (57), A4 (69), and A5 (81) for 2.1 s each at velocity 91. Then alternate those notes with slight overlap. Compare Wings at 20 and 100, keeping the brighter voice below the center.

Check static fine readback and audible speed across octaves. A constant cents offset gives a wider Hz separation in the higher octave. The initial phase and exact timing of the first beat follow the initialized oscillator behavior.

*Macros:* **Wings** (default 39): 0 = Gentle beat depth; 100 = Stronger interference and movement

#### Car Window
`01 Signature Instruments/Keys & Chords/Car Window.SerumPreset`

A dull tap opens into glass when the note lasts long enough.

Play C5 (72) at velocity 85 for 0.065 s, wait 0.30 s, then hold the same note for 1.3 s. Finish with A4-E5 (69/76) at velocity 85 for 0.60 s.

Verify position 0 gives a rounded starting tone and the fold introduces a clear new brightness by the 330 ms envelope peak. The 65 ms gate should stay mostly dull. At Glass 100 check the high dyad for excess level or brittle upper partials.

*Macros:* **Glass** (default 76): 0 = the filter still opens, with a gentler change in harmonics; 100 = the opened sound has a sharper folded edge

#### Ink Bite
`01 Signature Instruments/Keys & Chords/Ink Bite.SerumPreset`

A harder strike catches and rasps before settling into the note.

Play A4 (69) at velocities 42, 80 and 116, holding each for 0.65 s with 0.18 s gaps. Then play A3-E4-C5 (57/64/72) at velocity 99 for 0.25 s.

Confirm an audible starting wave at pwm 96 and that velocity changes the primary sync amount. Verify fx0.wet resolves to the distortion insert's wet control. At velocity 116 and Grain 100, listen for a retained pitch center and check chord peaks with the FX active.

*Macros:* **Grain** (default 24): 0 = the hard hits still rasp from oscillator sync, with the lowest saturation blend; 100 = the outer distortion becomes more apparent on both single notes and voicings

#### The Last Copy
`01 Signature Instruments/Keys & Chords/The Last Copy.SerumPreset`

A clean chord takes on a fine digital grain as it fades.

Hold D3-A3-E4 (50, 57, 64) at velocity 86 for 1.05 s. Rest 0.7 s and repeat on A3-C4-G4 (57, 60, 67). Compare the start and last audible third of each sound.

Confirm the quantize lane is effectively clean at the start and becomes audible before the amp reaches silence. Check Archive at 100 for excess fizz at the strike and rebalance the full-depth envelope against the static warp if required.

*Macros:* **Archive** (default 25): 0 = Fine grain on the edge; 100 = Coarser digital decay

#### Shatter and Settle
`01 Signature Instruments/Keys & Chords/Shatter and Settle.SerumPreset`

A chord cracks at the front, then settles into a dark, soft hold.

At velocity 91, hold G3-D4-B4 (55, 62, 71) for 1.30 s. Repeat as three 0.14 s stabs, then hold E4 (64) alone. The crack should be strongest up front and leave a soft continuous tone behind.

Read both warp mode and amount lanes and their matrix routes. Verify that the rising LP warp darkens the actual selected mode. Keep the voice filter open enough during audition to distinguish the two warp movements.

#### Stairwell Upright
`01 Signature Instruments/Keys & Chords/Stairwell Upright.SerumPreset`

Repeated short keys build a stairwell tail behind a clear direct strike.

Play D4 (62), velocity 84, for 0.12 s and leave 2.5 s. Then play six D4 hits at velocity 84 with 0.09 s holds and 0.14 s gaps, followed by F4-A4 (65/69) at velocity 80 for 0.52 s. Leave 3 s.

Confirm position 36 reads as a soft pitched key. Confirm fx0.wet resolves to the hall and that repeated strikes build visibly and audibly more tail than one isolated hit without blurring the final dyad at the default Room value.

*Macros:* **Room** (default 38): 0 = the room is small in the mix and still catches the phrase; 100 = the repeats leave a substantially more audible halo

#### Black Ice
`01 Signature Instruments/Bass & Subs/Black Ice.SerumPreset`

A fast two-part pitch scoop reads like a kick before the bass locks to pitch.

Play D1 (26), velocity 100, for 0.80 s, leave 0.20 s, then play D1-F1-A1 (26/29/33) with 0.19 s gates and 0.14 s gaps, velocities 100/92/96.

Verify both routes resolve to the Sub slot's shared pitch. At Skid 66 confirm the first part goes above, then below, then returns to the requested pitch, with no claim about the exact interval or milliseconds in audio. Check that D1 retains a stable centered fundamental through the low-pass once the transient is over.

*Macros:* **Skid** (default 66): 0 = pitch stays fixed and the amp retains a percussive start; 100 = the two-part scoop is deeper

#### Low Battery
`01 Signature Instruments/Bass & Subs/Low Battery.SerumPreset`

The dirty upper register decays while the low fundamental holds steady.

Hold E1 (28), velocity 98, for 1.8 s. Release for 0.24 s, then hit E1 twice at velocity 98 with 0.15 s gates and 0.13 s gaps. Finish on A1 (33), velocity 92, for 1.4 s.

Verify acid at 103 and confirm that its octave-up color is audible early through the LP. At Wear 0 compare the late Sub to the same portion at Wear 100. Check the fundamental stays centered and consistent and that mono note changes reset the grit without a click.

*Macros:* **Wear** (default 70): 0 = the bass keeps its simple Sub shape and a small filter opening; 100 = the midrange tear leads the strike

#### Sighing Sub
`01 Signature Instruments/Bass & Subs/Sighing Sub.SerumPreset`

Low notes sit thick and warm. Upper turnarounds clear into something more fragile.

Play E1-B1-E2-B2 (28, 35, 40, 47) at velocity 93, 0.36 s per note, with 0.035 s overlaps. Then repeat the notes detached. Compare low-note weight and how the last two notes clear.

Check glide when the notes overlap and evaluate the distortion and low end at E1 and B2. Verify the pulse-sub level route and the negative warp slope across the intended bass register.

#### Seafloor Brass
`01 Signature Instruments/Bass & Subs/Seafloor Brass.SerumPreset`

A solid bass with an upper-mid vowel from a resonant Moog-style low-pass.

Play A1, E2, G2, D3 (33, 40, 43, 50) at velocity 92 for 0.65 s each. Verify the ring on A1 first and then check the rest of the phrase. Compare the tone with and without external low-frequency monitoring during audition.

Use the stated cutoff as a normalized start. Set the peak near a useful upper harmonic of A1 by audition and verify the written key-tracking route across the range. Exact harmonic alignment depends on the installed cutoff curve and modulation scaling.

*Macros:* **Brass** (default 25): 0 = Rounded, lower resonance; 100 = More pronounced upper ring

#### Undertow Bass
`01 Signature Instruments/Bass & Subs/Undertow Bass.SerumPreset`

A warm root and a thin octave voice trade emphasis under a steady bass note.

Hold E2 (40) for 3.4 s at velocity 93. Follow with 1.8 s on A1 (33). Compare Undertow at 0, 60, and 100. The pulse should move between registers while the root remains present.

Verify shared free-running level movement and compare peak and minimum low-end level at Undertow 100. The rate is nominal free time. Audition against the intended drums before deciding whether it needs tempo sync.

*Macros:* **Undertow** (default 60): 0 = Steady rounded root; 100 = Deepest root-to-octave exchange

#### The Bass Leaves a Shadow
`01 Signature Instruments/Bass & Subs/The Bass Leaves a Shadow.SerumPreset`

A short low note leaves a faint upper fifth hanging into the next bass note.

At velocity 90 play A1, F1, C2, G1 (33, 29, 36, 31) for 0.22 s each with 0.29 s onset spacing. Then test on 0.70 s notes with gaps. Check the upper fifths against the next root.

Confirm the root clears before the overlap and that the quiet fifth is pitched an octave and a fifth above each input. Check summed tail level with repeated notes and common chord changes.

*Macros:* **Shadow** (default 34): 0 = Trace upper fifth; 100 = Clearly audible upper passing tone

#### Subway Glass
`01 Signature Instruments/Bass & Subs/Subway Glass.SerumPreset`

A centered low note with a cold reverb that hangs only around its upper harmonics.

At velocity 92, hold A1 (33) for 0.8 s, then play A1-E2-G2 (33, 40, 43) with short gaps. Also try A2-E3 (45, 52) as an open dyad. Compare bass-band mono and stereo with the high-band processors bypassed during verification.

Verify actual low/high branch order and crossover response. Check that chorus and reverb only receive the high band and that low notes stay centered. Listen for low-frequency leakage from crossover slopes or low-mid buildup at the return.

#### Wrong Staircase
`01 Signature Instruments/Rhythm & Echoes/Wrong Staircase.SerumPreset`

An eight-note contour has a five-step accent that crosses the bar line.

At 120 BPM in 4/4, trigger D3 (50) on beat 1 at velocity 86. Hold six bars (12 s) to hear the full cycle and its restart, then release for one beat and repeat on E3 (52). Listen for accents on zero-based steps 0, 5, 10 and 15, then 20 after the bar line.

Verify digital_fm at 41 in the full trigger-transposed range. Check that Pattern mode loads, the intended 80 note events read back at 0.25-beat intervals, notes 0/5/10/15/20 have the written raised offsets and longer lengths, and step 79 ends at beat coordinate 20.0 without adding a gap before the loop. Check playback at 120 BPM and another tempo. Confirm the loop boundary by listening through the end of bar five.

#### Wrong Staircase - Free-Time Pulse
`01 Signature Instruments/Rhythm & Echoes/Wrong Staircase - Free-Time Pulse.SerumPreset`

The single held pitch keeps an approximate five-pulse accent cycle. This version plays a fixed pitch at a free rate.

At 120 BPM in 4/4, trigger D3 (50) on beat 1 at velocity 86. Hold six bars (12 s) to hear the full cycle and its restart, then release for one beat and repeat on E3 (52). Listen for accents on zero-based steps 0, 5, 10 and 15, then 20 after the bar line.

Verify digital_fm at 41 in the full trigger-transposed range. Check that Pattern mode loads, the intended 80 note events read back at 0.25-beat intervals, notes 0/5/10/15/20 have the written raised offsets and longer lengths, and step 79 ends at beat coordinate 20.0 without adding a gap before the loop. Check playback at 120 BPM and another tempo. Confirm the loop boundary by listening through the end of bar five.

#### Signal Lantern
`01 Signature Instruments/Rhythm & Echoes/Signal Lantern.SerumPreset`

A higher three-note melody flashes out of the middle of a quieter ostinato.

At 120 BPM in 4/4, hold E3 (52) on beat 1 at velocity 87 for four bars (8 s). The three flashes, if triggered from E3, are E4-G4-B4 (64/67/71) at zero-based steps 3, 7 and 11. Release, leave one beat, then repeat on A3 (57).

Confirm the starting frame is pitched and that the higher offsets read as a brighter band with more fold and filter opening. Verify all 16 Pattern events, their lengths and the three intervals from a held root in readback and playback. Check the last step fills the end of beat 4, and verify the small reverb doesn't obscure the flashes.

#### Signal Lantern - Free-Time Pulse
`01 Signature Instruments/Rhythm & Echoes/Signal Lantern - Free-Time Pulse.SerumPreset`

This version plays eight pulses per cycle at one pitch and a free rate.

At 120 BPM in 4/4, hold E3 (52) on beat 1 at velocity 87 for four bars (8 s). The three flashes, if triggered from E3, are E4-G4-B4 (64/67/71) at zero-based steps 3, 7 and 11. Release, leave one beat, then repeat on A3 (57).

Confirm the starting frame is pitched and that the higher offsets read as a brighter band with more fold and filter opening. Verify all 16 Pattern events, their lengths and the three intervals from a held root in readback and playback. Check the last step fills the end of beat 4, and verify the small reverb doesn't obscure the flashes.

#### Folded Voicing
`01 Signature Instruments/Rhythm & Echoes/Folded Voicing.SerumPreset`

The outer notes of a held chord open the figure before the inner voices.

At 120 BPM, hold C4-E4-G4-D5 (60/64/67/74) at velocity 86 for two bars. Rest one beat, replace D5 with B4 (71) and repeat. Listen for the outer pair first.

Check the starting extreme and outside-in order. Verify sixteenth-note spacing at 120 BPM and a second tempo. Make sure fm_piano at 46 keeps both voicings legible.

*Macros:* **Focus** (default 32): 0 = the steps are softer at the filter edge; 100 = each note has a sharper outline while playback order stays the same

#### Glass Thumb
`01 Signature Instruments/Rhythm & Echoes/Glass Thumb.SerumPreset`

An alternating low anchor with small high icicles around it.

At 120 BPM in 4/4, hold C3-G3-E4 (48, 55, 64) at velocity 86 for two bars. Repeat with C3-A3-E4 (48, 57, 64). Log the generated pitch order and check that the low anchor keeps recurring clearly.

Check that ThumbUp produces the recurring low anchor at the intended rate. Listen at 120 BPM and a second tempo. If the native voicing order differs, use the MIDI figure below.

#### Borrowed Reel
`01 Signature Instruments/Rhythm & Echoes/Borrowed Reel.SerumPreset`

A sustained chord breaks into a repeating burst, double cut and gap over a continuous undertone.

Hold D3-A3-E4 (50/57/64), velocity 91, for 3.5 s. Leave 0.35 s of silence and hit the same chord at velocity 91 for 0.95 s. The restarted chord should begin from the first accent.

Check that analog_warm at 96 reads back and gives an audible harmonic layer behind the LP. Confirm that Retrig resets per note and that the floor stays pitched while the WT accents remain distinct at macro 12. The fixed-time contour gives up automatic grid alignment. The repeating amplitude and cutoff pattern supplies the chopped effect using stock oscillators.

*Macros:* **Fill** (default 12): 0 = the gaps expose the triangle most clearly; 100 = the volume offset lets the WT remain plainly audible in the gaps while retaining the accents

#### Postcard With a Crease
`01 Signature Instruments/Rhythm & Echoes/Postcard With a Crease.SerumPreset`

A sweet dry phrase catches and fuzzes where it overlaps its own echo.

At velocity 88, play C4 (60) alone for 0.10 s. After a full rest, play C4 then E4 (64) with 0.158 s between onsets. Repeat with 0.218 s spacing. Keep both gates at 0.10 s. Set Push so the 0.158 s overlap roughens and the other takes stay mostly clean.

Read back both 0.158 s delay times and delay-before-clip order. Sweep Push around 25 at the same playback level. If the solo hit roughens too early, lower clip drive or pre-clip level. If the overlap is hard to hear with a clean solo, raise the delay return a little and repeat the three takes. Save the calibrated Push value with the preset.

*Macros:* **Push** (default 25): 0 = Cleanest isolated strike; 100 = Most grain on dry/echo overlaps

#### Two Open Windows
`01 Signature Instruments/Rhythm & Echoes/Two Open Windows.SerumPreset`

A centered pluck throws two echoes that arrive at different times on the left and right.

Play D4 (62) and A4 (69) for 0.10 s each at velocity 93 with 0.52 s between onsets. Repeat twice and compare wide stereo and mono. There should be two clearly staggered early repeats and a tidy decay.

Verify the installed transport writes native Boolean false for tempo sync, and read back the two separate times. Listen to the initialized delay behavior and confirm the two early echoes. Link, offset, and delay mode follow the verified fixture.

*Macros:* **Windows** (default 47): 0 = Dry-forward pluck; 100 = Echoes share the foreground

#### The Pool After Closing
`01 Signature Instruments/Rhythm & Echoes/The Pool After Closing.SerumPreset`

A short chord lands close, followed by the sound of a much larger room in the gap.

At velocity 87, alternate G3-D4-B4 (55, 62, 71) and E3-B3-G4 (52, 59, 67). Use 0.085 s key holds and 0.54 s onset spacing. The direct chord and later wash should be perceptually distinct.

Check predelay readback in ms and listen for a discrete gap at the default Water value. The effect is in free time. Check the intended tempo and adjust the fixed predelay at the compiler stage if a different gap is requested.

*Macros:* **Water** (default 33): 0 = Light hall; 100 = Foreground reverb return

#### Melted Tail
`01 Signature Instruments/Rhythm & Echoes/Melted Tail.SerumPreset`

A firm little note with dark echoes whose edges keep drifting.

At velocity 87, play G4 (67) for 0.11 s and leave 0.95 s of silence. Repeat on E4 (64), then play G4-A4-E4 (67, 69, 64) with 0.44 s onset spacing. Check the first dry pitch and the last clearly audible repeat.

Verify delay runs in free time and the chorus follows it in the main rack. Keep the chorus mix low enough that the dry onset stays distinct. This design uses a steady wet mix so a new note does not reset the chorus depth over earlier echoes.

*Macros:* **Melt** (default 39): 0 = Faint chorus around the echoes; 100 = More apparent bend on attack and tail

#### Last Light Upstairs
`01 Signature Instruments/Pads & Atmospheres/Last Light Upstairs.SerumPreset`

Upstairs The low chord tones clear first on release while the upper notes keep singing.

Hold G2-D3-Bb4-G5 (43/50/70/79), velocity 84, for 2 s and release all notes together. Then test G2 and G5 separately at the same velocity and duration.

Read back the supported env0.release destination with bipolar key tracking. Compare simultaneous note-offs and single-note decays at MIDI 43 and 79. Confirm that the low register releases cleanly without a click, the upper register lingers, and the tested low release range avoids a hard clamp. Release-time scaling and the key-track center remain installation checks. The dry output makes the contrast audible without a shared reverb tail.

#### Near End of the Hall
`01 Signature Instruments/Pads & Atmospheres/Near End of the Hall.SerumPreset`

One macro carries a held chord from close and direct to the far end of the same room.

At the starting value, play A3-E4-B4 (57/64/71), velocity 84, for 3 s and leave 2.5 s. Repeat the chord at Distance 0 and 100. Then hold for 6 s and sweep Distance from 0 to 100 over the middle 3 s.

Confirm analog_warm at 64 stays audible through the dark endpoint. Check that fx0.wet resolves to the hall insert. At 0, 38 and 100 listen for progressive distance with the chord still legible, and compare peak and perceived level. The oscillator gain offsets some loss as the filter closes, with final loudness and mono balance to be checked in Serum.

*Macros:* **Distance** (default 38): 0 = the chord is bright and close with a small hall contribution; 100 = it is much softer at the top and mostly carried by the space

#### Stone Under Silk
`01 Signature Instruments/Pads & Atmospheres/Stone Under Silk.SerumPreset`

One macro darkens a chord and gives it a denser, folded inner tone.

Hold F3-C4-G4 (53, 60, 67) at velocity 84. Sweep Stone from 0 to 100 over 2.5 s and back over 2.5 s. Repeat on A3-E4-B4 (57, 64, 71).

Compare the three macro positions at matched listening level. Listen for darker color with more inner grain at the top, with the harmony still clear. Check that the closed cutoff retains the harmony in the low voicing.

*Macros:* **Stone** (default 18): 0 = Airy, near-clean chord; 100 = Darker, densely folded body

#### Hollow Sun
`01 Signature Instruments/Pads & Atmospheres/Hollow Sun.SerumPreset`

A deep center and slowly drifting high light with relatively little harmonic energy in between.

Hold D3-A3-E4 (50, 57, 64) at velocity 82 for 7 s. Repeat on A2-E3-B3 (45, 52, 59). Compare Orbit off and on, then audition beneath a vocal at arrangement level.

Generate and load all four frames. Check fundamental level, audible spectral movement and space for a vocal at the intended register and voicing.

*Macros:* **Orbit** (default 75): 0 = Static partial cluster; 100 = Broad sweep across the upper clusters

#### Breathe-In Halo
`01 Signature Instruments/Pads & Atmospheres/Breathe-In Halo.SerumPreset`

A soft chord enters clearly, then a large halo comes up around it in the gap.

At velocity 93, alternate F3-C4-G4 (53, 60, 67) and A3-E4-B4 (57, 64, 71) at 1 s onset spacing and 0.40 s holds. Compare the reverb-to-compressor chain with the compressor bypassed during audition.

Set the normalized threshold against the actual generated level. The chord crest should cause moderate gain reduction, then the tail should lift audibly as it releases. Compare at matched loudness and listen for pumping at tighter spacing.

#### Afterimage Choir
`01 Signature Instruments/Pads & Atmospheres/Afterimage Choir.SerumPreset`

A high fifth slowly appears above the held notes and hangs in the reverb.

Hold E3-B3 (52/59), velocity 82, for 6 s and leave 3 s after release. Compare with the same dyad held for 0.40 s. The short version should leave much less high harmony.

Verify that B position 72 gives a clearly pitched, rounded harmonic layer above A at the written interval. Check the literal zero base volume with ENV2 and its auxiliary route present. Confirm the short/long hold contrast at Choir 68 and check an open chord for excess high buildup at Choir 100.

*Macros:* **Choir** (default 68): 0 = the main notes ring alone; 100 = the high fifth enters with greater presence at the same rate

#### Choir in the Static
`01 Signature Instruments/Pads & Atmospheres/Choir in the Static.SerumPreset`

A clear synth bed with a faint human vowel tucked into its upper notes.

Hold E3-B3-G4 (52, 59, 67) at velocity 84 for 1.5 s. Add E5 (76) after 0.6 s. The top extension should reveal a restrained vowel, while the lower chord still reads as a synth.

Resolve the installed Ah High SFZ and its sample files. Check pitch zones across both audition voicings. Adjust the choir layer's key-track depth if it speaks too plainly in the lower voicing or disappears on the high extension.

#### Prism Split
`01 Signature Instruments/Pads & Atmospheres/Prism Split.SerumPreset`

One held chord turns icy on one side and soft on the other.

Hold G3-D4-A4 (55, 62, 69) at velocity 82 for 7 s. Listen to the two channels separately, then in stereo and mono. Compare Prism at 0, 52, and 100.

Read back the stereo route and confirm that both channels change color in opposite directions as the sweep crosses 50. Check mono level and resonance at the endpoints. Choose a harmonically rich PWM frame with a secure center.

*Macros:* **Prism** (default 52): 0 = Centered filter color; 100 = Broadest left-right tonal refraction

#### Crosswind Glass
`01 Signature Instruments/Pads & Atmospheres/Crosswind Glass.SerumPreset`

Two timbres trade sides around a centered fundamental.

Hold G4 (67), velocity 85, for 8 s. Then hold G3-D4 (55/62), velocity 85, for 6 s. Compare stereo and mono at the starting macro position.

Check that positions 100 and 64 give audibly contrasting colors at these levels. Verify both pan routes on a single held note, test Travel 0/72/100 for centering and excursions, then listen for destructive cancellation in the moving colors and for consistent Sub presence in mono.

*Macros:* **Travel** (default 72): 0 = both WT layers rest in the center; 100 = the opposite sweeps reach their widest setting

#### Halo on the Edges
`01 Signature Instruments/Pads & Atmospheres/Halo on the Edges.SerumPreset`

A warm center surrounded by a narrow band of icy, moving grain.

Hold F3-C4-G4 (53, 60, 67) at velocity 84. Compare stereo and mono while the phaser moves. During verification, mute the Mid and Side in turn on the monitoring side and check which carries the effects.

Confirm ModuleCount1 denotes the Mid branch and ModuleCount2 the Side branch in the installed generator. Verify center, difference signal, mono sum, and flat FX indexes. Preserve the branch intent if the installed topology uses a different order.

#### Passing Headlights
`01 Signature Instruments/Pads & Atmospheres/Passing Headlights.SerumPreset`

Two regions of brightness sweep past at different speeds.

Hold D3-A3-E4 (50/57/64), velocity 84, for 12 s, then leave 1.7 s. Listen for at least one moment when the lower band brightens alone, one when the upper band brightens alone, and one overlap.

Resolve both WT positions. Verify that A folding and B LP warp each change brightness in their intended register. The sign of B's audible brightness change within its sweep is secondary to a clear swing in color. Check both the overlap and the extremes in mono.

*Macros:* **Sweep** (default 76): 0 = both layers keep their static warp settings; 100 = each band travels through more of its own brightness range

#### Mirror Frost
`01 Signature Instruments/Pads & Atmospheres/Mirror Frost.SerumPreset`

A whole chord bends out of focus and settles back into tune in slow waves.

Hold A3-E4-C5 (57/64/72), velocity 85, for 10 s. Release for 1.5 s, then repeat the same chord and add E5 (76) 2 s into the hold to check whether it joins the shared drift.

Verify both WT selections and that the free, monophonic LFO is shared across the polyphonic voices. Confirm opposite fine shifts and the return near the base tunings. Check mono level at the points of smallest separation.

*Macros:* **Drift** (default 75): 0 = the voicing holds its static tuning; 100 = the layers spend the same time apart and reach a greater separation

#### Red Snow
`01 Signature Instruments/Pads & Atmospheres/Red Snow.SerumPreset`

Only the harder notes in a chord develop a bright tremor.

Hold A3-E4-B4 (57/64/71) at velocities 55/114/58 for 4 s. After 1 s, repeat at 112/55/57 so the trembling color moves to A3.

At velocities near 55 and 114 confirm distinct WT-to-Sub ratios on a single note, then check both chords. At Shiver 100 the hard notes should remain pitched and the soft notes should stay comparatively calm. The free LFO phase can differ between triggers.

*Macros:* **Shiver** (default 78): 0 = hard notes bring in steady folded harmonics; 100 = the same notes get the widest fluctuations in fold depth

#### Wire Sleet
`01 Signature Instruments/Pads & Atmospheres/Wire Sleet.SerumPreset`

A continuous note frays into a band of folded harmonics and draws back in.

Hold F3-C4 (53/60), velocity 88, for 5 s and leave 1 s after release. Play Ab4 (68) twice at velocity 88, 0.65 s each with 0.20 s between hits. The two hits should catch different parts of the ongoing movement.

Resolve analog_basic at position 0 and check that the base wave gives a clear pitch at low fold. Confirm that the LFO moves the primary warp and that the pitch remains legible under the loudest excursion at Tear 100, particularly on the low F3 and in a mono sum.

*Macros:* **Tear** (default 32): 0 = the sweep spends more time in its smoother region; 100 = the whole sweep is rougher, with thicker harmonics between its peaks

#### Gravel Organ
`01 Signature Instruments/Pads & Atmospheres/Gravel Organ.SerumPreset`

A rasp tears off the onset of a held chord, exposing a steady organ tone.

Hold F3-C4-Ab4 (53/60/68), velocity 91, for 3 s. Leave 0.30 s, then play C4 (60) three times at velocity 91 with 0.32 s holds and 0.15 s gaps to bring the rasp back with each attack.

Confirm that digital_fm at 84 gives an audible upper-octave rasp at the chosen fold. The Sub should remain centered and steady after ENV2 reaches zero. Check the dry chord at Gravel 100 for peak buildup.

*Macros:* **Gravel** (default 76): 0 = the rounded organ body comes through with a brief filter opening; 100 = the octave-up grit takes a larger share of the attack

#### Thaw Line
`01 Signature Instruments/Pads & Atmospheres/Thaw Line.SerumPreset`

A clear chord gradually gives way to filtered wind.

Hold D3-A3-F4 (50/57/65), velocity 82, for 7 s, then leave 2 s. Repeat for 0.65 s to hear the chord before the wind accumulates.

Resolve analog_warm at 83 and verify that both sources reach Filter 1. At the default macro position the short chord should retain its pitch and the long chord should approach a wind wash. Confirm that the long ENV2 release keeps the pitched layer from surging back on note-off and that the thread of pitch in the noise remains audible at Melt 100.

*Macros:* **Melt** (default 82): 0 = the darker chord stays in front and the wind remains faint; 100 = the wind comes forward furthest and a slim pitched core remains

#### Reverse Slate
`01 Signature Instruments/Print & Resample/Reverse Slate.SerumPreset`

A dark reverse pickup ends at one bright, centered edge.

Play G4 (67) at velocity 91 and hold for 1.65 s. Leave 0.20 s between takes. Compare to a 0.20 s hold to hear how gate length changes the material available for reversal.

Capture the entire forward G4 hit from just before note-on through the end of its decay. Reverse the audio and remove any leading dead air left by the forward decay. Place the last bright edge of the reversed clip immediately before the target beat. Keep the original brief attack ramp in the clip so the reversed right edge falls cleanly to zero.

Verify that analog_mini at 106 has a stable fundamental and enough upper harmonics for the opening. Check the short, bright forward section and the longer dark decay at Edge 82. In the reversed clip the rise should be continuous until its bright edge, with clean boundaries and no detached extra transient.

*Macros:* **Edge** (default 82): 0 = the opening is mostly the fold transient; 100 = the filter exposes a brighter landing while the long decay keeps the same shape

#### Gathering Fourths
`01 Signature Instruments/Print & Resample/Gathering Fourths.SerumPreset`

Three pitches enter one at a time in reverse and arrive as a stack of fourths.

Play D3 (50) at velocity 86 for 0.48 s. Capture the release for at least 2.30 s. The written voices are D3, G3 and C4 (50/55/60). Play F3 (53) as a separate take to check that the shape transposes with one key.

Print one isolated trigger at a time and reverse the complete take, including its release. Listen for D3 alone first, then G3, then C4. Place the complete voicing just ahead of the destination chord. The 0.48 s hold gives the reversed clip a short period with all three pitches present before the final fade.

Confirm A, B and C resolve the selected frame and are pitched at 0, +5 and +10 semitones from the key. Check the literal zero base levels on B and C followed by independent envelope-driven output. Compare forward and reverse in stereo and mono. Verify the relative entry order by ear because ENV1 and each layer envelope multiply during release, and audible entry boundaries depend on level.

*Macros:* **Stack** (default 79): 0 = only the root supplies the reverse swell; 100 = the two additional pitches enter more clearly and the release ordering stays the same

#### Back Edge
`01 Signature Instruments/Print & Resample/Back Edge.SerumPreset`

The forward cutoff becomes a firm reversed hit that unravels into air.

Play A3 (57) at velocity 90 for 1.04 s. Leave 0.22 s after key-up. Make a second take on C4 (60) with the same gate. A short tap will give a much weaker reversed hit, so use the specified hold for the main audition.

Print from the start of the swell through the complete short release. Reverse it and trim the dead air just ahead of the reversed onset. Keep the 13 ms nominal release ramp intact and align its audible impact with the target beat. The trailing end should recede smoothly to quiet as it approaches the original forward attack.

Resolve pwm at 108 and verify that the WT stays pitched through the late sync excursion. At the specified note-off, the tone should still be close to its loudest point. Listen for a firm reverse entrance with a short ramp and smooth decay, and check that the forward 13 ms release suppresses clicks on repeated auditions.

*Macros:* **Grit** (default 72): 0 = the reversed hit is smoother and the filter still supplies a bright cutoff; 100 = the front of the reversed note has a more abrasive pitched edge

#### Sides to Center
`01 Signature Instruments/Print & Resample/Sides to Center.SerumPreset`

Center A reverse swell contracts from stereo edges into a clear center.

Play D3-A3-E4 (50/57/64), velocity 82 per note, for 1.85 s. Capture 1.65 s after release. Repeat with A3 (57) alone to check that the stereo movement belongs to each voice.

Render stereo from before the chord through the complete release. Reverse both channels together. Listen for the side image to arrive first and the last part of the swell to narrow around the root. Place the centered end immediately before the dry event you want to leave room for.

Check the two contrasting side sources at positions 78 and 101. Both start with centered pan. Confirm the opposite excursions, the wide forward release, and collapse toward the center at the right edge of the reversed clip. Check stereo and mono at Width 0, 78 and 100 for level loss or one side dominating.

*Macros:* **Width** (default 78): 0 = the layers still swell but stay centered; 100 = they move farther out while the core pitch remains centered

#### Half-Speed Bead
`01 Signature Instruments/Print & Resample/Half-Speed Bead.SerumPreset`

At half speed, a high flicker opens into a lower, rough pitched ornament.

Play F#5-A5-E6 (78/81/88), velocities 88/83/92. Hold each for 0.16 s, with onsets 0.20 s apart, and leave 0.32 s after the last note-off. Play the phrase a second time to compare the free LFO's starting phase.

Print the phrase and play that audio forward at 0.5× speed with pitch following playback rate. The pitches should become F#4-A4-E5 (66/69/76), the onset spacing 0.40 s, and the nominal modulation near 10 Hz. Leave the gaps in the render so notes stay separate. Use varispeed playback with pitch-preserving stretch disabled.

Verify that the selected frame gives a pitched signal up to E6 and that both LFO routes remain audible after pitch and time are halved. Check that Etch 73 reads as movement within each pluck and retains a clear target pitch on each slowed note. Test Etch 100 for excessive roughness on E5 after resampling. Free phase intentionally varies between strikes.

*Macros:* **Etch** (default 73): 0 = you get a steady folded pluck; 100 = the slowed texture has the largest grit and fine-pitch motion

## 02 Drum Kits & 808s

### How to audition a kit

- Put each preset on its own Serum 2 instance. The patterns are one bar of 4/4 at the listed BPM. Play the grid straight before adding any groove. In `step/note/velocity/gate`, the step is 1–16, the note is a MIDI number, the velocity is 1–127 and the gate is milliseconds. Steps 1, 5, 9 and 13 are the starts of the four beats. `9+12/60/75/145` means MIDI 60 starts 12 ms after step 9 at velocity 75 and holds for 145 ms. A minus sign before the offset starts the note early. A dash is a resting lane. Some FX or soft releases ring into the next bar. The deliberate offsets supply the groove, especially in *Afterhours Platform*. [Ableton’s reference on timing and velocity in grooves](https://www.ableton.com/en/manual/using-grooves/)
- A stated frequency is the nominal equal-tempered frequency of the settled main tone at A440, after static transposition. This identifies pitch ownership between kick and bass. The perceptual center of an inharmonic or clipped hit depends on its transient and overtones. Matrix depth is a signed control value. Gate plus amp release is a nominal timing budget and the tail needs audio inspection, particularly after compression, saturation or reverb.
- The relative mix suggestions are starting points for a single kit audition. Match sample peaks on representative rendered hits, then set the balance by ear in a bar of context. The printed ranges are dB below the named anchor, not conversions from `master_volume`. For an optional layer, measure it at the prescribed velocity so the trim does not accidentally favor the doubled backbeat. Aim to leave a few dB of peak room on the drum bus through the loudest bars before comparing the original balance and finished mix. [iZotope on gain staging](https://izotope.com/community/blog/gain-staging-what-it-is-and-how-to-do-it)

### Kit 01 Snow Glass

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
| Kick | Snow Glass Felt Heel | `1/33/108/150` · `10/33/96/150` |
| 808 | Snow Glass 808 | `1+58/29/102/640` · `12/32/96/420` |
| Backbeat | Snow Glass Wire | `9/56/105/190` |
| Hat role | Snow Glass Flurry | `3/65/82/66` · `5/65/73/66` · `7/65/84/66` · `9+9/65/42/58` · `13/65/77/64` · `15/65/68/58` |
| Percussion | Snow Glass Key | `11/65/76/410` |

### Kit 02 Arcade Carpet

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
| Kick | Arcade Carpet Heel | `1/36/110/110` · `12/36/100/110` |
| 808 | Arcade Carpet Rubber 808 | `1+43/31/100/240` · `7/34/93/271` · `14/31/95/200` |
| Backbeat | Arcade Carpet Thumb Snap | `9/57/110/118` |
| Clap layer | Arcade Carpet Side Clap | `9+12/60/75/145` |
| Hat role | Arcade Carpet Pin | `3/67/83/52` · `5/67/61/48` · `7+9/67/73/46` · `10/67/48/42` · `13/67/83/50` · `15/67/76/50` · `16/67/56/40` |
| Percussion | Arcade Carpet Hollow Button | `6/67/87/120` |

### Kit 03 Red Corridor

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
| Kick | Red Corridor Skin Kick | — |
| 808 | Red Corridor Hammer 808 | `1/29/110/326` · `6/29/103/204` · `11/34/109/275` |
| Backbeat | Red Corridor Steel Snare | `9/57/110/145` |
| Hat role | Red Corridor Staple | `3/69/85/48` · `4/69/62/42` · `7/68/78/44` · `8-8/70/51/39` · `12/69/70/42` · `13/70/85/46` · `14/72/61/37` |
| Percussion | Red Corridor Spring | `15/62/89/205` |

**Hook low-end substitute.** Keep the other lanes, set the 808’s Impact macro to 18 and use these low lanes.

| Role | Step / MIDI note / velocity / gate ms |
| --- | --- |
| Kick | `1/41/110/95` · `11/41/106/95` |
| 808 | `1+45/29/110/326` · `6/29/103/204` · `11+45/34/109/275` |

### Kit 04 Static Organ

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
| Kick | Static Organ Damp Stomp | `1/34/103/160` · `10/34/94/145` |
| 808 | Static Organ Damped 808 | `1+73/29/101/535` · `12/32/89/325` |
| Backbeat | Static Organ Folded Paper | `9/57/105/188` |
| Hat role | Static Organ Foil Drag | `3/60/75/82` · `6/60/56/76` · `8/60/68/80` · `12/60/74/82` · `14/60/61/76` · `15/60/77/80` |
| Percussion | Static Organ Relay | `5/72/80/126` |

### Kit 05 UV Steps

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
| Kick | UV Steps Floor Kick | `1/36/108/185` · `5/36/107/185` · `9/36/108/185` · `13/36/107/185` |
| 808 | UV Steps Offbeat 808 | `3/29/99/128` · `7/29/97/128` · `11/32/100/128` · `15/29/97/116` |
| Backbeat | UV Steps White Hall Clap | `5/60/104/177` · `13/60/108/177` |
| Hat role | UV Steps Airfoil | `3/64/86/114` · `7/64/80/104` · `11/64/89/120` · `15/64/72/92` |
| Percussion | UV Steps Lamp | `16/72/72/252` |
| Crash | UV Steps Chrome Lift | — |

### Kit 06 Afterhours Platform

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
| Kick | Afterhours Platform Skipper | `1/38/108/116` · `11/38/104/116` |
| 808 | Afterhours Platform Step 808 | `1+51/31/98/202` · `8/34/91/127` · `12+18/31/99/184` |
| Backbeat | Afterhours Platform Knuckle Clap | `5/59/105/133` · `13/59/108/133` |
| Hat role | Afterhours Platform Lace | `3/65/82/55` · `4+17/65/66/45` · `7/65/76/55` · `8+17/65/61/47` · `10+15/65/57/45` · `14+17/65/66/49` |
| Percussion | Afterhours Platform Rail | `6+17/67/75/99` · `12+17/67/68/94` |
| Open hat | Afterhours Platform Vent | `15+9/64/84/145` |

### Kit 07 Service Entrance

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
| Kick | Service Entrance Beater | `1/47/108/195` · `10/47/98/159` · `12/47/105/170` |
| 808 | Service Entrance Amp 808 | `1+55/31/101/545` · `13+32/34/92/145` |
| Backbeat | Service Entrance Skin | `5/56/108/190` · `8+6/56/51/105` · `13/56/110/185` |
| Hat role | Service Entrance Pedal | `3/64/72/70` · `5+10/64/52/66` · `7/64/77/75` · `9/64/69/70` · `11/64/75/73` · `13+10/64/49/66` |
| Percussion | Service Entrance Floor Tom | `15/53/84/212` |
| Crash | Service Entrance Crash | — |

### Kit 08 Copper Procession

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
| Kick | Copper Procession Stomp | `1/36/108/178` · `11/36/102/165` |
| 808 | Copper Procession Foundation | `1+76/28/104/660` · `13+34/31/92/280` |
| Backbeat | Copper Procession Ruff | `5/54/105/188` · `6+9/54/65/152` · `7/54/76/160` · `13/54/110/211` |
| Hat role | Copper Procession Chain | `3/66/74/79` · `8/66/63/74` · `9/66/75/81` · `12/66/64/73` · `14/66/71/78` |
| Percussion | Copper Procession Foundry Bell | `16/55/81/350` |

### Kit 09 Blue Sodium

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
| Kick | Blue Sodium Felt Drop | `1/36/104/173` · `10/36/94/160` |
| 808 | Blue Sodium Bed 808 | `2/29/99/705` · `12/33/88/450` |
| Backbeat | Blue Sodium Brush Clap | `9/59/101/177` |
| Hat role | Blue Sodium Breath | `3/64/55/69` · `5/64/71/83` · `7/64/58/71` · `11/64/72/87` · `14/64/51/73` |
| Percussion | Blue Sodium Light Glass | `15/69/74/430` |

### Kit 10 No Return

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
| Kick | No Return Knock | `1/40/108/98` · `7/40/97/98` |
| 808 | No Return Slide 808 | `1+48/31/104/333` · `5/36/98/150` · `10+14/29/100/320` |
| Backbeat | No Return Rim Snare | `8+10/58/108/120` · `12/58/103/118` |
| Hat role | No Return Wiretick | `3/69/82/50` · `4/70/63/45` · `6/69/73/47` · `7+32/72/53/36` · `10/69/80/49` · `11/71/65/41` |
| Percussion | No Return Updraft | `12+86/60/84/600` |

### Kit 11 Fault Line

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
| Kick | Fault Line Fast Beater | `1/37/108/97` · `9/37/103/73` · `10/37/95/67` |
| 808 | Fault Line Chopped 808 | `2/31/99/146` · `6/34/96/122` · `12/31/97/141` |
| Backbeat | Fault Line Split Snare | `5/56/110/140` · `8/56/52/63` · `13/56/109/140` · `15/56/55/62` |
| Hat role | Fault Line Tight Hat | `3/68/82/48` · `4+8/68/61/37` · `7/68/86/48` · `8+41/68/59/34` · `11/68/74/42` · `14/68/66/39` |
| Percussion | Fault Line Split Button | `16/67/86/105` |

### Kit 12 Tinted Tail Lights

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
| Kick | Tinted Tail Lights Dash Kick | `1/37/106/134` · `7/37/97/126` · `12/37/102/129` |
| 808 | Tinted Tail Lights Glow 808 | `1+52/29/101/353` · `7+62/32/95/146` · `13+22/29/98/281` |
| Backbeat | Tinted Tail Lights Velvet Wire | `6+12/56/52/83` · `9/56/106/161` |
| Hat role | Tinted Tail Lights Silk Tick | `3/66/79/57` · `5/66/70/52` · `8/66/60/44` · `9+28/66/46/43` · `12+27/66/55/48` · `14/66/81/57` · `15+16/66/61/48` |
| Percussion | Tinted Tail Lights Latch Rim | `4+14/63/77/105` · `11+14/63/67/93` |
| Pitched percussion | Tinted Tail Lights Rain Drop | `16/65/78/218` |

### Presets

#### 808 - Snow Glass
`02 Drum Kits & 808s/01 Snow Glass/808 - Snow Glass.SerumPreset`

Soft sustained 808. Clean root with a faint upper octave that decays first. Its soft start is designed to follow the kick.

*Play:* MIDI 29–36. Demo root 29, gate 640 ms.

*Check:* Measure the settled root after the brief pitch contour.

#### Kick - Snow Glass Felt Heel
`02 Drum Kits & 808s/01 Snow Glass/Kick - Snow Glass Felt Heel.SerumPreset`

Soft kick. A compact falling body and a quiet damped upper partial, with a little more sound above the range of the settled bass.

*Play:* MIDI 33, gate 150 ms.

*Check:* Listen for a small felt strike, then check its merger with the delayed sub.

#### Snare - Snow Glass Wire
`02 Drum Kits & 808s/01 Snow Glass/Snare - Snow Glass Wire.SerumPreset`

Narrow wire snare. Two quick head tones under a gauzy pink-noise wire. The tail is close and dark.

*Play:* MIDI 56, gate 190 ms.

*Check:* The center knock should survive under a bright pad and at velocity 65.

#### Hat - Snow Glass Flurry
`02 Drum Kits & 808s/01 Snow Glass/Hat - Snow Glass Flurry.SerumPreset`

Damped closed hat. A low-level wash of filtered pink noise with a softened onset and mild note-to-note pan.

*Play:* MIDI 65, gate 66 ms.

*Check:* Quiet backbeat coincidence should lift the edge of the wire without turning it into a hard snare.

#### Perc - Snow Glass Key
`02 Drum Kits & 808s/01 Snow Glass/Perc - Snow Glass Key.SerumPreset`

Pitched glass accent. A stable tuned note and a much shorter uneven partial. Its audible room starts after the dry contact.

*Play:* MIDI 65–73. Demo 65, gate 410 ms.

*Check:* Check the note agrees with the bass key and remains a single accent at low volume.

*Macros:* **Halo** (default 18): 0 = Close glass; 100 = More stereo tail

#### 808 - Arcade Carpet Rubber 808
`02 Drum Kits & 808s/02 Arcade Carpet/808 - Arcade Carpet Rubber 808.SerumPreset`

Short plugg 808. Triangle root with a small short octave yip, intended to leave a clear pocket after each gate.

*Play:* MIDI 29–39. Demo root 31, gate 220–280 ms.

*Check:* The low note stays legible at 170 ms and has a clean ending.

#### Kick - Arcade Carpet Heel
`02 Drum Kits & 808s/02 Arcade Carpet/Kick - Arcade Carpet Heel.SerumPreset`

Fast bounce kick. A small centered thud with a rising sense of attack from pitch falling into a brief body.

*Play:* MIDI 36, gate 110 ms.

*Check:* The hit should feel compact on step 12 and finish before step 14 bass.

#### Snare - Arcade Carpet Thumb Snap
`02 Drum Kits & 808s/02 Arcade Carpet/Snare - Arcade Carpet Thumb Snap.SerumPreset`

Snare center. A low round mode and a narrow upper contact with only a trace of noise. This supplies the clap’s center.

*Play:* MIDI 57, gate 118 ms.

*Check:* Snare alone should still sound complete. Add the companion at the default offset and check one larger hit.

#### Clap - Arcade Carpet Side Clap
`02 Drum Kits & 808s/02 Arcade Carpet/Clap - Arcade Carpet Side Clap.SerumPreset`

Additive clap layer. Thin three-part upper noise on a short tail with a predelayed stereo reflection. Its level is set for a layer over Thumb Snap.

*Play:* MIDI 60, gate 145 ms, velocity 75, start 12 ms after S.

*Check:* Hear one central snap with wider edges. The center should carry the transient in mono.

#### Hat - Arcade Carpet Pin
`02 Drum Kits & 808s/02 Arcade Carpet/Hat - Arcade Carpet Pin.SerumPreset`

Fast closed hat. Bright narrow-tick noise with a short folded upper contact. Velocity lifts the noise more than the metal.

*Play:* MIDI 67, gate 54 ms, use 40 ms for doubled tails.

*Check:* Rolls should read at low velocity while leaving the snare-clap stack in front.

#### Perc - Arcade Carpet Hollow Button
`02 Drum Kits & 808s/02 Arcade Carpet/Perc - Arcade Carpet Hollow Button.SerumPreset`

Wood percussion. Two damped resonances fizz briefly into a hollow tap. It sits lower and lasts longer than the hat.

*Play:* MIDI 63–69. Demo 67, gate 120 ms.

*Check:* The low mode should feel wooden and comfortably below the bright clap band.

#### 808 - Red Corridor Hammer 808
`02 Drum Kits & 808s/03 Red Corridor/808 - Red Corridor Hammer 808.SerumPreset`

808 that supplies the kick. A hard pitch strike and a folding octave over a steady root. Impact scales the pitch transient and the separately enveloped upper layer.

*Play:* MIDI 28–36. Demo root 29. Impact 75 for kickless, 18 with the kick.

*Check:* Check both modes on repeated notes, and confirm the harmonic strike shrinks at the lower macro while the root remains.

*Macros:* **Impact** (default 75): 0 = Small tuned onset and little folded octave; 100 = Larger pitch hit and louder folded octave

#### Kick - Red Corridor Skin Kick
`02 Drum Kits & 808s/03 Red Corridor/Kick - Red Corridor Skin Kick.SerumPreset`

Optional kick for paired hook. Very short pitched body and a band-limited front. Acts as the stronger replacement transient when the 808’s Impact is lowered.

*Play:* MIDI 41, gate 95 ms. Hook-only lane.

*Check:* Check with the 808 entering 45 ms later at Impact 18, and test a small range of offsets.

#### Snare - Red Corridor Steel Snare
`02 Drum Kits & 808s/03 Red Corridor/Snare - Red Corridor Steel Snare.SerumPreset`

Cracking trap snare. A short two-mode shell under a rush of band-passed white noise. Strong intentional clipping makes the snare stand up to the 808.

*Play:* MIDI 57, gate 145 ms.

*Check:* Dry onset must project over the bass, with the wire finished ahead of the next roll.

#### Hat - Red Corridor Staple
`02 Drum Kits & 808s/03 Red Corridor/Hat - Red Corridor Staple.SerumPreset`

Roll hat. Thin white band over one almost instantaneous folded tone. It is compact enough for a rush of short notes.

*Play:* MIDI 67–72. Demo 69, gate 38–54 ms.

*Check:* Set quiet doubles below the snare, and test the loudest pitch on small speakers.

#### Perc - Red Corridor Spring
`02 Drum Kits & 808s/03 Red Corridor/Perc - Red Corridor Spring.SerumPreset`

Industrial transition percussion. Bent upper tone rises into an unstable descending second contact. Short modulated flanging suggests vibrating metal.

*Play:* MIDI 58–65. Demo 62, gate 205 ms.

*Check:* Spring should cut across a gap with a strong front and no whistle left beyond the next downbeat.

#### 808 - Static Organ Damped 808
`02 Drum Kits & 808s/04 Static Organ/808 - Static Organ Damped 808.SerumPreset`

Quiet bass body. Long rounded 808 with a brief second harmonic and a slow gain onset.

*Play:* MIDI 28–37. Demo root 29. Use about 250–540 ms gates.

*Check:* The note must stay soft at the beginning and even through short rests.

#### Kick - Static Organ Damp Stomp
`02 Drum Kits & 808s/04 Static Organ/Kick - Static Organ Damp Stomp.SerumPreset`

Soft rubber kick. One low pitch drop, plus a dull noisy impact that flickers and recedes quickly.

*Play:* MIDI 34, gate 160 ms.

*Check:* The hit should land as round pressure with the noise almost hidden underneath.

#### Snare - Static Organ Folded Paper
`02 Drum Kits & 808s/04 Static Organ/Snare - Static Organ Folded Paper.SerumPreset`

Foley snare. A short, hollow center and pink-noise contacts suggesting a folded sheet. Most of the backbeat is dry.

*Play:* MIDI 57, gate 188 ms.

*Check:* Check one loud paper hit and a lower second contact in the single note.

#### Hat - Static Organ Foil Drag
`02 Drum Kits & 808s/04 Static Organ/Hat - Static Organ Foil Drag.SerumPreset`

Foley in the closed-hat slot. A bright but narrow scrape built from two shorter filtered contacts. Soft noise takes the place of metal tone.

*Play:* MIDI 60, gates 75–86 ms. Ghosts at velocity 45–60.

*Check:* Confirm the weaker contact is audible on held gates and the rhythm remains clear with shorter ghosts.

#### Perc - Static Organ Relay
`02 Drum Kits & 808s/04 Static Organ/Perc - Static Organ Relay.SerumPreset`

Digital relay percussion. A quick quantized tone, a briefly delayed smaller high mode, and a short reflective edge.

*Play:* MIDI 68–77. Demo 72, gate 126 ms.

*Check:* Check the ticks feel like two contacts of one object and occupy a different band from the foil.

#### 808 - UV Steps Offbeat 808
`02 Drum Kits & 808s/05 UV Steps/808 - UV Steps Offbeat 808.SerumPreset`

Offbeat 808. Sine-centered body and a short higher harmonic to give each offbeat a distinct fingered edge.

*Play:* MIDI 29–36. Demo 29, gate 128 ms.

*Check:* Bass stops before the following kick and is legible during the open hat.

#### Kick - UV Steps Floor Kick
`02 Drum Kits & 808s/05 UV Steps/Kick - UV Steps Floor Kick.SerumPreset`

Repeated club kick. Stable-centered sine body with an upper beater that decays before the lower punch.

*Play:* MIDI 36, gate 185 ms.

*Check:* Kick repeats should keep consistent weight under the chorus clap.

#### Clap - UV Steps White Hall Clap
`02 Drum Kits & 808s/05 UV Steps/Clap - UV Steps White Hall Clap.SerumPreset`

Club clap. A three-contact noise attack over a lower noise bed and bright but short stereo room.

*Play:* MIDI 60, gate 177 ms.

*Check:* The first impact remains distinct and its hall emerges after the kick-clap onset.

*Macros:* **Room** (default 28): 0 = Short clap reflection; 100 = Wider hall presence

#### Hat - UV Steps Airfoil
`02 Drum Kits & 808s/05 UV Steps/Hat - UV Steps Airfoil.SerumPreset`

Offbeat open hat. White fizz and two gently folded upper partials into a high-pass. Opening and closing come from gate length.

*Play:* MIDI 64, gate 90–120 ms for the grid. Open further with a 200 ms gate when space allows.

*Check:* The offbeat should sound open at the longer gate but leave the center of the next clap clear.

#### Perc - UV Steps Lamp
`02 Drum Kits & 808s/05 UV Steps/Perc - UV Steps Lamp.SerumPreset`

Tuned accent. A short bright tuned flash that opens as a high partial falls out, then sits in the room shared with the clap.

*Play:* MIDI 65–77. Demo 72, gate 252 ms.

*Check:* Check the accent plays through the bar line without becoming a competing clap.

#### Crash - UV Steps Chrome Lift
`02 Drum Kits & 808s/05 UV Steps/Crash - UV Steps Chrome Lift.SerumPreset`

Section-entry crash. Broad noise and two upper metallic pitches provide a wide burst after a short warm-up.

*Play:* MIDI 64, gate 750 ms, use at section entry.

*Check:* Check the splash fades across the first clap and keeps the downbeat center clear.

#### 808 - Afterhours Platform Step 808
`02 Drum Kits & 808s/06 Afterhours Platform/808 - Afterhours Platform Step 808.SerumPreset`

Short garage 808. A warm triangle root and a fleeting octave flick. Leaves headroom for the kick and skips cleanly during short patterns.

*Play:* MIDI 29–41. Demo 31, gates 112–210 ms.

*Check:* Bass note 34 must cut cleanly when played at the shorter outing.

#### Kick - Afterhours Platform Skipper
`02 Drum Kits & 808s/06 Afterhours Platform/Kick - Afterhours Platform Skipper.SerumPreset`

Dry two-step kick. A firm dry body comes down quickly to a higher bass-drum pitch, with a tiny noise front.

*Play:* MIDI 38, gate 116 ms.

*Check:* A short kick with body should remain up front against the bright clap.

#### Clap - Afterhours Platform Knuckle Clap
`02 Drum Kits & 808s/06 Afterhours Platform/Clap - Afterhours Platform Knuckle Clap.SerumPreset`

Dry garage clap. One fast noise handclap cluster and a short tonal knuckle center. Its width arrives as a shallow reflection.

*Play:* MIDI 59, gate 133 ms.

*Check:* On the backbeats the center should read before the room and the hats.

#### Hat - Afterhours Platform Lace
`02 Drum Kits & 808s/06 Afterhours Platform/Hat - Afterhours Platform Lace.SerumPreset`

Shuffled closed hat. A quiet high-passed pink burst with a soft attack. A small resonant lift helps quieter subdivisions read.

*Play:* MIDI 65, gates 44–59 ms.

*Check:* Quiet ghost hits should still speak over the bass without becoming a second clap.

#### Perc - Afterhours Platform Rail
`02 Drum Kits & 808s/06 Afterhours Platform/Perc - Afterhours Platform Rail.SerumPreset`

Rim and ghost percussion. A dry small knock with a higher click and a softer low partial. Useful at the displaced subdivision before a stronger note.

*Play:* MIDI 63–69. Demo 67, gate 99 ms.

*Check:* The dry upper click should carry the ghost without making it sound like another clap.

#### Open Hat - Afterhours Platform Vent
`02 Drum Kits & 808s/06 Afterhours Platform/Open Hat - Afterhours Platform Vent.SerumPreset`

Short open-hat accent. Bright pink noise and a quiet metallic midtone for a lightly gated open accent on the last offbeat.

*Play:* MIDI 64, use gates of 85–155 ms.

*Check:* Check the open accent lifts the groove without an abrupt tail cutoff.

#### 808 - Service Entrance Amp 808
`02 Drum Kits & 808s/07 Service Entrance/808 - Service Entrance Amp 808.SerumPreset`

Post-punk support 808. A steady sine root with a short, lightly bent octave and tape grit. Gives the line a bass-amp suggestion.

*Play:* MIDI 29–38. Demo 31, gate 545 ms for the bed and 145 ms before the tom fill.

*Check:* The pitched body should sit inside a guitar chord without making the kick feel slower.

#### Kick - Service Entrance Beater
`02 Drum Kits & 808s/07 Service Entrance/Kick - Service Entrance Beater.SerumPreset`

Synthetic kit kick. A damped low body, small shell and shorter bright beater. Dry room binds it into the kit.

*Play:* MIDI 47, gate 195 ms.

*Check:* Play on its own and compare the guitar-facing beater at velocities 50 and 110.

#### Snare - Service Entrance Skin
`02 Drum Kits & 808s/07 Service Entrance/Snare - Service Entrance Skin.SerumPreset`

Dry room snare. Three independently decaying shell tones under a changing noise wire. The dry center survives fast ghosts and flams.

*Play:* MIDI 56, gate 175–206 ms for accents and 105 ms for ghosts.

*Check:* At quieter velocities the noise should recede and leave a small head hit.

#### Hat - Service Entrance Pedal
`02 Drum Kits & 808s/07 Service Entrance/Hat - Service Entrance Pedal.SerumPreset`

Foot-pedal hat. Two pink-noise closures and a barely audible bright mode. Dry level tracks velocity while the overall pitch edge stays stable.

*Play:* MIDI 64, gate 68–83 ms.

*Check:* Check lower-velocity foot motions remain distinct, especially on beat 2.

#### Perc - Service Entrance Floor Tom
`02 Drum Kits & 808s/07 Service Entrance/Perc - Service Entrance Floor Tom.SerumPreset`

Dry tuned tom. A drooping lower head and another shell mode ending early, with a quiet noise strike.

*Play:* MIDI 48–56. Demo 53, gate 212 ms.

*Check:* The lower tone should taper off before the next kick or bass entrance.

#### Crash - Service Entrance
`02 Drum Kits & 808s/07 Service Entrance/Crash - Service Entrance.SerumPreset`

Short kit crash. A dry bright contact and an inharmonic decay with the same close room as the kit.

*Play:* MIDI 64, gate 550 ms. Trigger at the start of the louder section.

*Check:* In mono the dry contact should survive while the room is smaller than the crash body.

#### 808 - Copper Procession Foundation
`02 Drum Kits & 808s/08 Copper Procession/808 - Copper Procession Foundation.SerumPreset`

Slow saturated 808. A low mostly pure note through quiet asymmetric drive, with a fast damping upper harmonic.

*Play:* MIDI 28–35. Demo 28, gates 320–680 ms.

*Check:* The bass should feel steady under the snare roll and maintain its root in mono.

#### Kick - Copper Procession Stomp
`02 Drum Kits & 808s/08 Copper Procession/Kick - Copper Procession Stomp.SerumPreset`

Metal-edged kick. A short, solid low kick under a smaller metal flash and an understated dark room.

*Play:* MIDI 36, gate 178 ms.

*Check:* Kick body should project before metal, with a controlled tail into the 808.

#### Snare - Copper Procession Ruff
`02 Drum Kits & 808s/08 Copper Procession/Snare - Copper Procession Ruff.SerumPreset`

Martial snare. A low head mode and a higher shell ring with a three-peak ruff under the same dark room.

*Play:* MIDI 54, velocity 65–110. Hold 155–230 ms.

*Check:* Three contact peaks should feel like one snare ruff. Check two successive notes at steps 6 and 7.

#### Hat - Copper Procession Chain
`02 Drum Kits & 808s/08 Copper Procession/Hat - Copper Procession Chain.SerumPreset`

Metal foley hat. Two individually audible chain details over filtered noise. Dry and slightly softened to carry the rhythm.

*Play:* MIDI 66, gate 72–82 ms.

*Check:* Check the two gestures feel like one shake and remain quieter than the ruff’s noise.

#### Perc - Copper Procession Foundry Bell
`02 Drum Kits & 808s/08 Copper Procession/Perc - Copper Procession Foundry Bell.SerumPreset`

Midrange bell percussion. A lower bell tone and two faster inharmonic modes. There is a brief harder strike before it falls into the shared room.

*Play:* MIDI 53–60. Demo 55, gate 350 ms.

*Check:* The ringing pitch should read above the bass and stay quieter than the backbeat.

*Macros:* **Distance** (default 20): 0 = Near bell; 100 = Bell with more reflected tail

#### 808 - Blue Sodium Bed 808
`02 Drum Kits & 808s/09 Blue Sodium/808 - Blue Sodium Bed 808.SerumPreset`

Soft low sustain. A soft opening and limited second harmonic under a clean bass note. The deliberate slow start stays behind the vocal.

*Play:* MIDI 29–36. Demo 29, gates 420–705 ms.

*Check:* Check for a smooth note-off at the long-to-short transition and settled pitch at low volume.

#### Kick - Blue Sodium Felt Drop
`02 Drum Kits & 808s/09 Blue Sodium/Kick - Blue Sodium Felt Drop.SerumPreset`

Soft sparse kick. A round thud with a fast disappearing upper partial and no long brighter tail.

*Play:* MIDI 36, gate 173 ms.

*Check:* The pop should remain round under a vocal and leave an obvious gap before the bass root connects.

#### Clap - Blue Sodium Brush Clap
`02 Drum Kits & 808s/09 Blue Sodium/Clap - Blue Sodium Brush Clap.SerumPreset`

Muted organic clap. Two pink-noise brushed contacts over a lightly resonant center. The whole clap stays behind the voice.

*Play:* MIDI 59, gate 177 ms.

*Check:* The lower contact should speak distinctly at low volume and never sound like a bright snare.

#### Hat - Blue Sodium Breath
`02 Drum Kits & 808s/09 Blue Sodium/Hat - Blue Sodium Breath.SerumPreset`

Breath-sized closed hat. A short soft band of filtered noise, like a tiny inhaled sound without a real voice sample.

*Play:* MIDI 64, gate 68–92 ms.

*Check:* Gentle articulations should mark time without stepping on the clap.

*Macros:* **Air** (default 25): 0 = Lower and softer band; 100 = Thin breath with a higher center band

#### Perc - Blue Sodium Light Glass
`02 Drum Kits & 808s/09 Blue Sodium/Perc - Blue Sodium Light Glass.SerumPreset`

Reverberant glass percussion. A tuned main ring and two unequal short partials. Stereo harmonic motion stays late behind the dry strike.

*Play:* MIDI 65–76. Demo 69, gate 430 ms.

*Check:* Check for a clear glass contact, unambiguous song pitch and soft decay.

*Macros:* **Glow** (default 20): 0 = Mostly close pitched glass; 100 = More audible wide tail

#### 808 - No Return Slide 808
`02 Drum Kits & 808s/10 No Return/808 - No Return Slide 808.SerumPreset`

Sliding 808. Dry main root and a quieter upper harmonic for audible motion. Mono plus always-portamento carries detached glides.

*Play:* MIDI 29–39. Demo 31→36→29. Gate 230–355 ms.

*Check:* Verify detached and overlapping glides, with enough hold to reach each settled pitch.

#### Kick - No Return Knock
`02 Drum Kits & 808s/10 No Return/Kick - No Return Knock.SerumPreset`

Upper-punch kick. Pitch bends rapidly into a compact higher bass-drum body with a small transient for sparse placement.

*Play:* MIDI 40, gate 98 ms.

*Check:* Check the beat-1 kick is distinct at the 48 ms bass offset and the next hit stands alone.

#### Snare - No Return Rim Snare
`02 Drum Kits & 808s/10 No Return/Snare - No Return Rim Snare.SerumPreset`

Dry syncopated rim snare. A dry pitched rim click and small shell with a quick narrow flash of filtered white noise.

*Play:* MIDI 58, gate 98–126 ms.

*Check:* The main crack should lead at the late syncopation without outstaying a short slide.

#### Hat - No Return Wiretick
`02 Drum Kits & 808s/10 No Return/Hat - No Return Wiretick.SerumPreset`

Thin rapid hat. A white hiss with a pinched pitch mode that lasts only the first part of the tick.

*Play:* MIDI 67–74. Demo 69, short gates 36–52 ms.

*Check:* Pitch accents should differ at the very front and the small dry center stays consistent.

#### Perc - No Return Updraft
`02 Drum Kits & 808s/10 No Return/Perc - No Return Updraft.SerumPreset`

Reverse-style entry percussion. Noise widens in brightness during an upward amplitude contour and stops abruptly. A small stereo tail frames the peak.

*Play:* MIDI 60, gate 600 ms. Grid starts on step 12 with +86 ms offset. Align the rendered crest against the desired kick.

*Check:* Curve crest should occur near the end of the bar at nominal settings. Read back timing and align the rendered peak rather than assuming a fixed offset.

*Macros:* **Tail** (default 17): 0 = Sharper cut; 100 = More reflection following the sweep

#### 808 - Fault Line Chopped 808
`02 Drum Kits & 808s/11 Fault Line/808 - Fault Line Chopped 808.SerumPreset`

Short break-friendly 808. A tuned root with an upper distorted flick that decays well ahead of the main body.

*Play:* MIDI 29–37. Demo 31 with 110–146 ms gates.

*Check:* End notes at the grid gates and check low tails between the fast kicks.

#### Kick - Fault Line Fast Beater
`02 Drum Kits & 808s/11 Fault Line/Kick - Fault Line Fast Beater.SerumPreset`

Short break kick. A fast kick body and midrange beater with a deliberately short tail for doubles.

*Play:* MIDI 37, gate 97 ms for single hits and 67 ms for the short double.

*Check:* The second hit of the double should stand apart and stay present under the ghost snare.

#### Snare - Fault Line Split Snare
`02 Drum Kits & 808s/11 Fault Line/Snare - Fault Line Split Snare.SerumPreset`

Breakbeat snare and ghosts. A synthetic head with two fast shell modes and a narrow noisy wire. Velocity brings in the wire at stronger backbeats.

*Play:* MIDI 56, gate 65–143 ms depending on velocity.

*Check:* The ghost note must stay a light head-tap and a main hit should have extra wire and body.

#### Hat - Fault Line Tight Hat
`02 Drum Kits & 808s/11 Fault Line/Hat - Fault Line Tight Hat.SerumPreset`

Breakbeat closed hat. A very short pink-noise shell with a little high metallic definition, giving uneven velocities clear roles.

*Play:* MIDI 68, gates 33–50 ms.

*Check:* Check 1/32 doubles and leave a dry gap after hat accents.

#### Perc - Fault Line Split Button
`02 Drum Kits & 808s/11 Fault Line/Perc - Fault Line Split Button.SerumPreset`

Double-contact plastic percussion. A fast high plastic tone and a second, lower pitched impact with separate stage timing, plus a soft diffuse room.

*Play:* MIDI 64–71. Demo 67, gate 105 ms.

*Check:* With the rhythm at speed, check that the button feels like a single rolling gesture.

#### 808 - Tinted Tail Lights Glow 808
`02 Drum Kits & 808s/12 Tinted Tail Lights/808 - Tinted Tail Lights Glow 808.SerumPreset`

Soft melodic-trap 808. A stable sine root with a quick rounded strike and a separately damped octave. Glow brightens the octave without raising the root or widening the bass.

*Play:* MIDI 29–36. Demo starts at MIDI 29. Gates 146–353 ms. Default Glow 24 and hook audition 43.

*Check:* Check that the octave leaves before the root, and listen for an audible difference between Glow 24 and 43 without a level jump under the kick.

*Macros:* **Glow** (default 24): 0 = Soft octave accent; 100 = More bent harmonics in the short octave accent

#### Kick - Tinted Tail Lights Dash Kick
`02 Drum Kits & 808s/12 Tinted Tail Lights/Kick - Tinted Tail Lights Dash Kick.SerumPreset`

Short felt kick. A rounded moving pitch body and a separately damped upper strike. The shorter decay makes room for the following 808.

*Play:* MIDI 37. Gate 126–134 ms.

*Check:* Check the felt edge at velocity 97 and confirm the full note still stays compact when the bass starts 52 ms in.

#### Snare - Tinted Tail Lights Velvet Wire
`02 Drum Kits & 808s/12 Tinted Tail Lights/Snare - Tinted Tail Lights Velvet Wire.SerumPreset`

Melodic trap snare. Two damped head tones support a short filtered pink wire. The backbeat stays dry through its first contact and trails into a modest close room.

*Play:* MIDI 56. Gate 83 ms for the quiet pickup or 161 ms for the main backbeat.

*Check:* Check velocity 52 against 106. The pickup should feel like a little shell tap. Main wire should speak before the quiet hat ghost.

#### Hat - Tinted Tail Lights Silk Tick
`02 Drum Kits & 808s/12 Tinted Tail Lights/Hat - Tinted Tail Lights Silk Tick.SerumPreset`

Soft pocket hat. Pink noise has a faint metallic tick at the front and a lightly variable pan. Hard accents increase the noise level while the brief edge stays small.

*Play:* MIDI 66. Gate 43–57 ms. The backbeat ghost uses velocity 46.

*Check:* The full hit should read at low playback levels, and the late ghost should sit behind the wire rather than doubling its attack.

#### Perc - Tinted Tail Lights Latch Rim
`02 Drum Kits & 808s/12 Tinted Tail Lights/Perc - Tinted Tail Lights Latch Rim.SerumPreset`

Dry woody pickup. Two short, closely panned tones define a woody rim with very little pink noise. Its middle register and dry attack separate it from the higher, wetter response.

*Play:* MIDI 61–67. Demo 63, gate 93–105 ms.

*Check:* The dry contact should remain distinct in mono and its small pan offset should read as near-center.

#### Perc - Tinted Tail Lights Rain Drop
`02 Drum Kits & 808s/12 Tinted Tail Lights/Perc - Tinted Tail Lights Rain Drop.SerumPreset`

Pitched rubber answer. A clean falling pop, a brighter bent chirp that clears first, and the velvet snare’s small room. It responds from slightly left of the center.

*Play:* MIDI 65–72. Demo 65, gate 218 ms, velocity 78. Play as a rare phrase end.

*Check:* The F-root pop should still sing at the end of the pitch drop and sound smaller than the kick when the downbeat arrives under its tail.

#### Blacktop Punch
`02 Drum Kits & 808s/13 Bonus Sounds/Kicks & 808s/Blacktop Punch.SerumPreset`

Hard trap kick. A short, centered punch with a sharp front edge and a fast-settling low body. The filtered white transient dies before the body.

*Play:* MIDI 34, hold 200 ms. Pair with B01 or a later-entering B04.

*Check:* Alternate it against the 808 and check that the attack stays audible without a second low note.

#### Clear Ice
`02 Drum Kits & 808s/13 Bonus Sounds/Kicks & 808s/Clear Ice.SerumPreset`

Clean long 808. A centered sine with a short strike and a clear, decaying tuned sustain. Very light saturation adds translation.

*Play:* MIDI 29–35. Start at 29 and compare 180 ms taps with 850 ms holds.

*Check:* Tune against the settled tail and confirm no sustained pitch displacement from the transient contour.

#### Redline Floor
`02 Drum Kits & 808s/13 Bonus Sounds/Kicks & 808s/Redline Floor.SerumPreset`

Hard clipped rage 808. Dense bass with a longer harmonic edge fed by a folded octave layer. A stable root carries the weight.

*Play:* MIDI 28–36. Start at 31. Use 240–750 ms holds beside K01.

*Check:* At the loudest note, verify the low fundamental still leads and that the clip lives inside the FX rather than at output.

#### Skate Rail
`02 Drum Kits & 808s/13 Bonus Sounds/Kicks & 808s/Skate Rail.SerumPreset`

Gliding 808. Smooth note-to-note glides with enough octave content to hear the movement in a dense beat.

*Play:* MIDI 29–39. Try 31→36 both separated by 25 ms and with 35 ms overlap.

*Check:* Verify forced glide on separated notes, settled pitch at the destination and smooth level through overlaps. Glide duration varies with the interval.

#### Frosted Wire
`02 Drum Kits & 808s/13 Bonus Sounds/Snares & Claps/Frosted Wire.SerumPreset`

Cold industrial snare. A compact shell under a thinner, icy wash. A gently flanged noise spectrum gives the tail a metallic edge.

*Play:* MIDI 57, hold 280 ms. Place on backbeats in sparse arrangements.

*Check:* The shell should remain centered in mono and the metallic wash should recede without a dominant whistle.

#### Three Palms
`02 Drum Kits & 808s/13 Bonus Sounds/Snares & Claps/Three Palms.SerumPreset`

Short drum-machine clap. Three close, descending hits excite a band-passed white-noise layer. A lower continuous level makes the separate bursts read as hands with a short tail.

*Play:* MIDI 60, hold 170 ms. Test accents and ghost claps.

*Check:* Confirm a quick triplet-like cluster and a continuous, fading tail. The three maxima should arrive in order during the first part of the hit.

*Macros:* **Room** (default 17): 0 = Short close clap; 100 = More late hand-slap ambience

#### Rain Hat
`02 Drum Kits & 808s/13 Bonus Sounds/Hats & Timekeepers/Rain Hat.SerumPreset`

Soft open hat. Longer band-limited pink-noise hat with a lightly beating high pair and a damped stereo tail.

*Play:* MIDI 62, hold 340 ms. Play behind soft claps or shorten the note to 90 ms for a tuck.

*Check:* Listen for soft air ahead of the ambience specifically at the lower velocity. The metal pair should stay secondary to the noise.

*Macros:* **Mist** (default 20): 0 = Closer rhythmic wash; 100 = More diffuse stereo tail

#### Seed Packet
`02 Drum Kits & 808s/13 Bonus Sounds/Hats & Timekeepers/Seed Packet.SerumPreset`

Shaker. A two-stroke filtered-noise contour suggests grains striking the front and rear of a small container.

*Play:* MIDI 60, hold 180 ms. Alternate velocities 50 and 96 on the subdivisions.

*Check:* Two contacts should be audible from a single held note, with the second quieter and broader.

#### Brass Needle
`02 Drum Kits & 808s/13 Bonus Sounds/Hats & Timekeepers/Brass Needle.SerumPreset`

Ride bell. A short high ping with two non-octave partials and quiet noise underneath. A very shallow chorus adds a second impression of metal.

*Play:* MIDI 69, hold 440 ms. Alternate ride accents and lower-velocity ghosts.

*Check:* The strike should stay pointed on eighth notes. Fold to mono and check none of the first hit disappears.

#### Folding Keychain
`02 Drum Kits & 808s/13 Bonus Sounds/Percussion & Foley/Folding Keychain.SerumPreset`

Metal object rattle. Filtered white noise and two folded metal tones. Three irregular contacts with widening gaps make one hit suggest loose metal.

*Play:* MIDI 65, hold 280 ms. Use as a pickup or a one-note fill.

*Check:* Confirm you can hear separate contacts and that the flanger stays behind the metal.

#### Paper Tear
`02 Drum Kits & 808s/13 Bonus Sounds/Percussion & Foley/Paper Tear.SerumPreset`

Scraped foley backbeat. An onset, a gathering scrape and a small tuck at the end. Filter motion makes one pink-noise source suggest changing pressure on paper.

*Play:* MIDI 60, hold 480 ms. Use on an empty upbeat or below 12-S Velvet Wire.

*Check:* Listen for the scrape building after the first grain and stopping cleanly. Use quieter velocities for a softer scrape.

#### Slush Tread
`02 Drum Kits & 808s/13 Bonus Sounds/Percussion & Foley/Slush Tread.SerumPreset`

Synthetic footstep. A soft heel thump meets a double pink-noise crust. Subtle pan variation gives repeated steps some movement.

*Play:* MIDI 43, hold 480 ms. Try alternating velocities 57, 88 and 102.

*Check:* The heel should lead, with two less forceful noise contacts. Check repeated steps for balance and excess rumble.

#### Game Token
`02 Drum Kits & 808s/13 Bonus Sounds/Percussion & Foley/Game Token.SerumPreset`

Arcade percussion. A small hit whose upper spectrum starts folded and resolves to a clear tuned ping. A contrasting lower partial keeps it percussive.

*Play:* MIDI 64–76. Start at 69, hold 280 ms, and play a short answer figure.

*Check:* At the macro maximum, confirm the pitch still becomes clear and the room leaves gaps for vocals.

*Macros:* **Trail** (default 24): 0 = Close tuned token; 100 = More stereo decay around the ping

#### Gate Bell
`02 Drum Kits & 808s/13 Bonus Sounds/Percussion & Foley/Gate Bell.SerumPreset`

Dark martial impact. Large, low bell with two increasingly inharmonic modes and a short grit layer. The strike descends into a darker tail.

*Play:* MIDI 48, hold 1100 ms. Use for an isolated accent or as the final hit of a fill.

*Check:* Check that the large tail stays distinct from the 808 and that the longest notes leave enough space after the strike.

#### Buffer Teeth
`02 Drum Kits & 808s/13 Bonus Sounds/Fills & FX/Buffer Teeth.SerumPreset`

Stutter fill. Four uneven, increasingly digital contacts from clipped tonal edges and filtered noise. Each strike gets more space as it falls away.

*Play:* MIDI 68, hold 520 ms. Trigger once in the last part of a phrase.

*Check:* Confirm four clear attacks when the note is held. Check whether the last two contacts need air from neighboring hats.

#### Flare Down
`02 Drum Kits & 808s/13 Bonus Sounds/Fills & FX/Flare Down.SerumPreset`

Laser-zap drum effect. A falling main tone over a faster upper chirp. The dry impact leads a broad reflection.

*Play:* MIDI 55–67. Start at 60, hold 400 ms, and space full sweeps at least a beat apart.

*Check:* The body should fall through the chirp rather than linger as a static note. Use the end note as the pitch reference.

*Macros:* **Shadow** (default 18): 0 = Closer falling hit; 100 = Broader reflective tail

#### Signal Debris
`02 Drum Kits & 808s/13 Bonus Sounds/Fills & FX/Signal Debris.SerumPreset`

Fractured static accent. A narrow-band pink-noise burst opens in steps while a quiet digital pitch starts low and flicks upward.

*Play:* MIDI 60, hold 410 ms. Use where a line ends or when a drum pattern drops out.

*Check:* The upward tone should read as an accent inside the static, with a quieter textured tail after the hit.

*Macros:* **Fragments** (default 80): 0 = Stepped filtering with a quieter noise layer; 100 = Strong stepped noise bursts

#### Sinkhole
`02 Drum Kits & 808s/13 Bonus Sounds/Fills & FX/Sinkhole.SerumPreset`

Sub impact. A falling low body with a slow, shallow pitch component and a short filtered strike above it.

*Play:* MIDI 31–36. Start at 33 and hold 1200 ms. Use as an isolated section-entry effect.

*Check:* Confirm two-stage settling, no release click and a centered low body. Check the tail together with any active 808.

#### Glass Stairwell
`02 Drum Kits & 808s/13 Bonus Sounds/Fills & FX/Glass Stairwell.SerumPreset`

Shimmer and transition tail. A pair of detuned high tones approach their final pitch from opposite directions. A slow lift of pink air connects the tones to a wide hall.

*Play:* MIDI 60–69. Start at 64, hold 900 ms and audition the decay without a following hit.

*Check:* Check for a soft bloom without a hard onset, an audible pitch crossing or approach, and a stereo tail that stays clear in mono.

*Macros:* **Distance** (default 40): 0 = Clearer moving tones; 100 = More distant hall around the tones

## 03 Classic Layers

### What to reach for in the mix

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

### Six starter stacks

The MIDI numbers here refer to **input** pitches before any oscillator octave offset. They are audition exercises and can be transposed with your song. To hear the intended hierarchy, add the suggested layer to the named character patch, then use the second layer only where the arrangement opens.

| Drum kit | Character bank anchor and support | One phrase to audition |
| --- | --- | --- |
| **Tinted Tail Lights** | Try **Glass With Fingerprints** or your own airy keys with **P08 Velvet Curtains** and occasional **L01 Slow-Bloom Sine**. | Over the kit’s F-root pattern, hold MIDI 56/60 through the first bar, then 55/60 on the next harmony where appropriate. Glide 65→68 in a gap near the bar line. Let the character keys have the fuller voicing. |
| **Snow Glass** | Try **Hollow Sun** with the quieter **P01 Low-Glow Strings** or put **Q05 Small Chime** in the gaps. | Hold MIDI 56/60 for 1.2 s at velocity 74. Play a single MIDI 72 chime at velocity 65 after a main snare. Pull it down until only the upper shape announces the gap. |
| **Arcade Carpet** | Try **Car Window** with **Q01 Soft Clock** and a little **K02 Tine After Hours** in the hook. | Set 148 BPM. Play MIDI 62→67→62 as 85 ms syncopated single notes. Add a quiet MIDI 58/62 dyad for one beat when the main keys move out of the register. |
| **UV Steps or Afterhours Platform** | Try **Signal Lantern** with two-note **K05 Garage Keybed** stabs or a hook-only **P04 Sidewall Saw**. | Play MIDI 60/67 for 140 ms on an empty offbeat. Add MIDI 63/70 as a longer pad dyad on the next chord change, with no new low root. |
| **Red Corridor** | Try **Monolith to Mist** with a quiet **L06 Second Register** double or **B03 Phone Shadow**. | For a melodic octave lift, mirror just the closing notes of the main line. For bass translation, copy only the kit’s 808 line up 12 semitones into B03 and turn it up slowly against the vocal. |
| **Service Entrance** | Try **Bent Photograph** or a clean guitar with **Q03 Palm Harmonics** and **B05 Picked Floor** as the bass voice. | Play a quiet MIDI 60/67 dyad on an offbeat. Put a MIDI 43 bass note a little after the kick, and close the bass gate before the next low drum hit. |

### Presets

#### Low-Glow Strings
`03 Classic Layers/Pads & Sustains/Low-Glow Strings.SerumPreset`

Dark string cushion. A restrained saw and warmer top layer bow in at different speeds. The light upper chord becomes clearer after the vocal or key attack.

*Play:* Hold MIDI 53/57/60 for 1.75 s at velocity 76, then 55/58/62. Try single notes at velocity 55.

*Check:* The lower tone should remain steady in mono. The high layer should enter after the dry chord and clear by the next voicing.

*Macros:* **Light** (default 23): 0 = Darker sustaining strings; 100 = More upper-middle chord definition

#### Window Juno
`03 Classic Layers/Pads & Sustains/Window Juno.SerumPreset`

PWM chorus pad. A pulse-width color wavers gently underneath sparse, close chord inversions. A quiet unmodulated sine keeps the mono center during the chorus motion.

*Play:* Hold 57/60/64 at velocity 78 for 2.5 s, then 55/62/65; let the first chord end before the second.

*Check:* Check a rounded non-silent pulse frame throughout Modulation and that the pad remains legible in mono at maximum Movement.

*Macros:* **Movement** (default 41): 0 = Steady pulse color and gentle stereo chorus; 100 = Broader pulse-color movement

#### Glass Rail
`03 Classic Layers/Pads & Sustains/Glass Rail.SerumPreset`

Hollow digital poly pad. A quiet sine center and fine-spaced digital overtone sustain under an independent short upper strike. It supplies the imprint of a chord with a long, restrained hold.

*Play:* Play 57/62/65 at velocity 72 for 1.8 s. Repeat at 95 and compare the early upper tone.

*Check:* A minor or major triad should be clearly identifiable. The upper strike should decay early, and the sustain should feel narrower and quieter.

*Macros:* **Distance** (default 20): 0 = Drier chord bed; 100 = More distant wet field

#### Sidewall Saw
`03 Classic Layers/Pads & Sustains/Sidewall Saw.SerumPreset`

Restrained trance saw support. A quiet saw core with measured stereo analog doubles. An envelope brightens the front for chord changes and settles into a compact sustain.

*Play:* Play MIDI 60/67/72 for 1.0 s at velocity 82, then 63/70/75. Let each note-off ring before the next.

*Check:* Mono retains the root and chord shape. At maximum Spread the saw must leave a clear center for the main synth and vocal.

*Macros:* **Spread** (default 31): 0 = Closer analog doubles; 100 = Larger pan separation around the centered saw

#### Vowel Cloth
`03 Classic Layers/Pads & Sustains/Vowel Cloth.SerumPreset`

Soft synthetic choir bed. A sine foundation and two high partials color a single resonant band. A slow vocal-shaped swell brings the upper tone in softly enough to sit behind a real voice.

*Play:* Hold 58/62/65 for 2.2 s at velocity 74. Test a single uneventful note at MIDI 69.

*Check:* Listen for a quiet vowel under the chord rather than a whistle. Verify the shaped band stays present across the displayed register.

*Macros:* **Vowel** (default 28): 0 = Darker rounded tone; 100 = Higher resonant focus

#### Undercoat Brass
`03 Classic Layers/Pads & Sustains/Undercoat Brass.SerumPreset`

Soft synth-brass cushion. A fast filter opening reveals a saw and short octave bloom. The note body sits down under chords with a small, centered shape.

*Play:* Play 55/62 for 0.43 s at velocity 80 and 58/65 at 104. Compare the opening envelope on both attacks.

*Check:* The note should rise promptly with a rounded attack, then let the lead regain the upper mids. The center stays audible at low velocity.

*Macros:* **Reed** (default 24): 0 = Rounder brass body; 100 = More voice-filter edge and density

#### Quiet Octave
`03 Classic Layers/Pads & Sustains/Quiet Octave.SerumPreset`

Floating sine-and-air bed. A pair of softly pitched sine layers and a tiny band of pink-noise air. The upper sine arrives early enough to blend into the chord, then falls away before the root.

*Play:* Hold 60/64/69 for 2 s at velocity 74. Take Breath from 0 to 100 and listen in stereo and mono.

*Check:* The noise should stay below the pitch center, and a short note still gives a rounded pure tone.

*Macros:* **Breath** (default 22): 0 = Clear pitch with trace air; 100 = More filtered air over the same notes

#### Velvet Curtains
`03 Classic Layers/Pads & Sustains/Velvet Curtains.SerumPreset`

Damped midrange chord hold. Two pulse-like tones of different width hold softly against each other. A narrow upper-mid cut and small low-drive finish make this a close, almost dry layer.

*Play:* Play MIDI 57/64 at velocity 75, then 60/67 at 92. Hold about 1.2 s per dyad.

*Check:* Listen for steady spelling of both chord tones while the late beating and low-level chorus remain secondary.

#### Felt Ledger
`03 Classic Layers/Keys, Organs & Stabs/Felt Ledger.SerumPreset`

Synthesized felt-style chord keys. A soft tine body, a small dark contact and a simple high partial that vanishes early. Accents reveal hammer detail then return to the same warm key.

*Play:* Play MIDI 53/57/60 at velocity 65 for 0.48 s, then 57/60/64 at velocity 93 for 0.55 s. Repeat the same chord four times.

*Check:* Check that the quieter notes retain pitch and the strike reads as dull contact on accents. If the transient seems loud in context, compare the Touch macro minimum.

*Macros:* **Touch** (default 36): 0 = Pitched strike and almost no noise contact; 100 = Clearer dark contact on the front

#### Tine After Hours
`03 Classic Layers/Keys, Organs & Stabs/Tine After Hours.SerumPreset`

Tremolo electric keys. A rounded FM-style table carries the body while an upper tine rings briefly on every note. A gentle volume tremolo is felt mostly on held voicings.

*Play:* Voice MIDI 57/64/67/71 for 1.5 s at velocity 73, then 53/60/64/69 at velocity 87. Use one 0.18 s accent to compare the shorter strike.

*Check:* The modulated tone should get a soft tremolo behind the intact center. Verify that soft strikes stay articulate and that a four-note chord stays balanced.

*Macros:* **Tremolo** (default 38): 0 = Stable key level; 100 = More audible short-amplitude sway

#### Streetlight Reed
`03 Classic Layers/Keys, Organs & Stabs/Streetlight Reed.SerumPreset`

Reed electric piano-style keys. A pulse core with a softer sine body and a short folded overtone. Accented strikes drive the filter harder for a short bark.

*Play:* Stab MIDI 57/60/64 at velocities 60, 81 and 108 with 0.28 s gates. Compare the highest hit alone and against bass.

*Check:* The harder strike should gain midrange bark without a big loudness leap. Quiet strikes still spell the chord.

#### Three Drawbars
`03 Classic Layers/Keys, Organs & Stabs/Three Drawbars.SerumPreset`

Steady additive organ. The fundamental, octave and approximate third harmonic are separate oscillators. The highest partial is independently adjustable while the core remains even.

*Play:* Play 55/58/62 at velocity 83 for 1.1 s, and repeat in a higher inversion around MIDI 67. Sweep Third Drawbar.

*Check:* A simple full chord should remain audible at minimum, and the added partial at maximum should feel like organ color.

*Macros:* **Third Drawbar** (default 24): 0 = Less upper organ color; 100 = More third-harmonic color

#### Garage Keybed
`03 Classic Layers/Keys, Organs & Stabs/Garage Keybed.SerumPreset`

Gated organ stab. A tonewheel-style midrange root with a briefly stronger octave and a hollow square undertone. The rhythm comes from the short amp envelope and note-off.

*Play:* Play MIDI 60/63/67 at velocity 92 for 0.15 s, then 62/65/69 at velocity 80 for 0.11 s. Try both on shuffled offbeats around 134 BPM.

*Check:* The chord has a solid front, repeats cleanly, and clears before the backbeat without becoming a bass note.

*Macros:* **Room** (default 27): 0 = Dry rhythmic organ; 100 = A little more reflected organ tail

#### Painted Strings
`03 Classic Layers/Keys, Organs & Stabs/Painted Strings.SerumPreset`

Short analog string stab. A saw stroke, a shorter wide analog shadow and a quick high-pass color form an immediate classic chord stab.

*Play:* MIDI 60/67/72 for 0.19 s at velocity 89 and 62/69/74 for 0.14 s at 76. Try a soft hit after a louder one.

*Check:* The string stab should stay short after note-off, with sharp chord definition and no unstable stereo fundamental.

#### Small-Room Grand
`03 Classic Layers/Keys, Organs & Stabs/Small-Room Grand.SerumPreset`

Factory piano for chord support. A factory baby grand with a short synth release and a lightly softened upper note response. This is the clean piano option before full-production layers.

*Play:* Play 55/62/67 at velocity 65 for 0.64 s, followed by 58/62/65 at velocity 100. Try both single notes and repeated accents.

*Check:* Verify the installed grand, velocity expression and tuning across MIDI 48–80. Compare factory-lane dynamics before adjusting the recipe. Check that amp release remains musical.

*Macros:* **Room** (default 23): 0 = Clean close piano; 100 = More room around the hammer and body

#### Slow-Bloom Sine
`03 Classic Layers/Lead Doubles & Replies/Slow-Bloom Sine.SerumPreset`

Gliding sine lead. A central sine glides between notes. Soft attack blunts the click, delayed vibrato grows on held notes, and two quiet fine-shifted copies and a short chorus add dimension.

*Play:* Play MIDI 64→67→69 with 0.17 s notes and about 20 ms overlaps, then hold 72 for 1.35 s. Also try 35 ms gaps and confirm whether Always glide suits the pattern.

*Check:* Verify the smooth onset, detached and overlapped glide, the delay before vibrato, and that the center holds in mono. At Voice 100 check that vibrato leaves the sustained note easy to identify.

*Macros:* **Voice** (default 39): 0 = Steady hold after the glide; 100 = More audible delayed vibrato

#### Fifth in the Hall
`03 Classic Layers/Lead Doubles & Replies/Fifth in the Hall.SerumPreset`

Sine lead with pitched replies. A dry lead sends a quiet voice-shaped answer at an upper fifth and a later octave. The replies use two oscillator gains and discrete envelope LFO curves.

*Play:* Hold MIDI 64 for 0.72 s at velocity 83 and listen for both replies. Repeat with 0.22 s gates. Then play MIDI 64/67/69 as separate notes.

*Check:* Check B arrives first, C follows, both gains return to zero, and the played note remains the front. Short gates may shorten later replies through ENV 1 release.

*Macros:* **Answers** (default 58): 0 = Dry sine and its room only; 100 = Both tuned replies more audible

#### Wire Outline
`03 Classic Layers/Lead Doubles & Replies/Wire Outline.SerumPreset`

Thin square countermelody. A filtered square with a brief high harmonic at the front. Its dry mono body articulates broken motifs without gaining extra width or a long tail.

*Play:* Play MIDI 62→65→67 in 0.14 s notes at velocities 70/91/78. Hold the last note for 0.48 s.

*Check:* Hear a defined first click followed by a thin center. The response should stay audible at low level and leave the main lead forward.

*Macros:* **Edge** (default 25): 0 = Less peaky square; 100 = More filter bite around the square

#### Amp Trace
`03 Classic Layers/Lead Doubles & Replies/Amp Trace.SerumPreset`

Narrow saw melody double. A held saw with a short bright onset and a little separate analog shadow. The small midrange peak keeps a quiet layer audible in loud instrumentals.

*Play:* Play MIDI 65→67→70 with a 0.20 s gate at 83 and then lower to 65 velocity. Compare a single-note layer under a wider hook.

*Check:* Check that the doubled melody stays centered. The filter envelope should provide shape without a long whistle.

*Macros:* **Amp** (default 25): 0 = Softer saw body; 100 = More midrange density

#### Breath Line
`03 Classic Layers/Lead Doubles & Replies/Breath Line.SerumPreset`

Soft flute double. A close flute form with a short pink-noise breath and a faint sine center. Notes start softly, and the breath responds through its own damping envelope.

*Play:* Play MIDI 67, 69 and 72, alternating 0.22 s and 0.75 s holds at velocity 76. Try Breath at minimum and maximum.

*Check:* Confirm the selected flute frame is sounding throughout the range, that the pitch center survives mono, and that the breath remains below the pitched portion.

*Macros:* **Breath** (default 46): 0 = Pure flute and sine center; 100 = More front-edge airflow

#### Second Register
`03 Classic Layers/Lead Doubles & Replies/Second Register.SerumPreset`

Quiet upper-octave double. Two soft sine-derived voices play an octave above the input, one quieter and a little wide. A brief harmonic crest gives the otherwise steady line enough presence at a very low mix level.

*Play:* Copy a simple phrase in MIDI 57–67. Try 0.17 s gates and 0.6 s holds, matched against its source one octave down.

*Check:* The octave should disappear gracefully when brought down. In mono at the wettest setting the pitch remains clear without a whistling edge.

*Macros:* **Trace** (default 25): 0 = Close octave double; 100 = More audible late field

#### Soft Clock
`03 Classic Layers/Plucks & Rhythm/Soft Clock.SerumPreset`

Muted sine pulse. A centered, short sine with a tiny octave tip and a damped touch. Uneven velocities add rhythm without changing the sound’s job.

*Play:* At 144 BPM play MIDI 60/64/67/64 on eighths with 95 ms gates and velocities 62/86/69/76.

*Check:* The bottom note should remain audible over the kick and the highest note should stay quieter than the hat in the full mix.

#### Radio Arp
`03 Classic Layers/Plucks & Rhythm/Radio Arp.SerumPreset`

Filtered saw pulse. A saw has a short opening envelope and a restrained overtone doubling the input. Held notes still describe chord changes because the filtered tail keeps a small harmonic body.

*Play:* At 136 BPM play 64/67/72/67 on eighth notes at velocities 80/66/96/71 with gates of 85–103 ms.

*Check:* The sweep must read on quiet hits and stop behind the next event. At top Filter push listen for competition with the snare.

*Macros:* **Filter push** (default 28): 0 = Darker ticking saw; 100 = Brighter pointed saw pluck

#### Palm Harmonics
`03 Classic Layers/Plucks & Rhythm/Palm Harmonics.SerumPreset`

Muted string-like pluck. A stable string fundamental, a brief second harmonic and a small upper contact simulate a plucked string in a modest way. Per-note fine drift is limited to the quiet upper layer.

*Play:* Alternate MIDI 57/64 then 60/67 at velocity 76 for 0.25 s. Try a 0.12 s palm-muted accent at velocity 95.

*Check:* Check that the contact is short, the held tone reads as in tune and soft dyads retain spacing in mono.

#### Wooden Notes
`03 Classic Layers/Plucks & Rhythm/Wooden Notes.SerumPreset`

Small melodic wood mallet. A strong pitched tone has a short first upper partial and a tiny detuned top tap. Timbre changes mainly from damping and velocity.

*Play:* Tap MIDI 60/65/67 at velocities 67/86/78 with 0.18 s gates. Try a two-note octave in the quieter verse.

*Check:* Confirm the center is recognizably tuned and the upper transient dies before the next hit. Check that the quiet octave does not become too percussive.

#### Small Chime
`03 Classic Layers/Plucks & Rhythm/Small Chime.SerumPreset`

High bell support. A thin, pitched bell that carries a short inharmonic overtone across the note attack, then settles into an unambiguous note.

*Play:* Play MIDI 72→76→79 at velocity 67, with 0.19 s gates and 0.32 s between starts. Leave the last note for an extra 0.45 s.

*Check:* Over a chord the immutable root should stay clearer than the attack partial. Reverb should show at phrase endings without a pitch cloud.

*Macros:* **Halo** (default 23): 0 = Closer note ends; 100 = More room around the bell

#### Offbeat Pulse
`03 Classic Layers/Plucks & Rhythm/Offbeat Pulse.SerumPreset`

Soft pulse pluck for shuffled keys. A hollow pulse tone has a short harmonic lip and a warm, dry tail. Velocity adds color on the subdivision accents.

*Play:* At 134 BPM play MIDI 62/69, then 65/72 as 92–115 ms dyads. Place the weak subdivision about 13–17 ms late in the audition.

*Check:* The late hits should read as clear individual notes. At harder strikes the harmonic lip should stay under the louder percussion.

#### Clean Floor
`03 Classic Layers/Bass Layers/Clean Floor.SerumPreset`

Supporting sine sub. A plain, close sine bottom with a gentle entrance and small tape harmonics. There is one stable pitch center throughout the hold.

*Play:* Play MIDI 29/32/36 for 0.45–0.8 s at velocity 90. Try 140 ms taps around the dry kick and listen in mono.

*Check:* Check settled pitch, block-to-block level, note-off clicks, and low-frequency clarity with the kick. If small playback hides the pitch, use B02 rather than raise the sub excessively.

#### Round Triangle
`03 Classic Layers/Bass Layers/Round Triangle.SerumPreset`

Rounded melodic bass. A centered triangle carries the root with a low level of built-in odd harmonics. The low-pass opens slightly under accents and a short octave top falls away.

*Play:* Play MIDI 31, 34 and 36 as 0.19–0.36 s gates at velocities 78/92/83. Leave at least a small gap after the last note before the kick.

*Check:* The shorter notes should be readable at low volume, and the octave lift should recede before the bass finishes.

#### Phone Shadow
`03 Classic Layers/Bass Layers/Phone Shadow.SerumPreset`

Midrange bass double. A single narrow, lightly overdriven saw voice concentrates on harmonics above the sub. It makes an existing 808 pattern audible on smaller speakers.

*Play:* With a main bass on MIDI 31 and 34, audition the shadow at 43 and 46, each with a 0.34 s gate. Compare the bass with and without this layer at matched overall loudness.

*Check:* Check that it adds pitch clarity and leaves the main sub balance stable. Verify mono and compare on a small speaker.

*Macros:* **Detail** (default 24): 0 = Muted midrange trace; 100 = Stronger driven presence

#### Offbeat Current
`03 Classic Layers/Bass Layers/Offbeat Current.SerumPreset`

Club offbeat bass. A saw plus sine body with a softened front. The bass takes a short time to fill its filter range and leaves gaps for four-on-the-floor kicks.

*Play:* At 136 BPM audition MIDI 31 on the eighth-note offbeats with 120–145 ms gates. Compare with a longer 220 ms gate to hear the release under the kick.

*Check:* Verify the intended gap to the following kick with the shorter gates. Keep the root centered and audible when the filtered saw opens.

*Macros:* **Current** (default 30): 0 = Rounder filter opening; 100 = More drive as the offbeat fills out

#### Picked Floor
`03 Classic Layers/Bass Layers/Picked Floor.SerumPreset`

Picked synth-bass for guitar arrangements. A solid triangle and saw bass voice with a small high pick transient. Soft accents retain the pitch, and harder accents add a bit of amp-like edge.

*Play:* Try MIDI 40/43/45 and 40 with 0.24 s gates at velocities 75/91/83/104. Test with a low guitar part entering on the same subdivision.

*Check:* The harder note should sound picked rather than clipped away. Under guitars, the bass line remains legible without adding clouds of low mids.

## 04 Idle Signals

### How to play the trilogy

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

### Release audition

| Check | How to run it | What should happen |
| --- | --- | --- |
| Asset and load | Open pilot files in Serum after stock generation and inspection. Repeat on a clean installation for III04B with the generated table installed. | Correct tables and shapes load, with no unexplained default table substitution. The audible frames and their scans match the test in each recipe. |
| Level and polyphony | Try velocities 45, 80 and 110. Play each patch at its written audition register, then hit repeated bass notes, dense five-note chords on the polys, and a chord with its previous tail still ringing. Listen again at matched output level. | Usable level without clipping. Accents remain proportional. Voice stealing, if it occurs above the design voice count, avoids surprising cuts during the intended playing pattern. |
| Routing and motion | Use a verification copy to compare dry with wet, or temporarily compare a hero layer in isolation. Check LFO free, retrig and one-shot behavior where used. On II09 compare detached and overlapped notes. | Sources reach the listed filter and rack. II09 glides on the written overlap. The core arpeggio voices have one pluck per played note. |
| Macro range | Test 0, written default and 100 for each macro. Then test both controls at maximum on I01, II01, III07, III09 and III10. | The named function is audible across the range. No resonant spike, buried dry note, extreme drift or unintended clipping. |
| Spectrum and aliasing | Compare I01, II01 and III07 with the same voicing. Sweep MIDI 48–84 on II01 and II11 with low and high FX mix. Compare II08 against the kick with a spectrum check and in mono. | The eras can be identified from the notes and tails at matched level. Grain varies with register and stays subordinate at default. The sine bass keeps a stable center. |
| Reflection and mono | Compare I09, II12 and III09 as short cues in stereo, mono and on a small speaker. On III01, III09 and III11 isolate the onset and the delayed hall return. | The direct cues survive folding to mono. Volume III's late reflection is audible as depth. Volume I's close room and Volume II's crisp space occupy less of the phrase. |
| Removal from a mix | Use each texture with its recommended layering partner, then mute it. Try the cross-volume arrangement at its intended BPM. | Textures give the scene an audible floor and leave notes, drums and voice intelligible. The sub stays defined and the long hall has room to decay. |

### Presets

#### Isobars After Midnight
`04 Idle Signals/01 End of Transmission/Isobars After Midnight.SerumPreset`

Pad. A softly bowed weather-map bed. Two close, slightly offset voices open slowly, then drift together like one tape transport.

*Play:* MIDI [53, 60, 64, 67] at velocity 70 for 6 s. Hold the chord through one slow drift cycle, then leave 2 s for its release.

*Check:* With Tracking at 100 the chord should wander as a unit. Listen for repeated vibrato or detuning strong enough to blur the fourth voice.

*Macros:* **Tracking** (default 36): 0 = Steady pitch; 100 = Shared slow pitch drift · **Hiss** (default 12): 0 = Buried pink noise; 100 = Audible filtered hiss

#### Regional Strings
`04 Idle Signals/01 End of Transmission/Regional Strings.SerumPreset`

Pad. Soft, muted broadcast strings with a pulse edge that slowly changes shape. Keep the chord distinct enough to voice under a spoken line.

*Play:* MIDI [55, 62, 65, 69] at velocity 66 for 3 s. Try the same chord an octave up and stagger the upper notes by 40 ms.

*Check:* Compare both registers. The Sweep endpoint should lift the muted string color while leaving consonants room above the patch.

*Macros:* **Sweep** (default 22): 0 = Dark reeds; 100 = More top on the strings

#### Page 204
`04 Idle Signals/01 End of Transmission/Page 204.SerumPreset`

Keys. A small electric piano with a hard tine that softens into a dry, almost hollow body. The high harmonic only visits the attack.

*Play:* Play MIDI [52, 59, 62, 66] at velocities 48 and 94 with 300 ms gates. Use an 80–94 BPM lounge comp.

*Check:* The held body should stay stable when played softly. At Tine 100 check hard octaves for a brittle double hit.

*Macros:* **Tine** (default 10): 0 = Decaying attack overtone; 100 = More tine carried into the body

#### Local Forecast Mallet
`04 Idle Signals/01 End of Transmission/Local Forecast Mallet.SerumPreset`

Pluck. Dry, wooden-sounding strikes with a brief metallic partial that disappears into the fundamental. The pitches stay centered through fast chord fills.

*Play:* Play MIDI 63–67–70–74 at 92 BPM in straight eighths, with gates of 120 ms. Alternate velocity 52 and 98.

*Check:* The upper partial should read as contact. At Strike 100, hold MIDI 76 and check that the clang still ends before the body.

*Macros:* **Strike** (default 28): 0 = Soft wood; 100 = More upper partials audible

#### Community Bulletin
`04 Idle Signals/01 End of Transmission/Community Bulletin.SerumPreset`

Keys / Brass. A mellow synth-brass swell for short, jazzy chord pushes. A filter attack lets the chord speak after its onset, then settles into a small speaker.

*Play:* At 88 BPM, stab MIDI [55, 58, 62, 65] for 210 ms. Repeat with a 600 ms gate to hear the filter settle.

*Check:* The short notes must speak without a click. Play an extended chord at Brass 100 and check that the distortion still feels like warmth.

*Macros:* **Brass** (default 22): 0 = Soft round swell; 100 = Stronger tape harmonics

#### Hotel Channel Bass
`04 Idle Signals/01 End of Transmission/Hotel Channel Bass.SerumPreset`

Bass. Centered triangle with a brief pulse attack under the finger. The low note hangs together on TV-sized speakers and in a modern low end.

*Play:* MIDI 36–39–43 at velocity 80, with 200–440 ms gates and no overlap. Check the same pattern beneath I03.

*Check:* In mono, Edge should emphasize the attack layer and leave the triangle pitch intact. Check the lowest intended root against a kick.

*Macros:* **Edge** (default 48): 0 = Triangle alone; 100 = Brief upper pulse color

#### Coax Low End
`04 Idle Signals/01 End of Transmission/Coax Low End.SerumPreset`

Bass. A slightly nasal saw-style bass with softened peaks. Brief cutoff motion gives it enough articulation to carry a two-note loop.

*Play:* MIDI 33–36–38 at 84 BPM with 180 ms gaps between gates. Compare short strikes and one 900 ms sustain.

*Check:* The layer below should reinforce the root without making MIDI 33 boomy. At Dull 100 the notes should still be readable on a small speaker.

*Macros:* **Dull** (default 24): 0 = Firmer low-mid note; 100 = Softer edge and rounder attack

#### Tape-Sag Caption
`04 Idle Signals/01 End of Transmission/Tape-Sag Caption.SerumPreset`

Lead. A rounded mono line enters a little flat and settles into pitch. A quieter octave and a second, much smaller flutter lift the upper trace.

*Play:* Play MIDI 60, 64, 67 and 69 at velocity 78 with gates around 420 ms. Put a 180 ms gap between the first two notes.

*Check:* Every onset should settle in tune. At Flutter 100 the late movement should remain smaller than the deliberate opening sag.

*Macros:* **Flutter** (default 24): 0 = Only the onset sag; 100 = Small flutter on the held lead

#### Before the Station ID
`04 Idle Signals/01 End of Transmission/Before the Station ID.SerumPreset`

Chime / Ident. A compact two-stage ident with an initial clear bell and a lower body that stays on after the overtones die. Play your own notes for the station melody.

*Play:* Play MIDI 66, 71, 68 with onsets at 0, .24 and .56 s, velocity 73/86/68 and gates .18/.20/.44 s.

*Check:* The opposing decays should read clearly on a small mono speaker. Leave enough room for an original three-note contour to be recognizable.

*Macros:* **Room** (default 28): 0 = Small dry ident; 100 = A little more room after the cue

#### Cabinet Hum
`04 Idle Signals/01 End of Transmission/Cabinet Hum.SerumPreset`

Drone / Texture. A low electrical fundamental and second harmonic underneath a dusty air layer. Designed as a held cue with no chord voicing.

*Play:* Hold MIDI 31 for a roughly 49 Hz fundamental or MIDI 34 for roughly 58 Hz at A4 = 440 Hz, velocity 60. Hold for 8 s and leave 1 s between cues.

*Check:* Check that the hum stays centered and the second harmonic survives on a small speaker. These are musical stand-ins for 50/60 Hz mains cues. Confirm the actual note frequencies if calibration matters.

*Macros:* **Coil** (default 20): 0 = Deeper, smoother hum; 100 = More audible upper buzz

#### Raster Search
`04 Idle Signals/01 End of Transmission/Raster Search.SerumPreset`

Noise / Transition. A band-limited opening of pink static with a quick dropout after the strongest burst. This is the gap between channels.

*Play:* Trigger MIDI 60 at velocity 68 for 2.4 s. Try a second take cut off after 460 ms to turn it into a fill.

*Check:* The irregular drop should be audible in the sustained version, and the BP sweep should avoid a loud whistling peak.

*Macros:* **Tuning** (default 20): 0 = Diffuse static; 100 = More focused noise peaks

#### Bars Without Picture
`04 Idle Signals/01 End of Transmission/Bars Without Picture.SerumPreset`

Poly Keys / Organ. An almost still organ with clean lower intervals and a slowly wavering higher rank. It ties the foreground melody to a cue that could play indefinitely.

*Play:* At 76 BPM play MIDI [53, 60, 65, 69] for one bar, then [55, 62, 65, 70]. Change only two fingers if playing legato between chords.

*Check:* Check sustained seconds for manageable beating and fair mono balance. The upper rank should never sound like a separate hidden chord.

*Macros:* **Drawbar** (default 24): 0 = Soft octaves; 100 = More third harmonic

#### Save Slot Weather
`04 Idle Signals/02 Memory Card Lobby/Save Slot Weather.SerumPreset`

Pad. A crisp digital chord bed with a short repeating change in decay color. A small downsample blend leaves grain at the fringe while the chord stays legible.

*Play:* MIDI [50, 57, 60, 64] at velocity 69 for 4 s. Repeat the chord an octave up, then compare Grain 0 and 100 over a 164 BPM break.

*Check:* At Grain 100, listen for a little more note-dependent grit up high. Lower voices should remain pitched and the moving table should avoid abrupt edges.

*Macros:* **Grain** (default 30): 0 = Clean digital edge; 100 = Audible downsample fringe · **Space** (default 24): 0 = Compact halo; 100 = More cold reverb behind the chord

#### Lobby Without a Player
`04 Idle Signals/02 Memory Card Lobby/Lobby Without a Player.SerumPreset`

Pad / Choir. A synthetic vowel-like bed with a clear center and an upper layer that arrives slowly. Its breath comes from noise through a fixed bandpass shared by the pitched layers.

*Play:* Hold MIDI [55, 62, 67, 69] at velocity 74 for 5 s. Try MIDI [60, 67, 72, 74] at the same level.

*Check:* Both positions should carry enough stable pitch to imply the chord. Check Breath 100 for a hiss ceiling and compare the stereo side in mono.

*Macros:* **Breath** (default 24): 0 = Focused vowel; 100 = Audible air through the passband

#### Car Select After Rain
`04 Idle Signals/02 Memory Card Lobby/Car Select After Rain.SerumPreset`

Pad / Strings. Breezy upper-register strings with a small metallic sweep along the sides. The short release leaves the onset of the next break intact.

*Play:* At 168 BPM, play [57, 64, 69, 71] for one bar, then [55, 62, 67, 69]. Try Dial 0 and 100 at matched level.

*Check:* The flanger should trace the chord without flattening the root in mono. Check how much tail remains at the next snare.

*Macros:* **Dial** (default 29): 0 = Faint metallic movement; 100 = A more visible flange sweep

#### Memory Card Glass
`04 Idle Signals/02 Memory Card Lobby/Memory Card Glass.SerumPreset`

Keys. A bell-tipped electric key with a compact, clean body. A high sine overtone contributes a hard edge for a few frames of the note.

*Play:* Play MIDI 59, 64, 66, 71 at velocities 51/72/101/85 with 220 ms gates, then a sustained dyad [64, 69].

*Check:* At Glass 100, accents should brighten the onset while the high layer decays quickly. Check that repeated notes remain distinct against a break.

*Macros:* **Glass** (default 49): 0 = Smooth digital key; 100 = Harder bell-tipped accent

#### Cursor Step
`04 Idle Signals/02 Memory Card Lobby/Cursor Step.SerumPreset`

UI / Percussion. One dry navigation click with a tuned body beneath a short, bright ping. It can mark rhythm at sixteenth-note speeds.

*Play:* At 168 BPM repeat MIDI 77 four times in sixteenths, velocity 62/80/91/62 and gates of 40–65 ms. Transpose down an octave for a lower cue.

*Check:* The repetitions should stay clearly divided and the noise transient should keep its click identity without a pop or excess width.

*Macros:* **Tick** (default 52): 0 = Clean ping; 100 = More fingertip click

#### Invalid Slot
`04 Idle Signals/02 Memory Card Lobby/Invalid Slot.SerumPreset`

UI / Alert. A rounded initial confirmation tone sours briefly as an adjacent overtone emerges. One keypress provides the gesture, with no pitch sequence encoded.

*Play:* Tap MIDI 69 at velocity 77 with a 310 ms gate. Try 100 ms followed by 420 ms to hear how the later layer responds to release.

*Check:* The dissonant layer should arrive after the opening. At Warning 100 it should still be much quieter than the main tone.

*Macros:* **Warning** (default 56): 0 = Plain acknowledgment; 100 = Delayed dissonant upper tone

#### Rubber Checkpoint
`04 Idle Signals/02 Memory Card Lobby/Rubber Checkpoint.SerumPreset`

Pluck / Arp voice. A tuned synthetic mallet with a descending resonant filter and a momentary downward pitch settle. It will carry a quick arpeggio without filling the whole bar.

*Play:* Program MIDI 60–67–74–70 as sixteenth notes at 164 BPM, gate 65 ms, velocity 80/68/93/74.

*Check:* At Spring 100 the sweep should read as rubber on each strike. If short gates leave a click, verify ENV 1 timing and the native release.

*Macros:* **Spring** (default 48): 0 = Resonant mallet; 100 = More bend on the upper strike

#### Breakwater Sine
`04 Idle Signals/02 Memory Card Lobby/Breakwater Sine.SerumPreset`

Sub Bass. A nearly pure centered oscillator with an understated transient shaped by the amp alone. This is the low end that can sit under a fast drum break.

*Play:* At 170 BPM play MIDI 33, 36, 38 with gates of 95, 145 and 185 ms, velocity 78. Try each root against the kick in mono.

*Check:* Verify the Basic Shapes frame is sinusoidal by spectrum. Check Weight 100 against the kick and confirm that short gates stay intelligible.

*Macros:* **Weight** (default 16): 0 = Lighter output; 100 = Fuller sine level

#### Slip Road
`04 Idle Signals/02 Memory Card Lobby/Slip Road.SerumPreset`

Rolling Bass. Centered triangle depth plus a soft, moving higher band. It glides on intentional overlaps and keeps the spaces between separately gated notes.

*Play:* At 166 BPM sequence 36–36–39–34. Overlap the second and third notes by 28 ms, then leave the rest detached. Try velocities 72–91.

*Check:* Verify the overlap behavior on the installed instrument. Center the bass, and check that Motor 100 animates mostly the audible midrange.

*Macros:* **Motor** (default 45): 0 = Steady upper band; 100 = Rolling upper-band amplitude

#### Bypass Chord
`04 Idle Signals/02 Memory Card Lobby/Bypass Chord.SerumPreset`

Jungle Stab. A compact, chorused minor-ninth stab with tight note-off. The bright upper layer is trimmed with an amp decay and sits above the break's low end.

*Play:* At 164 BPM, play [53, 60, 63, 67, 68] for 95 ms on the offbeat. To spread the voicing, lift 67 to 79.

*Check:* Confirm all five held pitches are heard. The next snare should stay defined with Tail at its default. At 100 audition more space between stabs.

*Macros:* **Tail** (default 17): 0 = Tight stab with a short halo; 100 = More cold room in gaps

#### Sector Lid
`04 Idle Signals/02 Memory Card Lobby/Sector Lid.SerumPreset`

Pitched Percussion. A short metallic hit with separate pitch and noise decays. A touch of downsample emphasizes the brittle rim at high pitches.

*Play:* Use MIDI 64 as a rim accent at 168 BPM. Try velocity 62/100 and transpose it to MIDI 76. Keep gates around 100 ms.

*Check:* The high-note grain should be brief. Play a low hit next to the kick and make sure the swept body still ends promptly.

*Macros:* **Raster** (default 20): 0 = Mostly clean edge; 100 = More brittle downsample color

#### Drive Bay Pending
`04 Idle Signals/02 Memory Card Lobby/Drive Bay Pending.SerumPreset`

Sweep / Ident. A single held note starts as a stable tone, then adds an upper cue and a cold wash. It suggests an interface state change while leaving the melody to the player.

*Play:* Hold MIDI 55 at velocity 72 for 2.2 s. Add MIDI 67 after the first gate finishes if a second cue is needed.

*Check:* The bright layer should arrive after the dry pitch, and the sweep should build once with no jump back before note-off.

*Macros:* **Reflection** (default 32): 0 = Subdued response; 100 = Longer-feeling cold space from more wet signal

#### Atrium Tines
`04 Idle Signals/03 Atrium Screensaver/Atrium Tines.SerumPreset`

Keys. A glossy tine piano with a centered body and a wide sheen. The chord lands cleanly before its reflection comes back from the room.

*Play:* At 92 BPM play MIDI [53, 60, 64, 67, 69] at velocities 58 and 92 with 430 ms gates. Leave a full beat after the second chord.

*Check:* Hear the dry strike before the hall. On a dense chord at Atrium 100 check that the bright tail stays comfortably behind the direct note.

*Macros:* **Atrium** (default 27): 0 = Close tine piano; 100 = More late hall around the dry chord

#### Directory Vibraphone
`04 Idle Signals/03 Atrium Screensaver/Directory Vibraphone.SerumPreset`

Keys / Mallet. A clear vibraphone-like struck tone where upper partials die sooner than the body. A slow amplitude motion suggests a motor after the attack.

*Play:* Play MIDI [60, 64, 67, 71] at velocity 72 and let the chord ring for 2 s. Test one melody note against the full chord.

*Check:* Motor max should become audible after the strike. Check that the entire chord still has an intelligible center in mono with the chorus active.

*Macros:* **Motor** (default 35): 0 = Steady resonant body; 100 = More pronounced tremolo

#### Sun Through the Directory
`04 Idle Signals/03 Atrium Screensaver/Sun Through the Directory.SerumPreset`

Lead / Flute. A soft synthetic flute enters on a high sliver of air, then develops a clean, slightly resonant note. Play it sparsely over lounge chords.

*Play:* MIDI 69–74–76, gates .50/.32/.78 s, velocity 62/76/69. Hold the last note through the vibrato rise.

*Check:* Check the flute frame with OSC A isolated during verification. The high notes should stay open and the note onset should carry some breath at Air 100.

*Macros:* **Air** (default 35): 0 = Clean flute onset; 100 = More filtered breath on the attack

#### Waterline Contact
`04 Idle Signals/03 Atrium Screensaver/Waterline Contact.SerumPreset`

Pluck / Droplet. Two differently swept sines make a quick liquid contact and leave a clean pitched bead behind. The effect draws on a bubble's short resonance.

*Play:* Play MIDI 69, 76, 71, 74 in eighths at 104 BPM, velocity 73. Compare 50 and 160 ms gates with Ripple at 0 and 100.

*Check:* The pitch should settle before the note reads as a separate tone. Check for a papery knock or an upper oscillator that overhangs the fundamental.

*Macros:* **Ripple** (default 46): 0 = One round droplet; 100 = A brighter counter-sweep that decays quickly

#### Glass Beads in Sequence
`04 Idle Signals/03 Atrium Screensaver/Glass Beads in Sequence.SerumPreset`

Pluck / Arp voice. A little glass transient over a thin clean body, designed to leave space between notes as each reflection arrives. The pattern lives in the played MIDI.

*Play:* At 112 BPM sequence MIDI 64–71–76–78 in sixteenths and gates of 62 ms. Accent only the last note.

*Check:* The pitched middle should remain legible as Bevel opens. Listen for the late space to connect successive notes without making two dry attacks.

*Macros:* **Bevel** (default 28): 0 = Soft glass body; 100 = More upper harmonics in the bead

#### Airlock Bubbles
`04 Idle Signals/03 Atrium Screensaver/Airlock Bubbles.SerumPreset`

Pluck / Resonant FX. A softly opening bandpass makes a vowel-like bubble over a short pitched signal. The cavity impression comes from resonance sweeping across harmonics.

*Play:* MIDI 57–62–69 with 110–160 ms gates at velocity 72. Compare the order of the tone and vowel on each note.

*Check:* Listen across MIDI 55–77 at Cavity 100. Reject stinging resonant peaks and any note that loses its pitch completely.

*Macros:* **Cavity** (default 24): 0 = Soft resonant pluck; 100 = More distinct vowel center

#### Skybridge Horizon
`04 Idle Signals/03 Atrium Screensaver/Skybridge Horizon.SerumPreset`

Pad. A wide, slow PWM chord with a clear middle and a smooth higher layer that opens later. Designed for spread voicings with a visible top note.

*Play:* Hold MIDI [55, 62, 66, 69, 71] for 5 s at velocity 70. Omit 55 when pairing it with a sub patch.

*Check:* The fifth and upper extensions should survive mono. At Skylight 100 check the late bloom against a vocal or high melodic line.

*Macros:* **Skylight** (default 22): 0 = Quiet upper bloom; 100 = Brighter held upper band · **Atrium** (default 26): 0 = Lighter space around the pad; 100 = More late hall

#### Aquarium Screensaver
`04 Idle Signals/03 Atrium Screensaver/Aquarium Screensaver.SerumPreset`

Pad / Air Bed. An upper wash with recorded-air-like movement from filtered noise, a soft flute color and tonal anchor. The sources change balance while the environment feels still.

*Play:* Hold MIDI [60, 67, 74] spread over 4–7 s. Let the note fully release, then try a single MIDI 69 at Halo 100.

*Check:* Check the Pink layer across three held notes for noise buildup. Listen for a gradual shift in color on the sustained note.

*Macros:* **Halo** (default 28): 0 = Focused tone with air; 100 = More reverb around the steady center

#### Welcome Screen at Noon
`04 Idle Signals/03 Atrium Screensaver/Welcome Screen at Noon.SerumPreset`

Startup Chime. A soft attack followed by one brief upper light and a much later room arrival. Play an original phrase of two or three notes.

*Play:* Play MIDI 64, 69, 71 with starts 0, .31, .68 s, velocities 69/79/63, gates .27/.23/.65 s.

*Check:* Make sure the reverb follows the played note and avoids a loud beat between high partials. Compare in mono to the two earlier era idents.

*Macros:* **Glow** (default 43): 0 = Soft bell opening; 100 = More delayed upper body · **Lobby** (default 32): 0 = Closer cue; 100 = Bigger late reflection

#### Air Handler over Tiles
`04 Idle Signals/03 Atrium Screensaver/Air Handler over Tiles.SerumPreset`

Drone / Room Tone. Filtered brown airflow and a faint pair of electrical-like harmonics share a steady room. Its job is to make a long pause feel occupied.

*Play:* Hold MIDI 41 at velocity 60 for 12 s. Bring Airflow to 65 and cut the note before the next chord.

*Check:* Check that the noise stays subordinate and the second harmonic reads softly on a small speaker. Keep this to one note when a bass instrument is playing.

*Macros:* **Airflow** (default 33): 0 = Faint air; 100 = More filtered airflow · **Distance** (default 26): 0 = More motor at the front; 100 = More reverberant surroundings

#### Carpark Announcement
`04 Idle Signals/03 Atrium Screensaver/Carpark Announcement.SerumPreset`

FX / Intercom Key. A small, bandpassed pitched impulse with a speaker-like edge. A long delay before the hall onset makes it sound as though the cue is around a corner.

*Play:* Play MIDI 57 and 64 separately with 120 ms gates and velocity 65. Leave 2 s after the second strike. On a third note hold for 450 ms.

*Check:* Play Return 0 and 100 through a small mono speaker. The effect should evoke a distant PA with abstract tones and no intelligible voice source.

*Macros:* **Return** (default 34): 0 = Dry speaker band with distant tail; 100 = More reflected hall

#### Concourse Underlight
`04 Idle Signals/03 Atrium Screensaver/Concourse Underlight.SerumPreset`

Bass. A clean warm bass with a clear fundamental and a quick second harmonic under the attack. It gives glossy pop or slow lounge parts their own low end.

*Play:* MIDI 36–41–43 at 106 BPM with 190–350 ms gates, velocity 62–94. Put an III01 chord on the offbeat above it.

*Check:* The upper layer should help identify the note without doubling the attack audibly. Check roundness against II08 at matched level and in mono.

*Macros:* **Definition** (default 43): 0 = Smooth body; 100 = More second harmonic on note-on

#### Page 204 Two-Operator FM
`04 Idle Signals/01 End of Transmission/Page 204 Two-Operator FM.SerumPreset`

Keys. A two-operator electric piano with a 2:1 modulator-to-carrier frequency ratio. A short modulation envelope supplies a harder attack that relaxes toward a sine body.

*Play:* Play MIDI [52, 59, 62, 66] at velocities 48 and 94 with 300 ms gates. Test a single MIDI 64 at Tine 0 and 100.

*Check:* Read back Osc A primary warp as kFM_OSC and verify it draws from enabled Osc B. With B at zero output, confirm sidebands appear at higher A Warp and go away when B is disabled in a verification copy. Check that B adds no independent tone and that stable pitch remains at soft velocities. Use I03 if any part of the mapping or muted-modulator behavior fails.

*Macros:* **Tine** (default 20): 0 = Quieter sidebands; 100 = Brighter FM attack and sustain

#### Waterline Contact Harmonic Table
`04 Idle Signals/03 Atrium Screensaver/Waterline Contact Harmonic Table.SerumPreset`

Pluck / Droplet. A generated three-frame table moves from a bright ring to an almost pure sine. This changes the color of the cavity as the pitch falls.

*Play:* Use the same MIDI as III04. Compare 55 ms and 160 ms gates at Ripple 0 and 100, then reopen the preset on a second Serum installation with the generated table in place.

*Check:* Read back the generated table path and frame count. Solo A and confirm that the attack visits the first bright frame and the settled state is near the final clean frame. Verify this together with the pitch sweep and with the table installed on the target system. Use III04 for the factory-only version.

*Macros:* **Ripple** (default 42): 0 = Single tuned droplet; 100 = A little counter-sweep on the droplet edge

## 05 Transitions & Fills

### Choose by the seam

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

### Timing and placement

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

### Release audition

| Test | Method | Acceptance |
| --- | --- | --- |
| Vocal space | Match each underlay's audible level in the mix, then alternate it in and out of a full arrangement at low monitoring volume. Test a dry vocal and a voice with an existing tail. | The change of section feels weaker without the underlay. The words, pitch and transient of the voice remain clear. |
| Dry downbeat | Render P01, P02 and P06 at 112/144/174 BPM with the note-off margin in each recipe. Overlay an incoming kick or sharp cue. Test velocities 50, 80 and 110. | The desired gap is audible without an unwanted tick or a cloud over the first transient. Keep the measured final audible time with each release note. |
| Tempo and retrigger | Move P03 and P04 across tempo changes and check placement of the final taps from the MIDI offsets. For P04B and R06B verify 250 ms eighth-note spacing at 120 BPM and 200 ms at 150 BPM with the actual host. | MIDI-sequenced versions follow the arrangement. The optional clocked versions start predictably from the note and maintain their division. |
| One-shot shape | Audition R03, R06, P07, I07, B05 and B06 with short and long gates. Trigger twice with clear silence between notes and repeat notes in a test of the shortest gates. | Short gates give a clean excerpt. Held notes progress through the point list once. The next note starts its own gesture. |
| Low end | Compare I02, I06, I07 and I06B in mono and against a real 808 at the intended beat offset. Solo the region roughly below 100 Hz in a verification render and check overlap where the new bass enters. | The lowest layer stays centered and hands off before the competing bass takes over. The conditional split's low branch stays dry when the upper tail is raised. |
| Key handoff | Try B02 on a shared note and B01 or B05 across unrelated chords. Play the old voice and new voice on different tracks while matching loudness. | The pitched bridge supports both chords. The unpitched bridge leaves no obvious lingering old note. |
| Tail and peak | Compare stereo, mono and small-speaker playback. Run each macro at 0, default and 100. Test paired maxima on the noisy riser and the split impact. | Air layers remain subordinate at default, accents survive mono, and the strongest settings avoid clipping, painful resonance and a buried downbeat. |

### Presets

#### Dim Halo
`05 Transitions & Fills/Risers & Swells/Dim Halo.SerumPreset`

Tuned swell · Underlay. A soft high flute color fades in behind a steady root. The upper octave shimmers at the edge of a sung line.

*Play:* In F minor at 144 BPM, hold MIDI 65 at velocity 62 from two beats before the chorus. Release on beat 1 if the first word leaves room, or 120 ms early to leave more space.

*Check:* Mute and restore at low playback level with the vocal present. The seam should feel wider while the top edge stays soft. Check both macros together at 100 for buildup.

*Macros:* **Length** (default 10): 0 = Base fade-in; 100 = Slower fade-in · **Wash** (default 15): 0 = Close air; 100 = More halo after the note

#### Breath Through Mesh
`05 Transitions & Fills/Risers & Swells/Breath Through Mesh.SerumPreset`

Atonal noise rise · Underlay. A soft strip of pink noise opens upwards and breathes sideways. It can rise over a full chord or cross a key change.

*Play:* Hold MIDI 60 at velocity 58 for one bar at 136 BPM, beginning under the last words of the verse. End the note 90–140 ms before beat 1 for a breath break.

*Check:* Check the cutoff pass and resonance at Edge 100 using headphones and a small mono speaker. Confirm the note click is absent and fricatives stay in front.

*Macros:* **Edge** (default 20): 0 = Diffuse breath; 100 = More resonant focus · **Wash** (default 12): 0 = Near breath; 100 = A little space around it

#### Up a Floor
`05 Transitions & Fills/Risers & Swells/Up a Floor.SerumPreset`

Tuned pitch rise · Underlay. A steady note holds the key while a distant overtone climbs in two stages. The pitch motion comes from the smaller voice.

*Play:* Use MIDI 62 in D minor, velocity 66, with a 1.6–2.3 s gate across the end of a verse. Try a short 650 ms gate for the first portion of the lift.

*Check:* Check that Arc adds motion to B only and that the stable root remains audible. At the shortest gate listen for a clean cutoff of the moving note.

*Macros:* **Arc** (default 46): 0 = Root and stable octave color; 100 = Wider two-stage pitch lift · **Wash** (default 14): 0 = Mainly direct; 100 = A softer pitched reflection

#### Thread of Light
`05 Transitions & Fills/Risers & Swells/Thread of Light.SerumPreset`

High harmonic swell · Underlay. A thin supported octave brightens late, then disappears quickly. This is a small lift for a chord change that already has enough bass and snare.

*Play:* Use MIDI 69 at velocity 58 over an A minor passage. Start one quarter note before the change at 140 BPM and release 20 ms before the downbeat.

*Check:* The register should feel airy through a vocal. Test MIDI 64–76 at Edge 100 and keep the overtone below the sibilance of the lead.

*Macros:* **Edge** (default 40): 0 = Soft single tone; 100 = More thin upper light · **Wash** (default 5): 0 = A dry exit; 100 = More short reflection

#### Clouds in the Stairwell
`05 Transitions & Fills/Risers & Swells/Clouds in the Stairwell.SerumPreset`

Chordal swell · Underlay. A dim, choir-like color rises under held notes. Slow movement changes the upper harmonics and leaves space for the lead's melody.

*Play:* Play MIDI [60,67,74] at velocity 55 for two bars at 80 BPM. For a sparse trap setting use just MIDI 67 on the last half bar at 160 BPM.

*Check:* In mono the chord should keep a recognisable center. At Wash 100 shorten the incoming gate or leave room for the hall if the lead is dense.

*Macros:* **Arc** (default 30): 0 = Steady held chord; 100 = More harmonic drift · **Wash** (default 19): 0 = Clearer direct impact; 100 = Wider sense of distance

#### Whiteout
`05 Transitions & Fills/Risers & Swells/Whiteout.SerumPreset`

Accelerating uplifter · Accent. A rising pitched current with increasingly close accents. The sustained center carries the key as the faster pulses gather across the sides.

*Play:* Hold MIDI 57 at velocity 87 for about 2.0 s. At 150 BPM use the written one-shot for the overall build, then move the whole MIDI note earlier or later to place the last pulse against the drop.

*Check:* Count clear early and late pulses on held notes. At Arc 100 verify the faster cluster stays legible in mono. The point spacings shape acceleration and the audible duration needs checking.

*Macros:* **Arc** (default 63): 0 = Sustained lift and air; 100 = Pronounced accelerating pulses · **Wash** (default 19): 0 = Focused climb; 100 = More trailing space

#### Blown Fuse
`05 Transitions & Fills/Risers & Swells/Blown Fuse.SerumPreset`

Distorted noise riser · Accent. A narrow current opens into a fizzy, torn upper band. The little pitch trace leaves a contour through the static as a direct setup for a drop.

*Play:* At 156 BPM try MIDI 62 at velocity 96 for two beats. End the MIDI gate 70 ms before the first kick if you want a gap. Check Edge at 0 and 85.

*Check:* Shape the end first. At Edge 85 a high strike should stay distinct from alias whistles and from the first chord after the drop.

*Macros:* **Edge** (default 48): 0 = Bright focused sweep; 100 = More folded grain · **Focus** (default 16): 0 = Broad static; 100 = Narrower-feeling resonant trace

#### Cloth Landing
`05 Transitions & Fills/Impacts & Drops/Cloth Landing.SerumPreset`

High-passed entry hit · Underlay. A padded snap puts a soft rim around the first note of a section. A trace of tuned pitch sits beneath the cloth-like noise.

*Play:* At 144 BPM play MIDI 65 at velocity 60 for 90 ms on beat 1, on top of the first chord and kick.

*Check:* Check the attack without the kick, then together. Edge at 100 should expose texture without becoming a second snare. The first vowel of the chorus should remain clear.

*Macros:* **Edge** (default 51): 0 = Rounded tuned puff; 100 = More pink-noise contact · **Wash** (default 13): 0 = Small hit; 100 = Subtle short room

#### Floor Felt
`05 Transitions & Fills/Impacts & Drops/Floor Felt.SerumPreset`

Light centered low hit · Underlay. A compact triangle thud with a small octave tick. It marks a new section when the first kick is absent or delayed.

*Play:* Use MIDI 39 at velocity 74 with an 85 ms gate. At 146 BPM audition it alone at beat 1, then with the first 808 delayed by one eighth note.

*Check:* Check the root at MIDI 36, 39 and 43. The low hit should be brief enough to vacate the 808's entry at the chosen spacing.

*Macros:* **Weight** (default 19): 0 = Light low hit; 100 = Fuller triangle · **Edge** (default 15): 0 = Only a brief octave tick; 100 = More octave body in the short hit

#### Wide Hush
`05 Transitions & Fills/Impacts & Drops/Wide Hush.SerumPreset`

Stereo upper splash · Underlay. A thin cap of silvery debris spreads over the new chord. A short pink-noise center keeps the cue present at low level.

*Play:* Place MIDI 70 at velocity 62 on a hook downbeat and gate for 130 ms. Layer with the real kick and bass.

*Check:* At Wash 100, check that the sides never mask the first sung consonant. Listen in mono for enough of the center puff to mark the entry.

*Macros:* **Wash** (default 23): 0 = Short stereo splash; 100 = Longer-feeling high haze · **Edge** (default 13): 0 = More body in the splash; 100 = A thinner top-side accent

#### Tin Halo
`05 Transitions & Fills/Impacts & Drops/Tin Halo.SerumPreset`

Soft tuned metal hit · Underlay. A small inharmonic strike dissolves into a cleaner ring. The quick decay makes it work as punctuation behind a sung cadence.

*Play:* In B minor play MIDI 71 at velocity 58 on a bridge entry. Start with a 120 ms gate. Play a second at MIDI 66 after one bar.

*Check:* The upper partials should vanish before the ring. At Edge 100 check for a pitch clash on dense chords or an abrasive high whistle.

*Macros:* **Edge** (default 37): 0 = Soft ring and faint higher partial; 100 = Together the partials read as metal · **Wash** (default 16): 0 = Focused note; 100 = A little hall around the ring

#### Empty Hit
`05 Transitions & Fills/Impacts & Drops/Empty Hit.SerumPreset`

Distant midrange entry · Underlay. A narrow little knock sits low in the mix, followed by a wider delayed reflection. The room makes a sectional entry feel larger.

*Play:* Play MIDI 64 at velocity 60 exactly on beat 1, gate 105 ms. Try this in an arrangement where the new section opens on one lead note or one vocal.

*Check:* Check that the room arrives after the hit at default. With Edge at 100 make sure the moving passband keeps the fundamental region audible across MIDI 57–69.

*Macros:* **Edge** (default 20): 0 = Muted knock; 100 = Brighter, thinner strike · **Wash** (default 28): 0 = Quiet reflection; 100 = More room after the hit

#### Soft Collision
`05 Transitions & Fills/Impacts & Drops/Soft Collision.SerumPreset`

Two-stage impact · Accent. A brief centered low boom leads into upper fragments panned around it. Independent layer contours leave the top audible after the low hit.

*Play:* Trigger MIDI 38 at velocity 94 from beat 1 of a 150 BPM switch. Use a 155 ms gate for a clipped hit or ~300 ms for more room in the upper layer. Audition the next 808 one eighth note later.

*Check:* Read the low-band decay and listen at Weight 100. Check that the high layer persists as the root recedes, that the center stays intact in mono and that the kick or 808 has room at its actual entry.

*Macros:* **Weight** (default 72): 0 = Upper debris by itself; 100 = Strongest short centered boom · **Edge** (default 60): 0 = Mostly pitched fragments; 100 = More noise contact

#### Basement Drop
`05 Transitions & Fills/Impacts & Drops/Basement Drop.SerumPreset`

Pitched sub drop · Accent. A two-stage descending sine slips below the new rhythm. A quiet second harmonic gives the first part of the bend enough definition to translate.

*Play:* Use MIDI 43 on the last eighth before beat 1 in a 140 BPM session. Gate for 140 ms if the new kick starts on beat 1, or keep it to ~340 ms when the drop has a low-end gap.

*Check:* Check Arc 100 with a tuner or spectrum through the pitch fall. Avoid unreliable notes below the usable playback range. Measure residual low energy before allowing a simultaneous 808.

*Macros:* **Arc** (default 62): 0 = Short stable low thump; 100 = Deepest glide · **Edge** (default 41): 0 = Fundamental alone; 100 = More definition near the strike

#### Inhale to Black
`05 Transitions & Fills/Pickups & Turnarounds/Inhale to Black.SerumPreset`

Dry reverse-contour pickup · Underlay. Filtered pink air gathers just late enough to sound like a pull toward beat 1. The short dry release leaves the new section's transient exposed.

*Play:* At 144 BPM place MIDI 60 one beat before the landing, velocity 60. End the gate 20 ms ahead of beat 1. At 112 BPM try the same end point and move the onset later to keep ~400 ms of build.

*Check:* On the rendered track, confirm the sound has fallen below the chosen audibility floor before the kick or vocal enters. Check differing velocities and Edge positions for spikes.

*Macros:* **Edge** (default 24): 0 = Diffuse pull; 100 = More focused air

#### Needle Return
`05 Transitions & Fills/Pickups & Turnarounds/Needle Return.SerumPreset`

Tuned reverse-contour pickup · Underlay. A nearly bare tone starts below pitch and comes up from behind the last chord. An overtone briefly appears at the top of the inhale.

*Play:* In C-sharp minor use MIDI 61 at velocity 57 from 360 ms before beat 1 to 18 ms before beat 1. Use the same pitch as the new melody's first held note.

*Check:* Confirm the root approaches a stable pitch near the end at Arc 100. Keep enough overlap to hear the sweep and enough silence to hear the downbeat separately.

*Macros:* **Arc** (default 39): 0 = Stable note under the inhale; 100 = More of the upward return to pitch · **Edge** (default 29): 0 = Soft sine; 100 = Briefly brighter overtone

#### Quiet Ratchet
`05 Transitions & Fills/Pickups & Turnarounds/Quiet Ratchet.SerumPreset`

One-beat noise roll · Underlay. Soft, finely spaced taps give the last beat a shuffle. Narrower noise up high reads like contact under the drums.

*Play:* At 144 BPM, one beat before the boundary, place MIDI 60 at quarter-note beat offsets 0, 0.50 and 0.75, with gates 42/41/32 ms and velocities 53/64/58. End all notes before beat 1.

*Check:* Check separated taps at 112 and 174 BPM. The last hit should stay out of the downbeat's transient and remain a quieter gesture than the snare.

*Macros:* **Edge** (default 25): 0 = Soft paper contact; 100 = More resonant tap · **Muffle** (default 20): 0 = Brighter tap; 100 = Lower passband center

#### Parallel Dots
`05 Transitions & Fills/Pickups & Turnarounds/Parallel Dots.SerumPreset`

Two-beat tuned roll · Underlay. A muted pitched bead can outline a last chord before a switch. The fast end of the roll is played as separate notes and responds to velocity.

*Play:* At 148 BPM use a two-beat clip starting two beats before the boundary. Quarter-note offsets 0, 0.50, 1.00, 1.50, 1.75. MIDI 64/67/71/67/64 at velocities 54/64/69/59/71, with gates 55/62/50/42/30 ms.

*Check:* Check that all notes speak distinctly over an active hi-hat and that the final tail stays clear of the next transient at 174 BPM. Reduce Wash to 0 for the shortest default tail.

*Macros:* **Edge** (default 37): 0 = Round muted bead; 100 = More short harmonic contact · **Wash** (default 7): 0 = Dry close feel; 100 = Small halo around the roll

#### Frame Drag
`05 Transitions & Fills/Pickups & Turnarounds/Frame Drag.SerumPreset`

Short tape-snag pickup · Underlay. A small pitched event sags and kinks upward once. The gesture can fill the breath between two syllables.

*Play:* At 150 BPM use MIDI 68 at velocity 59 about one eighth note before the boundary. Try gates of 90 and 150 ms. Allow at least 35 ms after note-off before the next attack on the dry setting.

*Check:* On a held note, inspect the dip and return as distinct stages. At short gates the rise can truncate. Arc 100 should stay recognizably tied to the note you played.

*Macros:* **Arc** (default 40): 0 = Straight pitched flick; 100 = More dip and rebound · **Edge** (default 19): 0 = Clean, softened shape; 100 = More tape color

#### Vacuum Seal
`05 Transitions & Fills/Pickups & Turnarounds/Vacuum Seal.SerumPreset`

Hard-stop pickup · Accent. A larger intake builds through two timbral stages and cuts to a dry gap. A stable upper tone supports the final rush of air.

*Play:* At 144 BPM hold MIDI 57 at velocity 90 for roughly two beats, ending the note 25 ms before beat 1. Test the same 25 ms gap under the first kick at session tempo.

*Check:* Measure the last 50 ms at Edge 100 and decide how much actual silence the drop needs. Strong resonance should avoid a squeal, and dry release should avoid a click.

*Macros:* **Edge** (default 35): 0 = Broad intake; 100 = Sharper resonance · **Tone** (default 21): 0 = Air carries the rush; 100 = More pitched body at the top

#### Loose Teeth
`05 Transitions & Fills/Pickups & Turnarounds/Loose Teeth.SerumPreset`

Accelerating glitch fill · Accent. Four uneven pulses of hard digital color gather at the end of a short held note. It leaves a cold interruption between otherwise smooth sections.

*Play:* Hold MIDI 69 at velocity 88 for about 0.75 s just before the switch. Align by ear using its last pulse. Shortening the gate makes a chopped fill.

*Check:* Count four main pulses and confirm their gaps contract. Check follow-up notes for retrigger and confirm the volume goes quiet at the contour's last point.

*Macros:* **Edge** (default 42): 0 = Dry pitched steps; 100 = More noise on each step · **Grain** (default 31): 0 = Less waveform grit; 100 = More stepped waveform color

#### Beyond the Last Word
`05 Transitions & Fills/Bridges & Downlifters/Beyond the Last Word.SerumPreset`

Atonal wash-out · Underlay. A soft breath enters after the line and falls away in a dim hall. Its noise-only source can carry the handoff between unrelated chords.

*Play:* Tap MIDI 60 at velocity 62 about 250 ms before the switch, with a 200 ms gate. Let its wet tail cross the line where there is room in the incoming section.

*Check:* With the entrance vocal and synth present, compare Wash 0 and its default. The gap should feel less empty without the bright part of the breath drawing focus.

*Macros:* **Wash** (default 33): 0 = A little room behind the breath; 100 = More space across the boundary · **Muffle** (default 24): 0 = More open air; 100 = Darker passband

#### Old Key Leaves
`05 Transitions & Fills/Bridges & Downlifters/Old Key Leaves.SerumPreset`

Common-tone bridge · Underlay. A quiet stable tone narrows as the higher layer falls away. It can hold a shared note through a switch from one harmony to another.

*Play:* Use MIDI 67 for A minor into C minor at velocity 53. Begin one beat before and release one beat after the change. For unrelated harmonies without a suitable common tone use B01 or B05.

*Check:* Play the patch across both progressions. Verify that the root remains steady and that the retreating upper layer preserves the incoming chord and its singer.

*Macros:* **Arc** (default 48): 0 = Near-steady tone color; 100 = A clearer retreat from brightness · **Wash** (default 14): 0 = Dry link between chords; 100 = More halo at the handoff

#### Room Under the Room
`05 Transitions & Fills/Bridges & Downlifters/Room Under the Room.SerumPreset`

Low-mid room tone · Underlay. Brown noise suggests faint air through a wall. Its slow movement supplies a background during a drumless breakdown.

*Play:* Hold MIDI 48 at velocity 57 from one bar before the pads take over. Try four seconds in an ambient interlude and release before the bass returns.

*Check:* Check accumulation with your pad and 808. The movement should sit quietly behind the instruments and the bandpass should remove unnecessary deep rumble.

*Macros:* **Arc** (default 27): 0 = Still air; 100 = A slow change in color and level · **Wash** (default 24): 0 = Near room tone; 100 = An audible faint interior

#### Glass Dilute
`05 Transitions & Fills/Bridges & Downlifters/Glass Dilute.SerumPreset`

Harmonic tail · Underlay. A soft upper chord loses definition as its bright stroke falls away. A long, late return gives the outgoing harmony a distant afterimage.

*Play:* In A minor play MIDI [60,64,71] at velocity 55 for 800 ms and release before the new section. For a pitch change that clashes with the old chord, play a shared tone alone or end the event earlier.

*Check:* At Wash 100 listen for retained old notes against the new harmony. Check that the low band stays clear. Time the dry note and the tail as separate parts of the arrangement.

*Macros:* **Edge** (default 30): 0 = Soft passing chord; 100 = More glass at the front · **Wash** (default 35): 0 = Defined dry notes; 100 = More delayed hall

#### Side Door
`05 Transitions & Fills/Bridges & Downlifters/Side Door.SerumPreset`

Atonal tempo bridge · Underlay. A narrow band of soft static drifts downward, making a short gap feel continuous while the rhythmic grid changes.

*Play:* Between 142 and 174 BPM sections, start one MIDI 60 note at velocity 62 about 450 ms before the cut and end it about 120 ms after. Place by the feel of the seam in seconds.

*Check:* Compare against both grids. At Arc 100 the filtered noise should still avoid a fixed pitched whistle. At Wash 100 make sure the old space leaves room for the incoming hats.

*Macros:* **Arc** (default 57): 0 = Nearly still filtered noise; 100 = More downward motion · **Wash** (default 21): 0 = Close static; 100 = More air into the new section

#### Tape Gravity
`05 Transitions & Fills/Bridges & Downlifters/Tape Gravity.SerumPreset`

Pitched tape-stop illusion · Accent. A solid tone slows in two descending stages as the filter closes. The sense of transport drag comes from pitch and tone together.

*Play:* Play MIDI 60 at velocity 83 about 700–900 ms before the change. Gate until the chosen stop point. Use the released tail as part of the outgoing section.

*Check:* Check that the two oscillators fall together and that the final pitch plateaus before the tail vanishes on a long gate. At maximum Arc verify you still hear a defined initial pitch before the descent.

*Macros:* **Arc** (default 64): 0 = Filter darkening and volume taper; 100 = Deep staged pull down · **Edge** (default 36): 0 = Soft edges; 100 = More tape coloration

#### Tear Line
`05 Transitions & Fills/Bridges & Downlifters/Tear Line.SerumPreset`

Metallic downlifter · Accent. An upper-band scrape disintegrates through a short flange and a little folding. The start is a brief hard edge followed by a wider upper tail.

*Play:* Use MIDI 62 at velocity 90 on the last eighth of the old beat. Hold for 350–625 ms according to how much of the next section can carry the scrape.

*Check:* At Edge 100 sweep MIDI 55–74 for harsh resonances and test mono around the entrance. Use the foreground version in a break with enough room around the hats.

*Macros:* **Edge** (default 50): 0 = Metallic scrape with slight folding; 100 = Rougher fractured harmonics · **Wash** (default 15): 0 = Tight release; 100 = More suspended reflection

#### Whiteout Clocked
`05 Transitions & Fills/Risers & Swells/Whiteout Clocked.SerumPreset`

Host-synced uplifter · Accent. Soft eighth-note pulses rise through a brighter filter as the gate continues. The pulses stay on the musical grid at different session tempos, with a held root below them.

*Play:* At 120 and 150 BPM, try MIDI 57 at velocity 83 with a two-beat gate, then one full bar. Let the last dry pulse finish before beat 1 if a kick follows.

*Check:* Verify eighth-note spacing and note-on phase at both test tempos. The amplitude arc lifts with time in seconds. A short gate should take a slice of the climb and a long gate should reach the bright sustain. If the synced shape cannot be verified, use R06 as the one-shot or sequence P04 on-grid.

*Macros:* **Arc** (default 60): 0 = Smooth sustained riser; 100 = More defined eighth-note pulses · **Wash** (default 16): 0 = Close pulse; 100 = More reflected pulse trail

#### Soft Collision Split Tail
`05 Transitions & Fills/Impacts & Drops/Soft Collision Split Tail.SerumPreset`

Upper-band impact · Accent. A low boom recedes at the center while chorus and hall act on the band above a 180 Hz crossover. The upper debris can spread further while the low branch stays dry.

*Play:* Use MIDI 38, velocity 90 and a 150–280 ms gate. Compare with I06 in mono, then add the next 808 after an eighth note at 150 BPM.

*Check:* Read back the exact splitter and two High entries. Compare below and above the split while auditioning a fresh native file and test for bass spill through the crossover. At Wrap max the low window should stay close to I06. If it does not, keep the dry core version.

*Macros:* **Weight** (default 71): 0 = High debris only; 100 = More direct short boom · **Wrap** (default 25): 0 = Short upper reflection; 100 = More high band in the hall

#### Parallel Dots Clocked
`05 Transitions & Fills/Pickups & Turnarounds/Parallel Dots Clocked.SerumPreset`

Host-synced tuned roll · Underlay. A soft bead repeats on a held note with a drawn eighth-note pulse. The gate determines how many pulses are heard.

*Play:* Hold MIDI 67 at velocity 64 for two beats at 120 and 150 BPM. Begin two beats before the landing and end the gate 25 ms before the boundary. For the one-beat version begin one beat before it instead.

*Check:* Onsets should be separated by around 250 ms at 120 BPM and 200 ms at 150 BPM. Expect four pulse onsets in a two-beat gate and two in one beat when started on-grid. Check the first pulse with an off-grid note start and a repeated note. If the shape or phase fails, sequence P04 with separate notes.

*Macros:* **Edge** (default 41): 0 = Soft sine pulses; 100 = More upper color on each pulse · **Wash** (default 0): 0 = Dry finish; 100 = Very small lingering room

## 06 Object Instruments & Foley

### Put the sounds in a song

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

### Presets

#### First Flash
`06 Object Instruments & Foley/Storms & Ice/First Flash.SerumPreset`

Flash and rolling thunder transition. A short crack leads a partly pitched low impact. Several uneven rolls travel through a darkening noise tail while the first boom clears.

*Play:* Trigger MIDI 34 at velocity 104, hold 3.2 s and allow a full second after note-off. Repeat at velocity 82. Compare Distance at 0, 27 and 100.

*Check:* Read back the noise cutoff sweep and the grouped rumble curve. Hear a fast crack, a separate early boom and different levels for the later rolls. In mono the main blow should hold and the bass output should clear before the first full 808.

*Macros:* **Distance** (default 27): 0 = Brighter close crack and less room; 100 = Darker strike and more reflected roll

#### Distant Front
`06 Object Instruments & Foley/Storms & Ice/Distant Front.SerumPreset`

Playable storm-toned pedal. A soft centered tone appears through a slower, wavering brown-noise bed. A quiet upper anchor gives the rumble a note you can follow.

*Play:* Hold MIDI 43 for 2.5 s at velocity 74, then MIDI 46 for 1.5 s. Storm at 26 for pitched underscoring and test maximum for a transition.

*Check:* The note should stay in tune close to the center, and the rustle should sit behind it at the default. Confirm that the long release doesn’t fill the next bass entry.

*Macros:* **Storm** (default 26): 0 = Mostly pitched pedal with faint distant air; 100 = Larger brown-noise roll and more room

#### Fault Under Glass
`06 Object Instruments & Foley/Storms & Ice/Fault Under Glass.SerumPreset`

Frozen lake crack and dispersive twang. A brittle close fracture breaks into smaller clicks, then a downward high ping and a softer answering resonance. This recreates the impression of energy spreading away across a frozen surface.

*Play:* Trigger MIDI 69 at velocity 98, hold 1.55 s and leave 650 ms for the room. Compare a 0.38 s hold and listen for how it shortens the later twang.

*Check:* Confirm the little noise fractures decay before the wide ring. Two pitch contours should travel differently, with the highest feature receding first. In mono listen for a sharp snap and an audible answer.

*Macros:* **Surface** (default 31): 0 = Closer fractures and clearer pitch paths; 100 = More diffuse reflecting ice tail

#### Lake Mallet
`06 Object Instruments & Foley/Storms & Ice/Lake Mallet.SerumPreset`

Playable ice-fracture key. A stable round note makes the patch playable, with two non-octave fragments that fade faster than the body and a tiny noise crack only at the front.

*Play:* Play MIDI 62, 65 and 69 at velocities 64, 95 and 81 with 0.26–0.52 s gates. Release the notes apart if their rings are masking each other.

*Check:* The target melody should remain easy to tune after each fracture. Low velocity should retain a small bell-like body and the brighter edge should emerge mainly with accents.

*Macros:* **Fracture** (default 44): 0 = Mostly pitched bell contact; 100 = More dry noise at the start of the crack

#### Last Car Enters
`06 Object Instruments & Foley/Mechanical Motion/Last Car Enters.SerumPreset`

Synthesized brake squeal transition. A grainy lower wheel tone sets up a narrow squeal. Two slightly different high modes bend and break away at different times, with dry rushing noise underneath.

*Play:* Trigger MIDI 65 at velocity 83 for 2.15 s. Release at 0.75 s for a shorter stop. Start from Bite 37.

*Check:* Listen for the dry scrape first, then one pressing high tone with a smaller beating shadow. At macro maximum check the loudest note in mono at low monitoring level and confirm that upper-mid EQ restrains the peak.

*Macros:* **Bite** (default 37): 0 = Rounder narrow-band squeal; 100 = Rougher harmonics around the same stop

#### Brake Bow
`06 Object Instruments & Foley/Mechanical Motion/Brake Bow.SerumPreset`

Playably bent friction lead. A centered tone with a bowed attack has a quiet, detuned and folded shadow that arrives just late enough to suggest friction. Slow independent pitch motion runs under an assured mono glide.

*Play:* Play MIDI 62→65→67 at velocities 72, 84 and 79, with approximately 25 ms overlaps and 0.24 s gates. End on MIDI 69 for 0.9 s. Compare Friction at 20 and 65.

*Check:* Check clean enough settled pitch after each glide. At the upper octave check that the main note remains audible and the friction edge stays behind it.

*Macros:* **Friction** (default 29): 0 = Softer bowed synth lead; 100 = Richer rough upper shadow and tighter resonant color

#### Key in the Back
`06 Object Instruments & Foley/Mechanical Motion/Key in the Back.SerumPreset`

Winding clock ratchet and stop. An uneven cluster of dry metal clicks suggests a pawl crossing teeth. The hand starts gently, catches a few faster teeth, then the mechanism leaves one slightly lower final stop.

*Play:* Trigger MIDI 62 at velocity 91 for about 0.83 s and leave a 0.35 s gap. Repeat at velocity 68. Shorten the gate to leave only the first winding motion.

*Check:* On the full note check the separate early and later teeth and one lower catch. The smallest gaps should still read as discrete contacts. Keep overlapping key turns off this patch when using it as foley.

*Macros:* **Case** (default 32): 0 = Drier exposed clock teeth; 100 = More small-case reflection

#### Clock Hands
`06 Object Instruments & Foley/Mechanical Motion/Clock Hands.SerumPreset`

Pitched dry ostinato with ticking tail. A clean small resonator plays the note. Three faint paired ticks keep moving around its edge when held, like a clock continuing inside a little music-box body.

*Play:* Play MIDI 60/64/67 at velocities 74/92/80, first with 0.14 s gates and then 0.58 s gates. Hold 67 and compare Mechanism 0, 46 and 100.

*Check:* A muted Mechanism should leave a clean keyed tone. With it up, check that the three ticks heard on the longer gate remain quieter than the pitched body.

*Macros:* **Mechanism** (default 46): 0 = Pitched body and transient only; 100 = The paired late teeth move forward

#### Hive at the Mic
`06 Object Instruments & Foley/Buzz & Resonance/Hive at the Mic.SerumPreset`

Swarm fly-by transition. A centered hum leads two slightly spread, wavering wings and quieter rushing air. Slow pan and color motion suggest a grouped pass with several insects inside it.

*Play:* Hold MIDI 56 for 2.35 s at velocity 86, let the release ring. Repeat at MIDI 53. Compare Swarm 0, 44 and 100 in mono and stereo.

*Check:* The fly-by should start small, become busiest through the hold, then fade quickly at note-off. The center must survive a mono sum even at the widest part of the pan.

*Macros:* **Swarm** (default 44): 0 = Simple tight buzz; 100 = A rougher and more mobile upper swarm

#### Wax Oscillator
`06 Object Instruments & Foley/Buzz & Resonance/Wax Oscillator.SerumPreset`

Swarm-inspired playable reed. A muted pulse voice keeps the melody readable, with a softly beating double and a quiet centered sine. A slower independent shift in pulse color gives the body a hive texture.

*Play:* Hold MIDI 58→62→65 for 0.55 s each at velocity 78, then try the dyad 62/69. Compare Wax at 0 and 100.

*Check:* The dry note should stay steady when the stereo and color movements reach their extremes. Check that Wax adds buzz density without a second unintended note.

*Macros:* **Wax** (default 31): 0 = Stable filtered pulse and soft double; 100 = More pulse-color motion and fuzz from the double

#### One Quick Pull
`06 Object Instruments & Foley/Mechanical Motion/One Quick Pull.SerumPreset`

Fast synthetic zipper gesture. A dense stream of tiny teeth rides a broad friction sound. The scrape brightens in the middle, then a separate metal stop gives it a definite end.

*Play:* Play a single MIDI 64 at velocity 92. Hold 0.44 s for the full pull and around 0.18 s only if you want the earlier scrape. Compare Teeth at 20 and 75.

*Check:* Verify the rapid flutter on a scope or spectrogram and listen for a blended scrape with rapid individual teeth inside it. The small end stop should arrive on a long gate and diminish with the shorter note.

*Macros:* **Teeth** (default 58): 0 = Mostly continuous cloth-like friction; 100 = More clearly textured rapid contacts

#### Seam Pluck
`06 Object Instruments & Foley/Mechanical Motion/Seam Pluck.SerumPreset`

Zipper-inspired rhythmic pluck. A tiny rough unzip on the front turns into a short pitched pulse. Brighter attacks reveal extra zipper friction while the body stays small and playable.

*Play:* Play MIDI 60/63/67 at velocities 61/93/78 with 0.12–0.21 s gates; then play four equal 0.13 s MIDI 65 taps.

*Check:* The pitch should be clear soon after the scrape and the short notes should stay distinct in a roll. Compare quiet and loud touches with the hats muted.

*Macros:* **Cloth** (default 53): 0 = Almost clean pluck; 100 = More filtered zipper cloth at the onset

#### Copper Wobble
`06 Object Instruments & Foley/Mechanical Motion/Copper Wobble.SerumPreset`

Spinning coin decay. Separated metallic ticks crowd together and finally become a short rattle. Two ringing bands slip upward as the coin settles, with a last dry contact.

*Play:* Play MIDI 66 at velocity 86 with a 0.78 s gate, then 0.26 s. Use Rebound 38 as a starting point.

*Check:* Confirm that contact spacing tightens toward the end, the last stop is audible and the sustained resonance clears with note-off.

*Macros:* **Rebound** (default 38): 0 = Narrower duller coin; 100 = More upper metallic partial at each rebound

#### Exit Sign
`06 Object Instruments & Foley/Buzz & Resonance/Exit Sign.SerumPreset`

Flickering ballast-inspired tone. An almost stationary low hum has an upper electrical overtone and irregular light fizz. The attraction is the rhythm of the interruptions around a nearly steady pitch.

*Play:* Play MIDI 34 for 2.8 s at velocity 76 for the light-hum register. Try MIDI 46 for a higher board-like drone. Compare Flicker 0 and 65.

*Check:* The center should remain quiet and stable while the upper layer appears in uneven windows. Check that the dropout leaves a useful pitched trace and the release leaves room for a clean bar line.

*Macros:* **Flicker** (default 51): 0 = Steady soft hum; 100 = More of the irregular sputter and pulsing overtone

#### Finger on the Rim
`06 Object Instruments & Foley/Buzz & Resonance/Finger on the Rim.SerumPreset`

Rubbed glass sustaining tone. A sustained, almost pure clear note appears gradually under subtle rubbing noise. A weak overtone pulls into focus when held. The long onset suggests a finger coaxing a ring out of the glass.

*Play:* Hold MIDI 69 for 2.1 s at velocity 75, then MIDI 72 at 89. Try 0.2 s taps to hear the small note before it fully catches.

*Check:* The ring must grow before the bright halo. Confirm stable pitch in mono and keep the high overtone softer than the main note at Pressure 100.

*Macros:* **Pressure** (default 25): 0 = Clear glass note with trace surface sound; 100 = A rougher upper partial and more audible rubbing

## 07 Extreme FX

### How to play the extremes

| If you want | Start with | How the input and output are designed |
| --- | --- | --- |
| An entire lead made out of chorus taps | **M01 No Dry Glass** | The source is intentionally narrow and mostly sinusoidal. A softened attack keeps the delay taps from spraying clicks. Center starts at zero for a full-wet chorus. |
| Short chords with a large stereo footprint | **M02 Chorus Room Only** or **M06 Side Door Organ** | A short input lets the feedback or Dimension carry width. Listen to a dyad and a triad at the same perceived level before reaching for a denser chord. |
| New harmonics that evolve through a note | **D01 Folded Tines** or **D04 Tape Slab** | Independent attack harmonics and envelope changes feed less or more energy into the nonlinear stage over the note. Keep the dry excitation and effect order intact when comparing settings. |
| A texture that becomes an accent | **M03 Feedback Rail**, **A03 Filter Pressure**, or **X01 Bell at the Wrong Frequency** | A short transient exposes the resonant color. Use a few empty subdivisions to hear what happens after the initial sound. |
| Rhythm from the tail | **S03 Room Lands Late** or **X03 All Repeats** | Very short gates leave between-event space. S03 has a direct hit and delayed hall onset. X03 waits for two channel delays and then repeats. |
| A large sound with a steady bass or center | **X06 Clean Root Broken Top** or **X07 Broken Edges** | The aggressive effects work on a selected part of the signal. Audition in mono and inspect the split before comparing it with a serial stack. |
| A non-diatonic return that grows out of a clean note | **X02 Steps out of Tune** | The played note supplies an anchor, and each trip through Bode can change the frequency spacing you hear. Put the tail in a gap so the changing resonances have time to read. |

### Release audition

1. **Compare the excitation and the finished patch.** Solo one note with the rack bypassed, then restore the hero effect and match perceived output level before judging the difference. Try the written quick gate and a longer one. Play louder velocity and a tighter voicing to see where the effect becomes too dense for the song.
2. **Measure recovery or ring-out.** For a compressor or feedback recipe, hear one full decay, then try a fast repeated pair and a denser bar. Check the loudest accent and the summed output for clipping, hard whistles or tails that crowd the next phrase. Keep the written extreme setting for the initial test and trim the listening level first.
3. **Fold to mono.** Compare the wet onset, tonal center and long tail. For the splitter presets, verify branch order and audition bands independently with supported inspection or testing before judging the rejoined patch.
4. **Record validation separately.** Generate a native preset and compare readback against the recipe. Check that the plugin loads, then test the MIDI audition and macro endpoints in Serum. The gain, width, time and other audible outcomes become verified when those tests pass.

### Presets

#### Folded Tines
`07 Extreme FX/Drive & Digital Dirt/Folded Tines.SerumPreset`

Effect first. Linear Fold at 100% wet and Drive 81. A sine with a changing input level lets the fold determine the attack and decay colors.

*Play:* MIDI 60→65→69 at velocity 73/95/82, with 110–260 ms gates. Compare Pressure 0, 43 and 100.

*Check:* The brighter fold should be strongest at the front of accented hits and decay to a clear pitch. Check high notes for harsh aliases and low notes for excessive wool.

*Macros:* **Pressure** (default 43): 0 = Less level into Linear Fold; 100 = More excitation and harmonic motion into Linear Fold

#### Squashed Wire
`07 Extreme FX/Drive & Digital Dirt/Squashed Wire.SerumPreset`

Effect first. Hard Clip at Drive 91 and 100% wet. Two notes into the same clipper create the rough chord edge.

*Play:* MIDI 55/62 for 155 ms at velocity 88, then 58/65 at 103. Compare an isolated MIDI 62. Use up to two overlapping voices.

*Check:* Listen for clear pitches and controlled difference tones. Compare the bypassed and clipped chord at matched output and check the high notes at accent velocity.

#### Raster Flute
`07 Extreme FX/Drive & Digital Dirt/Raster Flute.SerumPreset`

Effect first. Downsample mode at Drive 77 and 100% wet. A narrow source gives the rate reduction a stable pitch to work over.

*Play:* Test MIDI 59→64→67 with 0.18–0.32 s notes at velocity 80/96/85. Compare MIDI 72 briefly for brightness.

*Check:* Confirm the Downsample mode has loaded and check how the grit changes with Drive on the installed build. At default, the pitch should stay clearer than the sharpest aliases.

*Macros:* **Restore** (default 0): 0 = Full downsample block; 100 = Some clean tone blended back in

#### Tape Slab
`07 Extreme FX/Drive & Digital Dirt/Tape Slab.SerumPreset`

Effect first. Tape Sat at Drive 94 and 100% wet. A short higher harmonic pushes the drive harder at the attack.

*Play:* MIDI 32→35→37, at velocity 83, 92 and 98. Use 240–560 ms gates and audition in mono alongside the kick.

*Check:* Check the low pitch settles cleanly and the effect stays controlled under longer notes. Compare on small speakers as well as full-range playback.

*Macros:* **Strike** (default 23): 0 = Less octave excitation; 100 = A denser saturated front

#### No Dry Glass
`07 Extreme FX/Modulation & Stereo/No Dry Glass.SerumPreset`

Effect first. Chorus at 100% wet, Depth 23 and Delay 16. The moving delay voices are the lead.

*Play:* Hold MIDI 64 for 1.3 s, then play 67→72 on 0.33 s gates at velocity 85. Center 0 leaves the chorus fully wet. Compare mono and stereo at both macro endpoints.

*Check:* At full wet the onset should have a small delay and movement should be obvious through the hold. Check that the delayed attack stays audible and the pitch survives mono.

*Macros:* **Center** (default 0): 0 = Fully wet delayed voices; 100 = More dry centered tone

#### Chorus Room Only
`07 Extreme FX/Modulation & Stereo/Chorus Room Only.SerumPreset`

Effect first. Chorus at 100% wet and Feedback 54, with a small slow rate and substantial depth.

*Play:* Play MIDI 57/64/67 for 0.23 s at velocity 76, then 60/67/72 on 0.27 s gates at 84. Listen to the trails and test a quick next chord.

*Check:* Verify the full-wet delay and rising width. At the given feedback the trail should die out. Compare the two chord voicings in mono and check the post-chorus EQ against the driest macro setting.

*Macros:* **Contact** (default 0): 0 = Delayed chorus chord dominates; 100 = Some dry chord onset returns

#### Feedback Rail
`07 Extreme FX/Modulation & Stereo/Feedback Rail.SerumPreset`

Effect first. Flanger Depth 96 and Feedback 84. Wet 57 preserves the mix of direct and delayed audio that creates the comb notches.

*Play:* MIDI 62, velocity 93 and 0.54 s hold; compare a 0.22 s hold. Raise Rail if the insert tail is stronger than the source.

*Check:* Check the native feedback and the depth at low playback level. The pronounced peaks should move and decay with note-off. Compare stereo and mono for a usable transient.

*Macros:* **Rail** (default 0): 0 = Prominent comb movement; 100 = Less wet comb contribution

#### Wide Turning Phase
`07 Extreme FX/Modulation & Stereo/Wide Turning Phase.SerumPreset`

Effect first. Phaser Depth 92, Feedback 78 and 12 requested poles. The source has a broad upper spectrum for the moving notches.

*Play:* MIDI 58, 63 and 67 at velocity 83, hold each 1.15 s. Compare Angle with a single 0.22 s gate.

*Check:* Verify the native pole setting and confirm moving bands through the hold. With small voicings and mono check the primary pitch stays strong while the color turns.

*Macros:* **Angle** (default 0): 0 = Large phase movement and strong texture; 100 = More direct held pitch

#### Seven from One
`07 Extreme FX/Modulation & Stereo/Seven from One.SerumPreset`

Effect first. Hyper at 7 voices, Detune 77 and 94% wet. It receives a narrow core, with the source oscillator unison set to one.

*Play:* Play MIDI 65/67/72 as separate notes at velocity 83. Hold the last for 1.4 s. Check a two-note MIDI 64/71 voicing.

*Check:* Read back the seven-voice setting and check center stability on a mono sum. At the listed wet mix the source body should stay recognizable under the moving copies.

*Macros:* **Anchor** (default 0): 0 = The Hyper voices dominate; 100 = More of the narrow initial tone

#### Side Door Organ
`07 Extreme FX/Modulation & Stereo/Side Door Organ.SerumPreset`

Effect first. Dimension Size 100 and Dimension Wet 97. Hyper runs with one voice and shallow detune.

*Play:* Play MIDI 60/67/72 with a 0.15 s gate at velocity 87. Repeat in mono, then play 62/69 at velocity 76 for 0.25 s.

*Check:* Read back Dimension and Hyper’s separate controls. Check that the center reads and that note-off remains distinct at the project tempo.

#### Hall with No Source
`07 Extreme FX/Delay, Reverb & Convolution/Hall with No Source.SerumPreset`

Effect first. Hall at 100% wet, Size 89 and 38 ms predelay. Short pitched impulses let the room become the instrument.

*Play:* Tap MIDI 60/67 at velocity 78 for 130 ms. Leave two seconds after note-off. Repeat with only MIDI 67 at velocity 96.

*Check:* The first clearly audible event should be the room. The two-tone voicing should remain intelligible and the wet field should fade far enough before a second chord.

*Macros:* **Presence** (default 0): 0 = Wet hall supplies the entire first sound; 100 = Some of the original key attack returns

#### Abyss Pedal
`07 Extreme FX/Delay, Reverb & Convolution/Abyss Pedal.SerumPreset`

Effect first. Abyss at 100% wet and Size 95 with zero predelay. A long, narrow drone feeds the room until the end of a vocal line.

*Play:* Hold MIDI 55 for 1.7 s at velocity 80, check MIDI 60 for a second test. Leave three seconds after the note-off to measure how long the tail actually rings.

*Check:* Verify the Abyss algorithm and full wet mix. The held tone should stay legible and the tail should have a usable fade in stereo and mono. Check the lower register against the song bass.

#### Room Lands Late
`07 Extreme FX/Delay, Reverb & Convolution/Room Lands Late.SerumPreset`

Effect first. Hall with 218 ms predelay, Size 24 and 73% wet. The short first hit leaves a gap before the room arrives.

*Play:* MIDI 67 at velocity 89 with a 92 ms gate, then MIDI 72 with a 78 ms gate. Trigger one event and hear both arrivals before trying it against the grid.

*Check:* The early knock and later room should sound like two usable gestures. Check predelay with a waveform and verify the room starts away from the next main snare.

*Macros:* **Direct** (default 0): 0 = Large late response; 100 = Closer attack and quieter room

#### After the Squeeze
`07 Extreme FX/Compression, EQ & Filters/After the Squeeze.SerumPreset`

Effect first. Compressor at 25:1, 0.8 ms attack, 178 ms release and 100% wet. A short bright burst pushes the gain down so the tail can rise as the compressor recovers.

*Play:* MIDI 57 (velocity 110, 0.30 s), then MIDI 62 (velocity 67, 0.22 s) with around 65 ms of space. Follow with a 240 ms gap and try the quiet note again.

*Check:* At matched output, check that the fast side of the envelope is compressed and recovery is audible. Two loud hits must remain separate at the intended tempo. Confirm threshold is treated as a normalized control.

*Macros:* **Transient** (default 0): 0 = Entire signal compressed; 100 = Some dry contact returns

#### White Cutout
`07 Extreme FX/Compression, EQ & Filters/White Cutout.SerumPreset`

Effect first. EQ Band 1 at −22 dB and Band 2 at +16 dB using the initialized band shapes. The broad level difference supplies the character.

*Play:* MIDI 64 at velocity 82 for 0.25 s, then MIDI 69 at 95. Compare the dry tuning and the EQ-carved shape at a matched perceived level.

*Check:* Confirm initialized EQ band shapes and the actual high emphasis. Check output headroom at MIDI 69 and keep boosted peaks below clipping. The apparent pitch should survive the low cut.

#### Filter Pressure
`07 Extreme FX/Compression, EQ & Filters/Filter Pressure.SerumPreset`

Effect first. FX Filter at 100% wet, Resonance 78 and Drive 66. The stock insert’s initialized type supplies the contour.

*Play:* Play MIDI 53 and then MIDI 58 at velocity 82 with 195 ms gates. Compare Pressure at 0, 35 and 100.

*Check:* Read back the active native insert and its response at default. Confirm the ring stays audible after the short contact, then test the resonant peaks at the lowest register and strongest velocity. The insert type should be supplied by the fixture.

*Macros:* **Pressure** (default 0): 0 = All signal through the resonant insert; 100 = Clearer dry body in the mix

#### Bell at the Wrong Frequency
`07 Extreme FX/Frequency Shifting/Bell at the Wrong Frequency.SerumPreset`

Effect first. Bode at 100% wet, Shift 78 with Range 480 and Feedback 0. A pair of pitches becomes an inharmonic metal strike.

*Play:* MIDI 67 at velocity 86 with a 230 ms gate. Repeat at MIDI 71 to hear how the input register changes the result.

*Check:* Read back both shift controls and verify a measurable additive displacement in the rendered spectrum. The effect should generate distinct modal metal without a delayed feedback tail from Bode.

#### Steps out of Tune
`07 Extreme FX/Frequency Shifting/Steps out of Tune.SerumPreset`

Effect first. Bode Feedback 68, Shift −54 and DelayTime 0.137 at 69% wet. Each regeneration is intended to carry an additive frequency offset.

*Play:* MIDI 72 at velocity 88 with a 100 ms gate. Wait two seconds before triggering MIDI 76. Compare with Trail at 100.

*Check:* Verify the direction, recurrence and decay of the regeneration. The initial note should be audible through the dry share. Confirm the feedback falls away under both a single hit and a short cluster.

*Macros:* **Trail** (default 0): 0 = Longer audible shifted repeats; 100 = Smaller shifted share and a clearer initial note

#### All Repeats
`07 Extreme FX/Delay, Reverb & Convolution/All Repeats.SerumPreset`

Effect first. Delay at 100% wet and Feedback 63. Off-sync times request 0.130 s left and 0.247 s right.

*Play:* Tap MIDI 67 at velocity 90 for 95 ms. Leave 1.8 s to hear decay. Try MIDI 71 at 80 and measure the two channels separately.

*Check:* Confirm the first event is delayed and both requested times remain close at two different DAW tempos. Listen for a finite fade under rapid triggers. Drier reduces the delay contribution.

*Macros:* **Drier** (default 0): 0 = Only the delayed key; 100 = Adds a small amount of immediate key

#### Stretched Room Skin
`07 Extreme FX/Delay, Reverb & Convolution/Stretched Room Skin.SerumPreset`

Effect first. Convolve at 100% wet, Size 390 and Decay 6.2. The verified native default impulse supplies the resonances.

*Play:* MIDI 67 at velocity 86 with a 95 ms gate. Leave four seconds. Repeat on MIDI 72 and compare the two wet responses without overlapping them.

*Check:* The verified default impulse must produce a nonempty output. Document its identity before and after generation and check the stretch when the direct impulse is bypassed. Check the decay against the next note.

#### Wide with a Spine
`07 Extreme FX/Modulation & Stereo/Wide with a Spine.SerumPreset`

Effect first. Utility Width 500. The quiet side input is built in at the oscillator level so the high width setting has a defined center to work around.

*Play:* MIDI 60/67 at velocity 75 for 1.2 s, then 62/69 at velocity 85 for 1.1 s. Compare against Utility bypass at matching perceived loudness in stereo and mono.

*Check:* Verify actual Width behavior and check there is no unexpected native mix override. The centered sine component should hold in mono and channel peaks should stay under control with wide stereo.

*Macros:* **Edges** (default 18): 0 = Very quiet outer inputs; 100 = More harmonic level into the wide sides

#### Clean Root Broken Top
`07 Extreme FX/Split-Band & Mid-Side/Clean Root Broken Top.SerumPreset`

Effect first. Split into two bands at 220 Hz. The upper band gets Linear Fold at 100% wet and Drive 89, then a wide, slow chorus.

*Play:* MIDI 32, 35 and 37 at velocity 91 for 0.42 s each. Listen to the rendered region below and above the crossover, then evaluate the whole preset in mono.

*Check:* Verify the lower branch passes through and only the upper branch receives the fold and chorus. Check the crossover near the bass octave changes and inspect the mono root like a regular 808.

#### Broken Edges
`07 Extreme FX/Split-Band & Mid-Side/Broken Edges.SerumPreset`

Effect first. Mid/Side split with a dry Mid branch. Side gets 100% wet Asym distortion at Drive 77, then chorus at 91% wet.

*Play:* MIDI 64 at velocity 87 for 0.58 s, then MIDI 67 and MIDI 71 separately. Try mono and stereo with the same notes, then the two-note voicing 64/71.

*Check:* Confirm the Mid channel is intact and distortion and chorus occupy Side. Compare centered material and side content in readback or renders, and check that mono keeps the central signal.

#### Three Floors
`07 Extreme FX/Split-Band & Mid-Side/Three Floors.SerumPreset`

Effect first. Split at 260 Hz and 2500 Hz. The mids use Sine Fold at 100% wet and Drive 78. The highs use Hall at 100% wet.

*Play:* MIDI 55/62 for 0.31 s at velocity 89, then MIDI 58/65 for 0.27 s at 78. Listen to the three frequency regions and mono fold-down.

*Check:* Verify the numeric crossover order, each branch’s effects and the final EQ position. Check that the high trail stays airy and the strongest distortion remains within the mid branch.

## 08 Resampling Tools

### Presets

#### Close Print
`08 Resampling Tools/Sample/Close Print.SerumPreset`

A near-dry polyphonic instrument for playable chops and found-sound keys. Work around MIDI 60–84. Soft notes stay rounded, while harder notes bring out the attack without appreciably changing the stereo position.

*Drop-in:* Osc A (Sample, index 0). Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it.

*Check:* Check one-shot playback and transients at soft and hard velocity. Confirm the compiler preserves the seed’s recorded channel levels with sample_center_pan=false and check the stereo image of a later drop separately. Play seven concurrent voices with a loud stereo loop and sweep Input. Check initial dry transients through the compressor.

*Macros:* **Input** (default 50): 0 = Attenuated input; 100 = More sample level for quiet recordings · **Detail** (default 30): 0 = Rounder attack and body; 100 = More open low-pass setting · **Drift** (default 15): 0 = Steady cutoff between note events; 100 = Subtle free-running cutoff motion

#### Kick Veneer
`08 Resampling Tools/Sample/Kick Veneer.SerumPreset`

A short triangle-sub thump with a replaceable upper attack for low-register finger drumming. MIDI 36–48 tunes the body. A transient-light source can still add color over the pitched hit.

*Drop-in:* Osc B (Sample, index 1). Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it.

*Check:* Solo each source during verification and confirm the triangle stays full when Knock is changed. Check the LFO starts its short level contour on successive notes, the bass does not pile up on fast repeats, and Overlay max keeps the Sub audible. Use both a very short click and a bass-heavy sample.

*Macros:* **Overlay** (default 33): 0 = Triangle-forward percussion; 100 = Louder sample attack over a leaner tonal body · **Weight** (default 22): 0 = Short tonal tail; 100 = Longer triangle decay · **Knock** (default 20): 0 = Thin, lightly clipped upper layer; 100 = More low-mid sample content and clipping blend

#### Soft Relay
`08 Resampling Tools/Granular/Soft Relay.SerumPreset`

A quiet pitched wavetable layer carries the chord while the drop-in audio supplies its surface. Play three- or four-note voicings around MIDI 53–76 and hold into the grain cloud.

*Drop-in:* Osc C (Granular, index 2). Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it.

*Check:* Confirm the wavetable alias and position give a stable audible anchor. Check C loop retention and sustained grain output after swapping in very short and multi-second material. Hold a six-note chord through both amp and reverb tails, check density and CPU, and listen in mono.

*Macros:* **Cloud** (default 52): 0 = Wavetable-forward chords; 100 = Grain-forward chords with a quieter pitch anchor · **Bloom** (default 35): 0 = Quicker fade-in and shorter apparent ambience; 100 = Slower onset and more Hall return · **Clear** (default 27): 0 = Darker and more chorused; 100 = Open and less chorused

#### Offset Loom
`08 Resampling Tools/Sample/Offset Loom.SerumPreset`

A held note turns sustained audio into three unequal accents per cycle. Play repeated single notes and dyads around MIDI 55–77. Accents restart on each note so they can be phrased against any tempo.

*Drop-in:* Osc A (Sample, index 0). Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it.

*Check:* Confirm the loop spans the documented percentages of each swapped source with Crossfade 14 on the 0–100 control, and that no loop seam dominates. Test Cut max with Thread at minimum for brief audible accents. Verify the short ramps, retrigger and free timing with repeated notes and overlapped dyads.

*Macros:* **Cut** (default 78): 0 = Continuous bed; 100 = Deep, three-accent gating · **Thread** (default 54): 0 = Tucked source; 100 = Stronger sample level through the gate · **Phase** (default 28): 0 = Focused voice-filter sound; 100 = More phaser and more dry signal around Filter 1

#### Copper Reed
`08 Resampling Tools/Wavetable/Copper Reed.SerumPreset`

An articulated lead that reads a sample as a wavetable and adds a short hard-sync flare. Play above MIDI 60 with overlapping notes for glide, then lift between notes to hear the opening edge.

*Drop-in:* Osc B (Wavetable, index 1). Ships playing its factory table. Drop the audio on Osc B’s main display using a whole-table import option. A multi-frame import is required to hear variation across table position.

*Check:* Audition position 60 on the installed analog_basic file, and confirm sync still operates when B alone is enabled. Import contrasting tonal and noisy audio into B as a wavetable. Confirm the warp, all routes and filters survive replacement. Check glide on overlap and release/restrike without assuming a legato or phase mode.

*Macros:* **Tongue** (default 36): 0 = Short, pronounced sync flare above a mild sustain; 100 = Stronger sustained sync with a smaller attack flare · **Vibrato** (default 14): 0 = Steady oscillator pitch; 100 = Small free-running vibrato · **Source** (default 50): 0 = Lower imported-table level; 100 = Higher imported-table level · **Brass** (default 24): 0 = Softer filter and less drive; 100 = More open and driven tone

#### Window Runoff
`08 Resampling Tools/Sample/Window Runoff.SerumPreset`

A softly attacked, pitch-drooping fill with a ping-pong source loop and two short offset echoes. Play one or two midrange notes for pickups, then release to leave the echoes behind.

*Drop-in:* Osc C (Sample, index 2). Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it.

*Check:* Check C's loop reversals, high-pass headroom and the note-on pitch contour. Use sustained audio to hear the full fall. With an impulse verify distinct left/right delay times and literal Boolean false on readback. Verify a short swap still yields audible note-on and echoes with Drop and Spill at default.

*Macros:* **Drop** (default 58): 0 = Stable pitch along the note; 100 = Deeper downward pitch envelope · **Feed** (default 48): 0 = Soft input; 100 = More sample level through the rack · **Spill** (default 35): 0 = Mostly upfront, with short repeats; 100 = More staggered repeats and flanger texture · **Body** (default 34): 0 = Greater low-end rejection; 100 = More unfiltered source beneath the sweep

#### Moth Alphabet
`08 Resampling Tools/Spectral/Moth Alphabet.SerumPreset`

Slow spectral syllables for upper-middle-register counterlines and narrow chord voicings. Let velocity set the front edge while a lopsided band-pass movement changes the apparent vowel on held material.

*Drop-in:* Osc A (Spectral, index 0). Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it.

*Check:* Use a voice-like recording and a cymbal/noise recording. Read back kSmear, the 260–6900 Hz spectral warp window and the native spectral filter state. Verify the static warp remains set after both imports and that Diction max leaves usable output across the note range. Check extreme velocity with Halo at minimum.

*Macros:* **Diction** (default 65): 0 = Envelope-shaped onset with a steady passband thereafter; 100 = Deeply moving passband on held notes · **Halo** (default 28): 0 = More focused resonant vowel; 100 = More unfiltered spectral signal and diffused tail · **Breath** (default 55): 0 = Quieter spectral input; 100 = Stronger spectral input

#### Carbon Clock
`08 Resampling Tools/Wavetable/Carbon Clock.SerumPreset`

A hit of sample-derived wavetable grain with a compact decay. Use short staccato notes around MIDI 55–84. Each strike begins with a darker core and exposes coarse quantization as the note falls.

*Drop-in:* Osc C (Wavetable, index 2). Ships playing its factory table. Drop the audio on Osc C’s main display using a whole-table import option. A multi-frame import is required to hear variation across table position.

*Check:* Check digital_fm position 48 and replace C with both a single-tone and a percussion-derived table. Compare early and late warp in held notes while sweeping Crush. Confirm the two gain routes add without muting or clipping at combined endpoints, and that random pan plus Hyper/Dimension retains a usable mono hit.

*Macros:* **Crush** (default 49): 0 = Smoother oscillator and a low downsample blend; 100 = Coarser warp and more downsample, with level compensation · **Strike** (default 52): 0 = Lighter source; 100 = Louder source for thin tables · **Scatter** (default 25): 0 = Short, compact hits; 100 = Longer decay and more Hyper spread

#### Null Elevator
`08 Resampling Tools/Granular/Null Elevator.SerumPreset`

A bowed-sounding low texture built from reversed grains with a dark noise undercurrent. Hold one note or a wide dyad around MIDI 43–64. The audio rises into a rough edge, then falls back into the noise.

*Drop-in:* Osc B (Granular, index 1). Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it.

*Check:* Use a recording with a directional transient to verify actual grain reversal and compare against the normal direction. Check for sound after very short and long swaps, and confirm the Brown layer stays low enough for the replacement source to dominate at Grain default. Check output with Scrape max on bass-heavy material.

*Macros:* **Winch** (default 66): 0 = Steady low-pass after the envelope swell; 100 = Broad, uneven cutoff excursion · **Grain** (default 56): 0 = More audible noise relative to the grain swell; 100 = Stronger grain foreground over less noise · **Scrape** (default 41): 0 = Softer and less flanged; 100 = More voice-filter drive and flanged edge

#### Ion Sieve
`08 Resampling Tools/Spectral/Ion Sieve.SerumPreset`

A spectral strike whose highs take a second frequency shift while the lower band holds the impact together. Play midrange accents or short upper-register pairs. At full Shear, pitch becomes deliberately ambiguous.

*Drop-in:* Osc C (Spectral, index 2). Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it.

*Check:* Audition kSpectralShift and inspect that its warp survives a Spectral replacement. Use test material with separated low and high partials to verify that fx1 consumes the low branch, fx2 consumes the high branch, and fx3 receives the sum. Verify fx2.wet affects only the Bode branch, and check low-frequency retention, stereo and peaks at Shear max.

*Macros:* **Shear** (default 60): 0 = Less Bode shift in the high band and little pan motion; 100 = More shifted high band and stronger pan motion · **Charge** (default 47): 0 = Reduced spectral input; 100 = Stronger hit into both FX branches · **Residue** (default 27): 0 = Shorter note-off and more deeply notched sound; 100 = Longer release with more full-band source before the split

#### Splinter Census
`08 Resampling Tools/Granular/Splinter Census.SerumPreset`

Short grains and Geiger noise make a scattered percussion instrument. Play one note for isolated ticks or clusters of MIDI 53–84 for bursts. Two unsynced point LFOs vary the breakup and the noise edge.

*Drop-in:* Osc A (Granular, index 0). Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it.

*Check:* Verify that the filter-balance endpoints isolate each branch by listening to the sources separately. Confirm short grains remain audible on tiny material and Geiger does not take over at defaults. Test free delay timing and feedback decay. Check that both delay channels, the granular pan spread and the rectified return sum acceptably in mono.

*Macros:* **Fuse** (default 39): 0 = Deeper amplitude interruptions with lower base level; 100 = Steadier, louder grains · **Fracture** (default 28): 0 = Low, steady noise edge; 100 = More Geiger texture and wider cut-off movement on Filter 2 · **Trail** (default 41): 0 = Shorter tails and low echo return; 100 = Longer note release with more echoes · **Grain In** (default 49): 0 = Tucked sample branch; 100 = Stronger sample branch

#### Impossible Stamp
`08 Resampling Tools/Wavetable/Impossible Stamp.SerumPreset`

A sample-derived wavetable with independent slow frame travel and fast folding accents. Play sustained single notes around MIDI 48–72 to expose the two movements, or strike clusters for short, unstable bursts.

*Drop-in:* Osc A (Wavetable, index 0). Ships playing its factory table. Drop the audio on Osc A’s main display using a whole-table import option. A multi-frame import is required to hear variation across table position.

*Check:* Verify acid position 118 and the reachable seed frame range. Confirm Fold operates before the second-lane LP warp and both settings survive import. Listen for meaningful Traverse differences on a heterogeneous multi-frame input. A single-frame or nearly stationary conversion keeps the folding rhythm and rack response, with little frame variation. Stress-test a bright import with Traverse, Anvil and Contact at max.

*Macros:* **Traverse** (default 79): 0 = Fixed wavetable position; 100 = Wider traversal around position 118 · **Anvil** (default 63): 0 = Steadier fold, less LP warp and a milder flanger; 100 = Stronger folding accents, more LP warp and more flanging · **Contact** (default 50): 0 = Lower wavetable level; 100 = Higher level for thin imported tables · **Afterimage** (default 32): 0 = Drier, shorter notes; 100 = More Abyss return and longer note release
