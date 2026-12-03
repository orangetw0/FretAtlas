# FretAtlas

A guitar fretboard scale viewer. Start from the pentatonic and see which notes each other scale adds or drops. It's one HTML file with no build step.

## Features

### Viewer
- Realistic fretboard in Rosewood, Maple or Ebony, with 12, 15, 17, 21 or 24 frets (standard tuning).
- Buttons for all 12 keys. Changing the key slides every note to its new fret. **Cycle** steps through the keys in fourths, fifths or chromatically.
- **Drag any note** along a string and the whole shape moves with it, fret by fret. The key updates as you drag. This works on the full neck and on a single position.
- **Primary and secondary scale.** The primary defaults to minor pentatonic. The secondary can be any of 14 scales. Each has a Shown/Hidden button next to its menu. ⇄ swaps them.
- **Added and dropped notes.** Notes the secondary adds are hollow. Primary notes it leaves out are dashed.
- **Root and relative root.** The root is a square. The relative major/minor root (or a mode's parent major) is a diamond. **Play it from …** moves the root to the diamond and keeps every note in place, so C major turns into A natural minor with the same dots.
- **Positions:** 5 pentatonic boxes, or 7 three-notes-per-string shapes for 7-note scales.
- **Labels:** intervals, note names, or none.
- The legend sits right under the neck.

### Settings (⚙)
App theme, note colours (presets or your own), board finish, overlay style, frets shown, animation speed, reset. Settings are saved in the browser.

### Print and PDF (⎙)
The preview shows every page before you download. You choose the paper (Letter or A4), orientation, labels (intervals, notes or blank) and which scales to include.

1. **Colour atlas.** The primary scale with its positions, a chart comparing every scale to the primary, then one page per scale laid over the primary.
2. **B&W rows.** One scale per row on a plain fretboard, 3 to 8 rows per page. If the dots get too small for readable text (under 5.5 pt), they print without labels and each row heading lists the notes.

## Usage

Open `index.html` in a browser.

Keyboard: ← → change key · 0–7 pick a position · Space starts or stops the cycle · P opens the print preview · Esc closes panels.

`samples/` has example PDFs for A minor pentatonic.
