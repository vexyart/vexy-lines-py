# this_file: tests/test_print_guide.py
"""Check the print-site and Fly integration in the generated documentation."""

from pathlib import Path


def test_print_guide_contains_themed_pages_and_expanded_topics() -> None:
    site = Path(__file__).resolve().parents[1] / "docs"
    guide = (site / "print_page/index.html").read_text(encoding="utf-8")

    assert 'id="print-site-page"' in guide
    assert "<vexy-menu " in guide and "<vexy-footer " in guide
    assert 'data-fly-hue="teal"' in guide
    assert 'href="https://fontlab.dev/fontlab-www-docstheme/fly/latest/fly.css' in guide
    for asset in ("css/print-site.css", "css/print-site-materialx.css"):
        assert f'href="../{asset}' in guide and (site / asset).is_file()
    for anchor in ("api-reference-api-reference", "topics-tag:api"):
        assert f'href="#{anchor}"' in guide and f'id="{anchor}"' in guide
