#!/usr/bin/env python3
"""Genera informe.pdf a partir de informe.md.

Pasos: mermaid-cli dibuja los diagramas, markdown-it-py arma el HTML con el índice,
y Chrome lo imprime a PDF. Requiere mmdc, markdown-it-py y Chrome o Chromium.
El navegador se puede forzar con CHROME=/ruta/al/binario.
"""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from markdown_it import MarkdownIt

AQUI = Path(__file__).resolve().parent
BUILD = AQUI / "build"
CHROME = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium") \
    or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# A4 con los márgenes de informe.css deja 174 mm de ancho útil: 657 px a 96 ppp.
ANCHO_PAGINA_PX = 657
ALTO_MAX_PX = 560
ESCALA_MAX = 0.54


def dibujar_diagramas() -> str:
    """Reemplaza cada bloque mermaid por su SVG y devuelve el Markdown resultante."""
    shutil.rmtree(BUILD, ignore_errors=True)
    BUILD.mkdir()
    config = BUILD / "puppeteer.json"
    config.write_text(json.dumps({"executablePath": CHROME, "args": ["--no-sandbox"]}))
    subprocess.run(
        ["mmdc", "-i", str(AQUI / "informe.md"), "-o", str(BUILD / "informe.md"),
         "-e", "svg", "-b", "white", "-c", str(AQUI / "mermaid.json"), "-p", str(config), "-q"],
        check=True,
    )
    return (BUILD / "informe.md").read_text(encoding="utf-8")


def ancho_px(svg: str) -> int:
    """Ancho con el que se muestra un diagrama: la misma escala de texto en todos, sin pasarse de la página."""
    _, _, ancho, alto = map(float, re.search(r'viewBox="([^"]+)"', (BUILD / svg).read_text()).group(1).split())
    escala = min(ESCALA_MAX, ANCHO_PAGINA_PX / ancho, ALTO_MAX_PX / alto)
    return round(ancho * escala)


def a_html(markdown: str) -> str:
    cuerpo = MarkdownIt("commonmark", {"html": True}).enable("table").render(markdown)

    # Ancla e índice: una entrada por cada título numerado de nivel 2 y 3.
    indice = []

    def anclar(m: re.Match) -> str:
        nivel, titulo = m.group(1), m.group(2)
        numero = re.match(r"(\d+(?:\.\d+)*)\.? ", re.sub(r"<[^>]+>", "", titulo))
        if not numero:
            return m.group(0)
        ancla = "s" + numero.group(1).replace(".", "-")
        indice.append((nivel, ancla, titulo))
        return f'<h{nivel} id="{ancla}">{titulo}</h{nivel}>'

    cuerpo = re.sub(r"<h([23])>(.*?)</h\1>", anclar, cuerpo)
    filas = "\n".join(f'<li class="n{n}"><a href="#{a}">{t}</a></li>' for n, a, t in indice)
    cuerpo = cuerpo.replace("<p>[[INDICE]]</p>", f'<ul class="indice">\n{filas}\n</ul>')
    cuerpo = cuerpo.replace("<h2>Contenido</h2>", '<h2 id="contenido">Contenido</h2>')

    # Figura: el párrafo con el diagrama y, debajo, su epígrafe en cursiva.
    def figura(m: re.Match) -> str:
        return (f'<figure><img src="{m.group(1)}" alt="" style="width: {ancho_px(m.group(1))}px">'
                f'<figcaption>{m.group(2)}</figcaption></figure>')

    cuerpo = re.sub(
        r'<p><img src="([^"]+\.svg)"[^>]*></p>\s*<p><em>(Figura.*?)</em></p>',
        figura, cuerpo, flags=re.S,
    )
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<title>Informe de arquitectura · Sistema 8 · Ingeniería de Software II</title>
<link rel="stylesheet" href="../informe.css"></head>
<body>
{cuerpo}
</body></html>
"""


def main() -> None:
    html = a_html(dibujar_diagramas())
    html = html.replace('src="img/', 'src="../img/').replace('src="./informe-', 'src="informe-')
    (BUILD / "informe.html").write_text(html, encoding="utf-8")
    subprocess.run(
        [CHROME, "--headless=new", "--no-pdf-header-footer", "--virtual-time-budget=15000",
         f"--print-to-pdf={AQUI / 'informe.pdf'}", str(BUILD / "informe.html")],
        check=True, stderr=subprocess.DEVNULL,
    )
    shutil.rmtree(BUILD)
    print(f"Listo: {AQUI / 'informe.pdf'}")


if __name__ == "__main__":
    main()
