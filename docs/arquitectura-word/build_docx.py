# -*- coding: utf-8 -*-
"""
Genera el DAS Word v1.3 con figuras reales y complemento académico.

Fuentes: Documento-de-Arquitectura.md, Complemento-Academico.md, diagramas,
schema.sql e informes Surefire conservados. No ejecuta aplicación ni pruebas.
Dependencias de documentación: python-docx y Pillow.
"""

from __future__ import annotations

import re
import shutil
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image


BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
MD_PATH = ROOT / "docs" / "Documento-de-Arquitectura.md"
SCHEMA_PATH = ROOT / "src" / "main" / "resources" / "db" / "schema.sql"
OUT_PATH = BASE / "SIGPT-DAS-base.docx"
ACADEMIC_PATH = ROOT / "docs" / "Complemento-Academico.md"
VERSION = "1.3"
REVISION_DATE = "13/12/2026"

MD = MD_PATH.read_text(encoding="utf-8").splitlines()

# ---------------------------------------------------------------------------
# Datos de figuras y tablas
# ---------------------------------------------------------------------------

FIGURES = {
    1: ("contexto-del-sistema.png", "Contexto del sistema SIGPT"),
    2: ("casos-de-uso-del-sistema.png", "Casos de uso del sistema"),
    3: ("cun-01-roles-atencion-cliente.png", "Roles del proceso de atención al cliente"),
    4: ("cun-02-actividad-atencion-cliente.png", "Actividad del proceso de atención al cliente"),
    5: ("cun-03-roles-materias-primas.png", "Roles del proceso de materias primas"),
    6: ("cun-04-actividad-materias-primas.png", "Actividad del proceso de materias primas"),
    7: ("cun-05-roles-tareas-operarios.png", "Roles del proceso de tareas de operarios"),
    8: ("cun-06-actividad-tareas-operarios.png", "Actividad del proceso de tareas de operarios"),
    9: ("01-paquetes.png", "Diagrama de paquetes"),
    10: ("02-clases-seguridad.png", "Clases del módulo de seguridad"),
    11: ("03-clases-pedidos.png", "Clases del módulo de pedidos"),
    12: ("04-clases-abastecimiento.png", "Clases del módulo de abastecimiento"),
    13: ("05-clases-planta.png", "Clases del módulo de planta"),
    14: ("06-estados-pedido.png", "Máquina de estados del pedido"),
    15: ("07-secuencia-registrar-pedido.png", "Secuencia de registro de pedido"),
    16: ("08-secuencia-asignar-operarios.png", "Secuencia de asignación de operarios"),
    17: ("09-secuencia-registrar-avance.png", "Secuencia de registro de avance"),
    18: ("10-erd.png", "Modelo entidad-relación"),
    19: ("11-componentes.png", "Diagrama de componentes"),
    20: ("12-despliegue.png", "Diagrama de despliegue"),
    21: ("13-objetos-pedido.png", "Instantánea ficticia de objetos del pedido"),
    22: ("14-actividad-pedido-calidad.png", "Actividad del sistema: pedido a calidad"),
    23: ("15-patrones-reportes.png", "Colaboraciones y patrones del subsistema de reportes"),
}

TABLAS_PRINCIPALES = [
    "Control de versiones",
    "Fuentes documentales",
    "Definiciones y siglas",
    "Decisiones D1–D10",
    "Requisitos de desarrollo RDS1–RDS6",
    "Casos de uso del sistema",
    "Actores y perfiles",
    "Matriz de accesos por perfil",
    "Reglas de dominio RD1–RD8",
    "Requisitos de calidad RNF/RC",
    "Módulos de negocio",
    "Reglas de dependencia entre capas",
    "Reglas de negocio y ubicación",
    "Diccionario de tablas principales",
    "Índices y rendimiento",
    "Stack tecnológico",
    "Patrones de diseño",
    "Pruebas por suite",
    "Trazabilidad regla → clase → tabla → pantalla → prueba",
    "Matriz negocio → sistema → módulo",
    "Solicitudes de cambio",
    "Plan de entregables",
]

TABLAS_DICCIONARIO = [
    ("Seguridad", "perfil", "Perfiles de acceso"),
    ("Seguridad", "usuario", "Usuarios del sistema"),
    ("Seguridad", "opcion", "Opciones del menú"),
    ("Seguridad", "perfil_opcion", "Permisos por perfil"),
    ("Seguridad", "registro_auditoria", "Auditoría de operaciones"),
    ("Pedidos", "cliente", "Clientes"),
    ("Pedidos", "pedido", "Pedidos textiles"),
    ("Pedidos", "ficha_tecnica", "Ficha técnica del pedido"),
    ("Pedidos", "cotizacion", "Cotizaciones"),
    ("Pedidos", "adelanto", "Adelantos"),
    ("Pedidos", "orden_produccion", "Órdenes de producción"),
    ("Abastecimiento", "proveedor", "Proveedores"),
    ("Abastecimiento", "insumo", "Insumos"),
    ("Abastecimiento", "solicitud_cotizacion", "Solicitudes de cotización (RFQ)"),
    ("Abastecimiento", "cotizacion_proveedor", "Respuestas de proveedores"),
    ("Abastecimiento", "orden_compra", "Órdenes de compra"),
    ("Abastecimiento", "orden_compra_detalle", "Detalle de orden de compra"),
    ("Abastecimiento", "movimiento_kardex", "Movimientos de kardex"),
    ("Abastecimiento", "orden_produccion_insumo", "Consumo teórico por orden"),
    ("Planta", "operario", "Operarios"),
    ("Planta", "maquina", "Máquinas"),
    ("Planta", "turno", "Turnos"),
    ("Planta", "asignacion", "Asignaciones de planta"),
    ("Planta", "registro_avance", "Avances de producción"),
    ("Planta", "lote", "Lotes producidos"),
    ("Planta", "lote_insumo", "Trazabilidad lote-insumo"),
    ("Planta", "inspeccion_calidad", "Inspecciones de calidad"),
    ("Planta", "incidencia", "Incidencias"),
    ("Planta", "parte_diario_produccion", "Parte diario de producción"),
    ("Reportes", "reporte_gerencial", "Catálogo de reportes"),
    ("Reportes", "formato_salida", "Formatos de salida"),
    ("Reportes", "reporte_generado", "Historial de reportes"),
    ("Catálogos", "moneda", "Monedas"),
    ("Catálogos", "tipo_cambio", "Tipos de cambio"),
    ("Catálogos", "parametro", "Parámetros del negocio"),
]

