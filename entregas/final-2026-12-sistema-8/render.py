#!/usr/bin/env python3
"""Genera informe.docx e informe.pdf a partir de informe.md, con el formato de plantilla.docx.

Pasos: PlantUML y mermaid-cli dibujan los diagramas (arquitectura.png sale de arquitectura.excalidraw,
exportado desde Excalidraw); markdown-it-py lee el Markdown; el cuerpo
se escribe en WordprocessingML sobre la plantilla, que aporta la carátula, los estilos, el
encabezado y el pie; LibreOffice lo convierte a PDF. El documento se arma dos veces: la segunda
ya sabe en qué página cayó cada título y completa la tabla de contenidos.

Requiere mmdc, markdown-it-py, PyYAML, Java con plantuml.jar, LibreOffice, pdftotext y Chrome
o Chromium. Las rutas se pueden forzar con CHROME, SOFFICE y PLANTUML_JAR. Con Chrome 152 en Linux,
mmdc 11.17 se cuelga al dibujar en paralelo: MMDC_JOBS=1 lo hace de a un diagrama.
"""
import copy
import json
import os
import re
import shutil
import struct
import subprocess
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import yaml
from markdown_it import MarkdownIt

AQUI = Path(__file__).resolve().parent
BUILD = AQUI / "build"
CHROME = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium") \
    or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SOFFICE = os.environ.get("SOFFICE") or shutil.which("soffice") \
    or "/Applications/LibreOffice.app/Contents/MacOS/soffice"
PLANTUML_JAR = os.environ.get("PLANTUML_JAR") or str(Path.home() / ".cache/plantuml/plantuml.jar")

# Medidas de la plantilla: A4 con márgenes de una pulgada.
ANCHO_DXA = 9029
ANCHO_PX = ANCHO_DXA / 1440 * 96
ALTO_MAX_PX = 600
EMU_POR_PX = 9525
# Por herramienta: píxeles del PNG por cada px del dibujo, y escala máxima para que el texto
# de todos los diagramas quede de un tamaño parecido, cerca de 8 pt.
DIAGRAMAS = {"mermaid": (2, 0.55), "plantuml": (2, 0.68), "excalidraw": (2, 0.5)}

PREAMBULO_UML = """!pragma layout smetana
skinparam dpi 192
skinparam style strictuml
skinparam defaultFontName Helvetica
skinparam defaultFontSize 13
skinparam shadowing false
skinparam backgroundColor white
skinparam wrapWidth 220
skinparam maxMessageSize 190
skinparam ArrowColor #333333
skinparam roundCorner 6
"""

LORA = '<w:rFonts w:ascii="Lora" w:cs="Lora" w:eastAsia="Lora" w:hAnsi="Lora"/>'
CONSOLAS = '<w:rFonts w:ascii="Consolas" w:cs="Consolas" w:eastAsia="Consolas" w:hAnsi="Consolas"/>'
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
TAM_TABLA = 17  # medios puntos: 8,5 pt en las celdas


def leer_fuente() -> tuple[dict, str]:
    """Separa el encabezado YAML, con los datos de la carátula, del cuerpo en Markdown."""
    _, meta, cuerpo = (AQUI / "informe.md").read_text(encoding="utf-8").split("---\n", 2)
    return yaml.safe_load(meta), cuerpo


