# FretAtlas

[![Tests](https://github.com/orangetw0/FretAtlas/actions/workflows/tests.yml/badge.svg)](https://github.com/orangetw0/FretAtlas/actions/workflows/tests.yml)

FretAtlas is a scale trainer for guitar and bass students. You learn the pentatonic first and use it as a base. Then you pick a second scale and the neck shows which notes it adds and which it drops. You can move the shape along the neck, switch to the relative major or minor without moving a dot, light up the chords of the key, and print practice sheets. The whole app is one HTML file. There is no build step.

**Live site:** https://orangetw0.github.io/FretAtlas/

## Contents

- [How to learn with it](#how-to-learn-with-it)
- [Features](#features)
  - [Keys and key spelling](#keys-and-key-spelling)
  - [Primary and secondary scales](#primary-and-secondary-scales)
  - [The 14 scales](#the-14-scales)
  - [Markers](#markers)
  - [Positions](#positions)
  - [Labels and overlay designs](#labels-and-overlay-designs)
  - [Drag to move, and Cycle](#drag-to-move-and-cycle)
  - [Relative switch: "Play it from …"](#relative-switch-play-it-from-)
  - [Scale steps](#scale-steps)
  - [Interval readout](#interval-readout)
  - [Chords in the key](#chords-in-the-key)
  - [Legend](#legend)
- [Settings](#settings)
  - [Instrument, strings and tuning](#instrument-strings-and-tuning)
  - [Look](#look)
  - [Neck and motion](#neck-and-motion)
  - [Reset and saved settings](#reset-and-saved-settings)
- [Phones and tablets](#phones-and-tablets)
- [Print and PDF](#print-and-pdf)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Running locally](#running-locally)
- [Publishing on GitHub Pages](#publishing-on-github-pages)
- [Tests](#tests)
- [Reviews](#reviews)
- [Project layout](#project-layout)
- [How the code is organised](#how-the-code-is-organised)
- [Dependencies](#dependencies)
- [Browser support](#browser-support)
- [Known limitations](#known-limitations)
- [License](#license)

## How to learn with it

The app opens on A minor pentatonic with Dorian as the second scale. A good order to work through it:

1. **Learn the pentatonic positions.** Set the secondary scale to None. Pick positions 1 to 5 under the neck. Each one shows a box with two notes per string. Play each box, saying the intervals out loud, and start and end on the root (the square).
2. **Take one scale step.** Open the Scale steps card and pick a step such as "Minor Pentatonic → Dorian (+2 +6)". The shape stays where it is. Only the new notes appear. Learn the change as intervals, so it works in every key.
3. **Use the secondary overlay.** With a secondary scale on, shared notes, added notes and dropped notes each look different. Play the pentatonic shape first, then add the new notes and leave out the dashed ones.
4. **Switch to the relative key.** The diamond marks the relative major or minor root (or a mode's parent major). Press **Play it from …** and the same dots are read from that root. A minor pentatonic becomes C major pentatonic.
5. **Move the shape.** Drag any note along its string and the whole shape follows, fret by fret, changing key as it goes. Or press **Cycle** to step through all 12 keys in fourths, fifths or semitones.
6. **Add chords.** Pick a chord in the chord bar. Its notes turn the chord colour inside the scale, and the rest fade. Step through them with `[` and `]`.
7. **Print sheets.** Open **Print & PDF** and print the positions, overlay pages or rows of scales. Print once with labels Off and fill in the intervals from memory.

## Features

### Keys and key spelling

- There is one button per key, plus previous and next arrows.
- Changing key slides every dot to its new fret. The shape and the position stay selected.
- Keys are spelled from the major key the scale belongs to. For example, B♭ minor belongs to D♭ major, so its relative major is shown as D♭, not C♯. Every 7-note scale uses each letter once.
- The key buttons follow the current scale. With a major scale they read C D♭ D E♭ E F F♯ G A♭ A B♭ B. With the minor pentatonic they read C C♯ D D♯ E F F♯ G G♯ A B♭ B.

### Primary and secondary scales

- **Primary** is the scale you already know (minor pentatonic by default). Positions, the root square and the relative diamond all come from it.
- **Secondary** is the scale you are learning. It can be any of the 14 scales, or None.
- Each menu has a quality badge (Major, Minor or Diminished) and an eye button that shows or hides that scale on the neck. The secondary eye is disabled when the secondary is None.
- The swap button (two arrows between the menus) swaps primary and secondary. It does nothing when the secondary is None.
- The heading shows the key and both scales, for example "A minor pentatonic + Dorian". The line under it gives the primary's intervals and notes.

### The 14 scales

| Group | Scale | Intervals | Quality | Diamond marks |
|---|---|---|---|---|
| Pentatonic & blues | Minor Pentatonic | R ♭3 4 5 ♭7 | Minor | Relative major (♭3) |
| | Major Pentatonic | R 2 3 5 6 | Major | Relative minor (6) |
| | Minor Blues | R ♭3 4 ♭5 5 ♭7 | Minor | Relative major (♭3) |
| | Major Blues | R 2 ♭3 3 5 6 | Major | Relative minor (6) |
| Modes of the major scale | Major (Ionian) | R 2 3 4 5 6 7 | Major | Relative minor (6) |
| | Dorian | R 2 ♭3 4 5 6 ♭7 | Minor | Parent major (♭7) |
| | Phrygian | R ♭2 ♭3 4 5 ♭6 ♭7 | Minor | Parent major (♭6) |
| | Lydian | R 2 3 ♯4 5 6 7 | Major | Parent major (5) |
| | Mixolydian | R 2 3 4 5 6 ♭7 | Major | Parent major (4) |
| | Natural Minor (Aeolian) | R 2 ♭3 4 5 ♭6 ♭7 | Minor | Relative major (♭3) |
| | Locrian | R ♭2 ♭3 4 ♭5 ♭6 ♭7 | Diminished | Parent major (♭2) |
| Minor family | Harmonic Minor | R 2 ♭3 4 5 ♭6 7 | Minor | Relative major (♭3) |
| | Melodic Minor | R 2 ♭3 4 5 6 7 | Minor | Relative major (♭3) |
| | Phrygian Dominant | R ♭2 3 4 5 ♭6 ♭7 | Major | Parent harmonic minor (4) |

Each scale also has a short practice tip, shown under the interval readout and in the PDF.

### Markers

| Marker | Meaning |
|---|---|
| Filled dot in the primary colour | A primary note that the secondary also has ("In both"). Its exact look depends on the overlay design. |
| Secondary-coloured dot | A note the secondary **adds** to the primary. |
| Dashed hollow dot | A primary note the secondary **drops**. Leave it out when you switch scales. |
| Square | The root of the key. |
| Diamond | The root of the primary's relative major or minor, or its parent major (parent harmonic minor for Phrygian Dominant). Only primary notes get a diamond. |

If you hide the secondary, the primary shows as plain filled dots. If you hide the primary, only the secondary's notes are drawn.

### Positions

- **All** shows the full neck. Buttons 1 to 5 (pentatonic and blues) or 1 to 7 (7-note scales) show one shape.
- Pentatonic shapes have **two notes per string**. 7-note shapes have **three notes per string**. The blues scales use the five box shapes of their pentatonic (the status line says "Minor Pentatonic box shape"). See [Known limitations](#known-limitations) for how the blue note shows in a position.
- Only the primary notes that belong to the shape are drawn. Secondary notes inside the shape's fret range are still shown, so you can see where the added notes fall.
- A window frames the shape. On a narrow screen the neck scrolls to it.
- Each shape is placed in the octave where most of its notes fit on the neck. If part of it is still past the last fret, the status line says "part of this shape is off the neck; show more frets in Settings".
- The status line reads, for example, "Position 1 of 5 · frets 5–8 · two notes per string". With a non-standard instrument or tuning it also names the instrument and tuning.

### Labels and overlay designs

**Labels:** Intervals (R, ♭3, 4 …), Notes (A, C, D …) or Off.

**Overlay designs** change how shared and added notes are drawn on screen:

| Design | Shared note | Added note |
|---|---|---|
| Rings | Primary fill with a secondary-coloured ring | Hollow dot with a secondary ring |
| Split | Half primary, half secondary | Solid secondary dot |
| Ghost | Primary dot with a small secondary corner dot | Tinted dot with a dashed secondary border |

Dropped notes are dashed in every design.

### Drag to move, and Cycle

- **Drag** any dot along its string. The whole shape follows fret by fret and the key changes as you go. A tag above the neck shows the change, for example "A to B minor pentatonic · D major pentatonic". This works on the full neck and inside a position. It works with a mouse, a pen or a finger, and on the vertical neck too.
- **Cycle** steps through the keys on a timer. Choose the order (Chromatic, Fourths or Fifths) and the speed (2, 3, 5 or 8 seconds per key). Cycling stops when you pick a key, drag, open a panel or take a scale step.

### Relative switch: "Play it from …"

The line above the neck names the diamond, for example "C is the relative major of A minor pentatonic. C major pentatonic uses the same notes." The **Play it from C** button keeps every dot where it is and moves the root to the diamond:

- The primary becomes the scale with the same notes from the new root (minor pentatonic ↔ major pentatonic, Dorian → Major, Phrygian Dominant → Harmonic Minor, and so on).
- The secondary is converted the same way. If it has no match from the new root, it is turned off. The button's tooltip warns about this.
- The view goes back to the full neck. A selected chord stays on the same chord.
- Harmonic Minor and Melodic Minor have no button, because no other scale in the list has the same notes.

### Scale steps

The Scale steps card lists 12 common moves from a scale you know to a related one. Each button shows the change as intervals (for example +4 +7) with the note names in the current key underneath.

| Group | Step | Change |
|---|---|---|
| From the pentatonic | Major Pentatonic → Major | Adds the 4 and the 7 |
| | Minor Pentatonic → Natural Minor | Adds the 2 and the ♭6 |
| | Minor Pentatonic → Minor Blues | Adds the ♭5, between the 4 and the 5 |
| | Major Pentatonic → Major Blues | Adds the ♭3, between the 2 and the 3 |
| | Minor Pentatonic → Dorian | Adds the 2 and the 6 |
| | Major Pentatonic → Mixolydian | Adds the 4 and the ♭7 |
| | Minor Pentatonic → Phrygian | Adds the ♭2 and the ♭6 |
| | Major Pentatonic → Lydian | Adds the ♯4 and the 7 |
| One-note changes | Natural Minor → Harmonic Minor | Raise the ♭7 one fret to the 7 |
| | Major → Mixolydian | Lower the 7 one fret to the ♭7 |
| | Natural Minor → Dorian | Raise the ♭6 one fret to the 6 |
| | Major → Lydian | Raise the 4 one fret to the ♯4 |

Picking a step:

- sets the primary and secondary scales and turns both on,
- keeps the current position number (capped at the new primary's last position) and clears the chord,
- switches to the relative key when needed, so the dots do not move. For example, from A minor pentatonic, "Major Pentatonic → Major" plays in C. The button says "Plays in C." and a short notice says the key changed,
- scrolls the neck into view if it is off screen.

The step that matches the current scales is highlighted.

### Interval readout

The card under the neck ("What the overlay changes") has:

- a strip with one column per semitone (R to 7), a row for each scale and a row of note names,
- **Adds:** the secondary's new notes, as intervals and note names,
- **Drops:** the primary notes it leaves out, or "nothing" if all are kept,
- the secondary's quality and its relative or parent root,
- the chord, if one is selected (see below),
- a practice tip for the secondary scale (or the primary, when the secondary is None).

### Chords in the key

The chord bar lists the chords of the key, each with a Roman numeral and a name. Choose **Triads** or **7ths**.

- **Where the chords come from:** a 7-note primary scale wins. If the primary is not a 7-note scale, a 7-note secondary is used. Otherwise the pentatonic or blues primary borrows its parent: Natural Minor for minor pentatonic and minor blues, Major for major pentatonic and major blues. The title then says, for example, "Chords in A natural minor (built from the minor pentatonic)".
- **Roman numerals** use upper case for major and lower case for minor and diminished, with an accidental taken from the scale degree: i, ii, ♭III, IV, v, vi°, ♭VII in A Dorian. 7th chords use maj7, 7, m7, m7♭5 (ø7), °7, m(maj7), +maj7 and +7.
- **On the neck:** pick a chord and its tones turn the chord colour. Other scale notes fade and lose their labels. Labels stay relative to the key root on screen. Chord tones that are not in the shown scales are still drawn.
- The readout names the chord, its notes and degrees, and which of its notes are not in the primary scale.
- `[` and `]` step through the chords, including None. The chord stays selected when you change key or drag the shape. Taking a scale step clears it.

### Legend

The legend sits under the neck, next to the drag hint and the status line. It only lists marker types that are drawn right now: the primary scale, In both, Added by …, Dropped by …, Root (with its name), the relative or parent root (with its name), and the chord tone and other notes when a chord is selected.

## Settings

Open **Settings** (the sliders button). Changes apply at once.

### Instrument, strings and tuning

- **Type:** Guitar or Bass. Changing type resets to 6-string or 4-string standard tuning.
- **Strings:** guitar 6, 7 or 8; bass 4, 5 or 6.
- **Tuning:** a preset, or Custom. The table lists the open strings from low to high, as the app names them at the nut.

| Instrument | Preset | Open strings |
|---|---|---|
| Guitar, 6 strings | Standard | E A D G B E |
| | Drop D | D A D G B E |
| | Half step down (E♭) | E♭ A♭ D♭ G♭ B♭ E♭ |
| | Whole step down (D) | D G C F A D |
| | Drop C | C G C F A D |
| | DADGAD | D A D G A D |
| | Open G | D G D G B D |
| | Open D | D A D F♯ A D |
| | Open E | E B E G♯ B E |
| | All fourths | E A D G C F |
| Guitar, 7 strings | Standard | B E A D G B E |
| | Drop A | A E A D G B E |
| | A standard | A D G C F A D |
| Guitar, 8 strings | Standard | F♯ B E A D G B E |
| | Drop E | E B E A D G B E |
| Bass, 4 strings | Standard | E A D G |
| | Drop D | D A D G |
| | Half step down (E♭) | E♭ A♭ D♭ G♭ |
| | Whole step down (D) | D G C F |
| | Fifths (C G D A) | C G D A |
| Bass, 5 strings | Standard | B E A D G |
| | High C (E A D G C) | E A D G C |
| | Drop A | A E A D G |
| Bass, 6 strings | Standard | B E A D G C |
| | Drop A | A E A D G C |

- **Custom tuning:** under the menu there is one picker per string, numbered from the high string (string 1). Each picker offers the 12 notes within about half an octave of that string's standard pitch, with octave numbers (for example E2). Changing any string switches the tuning to Custom.
- **Explanation text:** under the pickers the app says what changed, string by string. For example, Drop D gives "String 6 (E to D) is 2 semitones lower, so every note on it moves 2 frets away from the nut." In standard tuning it says the positions match most method books.
- The neck, string gauges (lower strings are thicker; wound strings are drawn for bass and for guitar strings below G3), note placement, position shapes and chords are all worked out from the open strings. The status line and the PDF footer name the tuning.

### Look

- **App theme:** Auto (follows the system), Light or Dark.
- **Board finish:** Rosewood, Maple or Ebony. Each finish has its own wood, frets, inlays and string colours.
- **Note colours:** six palettes plus Custom.

| Palette | Notes |
|---|---|
| Match board | Default. Uses colours chosen for the current board finish. |
| FretAtlas | Orange, teal and violet. |
| Classic | Red, blue and green. |
| Sunset | Amber, pink and cyan. |
| Reef | Yellow, green and purple. |
| Mono | Light and mid grey, with a yellow chord colour. |
| Custom | Your own colours. |

- Four colour pickers set **Primary**, **Secondary**, **Chords** and **Root ring**. Changing any of them switches to Custom.
- A **colour wheel** shows where the three hues sit. The note under it checks the chord colour's hue against both scale colours. If it is less than 60° from either one, it warns that chord tones may be hard to pick out. Greys have no hue and are left out of the check.
- **Pick a chord colour for me** chooses the hue furthest from both scale colours and switches to Custom.
- The primary colour is also used for buttons and headings, and in the colour PDF. Text on coloured dots is black or white, whichever has the better contrast.

### Neck and motion

- **Frets shown:** 12, 15, 17 (default), 21 or 24. This also sets the frets printed in the PDF.
- **Neck direction:** Auto, Across, or Down the page. Auto runs the neck down the page on phones and on tablets held upright.
- **Key-change animation:** Smooth, Fast or Off. If your system asks for reduced motion, the dots do not animate.

### Reset and saved settings

- **Restore default settings** asks twice: the first press changes the label to "Tap again to reset everything" for 4 seconds. Reset keeps the current key, primary and secondary, and restores everything else, including the print options.
- Everything is saved in the browser's `localStorage` (key `fretatlas2`). Nothing is sent anywhere.
- Saved values are checked on load. Unknown or broken values (a missing scale, a bad colour, a custom tuning of the wrong length or more than 6 semitones from standard, an unknown option) fall back to the defaults. A row count outside 3–8 is clamped.

## Phones and tablets

- On phones, and on tablets held upright, the neck runs down the page with the nut at the top and the low string on the left, like a chord chart.
- The **Turn** button above the neck switches between across and down the page. The choice is saved, and the same setting is in Settings (Neck direction). The button is hidden on wide screens with a mouse.
- Dragging works with a finger, up and down the vertical neck. Choosing a position scrolls it into view.
- On narrow screens the scale menus stack with the swap button beside them, and the print panel becomes a single column. On short screens the header does not stick.
- Keyboard hints are hidden on touch screens.
- **Add to home screen:** [manifest.webmanifest](manifest.webmanifest) and the icons in [icons/](icons/) let phones and tablets install FretAtlas as a standalone app with its own icon ([icon-192.png](icons/icon-192.png), [icon-512.png](icons/icon-512.png), [maskable-512.png](icons/maskable-512.png), [apple-touch-icon.png](icons/apple-touch-icon.png), [favicon.svg](icons/favicon.svg)). There is no service worker, so the app still needs a connection to load.

## Print and PDF

Press **Print & PDF** (or `P`). The preview shows every page before you download. The download button shows the page count, and the PDF has the same pages as the preview.

### Options

| Option | Choices |
|---|---|
| Style | **Atlas** (colour only) or **Rows** |
| Ink (Rows only) | Colour or Black & white |
| Paper | Letter or A4 |
| Orientation | Landscape or Portrait |
| Rows per page (Rows only) | 3–5 in landscape, 3–8 in portrait (default 4). Atlas chord pages always hold 4 chords. |
| Mark notes shared with the primary (Rows only) | On: shared notes in the primary colour, added notes in the secondary style. Off: every scale on a plain neck. |
| Add chord pages for the key | Adds one row per chord (triads or 7ths, as set in the chord bar) at the end |
| Labels | Intervals, Notes or Off |
| Scales | Tick the scales to include. The primary is always included. **Select all** or **Primary only**. |

The PDF uses the current key, primary scale, secondary scale (for chords), instrument, tuning, frets shown and note colours. Note names are written with # and b, because the standard PDF fonts have no ♯ and ♭.

### Atlas pages

1. **Primary scale page:** the key, scale name, quality, intervals, notes, relative root and tip; the full neck; every position as its own diagram; "How to practise with these pages" in five steps; a legend.
2. **All scales compared with the primary:** one row per selected scale, with its quality, 12 interval cells (shared, added, dropped) and a Changes column such as "+2 +6".
3. **One page per selected scale, laid over the primary:** what it adds and drops (with note names), the tip, the full neck overlay, every primary position with the scale overlaid, an interval map and a legend.
4. **Chord pages** (optional): 4 chords per page, each on a full neck.

An atlas with all 14 scales is 15 pages.

### Rows pages

Each page has a header and a legend, then one scale per row on a full neck. Each row heading has the scale name, its intervals, notes, relative or parent root and quality. Chord pages (optional) use the same number of rows per page.

### Label size rule

PDF labels must be at least 5 pt and fit inside their marker with a margin. If any label on a diagram would be smaller, that diagram prints without labels:

- In Rows, the row heading then lists each interval with its note, and the page says "Dots are too small for labels at N rows per page."
- In the Atlas, small position diagrams may lose their labels; the interval map on the page lists the notes.
- The preview shows a hint when this happens. Use fewer rows to get labels back.

### Chord pages

Each chord row shows the Roman numeral, the chord name, its notes and their degrees (for example 1 ♭3 5). Chord tones are labelled by degree, the chord root is a square, and the other notes of the key are small faded dots.

### Footer and file name

Every page has a footer with the key, the primary scale, the instrument and tuning, the style, and the page number. Files are named like `FretAtlas A Minor Pentatonic colour atlas.pdf`, with "colour rows" or "BW rows" for the Rows style and "portrait" added in portrait. With chord pages, the name ends in "with chords".

### Samples

The [samples/](samples/) folder has example PDFs on Letter paper:

| File | Style | Pages |
|---|---|---|
| [A Minor Pentatonic colour atlas](samples/FretAtlas%20A%20Minor%20Pentatonic%20colour%20atlas.pdf) | Atlas, landscape | 15 |
| [A Minor Pentatonic colour atlas portrait](samples/FretAtlas%20A%20Minor%20Pentatonic%20colour%20atlas%20portrait.pdf) | Atlas, portrait | 15 |
| [A Minor Pentatonic colour rows](samples/FretAtlas%20A%20Minor%20Pentatonic%20colour%20rows.pdf) | Rows, colour, landscape | 4 |
| [A Minor Pentatonic BW rows](samples/FretAtlas%20A%20Minor%20Pentatonic%20BW%20rows.pdf) | Rows, black & white, landscape | 4 |
| [A Minor Pentatonic BW rows portrait](samples/FretAtlas%20A%20Minor%20Pentatonic%20BW%20rows%20portrait.pdf) | Rows, black & white, portrait | 3 |
| [A minor pentatonic BW rows with chords](samples/FretAtlas%20A%20Minor%20Pentatonic%20BW%20rows%20with%20chords.pdf) | Rows, black & white, with triad pages (A Dorian chords) | 6 |

## Keyboard shortcuts

| Key | Action |
|---|---|
| `←` / `→` | Previous / next key |
| `0` | Full neck |
| `1`–`7` | Position 1 to 7 (`6` and `7` only for 7-note scales) |
| `[` / `]` | Previous / next chord, including None |
| `Space` | Start or stop the cycle (not while a button has focus) |
| `P` | Open the print preview |
| `Esc` | Close Settings or the print preview |

Shortcuts are ignored while a panel is open, while a menu or input has focus, and when Ctrl, Cmd or Alt is held (so Ctrl+P still prints the browser page).

## Running locally

Open `index.html` in a browser. That is all.

If you prefer a local server, any static server works, for example:

```sh
python3 -m http.server 8000
# then open http://localhost:8000/
```

The page loads its fonts from Google Fonts and jsPDF from cdnjs. Without a network the app still works with system fonts, and the print preview still works, but **Download PDF** needs jsPDF.

## Publishing on GitHub Pages

The site is plain static files at the repository root.

1. Make the repository public (Settings → General → Danger Zone → Change visibility).
2. Go to Settings → Pages → Build and deployment → Source: **Deploy from a branch**.
3. Choose branch **main** and folder **/ (root)**, then Save.
4. After a minute or so the site is live at `https://orangetw0.github.io/FretAtlas/`.

The empty [.nojekyll](.nojekyll) file tells Pages to serve the files as they are, without Jekyll.

## Tests

The tests open `index.html` in headless Chromium with [Playwright](https://playwright.dev/python/) and check it through the app's own functions and the real interface.

| File | What it covers |
|---|---|
| [tests/conftest.py](tests/conftest.py) | Fixtures: a desktop page (1600×1000) and a phone page (390×844, touch). Collects page errors and console errors. |
| [tests/test_theory.py](tests/test_theory.py) | Note spelling in several keys, one letter per degree for every 7-note scale in all 12 keys, B♭ minor's relative major is D♭, triads and 7ths (C major, A Dorian, A harmonic minor), the five A minor pentatonic boxes, two notes per string in box 1, three notes per string in 7-note positions, tuning presets. |
| [tests/test_ui.py](tests/test_ui.py) | Loads without errors, key buttons and their spelling, drag to change key, relative switch keeps the dots, scale steps, positions show only the shape, chord bar and `[`, bass and fifths tuning, broken saved settings are repaired, vertical neck and Turn button on a phone with no sideways scroll, no emoji or symbol icons. |
| [tests/test_pdf.py](tests/test_pdf.py) | The preview and the downloaded PDF have the same page count for atlas and rows, colour and black & white, landscape and portrait, with and without chord pages; 4 rows per landscape page keep their labels; landscape disables more than 5 rows. |

Run them locally:

```sh
pip install -r tests/requirements.txt
python -m playwright install chromium
python -m pytest tests -q
```

Optional environment variables:

| Variable | Effect |
|---|---|
| `CHROME_PATH` | Use an installed Chrome or Chromium instead of Playwright's own. |
| `JSPDF_PATH` | Serve jsPDF from a local file instead of cdnjs, for offline runs. |
| `OFFLINE=1` | Answer Google Fonts requests with empty responses. |

For example, fully offline:

```sh
CHROME_PATH=/usr/bin/google-chrome JSPDF_PATH=/path/to/jspdf.umd.min.js OFFLINE=1 python -m pytest tests -q
```

The [Tests workflow](.github/workflows/tests.yml) runs the suite on GitHub Actions on every push and pull request (Ubuntu, Python 3.12, Playwright's Chromium).

## Reviews

FretAtlas went through four review rounds during development. Each finding and its fix is recorded in [docs/reviews.md](docs/reviews.md).

1. **Music theory check.** Confirmed the scale data, spelling, chords, tunings and note placement. Fixed positions that showed extra notes, shapes that were cut off silently, and relative-root names.
2. **Bug review.** About 1,000 PDF combinations and every control. Fixed text contrast, Ctrl/Cmd+P, the chord cycle never returning to None, corrupt saved settings, chord source priority, the legend and an inlay on 5-string bass.
3. **Functional QA** on desktop, iPad and iPhone. Fixed PDF label collisions, lost focus, the cycle running behind panels, focus trapping, reset, unsafe saved values, the Turn button position and download links.
4. **UX/UI review.** Brought in parent-major key spelling, interval-based scale steps, the narrow-screen layout, larger labels, the Ghost overlay fill, chord labels relative to the key, row limits for landscape, better contrast and a grouped Settings drawer.

## Project layout

```
.
├── index.html                 the whole app: markup, styles and script
├── manifest.webmanifest       web app manifest (add to home screen)
├── icons/
│   ├── favicon.svg
│   ├── maskable.svg
│   ├── apple-touch-icon.png
│   ├── icon-192.png
│   ├── icon-512.png
│   └── maskable-512.png
├── samples/                   example PDFs (see Print and PDF)
├── docs/
│   └── reviews.md             review findings and fixes
├── tests/
│   ├── conftest.py
│   ├── requirements.txt
│   ├── test_theory.py
│   ├── test_ui.py
│   └── test_pdf.py
├── .github/workflows/tests.yml
├── .nojekyll
├── .gitignore
└── README.md
```

## How the code is organised

Everything is in [index.html](index.html): CSS in one `<style>` block and the script in one block scope at the end.

**Data tables**

| Name | Holds |
|---|---|
| `TUN` | Tuning presets per instrument and string count, as MIDI numbers from the lowest string. |
| `SCALES` | The 14 scales: id, group, name, intervals (`iv`), interval labels (`lb`), quality, relative or parent root (`rel`), optional base shape (`base`) and tip. |
| `STEPS` | The 12 scale steps: from, to, explanation, group. |
| `THEMES` | Board finishes: wood, frets, inlays, strings and default note colours. |
| `PALS` | Note colour palettes. |
| `DEF` | Default settings, including the print options. |

**Music theory**

- `spell()` names each note of a scale with one letter per degree. `rootLet()` and `parentShift()` pick the letter from the parent major key.
- `boxes()` builds the position shapes (2 or 3 notes per string) as exact string/fret sets and picks the octave that fits best.
- `collect()` turns the primary, secondary, chord and position into a list of dots with kind (both, added, dropped), shape (root, diamond) and label.
- `keyScale()` and `chordsOf()` choose the 7-note scale for the key and stack thirds into triads or 7ths with names and Roman numerals.
- `sameSet()`, `relInfo()` and `relSwap()` handle the relative switch. `stepShift()` and `applyStep()` handle scale steps.

**Drawing**

- `boardSVG()` draws the fretboard as SVG: wood grain, frets spaced like a real neck, inlays, nut, strings with gauges, fret numbers and string names.
- `drawBoard()` places the dots as HTML elements over the SVG. Dots are keyed by string and fret relative to the root, so a key change moves the same elements and CSS animates the slide.
- `update()` re-renders the whole view from the settings object `st`, saves it, and restores focus to the control that was in use.
- The vertical neck is the same neck rotated 90° with CSS.

**Print engine**

`drawPack(d)` draws every PDF page through a small subset of the jsPDF API (`rect`, `roundedRect`, `circle`, `lines`, `text`, `setFont`, and so on). The `CanvasDoc` class implements the same calls on `<canvas>` elements, one per page. The preview passes a `CanvasDoc`; the download passes a real `jsPDF` document. Both run the same code, so the preview and the PDF match page for page. `packPlan()` works out the page count for the button and the preview.

For the tests, the page exposes its main functions and state as `window.__fa`.

## Dependencies

There are no build tools or packages for the app itself. It loads two things from CDNs:

- [jsPDF](https://cdnjs.com/libraries/jspdf) 2.5.1 from cdnjs, used only to write the PDF file. It is fetched in the background shortly after the page loads.
- [Barlow and Barlow Condensed](https://fonts.google.com/specimen/Barlow) from Google Fonts. If they fail to load, system fonts are used.

The tests need Python, [pytest](https://pytest.org/), [Playwright for Python](https://playwright.dev/python/) and [pypdf](https://pypi.org/project/pypdf/) (see [tests/requirements.txt](tests/requirements.txt)).

## Browser support

FretAtlas targets current desktop and mobile browsers. It uses recent CSS such as `light-dark()`, `color-mix()`, container query units and the `inert` attribute, so it needs roughly Chrome or Edge 123, Firefox 120, or Safari 17.5 or newer. Older browsers may show wrong colours or layout. Drag uses Pointer Events, so mouse, pen and touch all work. The automated tests run in Chromium only.

## Known limitations

- **Wide positions in some tunings.** Shapes are built from the open strings. In fifths tuning (bass), or in custom tunings where strings cross, the positions are correct but stretch over many frets.
- **No relative switch for Harmonic Minor and Melodic Minor.** No other scale in the list has the same notes, so there is no "Play it from …" button.
- **Standard spelling choices.** Keys follow the parent major key, so the app picks one name for each key: D♯ minor rather than E♭ minor, G♯ minor rather than A♭ minor, F♯ major rather than G♭ major. Some modes get sharp names the same way, for example E♯ Locrian (from F♯ major) instead of F Locrian.
- **Positions follow the primary scale only.** The secondary's added notes are shown within the window, but there are no separate shapes for the secondary.
- **Offline use.** There is no service worker. The page works from a local file, but PDF download needs jsPDF from cdnjs unless you change the script URL.

## License

No license has been chosen yet.
