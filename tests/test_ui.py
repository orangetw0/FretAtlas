"""Interface behaviour in a real browser."""
import json


def test_loads_without_errors(page):
    assert page.locator("#title").inner_text().startswith("A")
    assert page.errors == []


def test_key_button_changes_title_and_keeps_shape(page):
    page.click('[data-k="0"]')
    assert page.locator("#title").inner_text().startswith("C")


def test_key_buttons_follow_the_scale(page):
    page.select_option("#selP", "ionian")
    assert page.locator('[data-k="1"]').inner_text() == "D♭"
    page.select_option("#selP", "minpent")
    assert page.locator('[data-k="1"]').inner_text() == "C♯"


def test_drag_moves_the_key(page):
    box = page.evaluate("""()=>{const r=[...document.querySelectorAll('#layer .dot.tonic')].map(e=>e.getBoundingClientRect()).filter(r=>r.left>400)[0];return[r.left+r.width/2,r.top+r.height/2]}""")
    page.mouse.move(*box)
    page.mouse.down()
    for i in range(1, 25):
        page.mouse.move(box[0] + i * 10, box[1])
    page.mouse.up()
    assert not page.locator("#title").inner_text().startswith("A ")


def test_relative_switch_keeps_dots(page):
    before = page.evaluate("[...document.querySelectorAll('#layer .dot:not(.out)')].length")
    page.click("#relGo")
    page.wait_for_timeout(700)
    assert page.locator("#title").inner_text().startswith("C major pentatonic")
    after = page.evaluate("[...document.querySelectorAll('#layer .dot:not(.out)')].length")
    assert before == after


def test_scale_step_sets_both_scales(page):
    page.click('.step[data-i="2"]')
    t = page.locator("#title").inner_text()
    assert "minor pentatonic" in t and "Minor Blues".lower() in t.lower()
    assert "E♭" in page.locator("#facts").inner_text()


def test_position_shows_only_the_shape(page):
    page.click('#segPos button[data-v="1"]')
    page.wait_for_timeout(600)
    count = page.evaluate("document.querySelectorAll('#layer .dot.p:not(.out),#layer .dot.both:not(.out),#layer .dot.drop:not(.out)').length")
    assert count == 12  # two notes on each of six strings


def test_chord_bar_highlights_tones(page):
    page.click('#segChord button[data-c="3"]')
    assert page.evaluate("document.querySelectorAll('#layer .dot.ct:not(.out)').length") > 0
    page.keyboard.press("[")
    page.keyboard.press("[")
    page.keyboard.press("[")
    page.keyboard.press("[")
    assert page.evaluate("window.__fa.st.chord") == -1


def test_settings_instrument_and_tuning(page):
    page.click("#openSet")
    page.click('#segType button[data-v="bass"]')
    page.select_option("#selTun", "fifths")
    assert "Bass, 4 strings" in page.locator("#status").inner_text()
    assert page.evaluate("document.querySelectorAll('#svgbox text').length") > 0


def test_bad_saved_settings_are_repaired(page):
    page.evaluate("""()=>localStorage.setItem('fretatlas2',JSON.stringify({frets:'21',anim:'zzz',prim:'constructor',
      inst:{type:'guitar',n:6,tun:'custom',custom:[1,2]},pdf:{rows:'6'}}))""")
    page.reload()
    page.wait_for_function("window.__fa && window.__fa.SC")
    st = page.evaluate("window.__fa.st")
    assert st["frets"] == 21 and st["anim"] == "smooth" and st["prim"] == "minpent" and st["inst"]["tun"] == "std"
    assert page.errors == []


def test_phone_uses_vertical_neck_and_turn_button(phone):
    assert phone.evaluate("document.body.classList.contains('vert')")
    phone.tap("#dirBtn")
    assert not phone.evaluate("document.body.classList.contains('vert')")
    assert phone.evaluate("document.documentElement.scrollWidth<=innerWidth")
    assert phone.errors == []


def test_no_emoji_or_symbol_icons(page):
    html = page.content()
    for ch in "⎙⚙⇄▶❚✕●":
        assert ch not in html


def test_blues_position_keeps_the_blue_note(page):
    page.select_option("#selP", "blues")
    page.select_option("#selS", "none")
    page.click('#segPos button[data-v="1"]')
    page.wait_for_timeout(600)
    labels = page.evaluate("[...document.querySelectorAll('#layer .dot:not(.out) b')].map(b=>b.textContent)")
    assert "♭5" in labels


def test_open_e_names_g_sharp_at_the_nut(page):
    page.click("#openSet")
    page.select_option("#selTun", "opene")
    names = page.evaluate("[...document.querySelectorAll('#svgbox text')].map(t=>t.textContent)")
    assert "G♯" in names and "A♭" not in names