def dibujar(markdown: str) -> tuple[str, dict[str, str]]:
    """Reemplaza cada bloque de diagrama por su PNG. Devuelve también con qué se dibujó cada uno."""
    shutil.rmtree(BUILD, ignore_errors=True)
    BUILD.mkdir()
    herramienta: dict[str, str] = {}

    def a_plantuml(m: re.Match) -> str:
        nombre = f"uml-{len(herramienta) + 1}"
        (BUILD / f"{nombre}.puml").write_text(f"@startuml\n{PREAMBULO_UML}{m.group(1)}@enduml\n", encoding="utf-8")
        herramienta[f"{nombre}.png"] = "plantuml"
        return f"![]({nombre}.png)"

    markdown = re.sub(r"```plantuml\n(.*?)```", a_plantuml, markdown, flags=re.S)
    if herramienta:
        subprocess.run(["java", "-Djava.awt.headless=true", "-jar", PLANTUML_JAR, "-tpng", "-charset", "UTF-8",
                        *sorted(str(p) for p in BUILD.glob("*.puml"))], check=True)

    (BUILD / "fuente.md").write_text(markdown, encoding="utf-8")
    (BUILD / "puppeteer.json").write_text(json.dumps({"executablePath": CHROME, "args": ["--no-sandbox"]}))
    subprocess.run(["mmdc", "-i", str(BUILD / "fuente.md"), "-o", str(BUILD / "diagrama.md"), "-e", "png",
                    "-s", str(DIAGRAMAS["mermaid"][0]), "-w", "2400", "-b", "white", "-c", str(AQUI / "mermaid.json"),
                    "-p", str(BUILD / "puppeteer.json"), "-q",
                    *(["-j", os.environ["MMDC_JOBS"]] if os.environ.get("MMDC_JOBS") else [])], check=True)
    markdown = (BUILD / "diagrama.md").read_text(encoding="utf-8")
    for nombre in re.findall(r"\]\(\./(diagrama-\d+\.png)\)", markdown):
        herramienta[nombre] = "mermaid"
    # Los dibujos hechos a mano en Excalidraw ya vienen como imagen, junto al informe.
    for nombre in re.findall(r"!\[\]\(([\w-]+\.png)\)", markdown):
        if (AQUI / nombre).exists():
            shutil.copy(AQUI / nombre, BUILD / nombre)
            herramienta[nombre] = "excalidraw"
    return markdown, herramienta


def run(texto: str, negrita=False, cursiva=False, codigo=False, enlace=False, tam: int | None = None) -> str:
    props = (CONSOLAS if codigo else "") \
        + ('<w:b w:val="1"/><w:bCs w:val="1"/>' if negrita else "") \
        + ('<w:i w:val="1"/><w:iCs w:val="1"/>' if cursiva else "") \
        + ('<w:color w:val="1155CC"/>' if enlace else "") \
        + (f'<w:sz w:val="{tam}"/><w:szCs w:val="{tam}"/>' if tam else "") \
        + ('<w:u w:val="single"/>' if enlace else "")
    return f'<w:r><w:rPr>{props}</w:rPr><w:t xml:space="preserve">{escape(texto)}</w:t></w:r>'


def parrafo(runs: str, props: str = "") -> str:
    return f"<w:p><w:pPr>{props}</w:pPr>{runs}</w:p>"


def texto_plano(linea) -> str:
    return "".join(t.content for t in linea.children if t.type in ("text", "code_inline"))


