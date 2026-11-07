# ============================================================================
# Diplomado ODD · comandos de desarrollo
# ============================================================================

.PHONY: help install slides site site-only serve preview clean check

help:
	@echo "Comandos disponibles:"
	@echo "  make install    Instala las dependencias de Python (uv sync)"
	@echo "  make slides     Renderiza las 26 presentaciones con Quarto"
	@echo "  make site       Renderiza las presentaciones y construye el sitio"
	@echo "  make site-only  Construye el sitio sin re-renderizar las presentaciones"
	@echo "  make serve      Sirve el sitio localmente en http://localhost:8000"
	@echo "  make preview    Renderiza las presentaciones y sirve el sitio"
	@echo "  make check      Valida el build de Zensical"
	@echo "  make clean      Elimina el sitio construido y las presentaciones generadas"

install:
	uv sync

slides:
	cd slides && quarto render

site: slides
	uv run zensical build --clean

site-only:
	uv run zensical build --clean

serve:
	uv run zensical serve

preview: slides
	uv run zensical serve

check:
	uv run zensical build --clean

clean:
	rm -rf site
	rm -rf docs/presentaciones/modulo-*
	find slides -name 'mathjax-config.js' -delete
