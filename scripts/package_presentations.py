#!/usr/bin/env python3
"""Empaqueta las presentaciones HTML autocontenidas para distribuirlas.

Uso:
    python3 scripts/package_presentations.py

El script:
1. Verifica que cada presentación no dependa de recursos locales externos.
2. Copia los HTML a dist/presentaciones/ conservando la estructura por módulo.
3. Reescribe los enlaces a actividades hacia el sitio público.
4. Genera un índice, un LEEME y un manifiesto.
5. Crea dist/diplomado-odd-presentaciones.zip.
6. Copia el ZIP a docs/presentaciones/ para que el sitio lo publique.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore

ROOT = Path(__file__).resolve().parents[1]
SLIDES_DIR = ROOT / "docs" / "presentaciones"
MODULES_DIR = ROOT / "docs" / "modulos"
DIST_DIR = ROOT / "dist"
BUNDLE_DIR = DIST_DIR / "presentaciones"
ZIP_PATH = DIST_DIR / "diplomado-odd-presentaciones.zip"
SITE_ZIP_PATH = SLIDES_DIR / "diplomado-odd-presentaciones.zip"
DEFAULT_SITE_URL = "https://map0logo.github.io/diplomado-odds"


def site_url() -> str:
    with (ROOT / "zensical.toml").open("rb") as handle:
        config = tomllib.load(handle)
    url = config.get("project", {}).get("site_url", DEFAULT_SITE_URL)
    return str(url).rstrip("/")


def clean_text(value: str) -> str:
    value = re.sub(r"<[^>]+>", " ", value)
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def module_title(module: str) -> str:
    page = MODULES_DIR / f"modulo-{module}.md"
    if not page.exists():
        return f"Módulo {module}"
    match = re.search(r"^title:\s*[\"'](.+?)[\"']\s*$", page.read_text(encoding="utf-8"), re.M)
    if not match:
        return f"Módulo {module}"
    title = match.group(1)
    return re.sub(r"^Módulo\s+\d+\s*·\s*", "", title).strip()


def session_meta(deck_html: str, fallback: str) -> tuple[str, str]:
    title_match = re.search(r'<p class="subtitle">(.*?)</p>', deck_html, re.S)
    subtitle = clean_text(title_match.group(1)) if title_match else fallback
    author_match = re.search(r'<div class="quarto-title-author-name">(.*?)</div>', deck_html, re.S)
    author = clean_text(author_match.group(1)) if author_match else ""
    return subtitle, author


def local_resources(deck_html: str) -> list[str]:
    """Devuelve referencias locales que impedirían distribuir un solo HTML."""
    local: list[str] = []
    for value in re.findall(r'\b(?:src|data-src)="([^"]+)"', deck_html, re.I):
        value = html.unescape(value)
        if value.startswith(("data:", "http://", "https://", "#", "mailto:", "javascript:", "about:")):
            continue
        if "${" in value or "{{" in value:
            continue
        local.append(value)
    for value in re.findall(r'<link\b[^>]*\bhref="([^"]+)"', deck_html, re.I):
        value = html.unescape(value)
        if value.startswith(("data:", "http://", "https://")):
            continue
        local.append(value)
    return sorted(set(local))


def rewrite_activity_links(deck_html: str, base_url: str) -> str:
    pattern = re.compile(r'href="(?:\.\./)+actividades/([^"]*)"')
    return pattern.sub(lambda m: f'href="{base_url}/actividades/{m.group(1)}"', deck_html)


def collect_decks() -> list[dict]:
    decks = []
    for path in sorted(SLIDES_DIR.glob("modulo-*/sesion-*.html")):
        match = re.fullmatch(r"sesion-(\d+)", path.stem)
        if not match:
            continue
        module = path.parent.name.removeprefix("modulo-")
        content = path.read_text(encoding="utf-8", errors="ignore")
        subtitle, author = session_meta(content, f"Sesión {match.group(1)}")
        decks.append(
            {
                "path": path,
                "module": module,
                "session": int(match.group(1)),
                "subtitle": subtitle,
                "author": author,
                "html": content,
            }
        )
    return decks


def build_index(decks: list[dict], base_url: str) -> str:
    groups: dict[str, list[dict]] = {}
    for deck in decks:
        groups.setdefault(deck["module"], []).append(deck)

    blocks = []
    for module, items in groups.items():
        rows = []
        for deck in items:
            href = f"modulo-{module}/sesion-{deck['session']}.html"
            rows.append(
                f'<li><a href="{href}"><strong>Sesión {deck["session"]}</strong> · '
                f'{html.escape(deck["subtitle"])}</a>'
                f'<span class="author">{html.escape(deck["author"])}</span></li>'
            )
        blocks.append(
            f'<section class="module">'
            f'<h2><span class="num">{module}</span> {html.escape(module_title(module))}</h2>'
            f'<ul>{"".join(rows)}</ul></section>'
        )

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Presentaciones · Diplomado en Organizaciones Dirigidas por Datos</title>
<style>
:root {{ color-scheme: light dark; }}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  font-family: Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  line-height: 1.55;
  color: #131516;
  background: #f5f7f8;
}}
main {{ max-width: 980px; margin: 0 auto; padding: 3rem 1.25rem 4rem; }}
header {{ border-bottom: 3px solid #107895; padding-bottom: 1.25rem; margin-bottom: 2rem; }}
.eyebrow {{ color: #107895; font-size: .75rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }}
h1 {{ font-size: clamp(1.8rem, 4vw, 2.8rem); line-height: 1.1; margin: .35rem 0; }}
.lead {{ color: #52636a; max-width: 60ch; }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem; }}
.module {{ background: #fff; border: 1px solid #dce3e6; border-radius: .8rem; padding: 1.1rem 1.2rem; }}
.module h2 {{ font-size: 1rem; margin: 0 0 .6rem; }}
.num {{ display: inline-block; min-width: 2.2em; color: #107895; font-variant-numeric: tabular-nums; }}
ul {{ list-style: none; margin: 0; padding: 0; }}
li {{ border-top: 1px solid #edf1f2; padding: .55rem 0; }}
li:first-child {{ border-top: 0; }}
a {{ color: #107895; text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
.author {{ display: block; color: #73838a; font-size: .78rem; }}
footer {{ margin-top: 2.5rem; padding-top: 1rem; border-top: 1px solid #dce3e6; color: #73838a; font-size: .8rem; }}
@media (prefers-color-scheme: dark) {{
  body {{ background: #0f1416; color: #e8eef0; }}
  .module {{ background: #171e21; border-color: #2b3539; }}
  .lead, .author, footer {{ color: #9fb0b6; }}
  li {{ border-color: #263135; }}
}}
</style>
</head>
<body>
<main>
<header>
  <p class="eyebrow">Diplomado · Universidad de Los Andes</p>
  <h1>Presentaciones del diplomado</h1>
  <p class="lead">26 presentaciones en HTML autocontenido. Abre cualquier archivo en un navegador moderno; no necesitas instalar nada. Los enlaces a actividades abren el sitio del diplomado.</p>
</header>
<div class="grid">
{''.join(blocks)}
</div>
<footer>
  <p><a href="{base_url}/presentaciones/">Sitio del diplomado</a> · Generado el {datetime.now(timezone.utc).strftime('%Y-%m-%d')}.</p>
  <p>Navegación: flechas o barra espaciadora · F pantalla completa · S notas del presentador · O vista general.</p>
</footer>
</main>
</body>
</html>
"""


