"""Genera le pagine interne del sito in dist/<pagina>/index.html.

Ogni file in src/pages/ inizia con un commento di metadati JSON:
<!-- meta: {"slug": "storia", "title": "...", "description": "...", "nav": "storia"} -->
Il resto del file è il contenuto di <main>. Header e footer sono definiti qui,
così restano identici su tutte le pagine. Lancia: python3 scripts/build_pages.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src" / "pages"
DIST = ROOT / "dist"
CSS_VERSION = "48"
JS_VERSION = "28"

NAV = [
    ("storia", "/storia/", "La storia"),
    ("menu", "/#menu", "I menu"),
    ("occasioni", "/#occasioni", "Le occasioni"),
    ("recensioni", "/#recensioni", "Le recensioni"),
    ("contatti", "/#contatti", "Contatti"),
]

WORDMARK = (
    '<span class="wordmark-small">ristorante</span>'
    '<span class="wordmark-main">Vedetta</span>'
    '<span class="wordmark-date">dal 1959</span>'
)


def nav_links(active: str) -> str:
    links = []
    for key, href, label in NAV:
        current = ' aria-current="page"' if key == active else ""
        links.append(f'            <a href="{href}"{current}>{label}</a>')
    return "\n".join(links)


def header(active: str) -> str:
    return f"""    <a class="skip-link" href="#contenuto">Vai al contenuto</a>
    <header class="site-header" id="inizio">
      <a class="wordmark" href="/" aria-label="Vedetta, torna alla homepage">
        {WORDMARK}
      </a>
      <button class="nav-toggle" type="button" aria-label="Apri il menu" aria-controls="primary-nav" aria-expanded="false"><span></span><span></span><span></span></button>
      <nav id="primary-nav" class="primary-nav" aria-label="Navigazione principale">
        <div class="mobile-nav-panel">
          <a class="wordmark mobile-nav-brand" href="/" aria-label="Vedetta, torna alla homepage">
            {WORDMARK}
          </a>
          <div class="mobile-nav-links">
{nav_links(active)}
          </div>
          <a class="mobile-nav-cta" href="/#contatti">Prenota un tavolo</a>
        </div>
      </nav>
      <a class="header-cta" href="/#contatti">Prenota un tavolo</a>
    </header>"""


FOOTER = f"""    <footer class="site-footer">
      <a class="wordmark footer-wordmark" href="/" aria-label="Vedetta, torna alla homepage">{WORDMARK}</a>
      <p>Le cose buone non passano mai.</p>
      <nav aria-label="Collegamenti nel footer"><a href="/storia/">Storia</a><a href="/#menu">Menu</a><a href="/#occasioni">Occasioni</a><a href="/#recensioni">Recensioni</a><a href="/#contatti">Contatti</a></nav>
      <div class="footer-legal"><span>Ristorante Vedetta · Via Buttafuoco, 21 · 25123 Brescia</span><span>P. IVA da inserire</span><a href="/privacy/">Privacy</a><a href="/cookie/">Cookie</a></div>
    </footer>"""


def page(meta: dict, body: str) -> str:
    return f"""<!doctype html>
<html lang="it">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="theme-color" content="#fbf9f4">
    <meta name="robots" content="noindex, nofollow">
    <meta name="description" content="{meta['description']}">
    <title>{meta['title']}</title>
    <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Jost:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,300,0,0" rel="stylesheet">
    <link rel="stylesheet" href="/styles.css?v={CSS_VERSION}">
    <script src="/script.js?v={JS_VERSION}" defer></script>
  </head>
  <body>
{header(meta.get('nav', ''))}

    <main id="contenuto">
{body.rstrip()}
    </main>

{FOOTER}
  </body>
</html>
"""


def main() -> None:
    for source in sorted(SRC.glob("*.html")):
        text = source.read_text(encoding="utf-8")
        match = re.match(r"<!--\s*meta:\s*(\{.*?\})\s*-->\s*", text, re.S)
        if not match:
            raise SystemExit(f"Metadati mancanti in {source.name}")
        meta = json.loads(match.group(1))
        body = text[match.end():]
        slug = meta["slug"]
        target = DIST / "404.html" if slug == "404" else DIST / slug / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(meta, body), encoding="utf-8")
        print(f"✓ {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
