# Afterimage - Serum 2 Mega Pack

Build ID: `afterimage-serum2-megapack/322-target-inventory/2026-12`

**318 native Serum 2 presets** (`.SerumPreset`) in 8 banks, built from fresh init with serum-mcp from eight recipe books. 4 of the 322 planned targets were dropped because they could not be built without manual work. They are listed under *Not included*.

## Install

1. Find your Serum 2 user folder: in Serum 2, open the menu and choose *Show Serum Presets folder*. Its parent folder (normally `Documents/Xfer/Serum 2 Presets`) holds `Presets`, `Tables` and `Samples`.
2. Copy the whole `Afterimage - Serum 2 Mega Pack` folder into `Presets/User/`.
3. Merge `_Assets/Tables/User/serum-mcp/` into `Tables/User/serum-mcp/`, and `_Assets/Samples/User/serum-mcp/` into `Samples/User/serum-mcp/`. Create the `serum-mcp` folders if they do not exist. The presets look up these files by exactly those relative paths. Without them, the presets listed under *Required assets* open with a missing table or sample.
4. Everything else uses standard Serum 2 factory content (see below). It needs no extra install.

## Banks

| Bank | Delivered / planned | Folders |
| --- | --- | --- |
| 01 Signature Instruments | 82 / 84 | Bass & Subs (7), Keys & Chords (22), Leads & Hooks (11), Pads & Atmospheres (16), Plucks & Percussion (10), Print & Resample (5), Rhythm & Echoes (11) |
| 02 Drum Kits & 808s | 84 / 84 | 01 Snow Glass (5), 02 Arcade Carpet (6), 03 Red Corridor (5), 04 Static Organ (5), 05 UV Steps (6), 06 Afterhours Platform (6), 07 Service Entrance (6), 08 Copper Procession (5), 09 Blue Sodium (5), 10 No Return (5), 11 Fault Line (5), 12 Tinted Tail Lights (6), 13 Bonus Sounds/Fills & FX (5), 13 Bonus Sounds/Hats & Timekeepers (3), 13 Bonus Sounds/Kicks & 808s (4), 13 Bonus Sounds/Percussion & Foley (5), 13 Bonus Sounds/Snares & Claps (2) |
| 03 Classic Layers | 32 / 32 | Bass Layers (5), Keys, Organs & Stabs (7), Lead Doubles & Replies (6), Pads & Sustains (8), Plucks & Rhythm (6) |
| 04 Idle Signals | 38 / 38 | 01 End of Transmission (13), 02 Memory Card Lobby (12), 03 Atrium Screensaver (13) |
| 05 Transitions & Fills | 31 / 31 | Bridges & Downlifters (7), Impacts & Drops (8), Pickups & Turnarounds (8), Risers & Swells (8) |
| 06 Object Instruments & Foley | 15 / 17 | Buzz & Resonance (4), Mechanical Motion (7), Storms & Ice (4) |
| 07 Extreme FX | 24 / 24 | Compression, EQ & Filters (3), Delay, Reverb & Convolution (5), Drive & Digital Dirt (4), Frequency Shifting (2), Modulation & Stereo (7), Split-Band & Mid-Side (3) |
| 08 Resampling Tools | 12 / 12 | Granular (3), Sample (4), Spectral (2), Wavetable (3) |
| **Total** | **318 / 322** | |

Drum kit voices are named `Role - Kit Name Voice` (for example `808 - Snow Glass`), so they stay identifiable in Serum's global search. Every preset's display name matches its filename.

Audition grids, kit BPMs, macro ranges and resampling workflows are in [`Audition Notes.md`](Audition%20Notes.md). The per-preset source, status and asset record is in [`Preset Manifest.csv`](Preset%20Manifest.csv).

## Required assets

### Custom (included in `_Assets`)

| File | Used by | Origin |
| --- | --- | --- |
| `_Assets/Samples/User/serum-mcp/smp_398d4811ea2a2fc5.wav` | Close Print, Ion Sieve, Kick Veneer, Moth Alphabet, Null Elevator, Offset Loom, Soft Relay, Splinter Census, Window Runoff | Seed audio for the drop-in slots: 3.0 s mono 16-bit 44.1 kHz, partials at 9×, 18× and 27× of Serum's 2048-sample frame fundamental (193.8 Hz, about G3), peak −6 dBFS. Generated for this pack. |
| `_Assets/Tables/User/serum-mcp/wt_b152237078db6321.wav` | Hollow Sun | Harmonic wavetable rendered by serum-mcp from the recipe's harmonic table. Generated for this pack. |
| `_Assets/Tables/User/serum-mcp/wt_c61c775cd883c337.wav` | Waterline Contact Harmonic Table | Harmonic wavetable rendered by serum-mcp from the recipe's harmonic table. Generated for this pack. |

All custom assets are original renders made for this pack and may be redistributed with it.

### Serum 2 factory content (not included, ships with Serum 2)

