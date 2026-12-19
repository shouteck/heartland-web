"""Bold layouts ("design": "v2" in shop.json), one distinct look per trade.

Dec 2026, after maram's feedback that the first layouts were too plain for these shop
owners: more colour, more photos, more personality. Ideas taken from well-designed sites
in any field (Headspace's saturated colour with a photo in a circle and floating chips;
neo-brutalist sites with thick outlines and offset shadows; poster and editorial layouts).

Photos: the shop's own photos come first. A shop with none can use free stock photos
("photos" entries with a "url"), which are never captioned as the shop's own work, and
the footer says they are stock photos. Every claim still follows docs/claims.md.

Each trade has its own hero, its own section order and its own styling:
  aircon    "Frost":    full-bleed photo under an icy gradient, a big temperature sticker,
                        a scrolling ticker of services, frosted cards
  pest      "Hazard":   deep green and warning yellow, photo in a slanted frame, chevron
                        tape, pest picker as rotated stickers
  cleaning  "Bubble":   mint and pink, photo in a circle with floating chips, round tiles
  movers    "Route":    bold orange, condensed type, tilted polaroids with tape, steps on a
                        dashed road line
  plumbing  "Hotline":  navy and electric cyan, the phone number as the headline, a
                        diagonal photo, chunky outlined buttons with offset shadows
  hair      "Studio":   black and cream editorial, photo mosaic hero, a marquee of
                        services, a price board with Book pills
  food      "Poster":   chilli red and egg yellow, the dish on a round plate, sticker tags,
                        the menu as a ticket
"""
from urllib.parse import quote
import json

FONTS = {
    "frost": "family=Outfit:wght@400..800",
    "hazard": "family=Space+Grotesk:wght@400..700&family=Archivo+Black",
    "bubble": "family=Fredoka:wght@400..700&family=Nunito:wght@400..800",
    "route": "family=Figtree:wght@400..800&family=Archivo:wdth,wght@62..125,700..900",
    "hotline": "family=Sora:wght@400..800",
    "chill": "family=Inter+Tight:wght@400..800&family=Inter:wght@400..700",
    "copper": "family=Schibsted+Grotesk:ital,wght@0,400..900;1,700..900",
    "studio": "family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400..700",
    "poster": "family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Caveat:wght@600..700",
    "garage": "family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700",
    "groom": "family=Fraunces:opsz,wght@9..144,500..800&family=DM+Sans:opsz,wght@9..40,400..700",
    "atelier": "family=Inter+Tight:wght@400..700&family=Instrument+Serif:ital@0;1",
    "cobbler": "family=DM+Serif+Display:ital@0;1&family=Manrope:wght@400..800",
    "framer": "family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..600&family=Figtree:wght@400..700",
    "upholster": "family=Young+Serif&family=Outfit:wght@400..700",
    "tuner": "family=DM+Serif+Display:ital@0;1&family=DM+Sans:opsz,wght@9..40,400..700",
}
HZ_SIGN = ('<svg class="pb-sign" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52"/><ellipse cx="60" cy="66" rx="14" ry="20"/>'
           '<circle cx="60" cy="40" r="8"/><path d="M46 56l-14-8M46 68h-16M46 80l-14 8M74 56l14-8M74 68h16M74 80l14 8M54 34l-6-10M66 34l6-10"/><path class="x" d="M23 23l74 74"/></svg>')
CU_PIPE = ('<svg class="pb-pipe" viewBox="0 0 260 60" aria-hidden="true"><path class="pp" d="M-10 34H180Q214 34 214 0"/><path class="ph" d="M-10 28H180Q208 28 208 0"/>'
           '<rect class="pj" x="40" y="20" width="20" height="28" rx="3"/><rect class="pj" x="200" y="0" width="28" height="12" rx="3"/></svg>')

DESIGN_BY_TRADE = {"aircon": "frost", "pest": "hazard", "cleaning": "bubble", "movers": "route",
                   "moving": "route", "plumbing": "hotline", "electrical": "hotline", "repair": "hotline",
                   "car": "garage", "auto": "garage", "workshop": "garage", "grooming": "groom", "pet": "groom",
                   "tailor": "atelier", "alterations": "atelier", "shoe": "cobbler", "cobbler": "cobbler",
                   "framing": "framer", "upholstery": "upholster", "piano": "tuner"}

BASE_CSS = r"""

/* shared price band: prices over a dimmed photo of the trade, in a dressed card */
.pb{position:relative;overflow:hidden;background:#151515;color:#fff}
.pb-bg{position:absolute;inset:0;margin:0}.pb-bg img{width:100%;height:100%;object-fit:cover;display:block}
.pb-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.86),rgba(0,0,0,.72) 45%,rgba(0,0,0,.35))}
.pb-in{position:relative;display:grid;grid-template-columns:.85fr 1.15fr;gap:clamp(32px,6vw,90px);align-items:center}
.pb-copy h2{margin:12px 0 16px;color:#fff}.pb-i{font-size:18px;opacity:.82;max-width:420px;margin:0}
.pb-card{position:relative;color:var(--ink)}.pb-c{position:relative}
.pb-h{font-family:var(--head);font-size:clamp(26px,2.6vw,34px);margin:0 0 10px;line-height:1.1}
.pb-l{font-size:13px;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;opacity:.75}
.pb-ol{list-style:none;margin:0;padding:0}.pb-ol li{display:flex;align-items:baseline;gap:12px;padding:12px 0}
.pb-ol .n{font-family:var(--head);font-weight:700;min-width:20px}.pb-ol b{font-weight:600;font-size:17px;white-space:nowrap}
.pb-ol i{flex:1;border-bottom:1.5px solid currentColor;opacity:.25;transform:translateY(-3px)}
.pb-tables{display:grid;gap:22px}.pb-t h3{font-family:var(--head);font-size:22px;margin:0 0 6px}
.pb-t ul{list-style:none;margin:0;padding:0}.pb-t li{display:flex;align-items:baseline;gap:10px;padding:9px 0}
.pb-t li i{flex:1;border-bottom:2px dotted currentColor;opacity:.3;transform:translateY(-4px)}.pb-t li b{font-family:var(--head);font-size:20px;white-space:nowrap}
.pb-t .pn{font-size:13px;opacity:.6;margin:4px 0 0}.pb-c .btn{margin-top:24px}
@media (max-width:900px){.pb-in{grid-template-columns:1fr}.pb-bg::after{background:rgba(0,0,0,.72)}.pb-ol b{white-space:normal}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:var(--body);color:var(--ink);background:var(--paper);-webkit-font-smoothing:antialiased;line-height:1.5}
img{display:block;max-width:100%}a{color:inherit}
.wrap{max-width:1180px;margin:0 auto;padding:0 clamp(18px,4vw,40px)}
.preview{background:#111;color:#fff;font-size:13px;text-align:center;padding:9px 12px}
h1,h2,h3{margin:0;font-family:var(--head);line-height:1.02;letter-spacing:-.02em}
mark{background:none;color:inherit}.hero h1{margin-top:16px}
h2{font-size:clamp(34px,5vw,60px)}
section{position:relative}
.sec{padding:clamp(64px,9vw,120px) 0}
.eyebrow{display:inline-block;font-weight:700;font-size:13px;letter-spacing:.12em;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;gap:10px;padding:16px 26px;border-radius:var(--r-btn,999px);font-weight:700;font-size:17px;
 text-decoration:none;transition:transform .15s,box-shadow .15s;border:0;cursor:pointer}
.btn svg{width:20px;height:20px;flex:none}
.btn:active{transform:translateY(2px)}
.top{position:sticky;top:0;z-index:20;backdrop-filter:blur(10px)}
.top .wrap{display:flex;align-items:center;gap:24px;height:70px}
.brand{font-family:var(--head);font-weight:800;font-size:21px;text-decoration:none;letter-spacing:-.01em;margin-right:auto}
.top nav{display:flex;gap:24px;font-size:15px;font-weight:600}
.top nav a{text-decoration:none;opacity:.8}.top nav a:hover{opacity:1}
.top .pill{display:inline-flex;align-items:center;gap:8px;padding:10px 18px;border-radius:999px;font-weight:700;text-decoration:none;font-size:15px}
.top .pill svg{width:18px;height:18px}
.head2{display:flex;justify-content:space-between;align-items:end;gap:32px;margin-bottom:44px;flex-wrap:wrap}
.head2 p{max-width:440px;margin:0;font-size:18px;opacity:.8}
.grid{display:grid;grid-template-columns:repeat(var(--n,3),minmax(0,1fr));gap:20px;list-style:none;margin:0;padding:0}
.grid a{text-decoration:none}.contact .btns{margin:22px 0 6px}.lead-p{font-size:18px;opacity:.85}
.ic svg{width:100%;height:100%}
.status{display:inline-flex;align-items:center;gap:8px;font-weight:600}
.status::before{content:"";width:9px;height:9px;border-radius:50%;background:#bbb}
.status.open::before{background:#22c55e;box-shadow:0 0 0 4px rgba(34,197,94,.2)}
#hours{width:100%;border-collapse:collapse;font-size:15px;margin-top:14px}
#hours th,#hours td{padding:8px 0;border-bottom:1px solid var(--line);text-align:left;font-weight:500}
#hours td{text-align:right}#hours tr.today{font-weight:800}
.contact{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(28px,5vw,64px);align-items:start}
.lines{list-style:none;margin:28px 0 0;padding:0}
.lines li{display:flex;justify-content:space-between;gap:16px;padding:14px 0;border-bottom:1px solid var(--line);font-size:17px}
.lines a{font-weight:700;text-decoration:none}
.card-place{padding:28px;border-radius:var(--r,22px)}
.card-place h3{font-size:26px;margin-bottom:10px}
.foot{padding:64px 0 0;font-size:15px;overflow:hidden}
.foot .ft-in{display:grid;grid-template-columns:1fr 1.4fr 1fr;gap:32px;align-items:start}
.ft-a b{display:block;font-size:16px;margin-bottom:6px}.ft-a span{opacity:.72;line-height:1.6}
.ft-b{display:grid;gap:6px;justify-items:end}.ft-b a{text-decoration:none;opacity:.85}.ft-b a:hover{opacity:1}
.ft-c{text-align:center}.ft-k{font-family:var(--head);font-size:clamp(28px,3.2vw,44px);line-height:1.04;letter-spacing:-.01em;margin:0 0 18px;text-wrap:balance}
.ft-go{display:inline-flex;gap:8px;align-items:center;font-weight:700;text-decoration:none;border-bottom:2px solid currentColor;padding-bottom:3px}
.ft-go i{font-style:normal;transition:transform .2s}.ft-go:hover i{transform:translateX(4px)}
.ft-meta{display:flex;justify-content:space-between;gap:16px;font-size:13px;opacity:.55;margin-top:48px}
.ft-word{font-family:var(--head);font-weight:800;font-size:var(--fz);line-height:.8;white-space:nowrap;text-align:center;letter-spacing:-.03em;margin-top:22px;transform:translateY(16%);user-select:none;pointer-events:none}
@media (max-width:820px){.foot{padding-top:48px}.foot .ft-in{grid-template-columns:1fr;gap:26px}.ft-c{text-align:left;order:-1}.ft-b{justify-items:start}
.ft-meta{margin-top:30px}.ft-word{text-align:left;padding-left:12px;margin-bottom:96px;transform:none;font-size:calc(var(--fz) * 1.25)}}
.bar{position:fixed;left:12px;right:12px;bottom:12px;z-index:30;display:none;gap:8px;padding:8px;border-radius:999px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.bar a{flex:1;display:flex;align-items:center;justify-content:center;gap:8px;padding:13px 6px;border-radius:999px;font-weight:700;text-decoration:none;font-size:15px}
.bar a svg{width:18px;height:18px}
.reviews-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.rev{padding:28px;border-radius:var(--r,22px)}
.rev .stars{letter-spacing:2px;font-size:18px}
.rev blockquote{margin:14px 0 18px;font-size:18px;line-height:1.5}
.rev cite{font-style:normal;font-size:14px;opacity:.75}
.faq details{padding:20px 0;border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;font-weight:700;font-size:19px;display:flex;justify-content:space-between;gap:20px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-size:26px;line-height:.8}
.faq details[open] summary::after{content:"\2212"}
.faq details p{margin:10px 0 0;font-size:16.5px;opacity:.8;max-width:70ch}
.checks{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:9px}
.checks li{display:grid;grid-template-columns:22px 1fr;gap:10px;font-size:16px}
.checks svg{width:20px;height:20px;margin-top:2px}
.facts{list-style:none;padding:0;margin:16px 0 0;display:grid;gap:6px;font-size:15px}
.facts li{display:grid;grid-template-columns:110px 1fr;gap:10px}.facts span{opacity:.7}
.marquee{overflow:hidden;white-space:nowrap}
.marquee .track{display:inline-flex;gap:48px;padding-right:48px;animation:mq 28s linear infinite}
.marquee span{display:inline-flex;align-items:center;gap:48px}
@keyframes mq{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.marquee .track{animation:none}}
@media (max-width:900px){
 .top nav{display:none}.contact{grid-template-columns:1fr}.reviews-grid{grid-template-columns:1fr}
 .grid{grid-template-columns:repeat(2,minmax(0,1fr))}.bar{display:flex}
}
.strip-in{display:grid;grid-template-columns:repeat(var(--n),1fr);gap:18px;padding-bottom:clamp(40px,6vw,80px)}.strip figure{margin:0}
.strip img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:18px;display:block}
.d-frost .strip img{border-radius:26px;box-shadow:0 22px 44px rgba(6,34,70,.18)}
.d-hotline .strip img{border-radius:var(--r,14px);border:3px solid var(--n,#0b1030);box-shadow:8px 8px 0 var(--c,#00e5ff)}
@media (max-width:560px){.grid{grid-template-columns:1fr}}
"""

# Object-style 3D icons (Microsoft Fluent Emoji, MIT licence), copied to docs/assets/icons3d/.
# Used where they suit the trade (home services); hair and food keep their own look.
ICON3D = {"drain": "plunger", "plunger": "plunger", "drop": "droplet", "leak": "droplet", "heater": "shower", "shower": "shower",
          "tap": "droplet", "toilet": "toilet", "bath": "bathtub", "pipe": "wrench", "wrench": "wrench", "pump": "gear",
          "bolt": "high_voltage", "chip": "electric_plug", "light": "light_bulb", "fire": "fire",
          "snow": "snowflake", "unit": "snowflake", "smell": "dashing_away", "noise": "speaker_high_volume", "gauge": "thermometer",
          "install": "toolbox", "tools": "toolbox", "calendar": "calendar", "plan": "clipboard", "clipboard": "clipboard",
          "sparkle": "sparkles", "spray": "bubbles", "soap": "soap", "sponge": "sponge", "bucket": "bucket", "window": "window",
          "building": "office_building", "office": "office_building", "estate": "houses", "home": "house", "door": "door", "paint": "paintbrush",
          "termite": "wood", "ant": "ant", "roach": "cockroach", "rat": "rat", "mosquito": "mosquito", "fly": "fly", "germ": "microbe",
          "bedbug": "beetle", "bee": "bug", "trap": "mouse_trap", "broom": "broom", "sofa": "couch_and_lamp", "bed": "bed",
          "box": "package", "piano": "musical_keyboard", "truck": "delivery_truck", "lorry": "articulated_lorry",
          "trash": "wastebasket", "key": "key", "lock": "locked", "shield": "shield", "check": "check_mark_button",
          "clock": "stopwatch", "money": "money_bag", "search": "magnifying_glass_tilted_left", "ladder": "ladder",
          "chat": "speech_balloon", "phone": "mobile_phone", "star": "star"}
ICON3D_DESIGNS = {"frost", "hazard", "bubble", "route", "hotline"}

TICK = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" '
        'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
DASH = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 12h10" fill="none" stroke="currentColor" '
        'stroke-width="2.4" stroke-linecap="round"/></svg>')


# Hand-drawn objects of the trade (Squarespace showcase: Xanadu, Camptown). One stroke colour, drawn by us.
OBJ_ART = {
    "sofa": '<path d="M20 46V33a8 8 0 0 1 8-8h64a8 8 0 0 1 8 8v13"/><path d="M10 50a7 7 0 0 1 14 0v8h72v-8a7 7 0 0 1 14 0v18H10z"/><path d="M60 25v33"/><path d="M18 68v8M102 68v8"/><path class="st" d="M30 35h22M68 35h22"/>',
    "chair": '<path d="M42 8h36v40H42z"/><path class="st" d="M48 16h24M48 24h24M48 32h24"/><path d="M34 48h52v9H34z"/><path d="M40 57l-5 25M80 57l5 25M47 57v17M73 57v17"/>',
    "cushion": '<path d="M22 22q38-10 76 0q8 23 0 46q-38 10-76 0q-8-23 0-46z"/><path class="st" d="M32 32q28-7 56 0q5 13 0 26q-28 7-56 0q-5-13 0-26z"/>',
    "headboard": '<path d="M20 70V34q0-22 40-22t40 22v36"/><path d="M12 70h96v9H12z"/><circle cx="44" cy="34" r="2"/><circle cx="60" cy="30" r="2"/><circle cx="76" cy="34" r="2"/><circle cx="44" cy="52" r="2"/><circle cx="60" cy="50" r="2"/><circle cx="76" cy="52" r="2"/>',
    "curtain": '<path d="M12 12h96"/><path d="M22 12v66q9-4 18 0V12M80 12v66q9-4 18 0V12"/><path class="st" d="M40 30q-10 14-18 16M80 30q10 14 18 16"/>',
    "blinds": '<path d="M16 10h88"/><path d="M20 10v4h80v-4"/><path d="M22 20h76M22 28h76M22 36h76M22 44h76M22 52h76M22 60h76"/><path class="st" d="M28 14v52M92 14v52"/><path d="M96 14v58"/><circle cx="96" cy="76" r="3"/>',
    "carpet": '<path d="M14 30l26-14h66l-26 14z"/><path d="M14 30v34h66V30"/><path d="M80 30l26-14v34L80 64"/><path class="st" d="M22 38h50v18H22z"/><path class="st" d="M30 64v8M40 64v8M50 64v8M60 64v8M70 64v8"/>',
    "wallpaper": '<path d="M22 14h60v66H22z"/><path d="M82 14q14 0 14 10v6q0-10-14-10"/><path class="st" d="M34 26l6 6-6 6-6-6zM58 26l6 6-6 6-6-6zM46 46l6 6-6 6-6-6zM34 62l6 6-6 6-6-6zM58 62l6 6-6 6-6-6z"/>',
    "bench": '<path d="M12 38h96v16H12z"/><path class="st" d="M20 46h80"/><path d="M18 54v20M102 54v20"/>',
    "photo": '<rect x="22" y="10" width="76" height="70" rx="2"/><rect x="32" y="20" width="56" height="50"/><path d="M32 62l16-16 12 12 8-8 20 20"/><circle cx="74" cy="32" r="5"/>',
    "certificate": '<rect x="18" y="12" width="84" height="66" rx="2"/><rect x="26" y="20" width="68" height="50"/><path d="M38 33h44M38 41h44M38 49h26"/><circle cx="78" cy="57" r="7"/><path d="M74 63l-3 10 7-4 7 4-3-10"/>',
    "jersey": '<rect x="18" y="8" width="84" height="74" rx="2"/><path d="M48 24l-14 8 6 12 6-3v25h28V41l6 3 6-12-14-8q-6 6-12 6t-12-6z"/>',
    "canvas": '<path d="M24 12h72v52H24z"/><path d="M30 56q14-26 28-10t30-22"/><path d="M40 64l-8 18M80 64l8 18M60 64v18"/>',
    "mirror": '<ellipse cx="60" cy="45" rx="30" ry="38"/><ellipse cx="60" cy="45" rx="22" ry="30"/><path class="st" d="M48 30q6-9 15-9"/>',
    "glass": '<rect x="20" y="14" width="80" height="62"/><path d="M34 60l20-20M46 68l32-32M70 30l10-10"/>',
    # pianos (tuner look)
    "upright": '<path d="M26 10h68v46H26z"/><path d="M18 56h84v10H18z"/><path class="st" d="M24 61h72"/><path d="M28 66v14M92 66v14"/><path d="M46 24h28"/>',
    "grand": '<path d="M12 42h46q26 0 38-14q10-10 14-2q4 16-16 24H12z"/><path d="M12 42l34-26"/><path class="st" d="M16 47h60"/><path d="M20 50v26M64 50v26M94 48v22"/>',
    "tuningfork": '<path d="M48 10v34q0 12 12 12t12-12V10"/><path d="M60 56v26"/><path class="st" d="M36 22q-6 8 0 16M84 22q6 8 0 16"/>',
    "keys": '<rect x="14" y="20" width="92" height="52" rx="2"/><path d="M27 48v24M40 48v24M53 48v24M66 48v24M79 48v24M92 48v24"/><path d="M23 20h8v28h-8zM36 20h8v28h-8zM62 20h8v28h-8zM75 20h8v28h-8zM88 20h8v28h-8z"/>',
    "hammer": '<path d="M28 74l38-38"/><path d="M60 20q12-10 22 0t0 22q-10 12-22 0t0-22z"/><path class="st" d="M20 82h76"/>',
    "dolly": '<path d="M28 12v60h56"/><circle cx="34" cy="78" r="6"/><circle cx="78" cy="78" r="6"/><path d="M38 22h36v42H38z"/>',
    "appraise": '<circle cx="52" cy="40" r="22"/><path d="M68 56l22 22"/><path class="st" d="M42 34q6-8 14-8"/>',
}

