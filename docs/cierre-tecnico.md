# SIGPT — Cierre técnico del entregable 3

**Textiles Andinos S.A.C. — Sistema Integral de Gestión de Producción Textil**
UNMSM · Facultad de Ingeniería de Sistemas e Informática · FISI

**Revisión documental:** v1.3, 13/12/2026. Los resultados de carga son los registrados previamente por el equipo. Los informes Surefire conservados suman **148 casos en 19 suites**, sin fallos, errores ni omisiones. No se reejecutó la aplicación, la carga ni las pruebas de integración durante esta actualización.

Este documento cierra el tercer entregable: **abastecimiento (EF‑1001‑5)**, **reportes
gerenciales (EF‑1001‑8)** y el **cierre técnico** (PDF de la orden de compra, envío al
proveedor, pruebas de carga y revisión de seguridad).

---

## 1. Qué se implementó en este entregable

| Subconjunto | Pantalla | Ruta | Reglas |
|---|---|---|---|
| Proveedores | Padrón de proveedores | `/abastecimiento/proveedores` | Código homologado único |
| Insumos | Catálogo de insumos | `/abastecimiento/insumos` | **RD5** (MSDS obligatoria en químicos y tintes), **R‑Stock** (alerta de stock mínimo) |
| RFQ | Solicitudes de cotización | `/abastecimiento/rfq` | Matriz costo‑beneficio‑tiempo para adjudicar |
| Orden de compra | Emisión y seguimiento | `/abastecimiento/ordenes-compra` | PDF generado y enviado al proveedor (adaptador) |
| Kardex | Movimientos de insumos | `/abastecimiento/kardex` | **RD4** (alerta por varianza > 15 %); movimiento/stock agrupados en una transacción DAO |
| Reportes | Avance, Productividad, Consumo y merma, Eficiencia | `/reportes/…` | 4 reportes, 3 formatos de salida |
| Cierre | Parte diario, cierre de lote | `/planta/calidad` | **RD7**, **R‑Merma** |

### 1.1 Patrones de diseño aplicados

| Patrón | Dónde | Para qué |
|---|---|---|
| **State** | `negocio/pedidos/estados/` | Ciclo de vida del pedido: `Registrado → Cotizado → En Producción → Terminado`, con `Anulado` |
| **Strategy** | `negocio/reportes/calculo/` | El cálculo de cada reporte (4 estrategias intercambiables) |
| **Template Method** | `negocio/reportes/ReporteBase` | El esqueleto de generar un reporte: calcular → escribir → registrar en el historial |
| **Bridge** | `negocio/reportes/formato/` | La salida (pantalla, PDF, Excel) es independiente del tipo de reporte |
| **Notificación por interfaz (Adapter parcial)** | `utiles/notificacion/` | El transporte local se sustituye por otra implementación de `NotificadorOrdenCompra`. No existe un Adaptee SMTP con interfaz incompatible, por lo que no se acredita un Adapter GoF completo |
| **DAO** | `datos/**` | Acceso a datos con JDBC parametrizado, sin ORM (decisión D7) |
| **Singleton administrado por Spring** | `negocio/comun/ParametrosNegocio` | Una instancia por contexto; parámetros cargados al arranque, sin actualización automática tras editar la BD |

---

## 2. Revisión de seguridad (OWASP Top 10 — 2021)

| # | Riesgo | Estado | Evidencia en el proyecto |
|---|---|---|---|
| A01 | Control de acceso roto | **Parcial** | Interceptor de sesión y rutas/subrutas. Falta acreditar permisos por acción/objeto: el proveedor comparte rutas RFQ/OC y no se observa restricción por método HTTP; cliente vinculado por nombre, no FK |
| A02 | Fallas criptográficas | **Parcial** | PBKDF2-HMAC-SHA256, salt y configuración externa. Desarrollo usa HTTP y JDBC `useSSL=false`; falta HTTPS/TLS y revisión de parámetros criptográficos. No se repite aquí una auditoría del JAR o historial Git |
| A03 | Inyección | **Control observado** | Valores JDBC enlazados con PreparedStatement y escape de texto Thymeleaf. Hay concatenación legítima de fragmentos SQL constantes; no equivale a concatenar entradas. Sin pentest exhaustivo |
| A04 | Diseño inseguro | **Parcial** | Reglas en LN, State y parámetros principales en BD. Hay constantes adicionales; cotización/calidad/auditoría no tienen una transacción compartida de servicio acreditada |
| A05 | Configuración incorrecta | **Parcial** | Errores propios y timeout configurado. Pendiente revisar cookies, cabeceras, carga de archivos, rutas públicas y configuración de producción |
| A06 | Componentes vulnerables | **No verificado** | Versiones declaradas en `pom.xml` (Spring Boot 3.5.16, OpenPDF 2.0.3). Sin informe SCA/CVE ni verificación oficial de soporte; una versión fijada no demuestra ausencia de vulnerabilidades |
| A07 | Identificación y autenticación | **Parcial** | Hash y bloqueo probados; timeout de 15 min observado. `LoginController` reutiliza la sesión sin rotación explícita y logout es GET; falta prueba temporal de expiración y revisión de fijación de sesión |
| A08 | Fallas de integridad | **Parcial** | CI y JAR generados desde fuentes. No acredita firma/procedencia de artefactos ni validación completa de dependencias. Tampoco se encontró protección CSRF propia en formularios/interceptor |
| A09 | Registro y supervisión | **Parcial** | `AuditoriaHelper` y llamadas LN con usuario/fecha. No existe suite `AuditoriaHelperTest` ni prueba de traza para cada operación; tampoco atomicidad global ni monitoreo operativo acreditado |
| A10 | SSRF | **Sin integración HTTP saliente observada** | El notificador escribe archivos locales. Reevaluar si se agrega SMTP, API o descarga remota |