TABLAS_PRUEBAS = [
    ("PedidoLNTest", 6, "RD1, cliente inactivo, viabilidad y auditoría"),
    ("CotizacionLNTest", 5, "Vigencia de 15 días, RD2 y cotización vencida"),
    ("AsignacionLNTest", 4, "RD3, máquina en mantenimiento y ocupada"),
    ("AvanceLNTest", 4, "R-Varianza, lote generado e incidencia"),
    ("CalidadLNTest", 4, "RD7, R-Merma y cierre de lote"),
    ("FabricaEstadoPedidoTest", 5, "Transiciones del ciclo de vida del pedido"),
    ("SeguridadLNTest", 7, "Autenticación, intentos, bloqueo y cuentas"),
    ("SeguridadAdminLNTest", 5, "Alta de usuario, duplicidad, clave y reseteo"),
    ("PruebasPlantillasTest", 53, "Render de las 24 pantallas y permisos"),
    ("HashHelperTest", 6, "Hash PBKDF2 y salt por usuario"),
    ("MenuHelperTest", 5, "Menú por perfil y control de rutas"),
    ("SigptApplicationTests", 2, "Arranque del contexto Spring"),
    ("InsumoLNTest", 5, "RD5 y proveedor inactivo"),
    ("KardexLNTest", 4, "Stock y RD4"),
    ("ReporteLNTest", 9, "Orquestación de reportes/formatos, historial y filtros; cálculo simulado"),
    ("ReportesFiltrosTest", 11, "Filtros aplicados, conservados y exportados"),
    ("PedidosBandejaTest", 7, "Filtros de la bandeja y semáforo"),
    ("FiltrosReporteTest", 5, "Rango inclusivo y cadena de consulta"),
    ("TitulosPantallaTest", 1, "Título desde la opción de menú"),
]


def test_evidence() -> tuple[list[tuple], dict[str, int]]:
    """Lee resultados conservados sin ejecutar pruebas ni conectar con la BD."""
    reports = sorted((ROOT / "target" / "surefire-reports").glob("TEST-*.xml"))
    if not reports:
        raise FileNotFoundError("No hay informes Surefire: no se inventan resultados.")
    descriptions = {name: description for name, _, description in TABLAS_PRUEBAS}
    rows = []
    totals = dict(tests=0, failures=0, errors=0, skipped=0, suites=0)
    for path in reports:
        suite = ET.parse(path).getroot()
        name = suite.attrib["name"].rsplit(".", 1)[-1]
        counts = {key: int(suite.attrib.get(key, "0"))
                  for key in ("tests", "failures", "errors", "skipped")}
        for key, count in counts.items():
            totals[key] += count
        totals["suites"] += 1
        rows.append((name, counts["tests"], descriptions.get(name, "Ver informe Surefire")))
    return rows, totals

# ---------------------------------------------------------------------------
# Anexo B: tablas del DDL seleccionado
# ---------------------------------------------------------------------------

ANEXO_B_TABLES = [
    ("perfil", "Perfiles de acceso del sistema. Agrupa los permisos que se asignan a cada usuario."),
    ("usuario", "Usuarios del sistema. Almacena el hash de la clave, el perfil asignado y el control de intentos fallidos."),
    ("opcion", "Opciones del menú. Define la jerarquía de navegación y la URL de cada pantalla."),
    ("pedido", "Pedidos textiles. Es la entidad raíz del proceso PN1 y concentra el estado del ciclo de vida."),
    ("orden_produccion", "Órdenes de producción. Se generan a partir de un pedido viable y alimentan el proceso PN3."),
    ("movimiento_kardex", "Movimientos de almacén. Registra ingresos, salidas y ajustes de insumos para el proceso PN2."),
]

# ---------------------------------------------------------------------------
# Estado de numeración
# ---------------------------------------------------------------------------

table_counter = 0
table_captions: list[str] = []
figure_captions: list[str] = []
section_table_counts: dict[str, int] = {}

# ---------------------------------------------------------------------------
# Utilidades Markdown
# ---------------------------------------------------------------------------


def find_heading(prefix: str) -> tuple[int, int, str]:
    for i, line in enumerate(MD):
        match = re.match(r"^(#{2,4})\s+(.*)$", line)
        if match and match.group(2).strip().startswith(prefix):
            return i, len(match.group(1)), match.group(2).strip()
    raise KeyError(f"No se encontró el encabezado: {prefix}")


def extract(prefix: str) -> list[str]:
    start, level, _ = find_heading(prefix)
    end = len(MD)
    for i in range(start + 1, len(MD)):
        match = re.match(r"^(#{2,4})\s+", MD[i])
        if match and len(match.group(1)) <= level:
            end = i
            break
    return MD[start + 1:end]


def extract_ddl(table: str) -> str:
    """Extrae el DDL de una tabla y sus índices desde schema.sql."""
    lines = SCHEMA_PATH.read_text(encoding="utf-8").splitlines()
    start = None
    for index, line in enumerate(lines):
        if re.match(rf"^CREATE TABLE {re.escape(table)} \(", line):
            start = index
            break
    if start is None:
        return f"-- No se encontró la tabla {table} en schema.sql"

    end = start
    while end < len(lines) and not lines[end].strip().endswith(";"):
        end += 1
    block = lines[start:end + 1]

    cursor = end + 1
    while cursor < len(lines):
        candidate = lines[cursor].strip()
        if not candidate or candidate.startswith("--"):
            cursor += 1
            continue
        if candidate.startswith("CREATE INDEX") and f" {table} " in candidate:
            block.append(candidate)
            cursor += 1
            continue
        break
    return "\n".join(block)


def md_table(headers: list[str], rows: list[tuple | list]) -> list[str]:
    lines = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join(["---"] * len(headers)) + "|",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(value) for value in row) + " |")
    return lines


# ---------------------------------------------------------------------------
# Utilidades Word
# ---------------------------------------------------------------------------


def set_run_font(run, name: str = "Arial", size: float | None = None,
                 bold: bool | None = None, italic: bool | None = None,
                 color: RGBColor | None = None) -> None:
    run.font.name = name
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.get_or_add_rFonts()
    rfonts.set(qn("w:eastAsia"), name)


def add_inline(paragraph, text: str, base_size: float | None = None) -> None:
    """Agrega texto con negritas, cursivas, código y enlaces simples."""
    token_re = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`|\[[^\]]+\]\([^)]+\))")
    position = 0
    for match in token_re.finditer(text):
        if match.start() > position:
            run = paragraph.add_run(text[position:match.start()].replace("\\*", "*"))
            set_run_font(run, size=base_size)
        token = match.group(0)
        if token.startswith("**") and token.endswith("**"):
            run = paragraph.add_run(token[2:-2].replace("`", ""))
            set_run_font(run, size=base_size, bold=True)
        elif token.startswith("`") and token.endswith("`"):
            run = paragraph.add_run(token[1:-1])
            set_run_font(run, name="Courier New", size=(base_size or 10) - 0.5)
        elif token.startswith("["):
            link_text = token[1:token.index("]")]
            run = paragraph.add_run(link_text)
            set_run_font(run, size=base_size, color=RGBColor(0x1F, 0x4E, 0x79))
        else:
            run = paragraph.add_run(token[1:-1].replace("`", ""))
            set_run_font(run, size=base_size, italic=True)
        position = match.end()
    if position < len(text):
        run = paragraph.add_run(text[position:].replace("\\*", "*"))
        set_run_font(run, size=base_size)