# tuner: a grand piano seen from above, drawn in SVG, with places for numbered parts
TN_PIANO = '<defs><linearGradient id="tnp-case" x1="0" x2="1"><stop offset="0" stop-color="#2e2924"/><stop offset=".45" stop-color="#0f0d0b"/><stop offset="1" stop-color="#26211c"/></linearGradient><linearGradient id="tnp-sb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3e2bb"/><stop offset="1" stop-color="#dcbd88"/></linearGradient><linearGradient id="tnp-pl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2b65a"/><stop offset=".55" stop-color="#a9792a"/><stop offset="1" stop-color="#cfa14a"/></linearGradient><linearGradient id="tnp-wk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf7"/><stop offset="1" stop-color="#e9e2d2"/></linearGradient><linearGradient id="tnp-bk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a342e"/><stop offset=".8" stop-color="#0c0a09"/></linearGradient><radialGradient id="tnp-sh"><stop offset="0" stop-color="#000" stop-opacity=".32"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient><clipPath id="tnp-in"><path d="M54 356V62Q54 40 76 40H148Q186 40 212 78Q288 200 432 244Q486 260 486 300V356Z"/></clipPath></defs><ellipse cx="272" cy="412" rx="250" ry="12" fill="url(#tnp-sh)"/><path d="M40 358V60Q40 26 74 26H150Q196 26 226 70Q300 190 440 232Q500 250 500 300V358Z" fill="url(#tnp-case)"/><path d="M44 356V61Q44 30 75 30H150Q194 30 222 72Q297 193 439 236Q496 253 496 300" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="1.4"/><path d="M54 356V62Q54 40 76 40H148Q186 40 212 78Q288 200 432 244Q486 260 486 300V356Z" fill="url(#tnp-sb)"/><g clip-path="url(#tnp-in)" stroke="#8a5a2b" stroke-opacity=".16" stroke-width=".8"><path d="M-60 360L120 20"/><path d="M-51 360L129 20"/><path d="M-42 360L138 20"/><path d="M-33 360L147 20"/><path d="M-24 360L156 20"/><path d="M-15 360L165 20"/><path d="M-6 360L174 20"/><path d="M3 360L183 20"/><path d="M12 360L192 20"/><path d="M21 360L201 20"/><path d="M30 360L210 20"/><path d="M39 360L219 20"/><path d="M48 360L228 20"/><path d="M57 360L237 20"/><path d="M66 360L246 20"/><path d="M75 360L255 20"/><path d="M84 360L264 20"/><path d="M93 360L273 20"/><path d="M102 360L282 20"/><path d="M111 360L291 20"/><path d="M120 360L300 20"/><path d="M129 360L309 20"/><path d="M138 360L318 20"/><path d="M147 360L327 20"/><path d="M156 360L336 20"/><path d="M165 360L345 20"/><path d="M174 360L354 20"/><path d="M183 360L363 20"/><path d="M192 360L372 20"/><path d="M201 360L381 20"/><path d="M210 360L390 20"/><path d="M219 360L399 20"/><path d="M228 360L408 20"/><path d="M237 360L417 20"/><path d="M246 360L426 20"/><path d="M255 360L435 20"/><path d="M264 360L444 20"/><path d="M273 360L453 20"/><path d="M282 360L462 20"/><path d="M291 360L471 20"/><path d="M300 360L480 20"/><path d="M309 360L489 20"/><path d="M318 360L498 20"/><path d="M327 360L507 20"/><path d="M336 360L516 20"/><path d="M345 360L525 20"/><path d="M354 360L534 20"/><path d="M363 360L543 20"/><path d="M372 360L552 20"/><path d="M381 360L561 20"/><path d="M390 360L570 20"/><path d="M399 360L579 20"/><path d="M408 360L588 20"/><path d="M417 360L597 20"/><path d="M426 360L606 20"/><path d="M435 360L615 20"/><path d="M444 360L624 20"/><path d="M453 360L633 20"/></g><path fill-rule="evenodd" fill="url(#tnp-pl)" stroke="#5e4212" stroke-opacity=".8" stroke-width="1.5" d="M62 348V66Q62 48 80 48H146Q180 48 204 84Q282 208 428 254Q478 268 478 300V348Z M86 74a14 14 0 1 0 .1 0Z M86 128a10 10 0 1 0 .1 0Z M140 92a12 12 0 1 0 .1 0Z M76 170Q76 160 86 160H118Q128 160 128 170V236Q128 246 118 246H86Q76 246 76 236Z M156 150Q160 140 170 146L232 196Q240 204 232 212L222 222Q214 228 206 222L156 176Q150 168 156 150Z M262 232Q268 224 278 228L380 266Q390 270 386 280L382 286Q378 292 368 290H270Q260 290 260 280Z"/><circle cx="110" cy="62" r="2.4" fill="#5a4318"/><circle cx="70" cy="280" r="2.4" fill="#5a4318"/><circle cx="180" cy="250" r="2.4" fill="#5a4318"/><circle cx="250" cy="236" r="2.4" fill="#5a4318"/><circle cx="400" cy="292" r="2.4" fill="#5a4318"/><circle cx="120" cy="258" r="2.4" fill="#5a4318"/><circle cx="330" cy="298" r="2.4" fill="#5a4318"/><circle cx="150" cy="130" r="2.4" fill="#5a4318"/><path d="M206 89.9 L210 95.2 L214 101.2 L218 107.3 L222 113.3 L226 119 L230 124.5 L234 129.8 L238 135 L242 139.9 L246 144.7 L250 149.3 L254 153.8 L258 158.2 L262 162.4 L266 166.5 L270 170.4 L274 174.3 L278 178 L282 181.6 L286 185.1 L290 188.5 L294 191.9 L298 195.1 L302 198.2 L306 201.2 L310 204.2 L314 207.1 L318 209.9 L322 212.6 L326 215.2 L330 217.8 L334 220.3 L338 222.7 L342 225.1 L346 227.4 L350 229.6 L354 231.8 L358 233.9 L362 236 L366 238 L370 239.9 L374 241.8 L378 243.7 L382 245.5 L386 247.2 L390 248.9 L394 250.5 L398 252.1 L402 253.7 L406 255.2 L410 256.7 L414 258.1 L418 259.5 L422 260.8 L426 262.1 L430 263.4 L434 264.6 L438 265.9 L442 267.3 L446 268.9 L450 270.7 L454 272.6 L458 274.8 L462 277.3 L466 280.2 L470 283.6 L474 287.6" fill="none" stroke="#6e4220" stroke-width="7" stroke-linecap="round"/><path d="M206 87.9 L210 93.2 L214 99.2 L218 105.3 L222 111.3 L226 117 L230 122.5 L234 127.8 L238 133 L242 137.9 L246 142.7 L250 147.3 L254 151.8 L258 156.2 L262 160.4 L266 164.5 L270 168.4 L274 172.3 L278 176 L282 179.6 L286 183.1 L290 186.5 L294 189.9 L298 193.1 L302 196.2 L306 199.2 L310 202.2 L314 205.1 L318 207.9 L322 210.6 L326 213.2 L330 215.8 L334 218.3 L338 220.7 L342 223.1 L346 225.4 L350 227.6 L354 229.8 L358 231.9 L362 234 L366 236 L370 237.9 L374 239.8 L378 241.7 L382 243.5 L386 245.2 L390 246.9 L394 248.5 L398 250.1 L402 251.7 L406 253.2 L410 254.7 L414 256.1 L418 257.5 L422 258.8 L426 260.1 L430 261.4 L434 262.6 L438 263.9 L442 265.3 L446 266.9 L450 268.7 L454 270.6 L458 272.8 L462 275.3 L466 278.2 L470 281.6 L474 285.6" fill="none" stroke="#a36a3a" stroke-width="1.4" stroke-linecap="round"/><path d="M98 96L190 120" stroke="#6e4220" stroke-width="7" stroke-linecap="round"/><path d="M98 94L190 118" stroke="#a36a3a" stroke-width="1.4" stroke-linecap="round"/><g stroke-width="1"><path d="M150.9 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M150 306V56" stroke="#fdfcf8"/><path d="M154.1 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M153.2 306V56" stroke="#fdfcf8"/><path d="M157.3 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M156.4 306V56" stroke="#fdfcf8"/><path d="M160.5 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M159.6 306V56" stroke="#fdfcf8"/><path d="M163.7 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M162.8 306V56" stroke="#fdfcf8"/><path d="M166.9 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M166 306V56" stroke="#fdfcf8"/><path d="M170.1 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M169.2 306V56" stroke="#fdfcf8"/><path d="M173.3 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M172.4 306V56" stroke="#fdfcf8"/><path d="M176.5 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M175.6 306V56" stroke="#fdfcf8"/><path d="M179.7 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M178.8 306V56" stroke="#fdfcf8"/><path d="M182.9 306V56" stroke="#3d2c10" stroke-opacity=".28"/><path d="M182 306V56" stroke="#fdfcf8"/><path d="M186.1 306V57.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M185.2 306V57.9" stroke="#fdfcf8"/><path d="M189.3 306V60" stroke="#3d2c10" stroke-opacity=".28"/><path d="M188.4 306V60" stroke="#fdfcf8"/><path d="M192.5 306V62.5" stroke="#3d2c10" stroke-opacity=".28"/><path d="M191.6 306V62.5" stroke="#fdfcf8"/><path d="M195.7 306V65.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M194.8 306V65.2" stroke="#fdfcf8"/><path d="M198.9 306V68.1" stroke="#3d2c10" stroke-opacity=".28"/><path d="M198 306V68.1" stroke="#fdfcf8"/><path d="M202.1 306V71.4" stroke="#3d2c10" stroke-opacity=".28"/><path d="M201.2 306V71.4" stroke="#fdfcf8"/><path d="M205.3 306V75" stroke="#3d2c10" stroke-opacity=".28"/><path d="M204.4 306V75" stroke="#fdfcf8"/><path d="M208.5 306V79" stroke="#3d2c10" stroke-opacity=".28"/><path d="M207.6 306V79" stroke="#fdfcf8"/><path d="M211.7 306V83.3" stroke="#3d2c10" stroke-opacity=".28"/><path d="M210.8 306V83.3" stroke="#fdfcf8"/><path d="M214.9 306V88.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M214 306V88.2" stroke="#fdfcf8"/><path d="M218.1 306V93.1" stroke="#3d2c10" stroke-opacity=".28"/><path d="M217.2 306V93.1" stroke="#fdfcf8"/><path d="M221.3 306V97.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M220.4 306V97.9" stroke="#fdfcf8"/><path d="M224.5 306V102.6" stroke="#3d2c10" stroke-opacity=".28"/><path d="M223.6 306V102.6" stroke="#fdfcf8"/><path d="M227.7 306V107.1" stroke="#3d2c10" stroke-opacity=".28"/><path d="M226.8 306V107.1" stroke="#fdfcf8"/><path d="M230.9 306V111.5" stroke="#3d2c10" stroke-opacity=".28"/><path d="M230 306V111.5" stroke="#fdfcf8"/><path d="M234.1 306V115.8" stroke="#3d2c10" stroke-opacity=".28"/><path d="M233.2 306V115.8" stroke="#fdfcf8"/><path d="M237.3 306V119.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M236.4 306V119.9" stroke="#fdfcf8"/><path d="M240.5 306V124" stroke="#3d2c10" stroke-opacity=".28"/><path d="M239.6 306V124" stroke="#fdfcf8"/><path d="M243.7 306V127.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M242.8 306V127.9" stroke="#fdfcf8"/><path d="M246.9 306V131.7" stroke="#3d2c10" stroke-opacity=".28"/><path d="M246 306V131.7" stroke="#fdfcf8"/><path d="M250.1 306V135.4" stroke="#3d2c10" stroke-opacity=".28"/><path d="M249.2 306V135.4" stroke="#fdfcf8"/><path d="M253.3 306V139.1" stroke="#3d2c10" stroke-opacity=".28"/><path d="M252.4 306V139.1" stroke="#fdfcf8"/><path d="M256.5 306V142.6" stroke="#3d2c10" stroke-opacity=".28"/><path d="M255.6 306V142.6" stroke="#fdfcf8"/><path d="M259.7 306V146" stroke="#3d2c10" stroke-opacity=".28"/><path d="M258.8 306V146" stroke="#fdfcf8"/><path d="M262.9 306V149.4" stroke="#3d2c10" stroke-opacity=".28"/><path d="M262 306V149.4" stroke="#fdfcf8"/><path d="M266.1 306V152.7" stroke="#3d2c10" stroke-opacity=".28"/><path d="M265.2 306V152.7" stroke="#fdfcf8"/><path d="M269.3 306V155.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M268.4 306V155.9" stroke="#fdfcf8"/><path d="M272.5 306V159" stroke="#3d2c10" stroke-opacity=".28"/><path d="M271.6 306V159" stroke="#fdfcf8"/><path d="M275.7 306V162" stroke="#3d2c10" stroke-opacity=".28"/><path d="M274.8 306V162" stroke="#fdfcf8"/><path d="M278.9 306V165" stroke="#3d2c10" stroke-opacity=".28"/><path d="M278 306V165" stroke="#fdfcf8"/><path d="M282.1 306V167.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M281.2 306V167.9" stroke="#fdfcf8"/><path d="M285.3 306V170.7" stroke="#3d2c10" stroke-opacity=".28"/><path d="M284.4 306V170.7" stroke="#fdfcf8"/><path d="M288.5 306V173.5" stroke="#3d2c10" stroke-opacity=".28"/><path d="M287.6 306V173.5" stroke="#fdfcf8"/><path d="M291.7 306V176.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M290.8 306V176.2" stroke="#fdfcf8"/><path d="M294.9 306V178.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M294 306V178.9" stroke="#fdfcf8"/><path d="M298.1 306V181.4" stroke="#3d2c10" stroke-opacity=".28"/><path d="M297.2 306V181.4" stroke="#fdfcf8"/><path d="M301.3 306V184" stroke="#3d2c10" stroke-opacity=".28"/><path d="M300.4 306V184" stroke="#fdfcf8"/><path d="M304.5 306V186.4" stroke="#3d2c10" stroke-opacity=".28"/><path d="M303.6 306V186.4" stroke="#fdfcf8"/><path d="M307.7 306V188.8" stroke="#3d2c10" stroke-opacity=".28"/><path d="M306.8 306V188.8" stroke="#fdfcf8"/><path d="M310.9 306V191.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M310 306V191.2" stroke="#fdfcf8"/><path d="M314.1 306V193.5" stroke="#3d2c10" stroke-opacity=".28"/><path d="M313.2 306V193.5" stroke="#fdfcf8"/><path d="M317.3 306V195.8" stroke="#3d2c10" stroke-opacity=".28"/><path d="M316.4 306V195.8" stroke="#fdfcf8"/><path d="M320.5 306V198" stroke="#3d2c10" stroke-opacity=".28"/><path d="M319.6 306V198" stroke="#fdfcf8"/><path d="M323.7 306V200.1" stroke="#3d2c10" stroke-opacity=".28"/><path d="M322.8 306V200.1" stroke="#fdfcf8"/><path d="M326.9 306V202.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M326 306V202.2" stroke="#fdfcf8"/><path d="M330.1 306V204.3" stroke="#3d2c10" stroke-opacity=".28"/><path d="M329.2 306V204.3" stroke="#fdfcf8"/><path d="M333.3 306V206.3" stroke="#3d2c10" stroke-opacity=".28"/><path d="M332.4 306V206.3" stroke="#fdfcf8"/><path d="M336.5 306V208.3" stroke="#3d2c10" stroke-opacity=".28"/><path d="M335.6 306V208.3" stroke="#fdfcf8"/><path d="M339.7 306V210.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M338.8 306V210.2" stroke="#fdfcf8"/><path d="M342.9 306V212.1" stroke="#3d2c10" stroke-opacity=".28"/><path d="M342 306V212.1" stroke="#fdfcf8"/><path d="M346.1 306V213.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M345.2 306V213.9" stroke="#fdfcf8"/><path d="M349.3 306V215.7" stroke="#3d2c10" stroke-opacity=".28"/><path d="M348.4 306V215.7" stroke="#fdfcf8"/><path d="M352.5 306V217.5" stroke="#3d2c10" stroke-opacity=".28"/><path d="M351.6 306V217.5" stroke="#fdfcf8"/><path d="M355.7 306V219.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M354.8 306V219.2" stroke="#fdfcf8"/><path d="M358.9 306V220.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M358 306V220.9" stroke="#fdfcf8"/><path d="M362.1 306V222.6" stroke="#3d2c10" stroke-opacity=".28"/><path d="M361.2 306V222.6" stroke="#fdfcf8"/><path d="M365.3 306V224.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M364.4 306V224.2" stroke="#fdfcf8"/><path d="M368.5 306V225.8" stroke="#3d2c10" stroke-opacity=".28"/><path d="M367.6 306V225.8" stroke="#fdfcf8"/><path d="M371.7 306V227.3" stroke="#3d2c10" stroke-opacity=".28"/><path d="M370.8 306V227.3" stroke="#fdfcf8"/><path d="M374.9 306V228.8" stroke="#3d2c10" stroke-opacity=".28"/><path d="M374 306V228.8" stroke="#fdfcf8"/><path d="M378.1 306V230.3" stroke="#3d2c10" stroke-opacity=".28"/><path d="M377.2 306V230.3" stroke="#fdfcf8"/><path d="M381.3 306V231.8" stroke="#3d2c10" stroke-opacity=".28"/><path d="M380.4 306V231.8" stroke="#fdfcf8"/><path d="M384.5 306V233.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M383.6 306V233.2" stroke="#fdfcf8"/><path d="M387.7 306V234.6" stroke="#3d2c10" stroke-opacity=".28"/><path d="M386.8 306V234.6" stroke="#fdfcf8"/><path d="M390.9 306V235.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M390 306V235.9" stroke="#fdfcf8"/><path d="M394.1 306V237.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M393.2 306V237.2" stroke="#fdfcf8"/><path d="M397.3 306V238.5" stroke="#3d2c10" stroke-opacity=".28"/><path d="M396.4 306V238.5" stroke="#fdfcf8"/><path d="M400.5 306V239.8" stroke="#3d2c10" stroke-opacity=".28"/><path d="M399.6 306V239.8" stroke="#fdfcf8"/><path d="M403.7 306V241" stroke="#3d2c10" stroke-opacity=".28"/><path d="M402.8 306V241" stroke="#fdfcf8"/><path d="M406.9 306V242.2" stroke="#3d2c10" stroke-opacity=".28"/><path d="M406 306V242.2" stroke="#fdfcf8"/><path d="M410.1 306V243.4" stroke="#3d2c10" stroke-opacity=".28"/><path d="M409.2 306V243.4" stroke="#fdfcf8"/><path d="M413.3 306V244.5" stroke="#3d2c10" stroke-opacity=".28"/><path d="M412.4 306V244.5" stroke="#fdfcf8"/><path d="M416.5 306V245.7" stroke="#3d2c10" stroke-opacity=".28"/><path d="M415.6 306V245.7" stroke="#fdfcf8"/><path d="M419.7 306V246.7" stroke="#3d2c10" stroke-opacity=".28"/><path d="M418.8 306V246.7" stroke="#fdfcf8"/><path d="M422.9 306V247.8" stroke="#3d2c10" stroke-opacity=".28"/><path d="M422 306V247.8" stroke="#fdfcf8"/><path d="M426.1 306V248.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M425.2 306V248.9" stroke="#fdfcf8"/><path d="M429.3 306V249.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M428.4 306V249.9" stroke="#fdfcf8"/><path d="M432.5 306V250.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M431.6 306V250.9" stroke="#fdfcf8"/><path d="M435.7 306V251.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M434.8 306V251.9" stroke="#fdfcf8"/><path d="M438.9 306V252.9" stroke="#3d2c10" stroke-opacity=".28"/><path d="M438 306V252.9" stroke="#fdfcf8"/><path d="M442.1 306V254" stroke="#3d2c10" stroke-opacity=".28"/><path d="M441.2 306V254" stroke="#fdfcf8"/><path d="M445.3 306V255.3" stroke="#3d2c10" stroke-opacity=".28"/><path d="M444.4 306V255.3" stroke="#fdfcf8"/><path d="M448.5 306V256.6" stroke="#3d2c10" stroke-opacity=".28"/><path d="M447.6 306V256.6" stroke="#fdfcf8"/><path d="M451.7 306V258.1" stroke="#3d2c10" stroke-opacity=".28"/><path d="M450.8 306V258.1" stroke="#fdfcf8"/><path d="M454.9 306V259.6" stroke="#3d2c10" stroke-opacity=".28"/><path d="M454 306V259.6" stroke="#fdfcf8"/><path d="M458.1 306V261.4" stroke="#3d2c10" stroke-opacity=".28"/><path d="M457.2 306V261.4" stroke="#fdfcf8"/><path d="M461.3 306V263.3" stroke="#3d2c10" stroke-opacity=".28"/><path d="M460.4 306V263.3" stroke="#fdfcf8"/><path d="M464.5 306V265.4" stroke="#3d2c10" stroke-opacity=".28"/><path d="M463.6 306V265.4" stroke="#fdfcf8"/><path d="M467.7 306V267.8" stroke="#3d2c10" stroke-opacity=".28"/><path d="M466.8 306V267.8" stroke="#fdfcf8"/><path d="M470.9 306V270.6" stroke="#3d2c10" stroke-opacity=".28"/><path d="M470 306V270.6" stroke="#fdfcf8"/><path d="M474.1 306V273.7" stroke="#3d2c10" stroke-opacity=".28"/><path d="M473.2 306V273.7" stroke="#fdfcf8"/></g><g stroke-linecap="round"><path d="M70 300L96 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M70 300L96 58" stroke="#d08a4e" stroke-width=".9"/><path d="M75.6 300L103.2 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M75.6 300L103.2 58" stroke="#d08a4e" stroke-width=".9"/><path d="M81.2 300L110.4 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M81.2 300L110.4 58" stroke="#d08a4e" stroke-width=".9"/><path d="M86.8 300L117.6 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M86.8 300L117.6 58" stroke="#d08a4e" stroke-width=".9"/><path d="M92.4 300L124.8 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M92.4 300L124.8 58" stroke="#d08a4e" stroke-width=".9"/><path d="M98 300L132 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M98 300L132 58" stroke="#d08a4e" stroke-width=".9"/><path d="M103.6 300L139.2 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M103.6 300L139.2 58" stroke="#d08a4e" stroke-width=".9"/><path d="M109.2 300L146.4 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M109.2 300L146.4 58" stroke="#d08a4e" stroke-width=".9"/><path d="M114.8 300L153.6 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M114.8 300L153.6 58" stroke="#d08a4e" stroke-width=".9"/><path d="M120.4 300L160.8 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M120.4 300L160.8 58" stroke="#d08a4e" stroke-width=".9"/><path d="M126 300L168 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M126 300L168 58" stroke="#d08a4e" stroke-width=".9"/><path d="M131.6 300L175.2 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M131.6 300L175.2 58" stroke="#d08a4e" stroke-width=".9"/><path d="M137.2 300L182.4 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M137.2 300L182.4 58" stroke="#d08a4e" stroke-width=".9"/><path d="M142.8 300L189.6 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M142.8 300L189.6 58" stroke="#d08a4e" stroke-width=".9"/><path d="M148.4 300L196.8 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M148.4 300L196.8 58" stroke="#d08a4e" stroke-width=".9"/><path d="M154 300L204 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M154 300L204 58" stroke="#d08a4e" stroke-width=".9"/></g><rect x="66" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="66" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="72.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="72.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="79.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="79.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="85.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="85.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="92.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="92.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="99" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="99" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="105.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="105.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="112.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="112.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="118.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="118.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="125.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="125.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="132" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="132" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="138.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="138.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="145.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="145.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="151.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="151.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="158.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="158.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="165" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="165" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="171.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="171.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="178.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="178.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="184.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="184.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="191.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="191.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="198" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="198" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="204.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="204.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="211.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="211.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="217.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="217.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="224.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="224.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="231" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="231" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="237.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="237.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="244.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="244.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="250.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="250.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="257.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="257.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="264" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="264" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="270.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="270.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="277.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="277.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="283.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="283.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="290.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="290.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="297" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="297" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="303.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="303.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="310.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="310.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="316.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="316.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="323.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="323.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="330" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="330" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="336.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="336.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="343.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="343.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="349.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="349.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="356.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="356.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="363" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="363" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="369.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="369.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="376.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="376.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="382.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="382.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="389.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="389.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="396" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="396" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="402.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="402.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="409.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="409.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="415.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="415.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="422.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="422.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="429" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="429" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="435.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="435.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="442.2" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="442.2" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="448.8" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="448.8" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="455.4" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="455.4" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="462" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="462" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="468.6" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="468.6" y="278" width="5" height="4" rx="1" fill="#4a423a"/><rect x="62" y="296" width="416" height="4" fill="#9e2b25"/><rect x="62" y="300" width="416" height="48" fill="#b88d3d" opacity=".35"/><circle cx="70" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="76.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="83.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="89.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="96.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="103" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="109.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="116.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="122.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="129.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="136" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="142.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="149.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="155.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="162.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="169" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="175.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="182.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="188.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="195.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="202" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="208.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="215.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="221.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="228.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="235" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="241.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="248.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="254.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="261.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="268" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="274.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="281.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="287.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="294.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="301" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="307.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="314.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="320.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="327.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="334" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="340.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="347.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="353.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="360.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="367" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="373.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="380.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="386.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="393.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="400" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="406.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="413.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="419.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="426.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="433" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="439.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="446.2" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="452.8" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="459.4" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="466" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="472.6" cy="312" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="73.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="79.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="86.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="93.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="99.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="106.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="112.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="119.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="126.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="132.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="139.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="145.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="152.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="159.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="165.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="172.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="178.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="185.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="192.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="198.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="205.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="211.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="218.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="225.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="231.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="238.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="244.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="251.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="258.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="264.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="271.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="277.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="284.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="291.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="297.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="304.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="310.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="317.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="324.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="330.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="337.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="343.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="350.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="357.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="363.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="370.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="376.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="383.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="390.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="396.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="403.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="409.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="416.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="423.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="429.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="436.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="442.9" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="449.5" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="456.1" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="462.7" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="469.3" cy="324" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="70" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="76.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="83.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="89.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="96.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="103" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="109.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="116.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="122.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="129.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="136" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="142.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="149.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="155.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="162.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="169" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="175.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="182.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="188.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="195.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="202" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="208.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="215.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="221.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="228.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="235" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="241.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="248.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="254.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="261.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="268" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="274.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="281.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="287.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="294.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="301" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="307.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="314.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="320.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="327.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="334" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="340.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="347.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="353.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="360.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="367" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="373.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="380.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="386.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="393.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="400" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="406.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="413.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="419.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="426.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="433" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="439.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="446.2" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="452.8" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="459.4" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="466" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><circle cx="472.6" cy="336" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/><rect x="40" y="352" width="460" height="10" fill="#0c0a09"/><rect x="40" y="358" width="16" height="46" rx="2" fill="url(#tnp-case)"/><rect x="484" y="358" width="16" height="46" rx="2" fill="url(#tnp-case)"/><rect x="56" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="71.3" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="86.6" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="101.9" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="117.1" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="132.4" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="147.7" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="163" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="178.3" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="193.6" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="208.9" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="224.1" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="239.4" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="254.7" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="270" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="285.3" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="300.6" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="315.9" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="331.1" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="346.4" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="361.7" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="377" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="392.3" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="407.6" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="422.9" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="438.1" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="453.4" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="468.7" y="362" width="15.3" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/><rect x="66.7" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="82" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="112.5" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="127.8" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="143.1" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="173.7" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="189" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="219.5" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="234.8" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="250.1" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="280.7" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="296" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="326.5" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="341.8" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="357.1" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="387.7" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="403" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="433.5" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="448.8" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="464.1" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/><rect x="40" y="404" width="460" height="6" rx="2" fill="#0c0a09"/>'
TN_SPOTS = {"keys": (270, 384), "action": (130, 286), "pins": (410, 324), "strings": (330, 236), "case": (330, 166)}

ARC_SCRIPT = """<script>
{
  const hours=__HOURS__;
  const parts=new Intl.DateTimeFormat("en-GB",{timeZone:"Asia/Singapore",weekday:"short",hour:"2-digit",minute:"2-digit",hour12:false}).formatToParts(new Date());
  const get=t=>(parts.find(p=>p.type===t)||{}).value;
  const idx=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"].indexOf(get("weekday"));
  const now=parseInt(get("hour"),10)%24*60+parseInt(get("minute"),10);
  const mins=s=>{const m=s.trim().match(/^(\\d{1,2})(?::(\\d{2}))?\\s*(am|pm)?$/i);if(!m)return null;let h=+m[1];const mi=+(m[2]||0),ap=(m[3]||"").toLowerCase();if(ap==="pm"&&h<12)h+=12;if(ap==="am"&&h===12)h=0;return h*60+mi};
  const today=hours[idx]||"Closed";let a=null,b=null,op="",cl="";
  today.split(",").forEach(r=>{const p=r.split(/[–-]/);if(p.length!==2)return;const x=mins(p[0]),y=mins(p[1]);if(x===null||y===null)return;if(a===null||x<a){a=x;op=p[0].trim()}if(b===null||y>b){b=y;cl=p[1].trim()}});
  const open=a!==null&&now>=a&&now<b;
  const fs=document.getElementById("fs-today");
  if(fs)fs.innerHTML=a===null?(/closed/i.test(today)?"Closed today":today):(open?"<b>Open now</b> until "+cl:(now<a?"Opens at "+op+" today":"Closed now · today "+op+" to "+cl));
  const dot=document.getElementById("harc-dot");
  if(dot){
    const h=document.getElementById("harc-h"),pp=document.getElementById("harc-p");
    if(a===null){h.textContent=/closed/i.test(today)?"Closed today":today;if(/closed/i.test(today))document.getElementById("harc").classList.add("shut")}
    else{
      document.getElementById("harc-open").textContent=op;document.getElementById("harc-close").textContent=cl;
      const t=Math.max(0,Math.min(1,(now-a)/(b-a))),ang=Math.PI*(1-t);
      dot.setAttribute("cx",(300+260*Math.cos(ang)).toFixed(1));dot.setAttribute("cy",(230-200*Math.sin(ang)).toFixed(1));
      document.getElementById("harc-done").setAttribute("stroke-dasharray",(t*100).toFixed(1)+" 100");
      h.textContent=open?"Open now":(now<a?"Opens at "+op:"Closed for today");
      pp.textContent=open?"Come by before "+cl+".":(now<a?"Today "+op+" to "+cl+".":"See you tomorrow.");
    }
  }
}
</script>"""


