# Heartland Web: shop site template

One-page, mobile-first websites for Singapore neighbourhood shops (hawker stalls,
salons, tuition centres). Plain HTML and CSS in one file per shop, no build tools,
no paid services and no scripts beyond a few lines for the open-now badge.

**This repository is public.** It holds only the template, the made-up sample and
previews that the owner has approved for publishing. Real shop data, the lead list,
the tracker and email drafts live in the private `heartland-web-leads` repository.

## Layout

- `template/page.html`: the general page design, with `{{PLACEHOLDERS}}`.
- `template/renovation.html`: renovation, interior and handyman firms (`trade: renovation`).
- `template/repair.html`: call-out trades such as plumbers and electricians (`trade: plumbing`, `electrical` or `repair`). Phone first, with a "what needs fixing?" picker.
- `template/aircon.html`: aircon servicing (`trade: aircon`). Light layout, the shop's published prices as text tables (`price_tables`), and a picker whose tiles open WhatsApp with the problem typed (`problems[].message`).
- `template/pest.html`: pest control (`trade: pest`). A "what are you seeing?" pest picker, `credentials`, the shop's own `steps`, `service_cards` and an `about` block with a small photo.
- `template/curtains.html`: curtains, blinds and window furnishing (`trade: curtains` or `blinds`). Photo-led, with a free home measurement as the main offer.
- `scripts/build.py`: fills the template from a shop folder (Python 3, standard library only).
- `shops/<slug>/shop.json` + `shops/<slug>/photos/`: one folder per shop.
- `docs/`: the built pages. GitHub Pages serves this folder straight from the `main` branch.

## Build a page

```
python3 scripts/build.py shops/sample-sunrise-kopi
```

Open `docs/sample-sunrise-kopi/index.html` in a browser.
Add `--live` for the paid version (no preview banner, search engines allowed).

## shop.json fields

| Field | Needed | Notes |
|---|---|---|
| slug | yes | folder and URL name, e.g. `ah-hock-fishball-tampines` |
| name, category, address | yes | |
| hours | yes | `mon`..`sun`, e.g. `"7am - 2pm"`, `"11am - 3pm, 5pm - 9pm"` or `"Closed"` |
| area, tagline, description | no | |
| trade | no | `food`, `salon`, `beauty`, `renovation`, `plumbing`, `electrical`, `repair`, `aircon`, `pest`, `curtains`, `blinds`, `tuition`, `clinic`, `florist`, `retail` or `other`; sets the main button (order, book, quote, enquire) |
| phone, whatsapp, whatsapp_message, email | no | only methods the business lists publicly; each button appears only when given |
| action_label | no | overrides the main button text when the trade default doesn't fit |
| theme (`deep`, `accent`, `paper`) | no | `deep` is the header and menu board colour, `accent` the buttons; pick them from the trade (see the reference library) |
| hero_kicker, hero_lines (list) | no | small line above the name, and the name split over lines; an `&` gets the accent colour |
| photos (`file`, `alt`, `caption`, `price`, `note`, `position`) | no | first photo is the header picture; the next three with a caption become the "order these" tiles, the first one large |
| story_photo or reviews_photo (`file`) | no | picture behind the big review quote |
| about_title, about (list), highlights (list) | no | the story section |
| items_title, items (`name`, `price`, `note`), items_note, items_foot | no | menu, services or class list, shown as a dark board |
| picks_title, picks_intro, picks_nav, whatsapp_label, top_label, visit_title | no | headings and button text |
| path_contact_text, path_menu_text, path_visit_text | no | the one-line hints in the three links under the header |
| photo_credits, photo_sources, photo_license | no | where each photo came from |
| rating, review_count, rating_source, reviews (`author`, `stars`, `text`, `source`) | no | the first review is shown big; short quotes only, with the reviewer's name |
| place_note | no | a line on how to find the place |
| hours_note, footer_note, map_query | no | |

## Publishing (free)

GitHub Pages straight from this public repository, with no workflow file:
Settings > Pages > Build and deployment > Source: **Deploy from a branch**,
Branch: **main**, Folder: **/docs**, then Save.
Pages then live at `https://shouteck.github.io/heartland-web/<slug>/`.
`docs/.nojekyll` makes GitHub serve the files as they are.

Every preview carries a `noindex` tag so it stays out of search results until the
shop pays and goes live on its own domain.

## Photos in the sample

The sample uses free stock photos from Pexels (Pexels License: free to use, including
commercially, attribution not required). Each file's photographer and source page are
listed under `photo_sources` in `shops/sample-sunrise-kopi/shop.json`.
