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
REPAIR_TEMPLATE = ROOT / "template" / "repair.html"
CURTAIN_TEMPLATE = ROOT / "template" / "curtains.html"
AIRCON_TEMPLATE = ROOT / "template" / "aircon.html"
PEST_TEMPLATE = ROOT / "template" / "pest.html"
CLEAN_TEMPLATE = ROOT / "template" / "cleaning.html"
MOVE_TEMPLATE = ROOT / "template" / "movers.html"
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
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 7 8.5-7"/></svg>',
}


CAMERA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8.5A1.5 1.5 0 0 1 4.5 7h2.3l1.5-2h7.4l1.5 2h2.3A1.5 1.5 0 0 1 21 8.5v9A1.5 1.5 0 0 1 19.5 19h-15A1.5 1.5 0 0 1 3 17.5Z"/><circle cx="12" cy="12.5" r="3.5"/></svg>'

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def render(shop, preview):
    if shop.get("design") == "v2":
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import v2
        return v2.render_v2(shop, preview, sys.modules[__name__])
    missing = [k for k in REQUIRED if not shop.get(k)]
    if missing:
        sys.exit(f"shop.json is missing: {', '.join(missing)}")
    # Renovation, interior and handyman shops get their own layout (template/renovation.html).
    if shop.get("trade") == "renovation" and shop.get("layout", "renovation") == "renovation":
        return render_renovation(shop, preview)
    # Plumbing, electrical and other call-out repair trades: phone-first layout (template/repair.html).
    # Aircon servicing: light layout with published prices as text (template/aircon.html).
    if shop.get("trade") == "aircon":
        return render_service(shop, preview, AIRCON_TEMPLATE)
    # Pest control: pick-your-pest, the shop's own process and credentials (template/pest.html).
    if shop.get("trade") == "pest":
        return render_service(shop, preview, PEST_TEMPLATE)
    # Home cleaning: pick the kind of clean, a serif headline and a warm palette (template/cleaning.html).
    if shop.get("trade") == "cleaning":
        return render_service(shop, preview, CLEAN_TEMPLATE)
    # Movers: pick the kind of move, a bold condensed headline (template/movers.html).
    if shop.get("trade") in ("movers", "moving"):
        return render_service(shop, preview, MOVE_TEMPLATE)
    if shop.get("trade") in ("plumbing", "electrical", "repair"):
        return render_repair(shop, preview)
    # Curtains, blinds and window furnishing: photo-led, free home measurement (template/curtains.html).
    if shop.get("trade") in ("curtains", "blinds"):
        return render_curtains(shop, preview)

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
            tags = "".join(f'<span class="hx-tag">{esc(tg)}</span>' for tg in i.get("tags", []))
            note = " · ".join(x for x in (i.get("note"), i.get("duration")) if x)
            label = (f'<span><span class="nm">{esc(i["name"])}{tags}</span><span class="nt">{esc(note)}</span></span>'
                     if note else f'<span class="nm">{esc(i["name"])}{tags}</span>')
            book = ""
            if shop.get("book_per_item") and wa_url:  # hair and beauty: one Book link per service
                bmsg = quote(f'Hi {shop.get("short_name") or name}, I\'d like to book a {i["name"].lower()}.')
                book = f'<a class="hx-book" href="https://wa.me/{digits(shop["whatsapp"])}?text={bmsg}">Book</a>'
            rows.append(f'<li>{label}<span class="dots"></span><span class="pr">{esc(i.get("price", ""))}</span>{book}</li>')
        words = items_title.split(" ", 1)
        title = f"The <em>{esc(items_title.lower())}</em>" if len(words) == 1 else f"{esc(words[0])} <em>{esc(words[1])}</em>"
        note = f'<p>{esc(shop["items_note"])}</p>' if shop.get("items_note") else "<p></p>"
        foot_note = f'<p>{esc(shop["items_foot"])}</p>' if shop.get("items_foot") else "<p></p>"
        order = f'<a class="btn btn-yolk" href="{esc(main_url)}">{esc(main_label)}</a>' if main_url else ""
        items_html = (f'<section class="board" id="menu"><div class="wrap"><div class="head"><h2>{title}</h2>{note}</div>'
                      f'<ul class="menu">{"".join(rows)}</ul><div class="foot">{foot_note}{order}</div></div></section>')
        nav.append(f'<a href="#menu">{esc(items_title)}</a>')
    nav += extras_nav(shop)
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
    return finish(page, shop)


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
    nav += extras_nav(shop)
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
    return finish(page, shop)


# ---------------------------------------------------------------------------
# Shared pieces for the newer layouts (repair, curtains)