**Interpretación:** checklist estático contra OWASP Top 10 **2021**, no certificación de cumplimiento ni auditoría contra una edición posterior. No se cambió código para corregir los riesgos; este documento los hace explícitos. Los permisos por URL no sustituyen autorización por registro y acción, y usar POST no protege por sí mismo contra CSRF.

### 2.1 Bug de seguridad encontrado por las pruebas de carga

La prueba de carga discovery que el contenedor **reescribe la URL** con `;jsessionid=…`
cuando el cliente no envía la cookie de sesión (navegador con cookies deshabilitadas,
*r crawler*). El interceptor comparaba esa ruta literal con la opción de menú y
respondía **403** de forma inexplicable.

**Corrección:** `InterceptorPermisos.rutaEfectiva()` elimina los parámetros de ruta
(`;…`) antes de comparar, de modo que la comprobación de permisos mira la ruta real.

---

## 3. Pruebas de carga (RNF01: respuesta menor a 2 segundos)

### 3.1 Herramientas

| Herramienta | Uso | Dónde |
|---|---|---|
| **JMeter 5.6** | Plan de pruebas oficial: 20 usuarios concurrentes, 5 iteraciones, 6 pantallas, aserciones de código 200 y de duración | `docs/pruebas-carga/plan-carga-sigpt.jmx` |
| **Script propio (Python)** | Alternativa sin instalar nada: mide p50, p95 y máximo por pantalla | `scripts/prueba-carga.py` |

```bash
# JMeter
jmeter -n -t docs/pruebas-carga/plan-carga-sigpt.jmx -l resultados/carga.jtl -e -o resultados/informe

# Script propio
python scripts/prueba-carga.py --usuarios 20 --iteraciones 5
```

### 3.2 Resultados medidos (20 usuarios concurrentes, 5 iteraciones)

| Pantalla | Peticiones | p50 (ms) | p95 (ms) | máx (ms) | Errores |
|---|---|---|---|---|---|
| `/inicio` | 100 | 15 | 72 | 144 | 0 |
| `/planta/avance` | 100 | 17 | 59 | 267 | 0 |
| `/planta/asignacion` | 100 | 18 | 130 | 597 | 0 |
| `/planta/calidad` | 100 | 14 | 60 | 250 | 0 |
| `/pedidos/bandeja` | 100 | 14 | 61 | 92 | 0 |
| `/reportes/avance-pedidos` | 100 | 20 | 61 | 206 | 0 |
| **Total** | **600** | — | **200** | **597** | **0** |

**Resultado histórico declarado por el equipo:** 600 peticiones en 4,6 s (131 peticiones/s), p95 general 200 ms, máximo 597 ms, frente al umbral de 2 000 ms. Los p95 de la tabla son por pantalla; el p95 global declarado no puede recalcularse a partir de percentiles individuales.

**Límite de evidencia:** no se adjuntan JTL/JSON crudos, fecha exacta de ejecución, hardware ni volumen completo de datos. Se conservan las cifras como reporte histórico, no como medición reproducida el 13/12/2026 ni garantía de rendimiento/disponibilidad en producción. Para repetir: usar una BD aislada de pruebas, guardar muestras y registrar entorno, versión del JAR, carga y criterios de éxito del contenido (no solo HTTP 200).

El plan se ejecuta contra el servidor local con la base de datos MySQL 8.0.46 y el
pool de conexiones de HikariCP configurado en 10 conexiones.

---

## 4. PDF de la orden de compra y envío al proveedor

