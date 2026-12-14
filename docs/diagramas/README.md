# Diagramas del SIGPT

Catálogo v1.3 (13/12/2026). Las fuentes Mermaid se exportan a PNG y se incorporan al Word. Se conservan además ocho imágenes heredadas **sin fuente editable original local**. Inventario actual: **23 imágenes = 15 Mermaid + 8 heredadas**. Las tres últimas figuras son ampliaciones documentales, no nueva funcionalidad.

| # | Diagrama | Vista | Fuente | Imagen |
|---|----------|-------|--------|--------|
| 1 | Paquetes: 3 niveles y 5 modulos | Logica | [`01-paquetes.mmd`](01-paquetes.mmd) | `01-paquetes.png` |
| 2 | Clases del modulo seguridad | Logica | [`02-clases-seguridad.mmd`](02-clases-seguridad.mmd) | `02-clases-seguridad.png` |
| 3 | Clases del modulo pedidos | Logica | [`03-clases-pedidos.mmd`](03-clases-pedidos.mmd) | `03-clases-pedidos.png` |
| 4 | Clases del modulo abastecimiento | Logica | [`04-clases-abastecimiento.mmd`](04-clases-abastecimiento.mmd) | `04-clases-abastecimiento.png` |
| 5 | Clases del modulo planta | Logica | [`05-clases-planta.mmd`](05-clases-planta.mmd) | `05-clases-planta.png` |
| 6 | Estados del Pedido | Procesos | [`06-estados-pedido.mmd`](06-estados-pedido.mmd) | `06-estados-pedido.png` |
| 7 | Secuencia: registrar pedido | Procesos | [`07-secuencia-registrar-pedido.mmd`](07-secuencia-registrar-pedido.mmd) | `07-secuencia-registrar-pedido.png` |
| 8 | Secuencia: asignar operarios y maquinaria | Procesos | [`08-secuencia-asignar-operarios.mmd`](08-secuencia-asignar-operarios.mmd) | `08-secuencia-asignar-operarios.png` |
| 9 | Secuencia: registrar avance y calidad | Procesos | [`09-secuencia-registrar-avance.mmd`](09-secuencia-registrar-avance.mmd) | `09-secuencia-registrar-avance.png` |
| 10 | Modelo entidad-relación resumido (DDL completo: 35 tablas) | Lógica / Datos | [`10-erd.mmd`](10-erd.mmd) | `10-erd.png` |
| 11 | Componentes y dependencias | Implementación | [`11-componentes.mmd`](11-componentes.mmd) | `11-componentes.png` |
| 12 | Despliegue objetivo | Física | [`12-despliegue.mmd`](12-despliegue.mmd) | `12-despliegue.png` |
| 13 | Instantánea ficticia de objetos del pedido | Lógica / Anexo E | [`13-objetos-pedido.mmd`](13-objetos-pedido.mmd) | `13-objetos-pedido.png` |
| 14 | Actividad del sistema: pedido a calidad | Procesos / Anexo E | [`14-actividad-pedido-calidad.mmd`](14-actividad-pedido-calidad.mmd) | `14-actividad-pedido-calidad.png` |
| 15 | Patrones del subsistema de reportes | Diseño / Anexo E | [`15-patrones-reportes.mmd`](15-patrones-reportes.mmd) | `15-patrones-reportes.png` |

Los diagramas de clases/ERD resumen relaciones: no reemplazan las clases Java o `schema.sql`. `lote_insumo` representa relación del esquema sin acreditar carga integral operativa. No hay FK cotización → tipo_cambio; la conversión consulta el catálogo por fecha. La instantánea de objetos usa cajas `objeto : Clase` y valores ficticios: representación esquemática, no UML completo ni datos leídos de MySQL. El despliegue dibuja infraestructura objetivo, no instalación probada.

Las secuencias 7–9 usan los métodos actuales y explicitan conexiones/transacciones separadas; `Terminado` ya no tiene transición a `Anulado`. Los componentes reconocen DAO cruzados entre módulos. Los ocho PNG heredados permanecen sin alterar; no se fabrican fuentes «originales» de esos modelos.

## Diagramas heredados del Modelo de Negocio

Extraidos de `G4 - Modelo de Negocio - Textiles Andinos S.A.C.pdf` (figuras 1 a 6: roles y diagramas de actividad de los tres casos de uso del negocio).

| Figura | Descripcion | Imagen |
|---------|-------------|--------|
| Figura 1 | Roles del CUN 'Atencion al Cliente' | `cun-01-roles-atencion-cliente.png` |
| Figura 2 | Diagrama de actividades: Atencion al Cliente | `cun-02-actividad-atencion-cliente.png` |
| Figura 3 | Roles del CUN 'Gestion de Materias Primas' | `cun-03-roles-materias-primas.png` |
| Figura 4 | Diagrama de actividades: Gestion de Materias Primas | `cun-04-actividad-materias-primas.png` |
| Figura 5 | Roles del CUN 'Gestion de Tareas de Operarios' | `cun-05-roles-tareas-operarios.png` |
| Figura 6 | Diagrama de actividades: Gestion de Tareas de Operarios | `cun-06-actividad-tareas-operarios.png` |

También se conservan `contexto-del-sistema.png` y `casos-de-uso-del-sistema.png`, heredados del material del proyecto. La relación textual actual de actores, rutas y límites figura en el DAS y en `../Complemento-Academico.md`; el origen histórico de la imagen no acredita correspondencia exhaustiva con permisos por acción.

## Regeneración

Requiere Node.js, `@mermaid-js/mermaid-cli` y navegador compatible con Puppeteer. `puppeteer.json` es la configuración histórica de otra máquina; **no es portable**. `puppeteer-local.json` apunta a Edge en este equipo y debe ajustarse si cambia la instalación.

Ejemplo PowerShell desde la raíz de SIGPT, con `mmdc` disponible en PATH:

```powershell
Get-ChildItem docs/diagramas/*.mmd | ForEach-Object {
  mmdc -i $_.FullName -o ($_.FullName -replace '\.mmd$', '.png') -p docs/diagramas/puppeteer-local.json -c docs/diagramas/mermaid-config.json -b white -s 2
}
```

La numeración de imagen del Word es distinta: figuras 1–20 conservan el orden del DAS; las ampliaciones del Anexo E son figuras 21–23.