def add_paragraph(doc, text: str, style: str | None = None,
                  size: float | None = None, alignment=None) -> None:
    paragraph = doc.add_paragraph(style=style)
    if alignment is not None:
        paragraph.alignment = alignment
    add_inline(paragraph, text, base_size=size)


def add_caption(doc, text: str, alignment=WD_ALIGN_PARAGRAPH.LEFT) -> None:
    paragraph = doc.add_paragraph(style="Caption")
    paragraph.alignment = alignment
    run = paragraph.add_run(text)
    set_run_font(run, name="Arial", size=9, italic=True,
                 color=RGBColor(0x40, 0x40, 0x40))


def add_table_caption(doc, section_title: str) -> None:
    global table_counter
    table_counter += 1
    count = section_table_counts.get(section_title, 0) + 1
    section_table_counts[section_title] = count
    title = section_title if count == 1 else f"{section_title} ({count})"
    caption = f"Tabla {table_counter}. {title}"
    table_captions.append(caption)
    add_caption(doc, caption)


def shade_cell(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill)
    tc_pr.append(shading)


def repeat_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def add_table(doc, headers: list[str], rows: list[list[str]],
              section_title: str) -> None:
    add_table_caption(doc, section_title)
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True

    header_cells = table.rows[0].cells
    for index, header in enumerate(headers):
        cell = header_cells[index]
        cell.text = ""
        paragraph = cell.paragraphs[0]
        add_inline(paragraph, header, base_size=9)
        for run in paragraph.runs:
            run.bold = True
            set_run_font(run, name="Arial", size=9, bold=True)
        shade_cell(cell, "D9E2F3")
    repeat_header(table.rows[0])

    font_size = 9 if len(headers) <= 6 else 8
    for row_values in rows:
        cells = table.add_row().cells
        for index, value in enumerate(row_values):
            cell = cells[index]
            cell.text = ""
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(2)
            add_inline(paragraph, str(value), base_size=font_size)
            for run in paragraph.runs:
                set_run_font(run, name="Arial", size=font_size)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_code_block(doc, text: str) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(4)
    paragraph.paragraph_format.space_after = Pt(6)
    paragraph.paragraph_format.line_spacing = 1.0
    p_pr = paragraph._p.get_or_add_pPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), "F2F2F2")
    p_pr.append(shading)
    lines = text.splitlines() or [""]
    for index, line in enumerate(lines):
        run = paragraph.add_run(line)
        set_run_font(run, name="Courier New", size=8.5)
        if index < len(lines) - 1:
            run.add_break()


def add_figure_placeholder(doc, number: int) -> None:
    """Nombre histórico conservado: ahora inserta la figura, nunca un marcador."""
    filename, title = FIGURES[number]
    path = ROOT / "docs" / "diagramas" / filename
    if not path.is_file():
        raise FileNotFoundError(f"Falta la figura {number}: {path}")
    with Image.open(path) as image:
        width, height = image.size
    ratio = min(15.0 / width, 18.5 / height)
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.keep_with_next = True
    inline = paragraph.add_run().add_picture(
        str(path), width=Cm(width * ratio), height=Cm(height * ratio))
    inline._inline.docPr.set("descr", title)
    caption = f"Figura {number}. {title}"
    figure_captions.append(caption)
    add_caption(doc, caption, alignment=WD_ALIGN_PARAGRAPH.CENTER)


def add_heading(doc, text: str, level: int, page_break: bool = False) -> None:
    if page_break:
        doc.add_page_break()
    doc.add_heading(text, level=level)


def add_section_heading(doc, text: str, page_break: bool = False) -> None:
    add_heading(doc, text, 2, page_break=page_break)


def add_chapter_heading(doc, text: str, page_break: bool = True) -> None:
    add_heading(doc, text, 1, page_break=page_break)


# ---------------------------------------------------------------------------
# Render de contenido Markdown
# ---------------------------------------------------------------------------


def render_lines(doc, lines: list[str], section_title: str,
                 figure_ids: list[int] | None = None) -> None:
    figure_ids = list(figure_ids or [])
    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.rstrip()
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped == "---":
            i += 1
            continue

        # Bloques de código
        if stripped.startswith("```"):
            language = stripped[3:].strip().lower()
            i += 1
            code_lines: list[str] = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            if language == "mermaid":
                if figure_ids:
                    add_figure_placeholder(doc, figure_ids.pop(0))
                else:
                    add_paragraph(doc, "[Diagrama Mermaid incluido en la versión editable]",
                                  size=9)
            else:
                add_code_block(doc, "\n".join(code_lines))
            continue

        # Imágenes enlazadas: numeración estable para el DAS y el anexo académico.
        image_match = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", stripped)
        if image_match:
            filename = Path(image_match.group(2)).name
            number = next((key for key, value in FIGURES.items()
                           if value[0] == filename), None)
            if number is None:
                raise ValueError(f"Imagen sin entrada en FIGURES: {filename}")
            add_figure_placeholder(doc, number)
            if figure_ids and figure_ids[0] == number:
                figure_ids.pop(0)
            i += 1
            continue

        # Tablas
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(
                r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1]):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip())
                i += 1
            parsed = []
            for row in table_lines:
                cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
                if all(re.match(r"^:?-+:?$", cell) for cell in cells if cell):
                    continue
                parsed.append(cells)
            if parsed:
                max_cols = max(len(row) for row in parsed)
                normalized = [row + [""] * (max_cols - len(row)) for row in parsed]
                add_table(doc, normalized[0], normalized[1:], section_title)
            continue

        # Encabezados internos (normalmente no aparecen en las subsecciones extraídas)
        heading_match = re.match(r"^(#{2,4})\s+(.*)$", stripped)
        if heading_match:
            level = min(len(heading_match.group(1)), 3)
            text = re.sub(r"^\d+(\.\d+)*\.?\s*", "", heading_match.group(2).strip())
            add_heading(doc, text, level)
            i += 1
            continue

        # Citas
        if stripped.startswith(">"):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.left_indent = Cm(0.6)
            paragraph.paragraph_format.space_after = Pt(6)
            add_inline(paragraph, " ".join(quote_lines), base_size=10)
            for run in paragraph.runs:
                if run.font.name != "Courier New":
                    run.italic = True
                run.font.color.rgb = RGBColor(0x40, 0x40, 0x40)
            continue

        # Listas
        bullet_match = re.match(r"^(\s*)[-*]\s+(.*)$", raw)
        if bullet_match:
            indent = len(bullet_match.group(1))
            style = "List Bullet 2" if indent >= 2 else "List Bullet"
            paragraph = doc.add_paragraph(style=style)
            add_inline(paragraph, bullet_match.group(2), base_size=11)
            i += 1
            continue

        number_match = re.match(r"^\s*\d+\.\s+(.*)$", raw)
        if number_match:
            paragraph = doc.add_paragraph(style="List Number")
            add_inline(paragraph, number_match.group(1), base_size=11)
            i += 1
            continue

        # Párrafo normal: agrupa líneas hasta un bloque especial o línea vacía
        paragraph_lines = [stripped]
        i += 1
        while i < len(lines):
            candidate = lines[i].strip()
            if not candidate:
                break
            if candidate.startswith(("```", "|", ">", "#", "![")):
                break
            if re.match(r"^\s*[-*]\s+", lines[i]) or re.match(r"^\s*\d+\.\s+", lines[i]):
                break
            paragraph_lines.append(candidate)
            i += 1
        add_paragraph(doc, " ".join(paragraph_lines))


