#!/usr/bin/env python3
"""Build a one-page shop site from a shop folder.

Usage:
    python3 scripts/build.py shops/<slug>            # writes docs/<slug>/index.html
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
        if not wa_url:
            buttons.append(f'<a class="btn btn-main" href="{esc(call_url)}">{ICONS["call"]}Call {esc(shop["phone"])}</a>')
        bar.append(f'<a href="{esc(call_url)}">{ICONS["call"]}Call</a>')
    hero_buttons = list(buttons)
    if shop.get("items"):
        hero_buttons.append(f'<a class="btn btn-light" href="#menu">{esc("See the " + shop.get("items_title", "menu").lower())}</a>')
    else:
        hero_buttons.append(f'<a class="btn btn-light" href="{esc(map_url)}" target="_blank" rel="noopener">{ICONS["pin"]}Directions</a>')
    bar.append(f'<a href="{esc(map_url)}" target="_blank" rel="noopener">{ICONS["pin"]}Directions</a>')

    hero_img = ""
    if photos:
        hero_img = f'<img src="photos/{esc(photos[0]["file"])}" alt="{esc(photos[0].get("alt", name))}" fetchpriority="high" width="1394" height="864">'

    # Top bar button: the main way to reach the shop.
    top_cta = ""
    if wa_url:
        top_cta = f'<a class="pill" href="{esc(wa_url)}">{ICONS["wa"]}WhatsApp</a>'
    elif call_url:
        top_cta = f'<a class="pill" href="{esc(call_url)}">{ICONS["call"]}Call</a>'

    rating = shop.get("rating")
    count = shop.get("review_count")
    source = shop.get("rating_source", "Google")
    info_rating = ""
    if rating:
        info_rating = (f'<div><dt>Rated</dt><dd class="rate"><span class="stars" aria-hidden="true">{stars(rating)}</span>'
                       f'{esc(rating)}' + (f' · {esc(count)} {esc(source)} reviews' if count else "") + "</dd></div>")

    # Proof strip
    facts = list(shop.get("facts", []))
    if rating and not any("review" in f.get("small", "").lower() for f in facts):
        facts.insert(0, {"big": f"{rating}★", "small": f"{count} {source} reviews" if count else "Rating"})
    facts_html = ""
    if facts:
        lis = "".join(f'<li><b>{esc(f["big"])}</b><span>{esc(f["small"])}</span></li>' for f in facts[:4])
        facts_html = f'<div class="facts"><ul>{lis}</ul></div>'

    nav = []

    # Top picks: every photo after the hero that has a caption.
    picks = [p for p in photos[1:] if p.get("caption")][:3]
    picks_html = ""
    if picks:
        cards = "".join(
            f'<figure class="pick"><div class="ph"><img src="photos/{esc(p["file"])}" alt="{esc(p.get("alt", p["caption"]))}" loading="lazy" width="640" height="800"></div>'
            f'<figcaption><h3>{esc(p["caption"])}</h3>' + (f'<span class="price">{esc(p["price"])}</span>' if p.get("price") else "<span></span>")
            + (f'<p>{esc(p["note"])}</p>' if p.get("note") else "") + "</figcaption></figure>"
            for p in picks)
        intro = f'<p>{esc(shop["picks_intro"])}</p>' if shop.get("picks_intro") else ""
        picks_html = (f'<section id="favourites"><div class="wrap"><div class="head"><div><p class="eyebrow">Top picks</p>'
                      f'<h2>{esc(shop.get("picks_title", "What people come back for"))}</h2></div>{intro}</div>'
                      f'<div class="picks">{cards}</div></div></section>')
        nav.append('<a href="#favourites">Top picks</a>')

    # Story
    about = shop.get("about", [])
    story_html = ""
    if about:
        story_photo = shop.get("story_photo")
        ph = (f'<div class="ph"><img src="photos/{esc(story_photo["file"])}" alt="{esc(story_photo.get("alt", name))}" loading="lazy" width="1200" height="744"></div>'
              if story_photo else "")
        highlights = "".join(f"<li>{esc(h)}</li>" for h in shop.get("highlights", []))
        chips = f'<ul class="chips">{highlights}</ul>' if highlights else ""
        paras = "".join(f'<p class="lead">{esc(t)}</p>' for t in about)
        story_html = (f'<section id="about" class="story"><div class="wrap">{ph}<div><p class="eyebrow">Our story</p>'
                      f'<h2>{esc(shop.get("about_title", "About us"))}</h2>{paras}{chips}</div></div></section>')
        nav.append('<a href="#about">Our story</a>')

    items = shop.get("items", [])
    items_html = ""
    if items:
        rows = "".join(
            f'<li><span class="n">{esc(i["name"])}' + (f'<small>{esc(i["note"])}</small>' if i.get("note") else "")
            + f'</span><i></i><b>{esc(i.get("price", ""))}</b></li>'
            for i in items)
        note = f'<p>{esc(shop["items_note"])}</p>' if shop.get("items_note") else ""
        title = shop.get("items_title", "Menu")
        order_btn = ""
        if wa_url:
            order_btn = f'<a class="btn btn-dark" href="{esc(wa_url)}">{ICONS["wa"]}{esc(shop.get("whatsapp_label", "WhatsApp us"))}</a>'
        elif call_url:
            order_btn = f'<a class="btn btn-dark" href="{esc(call_url)}">{ICONS["call"]}Call to order</a>'
        items_html = (f'<section id="menu"><div class="wrap menu-wrap"><aside><p class="eyebrow">{esc(title)}</p>'
                      f'<h2>{esc(shop.get("items_heading", "The full list"))}</h2>{note}{order_btn}</aside>'
                      f'<ul class="menu">{rows}</ul></div></section>')
        nav.append(f'<a href="#menu">{esc(title)}</a>')

    hours = shop["hours"]
    hour_rows = "".join(
        f'<tr data-day="{i}"><th>{DAY_NAMES[d]}</th><td>{esc(hours.get(d, "Closed"))}</td></tr>'
        for i, d in enumerate(DAYS))
    hours_json = json.dumps({str(i): hours.get(d, "Closed") for i, d in enumerate(DAYS)}).replace("<", "\\u003c")

    reviews = shop.get("reviews", [])
    reviews_html = ""
    if reviews:
        score = ""
        if rating:
            score = (f'<div class="score"><b>{esc(rating)}</b><span class="stars" aria-hidden="true">{stars(rating)}</span>'
                     + (f'<p>from {esc(count)} {esc(source)} reviews</p>' if count else "") + "</div>")
        cards = "".join(
            f'<blockquote><span class="stars" aria-hidden="true">{stars(r.get("stars", 5))}</span><p>“{esc(r["text"])}”</p>'
            f'<footer>{esc(r["author"])}' + (f' · {esc(r["source"])}' if r.get("source") else "") + "</footer></blockquote>"
            for r in reviews[:3])
        reviews_html = (f'<section id="reviews" class="reviews"><div class="wrap"><p class="eyebrow">Reviews</p><h2>What regulars say</h2>'
                        f'<div class="revs">{score}<div class="quotes">{cards}</div></div></div></section>')
        nav.append('<a href="#reviews">Reviews</a>')
    nav.append('<a href="#visit">Visit</a>')

    place_extra = ""
    if call_url:
        place_extra = f'<a class="btn btn-line" href="{esc(call_url)}">{ICONS["call"]}{esc(shop["phone"])}</a>'

    # Closing call to action over a photo
    final_html = ""
    if buttons:
        bg = shop.get("final_photo") or (photos[0] if photos else None)
        img = f'<img src="photos/{esc(bg["file"])}" alt="" loading="lazy">' if bg else ""
        final_html = (f'<section class="final">{img}<div class="wrap"><h2>{esc(shop.get("final_title", "See you soon"))}</h2>'
                      + (f'<p>{esc(shop["final_text"])}</p>' if shop.get("final_text") else "")
                      + f'<div class="ctas">{buttons[0]}</div></div></section>')

    credits = shop.get("photo_credits", [])
    credits_html = ""
    if credits:
        credits_html = '<div class="credit">Photos: ' + esc(", ".join(credits)) + "</div>"

    banner = ""
    robots = '<meta name="robots" content="noindex, nofollow">' if preview else ""
    if preview:
        banner = f'<div class="preview">Preview made for {esc(name)} by Heartland Web. Not live yet.</div>'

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
        "TOP_CTA": top_cta,
        "CATEGORY": esc(shop["category"] + (f" · {shop['area']}" if shop.get("area") else "")),
        "TAGLINE": esc(shop.get("tagline", "")),
        "HERO_IMG": hero_img,
        "BUTTONS": "".join(hero_buttons),
        "INFO_RATING": info_rating,
        "BAR": "".join(bar),
        "FACTS": facts_html,
        "PICKS": picks_html,
        "STORY": story_html,
        "ITEMS": items_html,
        "REVIEWS": reviews_html,
        "FINAL": final_html,
        "HOUR_ROWS": hour_rows,
        "HOURS_JSON": hours_json,
        "HOURS_NOTE": esc(shop.get("hours_note", "")),
        "ADDRESS": esc(shop["address"]),
        "MAP_URL": esc(map_url),
        "ICON_PIN": ICONS["pin"],
        "PLACE_EXTRA": place_extra,
        "FOOTER_EXTRA": esc(shop.get("footer_note", "")),
        "CREDITS": credits_html,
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
    ap.add_argument("--out", default=str(ROOT / "docs"))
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
