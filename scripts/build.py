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
RENO_TEMPLATE = ROOT / "template" / "renovation.html"
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
DAY_NAMES = {"mon": "Monday", "tue": "Tuesday", "wed": "Wednesday",
             "thu": "Thursday", "fri": "Friday", "sat": "Saturday", "sun": "Sunday"}

REQUIRED = ["slug", "name", "category", "address", "hours"]

# What the main button asks for depends on the trade. A button only appears for a
# contact method the business lists publicly (whatsapp, phone or email in shop.json).
TRADES = {
    "food":       {"label": "Order on WhatsApp", "path": "Order ahead", "path_text": "Message us, collect at the counter", "items": "Menu"},
    "salon":      {"label": "Book an appointment", "path": "Book a visit", "path_text": "Pick a time that suits you", "items": "Services"},
    "beauty":     {"label": "Book an appointment", "path": "Book a visit", "path_text": "Pick a time that suits you", "items": "Treatments"},
    "renovation": {"label": "Ask for a free quote", "path": "Get a quote", "path_text": "Tell us about your home", "items": "Price guide"},
    "tuition":    {"label": "Ask about classes", "path": "Enquire", "path_text": "Levels, timings and fees", "items": "Classes"},
    "clinic":     {"label": "Book an appointment", "path": "Book a visit", "path_text": "Call or message the clinic", "items": "Services"},
    "florist":    {"label": "Order flowers", "path": "Order flowers", "path_text": "Tell us the occasion and date", "items": "Bouquets"},
    "retail":     {"label": "Ask us", "path": "Ask us", "path_text": "Check stock or opening hours", "items": "Products"},
    "other":      {"label": "Get in touch", "path": "Get in touch", "path_text": "We reply quickly", "items": "Services"},
}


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