# ---------------------------------------------------------------------------
# Secciones personalizadas
# ---------------------------------------------------------------------------

PURPOSE = (
    "Este documento describe la arquitectura del Sistema Integral de Gestión de "
    "Producción Textil (SIGPT) de Textiles Andinos S.A.C. Presenta las decisiones "
    "de diseño, la organización en capas y módulos, los casos de uso relevantes, "
    "las vistas 4+1 y la trazabilidad entre requisitos, código, datos y pruebas."
)

SCOPE = (
    "SIGPT cubre la gestión de pedidos textiles, clientes, proveedores e insumos, "
    "asignación de operarios y maquinaria, registro de avance, control de calidad "
    "y reportes gerenciales. El alcance funcional comprende los casos de uso "
    "EF-1001-2 a EF-1001-8 y ocho perfiles de usuario."
)

GLOBAL_VIEW = (
    "El documento se organiza en doce capítulos. Los capítulos 1 a 4 presentan el "
    "contexto, las decisiones y los casos de uso; los capítulos 5 a 7 desarrollan "
    "las vistas lógica, de procesos y de datos; los capítulos 8 y 9 cubren la "
    "implementación y el despliegue; y los capítulos 10 a 12 cierran con calidad, "
    "trazabilidad y anexos."
)

DECISIONES = [
    "D1. Estilo arquitectónico: monolito modular en capas, cliente-servidor web.",
    "D2. Infraestructura: on-premise, dentro de la LAN de la planta, con respaldo externo.",
    "D3. Plataforma: Java 17, Spring Boot 3.5.16, MySQL 8.0 y Maven.",
    "D4. Organización del código: tres niveles y capas, con un paquete por módulo.",
    "D5. Presentación: MVC con Thymeleaf y pantallas de oficina y planta táctil.",
    "D6. Lógica de negocio: clases LN como fachada; reglas implementadas y límites RD3/RD6/RD8 declarados en trazabilidad.",
    "D7. Acceso a datos: DAO con JDBC y SQL parametrizado detrás de interfaces.",
    "D8. Seguridad: login propio, sesión y permisos por perfil desde la base de datos.",
    "D9. Patrones: Fachada, Template Method, Strategy, Bridge y State; fábricas/registro y singleton Spring como variantes. Notificación por interfaz, sin Adapter GoF completo.",
    "D10. Proceso: RDS2 propone Scrum de dos semanas; el plan local agrupa tres entregables semanales. Sin actas que acrediten ceremonias; vistas 4+1 para documentar el diseño.",
]

METAS = (
    "La arquitectura busca garantizar trazabilidad de principio a fin, seguridad "
    "por perfil, respuesta menor a dos segundos en consultas de planta, "
    "disponibilidad del 99,5 % en horario de tres turnos, usabilidad táctil y "
    "mantenibilidad mediante módulos independientes."
)

RESTRICCIONES = (
    "El sistema se ejecuta on-premise en la red local de la planta, sobre Java 17, "
    "Spring Boot 3.5.16, MySQL 8.0 y Maven. No usa ORM ni expone una API REST en "
    "esta versión. La interfaz es web y debe funcionar en navegadores modernos, "
    "incluidas terminales táctiles de planta."
)

ACTORES = [
    ("Jefe de Producción", "Jefe de Producción", "Pedidos, clientes, cotizaciones y reportes"),
    ("Jefe de Logística", "Jefe de Logística", "Proveedores, insumos, RFQ y órdenes de compra"),
    ("Supervisor de Tareas", "Supervisor", "Asignación, avance, calidad e incidencias"),
    ("Operario", "Operario", "Registro de avance de producción"),
    ("Encargado de Almacén", "Almacén", "Insumos y kardex"),
    ("Cliente", "Cliente", "Consulta del estado del pedido"),
    ("Proveedor", "Proveedor", "Consulta de RFQ y órdenes de compra"),
    ("Gerencia General", "Gerencia", "Reportes gerenciales de solo lectura"),
]

CASOS_USO = [
    ("EF-1001-2", "Iniciar sesión", "Autenticación por usuario y perfil, con bloqueo por intentos fallidos."),
    ("EF-1001-3", "Gestionar pedido textil", "Registro del pedido, ficha técnica, cotización, adelanto y orden de producción."),
    ("EF-1001-4", "Gestionar clientes", "Alta, consulta y actualización de clientes."),
    ("EF-1001-5", "Gestionar proveedores e insumos", "Proveedores, insumos, RFQ, órdenes de compra y kardex."),
    ("EF-1001-6", "Asignar operarios y maquinaria", "Asignación de operarios, máquinas y turnos con control de jornada."),
    ("EF-1001-7", "Registrar avance y calidad", "Avance de producción, lotes, inspecciones e incidencias."),
    ("EF-1001-8", "Generar reportes gerenciales", "Reportes de avance, productividad, consumo y eficiencia."),
]

PROCESOS = [
    ("PN1. Atención al cliente", "Comprende el contacto con el cliente, el registro del pedido, la ficha técnica, la cotización, el adelanto y la generación de la orden de producción. Su resultado es una orden lista para planta."),
    ("PN2. Gestión de materias primas", "Comprende la homologación de proveedores, la solicitud de cotización, la orden de compra, la recepción en almacén y el registro en el kardex. Su resultado es el abastecimiento trazable de insumos."),
    ("PN3. Gestión de tareas de operarios", "Comprende la asignación de operarios y maquinaria, el registro de avance, el control de calidad y el cierre del lote. Su resultado es la producción trazable y conforme."),
]

UI_RESTRICTIONS = (
    "La interfaz se organiza en dos familias: pantallas de oficina para gestión y "
    "pantallas táctiles para planta. El acceso se valida en cada petición, la sesión "
    "expira por inactividad y los formularios aplican validación de entrada. No se "
    "incluyen capturas de pantalla en esta versión del documento."
)

