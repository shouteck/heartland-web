#!/usr/bin/env python3
"""Build a one-page shop site from a shop folder.

Usage:
    python3 scripts/build.py shops/<slug>            # writes site/<slug>/index.html
    python3 scripts/build.py shops/<slug> --out DIR   # writes DIR/<slug>/index.html

A shop folder holds shop.json and a photos/ folder. Only the Python standard
library is used, so there is nothing to install.
"""
import argparse
import html
import json
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "template" / "page.html"
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
DAY_NAMES = {"mon": "Monday", "tue": "Tuesday", "wed": "Wednesday",
             "thu": "Thursday", "fri": "Friday", "sat": "Saturday", "sun": "Sunday"}

REQUIRED = ["slug", "name", "category", "address", "hours"]


def esc(value):
    return html.escape(str(value), quote=True)


def stars(rating):
    full = int(round(float(rating)))
    return "★" * full + "☆" * (5 - full)


def digits(phone):
    return "".join(ch for ch in phone if ch.isdigit())


def render(shop, preview):
    missing = [k for k in REQUIRED if not shop.get(k)]
    if missing:
        sys.exit(f"shop.json is missing: {', '.join(missing)}")

    name = shop["name"]
    accent = shop.get("accent", "#c2410c")
    photos = shop.get("photos", [])
    hero = photos[0]["file"] if photos else ""
    map_q = shop.get("map_query") or f"{name} {shop['address']}"
    map_url = "https://www.google.com/maps/search/?api=1&query=" + quote(map_q)

    # Action buttons
    buttons = []
    if shop.get("whatsapp"):
        msg = quote(shop.get("whatsapp_message", f"Hi {name}, I saw your website."))
        buttons.append(f'<a class="btn btn-main" href="https://wa.me/{digits(shop["whatsapp"])}?text={msg}">WhatsApp us</a>')
    if shop.get("phone"):
        buttons.append(f'<a class="btn" href="tel:+{digits(shop["phone"])}">Call {esc(shop["phone"])}</a>')
    buttons.append(f'<a class="btn" href="{esc(map_url)}" target="_blank" rel="noopener">Directions</a>')

    # Highlights (short selling points)
    highlights = "".join(f"<li>{esc(h)}</li>" for h in shop.get("highlights", []))
    highlights_html = f'<ul class="chips">{highlights}</ul>' if highlights else ""

    # Menu / services
    items = shop.get("items", [])
    items_html = ""
    if items:
        rows = "".join(
            f'<li><span>{esc(i["name"])}</span><span class="dots"></span><b>{esc(i.get("price", ""))}</b></li>'
            for i in items)
        items_html = f'<section><h2>{esc(shop.get("items_title", "Menu"))}</h2><ul class="menu">{rows}</ul></section>'

    # Gallery
    gallery_html = ""
    if len(photos) > 1:
        figs = "".join(
            f'<figure><img src="photos/{esc(p["file"])}" alt="{esc(p.get("alt", name))}" loading="lazy" width="640" height="480">'
            + (f'<figcaption>{esc(p["caption"])}</figcaption>' if p.get("caption") else "") + "</figure>"
            for p in photos[1:])
        gallery_html = f'<section><h2>Photos</h2><div class="gallery">{figs}</div></section>'

    # Hours
    hours = shop["hours"]
    hour_rows = "".join(
        f'<tr data-day="{i}"><th>{DAY_NAMES[d]}</th><td>{esc(hours.get(d, "Closed"))}</td></tr>'
        for i, d in enumerate(DAYS))
    hours_json = json.dumps({str(i): hours.get(d, "Closed") for i, d in enumerate(DAYS)})

    # Reviews
    reviews = shop.get("reviews", [])
    rating = shop.get("rating")
    rating_html = ""
    if rating:
        count = shop.get("review_count")
        src = shop.get("rating_source", "Google")
        rating_html = (f'<p class="rating"><span class="stars" aria-hidden="true">{stars(rating)}</span> '
                       f'<b>{esc(rating)}</b>' + (f' from {esc(count)} {esc(src)} reviews' if count else "") + "</p>")
    reviews_html = ""
    if reviews:
        cards = "".join(
            f'<blockquote><p>“{esc(r["text"])}”</p><footer><span class="stars" aria-hidden="true">{stars(r.get("stars", 5))}</span> '
            f'{esc(r["author"])}' + (f' · {esc(r["source"])}' if r.get("source") else "") + "</footer></blockquote>"
            for r in reviews)
        reviews_html = f'<section><h2>What customers say</h2>{rating_html}<div class="reviews">{cards}</div></section>'

    banner = ""
    robots = '<meta name="robots" content="noindex, nofollow">' if preview else ""
    if preview:
        banner = (f'<div class="preview">Preview made for {esc(name)} by Heartland Web. '
                  f'Not live yet. Like it? Reply to our email or WhatsApp.</div>')

    page = TEMPLATE.read_text(encoding="utf-8")
    values = {
        "NAME": esc(name),
        "TITLE": esc(f"{name} | {shop['category']}" + (f" in {shop['area']}" if shop.get("area") else "")),
        "DESCRIPTION": esc(shop.get("description") or shop.get("tagline") or name),
        "ACCENT": esc(accent),
        "ROBOTS": robots,
        "BANNER": banner,
        "CATEGORY": esc(shop["category"] + (f" · {shop['area']}" if shop.get("area") else "")),
        "TAGLINE": esc(shop.get("tagline", "")),
        "HERO": f'photos/{esc(hero)}' if hero else "",
        "HERO_ALT": esc(photos[0].get("alt", name)) if photos else "",
        "BUTTONS": "".join(buttons),
        "ABOUT": "".join(f"<p>{esc(p)}</p>" for p in shop.get("about", [])),
        "HIGHLIGHTS": highlights_html,
        "ITEMS": items_html,
        "GALLERY": gallery_html,
        "HOUR_ROWS": hour_rows,
        "HOURS_JSON": hours_json,
        "HOURS_NOTE": esc(shop.get("hours_note", "")),
        "REVIEWS": reviews_html,
        "ADDRESS": esc(shop["address"]),
        "MAP_URL": esc(map_url),
        "FOOTER_EXTRA": esc(shop.get("footer_note", "")),
    }
    for key, val in values.items():
        page = page.replace("{{" + key + "}}", val)
    if "{{" in page:
        sys.exit("Template still has an unfilled {{placeholder}}")
    return page


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shop_dir")
    ap.add_argument("--out", default=str(ROOT / "site"))
    ap.add_argument("--live", action="store_true",
                    help="build the paid, live version (no preview banner, search engines allowed)")
    args = ap.parse_args()

    shop_dir = Path(args.shop_dir).resolve()
    shop = json.loads((shop_dir / "shop.json").read_text(encoding="utf-8"))
    preview = not args.live and shop.get("preview", True)
    out_dir = Path(args.out) / shop["slug"]
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(render(shop, preview), encoding="utf-8")
    if (shop_dir / "photos").is_dir():
        shutil.copytree(shop_dir / "photos", out_dir / "photos", dirs_exist_ok=True)
    print(f"Built {out_dir / 'index.html'}")


if __name__ == "__main__":
    main()
