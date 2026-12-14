# SIGPT — Sistema Integral de Gestión de Producción Textil

[![CI SIGPT](https://github.com/paulouc4325770/SIGPT/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/paulouc4325770/SIGPT/actions/workflows/ci.yml)

**Textiles Andinos S.A.C.** · UNMSM – FISI · Grupo N.º 4

Sistema web para la gestión integral de pedidos textiles, el abastecimiento de
materias primas y el control de tareas de planta. Reemplaza los registros
manuales (cuadernos físicos y hojas de cálculo) por una única fuente de
información auditable.

---

## 1. Stack tecnológico

| Elemento | Tecnología | Requisito que lo origina |
|---|---|---|
| Lenguaje | Java 17 | RDS1 |
| Framework | Spring Boot **3.5.16** (MVC + inyección de dependencias) | RDS1 / RNF05 |
| Vistas | Thymeleaf + Bootstrap 5.3.3 (incluido localmente, sin CDN) | D5 |
| Base de datos | MySQL 8.0 (InnoDB, utf8mb4) | RDS1 / RNF06 |
| Acceso a datos | JDBC puro con SQL parametrizado, sin ORM | D7 |
| Construcción | Maven 3.9+ | RDS1 |
| Pruebas | JUnit 5 + Mockito + AssertJ | RDS6 |
| Integración continua | GitHub Actions | RDS3 |
| Versionado | Git + Pull Requests | RDS3 / RDS4 |

> `pom.xml` fija **Spring Boot 3.5.16** y Java 17. CHG-01 figura **anulado**. Esta documentación no verifica que sea la última versión publicada ni que sus dependencias estén libres de vulnerabilidades; revisar soporte oficial y análisis SCA antes de producción.

---

## 2. Estructura del proyecto

Monolito modular en **3 niveles y 5 módulos** (D4 del documento de arquitectura):

```
src/main/java/com/textilesandinos/sigpt/
├── presentacion/        02 FrontEnd — controladores MVC y vistas
│   ├── seguridad/       login, inicio, errores
│   ├── pedidos/         pedido, cliente, cotizaciones
│   ├── abastecimiento/  proveedores, insumos, RFQ, orden de compra, kardex
│   ├── planta/          asignación, avance, calidad, incidencias
│   ├── reportes/        los 4 reportes gerenciales
│   └── comun/           atributos globales de vista
├── negocio/             01 BackEnd — lógica de negocio (clases LN)
│   ├── seguridad/       SeguridadLN: autenticación, intentos, bloqueo
│   ├── pedidos/         PedidoLN, ClienteLN
│   ├── abastecimiento/  ProveedorLN, InsumoLN, KardexLN
│   ├── planta/          AsignacionLN, AvanceLN, CalidadLN
│   ├── reportes/        ReporteGerencial + factorías
│   └── comun/           ParametrosNegocio (Singleton de reglas)
├── datos/               01 BackEnd — acceso a datos (DAO + JDBC)
│   ├── comun/           DaoBase, ParametroDAO, AuditoriaHelper
│   ├── seguridad/       UsuarioDAO, PerfilDAO, OpcionDAO, RegistroAuditoriaDAO
│   └── …
├── entidades/           03 Transversal — clases del dominio
│   ├── seguridad/  pedidos/  abastecimiento/  planta/  reportes/  comun/
├── utiles/              03 Transversal — hash, log, correo, exportación
└── utilesweb/           03 Transversal — sesión, permisos, errores, binders
```

**Dependencias principales (con límites documentados):**

```
presentacion → negocio → datos (solo interfaces)
entidades → Java y tipos del dominio
utiles → Java, bibliotecas y entidades
utilesweb → entidades y servicios web/negocio, sin DAO
```

La capa `presentacion` delega en negocio y **no** accede directamente a datos. Esto evita el salto directo a SQL, pero no demuestra por sí solo que todas las reglas estén completas.

La separación entre módulos no es estricta: planta y reportes usan interfaces DAO de otros módulos. Las LN también usan `datos.comun.AuditoriaHelper` concreto. Las transacciones son locales de DAO; no hay atomicidad global acreditada para operaciones con varios DAO y auditoría. Véase DAS §3.2 y §5.4.

---

## 3. Requisitos para ejecutarlo

| Requisito | Versión |
|---|---|
| JDK | 17 o superior |
| Maven | 3.9 o superior |
| MySQL Server | 8.0 |

### 3.1 Crear la base de datos

```sql
CREATE DATABASE sigpt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'sigpt_app'@'localhost' IDENTIFIED BY '<su-clave>';
GRANT ALL PRIVILEGES ON sigpt.* TO 'sigpt_app'@'localhost';
FLUSH PRIVILEGES;
```

### 3.2 Aplicar el esquema y los datos de prueba

```bash
mysql -u root -p sigpt < src/main/resources/db/schema.sql
mysql -u root -p sigpt < src/main/resources/db/seed.sql
```

**Advertencia:** `schema.sql` borra y vuelve a crear tablas. Solo usar en una BD vacía/de prueba o tras respaldo aprobado; no aplicar sobre datos reales para actualizar documentación.

### 3.3 Configurar la conexión local

Copiar y editar `application-local.properties` (ya está en `.gitignore`):

```properties
spring.datasource.url=jdbc:mysql://localhost:3306/sigpt?useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=America/Lima&characterEncoding=UTF-8
spring.datasource.username=sigpt_app
spring.datasource.password=<su-clave>
```

Alternativa: variables de entorno `SIGPT_DB_HOST`, `SIGPT_DB_PORT`,
`SIGPT_DB_NAME`, `SIGPT_DB_USER`, `SIGPT_DB_PASSWORD`.

> El archivo local se carga con `spring.config.import=optional:file:./application-local.properties`.
> **Nunca** se versiona el secreto (RDS5 / OWASP A02).

### 3.4 Compilar y ejecutar

```bash
mvn clean verify          # compila y corre todas las pruebas
mvn spring-boot:run       # levanta la app en http://localhost:8080
```

O bien:

```bash
java -jar target/sigpt-1.0.0.jar
```

---

## 4. Usuarios de prueba

Todos usan la contraseña `Sigpt2026*`.

| Usuario | Perfil | Accesos principales |
|---|---|---|
| `jperez` | Jefe de Producción | Pedidos, clientes, cotizaciones, reportes |
| `jlogistica` | Jefe de Logística | Proveedores, insumos, RFQ, órdenes de compra, kardex |
| `supervisor` | Supervisor de Tareas | Asignación, avance, calidad, incidencias, parte diario |
| `operario` | Operario | Registrar avance |
| `almacen` | Encargado de Almacén | Insumos, kardex |
| `cliente` | Cliente | Consultar estado de pedido |
| `proveedor` | Proveedor | RFQ, órdenes de compra |
| `gerencia` | Gerencia General | Reportes (solo lectura) |

> El menú de cada perfil se arma **desde la base de datos** (`opcion` +
> `perfil_opcion`), no está cocido en el código. El filtro de permisos valida
> el acceso en **cada petición**: ocultar la opción del menú no basta.

---

## 5. Reglas de negocio dónde viven

| Regla | Ubicación | Parámetro que la controla |
|---|---|---|
| RD1 · pedido mínimo 1 000 m | `PedidoLN.registrar` | `PEDIDO_MINIMO_METROS` |
| RD2 · adelanto mínimo 40 % | `CotizacionLN.registrarAdelanto` | `ADELANTO_MINIMO_PORCENTAJE` |
| RD3 · límite de horas por fecha (continuidad entre días pendiente) | `AsignacionLN.asignar` | `JORNADA_MAXIMA_HORAS` |
| RD4 · varianza de consumo > 15 % | `KardexLN.alertaVarianzaConsumo` | `VARIANZA_MAXIMA_CONSUMO_PORCENTAJE` |
| RD5 · MSDS obligatorio | `InsumoLN.registrar` | — |
| RD6 · trazabilidad del lote | Esquema y DAO; operación y reporte integral no acreditados | — |
| RD7 · varianza de color | `CalidadLN.inspeccionar` | `TOLERANCIA_COLOR_DEFAULT` |
| R-Varianza · desviación negativa mayor del 15 % | `AvanceLN.registrar` | `VARIANZA_MAXIMA_AVANCE_PORCENTAJE` |
| R-Stock · alerta de stock mínimo | `InsumoLN.alertasStockMinimo` | — |
| 3 intentos y bloqueo de 15 min | `SeguridadLN.autenticar` | `INTENTOS_MAXIMOS_LOGIN`, `MINUTOS_BLOQUEO_CUENTA` |

Los umbrales principales viven en `parametro` y se cargan al arrancar en el bean singleton `ParametrosNegocio`. Cambiarlos exige recarga o reinicio, no recompilación. Persisten constantes adicionales en código (sesión, turnos y pesos de adjudicación).

---

## 6. Seguridad implementada

- Contraseñas con **PBKDF2-HMAC-SHA256**, 210 000 iteraciones y salt aleatorio por
  usuario. La clave no es reversible y nunca se almacena en claro.
- Sesión HTTP con **cierre por inactividad de 15 minutos**.
- Menú y permisos **por perfil**, leídos de la base de datos.
- Filtro que valida el acceso en **cada petición**.
- **SQL siempre parametrizado**; nunca se concatena texto.
- **Auditoría** de toda operación crítica con código de usuario y marca de tiempo.
- Páginas de error propias sin detalle técnico al usuario.
- Secretos fuera del repositorio.

Estos controles no constituyen certificación OWASP. HTTPS/SMTP, CSRF, autorización por objeto/acción, rotación de sesión y evaluación de dependencias siguen sin acreditarse; el cliente externo se vincula por nombre. El estado y los riesgos se detallan en `docs/cierre-tecnico.md`.

---

## 7. Documentación

| Documento | Ubicación |
|---|---|
| Documento de arquitectura (vistas 4+1) | `docs/Documento-de-Arquitectura.md` |
| Decisiones de diseño D1–D10 | `docs/Decisiones-de-Diseno.md` |
| Cierre técnico (revisión OWASP, carga y despliegue) | `docs/cierre-tecnico.md` |
| Complemento académico: 24 fuentes, casos, HU, UX, patrones y límites | `docs/Complemento-Academico.md` |
| Documento Word consolidado v1.3 | `docs/arquitectura-word/SIGPT-DAS-base.docx` |
| Plan de pruebas de carga (JMeter) | `docs/pruebas-carga/plan-carga-sigpt.jmx` |
| Script de pruebas de carga (Python) | `scripts/prueba-carga.py` |
| **23 imágenes** (15 Mermaid + 8 heredadas) | `docs/diagramas/` |
| Fuente editable de los 15 diagramas propios; las 8 imágenes heredadas no tienen editable original local | `docs/diagramas/*.mmd` (Mermaid) |
| Esquema de base de datos | `src/main/resources/db/schema.sql` |
| Datos de prueba | `src/main/resources/db/seed.sql` |

### Regenerar los diagramas

```bash
npm install -g @mermaid-js/mermaid-cli
cd docs/diagramas
for f in *.mmd; do
  mmdc -i "$f" -o "${f%.mmd}.png" -p puppeteer.json -c mermaid-config.json -b white -s 2
done
```

---

## 8. Estado del proyecto

| Entregable | Contenido | Estado |
|---|---|---|
| E1 | Base de datos, esqueleto de código, módulo de seguridad, vistas, diagramas | **Completo** |
| E2 | Pedidos (EF-1001-3), clientes (EF-1001-4) y planta (EF-1001-6, EF-1001-7) | **Completo** |
| E3 | Abastecimiento (EF-1001-5), reportes (EF-1001-8) y cierre técnico | **Completo** |

### Pantallas de E2

| Pantalla | Ruta | Perfil |
|---|---|---|
| Bandeja de pedidos (con semáforo y exportación CSV/Excel) | `/pedidos/bandeja` | Jefe de Producción |
| Nuevo pedido con su ficha técnica | `/pedidos/nuevo` | Jefe de Producción |
| Ficha del pedido (cotizaciones, adelanto, orden de producción) | `/pedidos/bandeja/consultar/{id}` | Jefe de Producción |
| Cotizaciones y adelantos | `/pedidos/cotizaciones` | Jefe de Producción |
| Bandeja de clientes | `/pedidos/clientes` | Jefe de Producción |
| Asignación de operarios y maquinaria | `/planta/asignacion` | Supervisor |
| Terminal táctil de registro de avance | `/planta/avance` | Operario / Supervisor |
| Control de calidad, cierre de lote y parte diario | `/planta/calidad` | Supervisor |

### Pantallas de E3

| Pantalla | Ruta | Perfil |
|---|---|---|
| Padrón de proveedores | `/abastecimiento/proveedores` | Jefe de Logística |
| Catálogo de insumos (con MSDS y alerta de stock mínimo) | `/abastecimiento/insumos` | Jefe de Logística |
| Solicitudes de cotización a proveedores (RFQ) | `/abastecimiento/rfq` | Jefe de Logística |
| Órdenes de compra (con PDF y envío al proveedor) | `/abastecimiento/ordenes-compra` | Jefe de Logística |
| Kardex de insumos | `/abastecimiento/kardex` | Jefe de Logística / Almacén |
| Avance de pedidos | `/reportes/avance-pedidos` | Jefe de Producción / Gerencia |
| Productividad | `/reportes/productividad` | Jefe de Producción / Gerencia |
| Consumo de insumos y merma | `/reportes/consumo-merma` | Jefe de Producción / Gerencia |
| Eficiencia industrial | `/reportes/eficiencia` | Jefe de Producción / Gerencia |
| Historial de reportes | `/reportes/historial` | Jefe de Producción / Gerencia |

#### Filtros de los reportes

Cada reporte declara los filtros que aplica de verdad y la pantalla muestra solo
esos; al pulsar **Generar Reporte** la selección y las fechas se conservan, y los
enlaces de **PDF** y **Excel** heredan los mismos criterios.

| Reporte | Cliente | Operario | Máquina | Rango de fechas (sobre) |
|---|:--:|:--:|:--:|---|
| Avance de pedidos | ✓ | – | – | fecha de entrega comprometida |
| Productividad | – | ✓ | ✓ | fecha de la asignación |
| Consumo de insumos y merma | – | – | – | fecha del kardex y del avance de planta |
| Eficiencia industrial | – | – | – | fecha de inicio de la orden |

### Pruebas actuales

| Suite | Casos | Qué cubre |
|---|---|---|
| `PedidoLNTest` | 6 | **RD1** (metraje mínimo de 1,000 m), cliente inactivo, viabilidad, anulación por ciclo de vida, auditoría |
| `CotizacionLNTest` | 5 | Vigencia de 15 días, **RD2** (adelanto del 40 % habilita la producción), cotización vencida, pedido anulado |
| `AsignacionLNTest` | 4 | **RD3** (16 h consecutivas), máquina en mantenimiento, máquina ocupada en el turno |
| `AvanceLNTest` | 4 | **R-Varianza** (alerta de baja productividad), lote generado, incidencia |
| `CalidadLNTest` | 4 | **RD7** (tolerancia de la ficha técnica), **R-Merma** (la merma no avanza el pedido), cierre de lote |
| `FabricaEstadoPedidoTest` | 5 | **State**: transiciones válidas del ciclo de vida del pedido |
| `SeguridadLNTest` | 7 | Autenticación, intentos fallidos, bloqueo, usuario inactivo, no revelar cuentas |
| `SeguridadAdminLNTest` | 5 | Alta de usuarios y perfiles, opciones del menú, auditoría de cambios |
| `PruebasPlantillasTest` | 53 | Render de las 24 pantallas, sin contenido duplicado, filtro de permisos en cada petición |
| `HashHelperTest` | 6 | Hash PBKDF2, salt por usuario, rechazo de clave vacía |
| `MenuHelperTest` | 5 | Agrupación del menú, control de acceso por ruta y subruta |
| `SigptApplicationTests` | 2 | Arranque del contexto de Spring |
| `InsumoLNTest` | 5 | **RD5** (MSDS obligatoria en químicos y tintes), proveedor inactivo |
| `KardexLNTest` | 4 | Control de stock y **RD4** (varianza de consumo frente al teórico) |
| `ReporteLNTest` | 9 | **Template Method**, **Bridge** y **Strategy** de los reportes; filtros declarados por cada estrategia |
| `ReportesFiltrosTest` | 11 | Filtros de la pantalla de reportes: se aplican, se conservan y viajan a la exportación (PDF/Excel) |
| `PedidosBandejaTest` | 7 | Filtros de la bandeja de pedidos: se conservan, el semáforo sigue al filtro y la exportación hereda los criterios |
| `FiltrosReporteTest` | 5 | Rango de fechas inclusivo y cadena de consulta que comparten la pantalla y la exportación |
| `TitulosPantallaTest` | 1 | El título y el encabezado de cada pantalla salen de su opción de menú |
| **Total** | **148** | `mvn clean verify` |

**Corte documental 13/12/2026:** suma comprobada en los 19 informes Surefire conservados: 148 casos, 0 fallos, 0 errores y 0 omitidos. No se reejecutaron pruebas contra la BD en esta actualización. Los estados «Completo» identifican componentes entregados, no aceptación de todos los requisitos; ver límites RD3/RD6/RD8, atomicidad e infraestructura en el DAS. Hay 26 archivos de plantilla (incluidos layouts/error), cifra distinta del alcance de pantallas de la suite histórica.

La integración continua (`.github/workflows/ci.yml`) levanta un **MySQL 8.0**
en un contenedor, aplica `schema.sql` + `seed.sql` y ejecuta `mvn clean verify`
en cada push y cada pull request. El estado se ve en la insignia del inicio y en
la pestaña **Actions** del repositorio.

---

## 9. Licencia

Proyecto académico de coursework. Textiles Andinos S.A.C. y la compañía son
ficticios.