CALIDAD_ESTRATEGIA = (
    "Hay pruebas unitarias con JUnit 5/Mockito e integración de contexto, filtros y "
    "presentación con Spring Boot/MockMvc y MySQL. Existen planes JMeter/Python y "
    "resultados históricos, no reejecutados en esta actualización. La CI configura "
    "MySQL y ejecuta Maven; no acredita aceptación integral o pentest."
)

CALIDAD_CARGA = (
    "El plan de carga vive en `docs/pruebas-carga/plan-carga-sigpt.jmx` y el script "
    "de apoyo en `scripts/prueba-carga.py`. El cierre técnico conserva una muestra "
    "local de 600 solicitudes (p95 global declarado: 200 ms; máximo: 597 ms), sin "
    "archivos crudos. No demuestra rendimiento con datos de producción ni disponibilidad."
)

TRAZABILIDAD_RESUMEN = (
    "Hay implementación asociada a los siete casos de uso y pruebas seleccionadas. "
    "No se acredita cobertura exhaustiva ni aceptación de RD1–RD8: RD3, RD6 y RD8 "
    "tienen límites explícitos. La matriz cita métodos reales y marca evidencia pendiente."
)

CAMBIOS_RESUMEN = (
    "Las decisiones D1–D10 están consolidadas en el capítulo 3. Las solicitudes de "
    "cambio CHG y los pendientes se documentan en el Anexo C, con su estado y evidencia."
)

COMPONENTES = (
    "La Figura 19 muestra los componentes del sistema y sus dependencias: "
    "presentación, negocio, datos, entidades, utilidades y utilidades web. La "
    "presentación delega en LN; planta y reportes usan DAO de otros módulos. No se "
    "declara aislamiento estricto entre módulos ni transacción global de negocio."
)

BUILD = (
    "El proyecto se construye con Maven y JDK 17. El comando `mvn clean verify` "
    "compila, ejecuta pruebas y empaqueta el JAR. Hay 148 casos en los informes previos; "
    "no se ejecuta Maven al regenerar el documento. La integración continua "
    "se ejecuta en GitHub Actions con MySQL 8.0."
)

RESPALDO = (
    "El diseño on-premise requiere respaldo externo y pruebas de restauración. "
    "No se adjuntan configuración ni actas de ejecución. El 99,5 % es disponibilidad "
    "objetivo, no una medición. HTTPS, VPN, kiosko y monitoreo no se acreditan desplegados."
)


# ---------------------------------------------------------------------------
# Construcción del documento
# ---------------------------------------------------------------------------


def configure_styles(doc: Document) -> None:
    styles = doc.styles

    normal = styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(11)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(6)

    for name, size, before, after in [
        ("Heading 1", 16, 18, 8),
        ("Heading 2", 13, 12, 6),
        ("Heading 3", 11, 10, 4),
    ]:
        style = styles[name]
        style.font.name = "Arial"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.italic = False
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    title = styles["Title"]
    title.font.name = "Arial"
    title.font.size = Pt(20)
    title.font.bold = True
    title.font.color.rgb = RGBColor(0, 0, 0)

    caption = styles["Caption"]
    caption.font.name = "Arial"
    caption.font.size = Pt(9)
    caption.font.italic = True
    caption.font.color.rgb = RGBColor(0x40, 0x40, 0x40)
    caption.paragraph_format.space_after = Pt(6)


def configure_page(doc: Document) -> None:
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)
    section.different_first_page_header_footer = True


def add_header_footer(doc: Document) -> None:
    section = doc.sections[0]

    header = section.header.paragraphs[0]
    header.text = ""
    header.paragraph_format.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT)
    run = header.add_run("SIGPT — Documento de Arquitectura de Software")
    set_run_font(run, name="Arial", size=8.5, color=RGBColor(0x60, 0x60, 0x60))
    run = header.add_run(f"\tVersión {VERSION}")
    set_run_font(run, name="Arial", size=8.5, color=RGBColor(0x60, 0x60, 0x60))

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.text = ""
    run = footer.add_run("Página ")
    set_run_font(run, name="Arial", size=8.5)
    add_field(footer, "PAGE")
    run = footer.add_run(" de ")
    set_run_font(run, name="Arial", size=8.5)
    add_field(footer, "NUMPAGES")


def add_field(paragraph, instruction: str) -> None:
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(separate)
    run._r.append(text)
    run._r.append(end)
    set_run_font(run, name="Arial", size=8.5)


def add_toc(doc: Document) -> None:
    paragraph = doc.add_paragraph()
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = 'TOC \\o "1-3" \\h \\z \\u'
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "Actualice el campo en Word para generar la tabla de contenido."
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(separate)
    run._r.append(text)
    run._r.append(end)

    settings = doc.settings.element
    update = OxmlElement("w:updateFields")
    update.set(qn("w:val"), "true")
    settings.append(update)


def add_initial_block(doc: Document) -> tuple:
    title = doc.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("SIGPT")
    set_run_font(run, name="Arial", size=26, bold=True)
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("Documento de Arquitectura de Software")
    set_run_font(run, name="Arial", size=16, bold=True)

    metadata = [
        ("Sistema", "Sistema Integral de Gestión de Producción Textil (SIGPT)"),
        ("Empresa", "Textiles Andinos S.A.C. — UNMSM / FISI"),
        ("Versión", f"{VERSION} — revisión documental {REVISION_DATE}"),
        ("Curso", "Diseño de Software / Ingeniería de Software"),
        ("Equipo", "Grupo N.º 4 — Aguirre Ircash L. E. · Arizaga Paez J. R. F. · "
                   "Ccapcha Espinoza B. R. · Ushiñahua Castañeda P. C. · Ventura Enciso A. J."),
    ]
    for label, value in metadata:
        paragraph = doc.add_paragraph()
        paragraph.paragraph_format.space_after = Pt(2)
        run = paragraph.add_run(f"{label}: ")
        set_run_font(run, name="Arial", size=10.5, bold=True)
        run = paragraph.add_run(value)
        set_run_font(run, name="Arial", size=10.5)

    doc.add_page_break()
    add_heading(doc, "Control de versiones", 1, page_break=False)
    add_table(
        doc,
        ["Versión", "Fecha", "Descripción", "Autor"],
        [
            ["1.0", "12/11/2026", "Consolidación inicial del documento de arquitectura", "Equipo SIGPT G4"],
            ["1.1", "12/11/2026", "Filtros de reportes y pruebas de regresión", "Equipo SIGPT G4"],
            ["1.2", "12/11/2026", "Base editable para el documento Word", "Equipo SIGPT G4"],
            ["1.3", REVISION_DATE, "Contraste con código e informes; figuras reales y Anexo E del temario, sin cambios funcionales", "Revisión documental SIGPT"],
        ],
        "Control de versiones",
    )

    add_heading(doc, "Tabla de contenido", 1, page_break=True)
    add_toc(doc)

    add_heading(doc, "Lista de figuras", 1, page_break=True)
    figures_placeholder = doc.add_paragraph("[[LISTA_FIGURAS]]")

    add_heading(doc, "Lista de tablas", 1, page_break=False)
    tables_placeholder = doc.add_paragraph("[[LISTA_TABLAS]]")

    return figures_placeholder, tables_placeholder