class Documento:
    """Convierte los tokens de Markdown en el cuerpo del documento y junta lo que hay que registrar aparte."""

    def __init__(self, herramienta: dict[str, str], paginas: dict[str, int]):
        self.herramienta = herramienta
        self.paginas = paginas
        self.cuerpo: list[str] = []
        self.titulos: list[tuple[int, str, str]] = []   # nivel, texto, marcador
        self.relaciones: list[str] = []
        self.imagenes: list[str] = []
        self.listas: list[int] = []                     # número inicial de cada lista numerada
        self.tablas = 0
        self.en_bibliografia = False

    def relacion(self, tipo: str, destino: str, externo=False) -> str:
        rid = f"rIdInforme{len(self.relaciones) + 1}"
        modo = ' TargetMode="External"' if externo else ""
        self.relaciones.append(f'<Relationship Id="{rid}" Type="{REL}/{tipo}" Target="{escape(destino, {chr(34): "&quot;"})}"{modo}/>')
        return rid

    def runs(self, hijos: list, tam: int | None = None) -> str:
        salida, negrita, cursiva, enlace = [], False, False, None
        for t in hijos:
            if t.type in ("strong_open", "strong_close"):
                negrita = t.type == "strong_open"
            elif t.type in ("em_open", "em_close"):
                cursiva = t.type == "em_open"
            elif t.type == "link_open":
                enlace = self.relacion("hyperlink", t.attrGet("href"), externo=True)
            elif t.type == "link_close":
                enlace = None
            elif t.type in ("text", "code_inline", "softbreak"):
                texto = " " if t.type == "softbreak" else t.content
                r = run(texto, negrita, cursiva, t.type == "code_inline", bool(enlace), tam)
                salida.append(f'<w:hyperlink r:id="{enlace}">{r}</w:hyperlink>' if enlace else r)
        return "".join(salida)

    def titulo(self, nivel: int, linea) -> None:
        texto = texto_plano(linea)
        marcador = f"_informe{len(self.titulos) + 1}"
        self.titulos.append((nivel, texto, marcador))
        self.en_bibliografia = "Bibliografía" in texto
        n = len(self.titulos) + 100
        self.cuerpo.append(
            f'<w:p><w:pPr><w:pStyle w:val="Heading{nivel}"/></w:pPr>'
            f'<w:bookmarkStart w:id="{n}" w:name="{marcador}"/><w:bookmarkEnd w:id="{n}"/>{run(texto)}</w:p>')

    def figura(self, archivo: str) -> None:
        nombre = Path(archivo).name
        datos = (BUILD / nombre).read_bytes()
        densidad, escala_max = DIAGRAMAS[self.herramienta[nombre]]
        ancho, alto = (v / densidad for v in struct.unpack(">II", datos[16:24]))
        escala = min(escala_max, ANCHO_PX / ancho, ALTO_MAX_PX / alto)
        cx, cy = round(ancho * escala * EMU_POR_PX), round(alto * escala * EMU_POR_PX)
        self.imagenes.append(nombre)
        rid = self.relacion("image", f"media/{nombre}")
        n = len(self.imagenes) + 100
        dibujo = (
            f'<w:r><w:drawing><wp:inline distB="0" distT="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:effectExtent b="0" l="0" r="0" t="0"/><wp:docPr id="{n}" name="{nombre}"/><a:graphic>'
            '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic><pic:nvPicPr>'
            f'<pic:cNvPr id="0" name="{nombre}"/><pic:cNvPicPr preferRelativeResize="0"/></pic:nvPicPr><pic:blipFill>'
            f'<a:blip r:embed="{rid}"/><a:srcRect b="0" l="0" r="0" t="0"/><a:stretch><a:fillRect/></a:stretch>'
            f'</pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            '<a:prstGeom prst="rect"/><a:ln/></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline>'
            '</w:drawing></w:r>')
        self.cuerpo.append(parrafo(dibujo, '<w:keepNext w:val="1"/><w:spacing w:after="0" w:lineRule="auto"/>'
                                           '<w:ind w:left="0" w:firstLine="0"/><w:jc w:val="center"/>'))

    def epigrafe(self, texto: str) -> None:
        """«Figura 3. Texto» o «Tabla. Texto»: las tablas se numeran solas, en orden de aparición."""
        rotulo, resto = texto.split(". ", 1)
        if rotulo == "Tabla":
            self.tablas += 1
            rotulo = f"Tabla {self.tablas}"
        self.cuerpo.append(parrafo(run(rotulo, negrita=True) + run(". " + resto),
                                   '<w:ind w:left="0" w:firstLine="0"/><w:jc w:val="center"/>'))

    def item(self, linea, lista: int, ultimo: bool) -> None:
        despues = 200 if ultimo else 0
        alineado = '<w:jc w:val="left"/>' if self.en_bibliografia else ""
        self.cuerpo.append(parrafo(self.runs(linea.children),
                                   f'<w:numPr><w:ilvl w:val="0"/><w:numId w:val="{lista}"/></w:numPr>'
                                   f'<w:spacing w:after="{despues}" w:lineRule="auto"/>'
                                   f'<w:ind w:left="720" w:hanging="360"/>{alineado}'))

    def tabla(self, filas: list[list]) -> None:
        anchos = anchos_de_columnas([[texto_plano(c) for c in fila] for fila in filas])
        bordes = "".join(f'<w:{lado} w:color="000000" w:space="0" w:sz="8" w:val="single"/>'
                         for lado in ("top", "left", "bottom", "right", "insideH", "insideV"))
        margenes = "".join(f'<w:{lado} w:w="60" w:type="dxa"/>' for lado in ("top", "left", "bottom", "right"))
        xml = [f'<w:tbl><w:tblPr><w:tblStyle w:val="Table1"/><w:tblW w:w="{ANCHO_DXA}" w:type="dxa"/>'
               f'<w:jc w:val="center"/><w:tblBorders>{bordes}</w:tblBorders><w:tblLayout w:type="fixed"/>'
               '<w:tblLook w:val="0600"/></w:tblPr><w:tblGrid>'
               + "".join(f'<w:gridCol w:w="{a}"/>' for a in anchos) + "</w:tblGrid>"]
        for i, fila in enumerate(filas):
            encabezado = i == 0
            xml.append(f'<w:tr><w:trPr><w:cantSplit w:val="0"/><w:tblHeader w:val="{int(encabezado)}"/></w:trPr>')
            for celda, ancho in zip(fila, anchos):
                sombra = '<w:shd w:fill="efefef" w:val="clear"/>' if encabezado else ""
                alineado = "center" if encabezado else "left"
                xml.append(
                    f'<w:tc><w:tcPr><w:tcW w:w="{ancho}" w:type="dxa"/>{sombra}<w:tcMar>{margenes}</w:tcMar>'
                    f'<w:vAlign w:val="{"center" if encabezado else "top"}"/></w:tcPr>'
                    + self.celda(celda, alineado) + "</w:tc>")
            xml.append("</w:tr>")
        xml.append("</w:tbl>")
        self.cuerpo.append("".join(xml))
        self.cuerpo.append(parrafo("", '<w:spacing w:after="0" w:line="120" w:lineRule="auto"/>'))

    def celda(self, celda, alineado: str) -> str:
        """Una celda puede tener varios párrafos, separados con <br>; los que empiezan con «- » llevan viñeta."""
        trozos: list[list] = [[]]
        for t in celda.children:
            if t.type == "html_inline" and t.content.startswith("<br"):
                trozos.append([])
            else:
                trozos[-1].append(t)
        salida = []
        for hijos in trozos:
            vineta = bool(hijos) and hijos[0].type == "text" and hijos[0].content.startswith("- ")
            if vineta:
                primero = copy.copy(hijos[0])
                primero.content = primero.content[2:]
                hijos = [primero, *hijos[1:]]
            props = ('<w:widowControl w:val="0"/>'
                     + ('<w:numPr><w:ilvl w:val="0"/><w:numId w:val="3"/></w:numPr>' if vineta else "")
                     + f'<w:spacing w:after="{20 if vineta else 0}" w:before="0" w:line="240" w:lineRule="auto"/>'
                     + ('<w:ind w:left="170" w:right="0" w:hanging="170"/>' if vineta
                        else '<w:ind w:left="0" w:right="0" w:firstLine="0"/>')
                     + f'<w:jc w:val="{alineado}"/>'
                     + (f'<w:rPr><w:sz w:val="{TAM_TABLA}"/><w:szCs w:val="{TAM_TABLA}"/></w:rPr>' if vineta else ""))
            salida.append(parrafo(self.runs(hijos, TAM_TABLA), props))
        return "".join(salida)

    def convertir(self, tokens: list) -> None:
        i = 0
        while i < len(tokens):
            t = tokens[i]
            if t.type == "heading_open":
                self.titulo(int(t.tag[1]) - 1, tokens[i + 1])
                i += 3
            elif t.type == "paragraph_open":
                linea = tokens[i + 1]
                hijos = [h for h in linea.children if h.type != "softbreak"]
                if len(hijos) == 1 and hijos[0].type == "image":
                    self.figura(hijos[0].attrGet("src"))
                elif re.match(r"\*(Figura \d+|Tabla)\. .+\*$", linea.content):
                    self.epigrafe(linea.content.strip("*"))
                else:
                    self.cuerpo.append(parrafo(self.runs(linea.children), '<w:ind w:firstLine="720"/>'))
                i += 3
            elif t.type in ("bullet_list_open", "ordered_list_open"):
                cierre = t.type.replace("open", "close")
                fin = next(j for j in range(i, len(tokens)) if tokens[j].type == cierre and tokens[j].level == t.level)
                lineas = [x for x in tokens[i:fin] if x.type == "inline"]
                if t.type == "bullet_list_open":
                    lista = 3
                else:
                    self.listas.append(int(t.attrGet("start") or 1))
                    lista = 100 + len(self.listas)
                for n, linea in enumerate(lineas):
                    self.item(linea, lista, n == len(lineas) - 1)
                i = fin + 1
            elif t.type == "table_open":
                fin = next(j for j in range(i, len(tokens)) if tokens[j].type == "table_close")
                filas, fila = [], []
                for x in tokens[i:fin]:
                    if x.type == "tr_open":
                        fila = []
                        filas.append(fila)
                    elif x.type == "inline":
                        fila.append(x)
                self.tabla(filas)
                i = fin + 1
            else:
                i += 1

    def indice(self) -> str:
        """Tabla de contenidos como campo TOC de Word, con las páginas ya calculadas como valor guardado."""
        entradas = []
        for n, (nivel, texto, marcador) in enumerate(self.titulos):
            negrita = int(nivel == 1)
            sangria = f'<w:ind w:left="{360 * (nivel - 1)}" w:firstLine="0"/>' if nivel > 1 else ""
            props = (f'{LORA}<w:b w:val="{negrita}"/><w:bCs w:val="{negrita}"/><w:color w:val="000000"/>'
                     '<w:sz w:val="20"/><w:szCs w:val="20"/>')
            pagina = self.paginas.get(marcador, 0)
            abre = ('<w:r><w:fldChar w:fldCharType="begin"/><w:instrText xml:space="preserve"> TOC \\h \\u \\z \\t '
                    '&quot;Heading 1,1,Heading 2,2,Heading 3,3,&quot;</w:instrText>'
                    '<w:fldChar w:fldCharType="separate"/></w:r>') if n == 0 else ""
            cierra = '<w:r><w:fldChar w:fldCharType="end"/></w:r>' if n == len(self.titulos) - 1 else ""
            entradas.append(
                '<w:p><w:pPr><w:widowControl w:val="0"/><w:tabs><w:tab w:val="right" w:leader="dot" '
                f'w:pos="{ANCHO_DXA}"/></w:tabs><w:spacing w:after="0" w:before="60" w:line="240" w:lineRule="auto"/>'
                f'{sangria}<w:jc w:val="left"/></w:pPr>{abre}<w:hyperlink w:anchor="{marcador}"><w:r><w:rPr>{props}'
                f'</w:rPr><w:t xml:space="preserve">{escape(texto)}</w:t><w:tab/></w:r></w:hyperlink>'
                f'<w:r><w:fldChar w:fldCharType="begin"/><w:instrText xml:space="preserve"> PAGEREF {marcador} \\h '
                f'</w:instrText><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:rPr>{props}</w:rPr>'
                f'<w:t xml:space="preserve">{pagina}</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>{cierra}</w:p>')
        return ('<w:sdt><w:sdtPr><w:docPartObj><w:docPartGallery w:val="Table of Contents"/><w:docPartUnique w:val="1"/>'
                '</w:docPartObj></w:sdtPr><w:sdtContent>' + "".join(entradas) + "</w:sdtContent></w:sdt>")


