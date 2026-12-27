#!/usr/bin/env python3
"""
seo-head.py — sivukohtaiset hakukonemetatiedot ACI-sivuille.

Ajetaan site-build-workflow'ssa ennen sitemapia. Idempotentti: muuttaa vain
sivut, joilta puuttuu jotain tai joiden kuvaus on geneerinen.

Mitä tekee (papers/, supplements/, tools/, fiction/, decisions/, juuren *.html):
  1. <meta name="description"> — lisätään, jos puuttuu tai on geneerinen
     ("ACI research document: …"). Teksti otetaan abstraktista
     (.abstract) tai ensimmäisestä riittävän pitkästä kappaleesta.
     Käsin kirjoitettuun kuvaukseen ei kosketa.
  2. og:description ja JSON-LD "description" — korvataan samalla tekstillä,
     jos ne ovat geneerisiä.
  3. JSON-LD — lisätään papers/ ja supplements/ -sivuille, joilta se puuttuu
     (Report, tekijänä organisaatio, päivä rekisteristä).
  4. Kansioindeksien canonical osoittamaan kansio-URL:iin (/papers/ jne.).
     Hakuytimen sivu, jolta canonical puuttuu, saa sen omaan osoitteeseensa
     (etusivu: /, jolloin /index.html ei näy kopiona).
  6. Hakuydin (data/core-index.json): ytimeen kuulumattomat sivut saavat
     <meta name="robots" content="noindex" data-aci-core="0">. Merkintä
     poistetaan, jos sivu lisätään ytimeen. Sivun omaan robots-tagiin ei kosketa.
  5. DUPLICATES: vanhat rinnakkaisversiot saavat canonicalin pääversioon.
     update-site.py jättää sivut, joiden canonical osoittaa muualle,
     pois sitemapista.

Vain standardikirjasto.
"""

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://aethercontinuity.org"
FOLDERS = ["papers", "supplements", "tools", "fiction", "decisions", "music"]
GENERIC = re.compile(r"^ACI research document:", re.I)
MAXLEN = 158

# Rinnakkaisversio -> pääversio (polku juuresta)
DUPLICATES = {
    # Tyhjä 21.12.2026: duplikaatit korvattu uudelleenohjaustyngillä.
}


def text_of(fragment: str) -> str:
    fragment = re.sub(r"<(script|style)\b.*?</\1>", " ", fragment, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", fragment)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()


def shorten(t: str) -> str:
    t = re.sub(r"^(Abstract|Tiivistelmä|Zusammenfassung|Sammanfattning)\s*[:.—–-]?\s*", "", t, flags=re.I)
    if len(t) <= MAXLEN:
        return t
    cut = t[:MAXLEN].rsplit(" ", 1)[0].rstrip(",;:—–- ")
    return cut + "…"


def extract_description(body: str) -> str | None:
    m = re.search(r'<div[^>]*class="[^"]*\babstract\b[^"]*"[^>]*>(.*?)</div>', body, re.S | re.I)
    if m:
        t = text_of(m.group(1))
        if len(t) >= 60:
            return shorten(t)
    for pm in re.finditer(r"<p\b[^>]*>(.*?)</p>", body, re.S | re.I):
        t = text_of(pm.group(1))
        if len(t) >= 80:
            return shorten(t)
    return None


def attr(s: str) -> str:
    return html.escape(s, quote=True)


CORE_TAG = '<meta name="robots" content="noindex" data-aci-core="0">'


def load_core() -> set | None:
    try:
        d = json.loads((ROOT / "data/core-index.json").read_text(encoding="utf-8"))
        return set(d["paths"])
    except Exception:
        return None


def url_path(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    if rel == "index.html":
        return "/"
    if path.name == "index.html":
        return "/" + path.parent.relative_to(ROOT).as_posix() + "/"
    return "/" + rel


def apply_core(head: str, path: Path, core: set) -> tuple[str, bool]:
    in_core = url_path(path) in core
    has_ours = 'data-aci-core="0"' in head
    if in_core and has_ours:
        return re.sub(r'\n?<meta name="robots" content="noindex" data-aci-core="0">', "", head), True
    if not in_core and not has_ours and not re.search(r'<meta\s+name="robots"', head, re.I):
        m = re.search(r"<meta\s+charset[^>]*>", head, re.I)
        if m:
            return head[: m.end()] + "\n" + CORE_TAG + head[m.end():], True
        return head.replace("<head>", "<head>\n" + CORE_TAG, 1), True
    return head, False


def load_dates() -> dict:
    try:
        d = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))
        return {i["path"]: i.get("date") for i in d.get("items", []) if i.get("path")}
    except Exception:
        return {}


