# Fase 0 — Inventario y mapeo documental

> Documento de trabajo para construir el DAS de SIGPT en Word.
> No forma parte de la entrega final.
> **Registro histórico de planificación.** La revisión v1.3 (13/12/2026) se describe en `README.md` de esta carpeta y en `../Complemento-Academico.md`: 23 imágenes (15 fuentes Mermaid + 8 heredadas), Anexo E y 148 casos conservados. Las cifras/tareas siguientes corresponden a la fase inicial, no al inventario final vigente.

## 1. Fuentes

| Fuente | Ubicación | Extensión | Uso |
|---|---|---:|---|
| Documento de arquitectura de referencia | `3er_SGPE-Documento de  Arquitectura (1).pdf` | 109 páginas · ~18 400 palabras | Molde de estructura RUP 4+1, tono y nivel de detalle |
| Documento base de SIGPT | `SIGPT/docs/Documento-de-Arquitectura.md` | ~1 570 líneas · ~11 800 palabras · 381 líneas de tabla | Contenido reutilizable |
| Diagramas de SIGPT | `SIGPT/docs/diagramas/*.png` | 20 imágenes | Figuras del documento |
| Fuentes editables de diagramas | `SIGPT/docs/diagramas/*.mmd` | 12 archivos | Regeneración si hace falta |
| Esquema y semilla | `SIGPT/src/main/resources/db/schema.sql`, `seed.sql` | — | Diccionario de datos y anexo SQL opcional |
| Pruebas | `SIGPT/src/test/java`, `target/surefire-reports` | 148 pruebas | Sección de calidad y trazabilidad |

## 2. Estructura del PDF de referencia

| Sección del PDF | Páginas aprox. | Qué aporta |
|---|---:|---|
| 1. Introducción | 6–9 | Propósito, alcance, glosario, referencias, vista global |
| 2. Representación arquitectónica | 9 | Arquitectura de 3 capas y modelo 4+1 |
| 3. Metas y restricciones | 9–10 | Objetivos y limitaciones |
| 4. Vista de casos de uso | 10–61 | Negocio, procesos, dominio, actores, casos de uso, UI, restricciones y QoS |
| 5. Vista lógica | 62–100 | Estilo, capas, interfaces, secuencias, subsistemas y clases de diseño |
| 6. Vista de despliegue | 101–102 | Servidor de BD, red y computadoras |
| 7. Vista de implementación | 103–107 | Componentes y actividad de implementación |
| 8. Vista de datos | 108–109 | Modelo relacional y tipo de BD |

## 3. Estructura propuesta para el Word de SIGPT

| Capítulo propuesto | Fuente principal en SIGPT | Acción |
|---|---|---|
| Control de versiones | Nuevo | Crear tabla breve de revisiones |
| Tabla de contenido | Generada por Word | Insertar TOC automático |
| 1. Introducción | MD §0, §2.1 | Adaptar y resumir |
| 1.1 Propósito | MD §0 | Redactar a partir del alcance |
| 1.2 Alcance | MD §2.1 | Reutilizar |
| 1.3 Definiciones, siglas y abreviaturas | MD §0, glosario del proyecto | Reutilizar y ampliar |
| 1.4 Referencias | MD §0 | Reutilizar |
| 1.5 Vista global | MD §2, §3 | Resumir |
| 2. Representación arquitectónica | MD §3.1, §3.2 | Reutilizar |
| 3. Metas y restricciones | MD §2.4, §2.5, §12 | Reutilizar y ordenar |
| 3.1 Metas | MD §2.4 | Reutilizar |
| 3.2 Restricciones | MD §2.5 | Reutilizar |
| 3.3 Decisiones arquitectónicas D1–D10 | MD §1 | Reutilizar |
| 3.4 Exclusiones deliberadas | MD §11 | Reutilizar y resumir |
| 4. Vista de casos de uso | MD §2, §8; PDF §4 | Reutilizar y completar |
| 4.1 Descripción del negocio | MD §2.1, §3.2 | Adaptar |
| 4.2 Procesos de negocio | MD §3.2; diagramas CUN | Redactar PN1, PN2 y PN3 en formato breve |
| 4.3 Modelo de dominio | MD §3.3, §5 | Resumir |
| 4.4 Actores | MD §2.2 | Reutilizar |
| 4.5 Casos de uso por paquetes | MD §3.2 | Reutilizar |
| 4.6 Casos de uso relevantes | MD §2.3, §3.2 | Resumir; no copiar las 25 páginas del PDF |
| 4.7 Interfaz de usuario | MD §8 | Reutilizar; sin capturas salvo pedido expreso |
| 4.8 Restricciones | MD §2.5 | Reutilizar |
| 4.9 QoS | MD §2.4 | Reutilizar y expresar como usabilidad, eficiencia, seguridad, confiabilidad y mantenimiento |
| 5. Vista lógica | MD §3 | Reutilizar |
| 5.1 Estilo arquitectónico | MD §3.1 | Reutilizar |
| 5.2 Arquitectura lógica | MD §3.1, §3.2 | Reutilizar |
| 5.3 Interfaces entre capas | MD §3.1 | Reutilizar |
| 5.4 Clases de diseño | MD §3.5 | Reutilizar; apoyarse en las 4 imágenes de clases |
| 5.5 Subsistemas | MD §3.2, §3.5 | Reutilizar |
| 6. Vista de procesos | MD §4 | Reutilizar |
| 6.1 Estados del pedido | MD §4.1; `06-estados-pedido.png` | Reutilizar |
| 6.2 Secuencias | MD §4.2–§4.4; `07`–`09` | Reutilizar |
| 6.3 Reglas de negocio | MD §4.5 | Reutilizar |
| 7. Vista de datos | MD §5 | Reutilizar |
| 7.1 Modelo relacional | MD §5.1; `10-erd.png` | Reutilizar |
| 7.2 Diccionario de datos | MD §5, `schema.sql` | Resumir tablas principales |
| 7.3 Scripts DDL | MD §5.2 | Solo resumen; DDL completo opcional en anexo |
| 7.4 Índices y rendimiento | MD §5.3 | Reutilizar |
| 7.5 Acceso a datos | MD §5.4 | Reutilizar |
| 8. Vista de implementación | MD §6, §9 | Reutilizar |
| 8.1 Stack tecnológico | MD §6.1 | Reutilizar |
| 8.2 Componentes | MD §6.3; `11-componentes.png` | Reutilizar |
| 8.3 Patrones y SOLID | MD §6.3, §6.4 | Reutilizar |
| 8.4 Estructura del código | MD §3.3 | Reutilizar |
| 8.5 Construcción e integración continua | MD §9.2 | Reutilizar |
| 9. Vista de despliegue | MD §7; `12-despliegue.png` | Reutilizar |
| 9.1 Nodos y red | MD §7.1, §7.2 | Reutilizar |
| 9.2 Seguridad | MD §7.3 | Reutilizar |
| 10. Calidad y pruebas | MD §9.3 | Reutilizar y actualizar a 148 pruebas |
| 11. Trazabilidad | MD §10 | Reutilizar |
| 12. Anexos | MD §13, §14; SQL opcional | Reutilizar y recortar |
| Anexo A. Catálogo de diagramas | MD §13 | Crear |
| Anexo B. DDL seleccionado | `schema.sql` | Opcional, solo tablas clave |
| Anexo C. Solicitudes de cambio y pendientes | MD §12 | Reutilizar y resumir |
| Anexo D. Plan de entrega por entregables | MD §14 | Opcional; recortar lo administrativo |

