# Reviews

FretAtlas went through four independent reviews during development. Each reviewer worked on a copy of `index.html` in a headless browser and reported findings; fixes were then made in the main file. This page records what was found and what was done.

## Round 1 — Music theory check

Scope: scale data, note spelling in all 12 keys, chords of the key, position shapes, tunings, note placement, the relative switch.

Confirmed correct: all 14 scales (intervals, labels, quality, relative/parent root), letter-per-degree spelling, triads and 7th chords with Roman numerals for every 7-note scale, all tuning presets (MIDI values and octave names), note placement over 6 tunings × 14 scales, the relative-switch mapping table.

| Finding | Fix |
|---|---|
| A position drew every scale note in its fret range, so 7-note scales showed four notes on some strings, and alternate tunings showed extra notes. | `boxes()` returns the exact string/fret set of each shape; `collect()` only draws primary notes in that set. |
| Shapes past the last fret were silently trimmed (340 of 1080 boxes with 12 frets). | Each shape is placed in the octave that keeps the most notes; partial shapes are flagged on screen and in the PDF. |
| The relative-root name came from the fixed key list, so "Play it from G♭" landed on F♯. | Names now come from the scale's spelling; later, keys are spelled from their parent major key (see round 4). |
| Diamonds for the secondary scale's root had no legend entry. | Only the primary scale's relative root gets a diamond. |

Judgement calls left as they are: harmonic and melodic minor have no "Play it from" button (no scale in the list shares their notes); bass fifths tuning gives very wide positions.

## Round 2 — Bug review

Scope: every control and combination, persistence, PDFs (about 1,000 combinations), edge cases.

No JavaScript errors; preview and PDF page counts always matched.

| Finding | Fix |
|---|---|
| Position boxes cut off at 12 frets. | See round 1. |
| White text on light colours (dark mode pills, default dots). | Text colour picked by contrast ratio. |
| Ctrl/Cmd+P also opened the app's preview. | Shortcuts ignore modifier keys. |
| `[` / `]` never returned to "no chord". | The cycle includes "None". |
| Corrupt saved settings could squash the neck or break animation. | Every saved field is checked on load. |
| Chords followed a 7-note secondary even when the primary had 7 notes. | A 7-note primary wins. |
| Legend listed marker types that were not on the neck. | The legend is built from what is drawn. |
| 12th-fret double inlay sat on a string on 5-string bass. | Offset fixed for odd string counts. |

Open: positions in fifths or crossed custom tunings are correct but very wide.

## Round 3 — Functional QA (desktop, iPad, iPhone)

| Finding | Fix |
|---|---|
| Relative names used sharp spellings (F♯ major's relative minor shown as E♭). | Parent-major spelling (round 4). |
| PDF position labels collided; open-string letters spilled into the next diagram. | Short labels on narrow diagrams, footnote for cut-off shapes, no string letters on small diagrams, wider open-string column. |
| Focus was lost after pressing buttons that are rebuilt. | Focus is restored to the matching control after each update. |
| The key cycle kept running behind Settings and Print. | Opening a panel stops the cycle. |
| Panels did not trap focus; Escape stole focus when nothing was open. | Background is made inert while a panel is open; Escape only acts on an open panel. |
| Reset did not stop the cycle and replaced the settings object. | Reset stops the cycle and updates settings in place. |
| Prototype names (`constructor`) and invalid custom tunings in storage crashed the page. | Own-property checks and range checks on load. |
| The Turn button ended up under the header. | The page scrolls to the row that holds the button. |
| Download links were never released. | Blob URLs are revoked after the download starts. |

## Round 4 — UX/UI review (all views and sizes)

| Finding | Fix |
|---|---|
| B♭ minor called its relative major C♯; steps showed F𝄪 and B♯. | Keys are spelled from the major key they belong to; key buttons follow the current scale. |
| Scale steps changed the neck off-screen and could change key silently. | The neck scrolls into view; a notice says when the key changes. |
| Steps showed note names, against their own advice. | Steps show interval changes (+4 +7) with notes underneath, grouped into "From the pentatonic" and "One-note changes". |
| Position window did not line up on bass; 7/8-string necks shrank the dots. | Neck height grows with the string count; the window is sized from the strings. |
| Labels too small on touch screens; diamond labels tiny. | Larger dots, a minimum label size, smaller inlays. |
| Ghost overlay made added notes the hardest to see. | Added notes get a tinted fill and white label. |
| Chord mode mixed chord-relative numbers with the key-root square. | Labels stay relative to the key root on screen; PDF chord pages keep 1-3-5 roles with a chord-root square. |
| Scale names cut off on tablets and phones; neck below the first screen on phones; print options unusable on phones. | Narrow-screen layout: hidden "Primary/Secondary" labels, swap beside the menus, Turn beside the relative line, single-column print panel, non-sticky header on short screens. |
| Horizontal neck on phones did not follow the selected position. | The neck scrolls to the position window. |
| Atlas chord pages and 8-row landscape pages unreadable. | 4 chords per atlas page; landscape rows limited to 3–5. |
| Contrast below 4.5:1 for labels, step badges, the "Major" pill. | Darker text variants of the scale colours; darker pill colours. |
| Settings drawer was one long list; overlay control appeared twice. | Grouped into Instrument, Look, Neck and motion, Reset (asks twice); duplicate removed. |
| Chord bar sat above the more important controls; drag hint easy to miss. | Position, Labels and Overlay come first, then chords; the drag hint sits next to the legend. |
| Wording ("Off / scale", "Blank", "Scale DNA", repeated "is minor"). | Plain wording in the app and the PDF. |

Not adopted: hiding the Turn button on iPad landscape (it stays available for anyone who wants the vertical neck).

## Tests

The checks from these reviews are kept as an automated suite in [`tests/`](../tests). See the README for how to run it.