def process(path: Path, dates: dict, core: set | None = None) -> list[str]:
    rel = path.relative_to(ROOT).as_posix()
    src = path.read_text(encoding="utf-8")
    if "</head>" not in src:
        return []
    head, rest = src.split("</head>", 1)
    # Ohitetaan uudelleenohjaustyngät ja sivut, joilla on oma robots-tagi.
    # Skriptin itse lisäämä hakuytimen merkintä ei ole "oma": jos se
    # laukaisisi tämän, kohdan 6 poistohaaraan ei koskaan päästäisi ja
    # ytimeen lisätty sivu jäisi pysyvästi noindexiin.
    if re.search(r'http-equiv="refresh"', head, re.I) or (
        re.search(r'name="robots"\s+content="noindex', head, re.I)
        and 'data-aci-core="0"' not in head
    ):
        return []
    changes = []

    # 4–5. canonical
    target = None
    if rel in DUPLICATES:
        target = BASE + DUPLICATES[rel]
    elif path.name == "index.html" and path.parent != ROOT:
        target = f"{BASE}/{path.parent.name}/"
    elif core and url_path(path) in core and not re.search(r'<link\s[^>]*rel="?canonical', head, re.I):
        target = BASE + url_path(path)  # hakuytimen sivu ilman canonicalia
    if target:
        new = f'<link rel="canonical" href="{target}" />'
        if re.search(r'<link\s+rel="canonical"[^>]*>', head):
            head2 = re.sub(r'<link\s+rel="canonical"[^>]*>', new, head, count=1)
        else:
            head2 = head.replace("<title>", new + "\n<title>", 1)
        if head2 != head:
            head = head2
            changes.append("canonical")

    # 1–3. kuvaus
    m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"\s*/?>', head, re.I)
    current = html.unescape(m.group(1)) if m else None
    if m is None and re.search(r'<meta\s+name="description"', head, re.I):
        current = "(käsin kirjoitettu, ei jäsennettävissä)"  # älä lisää toista
    desc = None
    if current is None or GENERIC.match(current):
        desc = extract_description(rest)
    if desc:
        tag = f'<meta name="description" content="{attr(desc)}" />'
        if m:
            head = head[: m.start()] + tag + head[m.end():]
        else:
            tm = re.search(r"</title>", head, re.I)
            if tm:
                head = head[: tm.end()] + "\n" + tag + head[tm.end():]
            else:
                head = head.rstrip() + "\n" + tag + "\n"
        changes.append("description")
        head = re.sub(
            r'(<meta\s+property="og:description"\s+content=")ACI research document:[^"]*(")',
            lambda mm: mm.group(1) + attr(desc) + mm.group(2), head)
        head = re.sub(
            r'("description"\s*:\s*")ACI research document:[^"]*(")',
            lambda mm: mm.group(1) + json.dumps(desc, ensure_ascii=False)[1:-1] + mm.group(2), head)

    # 3. JSON-LD puuttuvaan
    if path.parent.name in ("papers", "supplements") and path.name != "index.html" \
            and rel not in DUPLICATES and "ld+json" not in head:
        tm = re.search(r"<title>(.*?)</title>", head, re.S | re.I)
        name = text_of(tm.group(1)).replace(" | ACI", "").strip() if tm else path.stem
        md = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', head, re.I)
        ld = {
            "@context": "https://schema.org", "@type": "Report",
            "name": name,
            "url": f"{BASE}/{rel}",
            "creator": {"@type": "Organization", "name": "Aether Continuity Institute", "url": BASE},
            "publisher": {"@type": "Organization", "name": "Aether Continuity Institute"},
        }
        if md:
            ld["description"] = html.unescape(md.group(1))
        lm = re.search(r'<html[^>]*\blang="([^"]+)"', src)
        if lm:
            ld["inLanguage"] = lm.group(1)
        if dates.get("/" + rel):
            ld["datePublished"] = dates["/" + rel]
        head = head.rstrip() + '\n<script type="application/ld+json">' + \
            json.dumps(ld, ensure_ascii=False) + "</script>\n"
        changes.append("jsonld")

    if core is not None:
        head, changed = apply_core(head, path, core)
        if changed:
            changes.append("core")

    if changes:
        _write(path, head, rest, changes)
    return changes


def _write(path, head, rest, changes):
    path.write_text(head + "</head>" + rest, encoding="utf-8")
    return changes


def main() -> int:
    dates = load_dates()
    core = load_core()
    files = sorted(ROOT.glob("*.html"))
    for f in FOLDERS:
        files += sorted((ROOT / f).glob("*.html"))
    total = {}
    for p in files:
        for c in process(p, dates, core):
            total[c] = total.get(c, 0) + 1
    print("seo-head:", ", ".join(f"{k} {v}" for k, v in sorted(total.items())) or "ei muutoksia")
    return 0


if __name__ == "__main__":
    sys.exit(main())
