# Heartland Web: shop site template

One-page, mobile-first websites for Singapore neighbourhood shops (hawker stalls,
salons, tuition centres). Plain HTML and CSS in one file per shop, no build tools,
no paid services, no outside fonts or scripts, so pages load fast on any phone.

**This repository is public.** It holds only the template, the made-up sample and
previews that the owner has approved for publishing. Real shop data, the lead list,
the tracker and email drafts live in the private `heartland-web-leads` repository.

## Layout

- `template/page.html`: the page design, with `{{PLACEHOLDERS}}`.
- `scripts/build.py`: fills the template from a shop folder (Python 3, standard library only).
- `shops/<slug>/shop.json` + `shops/<slug>/photos/`: one folder per shop.
- `site/`: the built pages. GitHub Pages serves this folder.

## Build a page

```
python3 scripts/build.py shops/sample-sunrise-kopi
```

Open `site/sample-sunrise-kopi/index.html` in a browser.
Add `--live` for the paid version (no preview banner, search engines allowed).

## shop.json fields

| Field | Needed | Notes |
|---|---|---|
| slug | yes | folder and URL name, e.g. `ah-hock-fishball-tampines` |
| name, category, address | yes | |
| hours | yes | `mon`..`sun`, e.g. `"7am - 2pm"`, `"11am - 3pm, 5pm - 9pm"` or `"Closed"` |
| area, tagline, description, accent | no | accent is the brand colour, e.g. `#c2410c` |
| phone, whatsapp, whatsapp_message | no | `+65 ...`; buttons appear only when given |
| about (list), highlights (list) | no | |
| items_title, items (`name`, `price`) | no | menu, services or class list |
| photos (`file`, `alt`, `caption`) | no | first photo is the big header picture |
| rating, review_count, rating_source, reviews (`author`, `stars`, `text`, `source`) | no | short quotes only, with the reviewer's name and source |
| hours_note, footer_note, map_query | no | |

## Publishing (free)

GitHub Pages, from the `site/` folder of this public repository:
Settings > Pages > Source: **GitHub Actions**.
The workflow in `.github/workflows/pages.yml`
then publishes the `site/` folder on every push to `main`. Pages then live at
`https://shouteck.github.io/heartland-web/<slug>/`.

Every preview carries a `noindex` tag so it stays out of search results until the
shop pays and goes live on its own domain.
