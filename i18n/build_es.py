"""Build the Spanish pages from the English ones and i18n/es.json. Run after every change to either page."""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = {"index.html": "/", "ai-for-teams.html": "/ai-for-teams"}  # file: canonical path
T = json.load(open(os.path.join(ROOT, "i18n", "es.json"), encoding="utf-8"))
used, missing = set(), set()


def tr(raw):
    key = html.unescape(" ".join(raw.split()))
    if key in T:
        used.add(key)
        lead, trail = raw[: len(raw) - len(raw.lstrip())], raw[len(raw.rstrip()) :]
        return lead + html.escape(T[key], quote=False) + trail
    if re.search(r"[a-z]{4}", key):
        missing.add(key)
    return raw


for page, path in PAGES.items():
    out = open(os.path.join(ROOT, page), encoding="utf-8").read()
    parts = re.split(r"(<script.*?</script>)", out, flags=re.S)
    parts[::2] = [re.sub(r">([^<>]+)<", lambda m: ">" + tr(m[1]) + "<", p) for p in parts[::2]]
    out = "".join(parts)
    out = re.sub(r'\b(aria-label|alt)="([^"]*)"', lambda m: f'{m[1]}="{tr(m[2])}"', out)
    out = re.sub(r'(<meta (?:name="description"|property="og:(?:title|description)") content=)"([^"]*)"', lambda m: f'{m[1]}"{tr(m[2])}"', out)
    es = "/es" + path
    out = out.replace('<html lang="en"', '<html lang="es"', 1)
    out = out.replace(f'rel="canonical" href="https://vestival.es{path}"', f'rel="canonical" href="https://vestival.es{es}"')
    out = out.replace(f'property="og:url" content="https://vestival.es{path}"', f'property="og:url" content="https://vestival.es{es}"')
    english = "/" if page == "index.html" else "/" + page
    out = re.sub(r'<a class="lang".*?</a>', f'<a class="lang" href="{english}" hreflang="en" lang="en">English</a>', out)
    out = re.sub(r'<a class="name" href="/"', '<a class="name" href="/es/"', out)
    out = re.sub(r'<a href="/ai-for-teams.html"', '<a href="/es/ai-for-teams.html"', out)
    os.makedirs(os.path.join(ROOT, "es"), exist_ok=True)
    open(os.path.join(ROOT, "es", page), "w", encoding="utf-8").write(out)

print("Built:", ", ".join("es/" + p for p in PAGES))
print("Left in English:", sorted(missing))
print("Unused keys:", sorted(set(T) - used))