def build_readme(base_url: str, count: int) -> str:
    return f"""Diplomado en Organizaciones Dirigidas por Datos con Python
============================================================

Presentaciones autocontenidas · {count} sesiones

Contenido
---------
- index.html: catálogo de las presentaciones.
- modulo-XX/sesion-N.html: presentación de cada sesión.
- manifest.json: inventario con títulos, autores y huellas SHA-256.

Cómo usar
---------
1. Descomprime el archivo ZIP.
2. Abre index.html en un navegador moderno (Chrome, Firefox, Edge o Safari).
3. Navega con las flechas o la barra espaciadora.
4. Pulsa F para pantalla completa, S para las notas del presentador y O para la vista general.
5. Para generar un PDF, añade ?print-pdf a la URL y usa la impresión del navegador.

Distribución
------------
Cada archivo HTML incluye sus estilos, scripts e imágenes locales. Puedes enviar
una presentación por correo o publicarla sin arrastrar carpetas adicionales.
Los enlaces "Ver actividad" apuntan al sitio del diplomado:
{base_url}/actividades/

Nota técnica
------------
Las fórmulas matemáticas usan MathJax desde un CDN. El resto de la presentación
funciona sin conexión; si necesitas una versión 100 % offline, avísanos para
incluir MathJax en el paquete.
"""


