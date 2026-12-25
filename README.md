# vestival.es

Source for https://vestival.es. Hand-written static HTML and one stylesheet. No framework, no build step. Hosted on Netlify behind Cloudflare.

## Files

- `index.html`: home (hero, about with the Now line, latest writing and projects, experience, skills, contact)
- `portfolio.html`: everything else, grouped by topic, served at `/portfolio`
- `writing/index.html`: links to the pieces published elsewhere, served at `/writing/`
- `writing/_template.html`, `feed.xml`: not in use, left from when posts were going to be hosted here
- `sitemap.xml`, `robots.txt`
- `style.css`, `favicon.svg`, `victor.png` (hero portrait), `logos/` (experience and writing logos), `og.jpg` (social preview image)
- Each page carries the same header, nav, footer and inline script (theme toggle and font size). Copy them from an existing page.

## Preview locally

```bash
npx serve .
```

Then open http://localhost:3000. `serve` maps `/portfolio` to `portfolio.html` the way Netlify does. `python3 -m http.server` works too, but then open `/portfolio.html` by hand.

## How to add an article

Articles are not hosted here. They live on dev.to, DZone, devm.io or suse.com, and the canonical URL points to the place where the piece was first published.

1. In `writing/index.html`, add one `other-card` to "Published elsewhere", newest first: title, date and outlet, link.
2. Optional: add it to "Latest writing and projects" on `index.html`, drop the oldest entry there and run `python3 i18n/build_es.py`.
3. Optional: add it to the right section of `portfolio.html` (see below).

## How to add a portfolio item

Copy an existing card in the right section of `portfolio.html` and reuse the components already there: `project-card` for main items (title, date, one line, links). The first link covers the whole card and names the outlet, so do not repeat it next to the date. Add a pill only when cards in the same section differ, as in Projects. Join with commas, not "·", `other-card` for compact lists, `conf-card` for talks, `writing-group` with `article-list` for series. Copies of a piece go in as extra `project-link` "Also on" links. Only add items with a public URL.

## Decisions

- Typography: Bricolage Grotesque for headings, Gabarito for body text, JetBrains Mono for labels. Chosen on 25 Nov 2026, replacing Sora and Inter. Do not swap it.
- Design: the original layout, components and stylesheet are kept as they were. New content reuses existing components. The only CSS added is the rule for the collapsed Earlier work section.
- Assets: `logos/` and `victor.png` stay in place because the design uses them. `_archive/` is for assets that fall out of use, so they are kept rather than deleted.
- Analytics: Umami at umami.vestival.es, with its own site ID for the apex domain. The script tag is in the `<head>` of every page, including the post template.

## Rules for copy on this site

Write in the first person, in plain words. No em dashes, semicolons, hashtags or `<hr>`. SUSE can be named as the current role. No other employer or client is named as current.
