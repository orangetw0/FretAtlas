# FretAtlas

An interactive guitar fretboard scale viewer for learning how scales overlay on each other. It's one self-contained HTML file with no build step.

## Features

### Viewer
- **Realistic fretboard** in Rosewood, Maple or Ebony, showing 12, 15, 17, 21 or 24 frets (standard tuning).
- **Key buttons** for all 12 keys. Changing the key slides every note to its new fret. **Cycle** steps through keys in fourths, fifths or chromatically.
- **Primary + secondary overlay.** The primary scale defaults to minor pentatonic; the secondary can be any of 14 scales (pentatonics, blues, the seven modes, harmonic and melodic minor, Phrygian dominant). Swap them with ⇄.
- **Overlay styles:** Rings, Split, Ghost.
- **Root markers:** tonic = rounded square; relative major/minor root (or a mode's parent-major root) = diamond. Each scale is tagged Major, Minor or Diminished.
- **Positions:** 5 pentatonic boxes, or 7 three-notes-per-string shapes for 7-note scales.
- **Labels:** intervals, note names, or none for self-quizzing.
- **Readout:** interval map of what the secondary scale adds and leaves out.

### Settings (⚙)
- App theme: Auto, Light or Dark.
- Note colour palettes (Match board, FretAtlas, Classic, Sunset, Reef, Mono) or custom colours for primary, secondary and root ring. The primary colour also becomes the FretAtlas accent across the app and in the colour PDF.
- Board finish, overlay style, frets shown, key-change animation speed, and reset to defaults.
- Settings are remembered in the browser.

### Print & PDF (⎙)
A live preview of every page before you download. Options: paper size (Letter / A4), orientation (landscape / portrait), labels (intervals / notes / blank), and which scales to include. Both styles re-flow for portrait pages: position boxes wrap into a grid, and B&W rows fit up to 8 scales per page.

Two styles:
1. **Colour atlas** — the primary scale with its positions and a practice guide, a "scale DNA" chart comparing every scale to the primary, then one page per scale overlaid on the primary with full-neck and position views.
2. **B&W rows** — printer-friendly: a plain line fretboard per scale, one row per scale in the chosen key (3–8 rows per page). Notes shared with the primary are solid black, added notes are hollow, the tonic is a square and the relative/parent root a diamond.

## Usage

Open `index.html` in a browser.

Keyboard: ← → change key · 0–7 choose a position · Space starts/stops the key cycle · P opens print preview · Esc closes panels.

`samples/` has example PDFs for A minor pentatonic in both styles, landscape and portrait.