LINE_ICONS = {
    # Repair problems and service groups. Simple line drawings, 24px grid.
    "drain": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5a4.5 4.5 0 1 0 4.5 4.5"/><path d="M12 10.5a1.5 1.5 0 1 0 1.5 1.5"/>',
    "drop": '<path d="M12 3.2s6.2 6.6 6.2 11.1a6.2 6.2 0 0 1-12.4 0C5.8 9.8 12 3.2 12 3.2Z"/><path d="M9.2 14.6a2.9 2.9 0 0 0 2.8 2.7"/>',
    "heater": '<rect x="6.5" y="2.5" width="11" height="16" rx="3"/><path d="M12 8.2c1.6 1.7 2.2 2.8 2.2 3.8a2.2 2.2 0 0 1-4.4 0c0-1 .6-2.1 2.2-3.8Z"/><path d="M9.5 18.5v3M14.5 18.5v3"/>',
    "tap": '<path d="M3.5 8.5h8a4 4 0 0 1 4 4v1.5"/><path d="M3.5 12.5h5a2.5 2.5 0 0 1 2.5 2.5"/><path d="M7.5 8.5V5.5"/><path d="M4.5 5.5h6"/><path d="M15.5 17.5v.6M15.5 20.6v.6"/>',
    "toilet": '<path d="M6.5 3h6v7.5h-6z"/><path d="M4 10.5h16c0 3.6-2.9 6.5-6.5 6.5H12l.8 4H7.6l.6-4.6A6.5 6.5 0 0 1 4 10.5Z"/>',
    "pipe": '<path d="M3 6.5h7a5 5 0 0 1 5 5V21"/><path d="M3 11.5h6a1 1 0 0 1 1 1V21"/><path d="M3 4.5v9M13 21h4"/>',
    "pump": '<circle cx="12" cy="12" r="5"/><path d="M12 9.5v5M9.5 12h5"/><path d="M2.5 12H7M17 12h4.5"/><path d="M12 2.5v2.5M12 19v2.5"/>',
    "bolt": '<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6l1-8Z"/>',
    # Curtain kinds and job steps.
    "curtain": '<path d="M3 3.5h18"/><path d="M5 3.5v17c1.6 0 3.2-1.3 3.6-6.2.3-4.4.3-8.2-.4-10.8"/><path d="M19 3.5v17c-1.6 0-3.2-1.3-3.6-6.2-.3-4.4-.3-8.2.4-10.8"/><path d="M8.2 20.5h7.6"/>',
    "blind": '<path d="M3.5 3.5h17"/><rect x="5" y="3.5" width="14" height="13" rx="1"/><path d="M5 7.5h14M5 11h14M5 14.5h14"/><path d="M15.5 16.5v3.5"/><circle cx="15.5" cy="21" r="1"/>',
    "motor": '<rect x="3.5" y="5" width="12" height="14" rx="2"/><path d="M7 9h5M7 12.5h5"/><path d="M18.5 8.5a5 5 0 0 1 0 7M20.8 6.2a8.2 8.2 0 0 1 0 11.6"/>',
    "measure": '<path d="M3 15.5 15.5 3l5.5 5.5L8.5 21Z"/><path d="M7 11.5l2 2M10 8.5l2 2M13 5.5l2 2M9.5 14l1.5 1.5M12.5 11l1.5 1.5"/>',
    "fabric": '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3Z"/><path d="M5 17a3 3 0 0 1 3-3h11"/><path d="M9 4v10"/>',
    "install": '<path d="M3.5 4h17"/><path d="M6 4v16c1.4 0 2.6-1.4 2.9-5.6.2-3.6.1-7.3-.4-10.4"/><path d="M14 13.5l2.5 2.5 4.5-4.5"/>',
    # Aircon problems and services.
    "snow": '<path d="M12 2.5v19M3.8 7.2l16.4 9.6M20.2 7.2 3.8 16.8"/><path d="M9.5 3.8 12 6l2.5-2.2M9.5 20.2 12 18l2.5 2.2"/>',
    "leak": '<rect x="3" y="4" width="18" height="7.5" rx="2"/><path d="M6.5 8.5h11"/><path d="M8.5 14.5v2M12 15v4.5M15.5 14.5v3"/>',
    "smell": '<path d="M7 20.5c-2.4-2.8 2.4-5.2 0-8.2s2.4-5.4 0-8.3"/><path d="M12 20.5c-2.4-2.8 2.4-5.2 0-8.2s2.4-5.4 0-8.3"/><path d="M17 20.5c-2.4-2.8 2.4-5.2 0-8.2s2.4-5.4 0-8.3"/>',
    "noise": '<path d="M3.5 9h3.5l5-4v14l-5-4H3.5Z"/><path d="M15.5 8.5c1.7 1.9 1.7 5.1 0 7M18.5 6c3.1 3.3 3.1 8.7 0 12"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/><path d="M8.7 14.6l2.3 2.3 4.3-4.3"/>',
    "unit": '<rect x="2.5" y="4.5" width="19" height="9" rx="2"/><path d="M5.5 10.5h13"/><path d="M6.5 17.5c1.2 1.3 2.3 1.3 3.5 0s2.3-1.3 3.5 0 2.3 1.3 3.5 0"/>',
    "gauge": '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 13.5l3.6-3.6M9 3h6M12 3v3"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9.5 2.5V6M14.5 2.5V6M9.5 18v3.5M14.5 18v3.5M2.5 9.5H6M2.5 14.5H6M18 9.5h3.5M18 14.5h3.5"/>',
    "sparkle": '<path d="M11 3.5l1.8 4.7 4.7 1.8-4.7 1.8L11 16.5l-1.8-4.7L4.5 10l4.7-1.8Z"/><path d="M18 14.5l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9Z"/>',
    "building": '<path d="M4 21V5.5L12 3v18M12 8.5l8 2.5v10M2.5 21h19M7 8h2M7 12h2M7 16h2M15 13.5h2M15 17h2"/>',
    # Pests and pest control steps.
    "termite": '<ellipse cx="12" cy="7.5" rx="2.2" ry="2"/><ellipse cx="12" cy="12" rx="2.6" ry="2.4"/><ellipse cx="12" cy="17.6" rx="3" ry="3.4"/><path d="M10.5 5.8 8 3M13.5 5.8 16 3M9.5 11.5H5.5l-1.5-2M14.5 11.5h4l1.5-2M9.4 13.6 6 15.5l-1 2.5M14.6 13.6l3.4 1.9 1 2.5"/>',
    "roach": '<ellipse cx="12" cy="14" rx="5" ry="7"/><path d="M12 7v14M10 7.5C9 5 7 3.5 4.5 3M14 7.5C15 5 17 3.5 19.5 3M7.2 11 3.5 9.5M16.8 11l3.7-1.5M7 15.5l-3.5 1M17 15.5l3.5 1M8 19.5 5.5 22M16 19.5l2.5 2.5"/>',
    "ant": '<circle cx="12" cy="5.5" r="2"/><ellipse cx="12" cy="10.5" rx="1.8" ry="2.2"/><ellipse cx="12" cy="17" rx="3.2" ry="4"/><path d="M10.6 4.2 8.5 2M13.4 4.2 15.5 2M10.3 10 6 8.5M13.7 10l4.3-1.5M10.3 11.5l-4 2.5M13.7 11.5l4 2.5M9.5 15.5l-3.5 3M14.5 15.5l3.5 3"/>',
    "rat": '<path d="M3 17c0-4.5 3.5-8 8.5-8 3 0 5.2 1.3 6.6 3.4L21 14l-2.2 1.2c-.6 1.1-1.8 1.8-3.3 1.8H3Z"/><circle cx="16.3" cy="9.3" r="2"/><path d="M3 17c-.5 2 .5 3.5 3 3.5h4"/>',
    "mosquito": '<ellipse cx="12" cy="13" rx="1.6" ry="5"/><circle cx="12" cy="6.5" r="1.6"/><path d="M12 4.9V1.8M10.5 11C7.5 8 4.5 7.5 3 8.5c1 2 4 3.5 7.5 3.5M13.5 11c3-3 6-3.5 7.5-2.5-1 2-4 3.5-7.5 3.5M10.8 15.5l-4 5M13.2 15.5l4 5M10.6 13.5 5 15.5M13.4 13.5l5.6 2"/>',
    "bedbug": '<ellipse cx="12" cy="13.5" rx="6.5" ry="6"/><path d="M9.5 7.8c.5-1.5 1.4-2.3 2.5-2.3s2 .8 2.5 2.3M5.5 13.5h13M7 17h10M5.8 11 3 9.5M18.2 11 21 9.5M5.6 15.5 2.8 17M18.4 15.5l2.8 1.5"/>',
    "bee": '<ellipse cx="12" cy="14" rx="4.5" ry="6"/><path d="M7.6 12h8.8M7.8 16h8.4M12 8C11 5.5 8 4 5.5 5c0 2.5 2.5 4 6.5 3ZM12 8c1-2.5 4-4 6.5-3 0 2.5-2.5 4-6.5 3ZM12 20v2"/>',
    "tick": '<circle cx="12" cy="13" r="5.5"/><circle cx="12" cy="6.2" r="1.6"/><path d="M7.2 10.5 3.5 8.5M16.8 10.5l3.7-2M6.5 13H2.8M17.5 13h3.7M7.2 15.5l-3.7 2M16.8 15.5l3.7 2M8.4 17.3l-2 3M15.6 17.3l2 3"/>',
    "snake": '<path d="M4 19.5c0-3 3-3.8 6-3.8h4c2.5 0 3.8-1.2 3.8-3s-1.3-3-3.8-3h-4C7.5 9.7 6.3 8.5 6.3 6.8S7.6 4 10 4h6.5"/><circle cx="18.5" cy="4" r="1.8"/><path d="M4 19.5C4 20.5 4.8 21 6 21h8"/>',
    "spray": '<path d="M8.5 9h6l1 2.5V21h-8v-9.5Z"/><path d="M9.5 9V6h4v3M13.5 6h3L18 4.5"/><path d="M19.5 7H21M19 9.5l1.3.8M19 4.5l1.3-.8"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.3 15.3 21 21"/>',
    "broom": '<path d="M19.5 3 12 10.5"/><path d="M11 9.5l3.5 3.5-1.2 1.2c-.8.8-1 2-.6 3L13.5 21c-4 0-8.2-2.4-10-6.2l2.3-.8c1-.3 1.8-1 2.3-1.9Z"/><path d="M6.5 15.5l2-1M9 18.5l2-2"/>',
    "sofa": '<path d="M5 11V8a2.5 2.5 0 0 1 2.5-2.5h9A2.5 2.5 0 0 1 19 8v3"/><path d="M3 12.5a2 2 0 0 1 4 0V15h10v-2.5a2 2 0 0 1 4 0V18H3Z"/><path d="M5 18v2M19 18v2"/>',
    "bed": '<path d="M3 19v-12M3 15h18v4M21 15v-3a3 3 0 0 0-3-3h-7v6"/><circle cx="7" cy="11.5" r="1.8"/>',
    "window": '<rect x="4" y="3.5" width="16" height="17" rx="1.5"/><path d="M12 3.5v17M4 12h16"/><path d="M7 6.5l2.5-1M14.5 9l3-1.5"/>',
    "box": '<path d="M3.5 7.5 12 3.5l8.5 4v9L12 20.5l-8.5-4Z"/><path d="M3.5 7.5 12 11.5l8.5-4M12 11.5v9"/><path d="M7.8 5.5l8.5 4"/>',
    "truck": '<path d="M2.5 6h11v10h-11Z"/><path d="M13.5 9.5h4l3 3.5v3h-7"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/>',
    "piano": '<rect x="3" y="6" width="18" height="12" rx="1.5"/><path d="M3 12h18M7.5 12v6M12 12v6M16.5 12v6"/><path d="M6 12V9.5M9.5 12V9.5M14.5 12V9.5M18 12V9.5"/>',
    "trash": '<path d="M4 6.5h16M9 6.5V4h6v2.5"/><path d="M6 6.5l1 14h10l1-14"/><path d="M10 10.5v6.5M14 10.5v6.5"/>',
    "key": '<circle cx="8" cy="14.5" r="4"/><path d="M11 11.5 20 2.5M16.5 6l2.5 2.5M14 8.5l2 2"/>',
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.5 3.2 8.2 7.5 9.5 4.3-1.3 7.5-5 7.5-9.5V6Z"/><path d="M8.8 12.2l2.2 2.2 4.4-4.4"/>',
    "home": '<path d="M3.5 11 12 4l8.5 7M5.5 9.5V20h13V9.5M10 20v-5.5h4V20"/>',
    "plan": '<rect x="5" y="3.5" width="14" height="17.5" rx="2"/><path d="M9 3.5V2.5h6v1M8.5 9.5h7M8.5 13h7M8.5 16.5h4"/>',
}


