# Fase 1 — Índice definitivo y criterios de estilo

> Documento de trabajo para la construcción del DAS de SIGPT en Word.
> Base: `00-inventario-fase0.md`.
> Alcance: cerrar estructura, correspondencia de fuentes, figuras, tablas y formato.
> No incluye portada: la agrega el usuario al final.
> **Actualización v1.3, 13/12/2026:** se mantienen 12 capítulos y se añade un quinto anexo (E), con el complemento académico. Son 23 figuras, no 20. El generador incorpora imágenes reales y lee informes previos, sin ejecutar Maven. El índice siguiente conserva la base de la fase 1; prevalecen estas ampliaciones y `README.md` de la carpeta.

## 1. Decisiones cerradas

| # | Decisión |
|---|---|
| 1 | Se reutiliza `SIGPT/docs/Documento-de-Arquitectura.md` como fuente principal. |
| 2 | El PDF de Obregón se usa solo como molde de estructura, tono y nivel de detalle. |
| 3 | El documento tendrá 12 capítulos y 4 anexos. |
| 4 | La vista de procesos se separa como capítulo propio. |
| 5 | La vista de despliegue va después de la de implementación. |
| 6 | No se incluye portada. |
| 7 | El SQL completo no va en el cuerpo; solo un anexo opcional con tablas clave. |
| 8 | No se incluyen capturas de pantalla salvo pedido posterior. |
| 9 | La numeración de capítulos y figuras será manual y estable. |
| 10 | La tabla de contenido será un campo automático de Word. |

## 2. Índice definitivo

### Bloque inicial

- Título del documento.
- Datos del sistema, empresa, versión y equipo.
- Tabla de control de versiones.
- Tabla de contenido automática.
- Lista de figuras.
- Lista de tablas.

### 1. Introducción

1.1 Propósito
1.2 Alcance
1.3 Definiciones, siglas y abreviaturas
1.4 Referencias documentales
1.5 Vista global del documento

### 2. Representación arquitectónica

2.1 Estilo arquitectónico
2.2 Modelo de vistas 4+1
2.3 Arquitectura de tres niveles y capas
2.4 Principios de organización modular

### 3. Metas, restricciones y decisiones

3.1 Metas arquitectónicas
3.2 Restricciones técnicas y organizativas
3.3 Decisiones D1–D10
3.4 Requisitos de desarrollo RDS1–RDS6
3.5 Exclusiones deliberadas

### 4. Vista de casos de uso y escenarios

4.1 Descripción del negocio
4.2 Procesos de negocio PN1, PN2 y PN3
4.3 Modelo de dominio
4.4 Actores y perfiles
4.5 Casos de uso del sistema
4.6 Matriz de accesos por perfil
4.7 Casos de uso relevantes para la arquitectura
4.8 Reglas de dominio RD1–RD8
4.9 Interfaz de usuario
4.10 Restricciones de la vista de casos de uso
4.11 Requisitos de calidad y QoS

### 5. Vista lógica

5.1 Estructura de niveles, capas y paquetes
5.2 Módulos de negocio
5.3 Reglas de dependencia entre capas
5.4 Interfaces entre capas
5.5 Diagrama de paquetes
5.6 Diagrama de clases por módulo
5.7 Decisiones de modelado

### 6. Vista de procesos

6.1 Máquina de estados del pedido
6.2 Secuencia: registrar pedido
6.3 Secuencia: asignar operarios y maquinaria
6.4 Secuencia: registrar avance y control de calidad
6.5 Reglas de negocio y su ubicación en el código

### 7. Vista de datos

7.1 Modelo entidad-relación
7.2 Diccionario de tablas principales
7.3 Script DDL resumido
7.4 Índices y rendimiento
7.5 Acceso a datos con JDBC
7.6 Catálogos y parámetros del sistema

### 8. Vista de implementación

8.1 Stack tecnológico
8.2 Estructura del código fuente
8.3 Diagrama de componentes
8.4 Patrones de diseño
8.5 Principios SOLID
8.6 Correspondencia con el laboratorio del curso
8.7 Construcción e integración continua

### 9. Vista de despliegue

9.1 Nodos físicos y topología
9.2 Módulos de red
9.3 Seguridad del despliegue
9.4 Operación, respaldo y recuperación

