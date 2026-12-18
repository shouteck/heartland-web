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


ICONS = {
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3Z"/></svg>',
    "call": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2Z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>',
}


def render(shop, preview):
    missing = [k for k in REQUIRED if not shop.get(k)]
    if missing:
        sys.exit(f"shop.json is missing: {', '.join(missing)}")

    name = shop["name"]
    theme = {"deep": "#14352b", "accent": "#c2410c", "warm": "#f6c453", "paper": "#f7f3ea"}
    theme.update(shop.get("theme", {}))
    if shop.get("accent") and "accent" not in shop.get("theme", {}):
        theme["accent"] = shop["accent"]
    photos = shop.get("photos", [])
    map_q = shop.get("map_query") or f"{name} {shop['address']}"
    map_url = "https://www.google.com/maps/search/?api=1&query=" + quote(map_q)

    wa_url = call_url = ""
    if shop.get("whatsapp"):
        msg = quote(shop.get("whatsapp_message", f"Hi {name}, I saw your website."))
        wa_url = f"https://wa.me/{digits(shop['whatsapp'])}?text={msg}"
    if shop.get("phone"):
        call_url = f"tel:+{digits(shop['phone'])}"

    # Hero buttons: the first one available is the main one.
    buttons, bar = [], []
    if wa_url:
        buttons.append(f'<a class="btn btn-main" href="{esc(wa_url)}">{ICONS["wa"]}{esc(shop.get("whatsapp_label", "WhatsApp us"))}</a>')
        bar.append(f'<a href="{esc(wa_url)}">{ICONS["wa"]}WhatsApp</a>')
    if call_url:
        cls = "btn-ghost" if wa_url else "btn-main"
        buttons.append(f'<a class="btn {cls}" href="{esc(call_url)}">{ICONS["call"]}Call {esc(shop["phone"])}</a>')
        bar.append(f'<a href="{esc(call_url)}">{ICONS["call"]}Call</a>')
    buttons.append(f'<a class="btn btn-ghost" href="{esc(map_url)}" target="_blank" rel="noopener">{ICONS["pin"]}Directions</a>')
    bar.append(f'<a href="{esc(map_url)}" target="_blank" rel="noopener">{ICONS["pin"]}Directions</a>')

    hero_img = ""
    if photos:
        hero_img = f'<img src="photos/{esc(photos[0]["file"])}" alt="{esc(photos[0].get("alt", name))}" fetchpriority="high" width="1200" height="900">'

    # Fact strip
    facts = list(shop.get("facts", []))
    if shop.get("rating") and not any("rating" in f.get("small", "").lower() for f in facts):
        count = shop.get("review_count")
        facts.insert(0, {"big": f'{shop["rating"]}★', "small": f'{count} {shop.get("rating_source", "Google")} reviews' if count else "Rating"})
    facts_html = ""
    if facts:
        lis = "".join(f'<li><b>{esc(f["big"])}</b><span>{esc(f["small"])}</span></li>' for f in facts[:4])
        facts_html = f'<div class="facts"><div class="wrap"><ul>{lis}</ul></div></div>'

    highlights = "".join(f"<li>{esc(h)}</li>" for h in shop.get("highlights", []))
    highlights_html = f'<ul class="chips">{highlights}</ul>' if highlights else ""
    about = shop.get("about", [])
    about_html = "".join(f'<p class="lead">{esc(p)}</p>' for p in about)

    nav = ['<a href="#about">About</a>']

    gallery_html = ""
    if len(photos) > 1:
        figs = "".join(
            f'<figure><img src="photos/{esc(p["file"])}" alt="{esc(p.get("alt", name))}" loading="lazy" width="640" height="480">'
            f'<figcaption><b>{esc(p.get("caption", ""))}</b>' + (f'<span>{esc(p["price"])}</span>' if p.get("price") else "") + "</figcaption></figure>"
            for p in photos[1:4])
        gallery_html = (f'<section id="favourites"><div class="wrap"><h2>{esc(shop.get("gallery_title", "Customer favourites"))}</h2>'
                        f'<div class="sig">{figs}</div></div></section>')
        nav.append('<a href="#favourites">Favourites</a>')

    items = shop.get("items", [])
    items_html = ""
    if items:
        rows = "".join(
            f'<li><span class="n">{esc(i["name"])}' + (f'<small>{esc(i["note"])}</small>' if i.get("note") else "")
            + f'</span><i></i><b>{esc(i.get("price", ""))}</b></li>'
            for i in items)
        note = f'<p class="menu-note">{esc(shop["items_note"])}</p>' if shop.get("items_note") else ""
        title = shop.get("items_title", "Menu")
        items_html = (f'<section id="menu" class="menu-band"><div class="wrap"><h2>{esc(title)}</h2>'
                      f'<ul class="menu">{rows}</ul>{note}</div></section>')
        nav.append(f'<a href="#menu">{esc(title)}</a>')

    hours = shop["hours"]
    hour_rows = "".join(
        f'<tr data-day="{i}"><th>{DAY_NAMES[d]}</th><td>{esc(hours.get(d, "Closed"))}</td></tr>'
        for i, d in enumerate(DAYS))
    hours_json = json.dumps({str(i): hours.get(d, "Closed") for i, d in enumerate(DAYS)}).replace("<", "\\u003c")

    reviews = shop.get("reviews", [])
    reviews_html = ""
    if reviews:
        rating = shop.get("rating")
        score = ""
        if rating:
            count = shop.get("review_count")
            score = (f'<div class="score"><b>{esc(rating)}</b><span class="stars" aria-hidden="true">{stars(rating)}</span>'
                     + (f'<p>from {esc(count)} {esc(shop.get("rating_source", "Google"))} reviews</p>' if count else "") + "</div>")
        cards = "".join(
            f'<blockquote><span class="stars" aria-hidden="true">{stars(r.get("stars", 5))}</span><p>“{esc(r["text"])}”</p>'
            f'<footer>{esc(r["author"])}' + (f' · {esc(r["source"])}' if r.get("source") else "") + "</footer></blockquote>"
            for r in reviews[:3])
        reviews_html = (f'<section id="reviews"><div class="wrap"><h2>What regulars say</h2>'
                        f'<div class="revs">{score}<div class="quotes">{cards}</div></div></div></section>')
        nav.append('<a href="#reviews">Reviews</a>')
    nav.append('<a href="#visit">Visit</a>')

    place_extra = ""
    if call_url:
        place_extra = f'<a class="btn btn-line" href="{esc(call_url)}">{ICONS["call"]}{esc(shop["phone"])}</a>'

    banner = ""
    robots = '<meta name="robots" content="noindex, nofollow">' if preview else ""
    if preview:
        banner = (f'<div class="preview">Preview made for {esc(name)} by Heartland Web. Not live yet.</div>')

    page = TEMPLATE.read_text(encoding="utf-8")
    values = {
        "NAME": esc(name),
        "TITLE": esc(f"{name} | {shop['category']}" + (f" in {shop['area']}" if shop.get("area") else "")),
        "DESCRIPTION": esc(shop.get("description") or shop.get("tagline") or name),
        "DEEP": esc(theme["deep"]), "ACCENT": esc(theme["accent"]),
        "WARM": esc(theme["warm"]), "PAPER": esc(theme["paper"]),
        "ROBOTS": robots,
        "BANNER": banner,
        "NAV": "".join(nav),
        "CATEGORY": esc(shop["category"] + (f" · {shop['area']}" if shop.get("area") else "")),
        "TAGLINE": esc(shop.get("tagline", "")),
        "HERO_IMG": hero_img,
        "BUTTONS": "".join(buttons),
        "BAR": "".join(bar),
        "FACTS": facts_html,
        "ABOUT_TITLE": esc(shop.get("about_title", "About us")),
        "ABOUT": about_html,
        "HIGHLIGHTS": highlights_html,
        "ITEMS": items_html,
        "GALLERY": gallery_html,
        "HOUR_ROWS": hour_rows,
        "HOURS_JSON": hours_json,
        "HOURS_NOTE": esc(shop.get("hours_note", "")),
        "REVIEWS": reviews_html,
        "ADDRESS": esc(shop["address"]),
        "MAP_URL": esc(map_url),
        "ICON_PIN": ICONS["pin"],
        "PLACE_EXTRA": place_extra,
        "FOOTER_EXTRA": esc(shop.get("footer_note", "")),
    }
    for key, val in values.items():
        page = page.replace("{{" + key + "}}", val)
    if "{{" in page:
        left = page[page.index("{{"):page.index("{{") + 30]
        sys.exit(f"Template still has an unfilled placeholder: {left}")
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