def line_icon(name, width="1.6"):
    path = LINE_ICONS.get(name, LINE_ICONS["drop"])
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>')


HOURS_SCRIPT = """<script>
{
  const hours=__HOURS__;
  const parts=new Intl.DateTimeFormat("en-GB",{timeZone:"Asia/Singapore",weekday:"short",hour:"2-digit",minute:"2-digit",hour12:false}).formatToParts(new Date());
  const get=t=>(parts.find(p=>p.type===t)||{}).value;
  const idx=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"].indexOf(get("weekday"));
  const now=parseInt(get("hour"),10)%24*60+parseInt(get("minute"),10);
  const row=document.querySelector('#hours tr[data-day="'+idx+'"]');
  if(row)row.className="today";
  const mins=s=>{const m=s.trim().match(/^(\\d{1,2})(?::(\\d{2}))?\\s*(am|pm)?$/i);if(!m)return null;let h=+m[1];const mi=+(m[2]||0),ap=(m[3]||"").toLowerCase();if(ap==="pm"&&h<12)h+=12;if(ap==="am"&&h===12)h=0;return h*60+mi};
  const today=hours[idx]||"Closed";let open=false,closes="",known=false;
  if(/24 hours/i.test(today)){open=true;known=true}
  today.split(",").forEach(r=>{const p=r.split(/[–-]/);if(p.length!==2)return;const a=mins(p[0]);let b=mins(p[1]);if(a===null||b===null)return;known=true;if(b<=a)b+=1440;if(now>=a&&now<b){open=true;closes=p[1].trim()}});
  const el=document.getElementById("status"),txt=document.getElementById("status-text");
  if(/closed/i.test(today))txt.textContent="Closed today";
  else if(!known)txt.textContent="Today: "+today;
  else if(open){el.classList.add("open");txt.textContent=closes?"Open now, until "+closes:"Open now, 24 hours"}
  else txt.textContent="Closed now · today "+today;
}
</script>"""


def contact_links(shop, wa_default):
    """WhatsApp, call and email links, only for methods the business lists publicly."""
    name = shop["name"]
    wa_url = call_url = mail_url = ""
    if shop.get("whatsapp"):
        msg = quote(shop.get("whatsapp_message", wa_default.format(name=name)))
        wa_url = f"https://wa.me/{digits(shop['whatsapp'])}?text={msg}"
    if shop.get("phone"):
        call_url = f"tel:+{digits(shop['phone'])}"
    if shop.get("email"):
        mail_url = "mailto:" + shop["email"] + "?subject=" + quote(shop.get("email_subject", f"Enquiry for {name}"))
    return wa_url, call_url, mail_url


def common_values(shop, preview, theme_default):
    """Values every newer layout fills the same way: theme, hours, address, footer, preview banner."""
    name = shop["name"]
    theme = dict(theme_default)
    theme.update({k: v for k, v in shop.get("theme", {}).items() if k in theme})
    map_q = shop.get("map_query") or f"{name} {shop['address']}"
    map_url = "https://www.google.com/maps/search/?api=1&query=" + quote(map_q)
    hours = shop["hours"]
    hour_rows = "".join(f'<tr data-day="{i}"><th>{DAY_NAMES[d]}</th><td>{esc(hours.get(d, "Closed"))}</td></tr>'
                        for i, d in enumerate(DAYS))
    hours_json = json.dumps({str(i): hours.get(d, "Closed") for i, d in enumerate(DAYS)}).replace("<", "\\u003c")
    credits = shop.get("photo_credits", [])
    banner = robots = ""
    if preview:
        robots = '<meta name="robots" content="noindex, nofollow">'
        banner = f'<div class="preview">{esc(shop.get("banner_text") or f"Preview made for {name} by Heartland Web. Not live yet.")}</div>'
    hours_note = shop.get("hours_note", "")
    if preview and shop.get("place_preview_note"):
        hours_note = (hours_note + " " if hours_note else "") + shop["place_preview_note"]
    return map_url, {
        "TITLE": esc(f"{name} | {shop['category']}" + (f" in {shop['area']}" if shop.get("area") else "")),
        "DESCRIPTION": esc(shop.get("description") or shop.get("tagline") or name),
        "ROBOTS": robots, "BANNER": banner,
        "DEEP": esc(theme["deep"]), "ACCENT": esc(theme["accent"]), "PAPER": esc(theme["paper"]),
        "NAME": esc(name),
        "KICKER": esc(shop.get("hero_kicker") or (shop["category"] + (f" in {shop['area']}" if shop.get("area") else ""))),
        "HEADLINE": esc(shop.get("headline") or name), "TAGLINE": esc(shop.get("tagline", "")),
        "HOUR_ROWS": hour_rows, "HOURS_NOTE": esc(hours_note),
        "HOURS_SCRIPT": HOURS_SCRIPT.replace("__HOURS__", hours_json),
        "ADDRESS": "<br>".join(esc(part.strip()) for part in shop["address"].split(",")),
        "ADDRESS_LINE": esc(shop["address"]), "MAP_URL": esc(map_url),
        "PLACE_TITLE": esc(shop.get("place_title", "Find us")),
        "FOOTER_EXTRA": f'<span>{esc(shop["footer_note"])}</span>' if shop.get("footer_note") else "",
        "CREDITS": f'<span>Photos: {esc(", ".join(credits))}</span>' if credits else "",
    }


# ---------------------------------------------------------------------------
# Optional sections every layout can show (added Dec 2026 from the round 2 references).
# Each one appears only when shop.json has it, and its words must come from the shop
# (see docs/claims.md in the private repo).
#   checklist: {"title", "intro", "groups": [{"title", "icon", "items": [...]}], "note"}
#       what a service includes, room by room, inside and outside, signs of a problem.
#   pay_box:   {"title", "intro", "included": [...], "extra": [...], "never": [...], "note"}
#       what the price covers, what may cost extra, what is never charged.
#   team:      {"title", "intro", "people": [{"name", "role", "note", "photo"}]}
#       photo only if it is the shop's own; otherwise initials are shown.
#   faq:       [{"q", "a"}] with "faq_title"
#   getting_here, last_order, payments: extra rows in the "Find us" block.

