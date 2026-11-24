"""Render docs/resources.html cards and docs/topics/<slug>.html from docs/resources.json.

Run: py tools/build_resources.py
"""
import html
import json
import re
from pathlib import Path

TOPICS = ["My day", "Client meetings & notes", "Funding & lending",
          "Marketing & outreach", "Events & training", "Reporting & Neoserra"]  # spec 8.5 order
PINNED = "Start here"
START, END = "<!-- cards:start -->", "<!-- cards:end -->"
e = html.escape


def slug(topic):
    return re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")


def render_card(card, base=""):
    def href(h):
        bare = re.sub(r"[\x00-\x20]", "", h)  # browsers drop these before reading the scheme
        if re.match(r"[a-z][a-z0-9+.-]*:", bare, re.I) and not re.match(r"https?:", bare, re.I):
            raise ValueError(f'card "{card["title"]}" link "{h}" must be http(s) or relative')
        return h if re.match(r"[a-z][a-z0-9+.-]*:|#", h, re.I) else base + h
    links = "".join(f'<a href="{e(href(l["href"]))}">{e(l["label"])}</a>' for l in card["links"])
    return (f'<div class="dcard"><div class="org">{e(card["title"])}</div>'
            f'<div class="tagline">{e(card["tagline"])}</div><div class="links">{links}</div></div>')


def _topic_cards(topic, data):
    mine = [c for c in data["cards"] if c["topic"] == topic]
    return sorted(mine, key=lambda c: c["added"], reverse=True)  # stable: ties keep file order


def render_sections(data):
    out = []
    for topic in [PINNED] + TOPICS:
        cards = _topic_cards(topic, data)
        if not cards:
            continue
        intro = data.get("intros", {}).get(topic)
        intro_html = f"<p>{e(intro)}</p>" if intro else ""
        out.append(f'<section id="{slug(topic)}"><div class="wrap"><p class="eyebrow">Resources</p>'
                   f'<h2>{e(topic)}</h2><span class="rule"></span>{intro_html}'
                   f'<div class="dgrid">{"".join(render_card(c) for c in cards)}</div></div></section>')
    return "\n".join(out)


def render_topic_page(topic, data, style):
    cards = _topic_cards(topic, data)[:5]
    if cards:
        body = (f'<div class="dgrid">{"".join(render_card(c, "../") for c in cards)}</div>'
                f'<p><a href="../resources.html#{slug(topic)}">See all {e(topic)} →</a></p>')
    else:
        body = "<p>Nothing here yet.</p>"
    body = body.replace("<a href=", '<a target="_blank" rel="noopener" href=')
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            f'<title>{e(topic)} — Maryland SBDC</title>\n{style}\n</head>\n'
            f'<body class="guide"><div class="wrap"><h2>{e(topic)}</h2>{body}</div></body>\n</html>\n')


def build(docs):
    docs = Path(docs)
    data = json.loads((docs / "resources.json").read_text(encoding="utf-8"))
    known = set(TOPICS) | {PINNED}
    for c in data["cards"]:
        if c["topic"] not in known:
            raise ValueError(f'card "{c["title"]}" has unknown topic "{c["topic"]}"')
    page = (docs / "resources.html").read_text(encoding="utf-8")
    for m in (START, END):
        if page.count(m) != 1:
            raise ValueError(f"resources.html needs exactly one {m} marker, found {page.count(m)}")
    pre, rest = page.split(START, 1)
    if END not in rest:
        raise ValueError(f"{END} must come after {START} in resources.html")
    post = rest.split(END, 1)[1]
    (docs / "resources.html").write_text(
        f"{pre}{START}\n{render_sections(data)}\n{END}{post}", encoding="utf-8", newline="\n")
    style = "\n".join(re.findall(r"<style>.*?</style>", page, re.S))
    (docs / "topics").mkdir(exist_ok=True)
    written = [docs / "resources.html"]
    for t in TOPICS:
        p = docs / "topics" / f"{slug(t)}.html"
        p.write_text(render_topic_page(t, data, style), encoding="utf-8", newline="\n")
        written.append(p)
    return written


if __name__ == "__main__":
    for p in build(Path(__file__).resolve().parent.parent / "docs"):
        print("wrote", p)