def anchos_de_columnas(filas: list[list[str]]) -> list[int]:
    """Reparte el ancho útil: cada columna recibe lo que pide su palabra más larga, y lo que sobra
    se reparte según cuánto texto lleva cada una. Las columnas de códigos cortos van justas."""
    columnas = list(zip(*filas))
    largos = [max(len(c) for c in col) for col in columnas]
    palabra = [max((len(p) for c in col for p in c.split()), default=1) for col in columnas]
    minimos = [l * 115 + 180 if l <= 10 else min(pal, 16) * 95 + 180 for l, pal in zip(largos, palabra)]
    pesos = [0 if l <= 10 else l ** 0.5 for l in largos]
    libre = ANCHO_DXA - sum(minimos)
    if libre < 0 or not any(pesos):
        anchos = [round(m * ANCHO_DXA / sum(minimos)) for m in minimos]
    else:
        anchos = [round(m + libre * peso / sum(pesos)) for m, peso in zip(minimos, pesos)]
    # El redondeo se lo lleva la columna más ancha, para que la suma sea exacta.
    anchos[anchos.index(max(anchos))] += ANCHO_DXA - sum(anchos)
    return anchos


def caratula(xml: str, meta: dict) -> str:
    """Completa la carátula de la plantilla con los datos del encabezado del informe."""
    personas = list(re.finditer(r"<w:p [^>]*>(?:(?!</w:p>).)*Apellido, Nombre \(12345\).*?</w:p>", xml, flags=re.S))
    molde = personas[0].group(0)
    xml = xml[:personas[0].start()] \
        + "".join(molde.replace("Apellido, Nombre (12345)", escape(p)) for p in meta["integrantes"]) \
        + xml[personas[-1].end():]
    for viejo, nuevo in (("Nombre de la Materia", meta["materia"]), ("Trabajo Práctico N°X", meta["trabajo"]),
                         ("Grupo X", meta["grupo"]), (": 01/01/20", f": {meta['fecha']}")):
        assert viejo in xml, viejo
        xml = xml.replace(viejo, escape(nuevo), 1)
    return xml.replace('<w:t xml:space="preserve">26</w:t>', "", 1)