HX_CSS = """
.hx{padding:clamp(56px,8vw,96px) 0;border-top:1px solid var(--line,rgba(0,0,0,.1))}
.hx h3{margin:0;font-size:17px;line-height:1.3}
.hx-grid{display:grid;grid-template-columns:repeat(var(--n,3),minmax(0,1fr));gap:18px;margin:0;padding:0;list-style:none}
.hx-card{background:#fff;border:1px solid var(--line,rgba(0,0,0,.1));border-radius:14px;padding:22px 22px 20px}
.hx-card .ic{display:inline-flex;width:40px;height:40px;align-items:center;justify-content:center;border-radius:10px;margin-bottom:12px;
 background:color-mix(in srgb,var(--accent,var(--yolk,#f4b400)) 14%,#fff);color:var(--deep,var(--jade,#0d3a30))}
.hx-card .ic svg{width:22px;height:22px}
.hx-ticks{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:8px}
.hx-ticks li{display:grid;grid-template-columns:18px 1fr;gap:10px;align-items:start;font-size:15px;line-height:1.45;color:var(--ink,#1b1b1b)}
.hx-ticks svg{width:18px;height:18px;margin-top:2px;color:var(--deep,var(--jade,#0d3a30))}
.hx-grid.one{max-width:760px}
.hx-grid.one .hx-ticks{grid-template-columns:1fr 1fr;column-gap:28px}
.hx-pay .in svg{color:#1f8a4c}.hx-pay .maybe svg{color:#b7791f}.hx-pay .never svg{color:#9aa0a6}
.hx-note{margin:18px 0 0;font-size:14px;color:var(--muted,#5f6368)}
.hx-team .av{width:56px;height:56px;border-radius:50%;object-fit:cover;display:flex;align-items:center;justify-content:center;
 font-weight:700;font-size:18px;margin-bottom:12px;background:var(--deep,var(--jade,#0d3a30));color:#fff}
.hx-team .role{display:block;font-size:14px;color:var(--muted,#5f6368);margin-top:2px}
.hx-team p{margin:10px 0 0;font-size:15px;line-height:1.5}
.hx-faq .list{max-width:820px}
.hx-faq details{border-bottom:1px solid var(--line,rgba(0,0,0,.12));padding:18px 0}
.hx-faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;font-weight:650;font-size:17px;line-height:1.35}
.hx-faq summary::-webkit-details-marker{display:none}
.hx-faq summary::after{content:"+";font-size:22px;line-height:1;color:var(--accent,var(--yolk,#f4b400));flex:none}
.hx-faq details[open] summary::after{content:"\\2212"}
.hx-faq details p{margin:10px 0 0;font-size:15.5px;line-height:1.6;color:var(--muted,#4a4f55);max-width:68ch}
.hx-facts{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:8px;font-size:15px}
.hx-facts li{display:grid;grid-template-columns:110px 1fr;gap:12px}
.hx-facts span{color:var(--muted,#5f6368)}
.hx-dur{display:inline-block;margin-top:10px;font-size:13px;font-weight:600;padding:3px 10px;border-radius:999px;
 background:color-mix(in srgb,var(--accent,var(--yolk,#f4b400)) 14%,#fff);color:var(--deep,var(--jade,#0d3a30))}
.hx-tag{display:inline-block;margin-left:8px;vertical-align:2px;font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;
 padding:2px 7px;border-radius:5px;background:var(--accent,var(--yolk,#f4b400));color:var(--deep,var(--jade,#0d3a30))}
.hx-steps ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n,4),minmax(0,1fr));gap:24px 28px;counter-reset:s}
.hx-steps li{counter-increment:s;position:relative;padding-top:64px}
.hx-steps li::before{content:counter(s);position:absolute;top:0;left:0;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;
 background:var(--deep,#14213d);color:#fff;font-weight:700;font-size:18px}
.hx-steps li::after{content:"";position:absolute;top:23px;left:58px;right:-14px;height:2px;background:repeating-linear-gradient(90deg,var(--line,rgba(0,0,0,.15)) 0 6px,transparent 6px 12px)}
.hx-steps li:last-child::after{display:none}
.hx-steps .ic{display:none}
.hx-steps h3{font-size:19px;margin:0 0 8px}
.hx-steps li p{margin:0;color:var(--muted,#5f6368);font-size:15.5px;line-height:1.5}
@media (max-width:860px){.hx-steps ol{grid-template-columns:1fr}.hx-steps li::after{display:none}}
.hx-book{margin-left:14px;font-size:13px;font-weight:700;padding:6px 12px;border-radius:999px;text-decoration:none;
 background:var(--accent,var(--yolk,#f4b400));color:var(--deep,var(--jade,#0d3a30));white-space:nowrap}
@media (max-width:860px){.hx-grid{grid-template-columns:1fr}.hx-grid.one .hx-ticks{grid-template-columns:1fr}}
"""

HX_TICK = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" '
           'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
HX_DASH = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 12h10" fill="none" stroke="currentColor" '
           'stroke-width="2.2" stroke-linecap="round"/></svg>')


def _hx_head(title, intro):
    return f'<div class="head"><h2>{esc(title)}</h2>' + (f'<p>{esc(intro)}</p>' if intro else "<p></p>") + "</div>"


def _hx_ticks(items, mark=HX_TICK):
    return '<ul class="hx-ticks">' + "".join(f"<li>{mark}<span>{esc(i)}</span></li>" for i in items) + "</ul>"


def extras(shop):
    """HTML for the optional sections, the extra "Find us" rows and the shared CSS."""
    mid = []
    c = shop.get("checklist")
    if c and c.get("groups"):
        groups = c["groups"]
        cards = "".join(
            '<li class="hx-card">' + (f'<span class="ic">{line_icon(g["icon"], "1.7")}</span>' if g.get("icon") else "")
            + f'<h3>{esc(g["title"])}</h3>{_hx_ticks(g.get("items", []))}</li>' for g in groups)
        note = f'<p class="hx-note">{esc(c["note"])}</p>' if c.get("note") else ""
        mid.append(f'<section class="hx hx-check" id="included"><div class="wrap">{_hx_head(c.get("title", "What it includes"), c.get("intro"))}'
                   f'<ul class="hx-grid{" one" if len(groups) == 1 else ""}" style="--n:{min(len(groups), 4)}">{cards}</ul>{note}</div></section>')
    pb = shop.get("pay_box")
    if pb:
        cols = [("in", pb.get("included_title", "What the price covers"), pb.get("included", []), HX_TICK),
                ("maybe", pb.get("extra_title", "What may cost extra"), pb.get("extra", []), HX_DASH),
                ("never", pb.get("never_title", "What we never charge for"), pb.get("never", []), HX_DASH)]
        cols = [x for x in cols if x[2]]
        if cols:
            cards = "".join(f'<li class="hx-card {cls}"><h3>{esc(title)}</h3>{_hx_ticks(items, mark)}</li>' for cls, title, items, mark in cols)
            note = f'<p class="hx-note">{esc(pb["note"])}</p>' if pb.get("note") else ""
            mid.append(f'<section class="hx hx-pay" id="what-you-pay"><div class="wrap">{_hx_head(pb.get("title", "What you pay for"), pb.get("intro"))}'
                       f'<ul class="hx-grid" style="--n:{len(cols)}">{cards}</ul>{note}</div></section>')
    tm = shop.get("team")
    if tm and tm.get("people"):
        people = tm["people"]
        cards = []
        for person in people:
            initials = "".join(w[0] for w in person["name"].split()[:2]).upper()
            av = (f'<img class="av" src="{esc(person["photo"])}" alt="{esc(person["name"])}" width="56" height="56" loading="lazy">'
                  if person.get("photo") else f'<span class="av" aria-hidden="true">{esc(initials)}</span>')
            cards.append(f'<li class="hx-card">{av}<h3>{esc(person["name"])}</h3>'
                         + (f'<span class="role">{esc(person["role"])}</span>' if person.get("role") else "")
                         + (f'<p>{esc(person["note"])}</p>' if person.get("note") else "") + "</li>")
        mid.append(f'<section class="hx hx-team" id="team"><div class="wrap">{_hx_head(tm.get("title", "Meet the team"), tm.get("intro"))}'
                   f'<ul class="hx-grid" style="--n:{min(len(people), 4)}">{"".join(cards)}</ul></div></section>')
    end = ""
    if shop.get("faq"):
        qs = "".join(f'<details><summary>{esc(f["q"])}</summary><p>{esc(f["a"])}</p></details>' for f in shop["faq"])
        end = (f'<section class="hx hx-faq" id="faq"><div class="wrap">{_hx_head(shop.get("faq_title", "Common questions"), shop.get("faq_intro"))}'
               f'<div class="list">{qs}</div></div></section>')
    facts = []
    if shop.get("last_order"):
        facts.append(("Last order", shop["last_order"]))
    if shop.get("getting_here"):
        facts.append(("Getting here", shop["getting_here"]))
    if shop.get("payments"):
        facts.append(("We accept", ", ".join(shop["payments"])))
    facts_html = ('<ul class="hx-facts">' + "".join(f"<li><span>{esc(a)}</span><b>{esc(b)}</b></li>" for a, b in facts) + "</ul>") if facts else ""
    return {"EXTRAS_MID": "\n".join(mid), "EXTRAS_END": end, "PLACE_FACTS": facts_html}


def extras_nav(shop):
    """Nav links for the optional sections that need one."""
    links = []
    if shop.get("checklist", {}).get("groups"):
        label = shop["checklist"].get("nav", "What's included")
        links.append(f'<a href="#included">{esc(label)}</a>')
    if shop.get("faq"):
        links.append('<a href="#faq">FAQ</a>')
    return links


def finish(page, shop):
    """Fill the optional sections and add their CSS, then check nothing is left unfilled."""
    for key, val in extras(shop).items():
        page = page.replace("{{" + key + "}}", val)
    page = page.replace("</style>", HX_CSS + "</style>", 1)
    if "{{" in page:
        left = page[page.index("{{"):page.index("{{") + 30]
        sys.exit(f"Template still has an unfilled placeholder: {left}")
    return page


def fill(template_path, values, shop=None):
    page = template_path.read_text(encoding="utf-8")
    for key, val in values.items():
        page = page.replace("{{" + key + "}}", val)
    return finish(page, shop or {})


def review_parts(shop):
    rating, count = shop.get("rating"), shop.get("review_count")
    source = shop.get("rating_source", "Google")
    line = (f"{count} reviews on {source}" if count else f"on {source}") if rating else ""
    return rating, count, source, line


# ---------------------------------------------------------------------------
# Repair layout: plumbing, electrical and other call-out trades

