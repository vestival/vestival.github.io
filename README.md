# vestival.es

Source for https://vestival.es. Hand-written static HTML and one stylesheet. No framework, no build step. Hosted on Netlify behind Cloudflare.

## Files

- `index.html`: home. Who I am, one before and after sentence, four pieces, career, contact
- `writing/index.html`: every article, grouped by topic, newest first, served at `/writing/`. Older ones sit in a closed `<details>`
- `portfolio.html`: projects and talks, served at `/portfolio`. Earlier work in a closed `<details>`
- `ai-for-teams.html`: the offer for small teams, served at `/ai-for-teams`
- `es/`: Spanish home and AI page. Generated, never edited by hand: change the English page, add the new strings to `i18n/es.json`, run `python3 i18n/build_es.py`
- `style.css`, `favicon.svg`, `victor.jpg` (portrait), `victor.png` (portrait master), `og.jpg` (social preview image)
- `sitemap.xml`, `robots.txt`
- `_archive/`: assets that fell out of use
- Every page carries the same header, contact panel, footer and theme script. Change one, change them all. Bump `?v=` on `style.css` in every page when the CSS changes.

## Preview locally

```bash
npx serve .
```

Then open http://localhost:3000. `serve` maps `/portfolio` to `portfolio.html` the way Netlify does. `python3 -m http.server` works too, but then open `/portfolio.html` by hand.

## How to add an article

Articles are not hosted here. They live on dev.to, DZone, devm.io or suse.com, and the canonical URL points to the place where the piece was first published.

1. In `writing/index.html`, copy an `<article>` to the top of the right group: linked title, `meta` line with date and outlet, one sentence. Copies on other sites go in a `links` line as "Also on".
2. Optional: swap it for one of the four pieces on `index.html`, then rebuild the Spanish pages.

## How to add a project or talk

Copy an `<article>` in `portfolio.html`, newest first: linked title, `meta` line with place or date, one sentence. Only add items with a public URL.

## Decisions

- Typography: Bricolage Grotesque for headings, Gabarito for body text. Chosen on 25 Nov 2026, replacing Sora and Inter. Do not swap it.
- Design: redesigned on 25 Dec 2026. Lists are text on the page, without boxes, logos or pills. The only panels are the before and after sentence, the AI case and the contact block.
- Assets: `_archive/` keeps what falls out of use, so nothing is deleted.
- Analytics: Umami at umami.vestival.es, with its own site ID for the apex domain. The script tag is in the `<head>` of every page.

## Rules for copy on this site

Write in the first person, in plain words. No em dashes, semicolons, hashtags or `<hr>`. SUSE can be named as the current role. No other employer or client is named as current.
