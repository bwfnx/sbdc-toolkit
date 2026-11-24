"""Plain-assert tests. Run: py tools/test_build_resources.py"""
import re, shutil, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_resources as b

HERE = Path(__file__).parent


def card(title, topic, added="2026-10-08", href="a.html"):
    return {"title": title, "tagline": "t", "links": [{"label": "Open", "href": href}],
            "topic": topic, "kind": "Guide", "added": added}


def test_slug():
    assert b.slug("Client meetings & notes") == "client-meetings-notes"
    assert b.slug("Reporting & Neoserra") == "reporting-neoserra"


def test_topics_in_spec_order():
    assert b.TOPICS == ["My day", "Client meetings & notes", "Funding & lending",
                        "Marketing & outreach", "Events & training", "Reporting & Neoserra"]


def test_unsafe_href_rejected():
    for bad in ("javascript:alert(1)", " JavaScript:alert(1)", "java\tscript:x", "data:text/html,x", "vbscript:x"):
        try:
            b.render_card(card("Bad", "Start here", href=bad))
        except ValueError as err:
            assert "Bad" in str(err), str(err)
        else:
            raise AssertionError(f"accepted {bad!r}")
    for ok in ("https://example.org/a", "HTTP://example.org", "a.html", "resources/x/y.pdf", "#top"):
        b.render_card(card("Ok", "Start here", href=ok))


def test_build_rejects_unsafe_href():
    import json
    with tempfile.TemporaryDirectory() as d:
        docs = _tmp_docs(d)
        data = json.loads((docs / "resources.json").read_text(encoding="utf-8"))
        data["cards"].append(card("Evil card", "Start here", href="javascript:alert(1)"))
        (docs / "resources.json").write_text(json.dumps(data), encoding="utf-8")
        before = (docs / "resources.html").read_bytes()
        _raises(docs, "Evil card")
        assert (docs / "resources.html").read_bytes() == before


def test_html_escaped():
    out = b.render_card(card("Q&A <draft> “GovCon”", "Start here"))
    assert "Q&amp;A &lt;draft&gt;" in out and "<draft>" not in out and "“GovCon”" in out


def test_topic_links_open_new_tab():
    data = {"intros": {}, "cards": [card("x", "Funding & lending")]}
    page = b.render_topic_page("Funding & lending", data, "")
    tags = re.findall(r"<a [^>]*>", page)
    assert tags and all('target="_blank"' in t and 'rel="noopener"' in t for t in tags)


def test_topic_page_caps_at_five():
    cards = [card(f"C{i}", "Funding & lending", added=f"2026-10-0{i}") for i in range(1, 8)]
    page = b.render_topic_page("Funding & lending", {"intros": {}, "cards": cards}, "")
    assert page.count('class="dcard"') == 5
    assert page.index("C7") < page.index("C3") and "C2<" not in page
    assert page.count("See all") == 1 and 'href="../resources.html#funding-lending"' in page
    assert 'href="../a.html"' in page


def test_empty_topic():
    data = {"intros": {}, "cards": [card("x", "Start here")]}
    page = b.render_topic_page("My day", data, "")
    assert "Nothing here yet." in page and "See all" not in page
    assert 'id="my-day"' not in b.render_sections(data)


def test_migration_keeps_every_link():
    orig = (HERE / "fixture-resources-2026-10-08.html").read_text(encoding="utf-8")
    want = set(re.findall(r'href="([^"]*)"', orig))
    assert len(want) >= 20
    with tempfile.TemporaryDirectory() as d:
        docs = Path(d) / "docs"
        docs.mkdir()
        shutil.copy(HERE.parent / "docs" / "resources.html", docs)
        shutil.copy(HERE.parent / "docs" / "resources.json", docs)
        written = b.build(docs)
        assert len(written) == 7
        got = set(re.findall(r'href="([^"]*)"', (docs / "resources.html").read_text(encoding="utf-8")))
    assert want <= got, want - got


def _tmp_docs(d):
    docs = Path(d) / "docs"
    docs.mkdir()
    shutil.copy(HERE.parent / "docs" / "resources.html", docs)
    shutil.copy(HERE.parent / "docs" / "resources.json", docs)
    return docs


def _raises(docs, *words):
    try:
        b.build(docs)
    except ValueError as err:
        assert all(w in str(err) for w in words), str(err)
    else:
        raise AssertionError("build did not raise")


def test_unknown_topic_raises():
    import json
    with tempfile.TemporaryDirectory() as d:
        docs = _tmp_docs(d)
        data = json.loads((docs / "resources.json").read_text(encoding="utf-8"))
        data["cards"].append(card("Typo card", "Strt here"))
        (docs / "resources.json").write_text(json.dumps(data), encoding="utf-8")
        _raises(docs, "Typo card", "Strt here")


def test_missing_marker_raises():
    with tempfile.TemporaryDirectory() as d:
        docs = _tmp_docs(d)
        p = docs / "resources.html"
        p.write_text(p.read_text(encoding="utf-8").replace("<!-- cards:start -->", ""), encoding="utf-8")
        _raises(docs, "<!-- cards:start -->")


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
    print("ok")