def render_repair(shop, preview):
    """Phone first: call button and a 'what needs fixing?' picker up top, proof, what we fix,
    emergency band, promise, reviews, call and visit."""
    map_url, values = common_values(shop, preview, {"deep": "#0f2f27", "accent": "#c8f04a", "paper": "#f3f4f0"})
    wa_url, call_url, mail_url = contact_links(shop, "Hi {name}, I need a plumber.")
    # A call-out trade's hotline is the main way in; WhatsApp only if they list one.
    main_url = call_url or wa_url or mail_url
    phone = shop.get("phone_display") or shop.get("phone", "")
    main_label = shop.get("action_label") or (f"Call {phone}" if call_url else "WhatsApp us")
    main_icon = ICONS["call"] if call_url else ICONS["wa"]
    buttons = f'<a class="btn btn-main" href="{esc(main_url)}">{main_icon}{esc(main_label)}</a>' if main_url else ""
    if wa_url and call_url:
        buttons += f'<a class="btn btn-ghost" href="{esc(wa_url)}">{ICONS["wa"]}WhatsApp a photo</a>'
    elif shop.get("service_groups"):
        buttons += '<a class="btn btn-ghost" href="#services">See what we fix</a>'

    top_cta = f'<a class="pill" href="{esc(main_url)}">{main_icon}{esc(shop.get("top_label") or phone or "Contact")}</a>' if main_url else ""
    brand_sub = f'<span>{esc(shop["brand_sub"])}</span>' if shop.get("brand_sub") else ""
    brand = esc(shop.get("brand") or shop["name"])

    # "What needs fixing?" picker: each problem opens the main contact method.
    pick = ""
    problems = shop.get("problems", [])
    if problems and main_url:
        lis = "".join(
            f'<li><a href="{esc(main_url)}" aria-label="{esc(shop.get("problem_verb", "Call about"))}: {esc(p["name"])}">'
            f'<span class="ic">{line_icon(p.get("icon", "drop"), "1.8")}</span>{esc(p["name"])}</a></li>'
            for p in problems[:6])
        note = shop.get("pick_note") or (f"Tap one to call {phone}." if call_url else "Tap one to open WhatsApp.")
        pick = (f'<div class="pick"><h2>{esc(shop.get("pick_title", "What needs fixing?"))}</h2>'
                f'<ul>{lis}</ul><p>{esc(note)}</p></div>')

    rating, count, source, rline = review_parts(shop)
    proof = []
    if rating:
        proof.append(f'<li><b>{esc(rating)} <span class="stars" aria-hidden="true">{stars(rating)}</span></b>{esc(rline)}</li>')
    for item in shop.get("trust", []):
        proof.append(f'<li><b>{esc(item["title"])}</b>{esc(item.get("text", ""))}</li>')

    nav = []
    services_html = ""
    groups = shop.get("service_groups", [])
    if groups:
        cards = "".join(
            f'<div class="grp"><span class="ic">{line_icon(g.get("icon", "drop"), "1.8")}</span><h3>{esc(g["title"])}</h3>'
            f'<ul>{"".join(f"<li>{esc(i)}</li>" for i in g.get("items", []))}</ul></div>' for g in groups)
        intro = f'<p>{esc(shop["services_intro"])}</p>' if shop.get("services_intro") else "<p></p>"
        services_html = (f'<section class="fix" id="services"><div class="wrap"><div class="head"><h2>{esc(shop.get("services_title", "What we fix"))}</h2>{intro}</div>'
                         f'<div class="groups" style="--n:{min(len(groups), 3)}">{cards}</div></div></section>')
        nav.append('<a href="#services">What we fix</a>')

    urgent_html = ""
    if shop.get("urgent") and main_url:
        u = shop["urgent"]
        urgent_html = (f'<section class="urgent"><div class="wrap"><div><h2>{esc(u["title"])}</h2><p>{esc(u.get("text", ""))}</p></div>'
                       f'<a class="btn btn-dark" href="{esc(main_url)}">{main_icon}{esc(main_label)}</a></div></section>')

    promise_html = ""
    promise = shop.get("promise", [])
    if promise:
        lis = "".join(f'<li><h3>{esc(p["title"])}</h3>' + (f'<p>{esc(p["text"])}</p>' if p.get("text") else "") + "</li>" for p in promise)
        intro = f'<p>{esc(shop["promise_intro"])}</p>' if shop.get("promise_intro") else "<p></p>"
        pnote = f'<p class="pnote">{esc(shop["promise_note"])}</p>' if preview and shop.get("promise_note") else ""
        promise_html = (f'<section class="promise" id="promise"><div class="wrap"><div class="head"><h2>{esc(shop.get("promise_title", "What you can expect"))}</h2>{intro}</div>'
                        f'<ol style="--n:{min(len(promise), 4)}">{lis}</ol>{pnote}</div></section>')
        nav.append('<a href="#promise">Our promise</a>')

    reviews_html = ""
    reviews = shop.get("reviews", [])
    if rating or reviews:
        score = ""
        if rating:
            score = (f'<div class="score"><div class="n">{esc(rating)}</div><div class="stars" aria-label="{esc(rating)} out of 5">{stars(rating)}</div>'
                     f'<p>{esc(rline)}</p></div>')
        topics = shop.get("review_topics", [])
        chips = ""
        if topics:
            chips = '<ul class="chips">' + "".join(
                f'<li>{esc(t["name"])}<span>{esc(t["count"])} reviews</span></li>' if t.get("count") else f'<li>{esc(t["name"])}</li>'
                for t in topics) + "</ul>"
        head = f'<div class="top-row">{score}<div class="topics"><h2>{esc(shop.get("reviews_title", "What customers say"))}</h2>{chips}</div></div>'
        cards = ""
        if reviews:
            figs = "".join(f'<figure><div class="stars" aria-label="{esc(r.get("stars", 5))} out of 5">{stars(r.get("stars", 5))}</div>'
                           f'<blockquote>“{esc(r["text"])}”</blockquote><figcaption>{esc(r["author"])}, on {esc(r.get("source", source))}</figcaption></figure>'
                           for r in reviews[:3])
            cards = f'<div class="cards" style="--n:{min(len(reviews), 3)}">{figs}</div>'
        more = f'<p class="more"><a href="{esc(map_url)}" target="_blank" rel="noopener">Read all the reviews on Google Maps</a></p>' if rating else ""
        reviews_html = f'<section class="reviews" id="reviews"><div class="wrap">{head}{cards}{more}</div></section>'
        nav.append('<a href="#reviews">Reviews</a>')
    nav += extras_nav(shop)
    nav.append('<a href="#contact">Contact</a>')

    big = f'<a class="big" href="{esc(call_url)}">{esc(phone)}</a>' if call_url else ""
    lines = []
    for extra in shop.get("other_phones", []):
        lines.append(f'<li><span>{esc(extra["label"])}</span><a href="tel:+{digits(extra["number"])}">{esc(extra["number"])}</a></li>')
    if wa_url:
        lines.append(f'<li><span>WhatsApp</span><a href="{esc(wa_url)}">{esc(shop["whatsapp"])}</a></li>')
    if mail_url:
        lines.append(f'<li><span>Email</span><a href="{esc(mail_url)}">{esc(shop["email"])}</a></li>')

    bar = []
    if call_url:
        bar.append(f'<a href="{esc(call_url)}">{ICONS["call"]}Call now</a>')
    if wa_url:
        bar.append(f'<a href="{esc(wa_url)}">WhatsApp</a>')
    if mail_url and not (wa_url and call_url):
        bar.append(f'<a href="{esc(mail_url)}">Email</a>')
    bar.append(f'<a href="{esc(map_url)}" target="_blank" rel="noopener">Directions</a>')

    values.update({
        "NAV": "".join(nav), "TOP_CTA": top_cta, "BRAND": brand, "BRAND_SUB": brand_sub,
        "BUTTONS": buttons, "PICK": pick, "PROOF": "".join(proof), "PROOF_N": str(max(len(proof), 1)),
        "SERVICES": services_html, "URGENT": urgent_html, "PROMISE": promise_html, "REVIEWS": reviews_html,
        "CALL_KICKER": esc(shop.get("call_kicker", "Talk to a person")),
        "CALL_TITLE": esc(shop.get("call_title", "Call us")),
        "BIG": big, "CALL_TEXT": esc(shop.get("call_text", "")), "LINES": "".join(lines),
        "BAR": "".join(bar),
    })
    return fill(REPAIR_TEMPLATE, values, shop)


# ---------------------------------------------------------------------------
# Curtains layout: curtains, blinds and window furnishing