def render_v2(shop, preview, H):
    esc = H.esc
    design = shop.get("design_style") or DESIGN_BY_TRADE.get(shop.get("trade", ""), "studio" if shop.get("category", "").lower() in ("barber", "hair salon", "salon") else "poster")
    name = shop["name"]
    use3d = shop.get("icon_style", "3d" if design in ICON3D_DESIGNS else "line") == "3d"
    base = shop.get("asset_base", "../assets/")

    from phosphor_icons import PHOSPHOR

    def line_icon(key, width="1.6"):
        # One icon family per page: 3D objects on home-service looks, Phosphor duotone elsewhere.
        if use3d:
            f = ICON3D.get(key, "check_mark_button")
            return f'<img class="i3" src="{base}icons3d/{f}.png" alt="" width="96" height="96" decoding="async">'
        if key in PHOSPHOR:
            return f'<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true">{PHOSPHOR[key]}</svg>'
        return H.line_icon(key, width)

    def ic(key, width="1.7"):
        return f'<span class="ic{" obj" if use3d else ""}">{line_icon(key, width)}</span>'
    short = shop.get("short_name") or name
    wa_url, call_url, mail_url = H.contact_links(shop, "Hi {name}, I saw your website.")
    phone = shop.get("phone_display") or shop.get("phone", "")
    wa_show = shop.get("whatsapp_display") or shop.get("whatsapp", "")
    map_q = shop.get("map_query") or f"{name} {shop['address']}"
    map_url = "https://www.google.com/maps/search/?api=1&query=" + quote(map_q)
    prefer_call = shop.get("main") == "call" or design == "hotline"
    first = (call_url or wa_url or mail_url) if prefer_call else (wa_url or call_url or mail_url)
    if first == wa_url:
        main_label, main_icon = shop.get("action_label") or "WhatsApp us", H.ICONS["wa"]
    elif first == call_url:
        main_label, main_icon = shop.get("action_label") or f"Call {phone}", H.ICONS["call"]
    else:
        main_label, main_icon = "Email us", H.ICONS["mail"]
    second = ""
    if first == wa_url and call_url:
        second = f'<a class="btn btn-2" href="{esc(call_url)}">{H.ICONS["call"]}Call {esc(phone)}</a>'
    elif first == call_url and wa_url:
        second = f'<a class="btn btn-2" href="{esc(wa_url)}">{H.ICONS["wa"]}WhatsApp {esc(wa_show)}</a>'

    def chat(msg):
        if wa_url and msg:
            return f"https://wa.me/{H.digits(shop['whatsapp'])}?text={quote(f'Hi {short}, {msg}')}"
        return first

    if shop.get("second_action") and first:
        sa = shop["second_action"]
        second += f'<a class="btn btn-3" href="{esc(chat(sa.get("message", "")))}">{esc(sa["label"])}</a>'
    main_btn = f'<a class="btn btn-1" href="{esc(first)}">{main_icon}{esc(main_label)}</a>' if first else ""
    buttons = f'<div class="btns">{main_btn}{second}</div>'

    photos = shop.get("photos", [])

    def src(p):
        return p.get("url") or f'photos/{p["file"]}'

    def img(p, cls="", eager=False, w=None):
        if not p:
            return ""
        lazy = "" if eager else ' loading="lazy"'
        pos = f' style="object-position:{esc(p["position"])}"' if p.get("position") else ""
        return f'<img class="{cls}" src="{esc(src(p))}" alt="{esc(p.get("alt", ""))}"{lazy}{pos}>'

    ph = lambda i: photos[i] if len(photos) > i else (photos[0] if photos else None)

    rating, count = shop.get("rating"), shop.get("review_count")
    source = shop.get("rating_source", "Google")
    rline = (f"{count} reviews on {source}" if count else f"on {source}") if rating else ""
    stars = H.stars(rating) if rating else ""

    headline = esc(shop.get("headline") or name)
    if shop.get("headline_mark") and shop["headline_mark"] in (shop.get("headline") or ""):
        hm = esc(shop["headline_mark"])
        headline = headline.replace(hm, f"<mark>{hm}</mark>", 1)
    kicker = esc(shop.get("hero_kicker") or shop.get("category", ""))
    tagline = esc(shop.get("tagline", ""))

    # ---- pieces ------------------------------------------------------------
    def chips():
        out = []
        if rating:
            out.append(f'<span class="chip chip-rate"><b>{esc(rating)}</b><i>{stars}</i><small>{esc(rline)}</small></span>')
        for t in shop.get("trust", [])[:2]:
            # Hero badges use the plain line set on every look: small UI icons, never emoji.
            if t.get("icon") and t["icon"] in PHOSPHOR:
                ico = f'<span class="chip-i ln"><svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true">{PHOSPHOR[t["icon"]]}</svg></span>'
            else:
                ico = ""
            out.append(f'<span class="chip{" has-i" if ico else ""}">{ico}<b>{esc(t["title"])}</b><small>{esc(t.get("text", ""))}</small></span>')
        return out

    def picker(cls="tiles"):
        items = shop.get("problems", [])
        if not items or not first:
            return ""
        if any(p.get("photo") for p in items):
            cls = "ptiles c4" if len(items[:8]) in (4, 8) else "ptiles"
            lis = "".join(f'<li><a href="{esc(chat(p.get("message", "")))}"><span class="pt-img">{img(p.get("photo"))}</span>'
                          f'<span class="t">{esc(p["name"])}</span><span class="go" aria-hidden="true">→</span></a></li>' for p in items[:8])
        else:
            lis = "".join(f'<li><a href="{esc(chat(p.get("message", "")))}">{ic(p.get("icon", "drop"))}'
                          f'<span class="t">{esc(p["name"])}</span><span class="go" aria-hidden="true">→</span></a></li>' for p in items[:8])
        note = shop.get("pick_note") or ("Tap one and WhatsApp opens with your message ready." if wa_url else "Tap one to get in touch.")
        return (f'<section class="sec pick" id="pick"><div class="wrap"><div class="head2"><h2>{esc(shop.get("pick_title", "What do you need?"))}</h2><p>{esc(note)}</p></div>'
                f'<ul class="grid {cls}" style="--n:{min(len(items[:8]), 4)}">{lis}</ul></div></section>')

    def services(cls=""):
        cards = shop.get("service_cards", [])
        if not cards:
            return ""
        if cls == "stack":
            # After LORD (details.so): each service is a big colour card with its number.
            lis = "".join(f'<li class="svc-card sk sk{k % 4}" style="--i:{k}">' + (f'<span class="sk-ph">{img(c["photo"])}<b class="sk-n">{k + 1:02d}</b></span>' if c.get("photo") else f'<span class="sk-n">{k + 1:02d}</span>')
                          + f'<div class="svc-tx"><h3>{esc(c["title"])}</h3>'
                          + (f'<p>{esc(c["text"])}</p>' if c.get("text") else "") + (f'<span class="dur">{esc(c["duration"])}</span>' if c.get("duration") else "")
                          + "</div></li>" for k, c in enumerate(cards))
            intro = f'<p>{esc(shop["services_intro"])}</p>' if shop.get("services_intro") else ""
            return (f'<section class="sec svc stack" id="services"><div class="wrap"><div class="head2"><h2>{esc(shop.get("services_title", "What we do"))}</h2>{intro}</div>'
                    f'<ul class="sk-list">{lis}</ul></div></section>')
        lis = "".join((f'<li class="svc-card has-ph"><span class="svc-ph">{img(c["photo"])}</span><div class="svc-tx"><h3>{esc(c["title"])}</h3>' if c.get("photo")
                       else f'<li class="svc-card">{ic(c["icon"]) if c.get("icon") else ""}<div class="svc-tx"><h3>{esc(c["title"])}</h3>')
                      + (f'<p>{esc(c["text"])}</p>' if c.get("text") else "")
                      + (f'<span class="dur">{esc(c["duration"])}</span>' if c.get("duration") else "") + "</div></li>" for c in cards)
        intro = f'<p>{esc(shop["services_intro"])}</p>' if shop.get("services_intro") else ""
        return (f'<section class="sec svc {cls}" id="services"><div class="wrap"><div class="head2"><h2>{esc(shop.get("services_title", "What we do"))}</h2>{intro}</div>'
                f'<ul class="grid" style="--n:{min(len(cards), 3)}">{lis}</ul></div></section>')

    def prices():
        out = ""
        for t in shop.get("price_tables", []):
            rows = "".join(f'<li><span>{esc(r[0])}</span><b>{esc(r[-1])}</b></li>' for r in t["rows"])
            out += f'<div class="price-card"><h3>{esc(t["title"])}</h3><ul>{rows}</ul>' + (f'<p class="pn">{esc(t["note"])}</p>' if t.get("note") else "") + "</div>"
        qc = shop.get("quote_card")
        if not out and qc:
            items = "".join(f"<li>{TICK}<span>{esc(i)}</span></li>" for i in qc.get("items", []))
            out = (f'<div class="price-card quote"><h3>{esc(qc.get("title", "What we can quote for"))}</h3><ul class="checks">{items}</ul>'
                   + (f'<a class="btn btn-1" href="{esc(first)}">{main_icon}{esc(qc.get("button", main_label))}</a>' if first else "") + "</div>")
        return out

    def glass_list():
        svc = [c.get("title") for c in shop.get("service_cards", []) if c.get("title")][:4]
        if not svc:
            return prices()
        return '<div class="price-card"><h3>What we do</h3><ul class="checks">' + "".join(f"<li>{TICK}<span>{esc(t)}</span></li>" for t in svc) + "</ul></div>"

    def price_band(kind, deco_copy="", deco_card="", photo_i=1, title_default="Prices"):
        """Prices over a dimmed photo of the trade, in a card dressed for the trade (Dec 2026, after the piano round)."""
        qc = shop.get("quote_card")
        tables = shop.get("price_tables", [])
        if not qc and not tables:
            return ""
        bg = photos[shop.get("prices_photo", min(photo_i, len(photos) - 1))] if photos else None
        if tables:
            inner = "".join(f'<div class="pb-t"><h3>{esc(t["title"])}</h3><ul>' + "".join(f'<li><span>{esc(r[0])}</span><i aria-hidden="true"></i><b>{esc(r[-1])}</b></li>' for r in t["rows"]) + "</ul>"
                            + (f'<p class="pn">{esc(t["note"])}</p>' if t.get("note") else "") + "</div>" for t in tables[:3])
            head = ""
        else:
            inner = ('<p class="pb-l">Tell us these and we will give you a price:</p><ol class="pb-ol">'
                     + "".join(f'<li><span class="n">{n + 1}</span><b>{esc(t)}</b><i aria-hidden="true"></i></li>' for n, t in enumerate(qc.get("items", [])[:4])) + "</ol>")
            head = f'<h3 class="pb-h">{esc(qc.get("title", "Ask for a price"))}</h3>'
        btn = f'<a class="btn btn-1" href="{esc(first)}">{main_icon}{esc((qc or {}).get("button", main_label))}</a>' if first else ""
        intro = f'<p class="pb-i">{esc(shop["prices_intro"])}</p>' if shop.get("prices_intro") else ""
        h2t = shop.get("prices_title") or title_default
        eb = "" if h2t.strip().lower() == "prices" else '<span class="eyebrow">Prices</span>'
        return (f'<section class="sec pb pb-{kind}" id="prices"><figure class="pb-bg">{img(bg)}</figure><div class="wrap pb-in">'
                f'<div class="pb-copy">{eb}<h2>{esc(h2t)}</h2>{intro}{deco_copy}</div>'
                f'<div class="pb-card">{deco_card}<div class="pb-c">{head}<div class="pb-tables">{inner}</div>{btn}</div></div></div></section>')

    def checklist():
        c = shop.get("checklist")
        if not c or not c.get("groups"):
            return ""
        cards = "".join('<li class="chk">' + (ic(g["icon"]) if g.get("icon") else "")
                        + f'<h3>{esc(g["title"])}</h3><ul class="checks">' + "".join(f"<li>{TICK}<span>{esc(i)}</span></li>" for i in g.get("items", []))
                        + "</ul></li>" for g in c["groups"])
        intro = f'<p>{esc(c["intro"])}</p>' if c.get("intro") else ""
        return (f'<section class="sec included" id="included"><div class="wrap"><div class="head2"><h2>{esc(c.get("title", "What it includes"))}</h2>{intro}</div>'
                f'<ul class="grid" style="--n:{min(len(c["groups"]), 4)}">{cards}</ul></div></section>')

    def signs():
        sg = shop.get("signs")
        if not sg or not sg.get("items"):
            return ""
        cards = "".join(f'<li class="sign"><span class="sg-n">{i + 1:02d}</span>'
                        + (f'<span class="sg-i"><svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true">{PHOSPHOR[it["icon"]]}</svg></span>' if it.get("icon") in PHOSPHOR else "")
                        + f'<h3>{esc(it["title"])}</h3>' + (f'<p>{esc(it["text"])}</p>' if it.get("text") else "") + "</li>"
                        for i, it in enumerate(sg["items"][:4]))
        cta = (f'<a class="btn btn-1" href="{esc(chat(sg.get("message", "")))}">{H.ICONS["wa"]}{esc(sg.get("cta", "WhatsApp us a photo"))}</a>')
        photo = (f'<figure class="sg-ph">{img(sg["photo"])}<figcaption><b>{esc(sg.get("callout_title", "Seeing two or more?"))}</b>'
                 f'<span>{esc(sg.get("callout_text", "Send us a photo and we will tell you what it looks like."))}</span>{cta}</figcaption></figure>') if sg.get("photo") else ""
        intro = f'<p class="sg-intro">{esc(sg["intro"])}</p>' if sg.get("intro") else ""
        return (f'<section class="sec signs" id="signs"><div class="wrap"><div class="sg-head"><span class="sg-k">{esc(sg.get("kicker", "Know the signs"))}</span>'
                f'<h2>{esc(sg.get("title", "Signs to watch for"))}</h2>{intro}</div><div class="sg-in">{photo}<ol class="sg-grid">{cards}</ol></div></div></section>')

    def paybox():
        pb = shop.get("pay_box")
        if not pb:
            return ""
        cols = [(pb.get("included_title", "The price covers"), pb.get("included", []), TICK, "in"),
                (pb.get("extra_title", "May cost extra"), pb.get("extra", []), DASH, "maybe"),
                (pb.get("never_title", "Never charged"), pb.get("never", []), DASH, "never")]
        cols = [c for c in cols if c[1]]
        lis = "".join(f'<li class="pay {k}"><h3>{esc(t)}</h3><ul class="checks">' + "".join(f"<li>{m}<span>{esc(i)}</span></li>" for i in items) + "</ul></li>"
                      for t, items, m, k in cols)
        intro = f'<p>{esc(pb["intro"])}</p>' if pb.get("intro") else ""
        return (f'<section class="sec paybox" id="what-you-pay"><div class="wrap"><div class="head2"><h2>{esc(pb.get("title", "What you pay for"))}</h2>{intro}</div>'
                f'<ul class="grid" style="--n:{len(cols)}">{lis}</ul></div></section>')

    def steps(cls=""):
        st = shop.get("steps", [])
        if not st:
            return ""
        if cls == "tabs":
            # Motive (details.so): steps as tabs on a frosted panel over a full-bleed photo; a bar fills under the open step, then the next opens.
            p = photos[shop.get("steps_photo", min(2, len(photos) - 1))] if photos else None
            tabs = "".join(f'<button class="st-t{" on" if i == 0 else ""}" type="button" aria-selected="{"true" if i == 0 else "false"}" data-i="{i}"><span>{i + 1:02d}</span> {esc(s_.get("tab") or s_["title"])}<i aria-hidden="true"></i></button>'
                           for i, s_ in enumerate(st[:5]))
            panes = "".join(f'<div class="st-p{" on" if i == 0 else ""}"><span class="st-n">Step {i + 1:02d}</span><h3>{esc(s_["title"])}</h3>'
                            + (f'<p>{esc(s_["text"])}</p>' if s_.get("text") else "") + "</div>" for i, s_ in enumerate(st[:5]))
            return (f'<section class="sec steps tabs" id="how"><div class="wrap"><div class="st-card"><figure class="st-bg">{img(p)}</figure>'
                    f'<div class="st-glass"><span class="st-k">{esc(shop.get("steps_kicker", "How it works"))}</span><h2>{esc(shop.get("steps_title", "Three steps, start to finish") if len(st) == 3 else shop.get("steps_title", "How it works"))}</h2>'
                    f'<div class="st-tabs" role="tablist">{tabs}</div><div class="st-panes">{panes}</div></div></div></div></section>')
        lis = "".join(f'<li><span class="num">{i + 1}</span>' + (f'<span class="when">{esc(s["when"])}</span>' if s.get("when") else "") + f'<h3>{esc(s["title"])}</h3>' + (f'<p>{esc(s["text"])}</p>' if s.get("text") else "") + "</li>"
                      for i, s in enumerate(st))
        return (f'<section class="sec steps {cls}" id="how"><div class="wrap"><div class="head2"><h2>{esc(shop.get("steps_title", "How it works"))}</h2></div>'
                f'<ol class="steps-list" style="--n:{min(len(st), 5)}">{lis}</ol></div></section>')

    def reviews():
        rv = shop.get("reviews", [])
        if not rv and not rating:
            return ""
        cards = "".join(('<figure class="rev">' + (f'<div class="stars" aria-label="{esc(r["stars"])} out of 5">{H.stars(r["stars"])}</div>' if r.get("stars") else "")
                         + f'<blockquote>“{esc(r["text"])}”</blockquote><cite>{esc(r.get("cite") or (r["author"] + ", on " + r.get("source", source)))}</cite></figure>') for r in rv[:3])
        big = (f'<div class="bigscore"><b>{esc(rating)}</b><span>{stars}</span><small>{esc(rline)}</small></div>' if rating else "")
        return (f'<section class="sec reviews" id="reviews"><div class="wrap"><div class="head2"><h2>{esc(shop.get("reviews_title", "What customers say"))}</h2>{big}</div>'
                f'<div class="reviews-grid">{cards}</div></div></section>')

    def objects(title="What would you like done?"):
        items = shop.get("objects", [])
        if not items or not first:
            return ""
        lis = "".join(f'<li><a href="{esc(chat(o.get("message", "")))}"><svg class="obj-art" viewBox="0 0 120 90" aria-hidden="true">{OBJ_ART.get(o.get("art", ""), OBJ_ART["photo"])}</svg>'
                      f'<span class="t">{esc(o["name"])}</span><span class="go" aria-hidden="true">→</span></a></li>' for o in items[:6])
        note = shop.get("pick_note") or ("Tap one and WhatsApp opens with your message ready." if wa_url else "Tap one to get in touch.")
        return (f'<section class="sec objs" id="pick"><div class="wrap"><div class="head2"><h2>{esc(shop.get("pick_title", title))}</h2><p>{esc(note)}</p></div>'
                f'<ul class="obj-grid" style="--n:{min(len(items[:6]), 3)}">{lis}</ul></div></section>')

    def facts_strip():
        # Little Ripper: where, when and how to reach them, before anything else.
        short_addr = shop.get("short_address") or shop["address"].split(",")[0]
        tel = f'<a href="{esc(call_url)}">{H.ICONS["call"]}{esc(phone)}</a>' if call_url else ""
        return (f'<div class="facts-strip"><div class="wrap"><a href="{esc(map_url)}" target="_blank" rel="noopener">{H.ICONS["pin"]}{esc(short_addr)}</a>'
                f'<span class="fs-t"><span class="dotp" aria-hidden="true"></span><span id="fs-today">Opening hours below</span></span>{tel}</div></div>')

    def hours_arc():
        # Bathhouse: today's hours drawn as an arc from opening to closing, with a dot for now.
        return (f'<section class="sec harc" id="harc"><div class="wrap harc-in"><div class="harc-copy"><span class="eyebrow">{esc(shop.get("hours_kicker", "Today at the shop"))}</span>'
                f'<h2 id="harc-h">Opening hours</h2><p id="harc-p">The full week is in the contact section.</p></div>'
                f'<div class="harc-fig"><svg class="harc-svg" viewBox="0 0 600 250" aria-hidden="true"><path class="harc-track" d="M40 230 A260 200 0 0 1 560 230"/>'
                f'<path id="harc-done" class="harc-done" pathLength="100" stroke-dasharray="0 100" d="M40 230 A260 200 0 0 1 560 230"/><circle id="harc-dot" r="11" cx="40" cy="230"/></svg>'
                f'<div class="harc-ends"><span><b id="harc-open">·</b>Opens</span><span><b id="harc-close">·</b>Closes</span></div></div></div></section>')

    def faq():
        if not shop.get("faq"):
            return ""
        qs = "".join(f'<details><summary>{esc(f["q"])}</summary><p>{esc(f["a"])}</p></details>' for f in shop["faq"])
        return (f'<section class="sec faq" id="faq"><div class="wrap narrow"><div class="head2"><h2>{esc(shop.get("faq_title", "Common questions"))}</h2></div>{qs}</div></section>')

    def team():
        tm = shop.get("team")
        if not tm or not tm.get("people"):
            return ""
        cards = []
        for p in tm["people"]:
            ini = "".join(w[0] for w in p["name"].split()[:2]).upper()
            av = f'<img class="av" src="{esc(p["photo"])}" alt="{esc(p["name"])}" loading="lazy">' if p.get("photo") else f'<span class="av">{esc(ini)}</span>'
            cards.append(f'<li class="person">{av}<h3>{esc(p["name"])}</h3>' + (f'<span class="role">{esc(p["role"])}</span>' if p.get("role") else "")
                         + (f'<p>{esc(p["note"])}</p>' if p.get("note") else "") + "</li>")
        return (f'<section class="sec team" id="team"><div class="wrap"><div class="head2"><h2>{esc(tm.get("title", "Meet the team"))}</h2></div>'
                f'<ul class="grid" style="--n:{min(len(cards), 4)}">{"".join(cards)}</ul></div></section>')

    def marquee(words, sep="✦"):
        if not words:
            return ""
        run = "".join(f"<span>{esc(w)} <i aria-hidden=\"true\">{sep}</i></span>" for w in words)
        return f'<div class="marquee" aria-hidden="true"><div class="track">{run}{run}</div></div>'

    def menu_board():
        items = shop.get("items", [])
        if not items:
            return ""
        rows = []
        for i in items:
            tags = "".join(f'<em class="tag">{esc(t)}</em>' for t in i.get("tags", []))
            note = " · ".join(x for x in (i.get("note"), i.get("duration")) if x)
            book = ""
            if shop.get("book_per_item") and wa_url:
                book = f'<a class="book" href="{esc(chat(f"I would like to book a {i["name"].lower()}."))}">Book</a>'
            rows.append(f'<li><div class="nm"><b>{esc(i["name"])}</b>{tags}' + (f'<small>{esc(note)}</small>' if note else "")
                        + f'</div><span class="lead"></span><span class="pr">{esc(i.get("price", ""))}</span>{book}</li>')
        note = f'<p class="pb-i">{esc(shop["items_note"])}</p>' if shop.get("items_note") else ""
        if design in ("studio", "poster") and photos:
            bg = photos[shop.get("prices_photo", min(1, len(photos) - 1))]
            deco = ('<span class="mb-sc" aria-hidden="true">✂</span>' if design == "studio" else '<span class="mb-steam" aria-hidden="true"><i></i><i></i><i></i></span>')
            return (f'<section class="sec board pb mbb mbb-{design}" id="menu"><figure class="pb-bg">{img(bg)}</figure><div class="wrap pb-in">'
                    f'<div class="pb-copy"><h2>{esc(shop.get("items_title", "Menu"))}</h2>{note}</div>'
                    f'<div class="pb-card mb-card">{deco}<ul class="menu">{"".join(rows)}</ul></div></div></section>')
        return (f'<section class="sec board" id="menu"><div class="wrap"><div class="head2"><h2>{esc(shop.get("items_title", "Menu"))}</h2>'
                + (f'<p>{esc(shop["items_note"])}</p>' if shop.get("items_note") else "") + f'</div><ul class="menu">{"".join(rows)}</ul></div></section>')

    def dish_cards():
        dishes = [i for i in shop.get("items", []) if i.get("photo")]
        if not dishes:
            return ""
        cards = []
        for i in dishes:
            tags = "".join(f'<em class="tag">{esc(t)}</em>' for t in i.get("tags", []))
            order = ""
            if wa_url:
                order = f'<a class="order" href="{esc(chat("can I order a " + i["name"].lower() + "?"))}">Order</a>'
            cards.append(f'<li class="dish"><figure>{img({"url": i["photo"], "alt": i.get("alt", i["name"]), "position": i.get("position")} if i.get("position") else {"url": i["photo"], "alt": i.get("alt", i["name"])})}'
                         f'<span class="price-tag">{esc(i.get("price", ""))}</span></figure><div class="dish-b"><div class="tags">{tags}</div><h3>{esc(i["name"])}</h3>'
                         + (f'<p>{esc(i["note"])}</p>' if i.get("note") else "") + f'{order}</div></li>')
        return (f'<section class="sec dishes" id="dishes"><div class="wrap"><div class="head2"><h2>{esc(shop.get("picks_title", "Order these first"))}</h2>'
                + (f'<p>{esc(shop["picks_intro"])}</p>' if shop.get("picks_intro") else "") + f'</div><ul class="dish-grid">{"".join(cards)}</ul></div></section>')

    # contact + place
    lines = []
    if call_url:
        lines.append(f'<li><span>Phone</span><a href="{esc(call_url)}">{esc(phone)}</a></li>')
    for extra in shop.get("other_phones", []):
        lines.append(f'<li><span>{esc(extra["label"])}</span><a href="tel:+{H.digits(extra["number"])}">{esc(extra["number"])}</a></li>')
    if wa_url:
        lines.append(f'<li><span>WhatsApp</span><a href="{esc(wa_url)}">{esc(wa_show)}</a></li>')
    if mail_url:
        lines.append(f'<li><span>Email</span><a href="{esc(mail_url)}">{esc(shop["email"])}</a></li>')
    hours = shop["hours"]
    hour_rows = "".join(f'<tr data-day="{i}"><th>{H.DAY_NAMES[d]}</th><td>{esc(hours.get(d, "Closed"))}</td></tr>' for i, d in enumerate(H.DAYS))
    hours_json = json.dumps({str(i): hours.get(d, "Closed") for i, d in enumerate(H.DAYS)}).replace("<", "\\u003c")
    facts = []
    for label, key in (("Last order", "last_order"), ("Getting here", "getting_here")):
        if shop.get(key):
            facts.append(f"<li><span>{label}</span><b>{esc(shop[key])}</b></li>")
    if shop.get("payments"):
        facts.append(f'<li><span>We accept</span><b>{esc(", ".join(shop["payments"]))}</b></li>')
    address = "<br>".join(esc(p.strip()) for p in shop["address"].split(","))
    contact = (f'<section class="sec contact-sec" id="contact"><div class="wrap contact"><div><span class="eyebrow">{esc(shop.get("call_kicker", "Say hello"))}</span>'
               f'<h2>{esc(shop.get("call_title", "Get in touch"))}</h2>'
               + (f'<p class="lead-p">{esc(shop["call_text"])}</p>' if shop.get("call_text") else "")
               + f'<div class="btns">{main_btn}</div><ul class="lines">{"".join(lines)}</ul></div>'
               f'<aside class="card-place"><h3>{esc(shop.get("place_title", "Find us"))}</h3><p>{address}</p>'
               f'<p><a href="{esc(map_url)}" target="_blank" rel="noopener"><b>Get directions →</b></a></p>'
               f'<p id="status" class="status"><span id="status-text">Opening hours</span></p><table id="hours"><tbody>{hour_rows}</tbody></table>'
               + (f'<ul class="facts">{"".join(facts)}</ul>' if facts else "")
               + (f'<p class="note">{esc(shop["hours_note"])}</p>' if shop.get("hours_note") else "") + "</aside></div></section>")

    # ---- heroes ------------------------------------------------------------
    chips_html = "".join(chips())
    float_chips = "".join(c.replace('class="chip', f'class="chip f{i}', 1) for i, c in enumerate(chips()))
    if design == "frost":
        hero = (f'<section class="hero"><div class="bg">{img(ph(0), "bgimg", True)}</div><div class="wrap hero-in"><div class="copy">'
                f'<span class="eyebrow">{kicker}</span><h1>{headline}</h1><p class="lede">{tagline}</p>{buttons}<div class="chips">{chips_html}</div></div>'
                f'<div class="side"><div class="temp" aria-hidden="true"><b>18°</b><span>Cool again</span></div><div class="glass">{glass_list()}</div></div></div></section>'
                + marquee([c["title"] for c in shop.get("service_cards", [])] + [p["name"] for p in shop.get("problems", [])[:4]], "❄"))
        order = [picker("tiles"), services(), price_band("frost", '<div class="pb-flakes" aria-hidden="true"><span>❄</span><span>❄</span><span>❄</span></div>',
                 '<span class="pb-temp" aria-hidden="true"><b>18°</b>cool</span>', 1), checklist(), steps(), photostrip(photos[1:4], img), reviews(), faq()]
    elif design == "hazard":
        hero = (f'<section class="hero"><div class="wrap hero-in"><div class="copy"><span class="eyebrow">⚠ {kicker}</span><h1>{headline}</h1>'
                f'<p class="lede">{tagline}</p>{buttons}<div class="chips">{chips_html}</div></div>'
                f'<figure class="frame">{img(ph(0), "", True)}<span class="stamp">Pest<br>free<br>home</span></figure></div></section>'
                '<div class="tape" aria-hidden="true"></div>')
        order = [picker("stickers"), steps(), checklist(), price_band("hazard", HZ_SIGN, '<span class="pb-tape" aria-hidden="true"><b>Caution · treatment area · caution · treatment area · caution</b></span><span class="pb-stamp" aria-hidden="true">Pest<br>free</span>', 1),
                 services(), photostrip(photos[1:4], img), reviews(), faq()]
    elif design == "bubble":
        hero = (f'<section class="hero"><span class="blob b1"></span><span class="blob b2"></span><span class="blob b3"></span>'
                f'<div class="wrap hero-in"><div class="copy"><span class="eyebrow">{kicker}</span><h1>{headline}</h1><p class="lede">{tagline}</p>{buttons}</div>'
                f'<div class="orb"><div class="circle">{img(ph(0), "", True)}</div>{float_chips}'
                f'<span class="spark s1">✦</span><span class="spark s2">✿</span></div></div></section>')
        order = [picker("round"), services("stack"), price_band("bubble", '<div class="pb-spark" aria-hidden="true"><span>✦</span><span>✿</span><span>✦</span></div>',
                 '<span class="pb-bub q1" aria-hidden="true"></span><span class="pb-bub q2" aria-hidden="true"></span><span class="pb-bub q3" aria-hidden="true"></span><span class="pb-bub q4" aria-hidden="true"></span>', 1),
                 checklist(), photostrip(photos[1:4], img, "polka"), reviews(), faq()]
    elif design == "route":
        polas = "".join(f'<figure class="pola p{i}">{img(p, "", True)}</figure>' for i, p in enumerate(photos[:3]))
        hero = (f'<section class="hero"><div class="wrap hero-in"><div class="copy"><span class="eyebrow">{kicker}</span><h1>{headline}</h1>'
                f'<p class="lede">{tagline}</p>{buttons}<div class="chips">{chips_html}</div></div><div class="polas">{polas}</div></div></section>'
                + marquee([p["name"] for p in shop.get("problems", [])], "▶"))
        road = ('<svg class="pb-road" viewBox="0 0 300 70" aria-hidden="true"><path class="r" d="M14 50C80 50 90 18 150 18S220 50 286 50"/>'
                '<circle class="p" cx="14" cy="50" r="9"/><circle class="p" cx="286" cy="50" r="9"/></svg>')
        order = [picker("tiles"), price_band("route", road, '<span class="pb-boxtape" aria-hidden="true">This side up ↑ This side up ↑</span>', 1, "Get a moving quote"),
                 steps("road"), checklist(), reviews(), faq()]
    elif design == "hotline":
        big = esc(phone or wa_show)
        hero = (f'<section class="hero"><div class="slash">{img(ph(0), "", True)}</div><div class="wrap hero-in"><div class="copy">'
                f'<span class="eyebrow">● {kicker}</span><h1>{headline}</h1><a class="bignum" href="{esc(call_url or first)}">{big}</a>'
                f'<p class="lede">{tagline}</p>{buttons}<div class="chips">{chips_html}</div></div></div></section>')
        order = [picker("chunky"), checklist(), price_band("hotline", '<div class="pb-ring" aria-hidden="true"><span></span><span></span><i>☎</i></div>',
                 '<span class="pb-247" aria-hidden="true">24/7</span>', 1), paybox(), services(), photostrip(photos[1:4], img), reviews(), faq()]
    elif design in ("chill", "copper"):
        bar_items = list(shop.get("hero_bar", []))
        ralt = f'<li><span>{len(bar_items) + 1:02d}</span><b>{esc(rating)} <i>{stars}</i></b><small>{esc(rline)}</small></li>' if rating else ""
        bar_lis = "".join(f'<li><span>{k + 1:02d}</span><b>{esc(b["title"])}</b><small>{esc(b.get("text", ""))}</small></li>' for k, b in enumerate(bar_items)) + ralt
        if design == "chill":
            call_link = f'<a class="btn btn-2 hx-call" href="{esc(call_url)}">Call {esc(phone)}</a>' if call_url and first != call_url else ""
        else:
            call_link = f'<a class="hx-link" href="{esc(call_url)}">or call <b>{esc(phone)}</b></a>' if call_url and first != call_url else ""
        cta = f'<div class="hx-cta">{main_btn}{call_link}</div>'
        copy = f'<div class="hx-copy"><span class="eyebrow"><i></i>{kicker}</span><h1>{headline}</h1><p class="lede">{tagline}</p>{cta}</div>'
        if design == "copper":
            hero = (f'<section class="hero hx"><figure class="hx-bg">{img(ph(0), "", True)}</figure><span class="hx-shade" aria-hidden="true"></span>'
                    f'<span class="hx-pipe" aria-hidden="true"></span><div class="wrap hx-in">{copy}</div>'
                    f'<div class="wrap hx-bar"><ol style="--n:{len(bar_items) + (1 if rating else 0)}">{bar_lis}</ol></div></section>')
            order = [picker("ptiles"), signs() or checklist(), price_band("copper", '<div class="pb-dial" aria-hidden="true"><span></span></div>',
                     CU_PIPE + '<span class="pb-tag">Work order</span>', 1), paybox(), steps("tabs"), reviews(), faq()]
        else:
            svc = [c.get("title") for c in shop.get("service_cards", [])][:3]
            cap = ("<ul class=\"hx-cap\">" + "".join(f"<li>{esc(t)}</li>" for t in svc if t) + "</ul>") if svc else ""
            hero = (f'<section class="hero hx hx-split"><div class="hx-field"><div class="hx-in">{copy}</div>'
                    f'<div class="hx-bar"><ol style="--n:{len(bar_items) + (1 if rating else 0)}">{bar_lis}</ol></div></div>'
                    f'<div class="hx-photo"><figure class="hx-bg">{img(ph(0), "", True)}</figure>{cap}</div></section>')
            order = [picker("ptiles"), services("numbered"), price_band("chill", '<svg class="pb-air" viewBox="0 0 220 90" aria-hidden="true"><path d="M6 20q26-16 52 0t52 0 52 0 52 0"/><path d="M6 46q26-16 52 0t52 0 52 0 52 0"/><path d="M6 72q26-16 52 0t52 0 52 0 52 0"/></svg>',
                     '<span class="pb-vent" aria-hidden="true"></span><span class="pb-lcd" aria-hidden="true">18°</span>', 1), checklist(), steps(), reviews(), faq()]
    elif design == "garage":
        # Refs: Monument (diagonal colour slab over a photo, huge condensed type), Lusion ([01] numbering),
        # Igloo (tiny monospace corner captions).
        bar_items = list(shop.get("hero_bar", []))
        ralt = f'<li><span>[{len(bar_items) + 1:02d}]</span><b>{esc(rating)} <i>{stars}</i></b><small>{esc(rline)}</small></li>' if rating else ""
        bar_lis = "".join(f'<li><span>[{k + 1:02d}]</span><b>{esc(b["title"])}</b><small>{esc(b.get("text", ""))}</small></li>' for k, b in enumerate(bar_items)) + ralt
        call_link = f'<a class="hx-link" href="{esc(call_url)}">or call <b>{esc(phone)}</b></a>' if call_url and first != call_url else ""
        caps = shop.get("hero_captions", [])
        cap_html = "".join(f'<span class="gx-cap c{i + 1}">{esc(c)}</span>' for i, c in enumerate(caps[:2]))
        hero = (f'<section class="hero hx gx"><figure class="hx-bg">{img(ph(0), "", True)}</figure><span class="hx-shade" aria-hidden="true"></span>'
                f'<span class="gx-slab" aria-hidden="true"></span><span class="gx-rail" aria-hidden="true"></span>{cap_html}'
                f'<div class="wrap hx-in"><div class="hx-copy"><span class="eyebrow">[ {kicker} ]</span><h1>{headline}</h1><p class="lede">{tagline}</p>'
                f'<div class="hx-cta">{main_btn}{call_link}</div></div></div>'
                f'<div class="wrap hx-bar"><ol style="--n:{len(bar_items) + (1 if rating else 0)}">{bar_lis}</ol></div></section>')
        ledger = price_band("garage", '<div class="pb-gauge" aria-hidden="true"><span></span></div>',
                            '<span class="pb-clip" aria-hidden="true"></span><span class="pb-stripe" aria-hidden="true"></span><span class="pb-tag">Job card</span>', 1, "Prices, up front")
        order = [picker("ptiles"), ledger, services("index"), steps("tabs"), reviews(), faq()]
    elif design == "groom":
        # Refs: Yes Chef Studio (subject on a bold colour shape), Casa Momo (split name), Gladeye (photos overlapping type),
        # Premotio (tilted cards).
        card = ph(1)
        card_html = (f'<figure class="gr-card">{img(card, "", True)}<figcaption>{esc(shop.get("card_caption", ""))}</figcaption></figure>') if card and len(photos) > 1 else ""
        sticker = f'<span class="gr-sticker">{esc(shop["sticker"])}</span>' if shop.get("sticker") else ""
        gr_rate = f'<p class="gr-rate"><b>{esc(rating)}</b><i>{stars}</i><span>{esc(rline)}</span></p>' if rating else ""
        hero = (f'<section class="hero gr"><div class="wrap gr-in"><div class="gr-copy"><span class="eyebrow">{kicker}</span><h1>{headline}</h1>'
                f'<p class="lede">{tagline}</p>{buttons}{gr_rate}</div>'
                f'<div class="gr-art"><span class="gr-shape" aria-hidden="true"></span><svg class="gr-swirl" viewBox="0 0 400 400" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="12" stroke-linecap="round">'
                f'<path d="M60 120c40-70 150-96 230-52s104 160 54 236-176 92-244 30"/><path d="M30 230c-6-90 64-176 164-190M350 150c34 80 10 176-64 220"/><path d="M110 370c50 24 120 22 170-6"/></g></svg>'
                f'<figure class="gr-blob">{img(ph(0), "", True)}</figure>{card_html}{sticker}</div></div></section>')
        paws = '<div class="pb-paws" aria-hidden="true">' + "".join('<svg viewBox="0 0 40 40"><ellipse cx="20" cy="27" rx="9" ry="7.5"/><circle cx="9" cy="15" r="4"/><circle cx="16" cy="9" r="4"/><circle cx="24" cy="9" r="4"/><circle cx="31" cy="15" r="4"/></svg>' for _ in range(5)) + "</div>"
        menu = price_band("groom", paws, '<span class="pb-bow" aria-hidden="true"><svg viewBox="0 0 40 40"><ellipse cx="20" cy="27" rx="9" ry="7.5"/><circle cx="9" cy="15" r="4"/><circle cx="16" cy="9" r="4"/><circle cx="24" cy="9" r="4"/><circle cx="31" cy="15" r="4"/></svg></span><span class="pb-tag">Menu</span>', 1, "The grooming menu")
        order = [menu, picker("ptiles"), checklist(), steps(), reviews(), faq()]
    elif design == "atelier":
        # Refs: PDA Architecture (name split across a full-bleed photo, a statement band under it, two colours),
        # Aonnoy Sengupta / Gladeye (roman headline with an italic accent), Likuid (work photos straight after).
        words = shop.get("split_name") or name.split()
        name_html = "".join(f"<span>{esc(w)}</span>" for w in words)
        call_link = f'<a class="at-link" href="{esc(call_url)}">or call <b>{esc(phone)}</b></a>' if call_url and first != call_url else ""
        at_rate = f'<p class="at-rate"><b>{esc(rating)}</b><i>{stars}</i><span>{esc(rline)}</span></p>' if rating else ""
        thumb = ph(1)
        thumb_html = f'<figure class="at-thumb">{img(thumb, "", True)}<figcaption>{esc(shop.get("thumb_caption", ""))}</figcaption></figure>' if thumb and len(photos) > 1 else ""
        hero = (f'<section class="hero at"><figure class="at-bg">{img(ph(0), "", True)}</figure><span class="at-shade" aria-hidden="true"></span>'
                f'<span class="at-k">{kicker}</span><div class="at-name" aria-hidden="true">{name_html}</div></section>'
                f'<section class="at-band"><div class="wrap at-band-in">{thumb_html}<div class="at-copy"><h1>{headline}</h1>'
                f'<p class="lede">{tagline}</p><div class="at-cta">{main_btn}{call_link}</div>{at_rate}</div></div></section>')
        ticket = price_band("atelier", '<div class="pb-tape" aria-hidden="true"></div>',
                            '<span class="pb-hole" aria-hidden="true"></span><span class="pb-string" aria-hidden="true"></span>', 1)
        order = [services("index"), photostrip(photos[2:5] or photos[1:4], img, "at-strip"), ticket, steps(), reviews(), faq()]
    elif design == "cobbler":
        # Refs: Garcy Studio (tilted photo cards scattered like a moodboard around one centred line),
        # Premotio (floating tilted cards), Kiss Branding (one bold colour field).
        caps = shop.get("card_captions", [])
        cards = "".join(f'<figure class="cb-card c{i}">{img(p, "", True)}' + (f'<figcaption>{esc(caps[i])}</figcaption>' if i < len(caps) and caps[i] else "") + "</figure>"
                        for i, p in enumerate(photos[:4]))
        call_link = f'<a class="cb-link" href="{esc(call_url)}">or call <b>{esc(phone)}</b></a>' if call_url and first != call_url else ""
        cb_rate = f'<p class="cb-rate"><b>{esc(rating)}</b><i>{stars}</i><span>{esc(rline)}</span></p>' if rating else ""
        hero = (f'<section class="hero cb"><div class="cb-cards" aria-hidden="true">{cards}</div><div class="wrap cb-in"><div class="cb-copy">'
                f'<span class="eyebrow">{kicker}</span><h1>{headline}</h1><p class="lede">{tagline}</p><div class="cb-cta">{main_btn}{call_link}</div>{cb_rate}</div></div></section>')
        lace = "".join(f'<path d="M{20 + 40 * k} 14L{60 + 40 * k} 66M{20 + 40 * k} 66L{60 + 40 * k} 14"/>' for k in range(5))
        eyes = "".join(f'<circle cx="{20 + 40 * k}" cy="14" r="6"/><circle cx="{20 + 40 * k}" cy="66" r="6"/>' for k in range(6))
        cbq = price_band("cobbler", f'<svg class="pb-laces" viewBox="0 0 240 80" aria-hidden="true"><g class="l">{lace}</g><g class="e">{eyes}</g></svg>',
                         '<span class="pb-stub" aria-hidden="true"><b>Repair ticket</b><i></i></span>', 1)
        order = [picker("ptiles"), services(), cbq, steps(), reviews(), faq()]
    elif design == "framer":
        # Refs (Squarespace showcase): Little Ripper (facts in the header strip), Frankly Good Coffee (round stickers with
        # real facts on the hero), Xanadu and Camptown (hand-drawn objects as the menu), Bathhouse (hours as an arc),
        # Hotel Weekend (an underlined text link as the second action).
        frames = "".join(f'<figure class="fr-f f{i}"><span class="fr-nail" aria-hidden="true"></span><span class="fr-mat">{img(p, "", True)}</span></figure>'
                         for i, p in enumerate(photos[:3]))
        stickers = "".join(f'<span class="fr-st s{i}">{esc(t)}</span>' for i, t in enumerate(shop.get("stickers", [])[:2]))
        call_link = f'<a class="fr-link" href="{esc(call_url)}">or call <b>{esc(phone)}</b></a>' if call_url and first != call_url else ""
        fr_rate = f'<p class="fr-rate"><b>{esc(rating)}</b><i>{stars}</i><span>{esc(rline)}</span></p>' if rating else ""
        hero = (facts_strip() + f'<section class="hero fr"><div class="wrap fr-in"><div class="fr-copy"><span class="eyebrow">{kicker}</span><h1>{headline}</h1>'
                f'<p class="lede">{tagline}</p><div class="fr-cta">{main_btn}{call_link}</div>{fr_rate}</div>'
                f'<div class="fr-wall" aria-hidden="true">{frames}{stickers}</div></div></section>')
        def frame_price():
            # Prices as a framed order slip hung on a dimmed gallery wall, with moulding corner samples beside it.
            qc = shop.get("quote_card")
            tables = shop.get("price_tables", [])
            if not qc and not tables:
                return ""
            bg = photos[shop.get("prices_photo", 1 if len(photos) > 1 else 0)] if photos else None
            if tables:
                inner = "".join(f'<div class="fp-t"><h3>{esc(t["title"])}</h3><ul>' + "".join(f'<li><span>{esc(r[0])}</span><i></i><b>{esc(r[-1])}</b></li>' for r in t["rows"]) + "</ul>"
                                + (f'<p class="pn">{esc(t["note"])}</p>' if t.get("note") else "") + "</div>" for t in tables[:2])
            else:
                inner = ('<p class="fp-l">Tell us these and we will give you a price:</p><ol class="fp-ol">'
                         + "".join(f'<li><span class="n">{n + 1}</span><b>{esc(t)}</b><i aria-hidden="true"></i></li>' for n, t in enumerate(qc.get("items", [])[:4])) + "</ol>")
            btn = f'<a class="btn btn-1" href="{esc(first)}">{main_icon}{esc((qc or {}).get("button", main_label))}</a>' if first else ""
            dims = ('<svg class="fp-dim" viewBox="0 0 120 96" aria-hidden="true"><rect x="22" y="12" width="76" height="62" rx="1"/><rect class="m" x="32" y="22" width="56" height="42"/>'
                    '<path class="a" d="M22 86h76M22 82v8M98 82v8M108 12v62M104 12h8M104 74h8"/><text x="60" y="95">W</text><text x="116" y="47">H</text></svg>')
            intro = f'<p class="fp-i">{esc(shop["prices_intro"])}</p>' if shop.get("prices_intro") else ""
            title = esc((qc or {}).get("title", "Ask for a price")) if qc else esc(shop.get("prices_title", "Prices"))
            return (f'<section class="sec fp" id="prices"><figure class="fp-bg">{img(bg)}</figure><div class="wrap fp-in">'
                    f'<div class="fp-copy"><span class="eyebrow">{esc(shop.get("prices_title", "Prices"))}</span><h2>{title}</h2>{intro}'
                    '<div class="fp-cs" aria-hidden="true"><i class="c0"></i><i class="c1"></i><i class="c2"></i><i class="c3"></i></div></div>'
                    f'<div class="fp-frame"><span class="fr-nail" aria-hidden="true"></span><div class="fp-mat"><div class="fp-ruler" aria-hidden="true"></div>'
                    f'<div class="fp-body">{dims}<div class="fp-list">{inner}</div></div>{btn}</div></div></div></section>')

        frp = frame_price()
        order = [objects("What are you framing?"), services("labels"), frp, steps(), hours_arc(), reviews(), faq()]
    elif design == "upholster":
        # Refs (Squarespace showcase): Stretch Squared (a small two-line label ending in a dash), Frankly Good Coffee
        # (one marquee band), Camptown (hand-drawn objects as the menu), Breathpod (a timeline of what happens next),
        # Little Ripper (facts in the header strip).
        label = "<br>".join(esc(x) for x in (shop.get("hero_label") or [shop.get("hero_kicker") or shop.get("category", "")]))
        sw = shop.get("swatches") or ["#c8643b", "#d9a441", "#6f8a7a", "#3d5a80", "#e8dcc8"]
        swatches = "".join(f'<i style="--c:{esc(c)}"></i>' for c in sw[:5])
        call_link = f'<a class="up-link" href="{esc(call_url)}">or call <b>{esc(phone)}</b></a>' if call_url and first != call_url else ""
        up_rate = f'<p class="up-rate"><b>{esc(rating)}</b><i>{stars}</i><span>{esc(rline)}</span></p>' if rating else ""
        cap = f'<span>{esc(shop["swatch_caption"])}</span>' if shop.get("swatch_caption") else ""
        hero = (facts_strip() + f'<section class="hero up"><div class="up-copy"><span class="up-label">{label}</span><h1>{headline}</h1><p class="lede">{tagline}</p>'
                f'<div class="up-cta">{main_btn}{call_link}</div>{up_rate}</div>'
                f'<figure class="up-ph">{img(ph(0), "", True)}<div class="up-sw" aria-hidden="true"><div class="sw">{swatches}</div>{cap}</div></figure></section>'
                + marquee([c["title"] for c in shop.get("service_cards", [])], "✳"))
        sws = "".join(f'<i class="s{i}"></i>' for i in range(5))
        upp = price_band("upholster", f'<div class="pb-sw" aria-hidden="true">{sws}</div>',
                         '<span class="pb-measure" aria-hidden="true"></span>', 1)
        order = [objects("What needs redoing?"), services(), upp, steps("tl"), reviews(), faq()]
    elif design == "tuner":
        # Refs (piano round, docs/references.md in the leads repo): Steinway (a full-bleed photo of a piano in a room),
        # Bösendorfer (services as alternating photo rows), Lindeblad (the piano explained part by part),
        # Marcus Hübner (a dark photo band), Period Piano (one big customer quote). Kept from the Squarespace round:
        # facts strip, hours arc, timeline, one band of keys.
        call_link = f'<a class="tn-link" href="{esc(call_url)}">or call <b>{esc(phone)}</b></a>' if call_url and first != call_url else ""
        tn_rate = f'<p class="tn-rate"><b>{esc(rating)}</b><i>{stars}</i><span>{esc(rline)}</span></p>' if rating else ""
        stickers = "".join(f'<span class="tn-st s{i}">{esc(t)}</span>' for i, t in enumerate(shop.get("stickers", [])[:2]))
        hero = (facts_strip() + f'<section class="hero tn"><figure class="tn-bg">{img(ph(0), "", True)}</figure><div class="wrap tn-in"><div class="tn-copy">'
                f'<span class="eyebrow">{kicker}</span><h1>{headline}</h1><p class="lede">{tagline}</p><div class="tn-cta">{main_btn}{call_link}</div>{tn_rate}</div>'
                f'<div class="tn-sts" aria-hidden="true">{stickers}</div></div><div class="tn-keys" aria-hidden="true"></div></section>')

        def anatomy():
            parts = [pt for pt in shop.get("parts", []) if pt.get("at") in TN_SPOTS][:5]
            if not parts:
                return ""
            spots = "".join(f'<g class="spot"><circle cx="{TN_SPOTS[pt["at"]][0]}" cy="{TN_SPOTS[pt["at"]][1]}" r="15"/><text x="{TN_SPOTS[pt["at"]][0]}" y="{TN_SPOTS[pt["at"]][1] + 5}">{n + 1}</text></g>'
                            for n, pt in enumerate(parts))
            lis = "".join(f'<li><span class="n">{n + 1}</span><div><h3>{esc(pt["name"])}</h3><p>{esc(pt.get("text", ""))}</p></div></li>' for n, pt in enumerate(parts))
            note = f'<p>{esc(shop["parts_intro"])}</p>' if shop.get("parts_intro") else ""
            return (f'<section class="sec tn-anat" id="inside"><div class="wrap"><div class="head2"><h2>{esc(shop.get("parts_title", "Inside your piano"))}</h2>{note}</div>'
                    f'<div class="tn-anat-in"><svg class="tn-svg" viewBox="0 0 560 430" role="img" aria-label="Drawing of a grand piano seen from above, with the parts numbered">{TN_PIANO}{spots}</svg>'
                    f'<ol class="tn-parts">{lis}</ol></div></div></section>')

        def svc_rows():
            cards = shop.get("service_cards", [])
            if not cards:
                return ""
            rows = "".join(f'<div class="tn-row{" r" if n % 2 else ""}"><figure>{img(photos[(n + 1) % len(photos)] if photos else None)}</figure>'
                           f'<div class="tn-rt"><span class="tn-n">{n + 1:02d}</span><h3>{esc(c["title"])}</h3><p>{esc(c.get("text", ""))}</p></div></div>' for n, c in enumerate(cards[:4]))
            return (f'<section class="sec tn-svc" id="services"><div class="wrap"><div class="head2"><h2>{esc(shop.get("services_title", "What we do"))}</h2></div>{rows}</div></section>')

        def price_band():
            qc = shop.get("quote_card")
            if not qc:
                return ""
            roman = ["I", "II", "III", "IV", "V"]
            items = "".join(f'<li><span class="rn">{roman[n]}</span><b>{esc(t)}</b><i aria-hidden="true"></i><span class="nt" aria-hidden="true">♪</span></li>' for n, t in enumerate(qc.get("items", [])[:5]))
            bg = photos[shop.get("prices_photo", len(photos) - 1)] if photos else None
            btn = f'<a class="btn btn-1" href="{esc(first)}">{main_icon}{esc(qc.get("button", main_label))}</a>' if first else ""
            intro = f'<p class="tn-pi">{esc(shop["prices_intro"])}</p>' if shop.get("prices_intro") else ""
            return (f'<section class="sec tn-pr" id="prices"><figure class="tn-pr-bg">{img(bg)}</figure><div class="wrap tn-pr-in"><div class="tn-prog">'
                    f'<span class="eyebrow">{esc(shop.get("prices_title", "Prices"))}</span><h2>{esc(qc.get("title", "Ask for a price"))}</h2>{intro}'
                    f'<p class="tn-pl">Tell us these and we will give you a price:</p><ol>{items}</ol>{btn}</div></div></section>')

        def big_quote():
            rv = shop.get("reviews", [])
            if not rv:
                return ""
            cite = lambda r: esc(r.get("cite") or (r["author"] + ", on " + r.get("source", source)))
            st_ = lambda r: (f'<div class="stars" aria-label="{esc(r["stars"])} out of 5">{H.stars(r["stars"])}</div>' if r.get("stars") else "")
            rest = "".join(f'<figure class="tn-q2">{st_(r)}<blockquote>“{esc(r["text"])}”</blockquote><cite>{cite(r)}</cite></figure>' for r in rv[1:3])
            big = (f'<div class="tn-score"><b>{esc(rating)}</b><span>{stars}</span><small>{esc(rline)}</small></div>' if rating else "")
            return (f'<section class="sec tn-rev" id="reviews"><div class="wrap"><span class="eyebrow">{esc(shop.get("reviews_title", "What customers say"))}</span>'
                    f'<figure class="tn-q1">{st_(rv[0])}<blockquote>“{esc(rv[0]["text"])}”</blockquote><cite>{cite(rv[0])}</cite></figure>'
                    f'<div class="tn-qs">{rest}{big}</div></div></section>')

        order = [objects("What does your piano need?"), anatomy(), svc_rows(), price_band(), steps("tl"), hours_arc(), big_quote(), faq()]
    elif design == "studio":
        mosaic = "".join(f'<figure class="m m{i}">{img(p, "", True)}</figure>' for i, p in enumerate(photos[:4]))
        hero = (f'<section class="hero"><div class="wrap hero-in"><div class="copy"><span class="eyebrow">{kicker}</span><h1>{headline}</h1>'
                f'<p class="lede">{tagline}</p>{buttons}<p id="status-top" class="status-hero">{chips_html}</p></div><div class="mosaic">{mosaic}<span class="sticker-r">{esc(shop.get("sticker", "Walk-ins welcome"))}</span></div></div></section>'
                + marquee([i["name"] for i in shop.get("items", [])], "✂"))
        order = [menu_board(), team(), photostrip(photos[4:7] or photos[1:4], img, "film"), reviews(), faq()]
    else:  # poster
        hero = (f'<section class="hero"><div class="wrap hero-in"><div class="copy"><span class="eyebrow">{kicker}</span><h1>{headline}</h1>'
                f'<p class="lede">{tagline}</p>{buttons}<div class="chips">{chips_html}</div></div>'
                f'<div class="plate">{img(ph(0), "", True)}<span class="sticker st1">{esc(shop.get("sticker", "Signature"))}</span>'
                f'<span class="scribble">{esc(shop.get("scribble", "slurp-worthy!"))}</span></div></div></section>'
                + marquee([i["name"] for i in shop.get("items", [])], "★"))
        order = [dish_cards(), menu_board(), photostrip(photos[1:4], img, "tilt"), reviews(), faq()]

    nav = []
    for sid, label in (("pick", None), ("services", "Services"), ("dishes", shop.get("picks_nav")), ("menu", shop.get("items_title", "Menu")), ("team", "Team"), ("how", "How it works"),
                       ("included", "What's included"), ("prices", "Prices"), ("reviews", "Reviews"), ("faq", "FAQ"), ("contact", "Contact")):
        if label and any(f'id="{sid}"' in s for s in order + [contact]):
            nav.append(f'<a href="#{sid}">{esc(label)}</a>')
    pill = f'<a class="pill" href="{esc(first)}">{main_icon}{esc(wa_show if first == wa_url else phone if first == call_url else "Email")}</a>' if first else ""
    bar = [f'<a class="b1" href="{esc(first)}">{main_icon}{"WhatsApp" if first == wa_url else "Call" if first == call_url else "Email"}</a>'] if first else []
    if call_url and first != call_url:
        bar.append(f'<a href="{esc(call_url)}">{H.ICONS["call"]}Call</a>')
    bar.append(f'<a href="{esc(map_url)}" target="_blank" rel="noopener">{H.ICONS["pin"]}Directions</a>')

    stock = any(p.get("url") for p in photos)
    credit = " · Some photos are stock photos from Pexels." if stock else ""
    robots = '<meta name="robots" content="noindex, nofollow">' if preview else ""
    banner = (f'<div class="preview">{esc(shop.get("banner_text") or f"Preview made for {name} by Heartland Web. Not live yet.")}</div>' if preview else "")
    title = esc(f"{name} | {shop['category']}" + (f" in {shop['area']}" if shop.get("area") else ""))
    # Footer (Dec 2026, after details.so inspo: Arboresens, LORD): a closing invitation, contacts, and the shop's name set huge across the bottom.
    fw = shop.get("footer_word") or short
    fsz = min(22.0, round(160 / max(5, len(fw)), 2))
    f_lines = "".join(f'<a href="{esc(u)}">{esc(t)}</a>' for u, t in ((call_url, phone), (wa_url, ("WhatsApp " + wa_show) if wa_show else ""), (mail_url, shop.get("email", ""))) if u and t)
    f_go = f'<a class="ft-go" href="{esc(first)}">{esc(main_label)} <i aria-hidden="true">→</i></a>' if first else ""
    f_addr = "<br>".join(esc(p.strip()) for p in shop["address"].split(","))
    foot_html = (f'<footer class="foot"><div class="wrap ft-in"><div class="ft-a"><b>{esc(name)}</b><span>{f_addr}</span></div>'
                 f'<div class="ft-c"><p class="ft-k">{esc(shop.get("foot_title") or "Ready when you are.")}</p>{f_go}</div>'
                 f'<div class="ft-b">{f_lines}</div></div>'
                 f'<div class="wrap ft-meta"><span>Website by Heartland Web{esc(credit)}</span></div>'
                 f'<div class="ft-word" aria-hidden="true" style="--fz:{fsz}vw">{esc(fw)}</div></footer>')
    hours_script = H.HOURS_SCRIPT.replace("__HOURS__", hours_json)
    if 'class="sec steps tabs' in "".join(order):
        hours_script += STEP_TABS_SCRIPT
    if design in ("framer", "upholster", "tuner"):
        hours_script += ARC_SCRIPT.replace("__HOURS__", hours_json)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title><meta name="description" content="{esc(shop.get("description") or shop.get("tagline") or name)}">{robots}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{FONTS[design]}&display=swap" rel="stylesheet">