1. El Jefe de Logística emite la orden: se genera el **PDF con OpenPDF**, se guarda en
   `data/ordenes-compra/` y se registra la ruta en `orden_compra.ruta_pdf`.
2. La **interfaz** `NotificadorOrdenCompra` desacopla la salida. `NotificadorArchivo` guarda PDF y mensaje de texto con extensión `.eml` en `data/envios/`; **no transmite correo ni garantiza un mensaje MIME válido entregado al proveedor**. SMTP requeriría otra implementación y validación de entrega.
3. Al **recibir** la mercaderia se registran los ingresos en el **kardex** y el stock
   de cada insumo queda actualizado en la misma transacción.

---

## 5. Instructivo de despliegue

```bash
# 1. Requisitos: Java 17, Maven 3.9+, MySQL 8.0
java -version && mvn -version && mysql --version

# 2. Base de datos
mysql -uroot -p -e "CREATE DATABASE sigpt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
mysql -uroot -p sigpt < src/main/resources/db/schema.sql
mysql -uroot -p sigpt < src/main/resources/db/seed.sql

# 3. Usuario de aplicacion (principio de minimo privilegio)
mysql -uroot -p -e "CREATE USER 'sigpt_app'@'localhost' IDENTIFIED BY '<clave>';
GRANT SELECT, INSERT, UPDATE, DELETE ON sigpt.* TO 'sigpt_app'@'localhost'; FLUSH PRIVILEGES;"

# 4. Secreto de conexion (FUERA del repositorio)
cat > application-local.properties <<'EOF'
spring.datasource.username=sigpt_app
spring.datasource.password=<clave>
EOF

# 5. Compilar y ejecutar
mvn clean verify
java -jar target/sigpt-1.0.0.jar
```

La aplicación queda en `http://localhost:8080`. Los datos de demostración se siembran
con `seed.sql`: 8 perfiles, 31 opciones de menú, 3 proveedores, 8 insumos, 3 pedidos,
cotizaciones, órdenes de producción, asignaciones y lotes.

**Antes de ponerlo en producción:** servir por HTTPS (el RNF de confidencialidad exige
que los datos no viajan en claro), cambiar la clave del usuario de base de datos y
configurar el envío real de correo.

---

## 6. Estado final del proyecto

| Entregable | Contenido | Estado |
|---|---|---|
| E1 | Base de datos, esqueleto, módulo de seguridad, vistas, diagramas | **Completo** |
| E2 | Pedidos (EF‑1001‑3), clientes (EF‑1001‑4) y planta (EF‑1001‑6, EF‑1001‑7) | **Completo** |
| E3 | Abastecimiento (EF‑1001‑5), reportes (EF‑1001‑8) y cierre técnico | **Completo** |

- **Pruebas automáticas:** 148 casos, 19 suites, sin fallos/errores/omisiones en los informes previos. No es cobertura porcentual ni prueba de todos los requisitos.
- **Diagramas base:** 20 imágenes (12 con Mermaid local + 8 heredadas sin editable original). Los nuevos diagramas documentales se inventarían en `diagramas/README.md`.
- **Reglas:** ver matriz DAS §10.1 con nombres de métodos y pruebas existentes; RD3, RD6 y RD8 presentan límites explícitos.
- **Cobertura funcional:** hay implementación asociada a los siete casos; no se acredita aceptación exhaustiva. CHG-05 excluye despacho/exportación física, no exportación de bandejas/reportes. Manuales formales, aceptación e infraestructura permanecen pendientes.

### 6.1 Pendientes declarados

| # | Pendiente | Motivo |
|---|---|---|
| 1 | Envío real por SMTP | El adaptador está listo; falta el servidor de correo del cliente |
| 2 | HTTPS y certificados | Depende de la infraestructura de destino |
| 3 | Manuales de usuario y final | Fase de documentacion formal (fuera de la ventana de 3 semanas) |
| 4 | Notificaciones push de Mantenimiento | El enunciado lo menciona, pero Mantenimiento no es actor del sistema (§12.2, hallazgo 7) |
| 5 | Pruebas de usabilidad, accesibilidad y aceptación | Protocolo propuesto en `Complemento-Academico.md`; no existen resultados de usuarios |
| 6 | Autorización por objeto/acción, CSRF, sesión y dependencias | Riesgos de §2; documentados, no corregidos en código |
| 7 | Atomicidad entre DAO, continuidad de turnos y traza integral RD6 | Diseño parcial; no cerrar estas brechas con una afirmación documental |
| 8 | Respaldo/restauración y disponibilidad 99,5 % | Objetivos de infraestructura sin actas, monitoreo ni pruebas adjuntas |