- `S2 Tables/Default Shapes.wav` (268 presets)
- `Analog/Basic Shapes.wav` (213 presets)
- `S2 Tables/Digital/Basic OPL.wav` (26 presets)
- `S2 Tables/Digital/Harmonic Series Smooth.wav` (26 presets)
- `Analog/PWM Juno.wav` (25 presets)
- `Analog/Basic Mini.wav` (23 presets)
- `S2 Tables/Analog/DM - OSCAR.wav` (23 presets)
- `S2 Tables/Digital/FM Piano.wav` (20 presets)
- `S2 Tables/Digital/JF Flute.wav` (15 presets)
- `S2 Tables/Digital/Dying Sine.wav` (7 presets)
- `Analog/Acid.wav` (3 presets)
- `Factory/Keys/Baby Grand Piano.sfz` (2 presets)
- `Factory/Choir/Ah High.sfz` (1 preset)
- `S2 Tables/Analog/Warm Sub.wav` (1 preset)

## Resampling Tools (bank 08)

Each preset has one editable drop-in oscillator: Sample, Granular, Spectral or Wavetable, matching its folder. The Sample, Granular and Spectral presets ship with the included seed loaded, so they play straight away. (MCP analysis of the seed: peak -6.0 dBFS, RMS -9.9 dBFS, 3.0 s, pitch G3-15c). The Wavetable presets ship with their own factory table. To use your own audio, drag a WAV onto the drop-in oscillator's display. Routing, envelopes, macros and engine settings stay as they are. Each preset's drop-in slot and audition notes are in *Audition Notes*.

| Preset | Folder |
| --- | --- |
| Close Print | Sample |
| Kick Veneer | Sample |
| Soft Relay | Granular |
| Offset Loom | Sample |
| Copper Reed | Wavetable |
| Window Runoff | Sample |
| Moth Alphabet | Spectral |
| Carbon Clock | Wavetable |
| Null Elevator | Granular |
| Ion Sieve | Spectral |
| Splinter Census | Granular |
| Impossible Stamp | Wavetable |

## Verification

- **Native readback: 318 / 318 built presets pass.** Each file was read back with serum-mcp's native reader and compared with the recipe spec. The comparison covers oscillator slots, engines and assets, filters and bypass routing, ordered FX racks and parameters (including explicit off-sync Booleans and wet-less units), envelopes, LFO points, tension and sync flags, the arp pattern (checked in beats against the stored clip), signed modulation with auxiliaries, macros and global voice settings.
- **Final-path readback: 318 / 318 pass.** The same check was repeated on the packaged files, with the staging asset folders hidden, so custom tables and samples had to resolve from `_Assets`. The display name was checked against the filename.
- **Serum load and audio: Pending.** The build environment has no Serum 2 plugin or host, so no file was opened in Serum or rendered. To check: install as above, open each bank in Serum 2 and play the auditions in *Audition Notes*. In the manifest, `serum_load` and `audio` are `Pending` for every delivered preset.

## Implementation notes

- **Tin Rim:** the recipe's +16 and +27 semitone offsets are written as octave +1 / semitone +4 and octave +2 / semitone +3, the same pitch, because Serum's semitone control is limited to ±12. Its `Dry` route is written as filter bypass (straight to master), as the recipe's routing text says.
- **Free-time builds:** `Wrong Staircase - Free-Time Pulse` and `Signal Lantern - Free-Time Pulse` apply each recipe's free-time fallback, with the arpeggiator off.
- **Sugar Static - Mono Downsample** applies the recipe's mono downsample variation over the parent.
- **GOATED print recipes** (Reverse Slate, Gathering Fourths, Back Edge, Sides to Center, Half-Speed Bead) are delivered as their playable source patches. The companion reverse and varispeed WAV prints were not rendered because there was no audio renderer. The written print steps are in *Audition Notes*.
- **Seed:** serum-mcp's stock harmonic seed rendered at about −57 dBFS, because its level is anchored to an absent fundamental. The same partials were rendered directly to PCM at a working level, as the resampling book's "verified equivalent audio fixture" option allows.

## Not included

These targets were dropped because each needed manual work (a recording to download, a print from Serum, or a setting that has to be made in Serum's own interface). Each is recorded in the manifest with its planned path.

| Planned preset | Reason |
| --- | --- |
| Recorded Fracture | Needs the original CC0 WAV 'Cracking ice #1' (BigSoundBank #2205); bigsoundbank.com is not reachable from the build environment. |
| Metal Pull Recording | Needs the original CC0 WAV 'Zipper Regular Pull Deep 02' (Freesound #536237; original download requires a Freesound login and freesound.org is not reachable). |
| Two Open Windows - Dotted Eighth | Defining setting (BPM-synced dotted-1/8 Delay division) has no documented encoding in the installed parameter map; the recipe requires resolving it in the Serum UI. |
| Thumbprint Freeze | Manual build: needs Held-note.wav/Contact.wav printed from Thumbprint in Serum and a manual granular scan setup in the Serum UI (no renderer or Serum UI available). |