### 10. Calidad y pruebas

10.1 Estrategia de pruebas
10.2 Pruebas unitarias y de integración
10.3 Pruebas de carga
10.4 Integración continua
10.5 Resultados actuales: 148 pruebas

### 11. Trazabilidad

11.1 Regla → clase → tabla → pantalla → prueba
11.2 Matriz negocio → sistema → módulo
11.3 Cobertura de requisitos
11.4 Decisiones y cambios relevantes

### 12. Anexos

Anexo A. Catálogo de diagramas
Anexo B. DDL seleccionado (opcional)
Anexo C. Solicitudes de cambio y pendientes
Anexo D. Plan de entrega por entregables (opcional)
Anexo E. Complemento académico y trazabilidad con el curso (24 documentos, CU, HU, UX y análisis de diseño)

## 3. Correspondencia capítulo → fuente → acción

| Capítulo | Fuente principal | Acción |
|---|---|---|
| Bloque inicial | MD encabezado, §0 | Reutilizar datos y crear control de versiones |
| 1. Introducción | MD §0, §2.1 | Adaptar y resumir |
| 2. Representación arquitectónica | MD §3.1, §3.2 | Reutilizar y ordenar |
| 3. Metas, restricciones y decisiones | MD §1, §2.4, §2.5, §11 | Reutilizar |
| 4. Vista de casos de uso | MD §2, §8; PDF §4 | Reutilizar y completar |
| 5. Vista lógica | MD §3 | Reutilizar |
| 6. Vista de procesos | MD §4 | Reutilizar |
| 7. Vista de datos | MD §5 | Reutilizar y resumir |
| 8. Vista de implementación | MD §6, §9 | Reutilizar |
| 9. Vista de despliegue | MD §7 | Reutilizar |
| 10. Calidad y pruebas | MD §9.3 | Reutilizar y actualizar |
| 11. Trazabilidad | MD §10 | Reutilizar |
| 12. Anexos | MD §12, §13, §14; `schema.sql` | Reutilizar y recortar |
| Anexo B | `schema.sql` | Crear solo si se aprueba |

## 4. Figuras definitivas

| N.º | Archivo | Título propuesto | Capítulo |
|---:|---|---|---|
| 1 | `contexto-del-sistema.png` | Contexto del sistema SIGPT | 1 |
| 2 | `casos-de-uso-del-sistema.png` | Casos de uso del sistema | 4 |
| 3 | `cun-01-roles-atencion-cliente.png` | Roles del proceso de atención al cliente | 4 |
| 4 | `cun-02-actividad-atencion-cliente.png` | Actividad del proceso de atención al cliente | 4 |
| 5 | `cun-03-roles-materias-primas.png` | Roles del proceso de materias primas | 4 |
| 6 | `cun-04-actividad-materias-primas.png` | Actividad del proceso de materias primas | 4 |
| 7 | `cun-05-roles-tareas-operarios.png` | Roles del proceso de tareas de operarios | 4 |
| 8 | `cun-06-actividad-tareas-operarios.png` | Actividad del proceso de tareas de operarios | 4 |
| 9 | `01-paquetes.png` | Diagrama de paquetes | 5 |
| 10 | `02-clases-seguridad.png` | Clases del módulo de seguridad | 5 |
| 11 | `03-clases-pedidos.png` | Clases del módulo de pedidos | 5 |
| 12 | `04-clases-abastecimiento.png` | Clases del módulo de abastecimiento | 5 |
| 13 | `05-clases-planta.png` | Clases del módulo de planta | 5 |
| 14 | `06-estados-pedido.png` | Máquina de estados del pedido | 6 |
| 15 | `07-secuencia-registrar-pedido.png` | Secuencia de registro de pedido | 6 |
| 16 | `08-secuencia-asignar-operarios.png` | Secuencia de asignación de operarios | 6 |
| 17 | `09-secuencia-registrar-avance.png` | Secuencia de registro de avance | 6 |
| 18 | `10-erd.png` | Modelo entidad-relación | 7 |
| 19 | `11-componentes.png` | Diagrama de componentes | 8 |
| 20 | `12-despliegue.png` | Diagrama de despliegue | 9 |

## 5. Tablas definitivas

