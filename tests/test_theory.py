"""Music theory checks run against the app's own functions (window.__fa)."""
import pytest

A, C, BB, FS = 9, 0, 10, 6


def notes(page, scale, root):
    return page.evaluate("([s,r])=>{const f=window.__fa,P=f.SC[s],m=f.spell(P,r);return P.iv.map(v=>m.get(v))}", [scale, root])


@pytest.mark.parametrize("scale,root,expected", [
    ("minpent", A, ["A", "C", "D", "E", "G"]),
    ("majpent", C, ["C", "D", "E", "G", "A"]),
    ("blues", A, ["A", "C", "D", "E♭", "E", "G"]),
    ("ionian", C, ["C", "D", "E", "F", "G", "A", "B"]),
    ("dorian", A, ["A", "B", "C", "D", "E", "F♯", "G"]),
    ("aeolian", BB, ["B♭", "C", "D♭", "E♭", "F", "G♭", "A♭"]),
    ("harmmin", A, ["A", "B", "C", "D", "E", "F", "G♯"]),
    ("ionian", FS, ["F♯", "G♯", "A♯", "B", "C♯", "D♯", "E♯"]),
])
def test_scale_spelling(page, scale, root, expected):
    assert notes(page, scale, root) == expected


def test_every_7_note_scale_uses_each_letter_once(page):
    bad = page.evaluate("""()=>{const f=window.__fa,out=[];
      for(const P of f.SCALES){if(P.iv.length!==7)continue;for(let r=0;r<12;r++){
        const L=P.iv.map(v=>f.spell(P,r).get(v)[0]);if(new Set(L).size!==7)out.push(P.id+'@'+r)}}return out}""")
    assert bad == []


def test_relative_major_of_b_flat_minor_is_d_flat(page):
    assert page.evaluate("()=>{const f=window.__fa,P=f.SC.minpent;return f.spell(P,10).get(P.rel[0])}") == "D♭"


def chords(page, scale, root, kind):
    return page.evaluate("""([s,r,k])=>{const f=window.__fa;f.st.ctype=k;const c=f.chordsOf(f.SC[s],r).map(x=>[x.roman,x.name]);f.st.ctype='tri';return c}""",
                         [scale, root, kind])


def test_c_major_triads(page):
    assert chords(page, "ionian", C, "tri") == [["I", "C"], ["ii", "Dm"], ["iii", "Em"], ["IV", "F"],
                                                ["V", "G"], ["vi", "Am"], ["vii°", "B°"]]


def test_c_major_sevenths(page):
    assert [n for _, n in chords(page, "ionian", C, "7th")] == ["Cmaj7", "Dm7", "Em7", "Fmaj7", "G7", "Am7", "Bm7♭5"]


def test_a_dorian_triads(page):
    assert chords(page, "dorian", A, "tri") == [["i", "Am"], ["ii", "Bm"], ["♭III", "C"], ["IV", "D"],
                                                ["v", "Em"], ["vi°", "F♯°"], ["♭VII", "G"]]


def test_a_harmonic_minor_has_e_major_and_g_sharp_dim(page):
    names = [n for _, n in chords(page, "harmmin", A, "tri")]
    assert names[4] == "E" and names[6] == "G♯°" and names[2] == "C+"


def boxes(page, scale, root):
    return page.evaluate("""([s,r])=>window.__fa.boxes(window.__fa.SC[s],r).map(b=>({lo:b.lo,hi:b.hi,cut:b.cut,set:[...b.set]}))""", [scale, root])


def test_a_minor_pentatonic_boxes_are_the_standard_five(page):
    got = [(b["lo"], b["hi"]) for b in boxes(page, "minpent", A)]
    assert got == [(5, 8), (7, 10), (9, 13), (12, 15), (14, 17)]


def test_box_one_frets_per_string(page):
    b = boxes(page, "minpent", A)[0]
    per = {}
    for k in b["set"]:
        s, f = map(int, k.split(":"))
        per.setdefault(s, []).append(f)
    # strings are numbered from the top of the drawing (high E = 0)
    assert {s: sorted(v) for s, v in per.items()} == {0: [5, 8], 1: [5, 8], 2: [5, 7], 3: [5, 7], 4: [5, 7], 5: [5, 8]}


def test_seven_note_positions_have_three_notes_per_string(page):
    for b in boxes(page, "ionian", C):
        per = {}
        for k in b["set"]:
            per[k.split(":")[0]] = per.get(k.split(":")[0], 0) + 1
        assert sorted(per.values()) == [3] * 6


@pytest.mark.parametrize("kind,n,tun,midi", [
    ("guitar", 6, "std", [40, 45, 50, 55, 59, 64]),
    ("guitar", 6, "dropd", [38, 45, 50, 55, 59, 64]),
    ("guitar", 6, "dadgad", [38, 45, 50, 55, 57, 62]),
    ("guitar", 7, "std", [35, 40, 45, 50, 55, 59, 64]),
    ("guitar", 8, "std", [30, 35, 40, 45, 50, 55, 59, 64]),
    ("bass", 4, "std", [28, 33, 38, 43]),
    ("bass", 5, "std", [23, 28, 33, 38, 43]),
])
def test_tuning_presets(page, kind, n, tun, midi):
    got = page.evaluate("([k,n,t])=>window.__fa.TUN[k][n].find(x=>x[0]===t)[2]", [kind, n, tun])
    assert got == midi