CAMERA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8.5A1.5 1.5 0 0 1 4.5 7h2.3l1.5-2h7.4l1.5 2h2.3A1.5 1.5 0 0 1 21 8.5v9A1.5 1.5 0 0 1 19.5 19h-15A1.5 1.5 0 0 1 3 17.5Z"/><circle cx="12" cy="12.5" r="3.5"/></svg>'

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def render(shop, preview):
    missing = [k for k in REQUIRED if not shop.get(k)]
    if missing:
        sys.exit(f"shop.json is missing: {', '.join(missing)}")
    # Renovation, interior and handyman shops get their own layout (template/renovation.html).
    if shop.get("trade") == "renovation" and shop.get("layout", "renovation") == "renovation":
        return render_renovation(shop, preview)

    name = shop["name"]
    # deep = main colour panel, accent = button and highlight colour, paper = page background
    theme = {"deep": "#0d3a30", "accent": "#f4b400", "paper": "#f4f2ec"}
    theme.update({k: v for k, v in shop.get("theme", {}).items() if k in theme})
    photos = shop.get("photos", [])
    map_q = shop.get("map_query") or f"{name} {shop['address']}"
    map_url = "https://www.google.com/maps/search/?api=1&query=" + quote(map_q)

    trade = TRADES.get(shop.get("trade", "other"), TRADES["other"])
    wa_url = call_url = mail_url = ""
    if shop.get("whatsapp"):
        msg = quote(shop.get("whatsapp_message", f"Hi {name}, I saw your website."))
        wa_url = f"https://wa.me/{digits(shop['whatsapp'])}?text={msg}"
    if shop.get("phone"):
        call_url = f"tel:+{digits(shop['phone'])}"
    if shop.get("email"):
        mail_url = "mailto:" + shop["email"] + "?subject=" + quote(shop.get("email_subject", f"Enquiry for {name}"))
    # Main action: WhatsApp if listed, else phone, else email. Label follows the trade.
    main_url = wa_url or call_url or mail_url
    main_icon = ICONS["wa"] if wa_url else (ICONS["call"] if call_url else "")
    main_label = shop.get("action_label") or trade["label"]
    if not wa_url and call_url and not shop.get("action_label"):
        main_label = f"Call {shop['phone']}"
    main_btn = f'<a class="btn btn-yolk" href="{esc(main_url)}">{main_icon}{esc(main_label)}</a>' if main_url else ""

    items = shop.get("items", [])
    items_title = shop.get("items_title", trade["items"])
    hero_buttons = main_btn
    if items:
        hero_buttons += f'<a class="btn btn-line" href="#menu">See the {esc(items_title.lower())}</a>'
    else:
        hero_buttons += f'<a class="btn btn-line" href="{esc(map_url)}" target="_blank" rel="noopener">Directions</a>'

    top_cta = ""
    if main_url:
        top_cta = f'<a class="pill" href="{esc(main_url)}">{main_icon}{esc(shop.get("top_label", "WhatsApp" if wa_url else ("Call" if call_url else "Email us")))}</a>'

    bar = []
    if wa_url:
        bar.append(f'<a href="{esc(wa_url)}">WhatsApp</a>')
    if call_url:
        bar.append(f'<a href="{esc(call_url)}">Call</a>')
    if mail_url and not (wa_url and call_url):
        bar.append(f'<a href="{esc(mail_url)}">Email</a>')
    bar.append(f'<a href="{esc(map_url)}" target="_blank" rel="noopener">Directions</a>')

    # Name in the hero: an "&" gets the accent colour
    h1 = esc(name)
    if "&amp;" in h1:
        a, b = h1.split("&amp;", 1)
        h1 = f"{a.strip()} <em>&amp;</em> {b.strip()}"
    if shop.get("hero_lines"):
        h1 = "<br>".join(esc(x) for x in shop["hero_lines"]).replace("&amp;", "<em>&amp;</em>")

    hero_img = ""
    if photos:
        hero_img = f'<img src="photos/{esc(photos[0]["file"])}" alt="{esc(photos[0].get("alt", name))}" fetchpriority="high">'

    # Three quick paths under the hero
    paths = []
    if main_url:
        paths.append((main_url, shop.get("path_contact_title", trade["path"]),
                      shop.get("path_contact_text", trade["path_text"])))
    if items:
        first = items[0]
        paths.append(("#menu", f"The {items_title.lower()}", shop.get("path_menu_text", f'{first["name"]}, {first.get("price", "")}'.strip(", "))))
    paths.append(("#visit", "Find us", shop.get("path_visit_text", shop["address"].split(",")[0])))
    paths_html = "".join(f'<a href="{esc(u)}"><b>{esc(t)} {ARROW}</b><span>{esc(x)}</span></a>' for u, t, x in paths)

    nav = []

    # Products: first pick large, the next two beside it
    picks = [p for p in photos[1:] if p.get("caption")][:3]
    picks_html = ""
    if picks:
        figs = []
        for i, p in enumerate(picks):
            cls = "big" if i == 0 else "small"
            pos = f' style="object-position:{esc(p["position"])}"' if p.get("position") else ""
            figs.append(
                f'<figure class="prod {cls}"><div class="ph"><img src="photos/{esc(p["file"])}" alt="{esc(p.get("alt", p["caption"]))}" loading="lazy"{pos}></div>'
                f'<figcaption><div><h3>{esc(p["caption"])}</h3>' + (f'<p>{esc(p["note"])}</p>' if p.get("note") else "")
                + "</div>" + (f'<span class="price">{esc(p["price"])}</span>' if p.get("price") else "") + "</figcaption></figure>")
        intro = f'<p>{esc(shop["picks_intro"])}</p>' if shop.get("picks_intro") else "<p></p>"
        picks_html = (f'<section id="order"><div class="wrap"><div class="head"><h2>{esc(shop.get("picks_title", "What people come back for"))}</h2>{intro}</div>'
                      f'<div class="products n{len(picks)}">{"".join(figs)}</div></div></section>')
        nav.append(f'<a href="#order">{esc(shop.get("picks_nav", "Favourites"))}</a>')

    # Reviews: one big quote over a photo, the score, then two more
    rating = shop.get("rating")
    count = shop.get("review_count")
    source = shop.get("rating_source", "Google")
    reviews = shop.get("reviews", [])
    reviews_html = ""
    if reviews or rating:
        bg = shop.get("reviews_photo") or shop.get("story_photo") or (photos[0] if photos else None)
        img = f'<img src="photos/{esc(bg["file"])}" alt="">' if bg else ""
        big = ""
        if reviews:
            r0 = reviews[0]
            big = f'<blockquote>“{esc(r0["text"])}”</blockquote><cite>{esc(r0["author"])}, on {esc(r0.get("source", source))}</cite>'
        score = ""
        if rating:
            score = (f'<div class="rating"><span class="n">{esc(rating)}</span><div><div class="stars" aria-label="{esc(rating)} out of 5">{stars(rating)}</div>'
                     + (f'{esc(count)} reviews on {esc(source)}' if count else f'on {esc(source)}') + "</div></div>")
        more = "".join(f'<div><p>“{esc(r["text"])}”</p><span>{esc(r["author"])}</span></div>' for r in reviews[1:3])
        more_html = f'<div class="more-q">{more}</div>' if more else ""
        reviews_html = f'<section class="band" id="reviews">{img}<div class="wrap">{big}{score}{more_html}</div></section>'
        nav.append('<a href="#reviews">Reviews</a>')

    about = shop.get("about", [])
    story_html = ""
    if about:
        paras = "".join(f"<p>{esc(t)}</p>" for t in about)
        tags = "".join(f"<li>{esc(h)}</li>" for h in shop.get("highlights", []))
        tags_html = f'<ul class="tags">{tags}</ul>' if tags else ""
        story_html = (f'<section class="story" id="story"><div class="wrap"><h2>{esc(shop.get("about_title", "About us"))}</h2>'
                      f'<div class="body">{paras}{tags_html}</div></div></section>')
        nav.append('<a href="#story">Our story</a>')

    items_html = ""
    if items:
        rows = []
        for i in items:
            label = (f'<span><span class="nm">{esc(i["name"])}</span><span class="nt">{esc(i["note"])}</span></span>'
                     if i.get("note") else f'<span class="nm">{esc(i["name"])}</span>')
            rows.append(f'<li>{label}<span class="dots"></span><span class="pr">{esc(i.get("price", ""))}</span></li>')
        words = items_title.split(" ", 1)
        title = f"The <em>{esc(items_title.lower())}</em>" if len(words) == 1 else f"{esc(words[0])} <em>{esc(words[1])}</em>"
        note = f'<p>{esc(shop["items_note"])}</p>' if shop.get("items_note") else "<p></p>"
        foot_note = f'<p>{esc(shop["items_foot"])}</p>' if shop.get("items_foot") else "<p></p>"
        order = f'<a class="btn btn-yolk" href="{esc(main_url)}">{esc(main_label)}</a>' if main_url else ""
        items_html = (f'<section class="board" id="menu"><div class="wrap"><div class="head"><h2>{title}</h2>{note}</div>'
                      f'<ul class="menu">{"".join(rows)}</ul><div class="foot">{foot_note}{order}</div></div></section>')
        nav.append(f'<a href="#menu">{esc(items_title)}</a>')
    nav.append('<a href="#visit">Visit</a>')

    hours = shop["hours"]
    hour_rows = "".join(
        f'<tr data-day="{i}"><th>{DAY_NAMES[d]}</th><td>{esc(hours.get(d, "Closed"))}</td></tr>'
        for i, d in enumerate(DAYS))
    hours_json = json.dumps({str(i): hours.get(d, "Closed") for i, d in enumerate(DAYS)}).replace("<", "\\u003c")

    place_extra = f'<a class="btn btn-line" href="{esc(call_url)}">Call {esc(shop["phone"])}</a>' if call_url else ""
    place_note = f'<p class="sm">{esc(shop["place_note"])}</p>' if shop.get("place_note") else ""
    address_html = "<br>".join(esc(part.strip()) for part in shop["address"].split(","))

    credits = shop.get("photo_credits", [])
    credits_html = f'<span>Photos: {esc(", ".join(credits))}</span>' if credits else ""
    footer_extra = f'<span>{esc(shop["footer_note"])}</span>' if shop.get("footer_note") else ""

    banner = robots = ""
    if preview:
        robots = '<meta name="robots" content="noindex, nofollow">'
        banner = f'<div class="preview">{esc(shop.get("banner_text") or f"Preview made for {name} by Heartland Web. Not live yet.")}</div>'

    page = TEMPLATE.read_text(encoding="utf-8")
    values = {
        "TITLE": esc(f"{name} | {shop['category']}" + (f" in {shop['area']}" if shop.get("area") else "")),
        "DESCRIPTION": esc(shop.get("description") or shop.get("tagline") or name),
        "ROBOTS": robots, "BANNER": banner,
        "DEEP": esc(theme["deep"]), "ACCENT": esc(theme["accent"]), "PAPER": esc(theme["paper"]),
        "NAME": esc(name), "NAV": "".join(nav), "TOP_CTA": top_cta,
        "CATEGORY": esc(shop.get("hero_kicker") or (shop["category"] + (f" in {shop['area']}" if shop.get("area") else ""))),
        "H1": h1, "TAGLINE": esc(shop.get("tagline", "")), "BUTTONS": hero_buttons, "HERO_IMG": hero_img,
        "PATHS": paths_html, "PICKS": picks_html, "REVIEWS": reviews_html, "STORY": story_html, "ITEMS": items_html,
        "VISIT_TITLE": esc(shop.get("visit_title", "Come by")),
        "HOUR_ROWS": hour_rows, "HOURS_JSON": hours_json, "HOURS_NOTE": esc(shop.get("hours_note", "")),
        "ADDRESS": address_html, "ADDRESS_LINE": esc(shop["address"]), "MAP_URL": esc(map_url),
        "PLACE_EXTRA": place_extra, "PLACE_NOTE": place_note,
        "FOOTER_EXTRA": footer_extra, "CREDITS": credits_html, "BAR": "".join(bar),
    }
    for key, val in values.items():
        page = page.replace("{{" + key + "}}", val)
    if "{{" in page:
        left = page[page.index("{{"):page.index("{{") + 30]
        sys.exit(f"Template still has an unfilled placeholder: {left}")
    return page


