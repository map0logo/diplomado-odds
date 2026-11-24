#!/usr/bin/env python3
"""Genera un kit Moodle para un módulo del diplomado.

Uso:
    python3 scripts/package_moodle.py 00

Genera en dist/moodle/modulo-XX/:
- html/            versiones HTML de las guías
- pdf/             versiones PDF de las guías
- presentaciones/  HTML autocontenidos de las sesiones
- fuentes/         Markdown editables
- LEEME.txt
- manifest.json
- modulo-XX-moodle.zip
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOODLE_DIR = ROOT / "moodle"
DIST_DIR = ROOT / "dist" / "moodle"
QUARTO_TOOLS = Path("/opt/quarto/bin/tools/x86_64")

CSS = """
<style>
body {
  max-width: 900px;
  margin: 2rem auto;
  padding: 0 1.25rem;
  color: #131516;
  font-family: Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  line-height: 1.6;
}
h1, h2, h3 { color: #107895; line-height: 1.2; }
h1 { border-bottom: 3px solid #107895; padding-bottom: .35rem; }
a { color: #107895; }
table { width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: .92rem; }
th, td { border: 1px solid #d5dde0; padding: .45rem .55rem; vertical-align: top; }
th { background: #eef6f8; text-align: left; }
blockquote { border-left: 4px solid #f2b134; margin: 1rem 0; padding: .5rem 1rem; background: #fffaf0; }
code { background: #f1f5f6; padding: .1rem .25rem; border-radius: .2rem; }
li { margin: .25rem 0; }
</style>
"""


def tool(name: str) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    candidate = QUARTO_TOOLS / name
    if candidate.exists():
        return str(candidate)
    return None


def parse_args() -> str:
    module = sys.argv[1] if len(sys.argv) > 1 else "00"
    if not module.isdigit() or len(module) != 2:
        raise SystemExit("Uso: python3 scripts/package_moodle.py 00")
    return module


def title_of(markdown: str, fallback: str) -> str:
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def without_first_h1(markdown: str) -> str:
    lines = markdown.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("# "):
            return "\n".join(lines[index + 1 :]).lstrip("\n")
    return markdown


def run(cmd: list[str]) -> None:
    result = subprocess.run(cmd, text=True, capture_output=True)
    if result.returncode != 0:
        print("ERROR al ejecutar:", " ".join(cmd), file=sys.stderr)
        print(result.stdout, file=sys.stderr)
        print(result.stderr, file=sys.stderr)
        raise SystemExit(result.returncode)


def main() -> int:
    module = parse_args()
    source_dir = MOODLE_DIR / f"modulo-{module}"
    if not source_dir.exists():
        raise SystemExit(f"No existe {source_dir.relative_to(ROOT)}")

    output_dir = DIST_DIR / f"modulo-{module}"
    if output_dir.exists():
        shutil.rmtree(output_dir)
    html_dir = output_dir / "html"
    pdf_dir = output_dir / "pdf"
    slides_dir = output_dir / "presentaciones"
    sources_dir = output_dir / "fuentes"
    labs_dir = output_dir / "laboratorios"
    for path in (html_dir, pdf_dir, slides_dir, sources_dir, labs_dir):
        path.mkdir(parents=True, exist_ok=True)

    pandoc = tool("pandoc")
    typst = tool("typst")
    if not pandoc:
        raise SystemExit(
            "No se encontró Pandoc. Instala Quarto o agrega Pandoc al PATH."
        )

    markdown_files = sorted(p for p in source_dir.glob("*.md") if p.name != "README.md")
    if not markdown_files:
        raise SystemExit(f"No hay archivos Markdown en {source_dir.relative_to(ROOT)}")

    manifest: dict = {
        "module": module,
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "files": [],
    }

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as css_file:
        css_file.write(CSS)
        css_path = css_file.name

    try:
        for md_path in markdown_files:
            text = md_path.read_text(encoding="utf-8")
            title = title_of(text, md_path.stem)
            html_path = html_dir / f"{md_path.stem}.html"
            pdf_path = pdf_dir / f"{md_path.stem}.pdf"

            with tempfile.NamedTemporaryFile(
                "w", suffix=".md", delete=False, encoding="utf-8"
            ) as md_file:
                md_file.write(without_first_h1(text))
                doc_path = md_file.name

            try:
                run(
                    [
                        pandoc,
                        doc_path,
                        "-f",
                        "markdown",
                        "-t",
                        "html5",
                        "--standalone",
                        "--metadata",
                        f"title={title}",
                        "--metadata",
                        "lang=es",
                        "--include-in-header",
                        css_path,
                        "-o",
                        str(html_path),
                    ]
                )
                manifest["files"].append(
                    {"file": html_path.relative_to(output_dir).as_posix(), "bytes": html_path.stat().st_size}
                )

                if typst:
                    run(
                        [
                            pandoc,
                            doc_path,
                            "-o",
                            str(pdf_path),
                            f"--pdf-engine={typst}",
                            "--metadata",
                            f"title={title}",
                            "--metadata",
                            "lang=es",
                        ]
                    )
                    manifest["files"].append(
                        {"file": pdf_path.relative_to(output_dir).as_posix(), "bytes": pdf_path.stat().st_size}
                    )
            finally:
                Path(doc_path).unlink(missing_ok=True)

            shutil.copy2(md_path, sources_dir / md_path.name)
    finally:
        Path(css_path).unlink(missing_ok=True)

    presentation_source = ROOT / "docs" / "presentaciones" / f"modulo-{module}"
    presentation_files = sorted(presentation_source.glob("sesion-*.html"))
    if not presentation_files:
        raise SystemExit(
            f"No se encontraron presentaciones en {presentation_source.relative_to(ROOT)}. "
            "Ejecuta primero: make slides"
        )
    for source in presentation_files:
        target = slides_dir / source.name
        shutil.copy2(source, target)
        manifest["files"].append(
            {"file": target.relative_to(output_dir).as_posix(), "bytes": target.stat().st_size}
        )

    lab_source = ROOT / "notebooks" / f"modulo-{module}"
    for filename in (
        f"modulo-{module}-laboratorios.ipynb",
        f"modulo-{module}-laboratorios.py",
    ):
        source = lab_source / filename
        if source.exists():
            target = labs_dir / filename
            shutil.copy2(source, target)
            manifest["files"].append(
                {"file": target.relative_to(output_dir).as_posix(), "bytes": target.stat().st_size}
            )
    for dirname in ("datos", "figuras"):
        source = lab_source / dirname
        if source.exists():
            target = labs_dir / dirname
            target.mkdir(parents=True, exist_ok=True)
            for file in sorted(source.iterdir()):
                if file.is_file():
                    shutil.copy2(file, target / file.name)
                    manifest["files"].append(
                        {
                            "file": (target / file.name).relative_to(output_dir).as_posix(),
                            "bytes": (target / file.name).stat().st_size,
                        }
                    )

    readme = f"""Kit Moodle · Módulo {module}
=============================

Contenido
---------
html/            Versiones HTML de las guías (para copiar/pegar en Moodle)
pdf/             Versiones PDF (para recursos Archivo o Tarea)
presentaciones/  Presentaciones HTML autocontenidas de las sesiones
laboratorios/    Cuaderno de Colab, script, datos de ejemplo y figuras
fuentes/         Markdown editables
manifest.json    Inventario de archivos y tamaños

Uso recomendado en Moodle
-------------------------
1. Crea una Página con guia-modulo-{module}.html o sube pdf/guia-modulo-{module}.pdf.
2. Añade recursos URL para las sesiones y la actividad usando el sitio publicado.
3. Comparte el cuaderno de laboratorios desde Google Colab o adjunta el .ipynb.
4. Crea una Tarea y adjunta actividad-{module}.pdf como guía.
5. Publica el foro con el texto de foro-modulo-{module}.md.

Los enlaces al sitio requieren que GitHub Pages esté publicado.
Si no lo está, usa los HTML/PDF de este kit como respaldo.
"""
    (output_dir / "LEEME.txt").write_text(readme, encoding="utf-8")
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    zip_path = DIST_DIR / f"modulo-{module}-moodle.zip"
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(output_dir.rglob("*")):
            if path.is_file():
                archive.write(path, Path(f"modulo-{module}") / path.relative_to(output_dir))

    pdf_count = len(list(pdf_dir.glob("*.pdf"))) if typst else 0
    lab_count = len(list(labs_dir.rglob("*"))) if labs_dir.exists() else 0
    print(f"OK: kit Moodle del módulo {module}")
    print(f"  Carpeta: {output_dir.relative_to(ROOT)}/")
    print(f"  HTML:    {len(list(html_dir.glob('*.html')))}")
    print(f"  PDF:     {pdf_count}")
    print(f"  Slides:  {len(presentation_files)}")
    print(f"  Labs:    {lab_count} archivos")
    print(f"  ZIP:     {zip_path.relative_to(ROOT)} ({zip_path.stat().st_size / 1024:.0f} KB)")
    if not typst:
        print("  Aviso: no se encontró Typst; se omitieron los PDF.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