| N.º | Tabla | Capítulo |
|---:|---|---|
| 1 | Control de versiones | Inicial |
| 2 | Fuentes documentales | 1 |
| 3 | Definiciones y siglas | 1 |
| 4 | Decisiones D1–D10 | 3 |
| 5 | Requisitos de desarrollo RDS1–RDS6 | 3 |
| 6 | Casos de uso del sistema | 4 |
| 7 | Actores y perfiles | 4 |
| 8 | Matriz de accesos por perfil | 4 |
| 9 | Reglas de dominio RD1–RD8 | 4 |
| 10 | Requisitos de calidad RNF/RC | 4 |
| 11 | Módulos de negocio | 5 |
| 12 | Reglas de dependencia entre capas | 5 |
| 13 | Reglas de negocio y ubicación | 6 |
| 14 | Diccionario de tablas principales | 7 |
| 15 | Índices y rendimiento | 7 |
| 16 | Stack tecnológico | 8 |
| 17 | Patrones de diseño | 8 |
| 18 | Pruebas por suite | 10 |
| 19 | Trazabilidad regla → clase → tabla → pantalla → prueba | 11 |
| 20 | Matriz negocio → sistema → módulo | 11 |
| 21 | Solicitudes de cambio | Anexo C |
| 22 | Plan de entregables | Anexo D, opcional |

## 6. Criterios de estilo y maquetación

### Página

- Tamaño: **A4**.
- Márgenes: **2.5 cm** en los cuatro lados.
- Orientación: vertical.
- Sin portada; el documento inicia con el bloque de título.

### Tipografía

- Texto normal: **Arial 11**, interlineado **1.15**.
- Títulos de capítulo: **Arial 16, negrita**.
- Títulos de sección: **Arial 13, negrita**.
- Títulos de subsección: **Arial 11, negrita**.
- Pie de figura y tabla: **Arial 9**, cursiva.
- Código: **Courier New 9**.

### Numeración

- Capítulos: `1.`, `2.`, etc.
- Secciones: `1.1`, `1.2`, etc.
- Figuras: `Figura 1. Título`.
- Tablas: `Tabla 1. Título`.
- Numeración de páginas en el pie: `Página X de Y`.

### Encabezado y pie

- Encabezado izquierdo: `SIGPT — Documento de Arquitectura de Software`.
- Encabezado derecho: versión del documento.
- Pie: numeración centrada.
- Sin encabezado en la primera página del bloque inicial.

### Figuras y tablas

- Figuras centradas, con ancho máximo de 15 cm.
- Título de figura debajo de la imagen.
- Título de tabla encima de la tabla.
- Toda figura y tabla debe estar referenciada en el texto.
- No repetir la misma imagen en dos capítulos.

### Tablas

- Estilo base: `Table Grid`.
- Encabezado con fondo gris claro y texto en negrita.
- Texto de tabla: Arial 9 o 10.
- Evitar tablas de más de 8 columnas; si es necesario, usar orientación horizontal o dividirla.

## 7. Reglas de conversión Markdown → Word

| Elemento Markdown | Conversión |
|---|---|
| `#`, `##`, `###` | Títulos Word con numeración manual |
| Tablas `| ... |` | Tabla Word con encabezado |
| Bloques ```mermaid``` | No se insertan como código; se reemplazan por el PNG correspondiente |
| Bloques de código Java/SQL | Texto Courier New, solo si aporta |
| Citas `>` | Párrafo destacado o nota al pie |
| Negritas y cursivas | Se conservan |
| Enlaces | Se conservan como texto o hipervínculo |

## 8. Criterios de aceptación de la fase 1

- Índice cerrado sin capítulos duplicados.
- Cada capítulo tiene fuente y acción asignadas.
- Las 20 figuras están ubicadas y numeradas.
- Las tablas principales están inventariadas.
- Formato de página, fuente, títulos, figuras y tablas definido.
- Sin portada.
- Sin capturas de pantalla.
- SQL solo como anexo opcional.

## 9. Entrada para la fase 2

La fase 2 tomará este índice y producirá el contenido base en Word:

1. Bloque inicial.
2. Capítulos 1 a 11 con texto reutilizado del Markdown.
3. Anexos A y C.
4. Anexo B solo si se aprueba.
5. Figuras insertadas en sus capítulos.
6. Tablas convertidas y normalizadas.