DEFAULT_CURTAIN_STEPS = [
    {"icon": "measure", "title": "Free home measurement", "text": "We come to your home, measure every window and give you a quotation."},
    {"icon": "fabric", "title": "Choose your fabrics", "text": "Pick colours, fabrics and styles, with samples to see in your own light."},
    {"icon": "install", "title": "Installation", "text": "We make your curtains and blinds to measure and put them up for you."},
]


def render_curtains(shop, preview):
    """Light and photo-led: own installed windows, free home measurement as the one offer,
    what we make, published offers, recent windows, three steps, reviews, showroom."""
    map_url, values = common_values(shop, preview, {"deep": "#38332d", "accent": "#9a7650", "paper": "#f6f2ec"})
    wa_url, call_url, mail_url = contact_links(shop, "Hi {name}, I'd like a quote for curtains or blinds.")
    main_url = wa_url or call_url or mail_url
    main_icon = ICONS["wa"] if wa_url else (ICONS["call"] if call_url else "")
    main_label = shop.get("action_label") or "Ask for a quote"
    photos = shop.get("photos", [])
    gallery = shop.get("gallery", [])

    buttons = f'<a class="btn btn-main" href="{esc(main_url)}">{main_icon}{esc(main_label)}</a>' if main_url else ""
    if gallery:
        buttons += '<a class="btn btn-line" href="#work">See our work</a>'
    elif shop.get("kinds"):
        buttons += '<a class="btn btn-line" href="#make">What we make</a>'
    top_cta = f'<a class="pill" href="{esc(main_url)}">{esc(shop.get("top_label", "Get a quote"))}</a>' if main_url else ""

    # Headline: words between *stars* are set in italics.
    headline = esc(shop.get("headline") or shop["name"])
    parts = headline.split("*")
    if len(parts) >= 3:
        headline = "".join(f"<em>{p}</em>" if i % 2 else p for i, p in enumerate(parts))

    facts = shop.get("facts", [])
    facts_html = ""
    if facts:
        facts_html = (f'<ul class="facts" style="--n:{min(len(facts), 3)}">'
                      + "".join(f'<li><b>{esc(f["title"])}</b><span>{esc(f.get("text", ""))}</span></li>' for f in facts[:3])
                      + "</ul>")

    def fig(p, lazy=True):
        pos = f' style="object-position:{esc(p["position"])}"' if p.get("position") else ""
        cap = f'<figcaption>{esc(p["caption"])}</figcaption>' if p.get("caption") else ""
        load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
        return f'<figure><img src="photos/{esc(p["file"])}" alt="{esc(p.get("alt", ""))}"{load}{pos}>{cap}</figure>'

    mosaic = ""
    if photos:
        # Four photos make an even 2x2 grid, so small photos are never shown wide.
        even = len(photos) >= 4
        shown = photos[:4] if even else photos[:3]
        mosaic = f'<div class="mosaic{" even" if even else ""}">' + "".join(fig(p, lazy=i > 0) for i, p in enumerate(shown)) + "</div>"

    nav = []
    make_html = ""
    kinds = shop.get("kinds", [])
    if kinds:
        cols = []
        for k in kinds:
            if k.get("photo"):
                top = f'<figure class="pic"><img src="photos/{esc(k["photo"])}" alt="{esc(k.get("alt", k["title"]))}" loading="lazy"></figure>'
            else:
                top = f'<span class="ic">{line_icon(k.get("icon", "curtain"), "1.3")}</span>'
            items = "".join(
                f'<li>{esc(i["name"])}<span>{esc(i.get("note", ""))}</span></li>' if isinstance(i, dict) else f"<li>{esc(i)}</li>"
                for i in k.get("items", []))
            text = f'<p>{esc(k["text"])}</p>' if k.get("text") else ""
            cols.append(f'<div class="kind">{top}<h3>{esc(k["title"])}</h3>{text}<ul>{items}</ul></div>')
        intro = f'<p>{esc(shop["make_intro"])}</p>' if shop.get("make_intro") else "<p></p>"
        make_html = (f'<section class="make" id="make"><div class="wrap"><div class="head"><div><p class="eyebrow">{esc(shop.get("make_kicker", "Our range"))}</p>'
                     f'<h2>{esc(shop.get("make_title", "What we make"))}</h2></div>{intro}</div>'
                     f'<div class="kinds" style="--n:{min(len(kinds), 3)}">{"".join(cols)}</div></div></section>')
        nav.append('<a href="#make">What we make</a>')

    offers_html = ""
    offers = shop.get("offers", [])
    if offers:
        cells = "".join(
            '<div><div class="price">' + (f'<small>{esc(o["prefix"])}</small>' if o.get("prefix") else "") + f'{esc(o["price"])}</div>'
            f'<p>{esc(o["text"])}</p></div>' for o in offers[:3])
        pnote = f'<p class="pnote">{esc(shop["offers_note"])}</p>' if preview and shop.get("offers_note") else ""
        offers_html = (f'<section class="offers" style="padding-bottom:clamp(72px,9vw,128px)"><div class="wrap">'
                       f'<div class="box" style="--n:{min(len(offers), 3)}">{cells}</div>{pnote}</div></section>')

    work_html = ""
    if gallery:
        pics = "".join(fig(g) for g in gallery[:3])
        intro = f'<p>{esc(shop["work_intro"])}</p>' if shop.get("work_intro") else ""
        work_html = (f'<section class="work" id="work"><div class="wrap"><div class="row"><div><p class="eyebrow">{esc(shop.get("work_kicker", "Recent work"))}</p>'
                     f'<h2>{esc(shop.get("work_title", "Windows we have dressed"))}</h2>{intro}</div>'
                     f'<div class="pics" style="--n:{min(len(gallery), 3)}">{pics}</div></div></div></section>')
        nav.append('<a href="#work">Our work</a>')

    steps = shop.get("steps") or DEFAULT_CURTAIN_STEPS
    lis = "".join(f'<li><span class="ic" style="display:block">{line_icon(s.get("icon", "measure"), "1.3")}</span><h3>{esc(s["title"])}</h3><p>{esc(s["text"])}</p></li>'
                  for s in steps)
    sintro = f'<p>{esc(shop["steps_intro"])}</p>' if shop.get("steps_intro") else "<p></p>"
    snote = f'<p class="pnote">{esc(shop["steps_note"])}</p>' if preview and shop.get("steps_note") else ""
    how_html = (f'<section class="how" id="how"><div class="wrap"><div class="head"><div><p class="eyebrow">{esc(shop.get("steps_kicker", "How it works"))}</p>'
                f'<h2>{esc(shop.get("steps_title", "What to expect"))}</h2></div>{sintro}</div>'
                f'<ol style="--n:{min(len(steps), 3)}">{lis}</ol>{snote}</div></section>')
    nav.append('<a href="#how">How it works</a>')

    rating, count, source, rline = review_parts(shop)
    reviews = shop.get("reviews", [])
    reviews_html = ""
    if rating or reviews:
        score = ""
        if rating:
            score = (f'<div class="score"><div class="n">{esc(rating)}</div><div class="stars" aria-label="{esc(rating)} out of 5">{stars(rating)}</div>'
                     f'<p>{esc(rline)}</p><a href="{esc(map_url)}" target="_blank" rel="noopener">Read them on Google Maps</a></div>')
        quotes = ""
        if reviews:
            r0 = reviews[0]
            more = "".join(f'<div><p>“{esc(r["text"])}”</p><span>{esc(r["author"])}</span></div>' for r in reviews[1:3])
            quotes = (f'<div class="quotes"><blockquote>“{esc(r0["text"])}”</blockquote><cite>{esc(r0["author"])}, on {esc(r0.get("source", source))}</cite>'
                      + (f'<div class="more">{more}</div>' if more else "") + "</div>")
        reviews_html = f'<section class="reviews" id="reviews"><div class="wrap">{score}{quotes}</div></section>'
        nav.append('<a href="#reviews">Reviews</a>')
    nav += extras_nav(shop)
    nav.append('<a href="#visit">Visit</a>')

    tips = shop.get("book_tips", [])
    tips_html = f'<ul class="send">{"".join(f"<li>{esc(t)}</li>" for t in tips)}</ul>' if tips else ""
    bbtns = []
    if wa_url:
        bbtns.append(f'<a class="btn btn-main" href="{esc(wa_url)}">{ICONS["wa"]}{esc(main_label)}</a>')
    if call_url:
        cls = "btn-line" if wa_url else "btn-main"
        bbtns.append(f'<a class="btn {cls}" href="{esc(call_url)}">{ICONS["call"]}Call {esc(shop["phone"])}</a>')
    if mail_url:
        cls = "btn-line" if (wa_url or call_url) else "btn-main"
        bbtns.append(f'<a class="btn {cls}" href="{esc(mail_url)}">Email us</a>')

    bar = []
    if wa_url:
        bar.append(f'<a href="{esc(wa_url)}">{ICONS["wa"]}WhatsApp</a>')
    if call_url:
        bar.append(f'<a href="{esc(call_url)}">Call</a>')
    if mail_url and not (wa_url and call_url):
        bar.append(f'<a href="{esc(mail_url)}">Email</a>')
    bar.append(f'<a href="{esc(map_url)}" target="_blank" rel="noopener">Directions</a>')

    values.update({
        "WORDMARK": esc(shop.get("wordmark") or shop["name"]),
        "NAV": "".join(nav), "TOP_CTA": top_cta, "HEADLINE": headline,
        "BUTTONS": buttons, "FACTS": facts_html, "MOSAIC": mosaic,
        "MAKE": make_html, "OFFERS": offers_html, "WORK": work_html, "HOW": how_html, "REVIEWS": reviews_html,
        "BOOK_KICKER": esc(shop.get("book_kicker", "Get in touch")),
        "BOOK_TITLE": esc(shop.get("book_title", "Ask for a quote")),
        "BOOK_TEXT": esc(shop.get("book_text", "Send us a message with your area and a good time. These help us prepare:")),
        "BOOK_TIPS": tips_html, "BOOK_BUTTONS": "".join(bbtns),
        "PLACE_EXTRA": f'<a href="{esc(call_url)}">Call {esc(shop["phone"])}</a>' if call_url else "",
        "BAR": "".join(bar),
    })
    return fill(CURTAIN_TEMPLATE, values, shop)