## 4. Inventario de diagramas

| Imagen | Sección propuesta |
|---|---|
| `contexto-del-sistema.png` | 1.5 / 4.1 |
| `casos-de-uso-del-sistema.png` | 4.5 |
| `cun-01-roles-atencion-cliente.png` | 4.2 |
| `cun-02-actividad-atencion-cliente.png` | 4.2 |
| `cun-03-roles-materias-primas.png` | 4.2 |
| `cun-04-actividad-materias-primas.png` | 4.2 |
| `cun-05-roles-tareas-operarios.png` | 4.2 |
| `cun-06-actividad-tareas-operarios.png` | 4.2 |
| `01-paquetes.png` | 5.2 |
| `02-clases-seguridad.png` | 5.4 |
| `03-clases-pedidos.png` | 5.4 |
| `04-clases-abastecimiento.png` | 5.4 |
| `05-clases-planta.png` | 5.4 |
| `06-estados-pedido.png` | 6.1 |
| `07-secuencia-registrar-pedido.png` | 6.2 |
| `08-secuencia-asignar-operarios.png` | 6.2 |
| `09-secuencia-registrar-avance.png` | 6.2 |
| `10-erd.png` | 7.1 |
| `11-componentes.png` | 8.2 |
| `12-despliegue.png` | 9.1 |

## 5. Vacíos detectados

| Vacío | Impacto | Decisión |
|---|---|---|
| Casos de uso formales con precondiciones, postcondiciones y flujos alternos | Medio | Resumir los casos principales; no replicar las 25 páginas del PDF |
| Descripción narrativa de los procesos de negocio PN1, PN2 y PN3 | Medio | Redactar tres secciones breves apoyadas en los diagramas CUN |
| Sección QoS explícita | Bajo | Derivarla de los RNF/RC ya documentados |
| Capturas reales de las pantallas | Bajo | Omitir por ahora; el MD ya describe pantallas y heurísticas |
| DDL completo dentro del documento | Bajo | Dejarlo como anexo opcional con tablas clave |
| Portada | Fuera de alcance | La agrega el usuario |

## 6. Decisiones para la fase 1

1. Mantener la estructura de 12 capítulos propuesta.
2. Reutilizar el Markdown como fuente principal y el PDF solo como molde.
3. Incluir la vista de procesos como capítulo propio, aunque el PDF la diluye en la vista lógica.
4. No incluir portada.
5. Incluir SQL solo en un anexo opcional.
6. Generar el Word sin capturas de pantalla salvo solicitud posterior.

## 7. Resultado esperado de la fase 1

- Índice definitivo con numeración y subsecciones.
- Tabla de correspondencia capítulo → fuente → acción.
- Lista cerrada de figuras y tablas.
- Criterios de estilo: fuente, tamaños, márgenes, encabezados y pies.