def main() -> int:
    base_url = site_url()
    decks = collect_decks()
    if not decks:
        print("ERROR: no se encontraron presentaciones en docs/presentaciones/modulo-*/sesion-*.html", file=sys.stderr)
        print("Ejecuta primero: make slides", file=sys.stderr)
        return 1

    issues = []
    for deck in decks:
        local = local_resources(deck["html"])
        if local:
            issues.append((deck["path"], local))
    if issues:
        print("ERROR: hay presentaciones con recursos locales sin embeber:", file=sys.stderr)
        for path, refs in issues:
            print(f"  - {path.relative_to(ROOT)}", file=sys.stderr)
            for ref in refs:
                print(f"      {ref}", file=sys.stderr)
        print("Corrige la ruta o activa embed-resources antes de empaquetar.", file=sys.stderr)
        return 1

    if BUNDLE_DIR.exists():
        shutil.rmtree(BUNDLE_DIR)
    BUNDLE_DIR.mkdir(parents=True)

    manifest = {
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "site_url": base_url,
        "count": len(decks),
        "decks": [],
    }

    for deck in decks:
        relative = Path(f"modulo-{deck['module']}") / f"sesion-{deck['session']}.html"
        target = BUNDLE_DIR / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        content = rewrite_activity_links(deck["html"], base_url)
        target.write_text(content, encoding="utf-8")
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        manifest["decks"].append(
            {
                "module": deck["module"],
                "session": deck["session"],
                "subtitle": deck["subtitle"],
                "author": deck["author"],
                "file": relative.as_posix(),
                "bytes": target.stat().st_size,
                "sha256": digest,
            }
        )

    (BUNDLE_DIR / "index.html").write_text(build_index(decks, base_url), encoding="utf-8")
    (BUNDLE_DIR / "LEEME.txt").write_text(build_readme(base_url, len(decks)), encoding="utf-8")
    (BUNDLE_DIR / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    if ZIP_PATH.exists():
        ZIP_PATH.unlink()
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(BUNDLE_DIR.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(DIST_DIR))

    SITE_ZIP_PATH.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ZIP_PATH, SITE_ZIP_PATH)
    checksum = hashlib.sha256(ZIP_PATH.read_bytes()).hexdigest()
    (DIST_DIR / "diplomado-odd-presentaciones.zip.sha256").write_text(
        f"{checksum}  {ZIP_PATH.name}\n", encoding="utf-8"
    )

    total_mb = ZIP_PATH.stat().st_size / 1024 / 1024
    print(f"OK: {len(decks)} presentaciones autocontenidas")
    print(f"  Carpeta: {BUNDLE_DIR.relative_to(ROOT)}/")
    print(f"  ZIP:     {ZIP_PATH.relative_to(ROOT)} ({total_mb:.1f} MB)")
    print(f"  Sitio:   {SITE_ZIP_PATH.relative_to(ROOT)}")
    print(f"  SHA-256: {checksum}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