# Typical job steps, used when a shop gives none. The preview says they are typical.
DEFAULT_STEPS = [
    {"title": "Call or email us", "text": "Tell us which room and roughly what you have in mind. Photos help."},
    {"title": "Site visit and quotation", "text": "We come by, measure up and give you a quotation."},
    {"title": "The work", "text": "Our team does the job and keeps you updated as it goes."},
    {"title": "Handover", "text": "We go through the finished work with you before we leave."},
]
DEFAULT_TIPS = ["Photos of the space as it is now", "Rough size, or your floor plan",
                "What you'd like changed", "When you'd like it done"]


def render_renovation(shop, preview):
    """Renovation layout: finished room, trust row, services, work by room, job steps, reviews, quote."""
    name = shop["name"]
    theme = {"deep": "#1f2a30", "accent": "#e6a92a", "paper": "#f2f0eb"}
    theme.update({k: v for k, v in shop.get("theme", {}).items() if k in theme})
    photos = shop.get("photos", [])
    map_q = shop.get("map_query") or f"{name} {shop['address']}"
    map_url = "https://www.google.com/maps/search/?api=1&query=" + quote(map_q)

    wa_url = call_url = mail_url = ""
    if shop.get("whatsapp"):
        msg = quote(shop.get("whatsapp_message", f"Hi {name}, I'd like a quote."))
        wa_url = f"https://wa.me/{digits(shop['whatsapp'])}?text={msg}"
    if shop.get("phone"):
        call_url = f"tel:+{digits(shop['phone'])}"
    if shop.get("email"):
        mail_url = "mailto:" + shop["email"] + "?subject=" + quote(shop.get("email_subject", "Quote request"))
    main_url = wa_url or call_url or mail_url
    main_icon = ICONS["wa"] if wa_url else (ICONS["call"] if call_url else "")
    main_label = shop.get("action_label") or ("Ask for a quote on WhatsApp" if wa_url else ("Call for a quote" if call_url else "Email for a quote"))
    main_btn = f'<a class="btn btn-main" href="{esc(main_url)}">{main_icon}{esc(main_label)}</a>' if main_url else ""

    gallery = shop.get("gallery", [])
    if not preview:
        gallery = [g for g in gallery if g.get("file")]
    buttons = main_btn + (f'<a class="btn btn-ghost" href="#work">See the work</a>' if gallery else "")
    top_cta = ""
    if call_url:
        top_cta = f'<a class="pill" href="{esc(call_url)}">{ICONS["call"]}{esc(shop["phone"])}</a>'
    elif main_url:
        top_cta = f'<a class="pill" href="{esc(main_url)}">{esc(main_label)}</a>'

    hero_img = ""
    if photos:
        pos = f' style="object-position:{esc(photos[0]["position"])}"' if photos[0].get("position") else ""
        hero_img = f'<img src="photos/{esc(photos[0]["file"])}" alt="{esc(photos[0].get("alt", ""))}" fetchpriority="high"{pos}>'

    # Trust row: rating first, then only facts the business or a public register shows.
    trust = []
    rating, count = shop.get("rating"), shop.get("review_count")
    source = shop.get("rating_source", "Google")
    if rating:
        trust.append(f'<li><b>{esc(rating)} <span class="stars" aria-hidden="true">{stars(rating)}</span></b>'
                     + (f"{esc(count)} reviews on {esc(source)}" if count else f"on {esc(source)}") + "</li>")
    for item in shop.get("trust", []):
        trust.append(f'<li><b>{esc(item["title"])}</b>{esc(item.get("text", ""))}</li>')

    nav = []
    services = shop.get("services", [])
    services_html = ""
    if services:
        lis = "".join(f'<li><h3>{esc(s["name"])}</h3><p>{esc(s.get("text", ""))}</p></li>' for s in services)
        intro = f'<p>{esc(shop["services_intro"])}</p>' if shop.get("services_intro") else "<p></p>"
        services_html = (f'<section class="services" id="services"><div class="wrap"><div class="head"><h2>{esc(shop.get("services_title", "What we do"))}</h2>{intro}</div>'
                         f'<ol class="svc" style="--n:{min(len(services), 4)}">{lis}</ol></div></section>')
        nav.append('<a href="#services">Services</a>')

    work_html = ""
    if not preview:
        gallery = [g for g in gallery if g.get("file")]
    if gallery:
        figs = []
        for g in gallery[:4]:
            note = f'<span>{esc(g["note"])}</span>' if g.get("note") else ""
            if g.get("file"):
                pos = f' style="object-position:{esc(g["position"])}"' if g.get("position") else ""
                figs.append(f'<figure><img src="photos/{esc(g["file"])}" alt="{esc(g.get("alt", g["caption"]))}" loading="lazy"{pos}>'
                            f'<figcaption><b>{esc(g["caption"])}</b>{note}</figcaption></figure>')
            elif preview:
                # No photo of the shop's own job yet: an empty, clearly labelled frame, never stock.
                figs.append(f'<figure class="ph"><div>{CAMERA}<b>{esc(g["caption"])}</b>'
                            f'<span>{esc(g.get("placeholder", "Your project photo here"))}</span></div></figure>')
        intro = f'<p>{esc(shop["work_intro"])}</p>' if shop.get("work_intro") else "<p></p>"
        pnote = f'<p class="pnote">{esc(shop["gallery_note"])}</p>' if preview and shop.get("gallery_note") else ""
        work_html = (f'<section class="work" id="work"><div class="wrap"><div class="head"><h2>{esc(shop.get("work_title", "Recent work"))}</h2>{intro}</div>'
                     f'<div class="gallery">{"".join(figs)}</div>{pnote}</div></section>')
        nav.append('<a href="#work">Our work</a>')

    steps = shop.get("steps") or DEFAULT_STEPS
    lis = "".join(f'<li><h3>{esc(s["title"])}</h3><p>{esc(s["text"])}</p></li>' for s in steps)
    sintro = f'<p>{esc(shop["steps_intro"])}</p>' if shop.get("steps_intro") else "<p></p>"
    snote = f'<p class="pnote">{esc(shop["steps_note"])}</p>' if preview and shop.get("steps_note") else ""
    steps_html = (f'<section class="steps" id="how"><div class="wrap"><div class="head"><h2>{esc(shop.get("steps_title", "How a job works"))}</h2>{sintro}</div>'
                  f'<ol style="--n:{min(len(steps), 4)}">{lis}</ol>{snote}</div></section>')
    nav.append('<a href="#how">How it works</a>')

    reviews = shop.get("reviews", [])
    reviews_html = ""
    if reviews or rating:
        score = ""
        if rating:
            score = (f'<div class="score"><div class="n">{esc(rating)}</div><div class="stars" aria-label="{esc(rating)} out of 5">{stars(rating)}</div>'
                     + (f'<p>{esc(count)} reviews on {esc(source)}</p>' if count else f'<p>on {esc(source)}</p>')
                     + f'<a href="{esc(map_url)}" target="_blank" rel="noopener">Read them on Google Maps</a></div>')
        quotes = ""
        if reviews:
            r0 = reviews[0]
            more = "".join(f'<div><p>“{esc(r["text"])}”</p><span>{esc(r["author"])}</span></div>' for r in reviews[1:3])
            quotes = (f'<div class="quotes"><blockquote>“{esc(r0["text"])}”</blockquote><cite>{esc(r0["author"])}, on {esc(r0.get("source", source))}</cite>'
                      + (f'<div class="more">{more}</div>' if more else "") + "</div>")
        reviews_html = f'<section class="reviews" id="reviews"><div class="wrap">{score}{quotes}</div></section>'
        nav.append('<a href="#reviews">Reviews</a>')
    nav.append('<a href="#contact">Contact</a>')

    tips = shop.get("quote_tips", DEFAULT_TIPS)
    tips_html = f'<ul class="send">{"".join(f"<li>{esc(t)}</li>" for t in tips)}</ul>' if tips else ""
    qbtns = []
    if wa_url:
        qbtns.append(f'<a class="btn btn-main" href="{esc(wa_url)}">{ICONS["wa"]}WhatsApp us</a>')
    if call_url:
        cls = "btn-line" if wa_url else "btn-main"
        qbtns.append(f'<a class="btn {cls}" href="{esc(call_url)}">{ICONS["call"]}Call {esc(shop["phone"])}</a>')
    if mail_url:
        cls = "btn-line" if (wa_url or call_url) else "btn-main"
        qbtns.append(f'<a class="btn {cls}" href="{esc(mail_url)}">Email us</a>')

    bar = []
    if wa_url:
        bar.append(f'<a href="{esc(wa_url)}">WhatsApp</a>')
    if call_url:
        bar.append(f'<a href="{esc(call_url)}">Call</a>')
    if mail_url and not (wa_url and call_url):
        bar.append(f'<a href="{esc(mail_url)}">Email</a>')
    bar.append(f'<a href="{esc(map_url)}" target="_blank" rel="noopener">Directions</a>')

    hours = shop["hours"]
    hour_rows = "".join(f'<tr data-day="{i}"><th>{DAY_NAMES[d]}</th><td>{esc(hours.get(d, "Closed"))}</td></tr>'
                        for i, d in enumerate(DAYS))
    hours_json = json.dumps({str(i): hours.get(d, "Closed") for i, d in enumerate(DAYS)}).replace("<", "\\u003c")
    place_extra = f'<a href="{esc(call_url)}">Call {esc(shop["phone"])}</a>' if call_url else ""
    address_html = "<br>".join(esc(part.strip()) for part in shop["address"].split(","))
    credits = shop.get("photo_credits", [])
    credits_html = f'<span>Photos: {esc(", ".join(credits))}</span>' if credits else ""
    footer_extra = f'<span>{esc(shop["footer_note"])}</span>' if shop.get("footer_note") else ""

    banner = robots = ""
    if preview:
        robots = '<meta name="robots" content="noindex, nofollow">'
        banner = f'<div class="preview">{esc(shop.get("banner_text") or f"Preview made for {name} by Heartland Web. Not live yet.")}</div>'

    page = RENO_TEMPLATE.read_text(encoding="utf-8")
    values = {
        "TITLE": esc(f"{name} | {shop['category']}" + (f" in {shop['area']}" if shop.get("area") else "")),
        "DESCRIPTION": esc(shop.get("description") or shop.get("tagline") or name),
        "ROBOTS": robots, "BANNER": banner,
        "DEEP": esc(theme["deep"]), "ACCENT": esc(theme["accent"]), "PAPER": esc(theme["paper"]),
        "NAME": esc(name), "NAV": "".join(nav), "TOP_CTA": top_cta,
        "KICKER": esc(shop.get("hero_kicker") or (shop["category"] + (f" in {shop['area']}" if shop.get("area") else ""))),
        "HEADLINE": esc(shop.get("headline") or name), "TAGLINE": esc(shop.get("tagline", "")),
        "BUTTONS": buttons, "HERO_IMG": hero_img, "HERO_CLASS": " flip" if shop.get("hero_flip") else "",
        "TRUST": "".join(trust), "TRUST_N": str(max(len(trust), 1)),
        "SERVICES": services_html, "WORK": work_html, "STEPS": steps_html, "REVIEWS": reviews_html,
        "QUOTE_TITLE": esc(shop.get("quote_title", "Ask for a quote")),
        "QUOTE_TEXT": esc(shop.get("quote_text", "Tell us about the job. These help us give you a price faster:")),
        "QUOTE_TIPS": tips_html, "QUOTE_BUTTONS": "".join(qbtns),
        "PLACE_TITLE": esc(shop.get("place_title", "Our office")),
        "HOUR_ROWS": hour_rows, "HOURS_JSON": hours_json, "HOURS_NOTE": esc(shop.get("hours_note", "")),
        "ADDRESS": address_html, "ADDRESS_LINE": esc(shop["address"]), "MAP_URL": esc(map_url),
        "PLACE_EXTRA": place_extra,
        "FOOTER_EXTRA": footer_extra, "CREDITS": credits_html, "BAR": "".join(bar),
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
