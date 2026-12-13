# DAS Word — versión 1.3

Documento consolidado: **`SIGPT-DAS-base.docx`**. Se conserva el nombre para no romper referencias del proyecto. Fecha de revisión: 13/12/2026.

## Fuentes y alcance

- `../Documento-de-Arquitectura.md`: arquitectura, reglas, implementación y límites.
- `../Complemento-Academico.md`: Anexo E; correspondencia de los 24 documentos, siete casos, 18 HU, criterios, INVEST, tareas/DoD, UX y patrones.
- `../diagramas/`: 23 figuras (15 Mermaid + 8 imágenes heredadas sin editable original).
- `../../src/main/resources/db/schema.sql`: DDL seleccionado, reproducido sin ejecutar.
- `../../target/surefire-reports/TEST-*.xml`: resultados de ejecuciones previas, no cobertura porcentual ni pruebas nuevas.

El Word conserva doce capítulos y anexos A–E, sin capturas de pantalla ni una nueva portada institucional. Contiene imágenes reales, no los antiguos marcadores «Imagen pendiente». Los documentos `00-...` y `01-...` se conservan como antecedentes de planificación, no como entregables finales vigentes.

El generador guarda una copia de la versión recibida en `respaldos/SIGPT-DAS-base-antes-v1.3.docx` antes de sustituir el Word. Ese respaldo no se sobrescribe en regeneraciones sucesivas de v1.3. Se conserva porque el Word original puede incluir campos o ediciones manuales. El contenido nuevo debe editarse en las fuentes Markdown/generador; regenerar puede reemplazar cambios manuales posteriores del Word.

## Regeneración

Requiere Python 3, `python-docx` y `Pillow`. Instalar en un entorno de documentación aislado si aún no están disponibles; no cambiar dependencias Java de SIGPT. Regenerar antes las imágenes Mermaid (instrucciones en `../diagramas/README.md`).

Desde la raíz SIGPT:

```powershell
python -B docs/arquitectura-word/build_docx.py
python -B docs/arquitectura-word/validar_documentacion.py
```

El generador falla si falta una figura o no existen informes de prueba: no rellena cifras ficticias. No arranca SIGPT, no aplica esquema/semilla y no ejecuta Maven ni consultas contra la BD. La tabla de contenido y los campos PAGE/NUMPAGES deben actualizarse al abrir en Word (seleccionar todo y F9; confirmar actualización de toda la tabla). No se graban números de página supuestos.

## Límites y validación

La versión 1.3 documenta explícitamente brechas de seguridad, transacciones, continuidad de turnos, trazabilidad, SMTP, infraestructura y aceptación. Historias, prioridades y protocolo UX se etiquetan como reconstruidos/propuestos; no se inventan reuniones ni resultados con usuarios.

Se comprueban conteos Surefire, referencias locales, integridad ZIP/XML y relaciones de imágenes del DOCX. Estas comprobaciones no sustituyen la revisión visual de todas las páginas en Microsoft Word ni una nueva prueba funcional de SIGPT.