# ---------------------------------------------------------------------------
# Service layouts: aircon (template/aircon.html) and pest control (template/pest.html).
# Both put a picker in the first screen that opens a chat with the problem already typed,
# then show only what the shop itself publishes: prices, its own steps, its own credentials.

def render_service(shop, preview, template):
    is_aircon = template != PEST_TEMPLATE  # cleaning and movers share the aircon page order and picker band
    theme = {AIRCON_TEMPLATE: {"deep": "#0b2545", "accent": "#2a7de1", "paper": "#f2f6fa"},
             PEST_TEMPLATE: {"deep": "#123a2e", "accent": "#f2b544", "paper": "#f5f3ee"},
             CLEAN_TEMPLATE: {"deep": "#1e3a3a", "accent": "#d9654b", "paper": "#f7f2ec"},
             MOVE_TEMPLATE: {"deep": "#14213d", "accent": "#f26b1d", "paper": "#f3f4f6"}}[template]
    map_url, values = common_values(shop, preview, theme)
    name = shop["name"]
    wa_url, call_url, mail_url = contact_links(shop, "Hi {name}, I'd like a quote.")
    phone = shop.get("phone_display") or shop.get("phone", "")
    wa_show = shop.get("whatsapp_display") or shop.get("whatsapp", "")
    prefer_wa = shop.get("main", "whatsapp" if is_aircon else "call") == "whatsapp"
    first, second = ((wa_url, call_url) if prefer_wa else (call_url, wa_url))
    first = first or second or mail_url
    if first == wa_url:
        main_label, main_icon, main_short = f"WhatsApp {wa_show}", ICONS["wa"], "WhatsApp"
    elif first == call_url:
        main_label, main_icon, main_short = f"Call {phone}", ICONS["call"], "Call now"
    else:
        main_label, main_icon, main_short = "Email us", ICONS["call"], "Email"
    buttons = f'<a class="btn btn-main" href="{esc(first)}">{main_icon}{esc(shop.get("action_label") or main_label)}</a>' if first else ""
    if first == wa_url and call_url:
        buttons += f'<a class="btn btn-ghost" href="{esc(call_url)}">{ICONS["call"]}Call {esc(phone)}</a>'
    elif first == call_url and wa_url:
        buttons += f'<a class="btn btn-ghost" href="{esc(wa_url)}">{ICONS["wa"]}WhatsApp us</a>'
    elif first == call_url and mail_url:  # no WhatsApp: email is the second way in
        buttons += f'<a class="btn btn-ghost" href="{esc(mail_url)}">{ICONS["mail"]}Email us</a>'
    top_cta = (f'<a class="pill" href="{esc(first)}">{main_icon}{esc(shop.get("top_label") or (wa_show if first == wa_url else phone))}</a>'
               if first else "")

    def chat_link(msg):
        hi = shop.get("short_name") or name
        if wa_url and msg:
            return f"https://wa.me/{digits(shop['whatsapp'])}?text={quote(f'Hi {hi}, {msg}')}"
        if not wa_url and mail_url and msg:  # no WhatsApp: the tile opens an email with the problem written
            subject = quote(shop.get("email_subject", "Enquiry"))
            return f"mailto:{shop['email']}?subject={subject}&body={quote(f'Hi {hi}, {msg}')}"
        return wa_url or call_url or mail_url

    # Optional second action in the hero, e.g. "Book a site survey", opening a chat with that message typed.
    if shop.get("second_action") and first:
        sa = shop["second_action"]
        buttons += f'<a class="btn btn-ghost" href="{esc(chat_link(sa.get("message", "")))}">{esc(sa["label"])}</a>'

    # Picker: each tile opens WhatsApp with the problem already typed, or the main contact.
    pick = ""
    items = shop.get("problems", [])
    if items and first:
        lis = "".join(
            f'<li><a href="{esc(chat_link(p.get("message", "")))}"><span class="ic">{line_icon(p.get("icon", "drop"), "1.7")}</span>'
            f'<span>{esc(p["name"])}</span></a></li>' for p in items[:9])
        note = shop.get("pick_note") or ("Tap one to send us a WhatsApp message." if wa_url
                                         else "Tap one and an email opens with your message ready to send." if mail_url
                                         else f"Tap one to call {phone}.")
        few = " few" if (not is_aircon and len(items[:9]) <= 6) else ""
        pick = (f'<div class="pick{few}" id="pick"><h2>{esc(shop.get("pick_title", "What do you need?"))}</h2>'
                f'<ul style="--n:{len(items[:9])}">{lis}</ul><p>{esc(note)}</p></div>')

    rating, count, source, rline = review_parts(shop)
    proof = []
    if rating:
        proof.append(f'<li><b>{esc(rating)} <span class="stars" aria-hidden="true">{stars(rating)}</span></b>{esc(rline)}</li>')
    for item in shop.get("trust", []):
        proof.append(f'<li><b>{esc(item["title"])}</b>{esc(item.get("text", ""))}</li>')

    nav = []

    def table(t, cls="ptable"):
        head = ""
        if t.get("columns"):
            head = "<thead><tr>" + "".join(f"<th>{esc(col)}</th>" for col in t["columns"]) + "</tr></thead>"
        rows = "".join("<tr>" + "".join(f"<td>{esc(cell)}</td>" if i else f"<th>{esc(cell)}</th>" for i, cell in enumerate(r)) + "</tr>"
                       for r in t["rows"])
        return f'<table class="{cls}">{head}<tbody>{rows}</tbody></table>'

    # Price card for the first screen, and the full price list.
    price_card = prices_html = ""
    tables = shop.get("price_tables", [])
    if tables:
        feat = next((t for t in tables if t.get("featured")), tables[0])
        price_card = (f'<div class="pcard"><p class="pk">{esc(shop.get("price_card_kicker", "Our published prices"))}</p>'
                      f'<h2>{esc(feat["title"])}</h2>{table(feat)}'
                      + (f'<p class="pn">{esc(feat["note"])}</p>' if feat.get("note") else "")
                      + '<a class="plink" href="#prices">See every price</a></div>')
        cards = "".join(
            f'<div class="pt{" wide" if t.get("wide") else ""}"><h3>{esc(t["title"])}</h3>'
            + (f'<p>{esc(t["text"])}</p>' if t.get("text") else "") + table(t)
            + (f'<p class="pn">{esc(t["note"])}</p>' if t.get("note") else "") + "</div>"
            for t in tables)
        intro = f'<p>{esc(shop["prices_intro"])}</p>' if shop.get("prices_intro") else "<p></p>"
        pnote = f'<p class="pnote">{esc(shop["prices_note"])}</p>' if shop.get("prices_note") else ""
        prices_html = (f'<section class="prices" id="prices"><div class="wrap"><div class="head"><h2>{esc(shop.get("prices_title", "Prices"))}</h2>{intro}</div>'
                       f'<div class="ptables">{cards}</div>{pnote}</div></section>')
        nav.append('<a href="#prices">Prices</a>')
    elif shop.get("quote_card"):
        # No published prices: a card that lists what to ask a quote for.
        qc = shop["quote_card"]
        tick = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        items = "".join(f"<li>{tick}<span>{esc(i)}</span></li>" for i in qc.get("items", []))
        qbtn = f'<a class="btn btn-main" href="{esc(first)}">{main_icon}{esc(qc.get("button", main_label))}</a>' if first else ""
        price_card = (f'<div class="pcard qcard"><p class="pk">{esc(qc.get("kicker", "Ask us for a quote"))}</p>'
                      f'<h2>{esc(qc.get("title", "What we can quote for"))}</h2><ul class="qlist">{items}</ul>'
                      + (f'<p class="pn">{esc(qc["note"])}</p>' if qc.get("note") else "") + qbtn + "</div>")

    services_html = ""
    cards = shop.get("service_cards", [])
    if cards:
        lis = "".join(f'<li><span class="ic">{line_icon(c.get("icon", "drop"), "1.7")}</span><h3>{esc(c["title"])}</h3>'
                      + (f'<p>{esc(c["text"])}</p>' if c.get("text") else "")
                      + (f'<span class="hx-dur">{esc(c["duration"])}</span>' if c.get("duration") else "") + "</li>" for c in cards)
        intro = f'<p>{esc(shop["services_intro"])}</p>' if shop.get("services_intro") else "<p></p>"
        brands = ""
        if shop.get("brands"):
            brands = (f'<p class="brands"><span>{esc(shop.get("brands_title", "Brands we work on"))}</span>'
                      + "".join(f"<b>{esc(b)}</b>" for b in shop["brands"]) + "</p>")
        services_html = (f'<section class="svc" id="services"><div class="wrap"><div class="head"><h2>{esc(shop.get("services_title", "What we do"))}</h2>{intro}</div>'
                         f'<ul class="cards3" style="--n:{min(len(cards), 3)}">{lis}</ul>{brands}</div></section>')
        nav.append('<a href="#services">Services</a>')

    steps_html = ""
    steps = shop.get("steps", [])
    if steps:
        lis = "".join(f'<li><span class="ic">{line_icon(st.get("icon", "drop"), "1.7")}</span><h3>{esc(st["title"])}</h3>'
                      + (f'<p>{esc(st["text"])}</p>' if st.get("text") else "") + "</li>" for st in steps)
        intro = f'<p>{esc(shop["steps_intro"])}</p>' if shop.get("steps_intro") else "<p></p>"
        cls = "steps" if template == PEST_TEMPLATE else "steps hx hx-steps"  # the pest page styles its own steps
        steps_html = (f'<section class="{cls}" id="how"><div class="wrap"><div class="head"><h2>{esc(shop.get("steps_title", "How it works"))}</h2>{intro}</div>'
                      f'<ol style="--n:{min(len(steps), 5)}">{lis}</ol></div></section>')
        nav.append('<a href="#how">How it works</a>')

    creds_html = ""
    if shop.get("credentials"):
        lis = "".join(f'<li><span class="ic">{line_icon(c.get("icon", "shield"), "1.7")}</span><b>{esc(c["title"])}</b>{esc(c.get("text", ""))}</li>'
                      for c in shop["credentials"])
        creds_html = f'<section class="creds"><div class="wrap"><ul style="--n:{min(len(shop["credentials"]), 4)}">{lis}</ul></div></section>'

    about_html = ""
    if shop.get("about"):
        a = shop["about"]
        fig = ""
        if a.get("photo"):
            cap = f'<figcaption>{esc(a["caption"])}</figcaption>' if a.get("caption") else ""
            fig = (f'<figure><img src="{esc(a["photo"])}" alt="{esc(a.get("alt", ""))}" width="{esc(a.get("width", 320))}" '
                   f'height="{esc(a.get("height", 175))}" loading="lazy">{cap}</figure>')
        paras = "".join(f"<p>{esc(t)}</p>" for t in a.get("text", []))
        about_html = (f'<section class="about" id="about"><div class="wrap"><div class="atext"><h2>{esc(a.get("title", "About us"))}</h2>{paras}</div>{fig}</div></section>')
        nav.append('<a href="#about">About</a>')

    reviews_html = ""
    reviews = shop.get("reviews", [])
    if rating or reviews:
        score = ""
        if rating:
            score = (f'<div class="score"><div class="n">{esc(rating)}</div><div class="stars" aria-label="{esc(rating)} out of 5">{stars(rating)}</div>'
                     f'<p>{esc(rline)}</p></div>')
        chips = ""
        if shop.get("review_topics"):
            chips = '<ul class="chips">' + "".join(
                f'<li>{esc(t["name"])}<span>{esc(t["count"])}</span></li>' if t.get("count") else f'<li>{esc(t["name"])}</li>'
                for t in shop["review_topics"]) + "</ul>"
        topics_label = f'<p class="tl">{esc(shop.get("topics_label", "What reviews mention most"))}</p>' if chips else ""
        head = f'<div class="top-row">{score}<div class="topics"><h2>{esc(shop.get("reviews_title", "What customers say"))}</h2>{topics_label}{chips}</div></div>'
        figs = "".join(f'<figure><div class="stars" aria-label="{esc(r.get("stars", 5))} out of 5">{stars(r.get("stars", 5))}</div>'
                       f'<blockquote>“{esc(r["text"])}”</blockquote><figcaption>{esc(r["author"])}, on {esc(r.get("source", source))}</figcaption></figure>'
                       for r in reviews[:3])
        cards = f'<div class="quotes" style="--n:{min(len(reviews), 3)}">{figs}</div>' if reviews else ""
        more = f'<p class="more"><a href="{esc(map_url)}" target="_blank" rel="noopener">Read all the reviews on Google Maps</a></p>' if rating else ""
        reviews_html = f'<section class="reviews" id="reviews"><div class="wrap">{head}{cards}{more}</div></section>'
        nav.append('<a href="#reviews">Reviews</a>')
    nav += extras_nav(shop)
    nav.append('<a href="#contact">Contact</a>')
    # Nav follows the page order; the pest page shows its steps before its services
    order = (["#prices", "#services", "#how", "#included", "#about", "#reviews", "#faq", "#contact"] if is_aircon
             else ["#how", "#prices", "#services", "#included", "#about", "#reviews", "#faq", "#contact"])
    nav.sort(key=lambda a: next((i for i, k in enumerate(order) if f'"{k}"' in a), len(order)))

    lines = []
    if call_url:
        lines.append(f'<li><span>Phone</span><a href="{esc(call_url)}">{esc(phone)}</a></li>')
    for extra in shop.get("other_phones", []):
        lines.append(f'<li><span>{esc(extra["label"])}</span><a href="tel:+{digits(extra["number"])}">{esc(extra["number"])}</a></li>')
    if wa_url:
        lines.append(f'<li><span>WhatsApp</span><a href="{esc(wa_url)}">{esc(wa_show)}</a></li>')
    if mail_url:
        lines.append(f'<li><span>Email</span><a href="{esc(mail_url)}">{esc(shop["email"])}</a></li>')
    big = f'<a class="btn btn-main big" href="{esc(first)}">{main_icon}{esc(main_label)}</a>' if first else ""

    bar = [f'<a href="{esc(first)}">{main_icon}{esc(main_short)}</a>'] if first else []
    if first != call_url and call_url:
        bar.append(f'<a href="{esc(call_url)}">Call</a>')
    if first != wa_url and wa_url:
        bar.append(f'<a href="{esc(wa_url)}">WhatsApp</a>')
    bar.append(f'<a href="{esc(map_url)}" target="_blank" rel="noopener">Directions</a>')

    values.update({
        "NAV": "".join(nav), "TOP_CTA": top_cta, "BRAND": esc(shop.get("brand") or name),
        "BRAND_SUB": f'<span>{esc(shop["brand_sub"])}</span>' if shop.get("brand_sub") else "",
        "BUTTONS": buttons, "PICK": pick, "PRICE_CARD": price_card,
        "PROOF": "".join(proof), "PROOF_N": str(max(len(proof), 1)),
        "PRICES": prices_html, "SERVICES": services_html, "STEPS": steps_html, "CREDS": creds_html,
        "ABOUT": about_html, "REVIEWS": reviews_html,
        "CALL_KICKER": esc(shop.get("call_kicker", "Talk to us")), "CALL_TITLE": esc(shop.get("call_title", "Get in touch")),
        "CALL_TEXT": esc(shop.get("call_text", "")), "BIG": big, "LINES": "".join(lines), "BAR": "".join(bar),
    })
    return fill(template, values, shop)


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
