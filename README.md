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
- **Positions:** 5 pentatonic boxes (two notes per string), or 7 shapes with three notes per string for 7-note scales. Only the notes of the shape are shown. If part of a shape falls off the neck, the status line says so.
- **Scale steps.** Common moves from a scale you know to a related one, shown as intervals with the note names underneath: major pentatonic to major (+4 +7, F and B in C), minor pentatonic to blues (+♭5, E♭ in A), natural minor to harmonic minor (♭7 up to 7), and so on. Picking one sets both scales, keeps the shape where it is, switches to the relative key when needed (with a short notice), and scrolls the neck into view.
- **Key names** follow the major key a scale belongs to, so B♭ minor's relative major is D♭ (not C♯), and the key buttons follow the current scale.
- **Chords in the key (optional).** The chord bar under the neck lists the triads or 7th chords of the key, with Roman numerals (i, ii, ♭III, IV...). Pick one and its notes turn the chord colour, still labelled from the key root, while the rest of the scale fades. PDF chord pages label chord tones 1, 3, 5 (and 7). The chords come from the secondary scale if it has 7 notes, otherwise from the primary, or from natural minor / major when the primary is a pentatonic. [ and ] step through them. The chord stays selected when you change key or drag the shape.
- **Labels:** intervals, note names, or none.
- The legend sits right under the neck and only lists the marker types on screen.

### Settings (⚙)
Instrument, strings and tuning, app theme, note colours (presets or your own, including the chord colour), board finish, overlay style, frets shown, animation speed, reset. Settings are saved in the browser.

**Instrument, strings and tuning.** Guitar with 6, 7 or 8 strings, or bass with 4, 5 or 6. Each has preset tunings:

- Guitar 6: Standard, Drop D, half step down, whole step down, Drop C, DADGAD, Open G, Open D, Open E, all fourths
- Guitar 7: Standard, Drop A, A standard · Guitar 8: Standard, Drop E
- Bass 4: Standard, Drop D, half step down, whole step down, fifths · Bass 5: Standard, High C, Drop A · Bass 6: Standard, Drop A

You can also set each string to any note (Custom). The neck, string gauges, note positions, position shapes and chords are all worked out from the open strings. The string names show at the nut, and the settings panel explains which strings changed and how far their notes move. The PDF footer names the tuning.

### Print and PDF (⎙)
The preview shows every page before you download. You choose the paper (Letter or A4), orientation, labels (intervals, notes or blank) and which scales to include.

1. **Atlas** (colour only). The primary scale with its positions, a chart comparing every scale to the primary, then one page per scale laid over the primary.
2. **Rows**, in colour or black and white. One scale per row on a plain fretboard, 3 to 5 rows per landscape page or 3 to 8 per portrait page. If the dots get too small for readable text (under 5 pt), or a label would not fit inside its shape with a margin, they print without labels and each row heading lists the notes.

Tick **Add chord pages** to add one row per chord of the key at the end, in either style.

### Phones and tablets
On phones, and on tablets held upright, the neck runs down the page with the nut at the top and the low string on the left, like a chord chart. Dragging a note works up and down the neck. Choosing a position scrolls it into view. A **Turn** button above the neck switches between across and down the page; the choice is remembered. The same choice is in Settings (Auto, Across, Down the page). Buttons use drawn icons, and the keyboard hints are hidden on touch screens.

## Usage

Open `index.html` in a browser, or use the hosted copy at **https://orangetw0.github.io/FretAtlas/** once GitHub Pages is on.

### Publishing with GitHub Pages

The site is plain static files at the repository root, so no build step is needed.

1. Make the repository public (Settings → General → Danger Zone → Change visibility).
2. Settings → Pages → Build and deployment → Source: **Deploy from a branch**.
3. Branch: **main**, folder: **/ (root)**, then Save.
4. After a minute the site is live at `https://orangetw0.github.io/FretAtlas/`.

`.nojekyll` tells Pages to serve the files as they are. `manifest.webmanifest` and `icons/` let phones add FretAtlas to the home screen. The page loads jsPDF from cdnjs and its fonts from Google Fonts; everything else is in `index.html`.

Keyboard: ← → change key · 0–7 pick a position · Space starts or stops the cycle · P opens the print preview · Esc closes panels.

`samples/` has example PDFs for A minor pentatonic, and one for A Dorian with triad pages.
