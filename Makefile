# ============================================================================
# Diplomado ODD · comandos de desarrollo
# ============================================================================

MODULE ?= 00

.PHONY: help install slides bundle bundle-only moodle site site-only serve preview clean check

help:
	@echo "Comandos disponibles:"
	@echo "  make install    Instala las dependencias de Python (uv sync)"
	@echo "  make slides     Renderiza las 26 presentaciones con Quarto"
	@echo "  make bundle     Renderiza y empaqueta las presentaciones autocontenidas"
	@echo "  make moodle     Genera el kit Moodle del módulo (MODULE=00 por defecto)"
	@echo "  make site       Empaqueta las presentaciones y construye el sitio"
	@echo "  make site-only  Construye el sitio usando las presentaciones ya renderizadas"
	@echo "  make serve      Sirve el sitio localmente en http://localhost:8000"
	@echo "  make preview    Renderiza, empaqueta y sirve el sitio"
	@echo "  make check      Valida el build de Zensical"
	@echo "  make clean      Elimina el sitio, el paquete y las presentaciones generadas"

install:
	uv sync

slides:
	cd slides && quarto render

bundle: slides
	python3 scripts/package_presentations.py

bundle-only:
	python3 scripts/package_presentations.py

moodle:
	python3 scripts/package_moodle.py $(MODULE)

site: bundle
	uv run zensical build --clean

site-only: bundle-only
	uv run zensical build --clean

serve:
	uv run zensical serve

preview: bundle
	uv run zensical serve

check:
	uv run zensical build --clean

clean:
	rm -rf site dist
	rm -rf docs/presentaciones/modulo-*
	rm -rf docs/presentaciones/images
	rm -f docs/presentaciones/*.zip
	find slides -maxdepth 2 -name 'sesion-*.html' -delete
	find slides -maxdepth 2 -name 'sesion-*.md' -delete
	find slides -maxdepth 2 -type d -name '*_files' -prune -exec rm -rf {} +
	find slides -name 'mathjax-config.js' -delete
