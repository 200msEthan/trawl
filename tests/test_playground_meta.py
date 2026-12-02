"""The playground page carries the tags that make shared links show a real preview."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://connabyss.github.io/trawl/"


def test_playground_has_link_preview_tags():
    page = (ROOT / "playground" / "index.html").read_text(encoding="utf-8")
    for tag in (
        f'<link rel="canonical" href="{URL}">',
        f'<meta property="og:url" content="{URL}">',
        f'<meta property="og:image" content="{URL}og.png">',
        '<meta name="twitter:card" content="summary_large_image">',
    ):
        assert tag in page, tag


def test_preview_image_is_published_with_the_page():
    image = ROOT / "playground" / "og.png"
    data = image.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    assert (width, height) == (1280, 640)  # GitHub's and most sites' best size
    assert len(data) < 1_000_000  # GitHub's social preview limit is 1 MB
    workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
    assert "cp playground/og.png site/og.png" in workflow
