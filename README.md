# FretAtlas

An interactive guitar fretboard scale viewer for learning how scales overlay on each other. It's one self-contained HTML file with no build step.

## Features

- **Realistic fretboard** (frets 0–17, standard tuning) in three finishes: Rosewood, Maple and Ebony.
- **Key buttons** for all 12 keys. Changing the key slides every note along the strings to its new fret. **Cycle** steps through the keys in fourths, fifths or chromatically.
- **Primary + secondary scale overlay.** The primary scale (orange) defaults to minor pentatonic. The secondary scale (teal) can be any of 14 scales: major and minor pentatonic, minor and major blues, the seven modes, harmonic minor, melodic minor and Phrygian dominant.
- **Overlay styles:** Rings, Split and Ghost.
- **Root markers:** the tonic is a rounded square. The relative major/minor root (or a mode's parent-major root) is a diamond. Each scale is tagged Major, Minor or Diminished.
- **Positions:** 5 pentatonic box shapes, or 7 three-notes-per-string shapes for 7-note scales.
- **Labels:** intervals, note names, or none (for quizzing yourself).
- **Readout:** an interval map showing which notes the secondary scale adds to the primary and which it leaves out.
- **PDF practice pack** for the current key, built in the browser with jsPDF on Letter or A4 paper:
  1. The primary scale across the neck, its positions, and a short practice guide
  2. A "scale DNA" chart comparing all 14 scales to the primary
  3. One page per scale overlaid on the primary, with full-neck and position views

## Usage

Open `index.html` in a browser.

Keyboard: ← → change key · 0–7 choose a position · Space starts or stops the key cycle.

`samples/` has an example PDF pack for A minor pentatonic.