def armar(meta: dict, tokens: list, herramienta: dict[str, str], paginas: dict[str, int]) -> list:
    """Escribe informe.docx sobre una copia de la plantilla. Devuelve los títulos, para buscar sus páginas."""
    doc = Documento(herramienta, paginas)
    doc.convertir(tokens)

    carpeta = BUILD / "docx"
    shutil.rmtree(carpeta, ignore_errors=True)
    with zipfile.ZipFile(AQUI / "plantilla.docx") as z:
        z.extractall(carpeta)

    ruta = carpeta / "word/document.xml"
    xml = ruta.read_text(encoding="utf-8")
    inicio_indice, fin_indice = xml.index("<w:sdt>"), xml.index("</w:sdt>") + len("</w:sdt>")
    salto = re.match(r"<w:p [^>]*>.*?</w:p>", xml[fin_indice:], flags=re.S).group(0)   # salto de página tras el índice
    seccion = xml[xml.rindex("<w:sectPr"):xml.rindex("</w:body>")]
    ruta.write_text(caratula(xml[:inicio_indice], meta) + doc.indice() + salto + "".join(doc.cuerpo)
                    + seccion + "</w:body></w:document>", encoding="utf-8")

    ruta = carpeta / "word/_rels/document.xml.rels"
    ruta.write_text(ruta.read_text(encoding="utf-8").replace(
        "</Relationships>", "".join(doc.relaciones) + "</Relationships>"), encoding="utf-8")
    for nombre in doc.imagenes:
        shutil.copy(BUILD / nombre, carpeta / "word/media" / nombre)

    ruta = carpeta / "word/numbering.xml"
    listas = "".join(f'<w:num w:numId="{100 + n}"><w:abstractNumId w:val="2"/><w:lvlOverride w:ilvl="0">'
                     f'<w:startOverride w:val="{inicio}"/></w:lvlOverride></w:num>'
                     for n, inicio in enumerate(doc.listas, start=1))
    ruta.write_text(ruta.read_text(encoding="utf-8").replace("</w:numbering>", listas + "</w:numbering>"),
                    encoding="utf-8")

    ruta = carpeta / "word/header1.xml"
    ruta.write_text(ruta.read_text(encoding="utf-8").replace(">Materia<", f">{escape(meta['encabezado'])}<")
                    .replace("> - Proyecto Especial<", "><"), encoding="utf-8")

    with zipfile.ZipFile(AQUI / "informe.docx", "w", zipfile.ZIP_DEFLATED) as z:
        for archivo in sorted(carpeta.rglob("*"), key=lambda a: a.name != "[Content_Types].xml"):
            if archivo.is_file():
                z.write(archivo, archivo.relative_to(carpeta).as_posix())
    return doc.titulos


