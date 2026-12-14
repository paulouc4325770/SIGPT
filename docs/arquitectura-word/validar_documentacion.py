"""Validación documental de solo lectura; no arranca SIGPT ni ejecuta Maven."""

from __future__ import annotations

import posixpath
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree as ET


BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def main() -> int:
    errors: list[str] = []
    checks: list[str] = []
    syllabus = sorted((ROOT.parent / "Diseno de software").iterdir())
    formats = Counter(path.suffix.lower() for path in syllabus if path.is_file())
    if formats != {".pptx": 17, ".docx": 5, ".pdf": 2}:
        errors.append(f"Cambió el inventario del temario: {dict(formats)}")
    checks.append(f"Temario: {sum(formats.values())} documentos; formatos: {dict(formats)}")

    totals = dict(tests=0, failures=0, errors=0, skipped=0)
    reports = sorted((ROOT / "target/surefire-reports").glob("TEST-*.xml"))
    for report in reports:
        suite = ET.parse(report).getroot()
        for key in totals:
            totals[key] += int(suite.attrib.get(key, "0"))
    if len(reports) != 19 or totals != dict(tests=148, failures=0, errors=0, skipped=0):
        errors.append(f"Resultados diferentes del corte v1.3: {len(reports)} suites, {totals}")
    checks.append(f"Informes previos: {len(reports)} suites; {totals}")

    sources = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
    test_files = {path.stem: path.read_text(encoding="utf-8")
                  for path in (ROOT / "src/test/java").rglob("*.java")}
    references = 0
    for path in sources:
        text = path.read_text(encoding="utf-8")
        for cls, method in re.findall(r"`(\w+Test)\.(\w+)`", text):
            references += 1
            if not re.search(r"\b" + re.escape(method) + r"\s*\(", test_files.get(cls, "")):
                errors.append(f"Prueba inexistente: {path.name}: {cls}.{method}")
        for _, link in re.findall(r"!?\[([^\]]*)\]\(([^)]+)\)", text):
            if not link.startswith(("http:", "https:", "#")):
                target = path.parent / unquote(link.split("#", 1)[0])
                if not target.exists():
                    errors.append(f"Enlace local roto: {path.name}: {link}")
    checks.append(f"Referencias explícitas a métodos de prueba: {references}")

    diagrams = ROOT / "docs/diagramas"
    editable = sorted(diagrams.glob("*.mmd"))
    pngs = sorted(diagrams.glob("*.png"))
    if len(editable) != 15 or len(pngs) != 23:
        errors.append(f"Inventario de diagramas inesperado: {len(editable)} Mermaid, {len(pngs)} PNG")
    for source in editable:
        image = source.with_suffix(".png")
        if not image.is_file() or image.stat().st_mtime < source.stat().st_mtime:
            errors.append(f"Imagen pendiente/desactualizada: {image.name}")
    checks.append(f"Diagramas: {len(editable)} Mermaid y {len(pngs)} PNG")

    docx = BASE / "SIGPT-DAS-base.docx"
    with zipfile.ZipFile(docx) as archive:
        if archive.testzip() is not None:
            errors.append("DOCX: error CRC en ZIP")
        names = set(archive.namelist())
        for name in names:
            if name.endswith((".xml", ".rels")):
                xml = ET.fromstring(archive.read(name))
                if name.endswith(".rels"):
                    # Las relaciones se resuelven respecto a la parte propietaria.
                    directory = name.rsplit("/_rels/", 1)[0] if "/_rels/" in name else ""
                    for relation in xml:
                        if relation.attrib.get("TargetMode") == "External":
                            continue
                        target = unquote(relation.attrib["Target"])
                        resolved = (posixpath.normpath(target.lstrip("/")) if target.startswith("/")
                                    else posixpath.normpath(posixpath.join(directory, target)))
                        if resolved not in names:
                            errors.append(f"DOCX: relación rota {name} -> {target}")
        document = ET.fromstring(archive.read("word/document.xml"))
        paragraphs = ["".join(t.text or "" for t in paragraph.findall(".//w:t", NS))
                      for paragraph in document.findall(".//w:p", NS)]
        text = "\n".join(paragraphs)
        for marker in ("[Imagen pendiente:", "[[LISTA_", "[Diagrama Mermaid incluido"):
            if marker in text:
                errors.append(f"DOCX: marcador no resuelto: {marker}")
        if any(paragraph.startswith("|") for paragraph in paragraphs):
            errors.append("DOCX: filas Markdown sin convertir a tabla")
        if "Anexo E. Complemento académico" not in text:
            errors.append("DOCX: falta Anexo E")
        if re.search(r"105\s+pruebas", text):
            errors.append("DOCX: cifra antigua de 105 pruebas")
        drawings = document.findall(".//w:drawing", NS)
        if len(drawings) != 23:
            errors.append(f"DOCX: se esperaban 23 figuras; hay {len(drawings)}")
        properties = ET.fromstring(archive.read("docProps/core.xml"))
        if not any(element.tag.endswith("}version") and element.text == "1.3"
                   for element in properties):
            errors.append("DOCX: versión de propiedades diferente de 1.3")
        checks.append(f"Word: ZIP/XML y relaciones comprobados; {len(drawings)} figuras; Anexo E presente")

    if not (BASE / "respaldos/SIGPT-DAS-base-antes-v1.3.docx").is_file():
        errors.append("Falta el respaldo del Word recibido")
    for check in checks:
        print("OK:", check)
    for error in errors:
        print("ERROR:", error)
    print("Resultado:", "CORREGIR" if errors else "VALIDACIÓN DOCUMENTAL CORRECTA")
    print("Alcance: solo lectura; sin pruebas funcionales, BD, carga ni aceptación UX.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