def fill_list(placeholder, items: list[str]) -> None:
    for item in items:
        paragraph = placeholder.insert_paragraph_before(item)
        paragraph.style = "List Number"


def build() -> None:
    global table_counter
    table_counter = 0
    table_captions.clear()
    figure_captions.clear()
    section_table_counts.clear()
    evidence_rows, totals = test_evidence()
    missing = [filename for filename, _ in FIGURES.values()
               if not (ROOT / "docs" / "diagramas" / filename).is_file()]
    if missing:
        raise FileNotFoundError(f"Regenerar figuras antes del Word: {missing}")
    # Conservar la versión recibida, incluidas posibles ediciones manuales/campos.
    backup = BASE / "respaldos" / "SIGPT-DAS-base-antes-v1.3.docx"
    if OUT_PATH.exists() and not backup.exists():
        backup.parent.mkdir(exist_ok=True)
        shutil.copy2(OUT_PATH, backup)
        print(f"Respaldo conservado: {backup}")
    doc = Document()
    configure_styles(doc)
    configure_page(doc)
    add_header_footer(doc)

    figures_placeholder, tables_placeholder = add_initial_block(doc)

    # ------------------------------------------------------------------
    # Capítulo 1
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "1. Introducción")
    add_section_heading(doc, "1.1 Propósito")
    add_paragraph(doc, PURPOSE)

    add_section_heading(doc, "1.2 Alcance")
    add_paragraph(doc, SCOPE)
    add_paragraph(doc, "**Fuera de alcance:** contabilidad financiera profunda, planillas de personal, integración SUNAT y despacho con guía de remisión.")

    add_section_heading(doc, "1.3 Definiciones, siglas y abreviaturas")
    add_table(doc, ["Término", "Significado"], [
        ["RD", "Requisito de dominio"],
        ["RC", "Requisito de calidad"],
        ["RNF", "Requisito no funcional"],
        ["RDS", "Requisito de desarrollo"],
        ["EF", "Especificación funcional"],
        ["CUN", "Caso de uso del negocio"],
        ["LN", "Lógica de negocio"],
        ["DAO", "Objeto de acceso a datos"],
        ["DAS", "Documento de Arquitectura de Software"],
        ["4+1", "Modelo de vistas de Kruchten"],
    ], "Definiciones y siglas")

    add_section_heading(doc, "1.4 Referencias documentales")
    add_table(doc, ["Código", "Documento", "Uso"], [
        ["F1", "G4 - Modelo de Negocio - Textiles Andinos S.A.C.pdf", "Perfil, visión, casos de uso del negocio y especificación de requisitos"],
        ["F2", "G4 - SIGPT - Especificacion_de_Requerimientos_Semana15.pdf", "Especificación funcional y no funcional con wireframes"],
        ["F3", "Proyecto para crear Menus y Seguridad capas.pdf", "Laboratorio del curso sobre arquitectura n-capas y seguridad"],
        ["F4", "docs/Decisiones-de-Diseno.md", "Decisiones D1–D10 contrastadas con código"],
        ["F5", "../Diseno de software/ (24 documentos)", "Temario completo, correspondencia en Anexo E"],
        ["F6", "src/, pom.xml, CI e informes Surefire", "Evidencia local de implementación/pruebas, sin reejecución"],
    ], "Fuentes documentales")
    add_paragraph(doc, "**Criterio rector:** cuando F1 y F2 difieren, prima F1 por ser el documento final y más completo. Las diferencias se registran en el Anexo C.")

    add_section_heading(doc, "1.5 Vista global del documento")
    add_paragraph(doc, GLOBAL_VIEW)
    add_figure_placeholder(doc, 1)

    # ------------------------------------------------------------------
    # Capítulo 2
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "2. Representación arquitectónica")
    add_section_heading(doc, "2.1 Estilo arquitectónico")
    add_paragraph(doc, "SIGPT se construye como un **monolito modular en capas**, con cliente-servidor web y vistas renderizadas en el servidor. La lógica de negocio se concentra en clases LN y el acceso a datos se aísla mediante DAO con JDBC.")

    add_section_heading(doc, "2.2 Modelo de vistas 4+1")
    add_paragraph(doc, "El documento adopta el modelo 4+1: vista de escenarios o casos de uso, vista lógica, vista de procesos, vista de implementación y vista de despliegue. La vista de datos se incorpora como complemento de la vista lógica.")

    add_section_heading(doc, "2.3 Arquitectura de tres niveles y capas")
    add_table(doc, ["Nivel", "Capa", "Responsabilidad"], [
        ["01 BackEnd", "negocio", "Clases LN, fachada de módulo y reglas RD1–RD8"],
        ["01 BackEnd", "datos", "Interfaces DAO e implementación JDBC"],
        ["02 FrontEnd", "presentacion", "Controladores MVC y vistas Thymeleaf"],
        ["03 Transversal", "entidades", "Clases del dominio"],
        ["03 Transversal", "utiles", "Hash, documentos, notificación local y exportación; parámetros en negocio/comun"],
        ["03 Transversal", "utilesweb", "Sesión, permisos, menú y manejo de errores"],
    ], "Arquitectura de tres niveles y capas")

    add_section_heading(doc, "2.4 Principios de organización modular")
    add_paragraph(doc, "Dentro de cada capa hay paquetes de seguridad, pedidos, abastecimiento, planta y reportes. La separación por módulo es organizativa: planta y reportes consultan DAO de otros módulos. La presentación delega en LN y no accede directamente a datos; no se acredita aislamiento estricto entre módulos.")

    # ------------------------------------------------------------------
    # Capítulo 3
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "3. Metas, restricciones y decisiones")
    add_section_heading(doc, "3.1 Metas arquitectónicas")
    add_paragraph(doc, METAS)

    add_section_heading(doc, "3.2 Restricciones técnicas y organizativas")
    add_paragraph(doc, RESTRICCIONES)

    add_section_heading(doc, "3.3 Decisiones D1–D10")
    for decision in DECISIONES:
        add_paragraph(doc, decision, style="List Bullet")

    add_section_heading(doc, "3.4 Requisitos de desarrollo RDS1–RDS6")
    render_lines(doc, extract("2.5 Requisitos de desarrollo"), "Requisitos de desarrollo RDS1–RDS6")

    add_section_heading(doc, "3.5 Exclusiones deliberadas")
    render_lines(doc, extract("11. Lo que no se usa"), "Exclusiones deliberadas")

    # ------------------------------------------------------------------
    # Capítulo 4
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "4. Vista de casos de uso y escenarios")
    add_section_heading(doc, "4.1 Descripción del negocio")
    add_paragraph(doc, "Textiles Andinos S.A.C. produce tejidos para exportación. El negocio se organiza en tres procesos: atención al cliente, gestión de materias primas y gestión de tareas de operarios. SIGPT reemplaza los registros manuales por una fuente única, auditable y trazable.")
    add_paragraph(doc, "La Figura 2 resume los casos de uso del sistema y su relación con los actores.")
    add_figure_placeholder(doc, 2)

    add_section_heading(doc, "4.2 Procesos de negocio PN1, PN2 y PN3")
    for title, description in PROCESOS:
        add_paragraph(doc, f"**{title}.** {description}")
    for number in [3, 4, 5, 6, 7, 8]:
        add_figure_placeholder(doc, number)

    add_section_heading(doc, "4.3 Modelo de dominio")
    add_paragraph(doc, "El modelo de dominio se organiza en cinco módulos: seguridad, pedidos, abastecimiento, planta y reportes. Las entidades principales son Pedido, Cliente, Cotización, OrdenProduccion, Insumo, MovimientoKardex, Asignacion, RegistroAvance, Lote e InspeccionCalidad. El modelo entidad-relación completo se presenta en el capítulo 7.")

    add_section_heading(doc, "4.4 Actores y perfiles")
    add_table(doc, ["Actor", "Perfil", "Responsabilidad"], ACTORES, "Actores y perfiles")

    add_section_heading(doc, "4.5 Casos de uso del sistema")
    render_lines(doc, extract("2.1 Alcance funcional"), "Casos de uso del sistema")

    add_section_heading(doc, "4.6 Matriz de accesos por perfil")
    render_lines(doc, extract("2.2 Matriz de accesos"), "Matriz de accesos por perfil")

    add_section_heading(doc, "4.7 Casos de uso relevantes para la arquitectura")
    add_table(doc, ["Código", "Caso de uso", "Descripción"], CASOS_USO, "Casos de uso relevantes")

    add_section_heading(doc, "4.8 Reglas de dominio RD1–RD8")
    render_lines(doc, extract("2.3 Reglas de dominio"), "Reglas de dominio RD1–RD8")

    add_section_heading(doc, "4.9 Interfaz de usuario")
    render_lines(doc, extract("8. Vista de interfaz de usuario"), "Interfaz de usuario")

    add_section_heading(doc, "4.10 Restricciones de la vista de casos de uso")
    add_paragraph(doc, UI_RESTRICTIONS)

    add_section_heading(doc, "4.11 Requisitos de calidad y QoS")
    render_lines(doc, extract("2.4 Requisitos de calidad"), "Requisitos de calidad RNF/RC")

    # ------------------------------------------------------------------
    # Capítulo 5
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "5. Vista lógica")
    add_section_heading(doc, "5.1 Estructura de niveles, capas y paquetes")
    render_lines(doc, extract("3.1 Estructura de niveles"), "Estructura de niveles y capas")

    add_section_heading(doc, "5.2 Módulos de negocio")
    render_lines(doc, extract("3.2 Módulos de negocio"), "Módulos de negocio")

    add_section_heading(doc, "5.3 Reglas de dependencia entre capas")
    add_paragraph(doc, "La tabla de 5.1 distingue las dependencias reales: presentación no accede a datos; LN usa interfaces DAO y el componente concreto AuditoriaHelper; utilidades de documentos/notificación sí usan entidades. Hay DAO cruzados entre módulos y no una transacción global LN acreditada. No confundir bajo acoplamiento deseado con independencia total demostrada.")

    add_section_heading(doc, "5.4 Interfaces entre capas")
    add_paragraph(doc, "Las clases LN exponen operaciones de negocio y las interfaces DAO aíslan el acceso a MySQL. La presentación solo invoca clases LN; nunca ejecuta SQL ni conoce la implementación concreta de un DAO.")

    add_section_heading(doc, "5.5 Diagrama de paquetes")
    render_lines(doc, extract("3.4 Diagrama de paquetes"), "Diagrama de paquetes", [9])

    add_section_heading(doc, "5.6 Diagrama de clases por módulo")
    render_lines(doc, extract("3.5 Diagrama de clases"), "Diagrama de clases por módulo",
                 [10, 11, 12, 13])

    add_section_heading(doc, "5.7 Decisiones de modelado")
    render_lines(doc, extract("3.6 Decisiones de modelado"), "Decisiones de modelado")

    # ------------------------------------------------------------------
    # Capítulo 6
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "6. Vista de procesos")
    add_section_heading(doc, "6.1 Máquina de estados del pedido")
    render_lines(doc, extract("4.1 Máquina de estados"), "Máquina de estados del pedido", [14])

    add_section_heading(doc, "6.2 Secuencia: registrar pedido")
    render_lines(doc, extract("4.2 Secuencia: Registrar Pedido"), "Secuencia de registro de pedido", [15])

    add_section_heading(doc, "6.3 Secuencia: asignar operarios y maquinaria")
    render_lines(doc, extract("4.3 Secuencia: Asignar Operarios"), "Secuencia de asignación de operarios", [16])

    add_section_heading(doc, "6.4 Secuencia: registrar avance y control de calidad")
    render_lines(doc, extract("4.4 Secuencia: Registrar Avance"), "Secuencia de registro de avance", [17])

    add_section_heading(doc, "6.5 Reglas de negocio y su ubicación en el código")
    render_lines(doc, extract("4.5 Reglas de negocio"), "Reglas de negocio y ubicación")

    # ------------------------------------------------------------------
    # Capítulo 7
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "7. Vista de datos")
    add_section_heading(doc, "7.1 Modelo entidad-relación")
    render_lines(doc, extract("5.1 Modelo entidad-relación"), "Modelo entidad-relación", [18])

    add_section_heading(doc, "7.2 Diccionario de tablas principales")
    add_table(doc, ["Módulo", "Tabla", "Función"], TABLAS_DICCIONARIO, "Diccionario de tablas principales")

    add_section_heading(doc, "7.3 Script DDL resumido")
    render_lines(doc, extract("5.2 Script DDL"), "Script DDL resumido")

    add_section_heading(doc, "7.4 Índices y rendimiento")
    render_lines(doc, extract("5.3 Índices y rendimiento"), "Índices y rendimiento")

    add_section_heading(doc, "7.5 Acceso a datos con JDBC")
    render_lines(doc, extract("5.4 Accesos a datos"), "Acceso a datos con JDBC")

    add_section_heading(doc, "7.6 Catálogos y parámetros del sistema")
    render_lines(doc, extract("5.5 Catálogos y parámetros"), "Catálogos y parámetros")

    # ------------------------------------------------------------------
    # Capítulo 8
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "8. Vista de implementación")
    add_section_heading(doc, "8.1 Stack tecnológico")
    render_lines(doc, extract("6.1 Stack tecnológico"), "Stack tecnológico")

    add_section_heading(doc, "8.2 Estructura del código fuente")
    render_lines(doc, extract("3.3 Estructura de paquetes"), "Estructura del código fuente")

    add_section_heading(doc, "8.3 Diagrama de componentes")
    add_paragraph(doc, COMPONENTES)
    add_figure_placeholder(doc, 19)

    add_section_heading(doc, "8.4 Patrones de diseño")
    render_lines(doc, extract("6.3 Patrones de diseño"), "Patrones de diseño")

    add_section_heading(doc, "8.5 Principios SOLID")
    render_lines(doc, extract("6.4 SOLID aplicado"), "Principios SOLID")

    add_section_heading(doc, "8.6 Correspondencia con el laboratorio del curso")
    render_lines(doc, extract("6.2 Correspondencia con el laboratorio"), "Correspondencia con el laboratorio")

    add_section_heading(doc, "8.7 Construcción e integración continua")
    add_paragraph(doc, BUILD)

    # ------------------------------------------------------------------
    # Capítulo 9
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "9. Vista de despliegue")
    add_section_heading(doc, "9.1 Nodos físicos y topología")
    render_lines(doc, extract("7.1 Despliegue"), "Nodos físicos y topología")
    add_figure_placeholder(doc, 20)

    add_section_heading(doc, "9.2 Módulos de red")
    render_lines(doc, extract("7.2 Módulos de red"), "Módulos de red")

    add_section_heading(doc, "9.3 Seguridad del despliegue")
    render_lines(doc, extract("7.3 Seguridad"), "Seguridad del despliegue")

    add_section_heading(doc, "9.4 Operación, respaldo y recuperación")
    add_paragraph(doc, RESPALDO)

    # ------------------------------------------------------------------
    # Capítulo 10
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "10. Calidad y pruebas")
    add_section_heading(doc, "10.1 Estrategia de pruebas")
    add_paragraph(doc, CALIDAD_ESTRATEGIA)

    add_section_heading(doc, "10.2 Pruebas unitarias y de integración")
    render_lines(doc, extract("9.3 Plan de pruebas"), "Pruebas unitarias y de integración")

    add_section_heading(doc, "10.3 Pruebas de carga")
    add_paragraph(doc, CALIDAD_CARGA)

    add_section_heading(doc, "10.4 Integración continua")
    render_lines(doc, extract("9.2 Integración continua"), "Integración continua")

    add_section_heading(doc, f"10.5 Resultados conservados: {totals['tests']} casos")
    add_table(doc, ["Suite", "Casos", "Alcance"], evidence_rows, "Pruebas por suite")
    add_paragraph(doc, f"**Total: {totals['tests']} casos en {totals['suites']} suites.** "
                  f"Fallos: {totals['failures']}; errores: {totals['errors']}; "
                  f"omitidos: {totals['skipped']}. Fuente: informes Surefire conservados. "
                  "No se ejecutó Maven en esta revisión; no se afirma cobertura porcentual ni aceptación exhaustiva.")

    # ------------------------------------------------------------------
    # Capítulo 11
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "11. Trazabilidad")
    add_section_heading(doc, "11.1 Regla → clase → tabla → pantalla → prueba")
    render_lines(doc, extract("10.1 Regla"), "Trazabilidad regla → clase → tabla → pantalla → prueba")

    add_section_heading(doc, "11.2 Matriz negocio → sistema → módulo")
    render_lines(doc, extract("10.2 Matriz de trazabilidad"), "Matriz negocio → sistema → módulo")

    add_section_heading(doc, "11.3 Cobertura de requisitos")
    add_paragraph(doc, TRAZABILIDAD_RESUMEN)

    add_section_heading(doc, "11.4 Decisiones y cambios relevantes")
    add_paragraph(doc, CAMBIOS_RESUMEN)

    # ------------------------------------------------------------------
    # Capítulo 12
    # ------------------------------------------------------------------
    add_chapter_heading(doc, "12. Anexos")
    add_section_heading(doc, "Anexo A. Catálogo de diagramas")
    render_lines(doc, extract("13. Anexo"), "Catálogo de diagramas")

    add_section_heading(doc, "Anexo B. DDL seleccionado")
    add_paragraph(doc, "Este anexo reúne el DDL de las tablas que sostienen los procesos PN1, PN2 y PN3. El script completo, con las 35 tablas, se encuentra en `src/main/resources/db/schema.sql`.")
    for index, (table, description) in enumerate(ANEXO_B_TABLES, start=1):
        add_heading(doc, f"B.{index} Tabla {table}", 3)
        add_paragraph(doc, description)
        add_code_block(doc, extract_ddl(table))

    add_paragraph(doc, "El DDL anterior se reproduce desde schema.sql. Su comentario histórico de clave_hash menciona BCrypt/Argon2; la implementación real usa PBKDF2-HMAC-SHA256 (HashHelper). No se modifica el esquema al corregir la documentación.")

    add_section_heading(doc, "Anexo C. Solicitudes de cambio y pendientes")
    render_lines(doc, extract("12. Solicitudes de cambio"), "Solicitudes de cambio y pendientes")

    add_section_heading(doc, "Anexo D. Plan de entrega por entregables")
    render_lines(doc, extract("14. Plan de entrega"), "Plan de entrega por entregables")

    add_section_heading(doc, "Anexo E. Complemento académico y trazabilidad con el curso", page_break=True)
    render_lines(doc, ACADEMIC_PATH.read_text(encoding="utf-8").splitlines()[1:],
                 "Complemento académico")

    # Listas diferidas
    fill_list(figures_placeholder, figure_captions)
    fill_list(tables_placeholder, table_captions)
    figures_placeholder._element.getparent().remove(figures_placeholder._element)
    tables_placeholder._element.getparent().remove(tables_placeholder._element)

    doc.core_properties.title = "SIGPT — Documento de Arquitectura de Software"
    doc.core_properties.subject = "Documento de Arquitectura de Software"
    doc.core_properties.author = "Equipo SIGPT G4"
    doc.core_properties.comments = (
        "v1.3: documentación contrastada, 23 figuras y complemento académico. "
        "Informes de pruebas previos; sin nueva ejecución ni cambios funcionales.")
    doc.core_properties.version = VERSION
    doc.core_properties.modified = datetime(2026, 12, 13, 12, 0, 0)

    doc.save(OUT_PATH)
    print(f"Generado: {OUT_PATH}")
    print(f"Tablas numeradas: {table_counter}")
    print(f"Figuras registradas: {len(figure_captions)}")


if __name__ == "__main__":
    build()