def a_pdf() -> None:
    sin_perdida = 'pdf:writer_pdf_Export:{"UseLosslessCompression":{"type":"boolean","value":"true"}}'
    subprocess.run([SOFFICE, "--headless", "--convert-to", sin_perdida, "--outdir", str(AQUI),
                    str(AQUI / "informe.docx")], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def paginas_de(titulos: list) -> dict[str, int]:
    """Busca en el PDF la página de cada título. Los títulos se recorren en orden, después del índice."""
    texto = subprocess.run(["pdftotext", "-layout", str(AQUI / "informe.pdf"), "-"], check=True,
                           capture_output=True, text=True).stdout
    hojas = [re.sub(r"[ \t]+", " ", h) for h in texto.split("\f")]
    actual = next(n for n, h in enumerate(hojas) if "Tabla de Contenidos" in h) + 1
    while hojas[actual].count("....") > 3:   # el índice puede ocupar más de una hoja
        actual += 1
    paginas = {}
    for _, titulo, marcador in titulos:
        patron = re.compile(r"^ ?" + re.escape(re.sub(r"\s+", " ", titulo)) + r" ?$", flags=re.M)
        actual = next(n for n in range(actual, len(hojas)) if patron.search(hojas[n]))
        paginas[marcador] = actual + 1
    return paginas


def main() -> None:
    meta, markdown = leer_fuente()
    markdown, herramienta = dibujar(markdown)
    tokens = MarkdownIt("commonmark", {"html": True}).enable("table").parse(markdown)
    titulos = armar(meta, tokens, herramienta, {})
    a_pdf()
    armar(meta, tokens, herramienta, paginas_de(titulos))
    a_pdf()
    shutil.rmtree(BUILD)
    print(f"Listo: {AQUI / 'informe.docx'} y {AQUI / 'informe.pdf'}")


if __name__ == "__main__":
    main()
