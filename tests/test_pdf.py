"""Print preview and PDF download."""
import io

import pytest
from pypdf import PdfReader


def download(page):
    with page.expect_download() as d:
        page.click("#pdfBtn")
    return PdfReader(io.BytesIO(open(d.value.path(), "rb").read()))


@pytest.mark.parametrize("pack,ink,orient,chords", [
    ("color", "color", "land", False),
    ("color", "color", "port", True),
    ("rows", "bw", "land", False),
    ("rows", "color", "port", True),
])
def test_preview_matches_pdf(page, pack, ink, orient, chords):
    page.click("#openPrint")
    page.click(f'#pvPack button[data-v="{pack}"]')
    if pack == "rows":
        page.click(f'#pvInk button[data-v="{ink}"]')
    page.click(f'#pvOrient button[data-v="{orient}"]')
    if chords:
        page.check("#pvChords")
    page.wait_for_timeout(400)
    preview = page.evaluate("document.querySelectorAll('#pvPages canvas').length")
    pdf = download(page)
    assert len(pdf.pages) == preview
    assert f"{preview} page" in page.locator("#pdfBtn").inner_text()
    assert page.errors == []


def test_rows_keep_labels_at_four_per_landscape_page(page):
    page.click("#openPrint")
    page.click('#pvPack button[data-v="rows"]')
    page.click('#pvLab button[data-v="note"]')
    page.click('#pvRows button[data-v="4"]')
    page.wait_for_timeout(400)
    assert page.locator("#pvHint").inner_text() == ""


def test_landscape_limits_rows(page):
    page.click("#openPrint")
    page.click('#pvPack button[data-v="rows"]')
    page.click('#pvOrient button[data-v="land"]')
    assert page.locator('#pvRows button[data-v="8"]').is_disabled()