<style>{BASE_CSS}{THEMES[design]}{OBJ_CSS if use3d else ''}{PHOTO_CSS}</style></head>
<body class="d-{design}">{banner}
<header class="top"><div class="wrap"><a class="brand" href="#">{esc(shop.get("brand") or name)}</a><nav aria-label="Sections">{"".join(nav)}</nav>{pill}</div></header>
<main>{hero}{"".join(order)}{contact}</main>
{foot_html}
<nav class="bar" aria-label="Quick contact">{"".join(bar)}</nav>
{hours_script}
</body></html>"""


def photostrip(ps, img, cls=""):
    ps = [p for p in ps if p]
    if not ps:
        return ""
    figs = "".join(f'<figure>{img(p, "", True)}</figure>' for p in ps)
    return f'<section class="strip {cls}" aria-label="Photos"><div class="wrap"><div class="strip-in" style="--n:{len(ps)}">{figs}</div></div></section>'



# 3D object icons, presented the Airbnb way: free-standing, same size, soft ground shadow. Overrides theme circles.
OBJ_CSS = r"""
.ic.obj{background:none!important;padding:0!important;border:0!important;border-radius:0!important;box-shadow:none!important;width:var(--obj,64px)!important;height:var(--obj,64px)!important;position:relative;flex:none;display:block}
.ic.obj .i3{position:relative;z-index:1;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 8px 10px rgba(0,0,0,.16))}
.ic.obj::after{content:"";position:absolute;left:16%;right:16%;bottom:-5px;height:9px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.2),rgba(0,0,0,0))}
.tiles .ic.obj,.stickers .ic.obj,.chunky .ic.obj{--obj:64px}.round .ic.obj{--obj:76px;margin:0 auto 6px}
.svc-card .ic.obj{--obj:76px;margin-bottom:22px}.chk .ic.obj{--obj:60px;margin-bottom:16px}
a:hover .ic.obj .i3{transform:translateY(-3px) rotate(-4deg);transition:transform .25s}
"""

# Photo-led cards (how Urban Company, Airbnb and Thumbtack show services) and a crisp line set for small UI icons.
STEP_TABS_SCRIPT = """<script>
document.querySelectorAll('.steps.tabs').forEach(function(sec){
  var t=[].slice.call(sec.querySelectorAll('.st-t')), p=sec.querySelectorAll('.st-p');
  function go(i){t.forEach(function(b,k){b.classList.toggle('on',k===i);b.setAttribute('aria-selected',k===i?'true':'false');});
    p.forEach(function(x,k){x.classList.toggle('on',k===i);});}
  t.forEach(function(b,k){b.addEventListener('click',function(){go(k);});
    b.querySelector('i').addEventListener('animationend',function(){go((k+1)%t.length);});});
});
</script>"""

PHOTO_CSS = r"""
/* steps as tabs over a photo (Motive, via details.so) */
.sec.steps.tabs{background:var(--paper);color:var(--ink)}
.st-card{position:relative;border-radius:var(--r,20px);overflow:hidden;min-height:540px;display:flex;background:#151515}
.st-bg{position:absolute;inset:0;margin:0}.st-bg img{width:100%;height:100%;object-fit:cover;display:block}
.st-glass{position:relative;width:min(500px,100%);margin:14px;padding:clamp(26px,3vw,38px);border-radius:max(4px,calc(var(--r,20px) - 6px));background:rgba(16,16,18,.66);
backdrop-filter:blur(18px) saturate(1.1);-webkit-backdrop-filter:blur(18px) saturate(1.1);color:#fff;display:flex;flex-direction:column;gap:20px}
.st-k{font-family:var(--mono,ui-monospace,monospace);font-size:12px;letter-spacing:.14em;text-transform:uppercase;opacity:.75}
.st-glass h2{color:#fff;margin:0 0 auto;font-size:clamp(34px,3.8vw,52px);line-height:1}
.st-tabs{display:flex;gap:6px;margin-top:28px}
.st-t{flex:1;background:none;border:0;color:#fff;opacity:.55;font:inherit;font-size:13px;font-weight:600;text-align:left;padding:0 0 12px;position:relative;cursor:pointer;transition:opacity .2s}
.st-t span{font-family:var(--mono,ui-monospace,monospace);font-size:11px;opacity:.8;margin-right:2px}
.st-t::after{content:"";position:absolute;left:0;right:0;bottom:0;height:2px;background:rgba(255,255,255,.22)}
.st-t i{position:absolute;left:0;bottom:0;height:2px;width:0;background:var(--st-acc,#fff);z-index:1}
.st-t.on{opacity:1}.st-t.on i{animation:stfill 5s linear forwards}.st-card:hover .st-t.on i{animation-play-state:paused}
@keyframes stfill{to{width:100%}}
.st-p{display:none}.st-p.on{display:block;animation:stin .45s ease}
@keyframes stin{from{opacity:0;transform:translateY(8px)}}
.st-n{font-family:var(--mono,ui-monospace,monospace);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--st-acc,#fff)}
.st-p h3{color:#fff;font-size:clamp(24px,2.4vw,30px);margin:6px 0 8px}.st-p p{margin:0;opacity:.8;font-size:17px}
@media (prefers-reduced-motion:reduce){.st-t.on i{animation:none;width:100%}}
@media (max-width:820px){.st-card{flex-direction:column;min-height:0}.st-bg{position:relative;height:220px}.st-glass{margin:-40px 12px 12px;width:auto}
.st-tabs{flex-direction:column;gap:0}.st-t{padding:12px 0;font-size:15px}}
/* services as big colour cards (after LORD, via details.so). The sticky stacking was taken out on 19 Dec: with three short cards it looked broken mid-scroll. */
.sk-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.svc-card.sk{position:relative;display:flex;flex-direction:column;gap:14px;margin:0;padding:clamp(28px,3vw,40px);border-radius:var(--r,24px);color:var(--ink);border:0;box-shadow:none;transition:transform .25s}
.svc-card.sk:hover{transform:translateY(-6px) rotate(-.6deg)}
.svc-card.sk .sk-n{font-family:var(--head);font-weight:700;font-size:clamp(48px,4.4vw,64px);line-height:.9;opacity:.9}
.svc-card.sk h3{font-size:clamp(28px,2.6vw,36px);line-height:1.05;margin:0 0 8px}.svc-card.sk p{font-size:18px;opacity:.85;margin:0}
.svc-card.sk .dur{margin-top:16px;background:rgba(255,255,255,.65)}
.sk-ph{position:relative;display:block;aspect-ratio:3/2;margin:calc(-1 * clamp(14px,1.4vw,22px)) calc(-1 * clamp(14px,1.4vw,22px)) 4px;border-radius:max(8px,calc(var(--r,24px) - 12px));overflow:hidden}
.sk-ph img{width:100%;height:100%;object-fit:cover;display:block}
.svc-card.sk .sk-ph .sk-n{position:absolute;left:14px;bottom:12px;padding:7px 14px 5px;border-radius:999px;font-size:22px;line-height:1;background:var(--skc,#fff);color:var(--ink);opacity:1}
.sk0{--skc:var(--mint,#e9e3d8)}.sk1{--skc:var(--pink,#f3d7c8)}.sk2{--skc:var(--lav,#dfe3ea)}.sk3{--skc:var(--sun,#efe2b8)}
.sk0{background:var(--mint,#e9e3d8)}.sk1{background:var(--pink,#f3d7c8)}.sk2{background:var(--lav,#dfe3ea)}.sk3{background:var(--sun,#efe2b8)}

.hx{position:relative;overflow:hidden;isolation:isolate;padding:0!important;background:none}
.hx .hx-bg{position:absolute;inset:0;margin:0;z-index:-2}.hx .hx-bg img{width:100%;height:100%;object-fit:cover}
.hx .hx-shade{position:absolute;inset:0;z-index:-1}
.hx .hx-copy{max-width:760px}
.hx h1{font-size:clamp(58px,8.6vw,132px);line-height:.88;letter-spacing:-.05em;margin:20px 0 24px}
.hx .lede{font-size:clamp(17px,1.45vw,21px);max-width:520px;margin:0 0 32px;opacity:1}
.hx .eyebrow{display:inline-flex;align-items:center;gap:10px;font-size:13px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;background:none;box-shadow:none;padding:0}
.hx .eyebrow i{width:9px;height:9px;border-radius:50%}
.hx-cta{display:flex;align-items:center;gap:26px;flex-wrap:wrap}
.hx-cta .btn-1{padding:19px 32px;font-size:18px}
.hx-link{text-decoration:none;font-size:16.5px;padding-bottom:3px;border-bottom:1.5px solid currentColor}.hx-link b{font-weight:800}
.hx-bar ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n,3),minmax(0,1fr))}
.hx-bar li{display:grid;grid-template-columns:auto 1fr;column-gap:14px;row-gap:2px;padding:20px 24px 0 0}
.hx-bar li>span{grid-row:1/span 2;font-size:12px;font-weight:800;letter-spacing:.12em;padding-top:5px;opacity:.65}
.hx-bar b{font-size:18px;line-height:1.2}.hx-bar b i{font-style:normal;color:#ffc53d;letter-spacing:1px;font-size:15px}.hx-bar small{font-size:14px;opacity:.75}
@media (max-width:560px){.hx h1{font-size:clamp(46px,13.5vw,66px)}.hx-cta{gap:18px}.hx-bar ol{grid-template-columns:1fr}.hx-bar li{padding-top:14px}}

/* Hero badges: one component on every look. Each sizes to its content, same height, even padding, icon and text centred. */
.chips{align-items:center}
.chip{grid-template-columns:auto;grid-auto-rows:auto;align-content:center;row-gap:2px;min-height:62px;line-height:1.25;flex:0 0 auto;padding:10px 20px}
.chip b{font-size:16px;line-height:1.2}.chip small{font-size:13px;line-height:1.25}
.chip.has-i,.chip.chip-rate{grid-template-columns:auto auto;column-gap:12px;align-items:center;padding:8px 20px 8px 8px}
.chip.has-i b,.chip.has-i small,.chip.chip-rate i,.chip.chip-rate small{grid-column:2}
.chip.has-i b,.chip.chip-rate i{align-self:end}.chip.has-i small,.chip.chip-rate small{align-self:start}
.chip .chip-i,.chip.chip-rate b{grid-column:1;grid-row:1/span 2;width:46px;height:46px;border-radius:50%;display:grid;place-items:center}
.chip.chip-rate b{background:var(--disc,#111);color:var(--disc-ink,#fff);font-size:17px;font-weight:800;letter-spacing:-.01em}
.chip.chip-rate i{font-style:normal;font-size:14px;letter-spacing:2px;line-height:1}
.chip .chip-i.ln{background:var(--ico-bg,#eee);color:var(--ico,#111)}.chip .chip-i.ln svg{width:24px;height:24px}
.d-frost{--disc:#fff;--disc-ink:#062246;--ico-bg:rgba(255,255,255,.16);--ico:#fff}
.d-hazard{--disc:#ffd400;--disc-ink:#0f2418;--ico-bg:#ffd400;--ico:#0f2418}
.d-bubble{--disc:#2b2140;--disc-ink:#fff;--ico-bg:#ffe3ec;--ico:#e0527f}
.d-route{--disc:#1a1206;--disc-ink:#fff;--ico-bg:#1a1206;--ico:#fff}
.d-hotline{--disc:#00e5ff;--disc-ink:#0a1230;--ico-bg:#00e5ff;--ico:#0a1230}
.d-studio{--disc:#d9a44a;--disc-ink:#111;--ico-bg:#ffffff14;--ico:#d9a44a}
.d-copper{--disc:#0f3d3c;--disc-ink:#fff;--ico-bg:#f3dccd;--ico:#c4602f}
.d-poster{--disc:#2a0d00;--disc-ink:#fff;--ico-bg:#ffc933;--ico:#2a0d00}
@media(max-width:560px){.chips{gap:8px}.chip{min-height:56px}.chip.has-i,.chip.chip-rate{padding:6px 16px 6px 6px}.chip .chip-i,.chip.chip-rate b{width:42px;height:42px}}
.ptiles{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.ptiles.c4{grid-template-columns:repeat(4,1fr)}.ptiles.c4 li a{aspect-ratio:3/4}
.ptiles li a{position:relative;display:block;border-radius:var(--r,20px);overflow:hidden;aspect-ratio:4/3;color:#fff;text-decoration:none;box-shadow:0 14px 30px rgba(0,0,0,.12);isolation:isolate}
.ptiles .pt-img,.ptiles .pt-img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s}
.ptiles li a::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.62));z-index:0}
.ptiles .t{position:absolute;left:20px;bottom:18px;right:64px;z-index:1;font-family:var(--head);font-weight:700;font-size:clamp(19px,2vw,24px);line-height:1.1;text-align:left}
.ptiles .go{position:absolute;right:16px;bottom:14px;z-index:1;display:grid!important;place-items:center;width:40px;height:40px;border-radius:50%;background:#fff;color:#111;font-weight:800;transition:transform .2s}
.ptiles li a:hover .pt-img img{transform:scale(1.06)}.ptiles li a:hover .go{transform:translateX(3px)}
.svc-card.has-ph{padding:0!important;overflow:hidden;display:flex;flex-direction:column}.svc-ph{display:block;aspect-ratio:3/2;overflow:hidden}.svc-ph img{width:100%;height:100%;object-fit:cover;display:block}
.svc-card.has-ph .svc-tx{padding:24px 28px 28px}
.d-bubble .chk .ic{width:54px;height:54px;padding:14px;border-radius:18px;background:#fff;color:#e0527f;box-shadow:0 8px 18px rgba(43,33,64,.08);margin-bottom:16px}
.d-bubble .chip .chip-i.ln{background:#ffe3ec;color:#e0527f}.d-bubble .ptiles li a{border:6px solid #fff;box-shadow:0 16px 34px rgba(43,33,64,.14)}
.d-bubble .svc-card.has-ph{background:#3a2e56}.d-bubble .svc-ph{margin:10px 10px 0;border-radius:24px}
@media(max-width:820px){.ptiles,.ptiles.c4{grid-template-columns:1fr 1fr;gap:12px}.ptiles .t{left:14px;bottom:12px;right:52px;font-size:17px}.ptiles .go{width:32px;height:32px;right:10px;bottom:10px}}
"""

THEMES = {
# ---------------------------------------------------------------- aircon: Frost
"frost": r"""
:root{--paper:#eef6ff;--ink:#062246;--line:rgba(6,34,70,.14);--head:"Outfit",sans-serif;--body:"Outfit",sans-serif;--a:#00b4ff;--a2:#6ef3ff;--deep:#03142c;--r:26px}
.top{background:rgba(238,246,255,.85)}.top .pill,.bar .b1{background:var(--a);color:#fff}.bar{background:#fff}
h1{font-weight:800;font-size:clamp(48px,7.4vw,96px);letter-spacing:-.035em}h2{font-weight:800}
.hero{color:#fff;overflow:hidden;background:var(--deep)}
.hero .bg{position:absolute;inset:0}.hero .bgimg{width:100%;height:100%;object-fit:cover;opacity:.8}
.d-frost h1 mark{background:linear-gradient(90deg,var(--a2),#fff);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero .bg::after{content:"";position:absolute;inset:0;background:linear-gradient(110deg,#03142cf2 15%,#0059b3b3 55%,#00b4ff55 100%)}
.hero-in{position:relative;display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center;padding:clamp(70px,10vw,130px) clamp(18px,4vw,40px)}
.hero .eyebrow{color:var(--a2)}.hero .lede{font-size:20px;max-width:540px;opacity:.9;margin:22px 0 30px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn-1{background:linear-gradient(135deg,var(--a2),var(--a));color:#03142c;box-shadow:0 12px 30px #00b4ff66}
.btn-2,.btn-3{background:rgba(255,255,255,.12);color:#fff;border:1.5px solid rgba(255,255,255,.4)}
.contact-sec .btn-1{color:#03142c}
.chips{display:flex;gap:12px;margin-top:36px;flex-wrap:wrap}.chip{display:grid;padding:12px 18px;border-radius:18px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25);backdrop-filter:blur(8px)}
.chip b{font-size:18px}.chip i{font-style:normal;color:#ffd84d;letter-spacing:1px}.chip small{opacity:.8}
.side{position:relative}.temp{position:absolute;top:-104px;right:-20px;width:136px;height:136px;border-radius:50%;background:#fff;color:var(--deep);
 display:grid;place-content:center;text-align:center;transform:rotate(10deg);box-shadow:0 20px 40px #0006;z-index:2}
.temp b{font-size:54px;line-height:1;font-weight:800;color:var(--a)}.temp span{font-weight:700;font-size:13px;text-transform:uppercase;letter-spacing:.1em}
.glass .price-card{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.3);backdrop-filter:blur(14px);border-radius:var(--r);padding:30px;color:#fff}
.price-card h3{font-size:24px;margin-bottom:14px}.price-card ul{list-style:none;margin:0;padding:0}
.price-card li{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px dashed rgba(255,255,255,.3);font-size:17px}.price-card li b{font-size:22px}
.pn{font-size:13px;opacity:.75;margin:12px 0 0}
.marquee{background:var(--a);color:#03142c;font-weight:800;font-size:22px;padding:16px 0;text-transform:uppercase;letter-spacing:.04em}
.tiles li a{display:flex;align-items:center;gap:16px;padding:22px;border-radius:var(--r);background:#fff;box-shadow:0 10px 30px rgba(6,34,70,.08);transition:transform .2s}
.tiles li a:hover{transform:translateY(-4px)}.tiles .ic{width:52px;height:52px;padding:12px;border-radius:16px;background:linear-gradient(135deg,var(--a2),var(--a));color:#03142c;flex:none}
.tiles .t{font-weight:700;font-size:18px;flex:1}.tiles .go{color:var(--a);font-weight:800}
.svc{background:var(--deep);color:#fff}.svc-card{padding:30px;border-radius:var(--r);background:linear-gradient(160deg,#0b3366,#06203f);border:1px solid #ffffff22}
.svc-card .ic{display:block;width:46px;height:46px;color:var(--a2);margin-bottom:18px}.svc-card h3{font-size:24px}.svc-card p{opacity:.8}
.dur{display:inline-block;margin-top:8px;padding:5px 12px;border-radius:999px;background:var(--a);color:#03142c;font-weight:700;font-size:13px}
.chk{background:#fff;border-radius:var(--r);padding:28px;box-shadow:0 10px 30px rgba(6,34,70,.08)}.chk .ic{display:block;width:40px;height:40px;color:var(--a);margin-bottom:12px}
.chk h3{font-size:22px}.checks svg{color:var(--a)}
.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:20px}.num{display:grid;place-items:center;width:54px;height:54px;border-radius:50%;background:var(--a);color:#fff;font-weight:800;font-size:22px;margin-bottom:14px}
.reviews{background:linear-gradient(180deg,#eef6ff,#d9ecff)}.rev{background:#fff}.rev .stars{color:#ffb400}
.bigscore{display:grid;justify-items:end}.bigscore b{font-size:72px;line-height:1;color:var(--a)}.bigscore span{color:#ffb400;letter-spacing:2px}
.faq .narrow,.narrow{max-width:860px}
.contact-sec{background:var(--deep);color:#fff}.contact-sec .lines li{border-color:#ffffff22}.card-place{background:#fff;color:var(--ink)}
.foot{background:var(--deep);color:#fff}
@media (max-width:900px){.hero-in{grid-template-columns:1fr}.temp{top:-70px;right:0;width:100px;height:100px}.temp b{font-size:38px}}
.pb-frost .pb-bg::after{background:linear-gradient(90deg,#03142cf2,#03142cc4 45%,#03142c40)}.pb-frost .eyebrow{color:var(--a2)}
.pb-flakes{margin-top:28px;display:flex;gap:18px;font-size:34px;color:var(--a2)}.pb-flakes span:nth-child(2){font-size:22px;opacity:.7;transform:translateY(12px)}.pb-flakes span:nth-child(3){opacity:.45}
.pb-frost .pb-card{background:rgba(255,255,255,.16);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.4);color:#fff;padding:clamp(28px,3.6vw,46px);border-radius:var(--r)}
.pb-frost .pb-t li b,.pb-frost .pb-h{color:#fff}.pb-temp{position:absolute;right:-14px;top:-24px;width:86px;height:86px;border-radius:50%;background:var(--a);color:#03142c;display:grid;place-content:center;text-align:center;font-size:12px;font-weight:700;text-transform:uppercase;box-shadow:0 12px 26px rgba(0,180,255,.45)}
.pb-temp b{font-size:28px;line-height:1}
""",
# ---------------------------------------------------------------- pest: Hazard
"hazard": r"""
:root{--paper:#f4f1e6;--ink:#0f2418;--line:rgba(15,36,24,.15);--head:"Archivo Black",sans-serif;--body:"Space Grotesk",sans-serif;--y:#ffd400;--g:#0f2418;--g2:#1f4a2f;--r:6px;--r-btn:6px}
.top{background:var(--g);color:#fff}.top .pill,.bar .b1{background:var(--y);color:var(--g)}.bar{background:var(--g)}.bar a{color:#fff}.bar .b1{color:var(--g)}
h1{font-size:clamp(46px,7vw,92px);text-transform:uppercase;line-height:.95;letter-spacing:-.01em}h2{text-transform:uppercase;font-size:clamp(32px,4.6vw,56px)}
.hero{background:var(--g);color:#fff;overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 80% 30%,#2e6b44 0,transparent 45%)}
.hero-in{position:relative;display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center;padding:clamp(60px,9vw,120px) clamp(18px,4vw,40px)}
.hero .eyebrow{color:var(--y)}.hero h1 mark{background:var(--y);color:var(--g);padding:0 .12em}
.hero .lede{font-size:20px;opacity:.85;max-width:520px;margin:22px 0 30px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn-1{background:var(--y);color:var(--g);box-shadow:6px 6px 0 #000}.btn-1:hover{box-shadow:3px 3px 0 #000;transform:translate(3px,3px)}
.btn-2,.btn-3{background:transparent;color:#fff;border:2px solid #fff}
.contact-sec .btn-2{color:var(--g);border-color:var(--g)}
.chips{display:flex;gap:12px;margin-top:34px;flex-wrap:wrap}.chip{display:grid;padding:10px 16px;border:2px solid #ffffff55;border-radius:6px}.chip i{font-style:normal;color:var(--y)}.chip small{opacity:.75}
.frame{margin:0;position:relative;transform:rotate(2deg)}.frame img{width:100%;aspect-ratio:4/5;object-fit:cover;border:10px solid var(--y);clip-path:polygon(6% 0,100% 0,94% 100%,0 100%)}
.stamp{position:absolute;left:-28px;bottom:36px;width:130px;height:130px;border-radius:50%;background:#e63b2e;color:#fff;display:grid;place-content:center;text-align:center;
 font-family:var(--head);text-transform:uppercase;font-size:17px;line-height:1.05;transform:rotate(-14deg);border:4px dashed #fff;box-shadow:0 10px 0 #0004}
.tape{height:38px;background:repeating-linear-gradient(-45deg,var(--y) 0 28px,#111 28px 56px)}
.stickers li a{display:grid;justify-items:center;gap:12px;padding:26px 14px;background:#fff;border:3px solid var(--g);border-radius:12px;box-shadow:6px 6px 0 var(--g);text-align:center;transition:transform .15s}
.stickers li:nth-child(odd) a{transform:rotate(-2deg)}.stickers li:nth-child(even) a{transform:rotate(2deg)}.stickers li a:hover{transform:rotate(0) scale(1.04)}
.stickers .ic{width:58px;height:58px;padding:12px;border-radius:50%;background:var(--y);color:var(--g)}.stickers .t{font-weight:700;font-size:18px}.stickers .go{display:none}
.steps{background:var(--y)}.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:20px;counter-reset:s}
.steps-list li{background:var(--g);color:#fff;padding:30px;border-radius:12px;box-shadow:8px 8px 0 #000}.num{font-family:var(--head);font-size:64px;line-height:1;color:var(--y);display:block;margin-bottom:10px}
.steps-list h3{font-size:26px;text-transform:uppercase}.steps-list p{opacity:.85}
.chk{background:#fff;border:3px solid var(--g);border-radius:12px;padding:28px}.chk .ic{display:block;width:44px;height:44px;color:var(--g2);margin-bottom:10px}.chk h3{font-size:24px;text-transform:uppercase}.checks svg{color:#1f8a4c}
.svc-card{padding:28px;border-top:6px solid var(--y);background:#fff}.svc-card .ic{display:block;width:40px;height:40px;margin-bottom:12px}.svc-card h3{font-size:22px;text-transform:uppercase}
.strip-in{display:grid;grid-template-columns:repeat(var(--n),1fr);gap:14px;padding-bottom:clamp(40px,6vw,80px)}.strip img{width:100%;aspect-ratio:1;object-fit:cover;border:6px solid var(--g);filter:saturate(1.1)}
.reviews{background:var(--g);color:#fff}.rev{background:var(--g2);border:2px solid #ffffff22}.rev .stars{color:var(--y)}
.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-size:80px;line-height:1;color:var(--y)}.bigscore span{color:var(--y)}
.narrow{max-width:860px}.faq summary::after{color:#e63b2e}
.contact-sec{background:var(--paper)}.card-place{background:var(--g);color:#fff}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:#111;color:#fff}
@media (max-width:900px){.hero-in{grid-template-columns:1fr}.stamp{left:8px}}
.pb-hazard .pb-bg img{filter:grayscale(.3) contrast(1.05)}.pb-hazard .pb-bg::after{background:linear-gradient(90deg,#0f2418f5,#0f2418d0 48%,#0f241840)}.pb-hazard .eyebrow{color:var(--y)}
.pb-sign{margin-top:30px;width:120px;height:120px;fill:none;stroke:var(--y);stroke-width:5;stroke-linecap:round}.pb-sign .x{stroke:#ff5a3c;stroke-width:9}
.pb-hazard .pb-card{background:#fffdf2;padding:72px clamp(24px,3.4vw,44px) clamp(24px,3vw,40px);border-radius:var(--r);box-shadow:12px 12px 0 var(--y),0 30px 60px rgba(0,0,0,.45);overflow:hidden}
.pb-tape{position:absolute;left:-30px;right:-30px;top:18px;height:34px;background:repeating-linear-gradient(135deg,var(--y) 0 22px,#111 22px 44px);transform:rotate(-2.5deg);display:flex;align-items:center;justify-content:center;overflow:hidden}
.pb-tape b{background:var(--y);color:#111;font-family:var(--head);font-size:12px;letter-spacing:.14em;text-transform:uppercase;padding:3px 12px;white-space:nowrap}
.pb-stamp{position:absolute;right:22px;bottom:26px;border:3px solid #2f8f4e;color:#2f8f4e;border-radius:50%;width:92px;height:92px;display:grid;place-content:center;text-align:center;font-family:var(--head);font-size:14px;text-transform:uppercase;transform:rotate(-14deg);opacity:.55}
""",
# ---------------------------------------------------------------- cleaning: Bubble
"bubble": r"""
:root{--paper:#fff8f3;--ink:#2b2140;--line:rgba(43,33,64,.12);--head:"Fredoka",sans-serif;--body:"Nunito",sans-serif;--mint:#7be0c3;--pink:#ff8fb1;--lav:#b9a7ff;--sun:#ffd66b;--r:32px}
.top{background:rgba(255,248,243,.85)}.top .pill,.bar .b1{background:var(--ink);color:#fff}.bar{background:#fff}
h1{font-weight:700;font-size:clamp(50px,7.2vw,92px);letter-spacing:-.02em;line-height:.98}h2{font-weight:700}
h1 mark{background:linear-gradient(transparent 55%,var(--mint) 55%);color:inherit;padding:0 .05em}
.hero{background:linear-gradient(160deg,#ffe3ec 0%,#fff1e2 45%,#e3fff5 100%);overflow:hidden}
.blob{position:absolute;border-radius:50%;filter:blur(2px);opacity:.7}.b1{width:260px;height:260px;background:var(--mint);top:-60px;left:-80px}
.b2{width:180px;height:180px;background:var(--lav);bottom:40px;left:40%}.b3{width:120px;height:120px;background:var(--sun);top:80px;right:44%}
.hero-in{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;padding:clamp(60px,9vw,120px) clamp(18px,4vw,40px)}
.hero .eyebrow{color:#e0527f}.hero .lede{font-size:21px;max-width:500px;margin:22px 0 30px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn-1{background:var(--ink);color:#fff;box-shadow:0 6px 0 #000}.btn-2,.btn-3{background:#fff;color:var(--ink);box-shadow:0 6px 0 var(--pink)}
.orb{position:relative;justify-self:center;width:min(480px,90vw);aspect-ratio:1}
.circle{position:absolute;inset:6%;border-radius:50%;overflow:hidden;border:10px solid #fff;box-shadow:0 30px 60px #ff8fb155}
.circle img{width:100%;height:100%;object-fit:cover}
.chip{position:absolute;display:grid;background:#fff;padding:12px 18px;border-radius:20px;box-shadow:0 14px 30px rgba(43,33,64,.15);font-size:14px;z-index:2}
.chip b{font-size:17px}.chip i{font-style:normal;color:#ffb400}.chip small{opacity:.7}.f0{top:8%;left:-6%}.f1{bottom:12%;right:-6%}.f2{bottom:-2%;left:10%}
.spark{position:absolute;font-size:44px;color:var(--lav)}.s1{top:2%;right:8%}.s2{bottom:30%;left:-8%;color:var(--pink)}
.round li a{display:grid;justify-items:center;gap:12px;padding:26px 12px;border-radius:var(--r);background:#fff;text-align:center;box-shadow:0 10px 24px rgba(43,33,64,.08);transition:transform .2s}
.round li a:hover{transform:translateY(-6px) rotate(-1deg)}.round .ic{width:70px;height:70px;padding:17px;border-radius:50%;color:var(--ink)}
.round li:nth-child(4n+1) .ic{background:var(--mint)}.round li:nth-child(4n+2) .ic{background:var(--pink)}.round li:nth-child(4n+3) .ic{background:var(--lav)}.round li:nth-child(4n+4) .ic{background:var(--sun)}
.round .t{font-weight:800;font-size:17px}.round .go{display:none}
.svc{background:#2b2140;color:#fff}.svc-card{padding:32px;border-radius:var(--r);background:#3a2e56}.svc-card .ic{display:block;width:46px;height:46px;color:var(--mint);margin-bottom:14px}
.svc-card h3{font-size:26px}.svc-card p{opacity:.8}.dur{display:inline-block;margin-top:8px;padding:6px 14px;border-radius:999px;background:var(--sun);color:var(--ink);font-weight:800;font-size:13px}
.chk{border-radius:var(--r);padding:28px}.included li.chk:nth-child(4n+1){background:#dffaf1}.included li.chk:nth-child(4n+2){background:#ffe3ec}.included li.chk:nth-child(4n+3){background:#ece7ff}.included li.chk:nth-child(4n+4){background:#fff2cc}
.chk .ic{display:block;width:44px;height:44px;margin-bottom:10px}.chk h3{font-size:24px}.checks svg{color:#e0527f}
.strip-in{display:grid;grid-template-columns:repeat(var(--n),1fr);gap:20px;padding-bottom:clamp(40px,6vw,80px)}.strip img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:50% 50% 50% 12px}
.reviews{background:#fff}.rev{background:var(--paper);border:2px dashed #ffc2d4}.rev .stars{color:#ffb400}
.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-size:76px;line-height:1;color:#e0527f}.bigscore span{color:#ffb400}
.narrow{max-width:860px}.faq details{background:#fff;border:0;border-radius:22px;padding:20px 24px;margin-bottom:12px}
.contact-sec{background:linear-gradient(160deg,#e3fff5,#ffe3ec)}.card-place{background:#fff;box-shadow:0 20px 40px rgba(43,33,64,.1)}
.foot{background:#2b2140;color:#fff}
@media (max-width:900px){.hero-in{grid-template-columns:1fr}.f0{left:0}.f1{right:0}}
.pb-bubble .pb-bg::after{background:linear-gradient(90deg,#2b2140f0,#2b2140c8 45%,#b9a7ff40)}.pb-bubble .eyebrow{color:var(--mint)}
.pb-spark{margin-top:26px;display:flex;gap:16px;font-size:30px;color:var(--sun)}.pb-spark span:nth-child(2){color:var(--pink);transform:translateY(10px)}.pb-spark span:nth-child(3){color:var(--mint);font-size:20px}
.pb-bubble .pb-card{background:#fff;padding:clamp(30px,3.8vw,50px);border-radius:var(--r);box-shadow:0 26px 50px rgba(0,0,0,.3)}
.pb-bub{position:absolute;border-radius:50%;background:radial-gradient(circle at 32% 30%,#fff 0 12%,rgba(255,255,255,.35) 13% 40%,rgba(185,167,255,.35) 70%,rgba(123,224,195,.5));border:1.5px solid rgba(255,255,255,.8);box-shadow:inset -4px -6px 12px rgba(185,167,255,.35)}
.pb-bubble .pb-bub.q1{width:96px;height:96px;right:-34px;top:-40px;left:auto}.pb-bubble .pb-bub.q2{width:44px;height:44px;right:70px;top:-52px;left:auto}.pb-bubble .pb-bub.q3{width:64px;height:64px;left:-28px;bottom:-26px;top:auto}.pb-bubble .pb-bub.q4{width:30px;height:30px;left:46px;bottom:-40px;top:auto}
""",
# ---------------------------------------------------------------- movers: Route
"route": r"""
:root{--paper:#fff4e8;--ink:#1a1206;--line:rgba(26,18,6,.15);--head:"Archivo",sans-serif;--body:"Figtree",sans-serif;--o:#ff5a1f;--o2:#ffb000;--n:#1d2a5c;--r:14px;--r-btn:12px}
.top{background:var(--paper)}.top .pill,.bar .b1{background:var(--o);color:#fff}.bar{background:var(--ink)}.bar a{color:#fff}
h1,h2{font-weight:900;font-stretch:72%;text-transform:uppercase;letter-spacing:-.01em;line-height:.9}h1{font-size:clamp(60px,9vw,128px)}h2{font-size:clamp(44px,6vw,80px)}
h1 mark{background:none;color:transparent;-webkit-text-stroke:2.5px var(--ink)}
.hero{background:var(--o);color:var(--ink);overflow:hidden}
.hero::after{content:"";position:absolute;left:0;right:0;bottom:0;height:12px;background:repeating-linear-gradient(90deg,#fff 0 40px,transparent 40px 70px)}
.hero-in{display:grid;grid-template-columns:1.05fr .95fr;gap:40px;align-items:center;padding:clamp(60px,8vw,110px) clamp(18px,4vw,40px) clamp(80px,10vw,130px)}
.hero .eyebrow{background:var(--ink);color:#fff;padding:6px 12px;border-radius:6px}.hero h1{margin-top:18px}.hero .lede{font-size:20px;font-weight:600;max-width:520px;margin:22px 0 30px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn-1{background:var(--ink);color:#fff;box-shadow:5px 5px 0 #fff}.btn-2{background:#fff;color:var(--ink)}.btn-3{background:var(--o2);color:var(--ink)}
.chips{display:flex;gap:12px;margin-top:30px;flex-wrap:wrap}.chip{display:grid;padding:10px 16px;background:#ffffff33;border-radius:10px;border:2px solid var(--ink)}.chip i{font-style:normal}.chip small{font-weight:600}
.polas{position:relative;height:clamp(380px,42vw,520px)}
.pola{position:absolute;margin:0;background:#fff;padding:12px 12px 44px;box-shadow:0 20px 40px #0004;width:58%}
.pola img{width:100%;aspect-ratio:1;object-fit:cover}
.pola::before{content:"";position:absolute;top:-14px;left:50%;width:90px;height:28px;margin-left:-45px;background:#ffffffb3;transform:rotate(-4deg)}
.p0{top:0;left:4%;transform:rotate(-6deg)}.p1{top:16%;right:0;transform:rotate(5deg)}.p2{bottom:0;left:22%;transform:rotate(-2deg);width:48%}
.marquee{background:var(--ink);color:var(--o2);font-family:var(--head);font-weight:900;font-stretch:72%;font-size:30px;text-transform:uppercase;padding:14px 0}
.tiles li a{display:flex;align-items:center;gap:14px;padding:20px;border:3px solid var(--ink);border-radius:var(--r);background:#fff;transition:background .15s}
.tiles li a:hover{background:var(--o2)}.tiles .ic{width:50px;height:50px;padding:11px;border-radius:10px;background:var(--o);color:#fff;flex:none}.tiles .t{font-weight:800;font-size:18px;flex:1}.tiles .go{font-weight:900}
.quote-sec{padding:0 0 clamp(40px,6vw,80px)}.price-card.quote{background:var(--n);color:#fff;border-radius:22px;padding:clamp(28px,4vw,48px);display:grid;grid-template-columns:1fr 1fr;gap:20px 40px;align-items:center}
.price-card.quote h3{font-family:var(--head);font-weight:900;font-stretch:72%;text-transform:uppercase;font-size:44px;grid-row:span 2}.price-card.quote .checks svg{color:var(--o2)}
.steps.road .steps-list{list-style:none;margin:0;padding:40px 0 0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:16px;position:relative}
.steps.road .steps-list::before{content:"";position:absolute;top:66px;left:2%;right:2%;height:6px;background:repeating-linear-gradient(90deg,var(--ink) 0 26px,transparent 26px 44px)}
.steps.road li{position:relative;text-align:left}.steps.road .num{position:relative;z-index:1;display:grid;place-items:center;width:60px;height:60px;border-radius:50%;background:var(--o);color:#fff;
 font-family:var(--head);font-weight:900;font-size:26px;border:5px solid var(--paper);margin-bottom:16px}
.steps.road h3{font-family:var(--head);font-weight:900;font-stretch:72%;text-transform:uppercase;font-size:28px}
.chk{background:#fff;border:3px solid var(--ink);border-radius:var(--r);padding:26px;box-shadow:8px 8px 0 var(--o)}.chk .ic{display:block;width:42px;height:42px;color:var(--o);margin-bottom:10px}.chk h3{font-size:24px;font-family:var(--body);font-weight:800}
.checks svg{color:var(--o)}
.reviews{background:var(--n);color:#fff}.rev{background:#26356f}.rev .stars{color:var(--o2)}.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-size:86px;font-weight:900;line-height:.9;color:var(--o2)}
.narrow{max-width:860px}.faq summary::after{color:var(--o)}
.contact-sec{background:var(--o)}.card-place{background:#fff;border:3px solid var(--ink)}.lines li{border-color:#0003}
.foot{background:var(--ink);color:#fff}
@media (max-width:900px){.hero-in{grid-template-columns:1fr}.price-card.quote{grid-template-columns:1fr}.steps.road .steps-list{grid-template-columns:1fr}.steps.road .steps-list::before{display:none}}

/* prices: a moving box with packing tape, over the move */
.pb-route .eyebrow{color:#ffd23f}
.pb-road{display:block;margin-top:34px;width:300px;height:70px}.pb-road .r{fill:none;stroke:#fff;stroke-width:4;stroke-dasharray:12 10;stroke-linecap:round}.pb-road .p{fill:#ffd23f;stroke:#151515;stroke-width:3}
.pb-route .pb-card{background:#d9b382;background-image:repeating-linear-gradient(90deg,#0000 0 3px,#00000008 3px 6px);padding:clamp(54px,5vw,66px) clamp(26px,3.4vw,44px) clamp(26px,3vw,40px);border-radius:6px;box-shadow:0 30px 60px rgba(0,0,0,.5)}
.pb-boxtape{position:absolute;left:-12px;right:-12px;top:16px;padding:8px 0;text-align:center;font:700 12px/1 var(--body);letter-spacing:.2em;text-transform:uppercase;color:#7a5a1f;background:#f3e4b5ee;transform:rotate(-1.5deg);box-shadow:0 2px 4px #0003}
.pb-route .pb-c{background:#fffdf7;padding:clamp(22px,3vw,34px);border-radius:4px}
""",
# ---------------------------------------------------------------- plumbing: Hotline
"hotline": r"""
.d-hotline h1 mark{color:var(--hot,#ff3d8b)}
:root{--paper:#f2f5ff;--ink:#0a1230;--line:rgba(10,18,48,.15);--head:"Sora",sans-serif;--body:"Sora",sans-serif;--c:#00e5ff;--n:#0a1230;--hot:#ff3d71;--r:16px;--r-btn:14px}
.top{background:var(--n);color:#fff}.top .pill,.bar .b1{background:var(--c);color:var(--n)}.bar{background:var(--n)}.bar a{color:#fff}.bar .b1{color:var(--n)}
h1{font-weight:800;font-size:clamp(34px,4.4vw,56px);letter-spacing:-.03em}h2{font-weight:800}
.hero{background:var(--n);color:#fff;overflow:hidden;min-height:620px}
.slash{position:absolute;top:0;right:0;bottom:0;width:48%;clip-path:polygon(22% 0,100% 0,100% 100%,0 100%)}
.slash img{width:100%;height:100%;object-fit:cover}.slash::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0a1230 0%,#0a123000 40%)}
.hero-in{position:relative;padding:clamp(70px,9vw,120px) clamp(18px,4vw,40px)}.copy{max-width:640px}
.hero .eyebrow{color:var(--c)}.hero h1{margin-top:14px}
.bignum{display:block;font-weight:800;font-size:clamp(64px,10vw,140px);letter-spacing:-.04em;line-height:.95;color:var(--c);text-decoration:none;margin:14px 0 6px;text-shadow:6px 6px 0 var(--hot)}
.hero .lede{font-size:19px;opacity:.85;margin:16px 0 28px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn-1{background:var(--c);color:var(--n);border:3px solid #fff;box-shadow:6px 6px 0 var(--hot)}.btn-2,.btn-3{background:transparent;color:#fff;border:3px solid #fff}
.contact-sec .btn-1{border-color:var(--n)}
.chips{display:flex;gap:12px;margin-top:32px}.chip{display:grid;padding:10px 16px;border-left:4px solid var(--c);background:#ffffff10}.chip i{font-style:normal;color:#ffd84d}.chip small{opacity:.8}
.chunky li a{display:flex;align-items:center;gap:14px;padding:22px 20px;background:#fff;border:3px solid var(--n);border-radius:var(--r);box-shadow:6px 6px 0 var(--n);transition:transform .12s,box-shadow .12s}
.chunky li a:hover{transform:translate(3px,3px);box-shadow:3px 3px 0 var(--n)}.chunky .ic{width:48px;height:48px;padding:10px;border-radius:12px;background:var(--c);color:var(--n);flex:none}.chunky .t{font-weight:800;font-size:18px;flex:1}
.included{background:var(--n);color:#fff}.chk{background:#121d4a;border:2px solid var(--c);border-radius:var(--r);padding:30px}.chk .ic{display:block;width:44px;height:44px;color:var(--c);margin-bottom:12px}
.chk h3{font-size:24px}.included .grid.one,.included .grid[style*="--n:1"]{grid-template-columns:1fr}.included .grid[style*="--n:1"] .checks{grid-template-columns:1fr 1fr}.checks svg{color:var(--c)}
.pay{background:#fff;border-radius:var(--r);padding:28px;border:3px solid var(--n);position:relative}
.pay::after{content:"";position:absolute;left:0;right:0;bottom:-12px;height:12px;background:radial-gradient(circle at 10px 0,transparent 8px,#fff 8.5px) 0 0/20px 12px repeat-x}
.pay h3{font-size:21px;margin-bottom:6px}.pay.in svg{color:#16a34a}.pay.maybe svg{color:#f59e0b}.pay.never svg{color:#94a3b8}
.svc-card{padding:28px;background:#fff;border-radius:var(--r);border:3px solid var(--n)}.svc-card .ic{display:block;width:40px;height:40px;margin-bottom:12px}
.reviews{background:var(--c)}.rev{background:var(--n);color:#fff}.rev .stars{color:#ffd84d}.bigscore{display:grid;justify-items:end}.bigscore b{font-size:80px;line-height:1;color:var(--n)}
.narrow{max-width:860px}.faq summary::after{color:var(--hot)}
.contact-sec{background:var(--paper)}.card-place{background:var(--n);color:#fff}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:var(--n);color:#fff}
@media (max-width:900px){.slash{position:relative;width:100%;height:280px;clip-path:polygon(0 0,100% 0,100% 85%,0 100%)}.included .grid[style*="--n:1"] .checks{grid-template-columns:1fr}}
.pb-hotline .pb-bg::after{background:linear-gradient(90deg,#0b0b12f5,#0b0b12cc 45%,#0b0b1240)}.pb-hotline .eyebrow{color:var(--hot,#ff3d8b)}
.pb-ring{position:relative;margin-top:30px;width:110px;height:110px;display:grid;place-content:center}.pb-ring i{font-style:normal;font-size:40px;color:#fff;position:relative}
.pb-ring span{position:absolute;inset:0;border-radius:50%;border:3px solid var(--hot,#ff3d8b);opacity:.7}.pb-ring span+span{inset:-18px;opacity:.35}
.pb-hotline .pb-card{background:#fff;padding:clamp(30px,3.8vw,50px);border-radius:var(--r,18px);box-shadow:0 0 0 6px var(--hot,#ff3d8b),0 30px 60px rgba(0,0,0,.5)}
.pb-247{position:absolute;right:20px;top:-22px;background:var(--hot,#ff3d8b);color:#fff;font-family:var(--head);font-weight:800;font-size:20px;padding:8px 16px;border-radius:999px;transform:rotate(4deg)}
""",
# ---------------------------------------------------------------- hair: Studio
"chill": r"""
:root{--paper:#f4f9ff;--ink:#0a1f44;--line:rgba(10,31,68,.12);--head:"Inter Tight",sans-serif;--body:"Inter",sans-serif;--blue:#2563ff;--blue2:#1747d1;--sky:#7cc8ff;--ice:#e3f1ff;--hot:#ff6a3d;--navy:#071a3d;--r:28px;--r-btn:999px}
.top{background:rgba(244,249,255,.86)}.top .pill,.bar .b1{background:var(--blue);color:#fff}.bar{background:#fff}
h1{font-weight:800;font-size:clamp(50px,7vw,100px);letter-spacing:-.045em;line-height:.93}h2{font-weight:800;letter-spacing:-.035em}
h1 mark{background:linear-gradient(90deg,var(--blue) 0%,#36b3ff 60%,#7de3ff 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero{background:linear-gradient(180deg,#e6f2ff 0%,var(--paper) 100%);overflow:hidden}
.glow{position:absolute;border-radius:50%;filter:blur(60px);opacity:.55;pointer-events:none}.g1{width:520px;height:520px;background:#bfe0ff;right:-120px;top:-160px}.g2{width:360px;height:360px;background:#ffd9c9;left:-140px;bottom:-120px;opacity:.45}
.hero-in{position:relative;display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(30px,5vw,72px);align-items:center;padding:clamp(56px,8vw,110px) clamp(18px,4vw,40px) clamp(80px,9vw,130px)}
.hero .eyebrow{color:var(--blue);background:#fff;padding:8px 14px;border-radius:999px;box-shadow:0 6px 16px rgba(37,99,255,.12)}
.hero .lede{font-size:20px;max-width:520px;margin:22px 0 32px;opacity:.85}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn-1{background:var(--blue);color:#fff;box-shadow:0 14px 30px rgba(37,99,255,.35)}.btn-1:hover{background:var(--blue2)}
.btn-2,.btn-3{background:#fff;color:var(--ink);box-shadow:0 8px 20px rgba(10,31,68,.08)}
.chips{display:flex;gap:12px;margin-top:30px;flex-wrap:wrap}.chip{display:grid;padding:10px 18px;border-radius:999px;background:#fff;box-shadow:0 8px 22px rgba(10,31,68,.08);font-size:14px}.chip i{font-style:normal;color:#f5a400}.chip small{opacity:.7}
.d-chill{--disc:var(--blue);--disc-ink:#fff;--ico-bg:var(--ice);--ico:var(--blue)}
.pic{position:relative;justify-self:center;width:min(500px,100%);aspect-ratio:4/5}
.ph-main{position:absolute;inset:0;margin:0;border-radius:36px;overflow:hidden;box-shadow:0 40px 90px rgba(10,31,68,.28)}
.ph-main img{width:100%;height:100%;object-fit:cover}
.vent{position:absolute;left:0;right:0;top:0;height:34%;background:repeating-linear-gradient(180deg,rgba(255,255,255,.22) 0 2px,transparent 2px 18px);-webkit-mask:linear-gradient(180deg,#000,transparent);mask:linear-gradient(180deg,#000,transparent)}
.dial{position:absolute;right:-46px;top:-40px;width:190px;height:190px;z-index:2}
.dial .ring{position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 220deg,var(--hot) 0deg,#ffb36b 50deg,#9fd8ff 150deg,var(--blue) 280deg,#e7eefb 280deg 360deg);
 -webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 16px),#000 calc(100% - 15px));mask:radial-gradient(farthest-side,transparent calc(100% - 16px),#000 calc(100% - 15px))}
.dial .read{position:absolute;inset:14px;border-radius:50%;background:#fff;display:grid;place-content:center;justify-items:center;text-align:center;box-shadow:0 20px 40px rgba(10,31,68,.18)}
.dial small{font-size:13px;font-weight:700;color:var(--hot)}.dial b{font-size:52px;line-height:1;font-weight:800;letter-spacing:-.04em;color:var(--blue)}.dial em{font-style:normal;font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;opacity:.6;margin-top:4px}
.pricecard{position:absolute;left:-54px;bottom:-44px;z-index:2;width:290px}
.pricecard .price-card{background:rgba(255,255,255,.94);backdrop-filter:blur(10px);border-radius:24px;padding:22px 24px;box-shadow:0 24px 50px rgba(10,31,68,.2)}
.pricecard h3{font-size:18px;margin-bottom:8px}.pricecard ul{list-style:none;margin:0;padding:0}.pricecard li{display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px dashed var(--line);font-size:15px}
.pricecard li b{font-size:19px;color:var(--blue)}.pricecard .pn{margin:8px 0 0;font-size:12px;opacity:.6}
.pick{background:#fff}.ptiles .go{background:var(--blue);color:#fff}.ptiles .t{font-size:clamp(20px,2vw,26px)}
.svc{background:var(--paper)}.numbered .grid{counter-reset:svc}.numbered .svc-card{counter-increment:svc;position:relative;padding:34px 30px 30px;background:#fff;border-radius:var(--r);box-shadow:0 16px 40px rgba(10,31,68,.07);overflow:hidden}
.numbered .svc-card::before{content:"0" counter(svc);display:block;font-size:64px;font-weight:800;letter-spacing:-.05em;line-height:1;margin-bottom:18px;background:linear-gradient(135deg,var(--blue),#7de3ff);-webkit-background-clip:text;background-clip:text;color:transparent}
.numbered .svc-card h3{font-size:25px}.numbered .svc-card p{opacity:.75;margin:8px 0 14px}.dur{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ice);color:var(--blue2);font-weight:700;font-size:13px}
.included{background:var(--ice)}.chk{background:#fff;border-radius:var(--r);padding:30px;box-shadow:0 14px 34px rgba(10,31,68,.06)}.chk h3{font-size:22px;margin-bottom:6px}
.chk .ic{display:block;width:48px;height:48px;padding:12px;border-radius:14px;background:var(--blue);color:#fff;margin-bottom:16px}.checks svg{color:var(--blue)}
.steps{background:var(--navy);color:#fff}.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:20px}
.steps-list li{padding:30px;border-radius:var(--r);background:#0e2a5c}.steps-list .num{display:inline-grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--sky);color:var(--navy);font-weight:800;font-size:22px;margin-bottom:18px}.steps-list h3{font-size:24px}.steps-list p{opacity:.75}
.reviews{background:#fff}.rev{background:var(--paper);border-radius:var(--r)}.rev .stars{color:#f5a400}.bigscore{display:grid;justify-items:end}.bigscore b{font-size:80px;line-height:1;color:var(--blue)}.bigscore span{color:#f5a400}
.narrow{max-width:860px}.faq details{background:#fff;border-radius:18px;padding:18px 22px;margin-bottom:10px;border:0;box-shadow:0 6px 16px rgba(10,31,68,.05)}.faq summary::after{color:var(--blue)}
.contact-sec{background:linear-gradient(180deg,var(--paper),#e6f2ff)}.card-place{background:var(--navy);color:#fff}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:var(--navy);color:#fff}
@media (max-width:900px){.hero-in{grid-template-columns:1fr;padding-bottom:110px}.pic{width:min(400px,84%);margin:30px auto 0}.dial{right:-22px;top:-30px;width:140px;height:140px}.dial b{font-size:38px}.dial em{font-size:9px;letter-spacing:.08em}.dial small{font-size:11px}
.pricecard{left:-18px;bottom:-60px;width:240px}.steps-list{grid-template-columns:1fr}}

.hero.hx-split{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);min-height:clamp(620px,calc(100vh - 110px),800px);background:linear-gradient(165deg,#e4f0ff 0%,#cfe4ff 50%,#a9cfff 100%)}
.hero.hx-split h1{font-size:clamp(50px,5.6vw,88px)}
.hx-field{position:relative;display:flex;flex-direction:column;justify-content:space-between;padding:clamp(64px,8vh,100px) clamp(28px,4vw,72px) 34px max(clamp(18px,4vw,40px),calc((100vw - 1180px)/2 + clamp(18px,4vw,40px) - 8px));overflow:hidden}
.hx-field .glow.g1{position:absolute;left:-160px;bottom:-200px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,#ff6a3d33,transparent 65%);pointer-events:none}
.hx-in{position:relative;padding:0}
.hx h1{color:var(--navy)}.hx .lede{color:#33415c}
.hx .eyebrow{color:var(--blue)}.hx .eyebrow i{background:var(--hot);box-shadow:0 0 0 5px #ff6a3d33}
.hx .btn-1{background:var(--blue);color:#fff;box-shadow:0 14px 30px rgba(37,99,255,.4)}.hx-link{color:var(--navy)}
.hx-bar{position:relative;margin-top:48px}.hx-bar ol{border-top:1.5px solid rgba(7,26,61,.18)}.hx-bar li>span{color:var(--blue);opacity:1}.hx-bar b{color:var(--navy)}.hx-bar small{color:#4a5876}
.hx-photo{position:relative;min-height:100%}
.hx-photo .hx-bg img{object-position:50% 28%}
.hx-photo::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(7,26,61,.75) 0%,rgba(7,26,61,0) 45%);pointer-events:none}
.hx .dial{position:absolute;left:-95px;top:clamp(80px,14vh,140px);width:190px;height:190px;right:auto;z-index:3;filter:drop-shadow(0 24px 40px rgba(7,26,61,.28))}
.hx-thumbs{position:absolute;left:24px;right:24px;bottom:24px;z-index:2;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.hx-thumbs a{display:grid;grid-template-columns:52px 1fr;column-gap:10px;align-items:center;padding:8px;border-radius:16px;background:rgba(255,255,255,.16);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.28);color:#fff;text-decoration:none}
.hx-thumbs img{grid-row:1/span 2;width:52px;height:52px;border-radius:11px;object-fit:cover}.hx-thumbs b{font-size:14.5px;line-height:1.2}.hx-thumbs small{font-size:12px;opacity:.8}
.hx-thumbs a:hover{background:rgba(255,255,255,.28)}
@media (max-width:1100px){.hx-thumbs{grid-template-columns:1fr}.hx-thumbs li:nth-child(n+3){display:none}}
@media (max-width:900px){.hero.hx-split{grid-template-columns:1fr;min-height:0}.hx-field{padding:56px clamp(18px,4vw,40px) 30px}.hx-photo{height:460px}
.hx .dial{left:auto;right:18px;top:-70px;width:140px;height:140px}.hx .dial b{font-size:38px}.hx .dial em{font-size:9px;letter-spacing:.08em}.hx .dial small{font-size:11px}
.hx-thumbs{grid-template-columns:1fr 1fr;left:14px;right:14px;bottom:14px}.hx-thumbs li:nth-child(n+3){display:none}}

.hero.hx-split{background:#0a1628;color:#fff;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr)}
.hero.hx-split .hx-field{background:linear-gradient(180deg,#0a1628 0%,#0d1d35 100%)}
.hero.hx-split h1{color:#fff;font-weight:800;font-size:clamp(48px,5.4vw,84px);letter-spacing:-.04em;line-height:.95}
.hero.hx-split h1 mark{background:none;-webkit-text-fill-color:#4d8dff;color:#4d8dff}
.hero.hx-split .lede{color:#b8c4d6}
.hero.hx-split .eyebrow{color:#8fb3ff}.hero.hx-split .eyebrow i{width:24px;height:2px;border-radius:0;background:#4d8dff;box-shadow:none}
.hero.hx-split .btn-1{background:#2563ff;border-radius:8px;box-shadow:none}.hero.hx-split .btn-1:hover{background:#1d4fd6}
.hero.hx-split .hx-link{color:#fff;border-bottom-color:#ffffff55}
.hero.hx-split .hx-bar ol{border-top:1px solid #ffffff22}
.hero.hx-split .hx-bar li>span{color:#4d8dff}.hero.hx-split .hx-bar b{color:#fff}.hero.hx-split .hx-bar small{color:#8e9bb0}.hero.hx-split .hx-bar b i{color:#f5b301}
.hero.hx-split .hx-photo::after{background:linear-gradient(90deg,#0d1d35 0%,rgba(13,29,53,0) 22%),linear-gradient(0deg,rgba(10,22,40,.85) 0%,rgba(10,22,40,0) 40%)}
.hero.hx-split .hx-photo .hx-bg img{filter:saturate(.85) contrast(1.05)}
.hx-cap{position:absolute;left:32px;right:32px;bottom:30px;z-index:2;list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px 22px}
.hx-cap li{color:#fff;font-size:14px;font-weight:600;letter-spacing:.02em;display:flex;align-items:center;gap:10px}
.hx-cap li::before{content:"";width:6px;height:6px;background:#4d8dff}
@media (max-width:900px){.hero.hx-split{grid-template-columns:1fr}.hero.hx-split .hx-photo{height:440px}.hero.hx-split .hx-photo::after{background:linear-gradient(0deg,rgba(10,22,40,.85) 0%,rgba(10,22,40,0) 45%)}.hx-cap{left:18px;right:18px;bottom:18px}}

.hero.hx-split{background:#101318}
.hero.hx-split .hx-field{background:#101318}
.hero.hx-split h1{font-family:"Inter Tight",sans-serif;font-weight:600;font-size:clamp(46px,4.9vw,76px);letter-spacing:-.035em;line-height:1.0;color:#f4f5f7}
.hero.hx-split h1 mark{-webkit-text-fill-color:#f4f5f7;color:#f4f5f7;font-weight:600}
.hero.hx-split .lede{font-family:"Inter",sans-serif;font-size:18px;line-height:1.6;color:#a3a9b3;max-width:470px}
.hero.hx-split .eyebrow{font-family:"Inter",sans-serif;font-size:12px;font-weight:600;letter-spacing:.2em;color:#9fb4c8}
.hero.hx-split .eyebrow i{width:28px;height:1px;background:#9fb4c8}
.hero.hx-split .btn-1{background:#f4f5f7;color:#101318;border-radius:2px;font-family:"Inter",sans-serif;font-weight:600;font-size:16px;padding:18px 28px;letter-spacing:0}
.hero.hx-split .btn-1 svg{color:#101318}.hero.hx-split .btn-1:hover{background:#fff}
.hero.hx-split .hx-link{font-family:"Inter",sans-serif;font-size:15px;color:#d5d9df;border-bottom:1px solid #ffffff40}
.hero.hx-split .hx-bar ol{border-top:1px solid #ffffff1f}
.hero.hx-split .hx-bar li>span{color:#6f7886;font-family:"Inter",sans-serif;font-weight:500}
.hero.hx-split .hx-bar b{font-family:"Inter",sans-serif;font-weight:600;font-size:16px;color:#f4f5f7}.hero.hx-split .hx-bar b i{color:#d9b45a;font-size:13px}
.hero.hx-split .hx-bar small{font-family:"Inter",sans-serif;font-size:13px;color:#7d8590}
.hero.hx-split .hx-photo::after{background:linear-gradient(90deg,#101318 0%,rgba(16,19,24,0) 18%),linear-gradient(0deg,rgba(16,19,24,.8) 0%,rgba(16,19,24,0) 38%)}
.hero.hx-split .hx-photo .hx-bg img{filter:saturate(.55) contrast(1.05) brightness(.92)}
.hero.hx-split .hx-cap li{font-family:"Inter",sans-serif;font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#e6e9ee}
.hero.hx-split .hx-cap li::before{width:14px;height:1px;background:#9fb4c8}
@media (max-width:900px){.hero.hx-split .hx-photo::after{background:linear-gradient(0deg,rgba(16,19,24,.8) 0%,rgba(16,19,24,0) 45%)}}
/* ref round 3 (Tesla, Rivian, Trane, British Gas, Apple): dark header that joins the hero, one accent only on the main button, a matching second button, a hard photo edge */
.d-chill .top{background:#101318;color:#f4f5f7;border-bottom:1px solid #ffffff14}
.d-chill .brand{font-family:"Inter Tight",sans-serif;font-weight:600;letter-spacing:-.02em}
.d-chill .top nav{font-family:"Inter",sans-serif;font-weight:500;font-size:14.5px}.d-chill .top nav a{color:#c3c8d0;opacity:1}.d-chill .top nav a:hover{color:#fff}
.d-chill .top .pill,.d-chill .bar .b1{background:#3a66db;color:#fff;border-radius:6px;font-family:"Inter",sans-serif;font-weight:600}
.hero.hx-split .hx-cta{gap:12px}
.hero.hx-split .btn-1{background:#3a66db;color:#fff;border-radius:6px;box-shadow:none;padding:17px 28px;font-size:16px}
.hero.hx-split .btn-1 svg{color:#fff}.hero.hx-split .btn-1:hover{background:#2f57c4}
.hero.hx-split .hx-call{background:transparent;color:#f4f5f7;border:1px solid #ffffff59;border-radius:6px;box-shadow:none;padding:16px 26px;font-family:"Inter",sans-serif;font-weight:600;font-size:16px}
.hero.hx-split .hx-call:hover{border-color:#fff;background:#ffffff0d}
.hero.hx-split .hx-photo::after{background:linear-gradient(0deg,rgba(16,19,24,.78) 0%,rgba(16,19,24,0) 34%)}
.hero.hx-split .hx-photo .hx-bg img{filter:saturate(.7) contrast(1.04)}
.d-chill h2{font-weight:600;letter-spacing:-.03em}
.d-chill .numbered .svc-card::before{background:none;-webkit-text-fill-color:#3a66db;color:#3a66db;font-weight:600}
@media (max-width:560px){.hero.hx-split .hx-cta .btn{flex:1 1 100%;justify-content:center}}
/* neutral palette for the whole page: greys and one cobalt, no pale baby blue */
.d-chill{--paper:#f5f6f8;--ice:#eef1f5;--blue:#3a66db;--blue2:#2f57c4;--navy:#101318;--ink:#111418;--line:rgba(17,20,24,.1);--r:16px}
.d-chill .included{background:#fff}.d-chill .chk{box-shadow:none;border:1px solid var(--line)}.d-chill .chk .ic{border-radius:10px}
.d-chill .numbered .svc-card{box-shadow:none;border:1px solid var(--line)}.d-chill .dur{background:var(--ice);color:var(--ink)}
.d-chill .ptiles .go{background:#fff;color:#111}
/* phone layout of its own (Rivian, Tesla, Dyson on phones): the photo fills the first screen, words sit at the bottom over a dark fade */
@media (max-width:900px){
.hero.hx-split{display:grid;grid-template-columns:1fr;grid-template-rows:auto auto;min-height:0}
.hero.hx-split .hx-field{display:contents}
.hero.hx-split .hx-photo{grid-row:1;grid-column:1;height:auto;min-height:0}
.hero.hx-split .hx-in{grid-row:1;grid-column:1;position:relative;z-index:1;min-height:calc(100svh - 240px);display:flex;flex-direction:column;justify-content:flex-end;padding:140px 20px 26px;box-sizing:border-box}
.hero.hx-split .hx-call{display:none}
.hero.hx-split .hx-photo::after{background:linear-gradient(0deg,#101318 0%,rgba(16,19,24,.94) 36%,rgba(16,19,24,.4) 68%,rgba(16,19,24,.12) 100%)}
.hero.hx-split .hx-photo .hx-bg img{object-position:50% 18%;filter:saturate(.8) contrast(1.04)}
.hero.hx-split .hx-cap{display:none}
.hero.hx-split h1{font-size:clamp(40px,11vw,54px)}
.hero.hx-split .lede{font-size:16.5px;color:#c9ced6;margin:16px 0 24px}
.hero.hx-split .hx-bar{grid-row:2;grid-column:1;padding:0 20px 28px;background:#101318}
.hero.hx-split .hx-bar ol{grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;padding-top:18px}
.hero.hx-split .hx-bar li{padding:0;grid-template-columns:1fr}.hero.hx-split .hx-bar li>span{display:none}
.hero.hx-split .hx-bar b{font-size:15px}.hero.hx-split .hx-bar small{font-size:12px;line-height:1.35}
.d-chill .top .pill{display:none}
.d-chill .bar{background:rgba(16,19,24,.94);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-radius:16px;border:1px solid #ffffff1f}
.d-chill .bar a{color:#e9ecf0;border-radius:10px}.d-chill .bar .b1{background:#3a66db;color:#fff}
.d-chill .ptiles{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin-left:calc(-1 * clamp(18px,4vw,40px));margin-right:calc(-1 * clamp(18px,4vw,40px));padding:4px clamp(18px,4vw,40px) 10px;scrollbar-width:none}
.d-chill .ptiles::-webkit-scrollbar{display:none}
.d-chill .ptiles li{flex:0 0 74%;scroll-snap-align:start}
.d-chill .ptiles li a{aspect-ratio:4/5}.d-chill .ptiles .t{font-size:24px}
.d-chill .pick .head2 p::after{content:" Swipe for more \2192";white-space:nowrap;opacity:.7}
.d-chill .pick ul.ptiles{padding-left:clamp(18px,4vw,40px);padding-right:clamp(18px,4vw,40px);scroll-padding-left:clamp(18px,4vw,40px)}
.d-chill .reviews{background:var(--paper)}
.d-chill .bigscore{display:grid;grid-template-columns:auto auto;column-gap:14px;justify-content:start;align-items:center;text-align:left}
.d-chill .bigscore b{grid-row:1/span 2;font-size:60px;line-height:.9;font-weight:600;color:var(--ink)}
.d-chill .bigscore span{grid-column:2;align-self:end}.d-chill .bigscore small{grid-column:2;align-self:start}
.d-chill .reviews-grid{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin-left:calc(-1 * clamp(18px,4vw,40px));margin-right:calc(-1 * clamp(18px,4vw,40px));padding:4px clamp(18px,4vw,40px) 10px;scroll-padding-left:clamp(18px,4vw,40px);scrollbar-width:none}
.d-chill .reviews-grid::-webkit-scrollbar{display:none}
.d-chill .reviews-grid .rev{flex:0 0 84%;margin:0;scroll-snap-align:start;background:#fff;border:1px solid var(--line)}
}
.pb-chill .pb-bg::after{background:linear-gradient(90deg,#071a3df5,#071a3dcc 45%,#2563ff33)}.pb-chill .eyebrow{color:var(--sky)}
.pb-air{margin-top:30px;width:220px;height:90px;fill:none;stroke:var(--sky);stroke-width:4;stroke-linecap:round;opacity:.85}.pb-air path:nth-child(2){opacity:.6}.pb-air path:nth-child(3){opacity:.35}
.pb-chill .pb-card{background:#fff;padding:78px clamp(26px,3.6vw,46px) clamp(26px,3vw,40px);border-radius:var(--r) var(--r) 18px 18px;box-shadow:0 30px 60px rgba(0,0,0,.45)}
.pb-vent{position:absolute;left:0;right:0;top:0;height:46px;border-radius:var(--r) var(--r) 0 0;background:linear-gradient(#eef4fb,#dfe8f3);border-bottom:2px solid #c9d6e6}
.pb-vent::after{content:"";position:absolute;left:28px;right:120px;top:18px;height:12px;background:repeating-linear-gradient(90deg,#9fb3cc 0 6px,transparent 6px 12px);border-radius:3px;opacity:.7}
.pb-lcd{position:absolute;right:26px;top:9px;background:#0a1f44;color:var(--sky);font-family:var(--head);font-weight:700;font-size:17px;padding:4px 10px;border-radius:6px;letter-spacing:.04em}
""",
"copper": r"""
:root{--paper:#f6f2eb;--ink:#10302f;--line:rgba(16,48,47,.14);--head:"Schibsted Grotesk",sans-serif;--body:"Schibsted Grotesk",sans-serif;--teal:#0f3d3c;--teal2:#16524f;--cu:#c4602f;--cu2:#e8946a;--mint:#d7ebe5;--r:22px;--r-btn:999px;--a:#f3dccd;--st-acc:#e8946a}
.top{background:rgba(246,242,235,.88)}.top .pill,.bar .b1{background:var(--teal);color:#fff}.bar{background:#fff}
h1{font-weight:850;font-size:clamp(48px,6.6vw,92px);letter-spacing:-.04em;line-height:.94}h2{font-weight:800;letter-spacing:-.03em}
h1 mark{color:var(--cu);font-style:italic}
.hero{background:radial-gradient(1200px 600px at 85% 20%,#efe3d5 0%,rgba(239,227,213,0) 60%),var(--paper);overflow:hidden}
.hero-in{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(30px,5vw,70px);align-items:center;padding:clamp(56px,8vw,110px) clamp(18px,4vw,40px)}
.hero .eyebrow{display:inline-flex;align-items:center;gap:10px;color:var(--teal2)}.hero .eyebrow i{width:10px;height:10px;border-radius:50%;background:var(--cu);box-shadow:0 0 0 5px #c4602f26}
.hero .lede{font-size:20px;max-width:520px;margin:22px 0 32px;opacity:.85}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn-1{background:var(--cu);color:#fff;box-shadow:0 10px 24px #c4602f40}.btn-1:hover{background:#ad5226}
.btn-2,.btn-3{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 2px var(--ink)}
.chips{display:flex;gap:12px;margin-top:30px;flex-wrap:wrap}.chip{display:grid;padding:10px 18px;border-radius:999px;background:#fff;box-shadow:0 6px 18px rgba(16,48,47,.08);font-size:14px}
.chip i{font-style:normal;color:#e0a100}.chip small{opacity:.7}
.pic{position:relative;justify-self:center;width:min(520px,100%);aspect-ratio:4/5}
.pipe{position:absolute;right:-28px;top:-28px;width:72%;height:62%;border:16px solid var(--cu);border-left:0;border-bottom:0;border-radius:0 120px 0 0;z-index:0;opacity:.95}
.pipe::after{content:"";position:absolute;right:-24px;bottom:-22px;width:32px;height:26px;border-radius:6px;background:#9c4a22}
.ph-main{position:absolute;inset:0;margin:0;border-radius:200px 200px 28px 28px;overflow:hidden;z-index:1;box-shadow:0 40px 80px rgba(16,48,47,.25)}
.ph-main img{width:100%;height:100%;object-fit:cover}
.callcard{position:absolute;left:-36px;bottom:42px;z-index:2;display:flex;align-items:center;gap:14px;max-width:300px;padding:14px 22px 14px 14px;border-radius:20px;background:var(--teal);color:#fff;box-shadow:0 20px 40px rgba(16,48,47,.3)}
.callcard .cc-i{display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:var(--cu);flex:none}.callcard .cc-i svg{width:26px;height:26px}
.callcard span{display:grid;gap:2px}.callcard b{font-size:20px;letter-spacing:-.01em}.callcard small{font-size:13.5px;line-height:1.35;opacity:.8}
.signs{background:var(--teal);color:#fff;position:relative;overflow:hidden}
.signs::before{content:"";position:absolute;left:-120px;bottom:-120px;width:420px;height:420px;border:22px solid #c4602f33;border-radius:50%}
.sg-head{position:relative;display:grid;grid-template-columns:.9fr 1.1fr;gap:12px clamp(28px,5vw,64px);align-items:end;margin-bottom:clamp(28px,4vw,44px)}.sg-head h2{grid-column:1}.sg-head .sg-k{grid-column:1;grid-row:1;margin:0}.sg-head h2{grid-row:2;margin:0}.sg-head .sg-intro{grid-column:2;grid-row:2;align-self:end;margin:0}
.sg-in{position:relative;display:grid;grid-template-columns:.9fr 1.1fr;gap:16px;align-items:stretch}
.sg-k{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--cu2);margin-bottom:12px}
.signs h2{color:#fff;font-size:clamp(36px,4.4vw,58px);line-height:1;margin:0 0 14px}.sg-intro{font-size:18px;opacity:.8;max-width:440px;margin:0 0 26px}
.sg-ph{position:relative;margin:0;border-radius:24px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 30px 60px rgba(0,0,0,.3);background:#f6f2eb}
.sg-ph img{display:block;flex:1 1 auto;height:0;min-height:240px;width:100%;object-fit:cover}
.sg-ph figcaption{position:relative;border-radius:0;box-shadow:none;display:grid;gap:4px;padding:20px 22px;background:#f6f2eb;color:var(--ink);border-top:1px solid rgba(0,0,0,.06)}
.sg-ph figcaption b{font-size:20px}.sg-ph figcaption span{font-size:14.5px;opacity:.8;margin-bottom:10px}.sg-ph .btn{justify-self:start}
.sg-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:16px}
.sign{position:relative;display:grid;align-content:start;gap:8px;min-height:0;padding:26px;border-radius:24px;background:var(--teal2);border:1px solid #ffffff14;overflow:hidden;transition:transform .2s}
.sign:hover{transform:translateY(-4px)}
.sign:nth-child(2),.sign:nth-child(3){background:#1b5d59}
.sg-n{position:absolute;right:18px;top:6px;font-size:84px;font-weight:850;letter-spacing:-.05em;line-height:1;color:transparent;-webkit-text-stroke:2px #e8946a66}
.sg-i{display:grid;place-items:center;width:56px;height:56px;border-radius:18px;background:var(--cu);color:#fff;margin-bottom:auto}.sg-i svg{width:30px;height:30px}
.sign h3{font-size:22px;margin:40px 0 0;color:#fff}.sign p{margin:0;font-size:15px;line-height:1.45;opacity:.78}
.pick{background:#fff}.ptiles li a{box-shadow:none}.ptiles .t{font-size:clamp(20px,2vw,26px)}.ptiles .go{background:var(--cu);color:#fff}
.included{background:var(--teal);color:#fff}.chk{background:var(--teal2);border-radius:var(--r);padding:34px}.chk h3{font-size:24px;margin-bottom:6px}
.chk .ic{display:block;width:52px;height:52px;padding:13px;border-radius:16px;background:var(--cu);color:#fff;margin-bottom:16px}.checks svg{color:var(--cu2)}
.included .grid[style*="--n:1"]{grid-template-columns:1fr}.included .grid[style*="--n:1"] .checks{grid-template-columns:1fr 1fr}
.pay{background:#fff;border-radius:var(--r);padding:30px;border-top:6px solid var(--cu);box-shadow:0 12px 30px rgba(16,48,47,.07)}
.pay h3{font-size:21px;margin-bottom:6px}.pay.in svg{color:#1d7a5f}.pay.maybe svg{color:var(--cu)}.pay.never svg{color:#9aa9a7}.pay.never{border-top-color:var(--teal2)}
.strip img{border-radius:var(--r);aspect-ratio:4/3}
.reviews{background:var(--mint)}.rev{background:#fff;border-radius:var(--r)}.rev .stars{color:#e0a100}.bigscore{display:grid;justify-items:end}.bigscore b{font-size:80px;line-height:1;color:var(--teal)}.bigscore span{color:#e0a100}
.narrow{max-width:860px}.faq details{background:#fff;border-radius:16px;padding:18px 22px;margin-bottom:10px;border:0}.faq summary::after{color:var(--cu)}
.contact-sec{background:var(--paper)}.card-place{background:var(--teal);color:#fff}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:var(--teal);color:#fff}
@media (max-width:900px){.hero-in{grid-template-columns:1fr}.pic{width:min(420px,88%);margin:10px auto 30px}.pipe{right:-14px;top:-14px;border-width:12px}
.callcard{left:-14px;bottom:24px;max-width:250px;padding:12px 16px 12px 12px}.callcard b{font-size:18px}.callcard .cc-i{width:40px;height:40px}.sg-in,.sg-head{grid-template-columns:1fr}.sg-head .sg-intro{grid-column:1;grid-row:3}.sg-ph img{height:260px;flex:none}.sign h3{margin-top:18px}.included .grid[style*="--n:1"] .checks{grid-template-columns:1fr}}
@media (max-width:560px){.sg-grid{grid-template-columns:1fr}.sg-n{font-size:64px}}

.hx{min-height:clamp(620px,calc(100vh - 110px),800px);display:flex;flex-direction:column;justify-content:flex-end;color:#fff}.hx>.wrap{width:100%;box-sizing:border-box}
.hx .hx-bg img{transform:scaleX(-1);object-position:50% 42%}
.hx .hx-shade{background:linear-gradient(90deg,rgba(8,34,33,.94) 0%,rgba(8,34,33,.82) 34%,rgba(8,34,33,.25) 66%,rgba(8,34,33,.1) 100%),linear-gradient(0deg,rgba(8,34,33,.92) 0%,rgba(8,34,33,0) 42%)}
.hx-pipe{position:absolute;left:0;right:0;bottom:112px;height:0;border-top:3px solid var(--cu);opacity:.9;z-index:0}
.hx-pipe::before{content:"";position:absolute;left:max(clamp(18px,4vw,40px),calc((100vw - 1180px)/2 + clamp(18px,4vw,40px) - 8px));top:-9px;width:16px;height:16px;border-radius:50%;background:var(--cu);box-shadow:0 0 0 6px #c4602f40}
.hx-in{position:relative;padding:clamp(56px,8vh,110px) clamp(18px,4vw,40px) clamp(30px,3.5vw,48px)}.hx:not(.hx-split) h1{font-size:clamp(56px,7.4vw,112px)}
.hx h1{color:#f6f2eb}.hx h1 mark{color:var(--cu2);font-style:italic;background:none}
.hx .lede{color:#e7efed}.hx .eyebrow{color:var(--cu2)}.hx .eyebrow i{background:var(--cu);box-shadow:0 0 0 5px #c4602f40}
.hx .btn-1{background:var(--cu);color:#fff;box-shadow:0 14px 30px rgba(196,96,47,.45)}.hx-link{color:#fff}
.hx-bar{position:relative;padding:0 clamp(18px,4vw,40px) 34px}.hx-bar li>span{color:var(--cu2);opacity:1}.hx-bar b{color:#fff}.hx-bar small{color:#d8e4e1}
@media (max-width:900px){.hx{min-height:0}.hx .hx-bg img{object-position:40% 40%}.hx .hx-shade{background:linear-gradient(0deg,rgba(8,34,33,.96) 0%,rgba(8,34,33,.86) 55%,rgba(8,34,33,.45) 100%)}.hx-pipe{display:none}.hx-in{padding-top:180px}.hx-bar ol{border-top:2px solid var(--cu)}}
.pb-copper .pb-bg::after{background:linear-gradient(90deg,#0f3d3cf5,#0f3d3cd0 45%,#0f3d3c40)}.pb-copper .eyebrow{color:var(--cu2)}
.pb-dial{margin-top:32px;width:110px;height:110px;border-radius:50%;border:8px solid var(--cu);background:#f6f2eb;position:relative;box-shadow:0 10px 24px rgba(0,0,0,.4)}
.pb-dial::before{content:"";position:absolute;inset:10px;border-radius:50%;border:2px dashed #10302f55}
.pb-dial span{position:absolute;left:50%;top:50%;width:4px;height:40px;margin:-38px 0 0 -2px;background:var(--cu);border-radius:2px;transform-origin:50% 38px;transform:rotate(48deg)}
.pb-copper .pb-card{background:#fbf8f2;padding:70px clamp(26px,3.6vw,46px) clamp(26px,3vw,40px);border-radius:var(--r);box-shadow:0 30px 60px rgba(0,0,0,.45);overflow:hidden}
.pb-pipe{position:absolute;left:0;top:0;width:260px;height:60px;fill:none;stroke-linecap:butt}.pb-pipe .pp{stroke:var(--cu);stroke-width:16}.pb-pipe .ph{stroke:var(--cu2);stroke-width:3;opacity:.8}.pb-pipe .pj{fill:#9a4a22}
.pb-copper .pb-tag{position:absolute;right:22px;top:22px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;border:1.5px solid currentColor;padding:4px 8px;opacity:.6}
""",
"garage": r"""
:root{--paper:#f2efe9;--ink:#141518;--line:rgba(20,21,24,.14);--head:"Barlow Condensed",sans-serif;--body:"Barlow",sans-serif;--mono:"JetBrains Mono",monospace;
--g:#141518;--g2:#1d1f23;--sig:#ff5a1f;--red:#a8231a;--r:4px;--r-btn:4px;--st-acc:#ff5a1f}
.top{background:#141518;color:#f2efe9;border-bottom:1px solid #ffffff14}.top nav a{color:#c9c6bf;opacity:1}.top .pill,.bar .b1{background:var(--sig);color:#141518;border-radius:4px}
.bar{background:#141518}.bar a{color:#f2efe9}.bar .b1{color:#141518}
h1,h2,h3{text-transform:uppercase;font-weight:800;letter-spacing:-.01em}h2{font-size:clamp(40px,6vw,76px);line-height:.92}
.btn-1{background:var(--sig);color:#141518}.btn-1:hover{background:#ff7340}.btn-2,.btn-3{background:transparent;color:inherit;box-shadow:inset 0 0 0 2px currentColor}
/* hero */
.hx.gx{min-height:clamp(640px,calc(100vh - 100px),820px);display:flex;flex-direction:column;justify-content:flex-end;color:#f2efe9;background:#141518}
.hx.gx .hx-bg img{object-position:50% 55%;filter:saturate(.75) contrast(1.08)}
.hx.gx .hx-shade{background:linear-gradient(90deg,rgba(20,21,24,.94) 0%,rgba(20,21,24,.78) 38%,rgba(20,21,24,.2) 70%,rgba(20,21,24,.35) 100%),linear-gradient(0deg,rgba(20,21,24,.95) 0%,rgba(20,21,24,0) 40%)}
.gx-slab{position:absolute;top:0;bottom:0;right:0;width:34%;background:var(--sig);clip-path:polygon(42% 0,100% 0,100% 100%,0 100%);opacity:1;z-index:-1}
.gx-rail{position:absolute;left:0;top:0;bottom:0;width:10px;background:var(--sig);z-index:0}
.gx-cap{position:absolute;z-index:1;font-family:var(--mono);font-size:11.5px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:#d9d5cc;opacity:.85}
.gx-cap.c1{left:max(clamp(18px,4vw,40px),calc((100vw - 1180px)/2 + clamp(18px,4vw,40px)));top:26px}.gx-cap.c2{right:clamp(18px,3vw,36px);top:26px;text-align:right;color:#141518;font-weight:700;opacity:1}
.hx.gx>.wrap{width:100%;box-sizing:border-box}.hx.gx .hx-in{position:relative;padding:clamp(96px,11vh,130px) clamp(18px,4vw,40px) clamp(22px,2.6vw,34px)}
.hx.gx h1{font-size:clamp(60px,7.6vw,122px);line-height:.86;letter-spacing:-.01em;margin:18px 0 22px;color:#f2efe9}
.hx.gx h1 mark{color:var(--sig);background:none}
.hx.gx .eyebrow{font-family:var(--mono);font-size:12.5px;letter-spacing:.14em;color:var(--sig);font-weight:700}
.hx.gx .lede{color:#d9d5cc;font-size:clamp(17px,1.4vw,20px)}
.hx.gx .btn-1{box-shadow:none;font-family:var(--head);text-transform:uppercase;letter-spacing:.04em;font-size:20px;padding:18px 30px}
.hx.gx .hx-link{color:#f2efe9}
.hx.gx .hx-bar{padding:0 clamp(18px,4vw,40px) 34px}.hx.gx .hx-bar ol{border-top:1px solid #ffffff2e}
.hx.gx .hx-bar li>span{font-family:var(--mono);font-weight:700;color:var(--sig);opacity:1;letter-spacing:.04em}
.hx.gx .hx-bar b{font-family:var(--head);text-transform:uppercase;font-size:22px;letter-spacing:.01em;color:#f2efe9}.hx.gx .hx-bar small{color:#b9b5ad}
/* picker */
.pick{background:var(--paper)}.ptiles li a{border-radius:4px;box-shadow:none}.ptiles .t{font-family:var(--head);text-transform:uppercase;font-size:clamp(24px,2.4vw,32px);letter-spacing:.01em}
.ptiles .go{background:var(--sig);color:#141518;border-radius:4px}
/* ledger: prices with dotted leaders, [01] numbering */
.ledger{background:#141518;color:#f2efe9}.ledger .head2 p{color:#b9b5ad;opacity:1}
.ledger-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:clamp(24px,4vw,56px);counter-reset:pc}
.ledger .price-card{counter-increment:pc;border-top:3px solid var(--sig);padding-top:22px}
.ledger .price-card h3{font-size:30px;display:flex;gap:14px;align-items:baseline;margin-bottom:10px}
.ledger .price-card h3::before{content:"[0" counter(pc) "]";font-family:var(--mono);font-size:13px;color:var(--sig);letter-spacing:.04em}
.ledger .price-card ul{list-style:none;margin:0;padding:0}
.ledger .price-card li{display:flex;align-items:baseline;gap:10px;padding:13px 0;font-size:18px}
.ledger .price-card li span{display:flex;flex:1;gap:10px;align-items:baseline}.ledger .price-card li span::after{content:"";flex:1;border-bottom:2px dotted #ffffff40;transform:translateY(-4px)}
.ledger .price-card li b{font-family:var(--head);font-size:28px;color:var(--sig);white-space:nowrap}
.ledger .pn{font-family:var(--mono);font-size:12px;color:#9a968e;margin-top:10px;letter-spacing:.02em}
/* services as an index list */
.svc{background:var(--paper)}.svc.index .grid{display:block;counter-reset:sv;list-style:none;margin:0;padding:0}
.svc.index .svc-card{counter-increment:sv;display:grid;grid-template-columns:90px 1fr;gap:6px 24px;padding:26px 0;border-top:1px solid var(--line);background:none;box-shadow:none;border-radius:0}
.svc.index .svc-card::before{content:"[0" counter(sv) "]";font-family:var(--mono);font-size:13px;font-weight:700;color:var(--red);padding-top:10px}
.svc.index .svc-card .ic{display:none}.svc.index .svc-card h3{font-size:clamp(30px,3.4vw,44px);line-height:1}.svc.index .svc-card p{margin:6px 0 0;opacity:.75;max-width:640px;font-size:17px}
.svc.index .dur{display:inline-block;margin-top:10px;font-family:var(--mono);font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--red)}
/* steps, reviews, faq, contact */
.steps{background:var(--sig);color:#141518}.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:0;border-top:2px solid #141518}
.steps-list li{padding:28px 26px 10px 0}.steps-list .num{display:block;font-family:var(--mono);font-weight:700;font-size:14px;margin-bottom:16px}.steps-list .num::before{content:"[0"}.steps-list .num::after{content:"]"}
.steps-list h3{font-size:32px;line-height:.95}.steps-list p{opacity:.8}
.reviews{background:var(--paper)}.rev{background:#fff;border-radius:4px;border-left:4px solid var(--sig)}.rev .stars{color:var(--sig)}
.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-size:96px;line-height:.9}.bigscore span{color:var(--sig)}
.narrow{max-width:860px}.faq details{background:#fff;border-radius:4px;padding:18px 22px;margin-bottom:8px;border:0}.faq summary{font-weight:600}.faq summary::after{color:var(--sig)}
.contact-sec{background:var(--paper)}.contact-sec h2{font-size:clamp(44px,6vw,80px)}.card-place{background:#141518;color:#f2efe9;border-radius:4px}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:#141518;color:#f2efe9}.foot .ft-word,.foot .ft-k{text-transform:uppercase;font-weight:800}
@media (max-width:900px){.gx{min-height:0}.gx-slab{width:44%;opacity:.85}.hx.gx .hx-shade{background:linear-gradient(0deg,rgba(20,21,24,.97) 0%,rgba(20,21,24,.86) 55%,rgba(20,21,24,.4) 100%)}
.hx.gx .hx-in{padding-top:200px}.gx-cap.c2{display:none}.steps-list{grid-template-columns:1fr}.svc.index .svc-card{grid-template-columns:1fr}.svc.index .svc-card::before{padding-top:0}}
@media (max-width:560px){.hx.gx h1{font-size:clamp(54px,15vw,76px)}}

/* prices: a clipboard job card in the workshop */
.pb-garage .pb-bg img{filter:grayscale(.4)}.pb-garage .eyebrow{color:var(--sig)}
.pb-gauge{margin-top:34px;width:180px;height:90px;border-radius:180px 180px 0 0;border:10px solid #ffffff2a;border-bottom:0;position:relative}
.pb-gauge::before{content:"";position:absolute;inset:-10px;border-radius:180px 180px 0 0;border:10px solid transparent;border-top-color:var(--sig);border-left-color:var(--sig);border-bottom:0;transform:rotate(18deg);transform-origin:50% 100%}
.pb-gauge span{position:absolute;left:50%;bottom:0;width:4px;height:70px;margin-left:-2px;background:#fff;transform-origin:50% 100%;transform:rotate(38deg);border-radius:2px}
.pb-garage .pb-card{background:#f4f1ea;padding:58px clamp(24px,3.4vw,44px) clamp(24px,3vw,40px);border-radius:6px;box-shadow:0 30px 60px rgba(0,0,0,.55);font-family:var(--mono,ui-monospace,monospace)}
.pb-clip{position:absolute;left:50%;top:-16px;width:150px;height:44px;margin-left:-75px;background:linear-gradient(#cfd2d6,#8d9196);border-radius:10px 10px 6px 6px;box-shadow:0 6px 10px rgba(0,0,0,.35)}
.pb-clip::after{content:"";position:absolute;left:50%;top:9px;width:44px;height:14px;margin-left:-22px;border-radius:7px;background:#5c6066}
.pb-stripe{position:absolute;left:0;right:0;bottom:0;height:12px;border-radius:0 0 6px 6px;background:repeating-linear-gradient(135deg,var(--sig) 0 14px,#161616 14px 28px)}
.pb-garage .pb-tag{position:absolute;right:22px;top:22px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;border:1.5px solid currentColor;padding:4px 8px;opacity:.6}
.pb-garage .pb-t h3{font-family:inherit;text-transform:uppercase;letter-spacing:.08em;font-size:15px}.pb-garage .pb-t li b{font-family:inherit;font-size:17px}
""",
"groom": r"""
:root{--paper:#fbf6ec;--ink:#1d1b33;--line:rgba(29,27,51,.12);--head:"Fraunces",serif;--body:"DM Sans",sans-serif;--co:#2440c9;--sun:#ffd34d;--pink:#ff9cbc;--r:26px;--r-btn:999px}
.top{background:rgba(251,246,236,.9)}.top .pill,.bar .b1{background:var(--co);color:#fff}.bar{background:#fff}
h1,h2{font-weight:700;letter-spacing:-.025em;font-variation-settings:"SOFT" 100,"WONK" 1}h2{font-size:clamp(38px,5.4vw,68px)}
h1 mark,h2 mark{color:var(--co);font-style:italic;background:none}
.btn-1{background:var(--co);color:#fff;box-shadow:0 12px 26px rgba(36,64,201,.3)}.btn-1:hover{background:#1b33a8}.btn-2,.btn-3{background:#fff;color:var(--ink);box-shadow:inset 0 0 0 2px var(--ink)}
/* hero */
.gr{background:var(--paper);overflow:hidden}
.gr-in{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,4vw,60px);align-items:center;padding:clamp(48px,7vw,96px) clamp(18px,4vw,40px) clamp(64px,8vw,110px)}
.gr .eyebrow{display:inline-block;background:var(--sun);color:var(--ink);padding:8px 14px;border-radius:999px;letter-spacing:.08em}
.gr h1{font-size:clamp(54px,7.2vw,108px);line-height:.92;margin:20px 0 22px}
.gr .lede{font-size:clamp(17px,1.5vw,20px);max-width:500px;margin:0 0 30px;opacity:.85}
.gr .chips{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.gr-art{position:relative;aspect-ratio:1/1;width:min(560px,100%);justify-self:center}
.gr-shape{position:absolute;inset:2%;background:var(--co);border-radius:46% 54% 58% 42% / 52% 44% 56% 48%}.gr-swirl{position:absolute;inset:2%;width:96%;height:96%;color:var(--paper);opacity:.9}.gr-rate{display:flex;align-items:center;gap:10px;margin:26px 0 0;font-size:15px}.gr-rate b{font-family:var(--head);font-size:30px;line-height:1}.gr-rate i{font-style:normal;color:#f0a500;letter-spacing:2px}.gr-rate span{opacity:.75}
.gr-blob{position:absolute;inset:17%;margin:0;overflow:hidden;border-radius:58% 42% 46% 54% / 50% 56% 44% 50%;border:10px solid var(--paper);box-shadow:0 30px 60px rgba(29,27,51,.22)}
.gr-blob img{width:100%;height:100%;object-fit:cover}
.gr-card{position:absolute;left:-4%;bottom:2%;width:40%;margin:0;padding:10px 10px 12px;background:#fff;border-radius:10px;transform:rotate(-7deg);box-shadow:0 20px 40px rgba(29,27,51,.22)}
.gr-card img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:6px}.gr-card figcaption{font-family:var(--head);font-style:italic;font-size:17px;padding:8px 4px 0;text-align:center}
.gr-sticker{position:absolute;right:2%;top:4%;display:grid;place-items:center;width:128px;height:128px;border-radius:50%;background:var(--sun);color:var(--ink);font-family:var(--head);font-weight:700;font-size:19px;line-height:1.05;text-align:center;padding:16px;transform:rotate(10deg);box-shadow:0 14px 28px rgba(29,27,51,.18)}
/* menu cards, tilted like snapshots */
.gr-menu{background:var(--co);color:#fff}.gr-menu .head2 p{opacity:.85}
.gr-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:28px;align-items:start}
.gr-cards .price-card{background:#fff;color:var(--ink);border-radius:18px;padding:28px 26px 22px;box-shadow:0 24px 48px rgba(0,0,0,.18);transform:rotate(-1.6deg)}
.gr-cards .price-card:nth-child(2n){transform:rotate(1.4deg);background:var(--sun)}.gr-cards .price-card:nth-child(3n){background:#ffe3ec}
.gr-cards h3{font-size:28px;margin-bottom:12px}.gr-cards ul{list-style:none;margin:0;padding:0}
.gr-cards li{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1.5px dashed rgba(29,27,51,.22);font-size:17px}.gr-cards li:last-child{border-bottom:0}
.gr-cards li b{font-family:var(--head);font-size:22px;white-space:nowrap}.gr-cards .pn{font-size:13px;opacity:.7;margin:12px 0 0}
/* rest */
.pick{background:var(--paper)}.ptiles li a{border-radius:28px;border:6px solid #fff;box-shadow:0 16px 34px rgba(29,27,51,.12)}.ptiles .go{background:var(--sun);color:var(--ink)}
.included{background:#fff}.chk{background:var(--paper);border-radius:var(--r);padding:30px}.chk h3{font-size:24px;margin-bottom:8px}.checks svg{color:var(--co)}
.chk .ic{display:block;width:52px;height:52px;padding:13px;border-radius:50%;background:var(--sun);color:var(--ink);margin-bottom:14px}
.steps{background:var(--paper)}.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:20px}
.steps-list li{padding:28px;border-radius:var(--r);background:#fff}.steps-list .num{display:inline-grid;place-items:center;width:54px;height:54px;border-radius:50%;background:var(--co);color:#fff;font-family:var(--head);font-weight:700;font-size:24px;margin-bottom:16px}
.steps-list li:nth-child(2) .num{background:var(--pink);color:var(--ink)}.steps-list li:nth-child(3) .num{background:var(--sun);color:var(--ink)}.steps-list h3{font-size:24px}.steps-list p{opacity:.75}
.reviews{background:#fff}.rev{background:var(--paper);border-radius:var(--r)}.rev blockquote{font-family:var(--head);font-size:19px}.rev .stars{color:#f0a500}
.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-size:84px;line-height:1;color:var(--co)}.bigscore span{color:#f0a500}
.narrow{max-width:860px}.faq details{background:#fff;border-radius:18px;padding:18px 22px;margin-bottom:10px;border:0}.faq summary::after{color:var(--co)}
.contact-sec{background:var(--paper)}.card-place{background:var(--co);color:#fff}.card-place #hours th,.card-place #hours td{border-color:#ffffff2a}
.foot{background:var(--ink);color:#fff}
@media (max-width:900px){.gr-in{grid-template-columns:1fr;padding-bottom:70px}.gr-art{width:min(440px,92%);margin-top:10px}.gr-sticker{width:104px;height:104px;font-size:16px}.steps-list{grid-template-columns:1fr}}

/* prices: a bright grooming menu with paw prints */
.pb-groom{background:var(--co)}.pb-groom .pb-bg img{filter:saturate(1.1)}
.pb-groom .pb-bg::after{background:linear-gradient(90deg,#2440c9 0%,#2440c9e0 48%,#2440c933)}
.pb-groom .eyebrow{color:#fff;opacity:.9}.pb-groom .pb-i{opacity:.95}
.pb-paws{display:flex;gap:10px;margin-top:30px}.pb-paws svg{width:40px;height:40px;fill:var(--sun);opacity:.95}
.pb-paws svg:nth-child(odd){transform:rotate(-18deg) translateY(10px)}.pb-paws svg:nth-child(even){transform:rotate(14deg)}
.pb-groom .pb-card{background:#fff;padding:clamp(28px,3.6vw,46px);border-radius:34px;box-shadow:0 26px 50px rgba(0,0,0,.25)}
.pb-bow{position:absolute;right:-18px;top:-18px;width:86px;height:86px;border-radius:50%;background:var(--pink);box-shadow:0 10px 20px rgba(0,0,0,.18)}
.pb-bow{display:grid;place-items:center;transform:rotate(12deg)}.pb-bow svg{width:46px;height:46px;fill:#fff}
.pb-groom .pb-tag{position:absolute;left:clamp(28px,3.6vw,46px);top:-14px;background:var(--ink);color:#fff;font-weight:700;font-size:13px;letter-spacing:.12em;text-transform:uppercase;padding:6px 14px;border-radius:99px}
.pb-groom .pb-tables{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}.pb-groom .pb-t{background:var(--paper);border-radius:20px;padding:18px}
""",
"atelier": r"""
:root{--paper:#eceae5;--ink:#161616;--line:rgba(22,22,22,.14);--head:"Inter Tight",sans-serif;--body:"Inter Tight",sans-serif;--serif:"Instrument Serif",serif;--thread:#b8412c;--r:0px;--r-btn:999px}
.top{background:rgba(236,234,229,.92)}.brand{font-weight:700;letter-spacing:-.02em}.top .pill,.bar .b1{background:var(--ink);color:var(--paper)}.bar{background:#fff}
h1,h2{font-weight:600;letter-spacing:-.045em}h2{font-size:clamp(40px,5.6vw,76px);line-height:.95}
h1 mark,h2 mark{font-family:var(--serif);font-weight:400;font-style:italic;letter-spacing:-.01em;color:var(--thread)}
.btn-1{background:var(--ink);color:var(--paper)}.btn-1:hover{background:#000}.btn-2,.btn-3{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink)}
/* hero: full-bleed photo, the shop's name spread across it */
.at{position:relative;height:clamp(420px,58vh,620px);overflow:hidden;isolation:isolate;background:#222;color:#fff}
.at-bg{position:absolute;inset:0;margin:0;z-index:-2}.at-bg img{width:100%;height:100%;object-fit:cover}
.at-shade{position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(0,0,0,.28) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%)}
.at-k{position:absolute;left:clamp(18px,4vw,40px);top:26px;font-size:13px;font-weight:600;letter-spacing:.14em;text-transform:uppercase}
.at-name{position:absolute;left:clamp(18px,4vw,40px);right:clamp(18px,4vw,40px);bottom:34px;display:flex;justify-content:space-between;align-items:baseline;gap:20px;
 font-size:clamp(28px,3.4vw,52px);font-weight:500;letter-spacing:-.03em;line-height:1;text-shadow:0 2px 24px rgba(0,0,0,.35)}
.at-name span:nth-child(2n){font-family:var(--serif);font-style:italic;font-weight:400}
/* statement band */
.at-band{background:var(--paper)}
.at-band-in{display:grid;grid-template-columns:220px 1fr;gap:clamp(24px,4vw,56px);align-items:start;padding-top:clamp(40px,5vw,64px);padding-bottom:clamp(56px,7vw,96px)}
.at-thumb{margin:8px 0 0}.at-thumb img{width:100%;aspect-ratio:4/5;object-fit:cover}.at-thumb figcaption{font-size:13px;margin-top:10px;opacity:.7}
.at-copy h1{font-size:clamp(44px,5.8vw,92px);line-height:.95;margin:0 0 26px;max-width:15ch}
.at-copy .lede{font-size:clamp(17px,1.5vw,21px);max-width:560px;margin:0 0 30px;opacity:.8}
.at-cta{display:flex;align-items:center;gap:24px;flex-wrap:wrap}.at-cta .btn-1{padding:18px 30px}
.at-link{text-decoration:none;font-size:16.5px;border-bottom:1.5px solid currentColor;padding-bottom:3px}.at-link b{font-weight:700}
.at-rate{display:flex;align-items:center;gap:10px;margin:28px 0 0;padding-top:20px;border-top:1px solid var(--line);font-size:15px;max-width:560px}
.at-rate b{font-size:28px;font-weight:600;letter-spacing:-.03em}.at-rate i{font-style:normal;color:var(--thread);letter-spacing:2px}.at-rate span{opacity:.7}
/* services as an index */
.svc{background:#fff}.svc .head2 h2{max-width:12ch}
.svc.index .grid{display:block;counter-reset:sv}
.svc.index .svc-card{counter-increment:sv;display:grid;grid-template-columns:110px 1fr auto;gap:6px 28px;align-items:baseline;padding:30px 0;border-top:1px solid var(--line);background:none;box-shadow:none;border-radius:0}
.svc.index .svc-card:last-child{border-bottom:1px solid var(--line)}
.svc.index .svc-card::before{content:"0" counter(sv);font-family:var(--serif);font-style:italic;font-size:30px;color:var(--thread)}
.svc.index .svc-card .ic,.svc.index .svc-ph{display:none}.svc.index .svc-card h3{font-size:clamp(28px,3.2vw,44px);font-weight:600;letter-spacing:-.035em;line-height:1}
.svc.index .svc-card p{margin:10px 0 0;opacity:.7;max-width:620px;font-size:17px}.svc.index .svc-tx{display:block}
.svc.index .dur{display:inline-block;margin-top:12px;font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--thread)}
.strip.at-strip{background:#fff}.at-strip .strip-in{grid-template-columns:1.3fr 1fr 1fr;gap:14px;align-items:end}
.at-strip img{border-radius:0;aspect-ratio:4/5}.at-strip figure:first-child img{aspect-ratio:5/4}
/* prices as a ticket */
.at-prices{background:var(--paper)}.at-ticket{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.at-ticket .price-card{background:#fff;padding:30px 30px 24px;border-top:4px solid var(--ink)}
.at-ticket h3{font-size:26px;font-weight:600;letter-spacing:-.03em;margin-bottom:12px}
.at-ticket ul:not(.checks){list-style:none;margin:0;padding:0}.at-ticket li{display:flex;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px dashed var(--line);font-size:17px}
.at-ticket li b{font-family:var(--serif);font-weight:400;font-size:26px;white-space:nowrap}.at-ticket .pn{font-size:13px;opacity:.65;margin:12px 0 0}
.at-ticket .quote .checks li{border:0;padding:4px 0;display:grid;justify-content:stretch}.at-ticket .quote .checks svg{color:var(--thread)}.at-ticket .quote .btn{margin-top:22px}
/* rest */
.steps{background:var(--ink);color:var(--paper)}.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:0}
.steps-list li{padding:28px 28px 8px 0;border-top:1px solid #ffffff2e}.steps-list .num{display:block;font-family:var(--serif);font-style:italic;font-size:56px;line-height:1;color:var(--thread);margin-bottom:14px}
.steps-list h3{font-size:26px;font-weight:600;letter-spacing:-.03em}.steps-list p{opacity:.7}
.reviews{background:#fff}.rev{background:var(--paper);border-radius:0}.rev blockquote{font-family:var(--serif);font-size:26px;line-height:1.2}.rev .stars{color:var(--thread)}
.bigscore{display:grid;justify-items:end}.bigscore b{font-size:84px;font-weight:600;letter-spacing:-.05em;line-height:1}.bigscore span{color:var(--thread)}
.narrow{max-width:860px}.faq summary{font-weight:600;font-size:21px;letter-spacing:-.02em}.faq summary::after{color:var(--thread)}
.contact-sec{background:var(--paper)}.card-place{background:var(--ink);color:var(--paper);border-radius:0}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:var(--ink);color:var(--paper)}
@media (max-width:900px){.at{height:62vh;min-height:420px}.at-name{flex-wrap:wrap;justify-content:flex-start;gap:4px 16px;font-size:clamp(30px,9vw,44px)}
 .at-band-in{grid-template-columns:1fr}.at-thumb{display:none}.svc.index .svc-card{grid-template-columns:56px 1fr}.svc.index .svc-card::before{font-size:24px}
 .at-strip .strip-in{grid-template-columns:1fr 1fr}.at-strip figure:first-child{grid-column:1/-1}.steps-list{grid-template-columns:1fr}}

/* prices: a garment tag on its string, over the cutting table */
.pb-atelier .eyebrow{color:#e9d27a}.pb-atelier .pb-h,.pb-atelier .pb-t h3{font-family:var(--serif);font-weight:400;font-size:30px}.pb-atelier .pb-t li b{font-family:var(--serif);font-weight:400;font-size:22px}
.pb-tape{margin-top:34px;height:30px;max-width:420px;border-radius:3px;background:#e9d27a;
 background-image:repeating-linear-gradient(90deg,#3b2f1a 0 1px,transparent 1px 8px),repeating-linear-gradient(90deg,#3b2f1a 0 1.5px,transparent 1.5px 40px);
 background-size:100% 9px,100% 16px;background-repeat:no-repeat;background-position:top left,top left;box-shadow:0 8px 16px rgba(0,0,0,.35);transform:rotate(-3deg)}
.pb-atelier .pb-card{background:#f6f0e4;padding:clamp(40px,4.4vw,58px) clamp(26px,3.6vw,46px) clamp(26px,3vw,40px);
 clip-path:polygon(14% 0,86% 0,100% 9%,100% 100%,0 100%,0 9%);box-shadow:0 30px 60px rgba(0,0,0,.5);filter:drop-shadow(0 24px 40px rgba(0,0,0,.45))}
.pb-hole{position:absolute;left:50%;top:18px;width:18px;height:18px;margin-left:-9px;border-radius:50%;background:#1b1b1b;box-shadow:inset 0 0 0 4px var(--thread)}
.pb-string{position:absolute;left:50%;top:-60px;width:2px;height:80px;background:var(--thread);transform:rotate(14deg);transform-origin:bottom}
.pb-atelier .pb-c{border-top:1.5px dashed #00000033;padding-top:22px}
""",
"cobbler": r"""
:root{--paper:#f3e9dc;--ink:#1f1712;--line:rgba(31,23,18,.14);--head:"DM Serif Display",serif;--body:"Manrope",sans-serif;--car:#d08a3e;--ox:#7a2e1f;--r:18px;--r-btn:999px}
.top{background:rgba(31,23,18,.92);color:var(--paper)}.top .pill,.bar .b1{background:var(--car);color:var(--ink)}.bar{background:var(--ink)}.bar a{color:var(--paper)}.bar .b1{color:var(--ink)}
h1,h2{font-weight:400;letter-spacing:-.015em}h2{font-size:clamp(40px,5.4vw,72px);line-height:.98}
h1 mark,h2 mark{font-style:italic;color:var(--car)}
.btn-1{background:var(--car);color:var(--ink)}.btn-1:hover{background:#e09a4c}.btn-2,.btn-3{background:transparent;color:inherit;box-shadow:inset 0 0 0 1.5px currentColor}
/* hero: one centred line, work photos pinned around it like a moodboard */
.cb{background:var(--ink);color:var(--paper);overflow:hidden;min-height:clamp(640px,86vh,860px);display:grid;place-items:center}
.cb::before{content:"";position:absolute;inset:0;background:radial-gradient(60% 50% at 50% 50%,rgba(208,138,62,.16),rgba(0,0,0,0) 70%)}
.cb-in{position:relative;z-index:2;text-align:center}
.cb-copy{max-width:720px;margin:0 auto;padding:clamp(60px,8vw,100px) 0}
.cb .eyebrow{color:var(--car);letter-spacing:.18em}.cb h1{font-size:clamp(56px,7.4vw,112px);line-height:.95;margin:18px 0 22px}
.cb .lede{font-size:clamp(17px,1.5vw,20px);max-width:520px;margin:0 auto 30px;opacity:.82}
.cb-cta{display:flex;justify-content:center;align-items:center;gap:24px;flex-wrap:wrap}.cb-cta .btn-1{padding:18px 30px}
.cb-link{text-decoration:none;border-bottom:1.5px solid currentColor;padding-bottom:3px;font-size:16.5px}.cb-link b{font-weight:800}
.cb-rate{display:inline-flex;align-items:center;gap:10px;margin:28px 0 0;font-size:15px}.cb-rate b{font-family:var(--head);font-size:30px;line-height:1}.cb-rate i{font-style:normal;color:var(--car);letter-spacing:2px}.cb-rate span{opacity:.7}
.cb-cards{position:absolute;inset:0;z-index:1;pointer-events:none}
.cb-card{position:absolute;margin:0;background:var(--paper);padding:8px 8px 10px;box-shadow:0 26px 50px rgba(0,0,0,.45);width:clamp(170px,17vw,250px)}
.cb-card img{width:100%;aspect-ratio:4/5;object-fit:cover}
.cb-card figcaption{font-family:var(--head);font-style:italic;color:var(--ink);font-size:17px;padding:8px 4px 0;text-align:center}
.cb-card.c0{left:4%;top:9%;transform:rotate(-8deg)}.cb-card.c1{right:5%;top:7%;transform:rotate(7deg);width:clamp(150px,15vw,220px)}
.cb-card.c2{left:8%;bottom:6%;transform:rotate(5deg);width:clamp(150px,14vw,210px)}.cb-card.c3{right:7%;bottom:8%;transform:rotate(-6deg)}
.cb-card.c2 img,.cb-card.c1 img{aspect-ratio:1/1}
/* rest */
.pick{background:var(--paper)}.ptiles li a{border-radius:var(--r);overflow:hidden}.ptiles .go{background:var(--car);color:var(--ink)}
.svc{background:#fff}.svc-card{background:var(--paper);border-radius:var(--r);padding:28px}.svc-card h3{font-size:28px;margin-bottom:6px}.svc-card p{opacity:.75}
.svc-card .ic{display:block;width:52px;height:52px;padding:13px;border-radius:50%;background:var(--ink);color:var(--car);margin-bottom:16px}
.cb-quote{background:var(--ox);color:var(--paper)}.cb-quote .head2 p{opacity:.85}
.cb-q{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px}
.cb-q .price-card{background:var(--paper);color:var(--ink);border-radius:var(--r);padding:30px}.cb-q h3{font-size:30px;margin-bottom:10px}
.cb-q ul:not(.checks){list-style:none;margin:0;padding:0}.cb-q li{display:flex;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px dashed var(--line)}
.cb-q li b{font-family:var(--head);font-size:24px;white-space:nowrap}.cb-q .checks li{border:0;padding:3px 0;display:grid;justify-content:stretch}.cb-q .checks svg{color:var(--ox)}.cb-q .quote .btn{margin-top:22px}
.steps{background:var(--paper)}.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:20px}
.steps-list li{padding:28px;border-radius:var(--r);background:#fff}.steps-list .num{display:inline-grid;place-items:center;width:54px;height:54px;border-radius:50%;background:var(--ink);color:var(--car);font-family:var(--head);font-size:26px;margin-bottom:16px}
.steps-list h3{font-size:26px}.steps-list p{opacity:.75}
.reviews{background:var(--ink);color:var(--paper)}.rev{background:#ffffff0d;border:1px solid #ffffff1f}.rev blockquote{font-family:var(--head);font-size:24px;line-height:1.25}.rev .stars{color:var(--car)}
.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-size:88px;line-height:1;color:var(--car)}.bigscore span{color:var(--car)}
.narrow{max-width:860px}.faq summary{font-family:var(--head);font-weight:400;font-size:25px}.faq summary::after{color:var(--ox)}
.contact-sec{background:var(--paper)}.card-place{background:var(--ink);color:var(--paper)}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:#140f0b;color:var(--paper)}
@media (max-width:900px){.cb{min-height:0;display:block}.cb-copy{padding:44px 0 20px}.cb-cards{position:relative;inset:auto;display:flex;justify-content:center;gap:0;padding:6px 0 54px}
 .cb-card{position:relative;left:auto!important;right:auto!important;top:auto!important;bottom:auto!important;width:42%!important;margin:0 -10px}
 .cb-card.c2,.cb-card.c3{display:none}.steps-list{grid-template-columns:1fr}}
@media (max-width:900px){.cb{display:flex;flex-direction:column}.cb-in{order:1}.cb-cards{order:2}}

/* prices: a repair ticket with a torn-off stub, over the workbench */
.pb-cobbler .eyebrow{color:var(--car)}
.pb-laces{display:block;margin-top:34px;width:240px;height:80px}.pb-laces .l{fill:none;stroke:var(--car);stroke-width:5;stroke-linecap:round}.pb-laces .e{fill:#1f1712;stroke:#e9dcc6;stroke-width:3}
.pb-cobbler .pb-card{display:grid;grid-template-columns:auto 1fr;background:#f3ead8;border-radius:8px;box-shadow:0 30px 60px rgba(0,0,0,.5);overflow:hidden;
 -webkit-mask:radial-gradient(circle 12px at 0 50%,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 12px at 100% 50%,#0000 98%,#000) right/51% 100% no-repeat}
.pb-stub{display:flex;flex-direction:column;align-items:center;justify-content:space-between;width:64px;padding:24px 0;background:var(--car);border-right:2px dashed #00000055}
.pb-stub b{writing-mode:vertical-rl;transform:rotate(180deg);font-size:13px;letter-spacing:.2em;text-transform:uppercase}
.pb-stub i{width:26px;height:26px;border-radius:50%;border:2px solid #0006}
.pb-cobbler .pb-c{padding:clamp(26px,3.4vw,44px)}.pb-cobbler .pb-ol i{border-bottom-style:dashed}
""",
"framer": r"""
:root{--paper:#f2ede4;--ink:#1d1a16;--line:rgba(29,26,22,.14);--head:"Fraunces",serif;--body:"Figtree",sans-serif;--oak:#9a6a3a;--sage:#56664c;--r:4px;--r-btn:999px}
.top{background:rgba(242,237,228,.94)}.brand{font-family:var(--head);font-weight:600;letter-spacing:-.01em}.top .pill,.bar .b1{background:var(--ink);color:var(--paper)}.bar{background:#fff}
h1,h2{font-family:var(--head);font-weight:500;letter-spacing:-.025em}h2{font-size:clamp(38px,5vw,66px);line-height:1}
h1 mark,h2 mark{background:none;color:var(--oak);font-style:italic;font-weight:400}
.btn-1{background:var(--ink);color:var(--paper)}.btn-1:hover{background:#000}.btn-2,.btn-3{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink)}
.facts-strip{background:var(--ink);color:var(--paper);font-size:14px}
.facts-strip .wrap{display:flex;justify-content:space-between;gap:10px 28px;flex-wrap:wrap;padding-top:10px;padding-bottom:10px}
.facts-strip a,.facts-strip .fs-t{display:inline-flex;align-items:center;gap:8px;color:inherit;text-decoration:none}.facts-strip svg{width:16px;height:16px}
.facts-strip b{color:#a7d892;font-weight:600}.dotp{width:8px;height:8px;border-radius:50%;background:#a7d892}
/* hero: a small gallery wall, frames hung on nails */
.fr{background:var(--paper);overflow:hidden}
.fr-in{display:grid;grid-template-columns:1fr 1.08fr;gap:clamp(28px,5vw,72px);align-items:center;padding-top:clamp(48px,6vw,84px);padding-bottom:clamp(60px,7vw,100px)}
.fr .eyebrow{color:var(--oak)}.fr h1{font-size:clamp(50px,6.4vw,98px);line-height:.97;margin:16px 0 22px}
.fr .lede{font-size:clamp(17px,1.5vw,20px);max-width:500px;margin:0 0 30px;opacity:.8}
.fr-cta{display:flex;align-items:center;gap:24px;flex-wrap:wrap}.fr-cta .btn-1{padding:18px 30px}
.fr-link,.up-link{text-decoration:none;font-size:16.5px;border-bottom:1.5px solid currentColor;padding-bottom:3px}.fr-link b,.up-link b{font-weight:700}
.fr-rate{display:flex;align-items:center;gap:10px;margin:28px 0 0;padding-top:20px;border-top:1px solid var(--line);font-size:15px;max-width:500px}
.fr-rate b{font-family:var(--head);font-size:30px;font-weight:500}.fr-rate i{font-style:normal;color:var(--oak);letter-spacing:2px}.fr-rate span{opacity:.7}
.fr-wall{position:relative;height:clamp(440px,46vw,580px)}
.fr-f{position:absolute;margin:0;padding:12px;background:#2a211a;box-shadow:0 24px 44px rgba(29,26,22,.28),inset 0 0 0 1px #ffffff22}
.fr-f.f0{background:linear-gradient(135deg,#b78752,#8d5f34);left:2%;top:9%;width:44%}
.fr-f.f1{background:#1c1a18;right:3%;top:2%;width:38%}
.fr-f.f2{background:linear-gradient(135deg,#d2b06a,#a98443);right:10%;bottom:3%;width:46%;padding:14px}
.fr-mat{display:block;background:#fbf8f1;padding:clamp(14px,1.8vw,24px);box-shadow:inset 2px 2px 6px rgba(0,0,0,.18)}
.fr-mat img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}.f1 .fr-mat img{aspect-ratio:1/1}.f2 .fr-mat img{aspect-ratio:5/4}
.fr-nail{position:absolute;left:50%;top:-34px;width:96px;height:34px;transform:translateX(-50%);
 background:linear-gradient(to top right,transparent calc(50% - 1px),#7a6a58 calc(50% - .5px),#7a6a58 calc(50% + .5px),transparent calc(50% + 1px)) left/50% 100% no-repeat,
 linear-gradient(to top left,transparent calc(50% - 1px),#7a6a58 calc(50% - .5px),#7a6a58 calc(50% + .5px),transparent calc(50% + 1px)) right/50% 100% no-repeat}
.fr-nail::before{content:"";position:absolute;left:50%;top:-5px;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:#5c4d3e;box-shadow:0 2px 3px #0004}
.fr-st{position:absolute;z-index:3;display:grid;place-items:center;width:124px;height:124px;border-radius:50%;padding:16px;text-align:center;
 font-family:var(--head);font-style:italic;font-size:19px;line-height:1.05;background:var(--sage);color:var(--paper);box-shadow:0 12px 26px rgba(0,0,0,.22)}
.fr-st.s0{left:38%;top:46%;transform:rotate(-12deg)}.fr-st.s1{left:0;bottom:0;background:#e8c36a;color:var(--ink);transform:rotate(9deg)}
/* hand-drawn objects as the menu */
.objs{background:#fff}.obj-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:18px}
.obj-grid a{display:grid;grid-template-columns:1fr auto;align-items:end;gap:6px 12px;height:100%;padding:24px 24px 22px;background:var(--paper);border-radius:var(--r);text-decoration:none;color:inherit;transition:transform .2s}
.obj-grid a:hover{transform:translateY(-3px)}
.obj-art{grid-column:1/-1;width:118px;height:88px;margin:0 0 14px;fill:none;stroke:var(--ink);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.obj-art .st{stroke:var(--oak);stroke-dasharray:3 6}
.obj-grid .t{font-family:var(--head);font-size:24px;font-weight:500;line-height:1.1}.obj-grid .go{font-size:20px;color:var(--oak)}
/* services as gallery wall labels */
.svc{background:var(--paper)}.svc.labels .grid{gap:18px}
.svc.labels .svc-card{background:#fff;border-radius:0;padding:24px 26px;box-shadow:0 1px 0 var(--line);border-left:3px solid var(--oak)}
.svc.labels .svc-card .ic{display:none}.svc.labels h3{font-family:var(--head);font-size:26px;font-weight:500;margin-bottom:6px}.svc.labels p{opacity:.75}
/* prices: a framed order slip hung on a dimmed gallery wall */
.fp{position:relative;background:#1d1a16;color:var(--paper);overflow:hidden}
.fp-bg{position:absolute;inset:0;margin:0}.fp-bg img{width:100%;height:100%;object-fit:cover;display:block}
.fp-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(29,26,22,.92) 0%,rgba(29,26,22,.82) 45%,rgba(29,26,22,.45) 100%)}
.fp-in{position:relative;display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(32px,6vw,90px);align-items:center}
.fp .eyebrow{color:#e8c36a}.fp h2{margin:12px 0 16px;color:var(--paper)}.fp-i{font-size:18px;opacity:.8;max-width:420px;margin:0}
.fp-cs{display:flex;gap:14px;margin-top:36px}
.fp-cs i{width:66px;height:66px;border-top:14px solid;border-left:14px solid;background:#fbf8f1;box-shadow:inset 3px 3px 6px rgba(0,0,0,.25),0 10px 20px rgba(0,0,0,.35)}
.fp-cs .c0{border-color:#a8743f}.fp-cs .c1{border-color:#1b1916}.fp-cs .c2{border-color:#c9a24f}.fp-cs .c3{border-color:#efe9dd}
.fp-frame{position:relative;padding:20px;background:linear-gradient(135deg,#b78752,#8d5f34 60%,#7a4f2b);box-shadow:0 34px 60px rgba(0,0,0,.5),inset 0 0 0 1px #ffffff2e;margin-top:30px}
.fp-frame .fr-nail{top:-40px}
.fp-mat{background:#fbf8f1;color:var(--ink);padding:clamp(24px,3.4vw,44px);box-shadow:inset 3px 3px 10px rgba(0,0,0,.2)}
.fp-ruler{height:16px;margin:0 0 22px;border-bottom:1px solid #1d1a1655;
 background:repeating-linear-gradient(90deg,#1d1a1688 0 1px,transparent 1px 10px) bottom/100% 7px no-repeat,repeating-linear-gradient(90deg,#1d1a16aa 0 1px,transparent 1px 50px) bottom/100% 15px no-repeat}
.fp-body{display:grid;grid-template-columns:118px 1fr;gap:26px;align-items:start}
.fp-dim{width:118px;height:auto;fill:none;stroke:var(--ink);stroke-width:2;stroke-linecap:round}.fp-dim .m{stroke:var(--oak);stroke-dasharray:3 5}
.fp-dim .a{stroke:var(--oak)}.fp-dim text{fill:var(--oak);stroke:none;font:600 11px var(--body);text-anchor:middle}
.fp-l{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--oak);margin:0 0 6px}
.fp-ol{list-style:none;margin:0;padding:0}
.fp-ol li{display:flex;align-items:baseline;gap:12px;padding:13px 0}
.fp-ol .n{font-family:var(--head);font-style:italic;font-size:22px;color:var(--oak);min-width:18px}.fp-ol b{font-weight:500;font-size:17px;white-space:nowrap}
.fp-ol i{flex:1;border-bottom:1.5px solid #1d1a1640;transform:translateY(-3px)}
.fp-t h3{font-family:var(--head);font-size:26px;font-weight:500;margin:0 0 8px}.fp-t ul{list-style:none;margin:0 0 18px;padding:0}
.fp-t li{display:flex;align-items:baseline;gap:10px;padding:10px 0}.fp-t li i{flex:1;border-bottom:1.5px dotted #1d1a1655}.fp-t li b{font-family:var(--head);font-size:22px;font-weight:500}
.fp-mat .btn{margin-top:26px}
@media (max-width:900px){.fp-in{grid-template-columns:1fr}.fp-bg::after{background:rgba(29,26,22,.82)}.fp-body{grid-template-columns:1fr}.fp-dim{width:96px}.fp-cs{margin-top:24px}.fp-cs i{width:48px;height:48px;border-width:11px}}
.fr-prices{background:#fff}.fr-q{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.fr-q .price-card{background:var(--paper);padding:30px;border-radius:0;outline:1px solid var(--line);outline-offset:-10px}
.fr-q h3{font-family:var(--head);font-size:28px;font-weight:500;margin-bottom:10px}.fr-q ul:not(.checks){list-style:none;margin:0;padding:0}
.fr-q li{display:flex;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px dashed var(--line)}.fr-q li b{font-family:var(--head);font-size:24px;font-weight:500}
.fr-q .checks li{border:0;padding:4px 0;display:grid;justify-content:stretch}.fr-q .checks svg{color:var(--oak)}.fr-q .quote .btn{margin-top:22px}
.steps{background:var(--paper)}.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:20px}
.steps-list li{padding:28px;background:#fff}.steps-list .num{display:block;font-family:var(--head);font-style:italic;font-size:54px;line-height:1;color:var(--oak);margin-bottom:12px}
.steps-list h3{font-family:var(--head);font-size:26px;font-weight:500}.steps-list p{opacity:.75}
/* today's hours as an arc */
.harc{background:var(--ink);color:var(--paper)}.harc-in{display:grid;grid-template-columns:1fr 1.25fr;gap:clamp(24px,5vw,70px);align-items:center}
.harc .eyebrow{color:#e8c36a}.harc h2{margin:12px 0}#harc-p{font-size:18px;opacity:.75;margin:0}
.harc-svg{display:block;width:100%;height:auto;overflow:visible}.harc-track{fill:none;stroke:#ffffff45;stroke-width:2;stroke-dasharray:2 9;stroke-linecap:round}
.harc-done{fill:none;stroke:#e8c36a;stroke-width:3;stroke-linecap:round}#harc-dot{fill:#fff;filter:drop-shadow(0 0 10px #e8c36a)}
.harc.shut #harc-dot{display:none}.harc-ends{display:flex;justify-content:space-between;margin-top:10px}
.harc-ends span{display:grid;gap:4px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;opacity:.75}.harc-ends span:last-child{text-align:right}
.harc-ends b{font-family:var(--head);font-size:30px;font-weight:500;letter-spacing:0;text-transform:none}
.reviews{background:#fff}.rev{background:var(--paper);border-radius:0}.rev blockquote{font-family:var(--head);font-size:23px;line-height:1.3}.rev .stars{color:var(--oak)}
.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-size:84px;font-weight:500;line-height:1}.bigscore span{color:var(--oak)}
.narrow{max-width:860px}.faq summary{font-family:var(--head);font-weight:500;font-size:23px}.faq summary::after{color:var(--oak)}
.contact-sec{background:var(--paper)}.card-place{background:var(--ink);color:var(--paper);border-radius:0}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:var(--ink);color:var(--paper)}
@media (max-width:900px){.fr-in{grid-template-columns:1fr}.fr-wall{height:clamp(360px,96vw,460px);margin-top:20px}.fr-st{width:100px;height:100px;font-size:16px}
 .obj-grid{grid-template-columns:1fr 1fr}.obj-art{width:90px;height:68px}.obj-grid .t{font-size:19px}.steps-list{grid-template-columns:1fr}.harc-in{grid-template-columns:1fr}
 .facts-strip .wrap{font-size:13px;gap:6px 18px}}
""",
"upholster": r"""
:root{--paper:#efe6d8;--ink:#1c2b2a;--teal:#1f3b3a;--clay:#c8643b;--mustard:#d9a441;--line:rgba(28,43,42,.15);--head:"Young Serif",serif;--body:"Outfit",sans-serif;--r:14px;--r-btn:999px}
.top{background:var(--teal);color:var(--paper)}.top .pill,.bar .b1{background:var(--clay);color:#fff}.bar{background:var(--teal)}.bar a{color:var(--paper)}
h1,h2{font-family:var(--head);font-weight:400;letter-spacing:-.02em}h2{font-size:clamp(38px,5vw,64px);line-height:1.02}
h2 mark{background:none;color:var(--clay)}h1 mark{background:none;color:var(--mustard)}
.btn-1{background:var(--clay);color:#fff}.btn-1:hover{background:#b5552f}.btn-2,.btn-3{background:transparent;color:inherit;box-shadow:inset 0 0 0 1.5px currentColor}
.facts-strip{background:#162b2a;color:var(--paper);font-size:14px}
.facts-strip .wrap{display:flex;justify-content:space-between;gap:10px 28px;flex-wrap:wrap;padding-top:10px;padding-bottom:10px}
.facts-strip a,.facts-strip .fs-t{display:inline-flex;align-items:center;gap:8px;color:inherit;text-decoration:none}.facts-strip svg{width:16px;height:16px}
.facts-strip b{color:var(--mustard);font-weight:600}.dotp{width:8px;height:8px;border-radius:50%;background:var(--mustard)}
/* hero: copy on deep teal, the work photo with a stitched edge and a strip of fabric swatches */
.up{display:grid;grid-template-columns:1fr 1fr;background:var(--teal);color:var(--paper);min-height:clamp(560px,78vh,760px)}
.up-copy{display:flex;flex-direction:column;justify-content:center;padding:clamp(48px,6vw,90px) clamp(18px,5vw,80px)}
.up-label{display:block;font-size:14.5px;line-height:1.35;opacity:.85;margin-bottom:26px}
.up h1{font-size:clamp(48px,5.8vw,88px);line-height:1;margin:0 0 22px;max-width:12ch}.up .lede{font-size:clamp(17px,1.5vw,20px);max-width:470px;margin:0 0 30px;opacity:.85}
.up-cta{display:flex;align-items:center;gap:24px;flex-wrap:wrap}.up-cta .btn-1{padding:18px 30px}
.up-rate{display:flex;align-items:center;gap:10px;margin:30px 0 0;font-size:15px}.up-rate b{font-family:var(--head);font-size:30px;line-height:1}
.up-rate i{font-style:normal;color:var(--mustard);letter-spacing:2px}.up-rate span{opacity:.75}
.up-ph{position:relative;margin:0;min-height:100%}.up-ph>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.up-ph::after{content:"";position:absolute;inset:18px;border:2px dashed rgba(255,255,255,.75);border-radius:6px;pointer-events:none}
.up-sw{position:absolute;left:clamp(26px,3vw,40px);bottom:clamp(30px,4vw,46px);z-index:2;background:var(--paper);color:var(--ink);padding:12px 14px 10px;border-radius:10px;box-shadow:0 16px 34px rgba(0,0,0,.3)}
.up-sw .sw{display:flex;gap:8px}.up-sw i{display:block;width:44px;height:44px;border-radius:4px;background:var(--c);outline:1.5px dashed rgba(255,255,255,.7);outline-offset:-6px}
.up-sw i:nth-child(odd){transform:rotate(-3deg)}.up-sw span{display:block;margin-top:9px;font-size:13px;font-weight:600}
.marquee{background:var(--mustard);color:var(--ink);font-family:var(--head);font-size:clamp(24px,2.6vw,34px);padding:12px 0}
.objs{background:var(--paper)}.obj-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:18px}
.obj-grid a{display:grid;grid-template-columns:1fr auto;align-items:end;gap:6px 12px;height:100%;padding:24px 24px 22px;background:#fff;border-radius:var(--r);text-decoration:none;color:inherit;transition:transform .2s}
.obj-grid a:hover{transform:translateY(-3px)}
.obj-art{grid-column:1/-1;width:118px;height:88px;margin:0 0 14px;fill:none;stroke:var(--teal);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.obj-art .st{stroke:var(--clay);stroke-dasharray:3 6}
.obj-grid .t{font-family:var(--head);font-size:23px;line-height:1.1}.obj-grid .go{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--clay);color:#fff;font-size:17px}
.svc{background:#fff}.svc-card{background:var(--paper);border-radius:var(--r);padding:28px}.svc-card h3{font-family:var(--head);font-size:26px;font-weight:400;margin-bottom:6px}.svc-card p{opacity:.75}
.svc-card .ic{display:block;width:52px;height:52px;padding:13px;border-radius:50%;background:var(--teal);color:var(--mustard);margin-bottom:16px}
.up-prices{background:var(--paper)}.up-q{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.up-q .price-card{background:#fff;border-radius:var(--r);padding:30px;outline:2px dashed var(--line);outline-offset:-10px}
.up-q h3{font-family:var(--head);font-weight:400;font-size:28px;margin-bottom:10px}.up-q ul:not(.checks){list-style:none;margin:0;padding:0}
.up-q li{display:flex;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px dashed var(--line)}.up-q li b{font-family:var(--head);font-weight:400;font-size:24px}
.up-q .checks li{border:0;padding:4px 0;display:grid;justify-content:stretch}.up-q .checks svg{color:var(--clay)}.up-q .quote .btn{margin-top:22px}
/* steps as a timeline */
.steps{background:#fff}.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:24px}
.steps.tl .steps-list{position:relative}.steps.tl .steps-list::before{content:"";position:absolute;left:0;right:0;top:27px;border-top:2px dashed var(--clay)}
.steps-list li{position:relative;padding:0 10px 0 0}.steps-list .num{position:relative;display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--teal);color:var(--paper);font-family:var(--head);font-size:24px;margin-bottom:18px}
.steps-list .when{display:block;font-size:12.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--clay);margin-bottom:6px}
.steps-list h3{font-family:var(--head);font-weight:400;font-size:25px}.steps-list p{opacity:.75}
.reviews{background:var(--teal);color:var(--paper)}.rev{background:#ffffff10;border:1px solid #ffffff22;border-radius:var(--r)}.rev blockquote{font-family:var(--head);font-size:22px;line-height:1.35}.rev .stars{color:var(--mustard)}
.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-size:84px;line-height:1;color:var(--mustard)}.bigscore span{color:var(--mustard)}
.narrow{max-width:860px}.faq summary{font-family:var(--head);font-weight:400;font-size:23px}.faq summary::after{color:var(--clay)}
.contact-sec{background:var(--paper)}.card-place{background:var(--teal);color:var(--paper)}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:#132625;color:var(--paper)}
@media (max-width:900px){.up{grid-template-columns:1fr;min-height:0}.up-ph{min-height:0;aspect-ratio:4/3.4}.up-copy{padding:40px 22px 36px}
 .up-sw i{width:34px;height:34px}.obj-grid{grid-template-columns:1fr 1fr}.obj-art{width:90px;height:68px}.obj-grid .t{font-size:19px}
 .steps-list{grid-template-columns:1fr}.steps.tl .steps-list::before{left:27px;right:auto;top:0;bottom:0;border-top:0;border-left:2px dashed var(--clay)}
 .steps.tl li{padding-left:76px}.steps.tl .num{position:absolute;left:0;top:0}.facts-strip .wrap{font-size:13px;gap:6px 18px}}@media (max-width:600px){.obj-grid{grid-template-columns:1fr;gap:10px}
 .obj-grid a{grid-template-columns:64px 1fr auto;align-items:center;gap:14px;padding:12px 16px 12px 12px;height:auto}
 .obj-art{grid-column:auto;width:64px;height:48px;margin:0}.obj-grid .t{font-size:20px}
 .obj-grid .go{width:30px;height:30px;font-size:15px;background:none;color:var(--clay);box-shadow:inset 0 0 0 1.5px var(--clay)}}


/* prices: a fabric swatch book with a tape measure, over the sofa */
.pb-upholster .eyebrow{color:#d9a441}
.pb-sw{display:flex;margin-top:34px}.pb-sw i{width:64px;height:86px;margin-right:-14px;border-radius:6px 6px 0 0;box-shadow:0 10px 18px rgba(0,0,0,.4);border-bottom:6px solid #00000033}
.pb-sw .s0{background:repeating-linear-gradient(45deg,#c8643b 0 6px,#b4552f 6px 12px);transform:rotate(-8deg)}
.pb-sw .s1{background:repeating-linear-gradient(-45deg,#d9a441 0 5px,#c8922f 5px 10px);transform:rotate(-3deg)}
.pb-sw .s2{background:repeating-linear-gradient(90deg,#6f8a7a 0 3px,#627c6d 3px 6px);transform:rotate(2deg)}
.pb-sw .s3{background:repeating-linear-gradient(0deg,#3d5a80 0 4px,#344f72 4px 8px);transform:rotate(6deg)}
.pb-sw .s4{background:repeating-linear-gradient(45deg,#e8dcc8 0 4px,#dccdb4 4px 8px);transform:rotate(10deg)}
.pb-upholster .pb-card{background:#fbf7ef;padding:clamp(28px,3.6vw,46px) clamp(28px,3.6vw,46px) clamp(28px,3.6vw,46px) clamp(58px,5vw,74px);border-radius:var(--r,14px);box-shadow:0 30px 60px rgba(0,0,0,.5);outline:2px dashed #c8643b99;outline-offset:-12px}
.pb-measure{position:absolute;left:0;top:0;bottom:0;width:34px;border-radius:var(--r,14px) 0 0 var(--r,14px);background:#e9c46a;
 background-image:repeating-linear-gradient(0deg,#3a2a14 0 1px,transparent 1px 8px),repeating-linear-gradient(0deg,#3a2a14 0 1.5px,transparent 1.5px 40px);background-size:10px 100%,18px 100%;background-repeat:no-repeat}
.pb-upholster .pb-ol .n{display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#f0d08a,#a07a2a);color:#2a1c08;font-size:13px}
""",
"tuner": r"""
:root{--paper:#f4efe4;--ink:#16130f;--line:rgba(22,19,15,.14);--head:"DM Serif Display",serif;--body:"DM Sans",sans-serif;--brass:#b8914a;--felt:#9e2b25;--r:6px;--r-btn:999px}
.top{background:#16130f;color:#f4efe4}.brand{font-family:var(--head)}.top .pill,.bar .b1{background:var(--brass);color:#16130f}.bar{background:#16130f}.bar a{color:#f4efe4}.bar .b1{color:#16130f}
h1,h2{font-family:var(--head);font-weight:400;letter-spacing:-.015em}h2{font-size:clamp(38px,5vw,64px);line-height:1.02}
h1 mark,h2 mark{background:none;color:var(--brass);font-style:italic}
.btn-1{background:var(--brass);color:#16130f}.btn-1:hover{background:#cda560}.btn-2,.btn-3{background:transparent;color:inherit;box-shadow:inset 0 0 0 1.5px currentColor}
.contact-sec .btn-1{color:#16130f}
.facts-strip{background:#0d0b09;color:var(--paper);font-size:14px}
.facts-strip .wrap{display:flex;justify-content:space-between;gap:10px 28px;flex-wrap:wrap;padding-top:10px;padding-bottom:10px}
.facts-strip a,.facts-strip .fs-t{display:inline-flex;align-items:center;gap:8px;color:inherit;text-decoration:none}.facts-strip svg{width:16px;height:16px}
.facts-strip b{color:#d8b46a;font-weight:600}.dotp{width:8px;height:8px;border-radius:50%;background:#d8b46a}
/* hero: a full-bleed photo of a piano in a room, words on a dark wash, and a row of keys */
.tn{position:relative;display:flex;flex-direction:column;justify-content:flex-end;min-height:clamp(600px,86vh,820px);background:#16130f;color:var(--paper);overflow:hidden}
.tn-bg{position:absolute;inset:0;margin:0}.tn-bg img{width:100%;height:100%;object-fit:cover;display:block}
.tn-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(22,19,15,.94) 0%,rgba(22,19,15,.78) 42%,rgba(22,19,15,.18) 78%,rgba(22,19,15,.05) 100%),linear-gradient(0deg,rgba(22,19,15,.6),transparent 40%)}
.tn-in{position:relative;display:grid;grid-template-columns:minmax(0,640px) 1fr;align-items:end;gap:40px;width:100%;padding-top:110px;padding-bottom:clamp(56px,7vw,96px)}
.tn .eyebrow{color:#d8b46a}.tn h1{font-size:clamp(52px,7vw,108px);line-height:.95;margin:16px 0 24px}
.tn .lede{font-size:clamp(17px,1.5vw,20px);max-width:520px;margin:0 0 32px;opacity:.85}
.tn-cta{display:flex;align-items:center;gap:24px;flex-wrap:wrap}.tn-cta .btn-1{padding:18px 30px}
.tn-link{color:inherit;text-decoration:none;font-size:16.5px;border-bottom:1.5px solid currentColor;padding-bottom:3px}.tn-link b{font-weight:700}
.tn-rate{display:flex;align-items:center;gap:10px;margin:30px 0 0;padding-top:20px;border-top:1px solid #ffffff2e;font-size:15px;max-width:520px}
.tn-rate b{font-family:var(--head);font-size:30px;font-weight:400}.tn-rate i{font-style:normal;color:#d8b46a;letter-spacing:2px}.tn-rate span{opacity:.75}
.tn-sts{position:relative;justify-self:end;align-self:start;display:flex;gap:16px;align-items:flex-start;padding-top:40px}
.tn-st{display:grid;place-items:center;width:132px;height:132px;border-radius:50%;padding:16px;text-align:center;
 font-family:var(--head);font-style:italic;font-size:19px;line-height:1.05;background:var(--felt);color:var(--paper);box-shadow:0 12px 26px rgba(0,0,0,.4);transform:rotate(-8deg)}
.tn-st.s1{background:var(--paper);color:var(--ink);transform:rotate(7deg) translateY(46px)}
.tn-keys{height:70px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='336' height='70'%3E%3Crect width='336' height='70' fill='%23f4efe4'/%3E%3Cg fill='%2316130f'%3E%3Crect x='47' width='2' height='70'/%3E%3Crect x='95' width='2' height='70'/%3E%3Crect x='143' width='2' height='70'/%3E%3Crect x='191' width='2' height='70'/%3E%3Crect x='239' width='2' height='70'/%3E%3Crect x='287' width='2' height='70'/%3E%3Crect x='335' width='2' height='70'/%3E%3Crect x='34' width='28' height='42' rx='2'/%3E%3Crect x='82' width='28' height='42' rx='2'/%3E%3Crect x='178' width='28' height='42' rx='2'/%3E%3Crect x='226' width='28' height='42' rx='2'/%3E%3Crect x='274' width='28' height='42' rx='2'/%3E%3C/g%3E%3C/svg%3E") repeat-x left top;border-top:3px solid var(--felt)}
/* hand-drawn objects as the menu */
.objs{background:var(--paper)}.obj-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:18px}
.obj-grid a{display:grid;grid-template-columns:1fr auto;align-items:end;gap:6px 12px;height:100%;padding:24px 24px 22px;background:#fff;border-radius:var(--r);text-decoration:none;color:inherit;transition:transform .2s}
.obj-grid a:hover{transform:translateY(-3px)}
.obj-art{grid-column:1/-1;width:118px;height:88px;margin:0 0 14px;fill:none;stroke:var(--ink);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.obj-art .st{stroke:var(--felt);stroke-dasharray:3 6}
.obj-grid .t{font-family:var(--head);font-size:24px;line-height:1.1}.obj-grid .go{font-size:20px;color:var(--brass)}
/* services as labels with a brass edge */
.svc{background:#fff}.svc.labels .grid{gap:18px}
.svc.labels .svc-card{background:var(--paper);border-radius:0;padding:24px 26px;border-left:3px solid var(--brass)}
.svc.labels .svc-card .ic{display:none}.svc.labels h3{font-family:var(--head);font-size:26px;font-weight:400;margin-bottom:6px}.svc.labels p{opacity:.75}
/* inside your piano: a drawing with numbered parts */
.tn-anat{background:#fff}.tn-anat-in{display:grid;grid-template-columns:1.15fr .85fr;gap:clamp(28px,5vw,64px);align-items:center}
.tn-svg{width:100%;height:auto;display:block}
.tn-svg .case{fill:#1f1b16}.tn-svg .sb{fill:#c9a46a;opacity:.95}.tn-svg .str{stroke:#f6e7c4;stroke-width:1.2;opacity:.85}
.tn-svg .pin{fill:#e9e2d4}.tn-svg .ham{stroke:var(--felt);stroke-width:7;stroke-linecap:round}.tn-svg .kbd{fill:#f8f4ea;stroke:#1f1b16;stroke-width:2}
.tn-svg .kl{stroke:#1f1b16;stroke-width:1}.tn-svg .kb{fill:#1f1b16}.tn-svg .lid{stroke:#1f1b16;stroke-width:6;stroke-linecap:round}
.tn-svg .spot circle{fill:var(--brass);stroke:#fff;stroke-width:3}.tn-svg .spot text{font:700 15px var(--body);fill:#16130f;text-anchor:middle}
.tn-parts{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.tn-parts li{display:grid;grid-template-columns:44px 1fr;gap:14px;align-items:start;padding:14px 0;border-bottom:1px solid var(--line)}
.tn-parts .n{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--brass);color:var(--ink);font-weight:700}
.tn-parts h3{font-family:var(--head);font-weight:400;font-size:24px;margin:2px 0 4px}.tn-parts p{margin:0;opacity:.75}
/* services as alternating photo rows */
.tn-svc{background:var(--paper)}.tn-row{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(28px,5vw,72px);align-items:center;margin-top:clamp(28px,4vw,56px)}
.tn-row.r figure{order:2}.tn-row figure{margin:0;aspect-ratio:4/3;overflow:hidden;border-radius:var(--r)}
.tn-row img{width:100%;height:100%;object-fit:cover;display:block}
.tn-n{display:block;font-family:var(--head);font-style:italic;font-size:46px;color:var(--brass);line-height:1;margin-bottom:10px}
.tn-row h3{font-family:var(--head);font-weight:400;font-size:clamp(30px,3vw,42px);margin-bottom:12px}.tn-row p{font-size:18px;opacity:.78;max-width:440px}
/* prices: a concert programme card on a dark photo band */
.tn-pr{position:relative;background:#16130f;color:var(--paper);overflow:hidden}
.tn-pr-bg{position:absolute;inset:0;margin:0}.tn-pr-bg img{width:100%;height:100%;object-fit:cover;filter:grayscale(.2)}
.tn-pr-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(22,19,15,.25),rgba(22,19,15,.85) 60%)}
.tn-pr-in{position:relative;display:flex;justify-content:flex-end}
.tn-prog{width:min(100%,520px);background:var(--paper);color:var(--ink);padding:clamp(28px,4vw,48px);border-radius:4px;box-shadow:0 30px 60px rgba(0,0,0,.45);
 outline:1px solid var(--brass);outline-offset:-14px;text-align:center}
.tn-prog .eyebrow{color:var(--felt)}.tn-prog h2{font-size:clamp(36px,4vw,52px);margin:10px 0 10px}.tn-pi{opacity:.75;margin:0 0 18px}
.tn-pl{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--felt);margin:22px 0 8px}
.tn-prog ol{list-style:none;margin:0 0 26px;padding:0;text-align:left}
.tn-prog li{display:flex;align-items:baseline;gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}
.tn-prog .rn{font-family:var(--head);font-style:italic;color:var(--brass);min-width:28px}.tn-prog li b{font-weight:500;font-size:17px}
.tn-prog li i{flex:1;border-bottom:2px dotted #b8914a88;transform:translateY(-4px)}.tn-prog .nt{color:var(--brass)}
/* one big quote */
.tn-rev{background:var(--paper)}.tn-rev .eyebrow{color:var(--felt)}
.tn-q1{margin:18px 0 0}.tn-q1 blockquote{margin:12px 0;font-family:var(--head);font-style:italic;font-size:clamp(32px,4.4vw,60px);line-height:1.1;max-width:20ch}
.tn-q1 cite,.tn-q2 cite{font-style:normal;font-size:15px;opacity:.7}.tn-rev .stars{color:var(--brass);letter-spacing:2px}
.tn-qs{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;margin-top:40px;align-items:start}
.tn-q2{margin:0;background:#fff;border-radius:var(--r);padding:24px}.tn-q2 blockquote{margin:8px 0;font-family:var(--head);font-size:21px;line-height:1.3}
.tn-score{display:grid;align-content:start;padding:24px;border-left:3px solid var(--brass)}.tn-score b{font-family:var(--head);font-weight:400;font-size:72px;line-height:1}.tn-score span{color:var(--brass)}
/* steps as a timeline */
.steps{background:#fff}.steps-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:24px}
.steps.tl .steps-list{position:relative}.steps.tl .steps-list::before{content:"";position:absolute;left:0;right:0;top:27px;border-top:2px dashed var(--brass)}
.steps-list li{position:relative;padding:0 10px 0 0}.steps-list .num{position:relative;display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--ink);color:var(--paper);font-family:var(--head);font-size:24px;margin-bottom:18px}
.steps-list .when{display:block;font-size:12.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--felt);margin-bottom:6px}
.steps-list h3{font-family:var(--head);font-weight:400;font-size:25px}.steps-list p{opacity:.75}
/* today's hours as an arc */
.harc{background:var(--ink);color:var(--paper)}.harc-in{display:grid;grid-template-columns:1fr 1.25fr;gap:clamp(24px,5vw,70px);align-items:center}
.harc .eyebrow{color:#d8b46a}.harc h2{margin:12px 0}#harc-p{font-size:18px;opacity:.75;margin:0}
.harc-svg{display:block;width:100%;height:auto;overflow:visible}.harc-track{fill:none;stroke:#ffffff45;stroke-width:2;stroke-dasharray:2 9;stroke-linecap:round}
.harc-done{fill:none;stroke:#d8b46a;stroke-width:3;stroke-linecap:round}#harc-dot{fill:#fff;filter:drop-shadow(0 0 10px #d8b46a)}
.harc.shut #harc-dot{display:none}.harc-ends{display:flex;justify-content:space-between;margin-top:10px}
.harc-ends span{display:grid;gap:4px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;opacity:.75}.harc-ends span:last-child{text-align:right}
.harc-ends b{font-family:var(--head);font-size:30px;font-weight:400;letter-spacing:0;text-transform:none}
.reviews{background:#fff}.rev{background:var(--paper);border-radius:var(--r)}.rev blockquote{font-family:var(--head);font-size:22px;line-height:1.3}.rev .stars{color:var(--brass)}
.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-size:84px;font-weight:400;line-height:1}.bigscore span{color:var(--brass)}
.narrow{max-width:860px}.faq summary{font-family:var(--head);font-weight:400;font-size:23px}.faq summary::after{color:var(--felt)}
.contact-sec{background:var(--paper)}.card-place{background:var(--ink);color:var(--paper);border-radius:var(--r)}.card-place #hours th,.card-place #hours td{border-color:#ffffff22}
.foot{background:#0d0b09;color:var(--paper)}
@media (max-width:900px){.tn{min-height:0}.tn-in{grid-template-columns:1fr;padding-top:220px}.tn-bg::after{background:linear-gradient(0deg,rgba(22,19,15,.96) 0%,rgba(22,19,15,.88) 55%,rgba(22,19,15,.25) 100%)}.tn-sts{position:absolute;right:16px;top:20px;padding:0}.tn-st{width:96px;height:96px;font-size:15px}.tn-st.s1{transform:rotate(7deg) translateY(30px)}.tn-anat-in,.tn-row{grid-template-columns:1fr}.tn-row.r figure{order:0}.tn-pr-in{justify-content:center}.tn-pr-bg::after{background:rgba(22,19,15,.6)}
 .obj-grid{grid-template-columns:1fr 1fr}.obj-art{width:90px;height:68px}.obj-grid .t{font-size:19px}.harc-in{grid-template-columns:1fr}
 .steps-list{grid-template-columns:1fr}.steps.tl .steps-list::before{left:27px;right:auto;top:0;bottom:0;border-top:0;border-left:2px dashed var(--brass)}
 .steps.tl li{padding-left:76px}.steps.tl .num{position:absolute;left:0;top:0}.tn-keys{height:54px;background-size:auto 54px}.facts-strip .wrap{font-size:13px;gap:6px 18px}}
""",
"studio": r"""
:root{--paper:#f3ede3;--ink:#121212;--line:rgba(18,18,18,.14);--head:"Instrument Serif",serif;--body:"Inter Tight",sans-serif;--gold:#d8a24a;--r:0px;--r-btn:999px}
.top{background:rgba(18,18,18,.9);color:#f3ede3}.top .pill,.bar .b1{background:var(--gold);color:#121212}.bar{background:#121212}.bar a{color:#f3ede3}.bar .b1{color:#121212}
h1,h2{font-weight:400;letter-spacing:-.02em}h1{font-size:clamp(72px,11vw,168px);line-height:.85}h2{font-size:clamp(48px,7vw,96px);line-height:.9}
h1 mark,h2 mark{background:none;color:var(--gold);font-style:italic}
.hero{background:#121212;color:#f3ede3;overflow:hidden}
.hero-in{display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(24px,4vw,60px);align-items:center;padding:clamp(50px,7vw,100px) clamp(18px,4vw,40px)}
.hero .eyebrow{color:var(--gold)}.hero h1{margin:16px 0}.hero .lede{font-size:19px;opacity:.8;max-width:440px;margin:0 0 28px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn-1{background:var(--gold);color:#121212}.btn-2,.btn-3{background:transparent;color:#f3ede3;border:1.5px solid #f3ede355}
.contact-sec .btn-1{color:#121212}
.status-hero{display:flex;gap:12px;flex-wrap:wrap;margin-top:32px}.chip{display:grid;padding:10px 16px;border:1px solid #f3ede333;border-radius:999px;font-size:14px}.chip i{font-style:normal;color:var(--gold)}.chip small{opacity:.7}.chip.chip-rate{background:#ffffff0a;border-color:#f3ede326}
.mosaic{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:240px 240px;gap:12px}
.mosaic{position:relative}.sticker-r{position:absolute;left:44%;top:46%;width:136px;height:136px;border-radius:50%;background:#e8ff3a;color:#121212;display:grid;place-items:center;text-align:center;
 font-family:var(--head);font-style:italic;font-size:24px;line-height:1;padding:18px;transform:rotate(-14deg);box-shadow:0 14px 30px #0008;z-index:2}
.m{margin:0;overflow:hidden}.m img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.m:hover img{transform:scale(1.05)}
.m0{grid-row:span 2;border-radius:300px 300px 0 0}.m1{border-radius:0 80px 0 0}.m3{border-radius:0 0 80px 0}
.marquee{background:var(--gold);color:#121212;font-family:var(--head);font-size:44px;font-style:italic;padding:10px 0}
.board{background:var(--paper)}.menu{list-style:none;margin:0;padding:0;columns:2;column-gap:60px}
.menu li{break-inside:avoid;display:flex;align-items:baseline;gap:12px;padding:22px 0;border-bottom:1px solid var(--line)}
.menu .nm{display:grid}.menu .nm b{font-family:var(--head);font-weight:400;font-size:32px;line-height:1.05}.menu small{opacity:.65;font-size:14px}
.menu .lead{flex:1;border-bottom:1px dotted #0005;transform:translateY(-6px)}.menu .pr{font-weight:700;font-size:20px}
.menu .nm .tag{justify-self:start;margin:6px 0 2px}
.tag{display:inline-block;margin-left:10px;padding:3px 10px;border-radius:999px;background:#121212;color:var(--gold);font-style:normal;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;vertical-align:middle;font-family:var(--body)}
.book{padding:8px 16px;border-radius:999px;background:#121212;color:#f3ede3;text-decoration:none;font-weight:700;font-size:13px}
.team{background:#121212;color:#f3ede3}.person{text-align:center}.av{display:grid;place-items:center;width:150px;height:190px;margin:0 auto 16px;border-radius:999px 999px 0 0;background:linear-gradient(160deg,#2a2a2a,#3d3324);font-family:var(--head);font-size:54px;color:var(--gold);object-fit:cover}
.person h3{font-family:var(--head);font-weight:400;font-size:30px}.role{display:block;color:var(--gold);font-size:13px;text-transform:uppercase;letter-spacing:.12em;margin-top:6px}.person p{opacity:.7}
.strip.film{background:#121212}.strip-in{display:grid;grid-template-columns:repeat(var(--n),1fr);gap:10px;padding:0 0 clamp(50px,7vw,90px)}.strip img{width:100%;aspect-ratio:3/4;object-fit:cover;filter:grayscale(.2) contrast(1.05)}
.reviews{background:var(--paper)}.rev{background:transparent;border-top:2px solid #121212;padding:24px 0}.rev blockquote{font-family:var(--head);font-size:30px;line-height:1.15}.rev .stars{color:var(--gold)}
.bigscore{display:grid;justify-items:end}.bigscore b{font-family:var(--head);font-weight:400;font-size:100px;line-height:.9}.bigscore span{color:var(--gold)}
.narrow{max-width:860px}.faq summary{font-family:var(--head);font-weight:400;font-size:28px}
.contact-sec{background:#121212;color:#f3ede3}.contact-sec .lines li{border-color:#ffffff22}.card-place{background:var(--paper);color:#121212}
.foot{background:#0a0a0a;color:#f3ede3}
@media (max-width:900px){.hero-in{grid-template-columns:1fr}.mosaic{grid-template-rows:180px 180px}.menu{columns:1}}
.mbb{background:#121212}.mbb .pb-copy h2{color:#fff}
.mbb-studio .pb-bg img{filter:grayscale(.6)}.mbb-studio .pb-bg::after{background:linear-gradient(90deg,#121212f5,#121212d0 45%,#12121240)}
.mbb-studio .mb-card{background:#121212;color:#f3ede3;border:1px solid var(--gold);outline:1px solid var(--gold);outline-offset:8px;padding:clamp(34px,4vw,54px) clamp(26px,3.6vw,46px)}
.mbb-studio .menu{columns:1}.mbb-studio .menu li{border-color:#d8a24a44}.mbb-studio .menu .lead{border-color:#d8a24a88}.mbb-studio .menu .pr{color:var(--gold)}
.mb-sc{position:absolute;left:50%;top:-24px;margin-left:-24px;width:48px;height:48px;border-radius:50%;background:var(--gold);color:#121212;display:grid;place-content:center;font-size:24px}
""",
# ---------------------------------------------------------------- food: Poster
"poster": r"""
:root{--paper:#fff3d6;--ink:#2a0d00;--line:rgba(42,13,0,.18);--head:"Bricolage Grotesque",sans-serif;--body:"Bricolage Grotesque",sans-serif;--red:#e2321b;--egg:#ffc933;--leaf:#2f8f4e;--r:24px}
.top{background:var(--red);color:#fff}.top .pill,.bar .b1{background:var(--egg);color:var(--ink)}.bar{background:var(--ink)}.bar a{color:#fff}.bar .b1{color:var(--ink)}
h1{font-weight:800;font-size:clamp(56px,8.6vw,124px);letter-spacing:-.04em;line-height:.88}h2{font-weight:800;letter-spacing:-.03em}
h1 mark{background:var(--egg);color:var(--ink);padding:0 .1em;border-radius:10px;display:inline-block;transform:rotate(-2deg)}
.hero{background:var(--red);color:#fff;overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;background:radial-gradient(#ffffff1f 2px,transparent 2.5px) 0 0/26px 26px}
.hero-in{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;padding:clamp(60px,8vw,110px) clamp(18px,4vw,40px)}
.hero .eyebrow{background:var(--egg);color:var(--ink);padding:6px 14px;border-radius:999px;letter-spacing:.06em}.hero h1{margin-top:20px}.hero .lede{font-size:21px;max-width:480px;margin:22px 0 30px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn-1{background:var(--egg);color:var(--ink);box-shadow:0 6px 0 var(--ink)}.btn-2,.btn-3{background:#fff;color:var(--ink);box-shadow:0 6px 0 var(--ink)}
.chips{display:flex;gap:12px;margin-top:30px;flex-wrap:wrap}.chip{display:grid;padding:10px 16px;border-radius:16px;background:#00000026}.chip i{font-style:normal;color:var(--egg)}.chip small{opacity:.85}
.plate{position:relative;justify-self:center;width:min(500px,88vw);aspect-ratio:1;border-radius:50%;background:#fff;padding:22px;box-shadow:0 30px 0 #0003,inset 0 0 0 12px #f4e4c6}
.plate img{width:100%;height:100%;object-fit:cover;border-radius:50%}
.sticker{position:absolute;display:grid;place-items:center;font-weight:800;text-transform:uppercase;text-align:center}
.st1{top:2%;right:-2%;width:130px;height:130px;border-radius:50%;background:var(--egg);color:var(--ink);transform:rotate(14deg);font-size:18px;border:4px solid var(--ink);box-shadow:4px 4px 0 var(--ink)}
.scribble{position:absolute;bottom:6%;left:-10%;font-family:"Caveat",cursive;font-size:42px;color:var(--egg);transform:rotate(-8deg)}
.marquee{background:var(--egg);color:var(--ink);font-weight:800;font-size:28px;padding:14px 0;text-transform:uppercase}
.dishes{background:var(--paper)}.dishes .head2 h2{font-size:clamp(44px,6vw,80px)}
.dish-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px}
.dish{background:#fff;border:3px solid var(--ink);border-radius:var(--r);overflow:hidden;box-shadow:8px 8px 0 var(--ink);transition:transform .2s}
.dish:nth-child(3n+2){transform:translateY(24px)}.dish:hover{transform:translateY(-6px) rotate(-1deg)}
.dish figure{margin:0;position:relative}.dish img{width:100%;aspect-ratio:4/3.4;object-fit:cover;border-bottom:3px solid var(--ink)}
.price-tag{position:absolute;right:14px;bottom:-22px;background:var(--red);color:#fff;font-weight:800;font-size:22px;padding:10px 16px;border-radius:999px;border:3px solid var(--ink);transform:rotate(-6deg)}
.dish-b{padding:22px 22px 24px}.dish-b .tags{min-height:22px}.dish-b .tag{margin:0 6px 0 0}.dish-b h3{font-size:28px;margin:8px 0 6px}.dish-b p{margin:0 0 16px;opacity:.75}
.order{display:inline-block;padding:10px 18px;border-radius:999px;background:var(--egg);color:var(--ink);font-weight:800;text-decoration:none;box-shadow:0 4px 0 var(--ink)}
.board{background:var(--paper);padding-top:clamp(20px,3vw,40px)}.board .head2 h2{font-size:clamp(44px,6vw,80px)}
.menu{list-style:none;margin:0 auto;padding:clamp(24px,4vw,48px);max-width:860px;background:#fff;border:3px solid var(--ink);border-radius:8px;box-shadow:10px 10px 0 var(--red);position:relative}
.menu::before{content:"MENU";position:absolute;top:-18px;left:30px;background:var(--red);color:#fff;font-weight:800;padding:4px 14px;border-radius:6px;letter-spacing:.1em}
.menu li{display:flex;align-items:baseline;gap:12px;padding:18px 0;border-bottom:2px dashed var(--line)}.menu li:last-child{border:0}
.menu .nm{display:grid}.menu .nm b{font-size:24px}.menu small{opacity:.7}.menu .lead{flex:1}.menu .pr{font-weight:800;font-size:24px;color:var(--red)}
.menu .nm .tag{justify-self:start;margin:6px 0 2px}
.tag{display:inline-block;margin-left:10px;padding:3px 10px;border-radius:999px;font-style:normal;font-size:12px;font-weight:800;text-transform:uppercase;background:var(--egg);color:var(--ink);transform:rotate(-3deg);vertical-align:middle}
.strip.tilt{padding:0 0 clamp(40px,6vw,80px)}.strip-in{display:grid;grid-template-columns:repeat(var(--n),1fr);gap:24px}
.strip figure{margin:0;background:#fff;padding:10px;box-shadow:0 14px 30px #0002}.strip figure:nth-child(odd){transform:rotate(-3deg)}.strip figure:nth-child(even){transform:rotate(3deg)}
.strip img{width:100%;aspect-ratio:1;object-fit:cover}
.reviews{background:var(--leaf);color:#fff}.rev{background:#ffffff1a;border:2px solid #ffffff33}.rev .stars{color:var(--egg)}.bigscore{display:grid;justify-items:end}.bigscore b{font-size:86px;line-height:.9;color:var(--egg)}
.narrow{max-width:860px}.faq summary::after{color:var(--red)}
.contact-sec{background:var(--egg)}.card-place{background:#fff;border:3px solid var(--ink);box-shadow:8px 8px 0 var(--ink)}.lines li{border-color:#0002}
.foot{background:var(--ink);color:#fff}
@media (max-width:900px){.hero-in{grid-template-columns:1fr}.scribble{left:0}.dish-grid{grid-template-columns:1fr}.dish:nth-child(3n+2){transform:none}}
.mbb-poster .pb-bg::after{background:linear-gradient(90deg,#2a0d00f2,#2a0d00c8 45%,#e2321b40)}.mbb-poster .pb-copy h2{color:var(--egg)}
.mbb-poster .menu{max-width:none}
.mb-steam{position:absolute;right:40px;top:-58px;display:flex;gap:10px}.mb-steam i{width:10px;height:46px;border-radius:10px;border:3px solid #fff;border-left-color:transparent;border-bottom-color:transparent;opacity:.7;transform:rotate(-8deg)}
.mb-steam i:nth-child(2){height:58px;transform:translateY(-10px) rotate(6deg)}
""",
}
