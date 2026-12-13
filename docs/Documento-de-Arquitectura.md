# SIGPT — Documento de Arquitectura de Software

**Sistema:** Sistema Integral de Gestión de Producción Textil (SIGPT)
**Empresa:** Textiles Andinos S.A.C. (UNMSM – FISI)
**Versión:** 1.3 — alineación documental con código, informes de pruebas y temario del curso (13/12/2026)
**Curso:** Diseño de Software / Ingeniería de Software
**Equipo:** Grupo N.º 4 — Aguirre Ircash L. E. · Arizaga Paez J. R. F. · Ccapcha Espinoza B. R. · Ushiñahua Castañeda P. C. · Ventura Enciso A. J.

---

## 0. Fuentes y trazabilidad documental

| # | Documento | Uso en este documento |
|---|-----------|------------------------|
| F1 | `G4 - Modelo de Negocio - Textiles Andinos S.A.C.pdf` (83 pág.) | Perfil del proyecto (p.5–11), Visión (p.12–28), 3 Casos de Uso del Negocio (p.29–55), Especificación de Requerimientos v1.0 (p.56–83) |
| F2 | `G4 - SIGPT - Especificacion_de_Requerimientos_Semana15.pdf` (40 pág.) | Especificación funcional y no funcional con wireframes de pantalla |
| F3 | `Proyecto para crear Menus y Seguridad capas.pdf` (77 pág.) | Laboratorio del curso (.NET): estructura n-capas, menú dinámico, seguridad |
| F4 | `docs/Decisiones-de-Diseno.md` | Decisiones D1–D10 contrastadas con el código; el archivo de la carpeta superior es antecedente histórico |

**Criterio rector:** cuando F1 y F2 difieren, prima F1 (documento final del curso, más completo). Las diferencias están registradas en §12.

**Abreviaturas:** RD = Requisito de Dominio · RC = Requisito de Calidad · RNF = lista simple de RNF (F2) · EF = Especificación Funcional · CUN = Caso de Uso del Negocio · LN = Lógica de Negocio.

**Estado de la evidencia (v1.3):** revisión estática de `src/`, `pom.xml`, `.github/workflows/ci.yml` y los 19 informes `target/surefire-reports/TEST-*.xml`: **148 casos, 0 fallos, 0 errores y 0 omitidos**. Son resultados conservados de una ejecución previa, no una nueva ejecución ni una medida de cobertura porcentual. El temario completo son los **24 documentos** de `../Diseno de software/`; su correspondencia, las especificaciones de casos de uso y el backlog reconstruido están en `Complemento-Academico.md`, incorporado al Word como Anexo E. Se distinguen implementación observada, diseño propuesto y validación pendiente; no se atribuyen retrospectivamente reuniones, aprobaciones ni pruebas con usuarios.

---

## 1. Resumen de decisiones (D1–D10)

| # | Tema | Decisión |
|---|------|----------|
| D1 | Estilo arquitectónico | Monolito modular en capas (3 niveles), cliente-servidor web |
| D2 | Infraestructura | On-premise, dentro de la LAN de la planta; respaldo externo |
| D3 | Lenguaje y plataforma | Java 17 + Spring Boot (solo MVC + inyección) + MySQL 8 + Maven |
| D4 | Organización del código | 3 niveles y capas del laboratorio; dentro de cada capa, un paquete por módulo de negocio |
| D5 | Presentación | MVC con vistas en servidor (Thymeleaf); dos familias de pantallas (oficina y planta táctil) |
| D6 | Lógica de negocio | Clases LN como fachada de cada módulo; ahí viven las reglas RD1–RD8 |
| D7 | Acceso a datos | Clases DAO con JDBC y SQL parametrizado, detrás de interfaces |
| D8 | Seguridad | Login propio por sesión; menú y permisos por perfil leídos de la BD |
| D9 | Patrones | Fachada, Template Method, Strategy, Bridge, fábricas/registro, singleton de Spring y State; notificación desacoplada por interfaz, no un Adapter GoF completo |
| D10 | Proceso | RDS2 propone Scrum de 2 semanas; el plan local se divide en 3 entregables semanales. No hay actas que acrediten ceremonias; vistas 4+1 para documentar el diseño |

---

## 2. Vista de escenarios

### 2.1 Alcance funcional

7 casos de uso del sistema (EF‑1001‑2 a EF‑1001‑8) sobre 8 actores:

| Código | Caso de uso | Actor principal | Módulo |
|--------|-------------|------------------|--------|
| EF‑1001‑2 | Iniciar Sesión (Login) | Todos los perfiles | seguridad |
| EF‑1001‑3 | Gestionar Pedido Textil | Jefe de Producción | pedidos |
| EF‑1001‑4 | Gestionar Clientes | Jefe de Producción | pedidos |
| EF‑1001‑5 | Gestionar Proveedores e Insumos | Jefe de Logística / Encargado de Almacén | abastecimiento |
| EF‑1001‑6 | Asignar Operarios y Maquinaria | Supervisor de Tareas | planta |
| EF‑1001‑7 | Registrar Avance de Producción y Control de Calidad | Operario / Supervisor | planta |
| EF‑1001‑8 | Generar Reportes Gerenciales | Jefe de Producción / Gerencia General | reportes |

**Fuera de alcance (F1 p.60):** contabilidad financiera profunda, planillas de personal, integración SUNAT.
**Fuera de alcance (decisión D‑P4, §12.3):** despacho y exportación con guía de remisión y contenedor. El pedido termina en el estado **Terminado**; el CUN lo define, pero ningún caso de uso del sistema lo formaliza, y su construcción arrastraría facturación y logística naviera, que ya están fuera de alcance.

### 2.2 Matriz de accesos por perfil (Anexo 2, F1 p.83 / F2 p.40)

Matriz de referencia de los documentos base, **no resultado de una auditoría de permisos efectivos**. El menú se carga de `perfil_opcion`; Gerencia consulta reportes, el cliente consulta estado y el proveedor tiene opciones RFQ/OC. La autorización por acción/registro requiere revisión y no se infiere de esta tabla.

| Funcionalidad | J.Prod | J.Logíst | Superv | Operario | Almacén | Cliente | Proveedor | Gerencia |
|---|---|---|---|---|---|---|---|---|
| Iniciar Sesión | X | X | X | X | X | X | X | X |
| Gestionar Pedido Textil | X | | | | | | | |
| Gestionar Clientes | X | | | | | | | X |
| Gestionar Proveedores e Insumos | | X | | | X | | | |
| Asignar Operarios y Maquinaria | | | X | | | | | |
| Registrar Avance y Calidad | | | X | X | | | | |
| Consultar Estado de Pedido | | | | | | X | X | |
| Generar Reportes Gerenciales | X | | | | | | | X |

> **Decisión D‑P1 (resuelta):** el acceso a reportes queda en **Jefe de Producción y Gerencia General**, que es lo que nombra EF‑1001‑8. El tercer "X" de la Matriz de Accesos del Anexo 2 (F1 p.83 / F2 p.40) se interpreta como un error del documento base y se corrige con **CHG‑04** (§12.1). Semilla correspondiente: `perfil_opcion` sin la opción de reportes para el Supervisor de Tareas.

### 2.3 Reglas de dominio (RD1–RD8) con criterio de aceptación

Estos son criterios de los requisitos, no una declaración de cumplimiento. La evidencia y los límites de implementación se detallan en §10.1 (especialmente RD3, RD6 y RD8).

| Código | Regla | Prioridad | Criterio de aceptación |
|---|---|---|---|
| RD1 | Pedido mínimo de 1 000 m | Alta | El sistema rechaza/advierte pedidos con metraje inferior antes de generar la orden |
| RD2 | La producción solo inicia tras adelanto del 40 % del valor pactado | Alta | No se puede generar la orden de producción sin adelanto registrado y validado |
| RD3 | Ningún operario en turnos consecutivos que superen 16 h continuas | Alta | El sistema impide la asignación y alerta al Supervisor |
| RD4 | El consumo real de insumos no debe exceder en más de 15 % el teórico planificado | Alta | Varianza > 15 % genera alerta automática al Jefe de Producción |
| RD5 | Todo insumo químico/tinte requiere MSDS antes de su uso | Media | No se permite el ingreso al Kardex sin el MSDS asociado |
| RD6 | Trazabilidad del lote desde el ingreso de la materia prima hasta el despacho | Alta | El reporte de lote muestra origen de la materia prima, turnos involucrados y control de calidad |
| RD7 | La aprobación de calidad considera la varianza de color/tinte frente a la ficha técnica | Media | El Supervisor no aprueba lotes cuya varianza de color excede la tolerancia de la ficha técnica |
| RD8 | El producto de exportación debe cumplir la ficha técnica acordada | Alta | El despacho solo se habilita cuando el control de calidad confirma el cumplimiento |

> **Corrección importante:** RD4 y R‑Varianza (EF‑1001‑7) son **dos reglas distintas** con el mismo umbral del 15 %:
> - **R‑Varianza (avance):** metros producidos vs. **velocidad teórica del telar** → alerta "Baja Productividad o Parada no Reportada".
> - **RD4 (consumo):** consumo real de insumos vs. **consumo teórico planificado** → alerta al Jefe de Producción.
> Se implementan como dos métodos separados y dos umbrales en la tabla `parametro`.

### 2.4 Requisitos de calidad: RNF (F2) ↔ RC (F1)

| RNF | RC | Nombre | MoSCoW | Criterio de verificación (F1) |
|---|---|---|---|---|
| RNF01 | RC1 | Rendimiento — respuesta < 2 s en consultas de planta | **Must** | Pruebas de rendimiento con carga simulada de los tres turnos |
| RNF02 | RC2 | Seguridad — perfiles, cifrado, VPN, kiosko | **Must** | Auditoría de seguridad y pruebas de penetración |
| RNF03 | RC3 | Confiabilidad / Disponibilidad (3 turnos) | **Must** | Objetivo 99,5 % en horario de operación, monitoreado con KPIs |
| RNF07 | RC7 | Respaldo y recuperación | **Must** | Prueba periódica de restauración en entorno controlado |
| RNF04 | RC4 | Usabilidad — táctil y responsiva | Should | Pruebas con operarios reales; registro sin asistencia |
| RNF05 | RC5 | Mantenibilidad — modularidad y documentación | Should | Revisión de cobertura documental y de modularidad |
| RNF06 | RC6 | Portabilidad — Win 10/11, Linux, MySQL 8, HTML5 | Should | Verificación en SO y navegadores objetivo |
| RNF08 | RC8 | Auditoría — usuario y fecha/hora en tablas históricas | Should | Cada operación crítica deja traza |

### 2.5 Requisitos de desarrollo (RDS1–RDS6)

| Código | Aspecto | Especificación | Impacto en el diseño |
|---|---|---|---|
| RDS1 | Entorno | Java 17 LTS, Spring Boot 3.x, MySQL 8.0, Maven | Fija D3 (ver CHG‑01 sobre la versión de Spring Boot) |
| RDS2 | Metodología | Scrum, sprints de 2 semanas, daily, retrospectiva | Fija D10 |
| RDS3 | Herramientas | IntelliJ / VS Code, Git + GitHub, **GitHub Actions** | CI/CD obligatorio (ver §9.2) |
| RDS4 | Codificación | Google Java Style, **nombres en español para entidades del dominio**, PR obligatoria | Justifica `PedidoLN`, `InsumoDAO`, etc. |
| RDS5 | Seguridad | **OWASP Top 10**: validación de entradas, manejo seguro de sesiones, cifrado de contraseñas, secretos fuera del código | Ver §7.3 |
| RDS6 | Pruebas | **JUnit 5 + pruebas de integración + pruebas de carga (JMeter)** | Ver §9.3 |

### 2.6 Gestión de cambios (GC‑1005 / EF‑1001‑15)

Proceso de 6 etapas con código `CHG-NNNN`: Identificación → Evaluación (costo, cronograma, recurso, riesgo) → Aprobación por el **CCB** (líder del equipo + Jefe de Producción + representante de Gerencia) → Implementación → Documentación → Verificación. Herramientas: Git/GitHub, PR, tablero (GitHub Projects / Jira / Trello), GitHub Actions.

> **Consecuencia directa:** las desviaciones del diseño base (p. ej. la versión de Spring Boot) **no se anotan al pie**, se registran como solicitudes de cambio. Ver §12.

---

## 3. Vista lógica — niveles, capas y módulos

### 3.1 Estructura de niveles y capas (D4)

```
01 BackEnd
  ├─ negocio     LN          Clases LN: fachada de cada módulo; reglas RD1–RD8
  └─ datos        DAO         Interfaces DAO + implementación JDBC
02 FrontEnd
  └─ presentacion            Controladores MVC + vistas Thymeleaf
03 Transversal
  ├─ entidades              Clases del dominio (nombres en español, RDS4)
  ├─ utiles                 Hash, log, correo, parámetros, exportación
  └─ utilesweb              Filtros de sesión/permisos, armado del menú, binders
```

**Reglas de dependencia (estrictas):**

| Capa | Puede ver | NO puede ver |
|------|-----------|--------------|
| presentacion | negocio, entidades, utiles, utilesweb | **datos** |
| negocio | interfaces DAO, entidades, utiles; excepción actual: `AuditoriaHelper` concreto | implementaciones concretas de DAO de entidad |
| datos | entidades, utiles | negocio, presentacion |
| entidades | Java y tipos del dominio | negocio, datos y presentación |
| utiles | Java, bibliotecas y entidades para documentos/notificación | negocio, datos y presentación |
| utilesweb | entidades, negocio, utiles | datos |

> La prohibición de `presentacion → datos` es más estricta que el laboratorio (F3 p.5, donde la capa web sí veía AccesoDatos). Se aplica porque ninguna pantalla debe saltarse una regla de negocio; además es lo que exige D6 y RC5 (modularidad).

### 3.2 Módulos de negocio (D4)

| Módulo | Casos de uso | Proceso de negocio |
|--------|--------------|--------------------|
| seguridad | EF‑1001‑2 | Transversal |
| pedidos | EF‑1001‑3, EF‑1001‑4 | Atención al Cliente |
| abastecimiento | EF‑1001‑5 | Gestión de Materias Primas |
| planta | EF‑1001‑6, EF‑1001‑7 | Gestión de Tareas de Operarios |
| reportes | EF‑1001‑8 | Transversal (solo lectura) |

**Comunicación observada:** se conserva la separación presentación → negocio → datos. La independencia entre módulos es parcial: `AsignacionLN`, `AvanceLN` y `CalidadLN` inyectan DAO de pedidos, y los cálculos de reportes consultan DAO de varios módulos. `PedidoLN` también usa `CapacidadProduccionLN`. La comunicación exclusivamente LN → LN es una meta de desacoplamiento, **no una restricción cumplida por todo el código**. Además, las LN usan el componente concreto `datos.comun.AuditoriaHelper`.

### 3.3 Estructura de paquetes (proyección Java)

```
com.textilesandinos.sigpt
├── presentacion
│   ├── seguridad      LoginController, InicioController, ErrorController
│   ├── pedidos        PedidoController, ClienteController
│   ├── abastecimiento ProveedorController, InsumoController, KardexController
│   ├── planta        AsignacionController, AvanceController, CalidadController
│   ├── reportes      ReporteController
│   └── comun          AtributosGlobales (@ControllerAdvice)
├── negocio
│   ├── seguridad      SeguridadLN, ResultadoAutenticacion
│   ├── pedidos        PedidoLN, ClienteLN
│   ├── abastecimiento ProveedorLN, InsumoLN, KardexLN
│   ├── planta        AsignacionLN, AvanceLN, CalidadLN
│   ├── reportes      ReporteLN, ReporteBase, FabricaReportes, calculo/*, formato/*
│   └── comun          ParametrosNegocio (Singleton con las reglas)
├── datos
│   ├── comun          DaoBase, ExcepcionDatos, Mapeador, ParametroSql,
│   │                  ParametroDAO(+Impl), AuditoriaHelper
│   ├── seguridad      UsuarioDAO, PerfilDAO, OpcionDAO, RegistroAuditoriaDAO (+Impl)
│   ├── pedidos        PedidoDAO (incluye ficha técnica), ClienteDAO, CotizacionDAO,
│   │                  AdelantoDAO, OrdenProduccionDAO
│   ├── abastecimiento ProveedorDAO, InsumoDAO, SolicitudCotizacionDAO,
│   │                  CotizacionProveedorDAO, OrdenCompraDAO, MovimientoKardexDAO
│   ├── planta        OperarioDAO, MaquinaDAO, TurnoDAO, AsignacionDAO,
│   │                  RegistroAvanceDAO, LoteDAO, InspeccionCalidadDAO, IncidenciaDAO
│   └── reportes      ReporteDAO
├── entidades
│   ├── seguridad      Usuario, Perfil, Opcion, RegistroAuditoria
│   ├── pedidos        Cliente, Pedido, FichaTecnica, Cotizacion, Adelanto, OrdenProduccion
│   ├── abastecimiento Proveedor, Insumo, SolicitudCotizacion, CotizacionProveedor,
│   │                  OrdenCompra, OrdenCompraDetalle, MovimientoKardex, OrdenProduccionInsumo
│   ├── planta        Operario, Maquina, Turno, Asignacion, RegistroAvance, Lote,
│   │                  LoteInsumo, InspeccionCalidad, Incidencia, ParteDiarioProduccion
│   ├── reportes      ReporteGerencial, ReporteGenerado, FormatoSalida
│   └── comun         Parametro, TipoCambio
├── utiles
│   ├── seguridad     HashHelper (PBKDF2-HMAC-SHA256, 210 000 iteraciones)
│   ├── notificacion  NotificadorOrdenCompra, NotificadorArchivo (salida local, no SMTP)
│   ├── documento     GeneradorOrdenCompraPdf (OpenPDF)
│   └── exportacion   ExportadorTabla (CSV y Excel HTML)
└── utilesweb
    ├── sesion        SesionUsuario (atributos de sesion)
    ├── permisos      InterceptorPermisos, MenuHelper
    ├── errores       ManejadorExcepciones (@ControllerAdvice)
    └── ConfiguracionWeb (registro del interceptor)
```

> **Desviacion documentada (D-D1).** El `ParametrosNegocio` (patron Singleton) se ubico en
> `negocio/comun` y no en `utiles/parametros` como seccionaba en la primera version de este
> documento. Motivo: carga los valores desde la base de datos, y la capa `utiles` **no puede
> depender de la capa `datos`** (regla de dependencias de la seccion 3.1). La alternativa, dejar el
> Singleton en `utiles` con acceso directo a la BD, rompia esa regla.



### 3.4 Diagrama de paquetes (vista lógica)

```mermaid
graph TB
  subgraph FE["02 FrontEnd · presentacion"]
    PS[seguridad]
    PP[pedidos]
    PA[abastecimiento]
    PL[planta]
    PR[reportes]
  end
  subgraph BE["01 BackEnd · negocio"]
    NS[SeguridadLN]
    NP[PedidoLN / ClienteLN]
    NA[InsumoLN / KardexLN]
    NL[AsignacionLN / AvanceLN]
    NR[ReporteLN / ReporteBase]
  end
  subgraph DA["01 BackEnd · datos"]
    DS[UsuarioDAO / OpcionDAO]
    DP[PedidoDAO / ClienteDAO]
    DAI[InsumoDAO / MovimientoKardexDAO]
    DL[AsignacionDAO / RegistroAvanceDAO]
    DR[ReporteDAO]
  end
  TR["03 Transversal<br/>entidades · utiles · utilesweb"]
  DB[("MySQL 8<br/>una sola BD")]

  PS --> NS
  PP --> NP
  PA --> NA
  PL --> NL
  PR --> NR

  NS --> DS
  NP --> DP
  NA --> DAI
  NL --> DL
  NR --> DR
  NL -.DAO de pedidos.-> DP
  NR -.DAO de otros modulos.-> DP
  NR -.consulta planta.-> DL
  NR -.consulta abastecimiento.-> DAI

  DS --> DB
  DP --> DB
  DAI --> DB
  DL --> DB
  DR --> DB

  TR -.visible.-> FE
  TR -.visible.-> BE
```

> Las flechas representan dependencias lógicas resumidas, no opciones de menú. Las dependencias cruzadas de negocio hacia DAO de otros módulos se declaran en §3.2; el esquema no pretende enumerar todos los imports.

### 3.5 Diagrama de clases por módulo (resumen)

**seguridad**

```mermaid
classDiagram
  class Usuario {
    +Integer idUsuario
    +String codUsuario
    +String claveHash
    +String nombres
    +String area
    +Integer idPerfil
    +int intentosFallidos
    +LocalDateTime bloqueadoHasta
    +boolean estado
  }
  class Perfil {
    +Integer idPerfil
    +String codPerfil
    +String nombrePerfil
  }
  class Opcion {
    +Integer idOpcion
    +String nombreOpcion
    +String urlOpcion
    +String rutaImagen
    +int nroOrden
    +Integer idOpcionRef
  }
  class RegistroAuditoria {
    +Long idRegistro
    +String codUsuario
    +LocalDateTime fechaHora
    +String modulo
    +String operacion
    +String entidad
    +String idEntidad
  }
  Usuario "1" --> "1" Perfil : perfil asignado
  Perfil "1" --> "*" Opcion : perfil_opcion
  Usuario "1" --> "*" RegistroAuditoria : audita
```

**pedidos**

```mermaid
classDiagram
  class Cliente {
    +Integer idCliente
    +String codigo
    +String razonSocial
    +String rucTaxId
    +String pais
    +String contacto
    +String correo
    +String telefono
    +String estado
  }
  class Pedido {
    +Integer idPedido
    +String codPedido
    +Integer idCliente
    +BigDecimal metros
    +LocalDate fechaEntrega
    +String estado
    +BigDecimal metrosConsolidados
  }
  class FichaTecnica {
    +Integer idFicha
    +Integer idPedido
    +String tipoHilado
    +BigDecimal gramajeM2
    +String colorPantone
    +String composicion
    +BigDecimal toleranciaColor
  }
  class Cotizacion {
    +Integer idCotizacion
    +Integer idPedido
    +BigDecimal montoTotal
    +String moneda
    +LocalDate fechaEmision
    +LocalDate fechaVigencia
    +String estado
  }
  class Adelanto {
    +Integer idAdelanto
    +Integer idCotizacion
    +BigDecimal monto
    +LocalDate fechaAdelanto
    +boolean verificado
    +String referencia
  }
  class OrdenProduccion {
    +Integer idOrden
    +String codOrden
    +Integer idPedido
    +BigDecimal metrosTotales
    +BigDecimal metrosConsolidados
    +BigDecimal horasMaquinaPrevistas
    +BigDecimal horasHombrePrevistas
    +String estado
  }
  Cliente "1" --> "*" Pedido : requiere
  Pedido "1" *-- "1" FichaTecnica : compone
  Pedido "1" --> "*" Cotizacion : cotiza
  Cotizacion "1" --> "*" Adelanto : recibe
  Pedido "1" --> "0..1" OrdenProduccion : genera al 40%
```

**abastecimiento**

```mermaid
classDiagram
  class Proveedor {
    +Integer idProveedor
    +String codigo
    +String razonSocial
    +String ruc
    +String tipo
    +String contacto
    +String estado
  }
  class Insumo {
    +Integer idInsumo
    +String codigo
    +Integer idProveedor
    +String nombre
    +String tipo
    +String unidadMedida
    +BigDecimal stockMinimo
    +BigDecimal stockActual
    +String rutaMsds
    +String estado
  }
  class SolicitudCotizacion {
    +Integer idSolicitud
    +String codigo
    +Integer idOrdenProduccion
    +LocalDate fechaEmision
    +LocalDate fechaCierre
    +String estado
  }
  class CotizacionProveedor {
    +Integer idCotizacionProveedor
    +Integer idSolicitud
    +Integer idProveedor
    +BigDecimal precioUnitario
    +Integer tiempoEntregaDias
    +String certificaciones
    +String estado
  }
  class OrdenCompra {
    +Integer idOrdenCompra
    +String codigo
    +Integer idProveedor
    +Integer idSolicitud
    +BigDecimal montoTotal
    +String moneda
    +String rutaPdf
    +String estado
  }
  class OrdenCompraDetalle {
    +Integer idOrdenCompra
    +Integer idInsumo
    +BigDecimal cantidad
    +BigDecimal precioUnitario
  }
  class MovimientoKardex {
    +Integer idMovimiento
    +Integer idInsumo
    +String tipoMovimiento
    +BigDecimal cantidad
    +BigDecimal precioUnitario
    +Integer idOrdenCompra
    +LocalDate fecha
  }
  Proveedor "1" --> "*" Insumo : homologa
  Insumo "1" --> "*" MovimientoKardex : kardex
  OrdenProduccion "1" --> "*" SolicitudCotizacion : origina
  SolicitudCotizacion "1" --> "*" CotizacionProveedor : recibe
  Proveedor "1" --> "*" CotizacionProveedor : cotiza
  CotizacionProveedor "1" --> "0..1" OrdenCompra : adjudica
  OrdenCompra "1" -- "*" OrdenCompraDetalle : contiene
  OrdenCompra "1" --> "*" MovimientoKardex : ingreso
```

**planta**

```mermaid
classDiagram
  class Operario {
    +Integer idOperario
    +String codigo
    +String nombres
    +String especialidad
    +Integer idUsuario
    +String estado
  }
  class Maquina {
    +Integer idMaquina
    +String codigo
    +String nombre
    +String tipo
    +String estado
    +BigDecimal velocidadTeoricaMtsHora
    +BigDecimal horasPorTurno
  }
  class Turno {
    +Integer idTurno
    +String codigo
    +LocalTime horaInicio
    +LocalTime horaFin
    +BigDecimal horas
  }
  class Asignacion {
    +Integer idAsignacion
    +Integer idOperario
    +Integer idMaquina
    +Integer idTurno
    +LocalDate fecha
    +Integer idOrdenProduccion
    +BigDecimal metaMetros
    +String estado
  }
  class RegistroAvance {
    +Integer idAvance
    +Integer idAsignacion
    +Integer idOrdenProduccion
    +LocalDate fecha
    +BigDecimal metrosProducidos
    +BigDecimal metrosMerma
    +BigDecimal varianzaPct
    +String estadoCalidad
    +String observacion
  }
  class Lote {
    +Integer idLote
    +String codigo
    +Integer idOrdenProduccion
    +Integer idAsignacion
    +BigDecimal metros
  }
  class InspeccionCalidad {
    +Integer idInspeccion
    +Integer idLote
    +BigDecimal varianzaColorPct
    +BigDecimal toleranciaAplicada
    +String resultado
    +String observacion
  }
  class Incidencia {
    +Integer idIncidencia
    +Integer idAvance
    +Integer idMaquina
    +String tipo
    +String descripcion
    +String estado
  }
  Operario "1" --> "*" Asignacion : asume
  Maquina "1" --> "*" Asignacion : ocupa
  Turno "1" --> "*" Asignacion : en
  OrdenProduccion "1" --> "*" Asignacion : planifica
  Asignacion "1" --> "*" RegistroAvance : reporta
  OrdenProduccion "1" --> "*" Lote : produce
  Lote "1" --> "*" InspeccionCalidad : inspeccionada
  RegistroAvance "1" --> "*" Incidencia : genera
```

### 3.6 Decisiones de modelado

| Decisión | Justificación |
|---|---|
| `Pedido` **compone** a `FichaTecnica` | La ficha no existe sin su pedido (composición, no asociación) |
| `Pedido` y `OrdenProduccion` son clases distintas | La orden interna solo existe cuando el pedido pasa a "En Producción" (RD2) |
| `Usuario` **no es** `Operario` | Usuario = cuenta de acceso; Operario = recurso de planta. Se asocian, no se heredan |
| Los **perfiles son datos**, no subclases | Los 8 perfiles se diferencian por opciones de menú (tabla), no por comportamiento. Evita herencia que incumpla LSP y permite crear un perfil sin tocar código |
| `Maquina` con atributo `tipo` (telar/teñidora/urdidora) y `estado` | Sin subclases mientras no tengan comportamiento distinto |
| `Turno` es una entidad de catálogo; estados de máquina y resultados de calidad se almacenan como `String` | No son enumeraciones Java. `FiltroReporte` sí es un enum; `EstadoPedido` es una interfaz de comportamiento |
| `Lote` tiene una relación N:M con movimientos mediante `lote_insumo` | La tabla y `LoteInsumoDAO` existen; el registro operativo de esa relación y un reporte integral de trazabilidad no se acreditan en esta revisión |
| `Pedido` tiene `metrosConsolidados` y `OrdenProduccion` tiene `metrosConsolidados` | El wireframe (F2 p.25) exige mostrar "Consolidado conforme" y el porcentaje de avance |
| `Insumo.stockActual` es columna mantenida por transacción, no vista | La alerta de stock mínimo (R‑Stock) debe dispararse en el mismo commit que el movimiento de Kardex |

---

## 4. Vista de procesos

### 4.1 Máquina de estados del Pedido

```mermaid
stateDiagram-v2
  [*] --> Registrado : EF-1001-3 paso 5 (metraje >= 1000 m)
  Registrado --> Cotizado : se emite cotización (plazo de vigencia 15 días)
  Cotizado --> EnProduccion : adelanto verificado >= 40 % (RD2)
  Cotizado --> Anulado : anulación solicitada y validada por State
  EnProduccion --> Terminado : consolidado conforme >= 100 % (CalidadLN)
  Registrado --> Anulado : anulación solicitada antes de producción
  Anulado --> [*]
  Terminado --> [*]
```

> **D‑P4 / CHG‑05:** despacho y exportación física quedan fuera de alcance. Hay cinco clases concretas de estado; `EstadoPedido` es una interfaz, no un enum ni un atributo de `Pedido`. `Pedido.estado` es `String` y `FabricaEstadoPedido` resuelve el comportamiento. `Terminado` y `Anulado` no permiten transiciones salientes. El vencimiento se marca en la cotización al listar o registrar adelantos; no se encontró una tarea diaria que anule automáticamente el pedido.

**Transiciones permitidas (implementadas con el patrón State):**

| Desde | Hacia | Condición | Regla |
|-------|-------|-----------|-------|
| (nuevo) | Registrado | metros ≥ 1 000 | RD1 |
| Registrado | Cotizado | cotización emitida | — |
| Cotizado | En Producción | adelanto verificado ≥ 40 % del valor pactado | RD2 |
| Registrado / Cotizado | Anulado | solicitud de anulación aceptada por State | — |
| En Producción | Terminado | consolidado conforme ≥ 100 % | RD7; parte de RD8 dentro del alcance |
| Terminado | — | **sin transición**: el despacho está fuera de alcance | — |

### 4.2 Secuencia: Registrar Pedido (EF‑1001‑3)

![Secuencia: registro del pedido](diagramas/07-secuencia-registrar-pedido.png)

Fuente editable: `diagramas/07-secuencia-registrar-pedido.mmd`. La presentación obtiene clientes mediante `ClienteLN.listar`; el POST real es `/pedidos/nuevo/guardar`. `PedidoLN.registrar` valida y usa `CapacidadProduccionLN.esViable`, luego `PedidoDAO.insertarConFicha`. Pedido/ficha comparten transacción local; `AuditoriaHelper.registrar` es una llamada separada. Un rechazo conserva el formulario y su mensaje.

### 4.3 Secuencia: Asignar Operarios y Maquinaria (EF‑1001‑6)

![Secuencia: asignación de operarios](diagramas/08-secuencia-asignar-operarios.png)

Fuente editable: `diagramas/08-secuencia-asignar-operarios.mmd`. `AsignacionLN.asignar` consulta orden/recursos, valida turno ocupado y suma `horasAsignadas` por fecha frente al parámetro. Rechaza total > 16 h, no total = 16 h. Inserción, estado de máquina y auditoría son llamadas separadas. No hay selección automática de máquina de respaldo ni control acreditado de continuidad entre fechas.

### 4.4 Secuencia: Registrar Avance y Control de Calidad (EF‑1001‑7)

![Secuencia: avance y calidad](diagramas/09-secuencia-registrar-avance.png)

Fuente editable: `diagramas/09-secuencia-registrar-avance.mmd`. Intervienen `AvanceController` y `CalidadController`, no un único controlador para todo. `AvanceLN.registrar` calcula varianza y crea lote pendiente; `CalidadLN.inspeccionar` consulta tolerancia, persiste inspección y marca merma o consolida metros. Con consolidado ≥ 100 % termina orden/pedido y habilita parte diario. Las escrituras/auditoría no comparten transacción global acreditada.

### 4.5 Reglas de negocio y dónde viven (D6)

Todas en la capa de negocio. La pantalla solo adelanta la validación para dar respuesta rápida; la BD solo protege integridad.

| Regla | Clase responsable | Comportamiento |
|-------|-------------------|----------------|
| RD1 mínimo 1 000 m | `PedidoLN.registrar` | No guarda y avisa |
| RD2 adelanto ≥ 40 % | `CotizacionLN.registrarAdelanto` | Suma adelantos verificados y emite la orden cuando corresponde |
| Cotización vence (15 días) | `CotizacionLN.listarCotizaciones` / `registrarAdelanto` | Marca cotización vencida y rechaza adelanto tardío; sin tarea diaria de anulación |
| Viabilidad del pedido | `PedidoLN.registrar` → `CapacidadProduccionLN.esViable` | Rechaza pedidos sobre la capacidad teórica de telares del período; no planifica tintorería ni propone fecha automáticamente |
| RD3 máx. 16 h seguidas | `AsignacionLN.asignar` | Suma horas por operario y fecha; control parcial de continuidad entre días |
| Máquina ocupada / mantenimiento | `AsignacionLN.asignar` | Rechaza y pide seleccionar otra máquina; sin estrategia automática de respaldo |
| R‑Varianza > 15 % (avance) | `AvanceLN.registrar` | Genera alerta, no bloquea |
| RD4 varianza > 15 % (consumo) | `KardexLN.varianzaConsumo` / `alertaVarianzaConsumo` | Calcula alerta al consultar; sin Observer ni envío automático acreditado |
| R‑Merma: lote no conforme | `CalidadLN.inspeccionar` | Lote queda como Merma; el progreso no sube |
| RD7 varianza de color | `CalidadLN.inspeccionar` | No aprueba si excede la tolerancia de la ficha técnica |
| RD5 / R‑MSDS | `InsumoLN.registrar` | No registra sin el archivo |
| R‑Stock mínimo | `InsumoLN.alertasStockMinimo` | Consulta de insumos bajo mínimo y aviso visual |
| 3 intentos fallidos, sesión 15 min | `SeguridadLN` / filtro web | Bloqueo temporal, cierre por inactividad |
| Matriz costo-beneficio-tiempo | `CotizacionProveedorLN.adjudicar` | Puntúa precio (60), plazo (25) y certificaciones (15); pesos escritos en código |
| RC8 auditoría | LN → `AuditoriaHelper.registrar` | Traza de operaciones; la llamada usa una conexión separada, no garantiza atomicidad con todos los cambios |

> Los umbrales principales se cargan desde `parametro` mediante `ParametrosNegocio`. La carga es al arranque: cambiar la BD exige reiniciar o invocar la recarga, no solo editar la tabla. Hay constantes adicionales en código: sesión de 15 minutos, tres turnos por jornada, valores por defecto y pesos de adjudicación. El 99,5 % es un objetivo, no disponibilidad medida.

---

## 5. Vista de datos

### 5.1 Modelo entidad-relación

> `schema.sql` define **35 tablas**. Los conteos históricos de FK/CHECK/índices se mantienen en §14 como registro del equipo, no medición de esta actualización. **El script es destructivo:** elimina/recrea tablas; solo debe aplicarse en una BD vacía o de prueba respaldada, nunca sobre datos reales como parte de una revisión documental. El ERD siguiente es resumido y `schema.sql` es la fuente física autoritativa.

```mermaid
erDiagram
  PERFIL ||--o{ USUARIO : "perfil asignado"
  PERFIL ||--o{ PERFIL_OPCION : "accede a"
  OPCION ||--o{ PERFIL_OPCION : "opcion"
  OPCION ||--o{ OPCION : "opcion padre (jerarquia del menu)"
  USUARIO ||--o{ REGISTRO_AUDITORIA : "genera"

  CLIENTE ||--o{ PEDIDO : "solicita"
  PEDIDO ||--|| FICHA_TECNICA : "compone"
  PEDIDO ||--o{ COTIZACION : "recibe"
  COTIZACION ||--o{ ADELANTO : "registra"
  PEDIDO ||--o| ORDEN_PRODUCCION : "se convierte (RD2)"

  PROVEEDOR ||--o{ INSUMO : "homologa"
  ORDEN_PRODUCCION ||--o{ ORDEN_PRODUCCION_INSUMO : "planifica consumo teorico"
  PROVEEDOR ||--o{ COTIZACION_PROVEEDOR : "responde RFQ"
  ORDEN_PRODUCCION ||--o{ SOLICITUD_COTIZACION : "origina RFQ"
  SOLICITUD_COTIZACION ||--o{ COTIZACION_PROVEEDOR : "reune respuestas"
  COTIZACION_PROVEEDOR ||--o| ORDEN_COMPRA : "se adjudica en"
  PROVEEDOR ||--o{ ORDEN_COMPRA : "atiende"
  ORDEN_COMPRA ||--|{ ORDEN_COMPRA_DETALLE : "contiene"
  INSUMO ||--o{ ORDEN_COMPRA_DETALLE : "se pide"
  ORDEN_COMPRA ||--o{ MOVIMIENTO_KARDEX : "genera ingreso"
  INSUMO ||--o{ MOVIMIENTO_KARDEX : "se movimenta"

  ORDEN_PRODUCCION ||--o{ ASIGNACION : "planifica"
  OPERARIO ||--o{ ASIGNACION : "asume"
  MAQUINA ||--o{ ASIGNACION : "ocupa"
  TURNO ||--o{ ASIGNACION : "en"
  ASIGNACION ||--o{ REGISTRO_AVANCE : "reporta"
  ORDEN_PRODUCCION ||--o{ REGISTRO_AVANCE : "avanza"
  ORDEN_PRODUCCION ||--o{ LOTE : "produce"
  ASIGNACION ||--o{ LOTE : "origina"
  LOTE ||--o{ INSPECCION_CALIDAD : "inspeccionada"
  LOTE ||--o{ LOTE_INSUMO : "relacion de esquema"
  MOVIMIENTO_KARDEX ||--o{ LOTE_INSUMO : "es el origen"
  REGISTRO_AVANCE ||--o{ INCIDENCIA : "origina"
  MAQUINA ||--o{ INCIDENCIA : "sufre"
  ORDEN_PRODUCCION ||--o{ PARTE_DIARIO_PRODUCCION : "parte por fecha"

  USUARIO {
    int id_usuario PK
    string cod_usuario UK
    string clave_hash
    string nombres
    string area
    int id_perfil FK
    int intentos_fallidos
    datetime bloqueado_hasta
    boolean estado
    datetime fecha_registro
  }
  PERFIL {
    int id_perfil PK
    string cod_perfil UK
    string nombre_perfil
    boolean estado
  }
  OPCION {
    int id_opcion PK
    string nombre_opcion
    string url_opcion
    string ruta_imagen
    int nro_orden
    int id_opcion_ref FK
    boolean estado
  }
  PERFIL_OPCION {
    int id_perfil FK
    int id_opcion FK
    boolean estado
  }
  REGISTRO_AUDITORIA {
    long id_registro PK
    string cod_usuario
    datetime fecha_hora
    string modulo
    string operacion
    string entidad
    string id_entidad
    string detalle
  }
  CLIENTE {
    int id_cliente PK
    string codigo UK
    string razon_social
    string ruc_tax_id UK
    string pais
    string contacto
    string correo
    string telefono
    string estado
  }
  PEDIDO {
    int id_pedido PK
    string cod_pedido UK
    int id_cliente FK
    decimal metros
    date fecha_entrega
    string estado
  }
  FICHA_TECNICA {
    int id_ficha PK
    int id_pedido FK "UK"
    string tipo_hilado
    decimal gramaje_m2
    string color_pantone
    string composicion
    decimal tolerancia_color
  }
  COTIZACION {
    int id_cotizacion PK
    int id_pedido FK
    decimal monto_total
    string moneda
    date fecha_emision
    date fecha_vigencia
    string estado
  }
  TIPO_CAMBIO {
    int id_tipo_cambio PK
    string moneda_origen
    string moneda_destino
    decimal valor
    date fecha_vigencia
    boolean estado
  }
  ADELANTO {
    int id_adelanto PK
    int id_cotizacion FK
    decimal monto
    date fecha_adelanto
    boolean verificado
    string referencia
  }
  ORDEN_PRODUCCION {
    int id_orden PK
    string cod_orden UK
    int id_pedido FK
    decimal metros_totales
    decimal metros_consolidados
    decimal horas_maquina_previstas
    decimal horas_hombre_previstas
    date fecha_inicio
    date fecha_fin
    string estado
  }
  ORDEN_PRODUCCION_INSUMO {
    int id_orden_produccion PK "FK"
    int id_insumo PK "FK"
    decimal cantidad_teorica
  }
  PROVEEDOR {
    int id_proveedor PK
    string codigo UK
    string razon_social
    string ruc
    string tipo
    string contacto
    string correo
    string telefono
    string estado
  }
  INSUMO {
    int id_insumo PK
    string codigo UK
    int id_proveedor FK
    string nombre
    string tipo
    string unidad_medida
    decimal stock_minimo
    decimal stock_actual
    string ruta_msds
    string estado
  }
  SOLICITUD_COTIZACION {
    int id_solicitud PK
    string codigo UK
    int id_orden_produccion FK
    date fecha_emision
    date fecha_cierre
    string estado
  }
  COTIZACION_PROVEEDOR {
    int id_cotizacion_proveedor PK
    int id_solicitud FK
    int id_proveedor FK
    decimal precio_unitario
    int tiempo_entrega_dias
    string certificaciones
    string estado
  }
  ORDEN_COMPRA {
    int id_orden_compra PK
    string codigo UK
    int id_proveedor FK
    int id_solicitud FK
    decimal monto_total
    string moneda
    string ruta_pdf
    date fecha_entrega_esperada
    string estado
  }
  ORDEN_COMPRA_DETALLE {
    int id_orden_compra PK "FK"
    int id_insumo PK "FK"
    decimal cantidad
    decimal precio_unitario
  }
  MOVIMIENTO_KARDEX {
    int id_movimiento PK
    int id_insumo FK
    string tipo_movimiento
    decimal cantidad
    decimal precio_unitario
    int id_orden_compra FK
    date fecha
  }
  OPERARIO {
    int id_operario PK
    string codigo UK
    string nombres
    string especialidad
    int id_usuario FK
    string estado
  }
  MAQUINA {
    int id_maquina PK
    string codigo UK
    string nombre
    string tipo
    string estado
    decimal velocidad_teorica_mts_hora
    decimal horas_por_turno
  }
  TURNO {
    int id_turno PK
    string codigo UK
    time hora_inicio
    time hora_fin
    decimal horas
  }
  ASIGNACION {
    int id_asignacion PK
    int id_operario FK
    int id_maquina FK
    int id_turno FK
    date fecha
    int id_orden_produccion FK
    decimal meta_metros
    string estado
  }
  REGISTRO_AVANCE {
    int id_avance PK
    int id_asignacion FK
    int id_orden_produccion FK
    date fecha
    decimal metros_producidos
    decimal metros_merma
    decimal varianza_pct
    string estado_calidad
    string observacion
  }
  LOTE {
    int id_lote PK
    string codigo UK
    int id_orden_produccion FK
    int id_asignacion FK
    decimal metros
  }
  LOTE_INSUMO {
    int id_lote PK "FK"
    int id_movimiento_kardex PK "FK"
    decimal cantidad_consumida
  }
  INSPECCION_CALIDAD {
    int id_inspeccion PK
    int id_lote FK
    decimal varianza_color_pct
    decimal tolerancia_aplicada
    string resultado
    string observacion
  }
  INCIDENCIA {
    int id_incidencia PK
    int id_avance FK
    int id_maquina FK
    string tipo
    string descripcion
    string estado
  }
  PARTE_DIARIO_PRODUCCION {
    int id_parte PK
    int id_orden_produccion FK
    date fecha
    decimal horas_hombre
    decimal horas_maquina
    decimal metros
  }
```

### 5.2 Script DDL (resumen; el definitivo va en `db/schema.sql`)

```sql
CREATE DATABASE sigpt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE sigpt;

-- ===== seguridad =====
CREATE TABLE perfil (
  id_perfil      INT AUTO_INCREMENT PRIMARY KEY,
  cod_perfil     VARCHAR(20) NOT NULL UNIQUE,
  nombre_perfil  VARCHAR(60) NOT NULL,
  estado         BOOLEAN NOT NULL DEFAULT TRUE,
  fecha_registro TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE usuario (
  id_usuario       INT AUTO_INCREMENT PRIMARY KEY,
  cod_usuario      VARCHAR(30) NOT NULL UNIQUE,
  clave_hash       VARCHAR(100) NOT NULL,          -- PBKDF2-HMAC-SHA256; nunca la clave en claro
  nombres          VARCHAR(120) NOT NULL,
  area             VARCHAR(60),                    -- "descripción del área" (EF-1001-2)
  id_perfil        INT NOT NULL,
  intentos_fallidos TINYINT NOT NULL DEFAULT 0,
  bloqueado_hasta  DATETIME NULL,
  ultimo_acceso    DATETIME NULL,
  estado           BOOLEAN NOT NULL DEFAULT TRUE,
  fecha_registro   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_usuario_perfil FOREIGN KEY (id_perfil) REFERENCES perfil(id_perfil)
) ENGINE=InnoDB;

CREATE TABLE opcion (
  id_opcion     INT AUTO_INCREMENT PRIMARY KEY,
  nombre_opcion VARCHAR(80) NOT NULL,
  url_opcion    VARCHAR(200),                     -- Area/Controlador/Accion
  ruta_imagen   VARCHAR(200),
  nro_orden     INT NOT NULL DEFAULT 0,
  id_opcion_ref INT NULL,                         -- jerarquía del menú (padre)
  estado        BOOLEAN NOT NULL DEFAULT TRUE,
  CONSTRAINT fk_opcion_padre FOREIGN KEY (id_opcion_ref) REFERENCES opcion(id_opcion)
) ENGINE=InnoDB;

CREATE TABLE perfil_opcion (
  id_perfil INT NOT NULL,
  id_opcion INT NOT NULL,
  estado    BOOLEAN NOT NULL DEFAULT TRUE,
  PRIMARY KEY (id_perfil, id_opcion),
  CONSTRAINT fk_po_perfil FOREIGN KEY (id_perfil) REFERENCES perfil(id_perfil),
  CONSTRAINT fk_po_opcion FOREIGN KEY (id_opcion) REFERENCES opcion(id_opcion)
) ENGINE=InnoDB;

CREATE TABLE registro_auditoria (
  id_registro BIGINT AUTO_INCREMENT PRIMARY KEY,
  cod_usuario VARCHAR(30) NOT NULL,
  fecha_hora   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  modulo       VARCHAR(40) NOT NULL,
  operacion    VARCHAR(40) NOT NULL,
  entidad      VARCHAR(40) NOT NULL,
  id_entidad   VARCHAR(60),
  detalle      TEXT
) ENGINE=InnoDB;
```

> El DDL completo (5 módulos, ~30 tablas, índices y datos semilla) se entrega en `src/main/resources/db/schema.sql` y `db/seed.sql`.

### 5.3 Índices y rendimiento (RC1 / RNF01)

| Objetivo | Índice |
|---|---|
| Búsquedas por llave foránea | `idx_pedido_cliente`, `idx_asignacion_orden`, `idx_avance_fecha` |
| Bandejas y reportes | `idx_pedido_estado_fecha`, `idx_avance_orden_fecha` |
| Kardex por insumo y fecha | `idx_kardex_insumo_fecha` |
| Auditoría por usuario y fecha | `idx_auditoria_usuario_fecha` |
| Menú | `idx_opcion_padre_orden` |

Las consultas usan JDBC; **no hay Spring Data ni paginación con `Pageable`**. Los filtros de fechas son opcionales y algunos cálculos cargan listas completas para filtrar en memoria. La paginación SQL, rangos obligatorios y revisión de planes `EXPLAIN` son mejoras recomendadas; no se adjuntan resultados de esos planes. Los tiempos de carga de §9 corresponden a la muestra local documentada, no garantizan rendimiento con volúmenes mayores.

### 5.4 Accesos a datos (D7)

- Valores de entrada enlazados mediante `PreparedStatement`. Concatenar fragmentos SQL constantes para construir una consulta no equivale a concatenar datos del usuario — RDS5 / OWASP A03.
- **Sin procedimientos almacenados**: en el laboratorio (F3) se usan (`paUsuario_BuscaCodUserClave`, `paOpcionLista`), pero aquí las reglas quedan en un solo lugar (capa de negocio) y los DAO solo hacen altas, cambios y consultas. Desviación deliberada y documentada.
- **Transacciones locales de DAO:** `DaoBase.enTransaccion` obtiene una conexión y controla commit/rollback. `PedidoDAOImpl.insertarConFicha` agrupa pedido y ficha; `MovimientoKardexDAOImpl.registrar` agrupa movimiento y actualización de stock.
- **Límite actual:** las LN no delimitan una transacción compartida para cotización, adelanto, inspección y auditoría. No se acredita `@Transactional` ni `TransactionTemplate`; varios DAO abren conexiones independientes. No debe afirmarse todo-o-nada para esos procesos completos.
- **Auditoría centralizada por componente:** las LN invocan `AuditoriaHelper.registrar`, normalmente después del DAO. Centralización no equivale a compartir la misma transacción.

### 5.5 Catálogos y parámetros

```sql
-- ===== catalogos y parametros =====
CREATE TABLE tipo_cambio (                    -- CHG-02: valorizacion de pedidos de exportacion
  id_tipo_cambio   INT AUTO_INCREMENT PRIMARY KEY,
  moneda_origen    VARCHAR(5)  NOT NULL,     -- PEN
  moneda_destino   VARCHAR(5)  NOT NULL,     -- USD
  valor            DECIMAL(12,4) NOT NULL,
  fecha_vigencia   DATE NOT NULL,
  estado           BOOLEAN NOT NULL DEFAULT TRUE,
  UNIQUE (moneda_origen, moneda_destino, fecha_vigencia)
) ENGINE=InnoDB;

CREATE TABLE parametro (
  id_parametro INT AUTO_INCREMENT PRIMARY KEY,
  codigo VARCHAR(60) NOT NULL UNIQUE,
  nombre VARCHAR(120) NOT NULL,
  valor VARCHAR(120) NOT NULL,
  tipo_dato VARCHAR(20) NOT NULL DEFAULT 'TEXTO',
  descripcion VARCHAR(200),
  estado BOOLEAN NOT NULL DEFAULT TRUE
) ENGINE=InnoDB;
```

Parámetros principales en semilla: `PEDIDO_MINIMO_METROS=1000` · `ADELANTO_MINIMO_PORCENTAJE=40` · `VIGENCIA_COTIZACION_DIAS=15` · `JORNADA_MAXIMA_HORAS=16` · `VARIANZA_MAXIMA_AVANCE_PORCENTAJE=15` · `VARIANZA_MAXIMA_CONSUMO_PORCENTAJE=15` · `INTENTOS_MAXIMOS_LOGIN=3` · `MINUTOS_BLOQUEO_CUENTA=15` · `TOLERANCIA_COLOR_DEFAULT=2.00` · `MONEDA_PREDETERMINADA=USD`. La lista completa está en `seed.sql`. Timeout servlet y varias constantes auxiliares no se leen de esa tabla; véase §4.5.

> **CHG‑02 (aprobada — D‑P5):** la valorización en moneda extranjera se registra en `tipo_cambio` con vigencia por fecha. La cotización guarda `moneda` (predeterminadamente USD, por tratarse de exportación) y `monto_total`; el adelanto se valida contra ese monto (40 % según RD2) sin necesidad de conversión en línea. La entidad `Moneda` es el catálogo de códigos ISO admitidos (PEN, USD).

---

## 6. Vista de implementación

### 6.1 Stack tecnológico (D3)

| Elemento | Elección | Nota |
|---|---|---|
| Lenguaje | Java 17 | RDS1; orientado a objetos; es el lenguaje de los patrones del curso |
| Framework web | Spring Boot **3.5.16**, MVC, validación, JDBC e inyección | Versión fijada en `pom.xml`; no se verifica última publicación ni soporte en esta revisión |
| Vistas | Thymeleaf + Bootstrap 5 | Equivale a Razor + AdminLTE; sin SPA |
| Base de datos | MySQL 8 (InnoDB) | RDS1; transacciones y FKs para RD6 |
| Acceso a datos | JDBC + SQL parametrizado | Igual que las clases DA del laboratorio; sin ORM |
| Construcción | Maven | RDS1 |
| Pruebas | JUnit 5 + Mockito | RDS6 |
| Integración continua | GitHub Actions | RDS3 |
| Versionado | Git + GitHub con Pull Request | RDS3 / RDS4 |
| Modelado | StarUML (UML 2.5) o Mermaid/PlantUML | Estándar del Modelo de Negocio |

**Versión comprobada localmente:** `pom.xml` fija Spring Boot **3.5.16** y Java 17. CHG‑01 está anulado. No se verificó en esta actualización si es la última versión publicada ni su soporte o vulnerabilidades; esas afirmaciones requieren consultar fuentes oficiales y un análisis de dependencias antes de un despliegue real.

### 6.2 Correspondencia con el laboratorio (F3)

| Laboratorio (.NET) | SIGPT (Java) |
|---|---|
| Solución 01 BackEnd / 02 FrontEnd / 03 Transversal | Paquetes `negocio`+`datos` / `presentacion` / `entidades`+`utiles`+`utilesweb` |
| `UsuarioController` | `LoginController` (MVC) |
| Vista Razor + `_Layout` | Plantilla Thymeleaf + `layout.html` (+ `layoutLogin.html`) |
| `UsuarioLN` / `UsuarioDA` | `SeguridadLN` / `UsuarioDAO` (interfaz) + implementación JDBC |
| Tablas `Usuario`, `Opcion`, `MenuHelper` | Igual, más `Perfil` y `PerfilOpcion` |
| `VariablesWeb` (gUsuario, gOpciones en sesión) | `SesionUsuario` y atributos de `HttpSession`; sin clase request-scoped adicional |
| Filtros y páginas de error 500/404 | `HandlerInterceptor` de sesión/permisos + `@ControllerAdvice` + páginas 500/404 |
| log4net | Log de la plataforma (SLF4J + Logback) |
| `web.config` | `application.properties` (fuera del repo: `application-local.properties`) |
| `EncriptacionHelper` (Rfc2898DeriveBytes, llave en el código) | `HashHelper` — hash de un solo sentido con salt, sin llave en el código |
| Menú con `TagBuilder` recursivo | `MenuHelper` con Thymeleaf (fragmento recursivo) |
| `ExceptionFilterAtributes` | `ManejadorExcepciones` (`@ControllerAdvice`) |
| Web API `ApiUsuario` + cliente por HttpClient | **Fuera de alcance** (decisión D‑P3 / CHG‑06) |

### 6.3 Patrones de diseño (D9)

**Patrones contrastados con el código (v1.3)**

| Patrón | Dónde | Problema que resuelve |
|--------|-------|----------------------|
| **Capas + MVC** | Toda la aplicación | Separa pantalla, reglas y datos |
| **Fachada** (Semana 12) | Cada clase LN es la puerta de entrada de su módulo. `PedidoLN.registrar()` coordina validación, viabilidad, código, guardado y auditoría | El controlador hace una sola llamada y no conoce las clases internas |
| **Template Method** | `ReporteBase.generar` es `final`; arma columnas, indicadores y filas, escribe el formato y registra historial/auditoría. Las cuatro subclases aportan `codigo()` y `titulo()` | El flujo se comparte; los cálculos se delegan a Strategy, no a métodos `consultar/calcular` sobreescritos |
| **Strategy** | `CalculoReporte` y sus cuatro implementaciones; `EstrategiaFormato` y Pantalla/PDF/Excel | Los algoritmos y formatos se intercambian mediante interfaces. `FormatoSalida` es una entidad de catálogo, no la interfaz de estrategia |
| **Fábricas / registro** | `FabricaReportes.porCodigo` selecciona beans de `List<ReporteBase>`; `FabricaEstadoPedido.de` resuelve estados | Encapsulan selección de objetos. No existe `FabricaFormatos`: `ReporteLN.resolverFormato/crear` contiene la selección. No es Factory Method GoF con creadores redefinidos por subclases |
| **Notificación por interfaz; Adapter parcial** | `NotificadorOrdenCompra` y `NotificadorArchivo` guardan PDF y mensaje local | Desacopla transporte y negocio, pero no envuelve un servicio de correo con interfaz incompatible. No se acredita un Adapter GoF completo ni envío SMTP |
| **Singleton administrado** | Bean `@Component ParametrosNegocio`, cargado con `@PostConstruct` | Una instancia por contexto Spring; no singleton GoF con constructor privado y acceso estático. Cambios en BD requieren recarga o reinicio |

Reportes × formatos realizan la intención de **Bridge**: tipos de reporte y formatos evolucionan por separado. La implementación pasa `EstrategiaFormato` a `generar`, en vez de conservar el implementador como atributo; se documenta esa variante y su relación con Strategy. La creación de formatos sigue centralizada en `ReporteLN`, por lo que agregar uno exige modificar ese punto: OCP no es absoluto.

**Estado y alternativas no implementadas**

| Patrón | Dónde | Alternativa mínima |
|--------|-------|-------------------|
| **State — implementado** | `EstadoPedido`, cinco estados concretos y `FabricaEstadoPedido`; `Pedido.estado` almacena el código | La fábrica valida transiciones; condiciones como el adelanto se verifican en LN |
| **Observer — propuesto** | Sería apropiado con varios suscriptores de alertas | Hoy se consultan indicadores o devuelven mensajes; no existen sujetos/suscriptores ni `ServicioAlertas` |

**Evaluados y descartados**

| Patrón | Motivo |
|--------|--------|
| Factoría Abstracta | No hay familias de objetos intercambiables (una sola plataforma, una sola BD) |
| Prototipo | Solo serviría para copiar fichas técnicas del portafolio (flujo alterno 4.1 del CUN). Hoy no hay caso de uso |
| Singleton para la conexión | El pool de conexiones ya lo administra la plataforma |
| Composite | La jerarquía de opciones de menú no demuestra por sí sola Component/Leaf/Composite con operación uniforme; no se declara implementado |
| Command | No se necesita en esta versión una cola de órdenes ni deshacer/rehacer; tener controladores o acciones POST no constituye el patrón |

El catálogo GoF se analiza como repertorio de decisiones, no como obligación de usar los 23 patrones. Builder, Decorator, Proxy, Flyweight, Chain of Responsibility, Interpreter, Iterator, Mediator, Memento y Visitor no tienen implementación de dominio acreditada; sus posibilidades y límites se registran en el Anexo E. El uso interno de patrones por Java/Spring no se presenta como implementación propia.

### 6.4 SOLID aplicado (Semana 6)

| Principio | Cómo se cumple |
|-----------|----------------|
| **SRP** | Controlador: atender la petición. LN: reglas. DAO: SQL. Entidad: datos y validaciones propias. En reportes se separa calcular, dar formato y auditar |
| **OCP** | Cálculos y reportes admiten extensiones por clases; registrar un nuevo formato aún obliga a modificar `ReporteLN.crear` |
| **LSP** | Subclases de `ReporteBase` cumplen `codigo/titulo` y comparten `generar`; los DAO también heredan de `DaoBase`. Las pruebas existentes son ejemplos, no una prueba exhaustiva del contrato de sustitución |
| **ISP** | Interfaces especializadas `CalculoReporte`, `EstrategiaFormato`, `NotificadorOrdenCompra` y DAO por entidad. No existe una interfaz de solo lectura `ConsultaPedido`: los controladores de consulta usan `PedidoLN` |
| **DIP** | DAO por interfaz e inyección por constructor; `OrdenCompraLN` recibe `NotificadorOrdenCompra`. Hay dependencias concretas como `AuditoriaHelper` y `GeneradorOrdenCompraPdf`, por lo que la aplicación es parcial |

---

## 7. Vista física (D2) y seguridad (D8)

### 7.1 Despliegue

| Nodo | Contenido | SO |
|------|-----------|-----|
| Servidor de aplicación | La aplicación SIGPT (un solo `.jar`) | Linux Ubuntu Server LTS |
| Servidor de base de datos | MySQL 8 (puede ser la misma máquina al inicio y separarse después) | Linux Ubuntu Server LTS |
| PC de oficina | Navegador: Jefes, Logística, Gerencia | Windows 10/11 64 bits |
| Terminal táctil de planta (kiosko) | Navegador restringido al SIGPT: Operario, Supervisor, Almacén | Windows 10/11 64 bits |
| Usuarios externos | Navegador a través de VPN certificada: Cliente, Proveedor | Navegador HTML5 |
| Respaldo externo | Copia diaria de BD y configuración | Almacenamiento externo (RC7) |

### 7.2 Módulos de red

- **Intranet cerrada (LAN)** para el acceso interno; **VPN certificada** como único acceso externo (Restricciones F1 p.24).
- **Kiosko**: los terminales de planta restringen el navegador al SIGPT (es una medida de infraestructura, no de la aplicación).
- **WiFi industrial con repetidores** por la interferencia electromagnética de la maquinaria (dependencia asumida, F1 p.22).
- **UPS** en sala técnica con aire acondicionado, 5–40 °C, 500 GB mínimo (F1 p.27).
- **Respaldo diario automático** de BD y configuración en ubicación externa + **prueba periódica de restauración** (RC7).

### 7.3 Seguridad (OWASP Top 10 — RDS5)

| Riesgo OWASP | Control aplicado |
|---|---|
| A01 Control de acceso roto | Menú y permisos por perfil; **filtro que revisa en cada petición** que la URL pedida esté entre las opciones del perfil (ocultar la opción no basta) |
| A02 Fallas criptográficas | PBKDF2-HMAC-SHA256 con salt; secretos configurables externamente. HTTPS y cifrado de conexión JDBC son pendientes de infraestructura; la configuración de desarrollo usa HTTP y `useSSL=false` |
| A03 Inyección | SQL parametrizado en todos los DAO; Thymeleaf escapa por defecto; validación de entradas en controladores |
| A04 Diseño inseguro | Reglas concentradas en LN y transacciones locales de DAO. Falta atomicidad de operaciones que coordinan varios DAO (§5.4) |
| A05 Configuración insegura | `customErrors` equivalent (páginas 500/404 propias), sin detalle técnico al usuario, stack trace solo en el log |
| A07 Fallas de autenticación | 3 intentos → bloqueo temporal; cierre de sesión por inactividad (15 min); la sesión no transporta la clave |
| A08 Fallas de integridad | CI construye el JAR; control de sesión/ruta no acredita integridad de dependencias ni protección CSRF |
| A09 Registro y monitoreo deficiencies | `RegistroAuditoria` (usuario + fecha/hora) en todas las operaciones críticas + log de aplicación |
| A10 SSRF | No aplica (no hay integraciones salientes más allá del correo interno) |

**Alcance de seguridad:** revisión estática, no pentest ni certificación OWASP. Los perfiles de consulta se restringen por rutas/opciones, no por interfaces LN de solo lectura. `ConsultaClienteController` vincula cuenta y cliente por igualdad de nombres; no hay FK de cuenta externa a cliente. La autorización de objetos, CSRF, rotación de identificador de sesión y métodos HTTP debe revisarse antes de producción; `LoginController` reutiliza `HttpSession` y logout se expone por GET. Véase `cierre-tecnico.md`.

---

## 8. Vista de interfaz de usuario (D5, Semana 9)

Se utilizan `layout.html` para la aplicación y `layoutLogin.html` para acceso; **no son plantillas independientes de oficina y planta**. La pantalla `planta/avance.html` adapta controles para uso táctil sobre los servicios de negocio comunes. Las **26 plantillas** incluyen layouts y error; la suite histórica refiere render de 24 pantallas, no 24 archivos totales.

| | Oficina | Planta táctil |
|--|---------|---------------|
| Usuarios | Jefes, Logística, Gerencia, Cliente, Proveedor | Operario, Supervisor, Almacén |
| Diseño | Menú lateral, filtros, formularios y tableros | Controles ampliados y entrada numérica en avance; la meta de 3 toques no está medida |
| Casos de uso | EF‑1001‑3, 4, 5, 8 | EF‑1001‑6, 7 |

### 8.1 Pantallas según los wireframes (F2)

| Pantalla | Campos definidos | Origen |
|---|---|---|
| Iniciar sesión | usuario, contraseña | F2 p.9 — **wireframe es un placeholder ("Opción no habilitada"): hay que diseñarla** |
| Bandeja de pedidos + ficha técnica | código de pedido, cliente, tipo de hilado, gramaje m², color Pantone, composición, metros, fecha de entrega, estado | F2 p.12 |
| Bandeja de clientes + formulario | código, razón social, RUC/Tax ID, país, contacto, correo/teléfono, estado | F2 p.15 y p.29 (editar) |
| Formulario de insumo | código proveedor, insumo, tipo, cantidad/unidad, stock mínimo, MSDS (adjuntar), estado | F2 p.18 |
| Tablero de asignación | OP, fecha, operario, máquina, turno, fecha, meta de metros; leyenda "asignado / disponible / bloqueado por R‑Turno (16 h)" | F2 p.21 |
| Terminal de avance | OP, operario, máquina, turno, barra de avance, metros producidos, merma, observaciones, pie "Meta X m · Consolidado conforme Y m · Merma reprocesada Z m", botón "Parte diario y cierre de lote" bloqueado < 100 % | F2 p.25 |
| Formulario de reportes | tipo de reporte, filtros (rango de fechas, cliente, operario, máquina), botón "Generar Reporte", tablero semaforizado | F2 p.27 |

### 8.2 Heurísticas de Nielsen aplicadas de forma concreta

- **Visibilidad del estado:** barra de progreso del pedido, semáforo en el tablero, confirmación tras cada registro.
- **Lenguaje del usuario:** lote, telar, merma, turno. Nada de términos técnicos.
- **Prevención de errores:** listas prefiltradas de turno y máquina, selector de fecha, aviso inmediato si el metraje es menor a 1 000 m.
- **Reconocer antes que recordar:** el operario ve solo su orden asignada; no escribe códigos.
- **Consistencia:** layout/estilos compartidos y colores de estado centralizados; revisar orden y nombre de botones durante validación UX.
- **Mensajes de error útiles:** los que ya define la especificación, con qué falta y cómo corregirlo.

### 8.3 Validación de UX pendiente

Los wireframes proceden de F2; las plantillas HTML son la implementación, no evidencia de pruebas con usuarios. No se adjuntan sesiones realizadas con supervisores, métricas de eficacia/eficiencia/satisfacción ni auditoría WCAG. El Anexo E detalla un protocolo propuesto con tareas, medidas y criterios de aceptación. No se inventan participantes ni resultados. Las heurísticas anteriores son decisiones de diseño observables, no una certificación de usabilidad.

---

## 9. Proceso de construcción, calidad y despliegue

### 9.1 Roadmap por sprints (Scrum, 2 semanas — RDS2)

| Sprint | Entregable | Depende de |
|--------|------------|------------|
| **S1** | Arquitectura base + seguridad (login, perfiles, menú por perfil, filtros, auditoría). Equivalente al laboratorio del curso, en el stack elegido | — |
| **S2** | Clientes + Pedido con sus estados (State), RD1 y RD2, cotización, adelanto y tipo de cambio (CHG‑02) | S1 |
| **S3** | Planta: asignación, avance, calidad (RD3, RD7, R‑Varianza, merma), Parte Diario | S2 (necesita pedido "En Producción") |
| **S4** | Abastecimiento: RFQ, orden de compra, kardex, MSDS, RD4, R‑Stock | S3 |
| **S5** | Reportes gerenciales (4), tablero, exportación PDF/Excel, auditoría | S4 |

> **Decisión D‑P2 (resuelta):** el alcance aprobado es la **implementación de los 7 casos de uso completos** (EF‑1001‑2 a EF‑1001‑8). Los cinco sprints son el orden de construcción, no un recorte de alcance. El despacho permanece fuera de alcance (D‑P4).

### 9.2 Integración continua (RDS3 — GitHub Actions)

El workflow real se activa en push/PR a `main` y `master`, y manualmente. Configura JDK 17 y un servicio MySQL 8, aplica esquema/semilla, ejecuta `mvn -B -ntp clean verify`, comprueba la presencia de dos definiciones de tablas y publica informes; en `main` publica el JAR como artefacto. **No ejecuta Checkstyle, comparación exhaustiva de entidades/DDL, publicación de imagen ni despliegue automático**.

### 9.3 Plan de pruebas (RDS6)

| Tipo | Alcance | Herramienta |
|---|---|---|
| Unitarias existentes | Reglas seleccionadas de pedidos, planta, insumos, kardex, reportes y seguridad; DAO simulados | JUnit 5 + Mockito; no hay suite exhaustiva de RD1–RD8 ni adjudicación |
| Integración existente | Contexto Spring/MySQL, render, filtros reales de pedidos/reportes y consulta SQL | SpringBootTest + MockMvc + MySQL; no usa Testcontainers |
| Integración pendiente | Rollback entre varios DAO, concurrencia, trazabilidad integral y todas las FK/cascadas | Requiere una suite específica; no se acredita por cargar el esquema |
| Carga registrada | Tabla histórica de 600 solicitudes locales en `cierre-tecnico.md`; planes JMeter/Python disponibles | No reejecutada en v1.3; sin archivos crudos JTL/JSON adjuntos |
| Seguridad parcial | Pruebas de hash, login y permisos; checklist estático | Sin pentest ni análisis de dependencias acreditado |
| Aceptación pendiente | Tareas con usuarios finales y validación táctil | Protocolo propuesto en Anexo E; sin resultados |

Los informes conservados suman **148 casos en 19 suites**, todos sin fallo/error/omisión. La cifra es de casos ejecutados (incluidas parametrizaciones), no de métodos `@Test`. La actualización documental no ejecuta `mvn verify`, ya que las pruebas de integración consultan y pueden modificar la base de datos de prueba.

### 9.4 Documentación a entregar

| Documento | Contenido |
|---|---|
| Documento de arquitectura | Este documento (vistas 4+1) |
| Diagramas | Contexto, casos de uso (sistema), clases por módulo, paquetes, estados del pedido, secuencia (3 procesos), componentes, despliegue, ERD |
| Manuales | Manual de usuario por perfil (oficina y planta), manual de despliegue e instalación, manual de administrador (respaldo, parámetros, perfiles) |
| Registro de cambios | Bitácora `CHG-NNNN` (§12) |

---

## 10. Trazabilidad

### 10.1 Regla → clase → tabla → pantalla → prueba

| Regla | Clase LN | Tabla(s) | Pantalla | Prueba automatizada |
|---|---|---|---|---|
| RD1 mínimo 1 000 m | `PedidoLN.registrar` | `pedido`, `ficha_tecnica` | Nuevo pedido | `PedidoLNTest.rechazaPedidoPorDebajoDelMetrajeMinimo` |
| RD2 adelanto ≥ 40 % | `CotizacionLN.registrarAdelanto` | `cotizacion`, `adelanto`, `orden_produccion` | Cotizaciones | `CotizacionLNTest.adelantoSuficienteHabilitaProduccion`, `adelantoInsuficienteNoHabilitaProduccion` |
| RD3 máx. 16 h | `AsignacionLN.asignar` | `asignacion`, `turno` | Asignación | `AsignacionLNTest.bloqueaAsignacionQueSuperaLasDieciseisHoras`; no cubre continuidad entre fechas |
| RD4 consumo | `KardexLN.alertaVarianzaConsumo` | `movimiento_kardex`, `orden_produccion_insumo` | Kardex | `KardexLNTest.alertaVarianzaDeConsumo`, `noAlertaVarianzaDentroDelUmbral` |
| RD5 MSDS | `InsumoLN.registrar` | `insumo` | Insumos | `InsumoLNTest.rechazaQuimicoSinMsds`, `rechazaTinteSinMsds`; no valida contenido de un archivo |
| RD6 trazabilidad integral | Entidades y DAO de lote/insumo; operación integral no acreditada | `lote_insumo`, `lote`, `movimiento_kardex` | Sin reporte integral acreditado | **Pendiente:** no existe `TrazabilidadLoteTest` |
| RD7 color | `CalidadLN.inspeccionar` | `inspeccion_calidad`, `ficha_tecnica` | Calidad | `CalidadLNTest.loteConformeConsolidaElProgreso`, `loteNoConformeSeRegistraComoMerma` |
| RD8 ficha y exportación | `CalidadLN` cubre consolidado conforme; despacho excluido | `pedido`, `lote` | Calidad / parte diario | `CalidadLNTest.parteDiarioRequiereCienPorCiento` es evidencia parcial, no prueba de despacho |
| R-Varianza de avance | `AvanceLN.registrar` | `registro_avance`, `maquina` | Avance | `AvanceLNTest.alertaPorBajaProductividad` |
| R-Merma | `CalidadLN.inspeccionar` | `lote`, `orden_produccion` | Calidad | `CalidadLNTest.loteNoConformeSeRegistraComoMerma` |
| R-Stock mínimo | `InsumoLN.alertasStockMinimo` | `insumo` | Insumos / kardex | Sin prueba unitaria específica identificada |
| RC8 auditoría | `AuditoriaHelper`, invocado por LN | `registro_auditoria` | Sin pantalla dedicada | `SeguridadLNTest.registraAuditoriaDeIntentosFallidos`; verificaciones con mock en suites LN. No existe `AuditoriaHelperTest` |
| Login y bloqueo | `SeguridadLN.autenticar` | `usuario` | Login | `SeguridadLNTest.bloqueaCuentaAlSuperarIntentos`, `noAutenticaCuentaBloqueada` |
| Sesión 15 min | `LoginController`, configuración servlet | Sesión HTTP | Login / rutas protegidas | Configuración observada; sin prueba temporal de expiración de 15 minutos |

Cada nombre de prueba citado corresponde a un método real. La presencia de una prueba aislada no acredita todos los criterios de una regla ni cobertura exhaustiva de un caso de uso.

### 10.2 Matriz de trazabilidad negocio → sistema → módulo

| CUN | Caso de uso del sistema | Módulo | Pantalla |
|---|---|---|---|
| Atención al Cliente | EF‑1001‑3 Registrar Pedido Textil | pedidos | Bandeja de pedidos |
| Atención al Cliente | EF‑1001‑4 Registrar Clientes | pedidos | Bandeja de clientes |
| Atención al Cliente | EF‑1001‑8 Generar Reportes Gerenciales | reportes | Formulario de reportes |
| Gestión de Materias Primas | EF‑1001‑5 Gestionar Proveedores e Insumos | abastecimiento | Bandeja de proveedores / insumos / Kardex |
| Gestión de Tareas de Operarios | EF‑1001‑6 Asignar Operarios y Maquinaria | planta | Tablero de asignación |
| Gestión de Tareas de Operarios | EF‑1001‑7 Registrar Avance y Calidad | planta | Terminal táctil |
| Transversal | EF‑1001‑2 Iniciar Sesión | seguridad | Iniciar sesión |

---

## 11. Lo que no se usa, a propósito

| Descartado | Razón |
|---|---|
| Microservicios y colas en producción | Complejidad operativa innecesaria para el alcance. La CI sí usa un contenedor MySQL como infraestructura de pruebas |
| Eventos / asíncrono | Las alertas se resuelven dentro de la misma aplicación con un patrón de diseño, sin mensajería |
| Frontend separado (SPA) y API REST | Con vistas en servidor alcanza; la API tipo Web API del laboratorio queda para cuando haya integraciones (SUNAT, contabilidad). Decisión D‑P3 / CHG‑06 |
| ORM (Hibernate/JPA) | Agrega conceptos no vistos; JDBC con DAO es lo que ya se practicó |
| Framework de seguridad completo | Oculta justo la parte que hay que diseñar (autenticación, sesión, permisos por perfil) |
| Procedimientos almacenados | Las reglas quedan en un solo lugar (capa de negocio); los DAO solo hacen altas, cambios y consultas |
| Modo sin conexión en terminales | Fuera de alcance; contingencia: registro manual en paralelo (EF‑1001‑10) |
| Nube | Restricción de intranet cerrada. Único uso externo: la copia diaria de respaldo (RC7) |
| Herencia para perfiles y tipos de máquina | No hay comportamientos específicos que la justifiquen; usar datos evita jerarquías artificiales, sin afirmar que toda herencia de perfiles violaría LSP |
| Despacho y exportación | Fuera de alcance de esta fase (decisión D‑P4 / CHG‑05). El pedido cierra en Terminado; el CUN lo define pero ningún caso de uso del sistema lo formaliza |
| Enumeración de tipos en Java para reglas | Los umbrales viven en la tabla `parametro` (tabla de parámetros), no en el código |

---

## 12. Solicitudes de cambio y pendientes

### 12.1 Solicitudes de cambio (GC‑1005)

| Código | Descripción | Estado | Impacto |
|---|---|---|---|
| **CHG‑01** | Cambiar Spring Boot 3.x a 4.x | **ANULADO** según registro local | Se mantiene 3.5.16 fijado en `pom.xml`; soporte y vulnerabilidades no verificados en esta revisión |
| **CHG‑02** | Incorporar tipo de cambio y moneda (USD/PEN) para valorización de pedidos de exportación | **Aprobada** (D‑P5) | Tabla `tipo_cambio` + campos `moneda` en `cotizacion` y `orden_compra` + parámetro `MONEDA_PREDETERMINADA` |
| **CHG‑03** | Separar las dos reglas del 15 % (R‑Varianza de avance vs. RD4 de consumo) en reglas independientes con umbrales separados | **Aprobada** (implícita en §2.3) | Dos métodos distintos en `AvanceLN` y `KardexLN`; dos parámetros (`VARIANZA_MAXIMA_AVANCE_PORCENTAJE`, `VARIANZA_MAXIMA_CONSUMO_PORCENTAJE`) |
| **CHG‑04** | Corregir la Matriz de Accesos: el acceso a "Generar Reportes Gerenciales" queda en Jefe de Producción y Gerencia General (EF‑1001‑8) | **Aprobada** (D‑P1) | Elimina el tercer "X" de la fila; semilla de `perfil_opcion` y filtro de permisos |
| **CHG‑05** | Declarar el **despacho y la exportación fuera del alcance** de esta fase; el pedido cierra en estado Terminado | **Aprobada** (D‑P4) | Sin `guia_despacho` ni `contenedor`; sin transición `Terminado → Despachado` |
| **CHG‑06** | Declarar que la entrega es **solo MVC**, sin Web API (la API queda para integraciones futuras) | **Aprobada** (D‑P3) | Sin proyecto adicional ni contrato HTTP; coherente con D5, D7 y §11 |
| **CHG-07** | La exportacion de pedidos se entrega en **CSV y Excel (formato HTML)** en lugar de PDF y XLSX nativo | **Aprobada** (D-P8) | Se evita sumar dependencias binarias (OpenPDF, Apache POI); el PDF se resuelve en el entregable 3, donde ya hace falta para la orden de compra |
| **CHG-08** | Las acciones de una pantalla (guardar, consultar, anular, exportar) se autorizan como **subrutas de la opcion de menu** correspondiente | **Aprobada** (D-P9) | El filtro de permisos acepta la ruta exacta de la opcion y sus subrutas; sin esto ninguna accion POST seria accesible |
| **CHG-09** | **Todas las operaciones de E2 dejan traza** en `registro_auditoria` (modulos PEDIDOS y PLANTA) | **Aprobada** (D-P10) | Objetivo de auditoría mediante llamadas LN; no certifica cobertura exhaustiva de OWASP A09/RC8 |
| **CHG-10** | La **Orden de Compra se entrega en PDF** (OpenPDF) y se envia al proveedor mediante un **adaptador** de notificacion | **Aprobada** (decision del equipo en E3) | Se agrega OpenPDF 2.0.3 (MPL/LGPL); la interfaz `NotificadorOrdenCompra` permite cambiar el transporte sin tocar el dominio |
| **CHG-11** | La **exportacion de reportes** vive bajo la URL de cada reporte (`/reportes/<reporte>/exportar`) | **Aprobada** (decision del equipo en E3) | El filtro de permisos solo autoriza la opcion de menu y sus subrutas; la ruta general `/reportes/exportar` quedaba fuera del permiso y devolvia 403 |
| **CHG-12** | La **revision OWASP**, el **plan JMeter** y el **instructivo de despliegue** se documentan en el cierre tecnico | **Aprobada** (decision del equipo en E3) | `docs/cierre-tecnico.md`, `docs/pruebas-carga/plan-carga-sigpt.jmx` y `scripts/prueba-carga.py` |

> Los estados «Aprobada» son los consignados por el equipo en esta bitácora. No se adjuntan actas del CCB ni exportación de tablero externo; no se certifica una aprobación externa. Esta actualización editorial v1.3 no cambia requisitos ni código.

### 12.2 Inconsistencias entre los documentos base

| # | Hallazgo | Propuesta |
|---|----------|-----------|
| 1 | EF‑1001‑5 se usa para "Registrar Insumos" (F2 p.16) y para "Editar Cliente" (F2 p.29); en F1 p.67 es "Gestionar Proveedores e Insumos" | Renumerar. "Editar Cliente" pasa a ser parte de EF‑1001‑4 |
| 2 | F2 p.16 desarrolla EF‑1001‑5 solo como "Registrar Insumos"; F1 p.67 tiene el flujo completo (RFQ → orden de compra → recepción) | Prima F1 |
| 3 | "Consultar Estado de Pedido" aparece en la Matriz de Accesos (Anexo 2) sin especificación propia | Especificarlo o tratarlo como consulta de solo lectura dentro de EF‑1001‑3 |
| 4 | La Matriz de Accesos da acceso a Reportes a 3 perfiles; EF‑1001‑8 solo nombra 2 | **Resuelto (CHG‑04)**: quedan Jefe de Producción y Gerencia General |
| 5 | Dos reglas distintas con el umbral 15 % | **Resuelto (CHG‑03)**: se separan en R‑Varianza (avance) y RD4 (consumo), con umbrales separados |
| 6 | El pedido "genera el código de Orden de Producción" al registrarse, pero la orden interna solo puede emitirse con el 40 % | Código de pedido al registrar; orden interna al pasar a "En Producción" (asumido en §3.6) |
| 7 | La avería "notifica a Mantenimiento", pero Mantenimiento no es actor del sistema (sí es trabajador en F1 p.31) | Registrar la incidencia y cambiar el estado de la máquina a `mantenimiento`; la notificación queda como aviso al Supervisor |
| 8 | El despacho existe en el CUN (F1 p.36, p.23) pero ningún caso de uso mueve el pedido a "Despachado"; además el MN dice "Terminado" y la EF "Despachado" | **Resuelto (CHG‑05)**: el despacho queda **fuera del alcance** de esta fase y se documenta (§11) |
| 9 | RDS1 fija Spring Boot 3.x; el registro anterior hacía afirmaciones de soporte no comprobadas | CHG‑01 anulado; contrastar soporte oficial antes de producción |
| 10 | Títulos de casos de uso difieren entre F1 y F2 ("Registrar Pedido Textil" vs. "Gestionar Pedido Textil"; "Registrar Clientes" vs. "Gestionar Clientes") | Unificar el título en F2 (cambio editorial) |
| 11 | La numeración EF tiene huecos (no existe EF‑1001‑11) y duplica el 5 | Renumerar en la próxima versión del documento de requisitos |

### 12.3 Decisiones tomadas (cerradas el 12/11/2026, ampliadas en E2)

| Id | Decisión | Resolución | Consecuencia en el diseño |
|---|---|---|---|
| **D‑P1** | Acceso a Reportes Gerenciales | **Solo Jefe de Producción y Gerencia General** | CHG‑04; semilla de `perfil_opcion`; filtro de permisos |
| **D‑P2** | Alcance de la entrega | **Los 7 casos de uso completos** | Roadmap S1–S5 completo; despacho sigue fuera (D‑P4) |
| **D‑P3** | Web API | **No; solo MVC por ahora** | CHG‑06; sin proyecto adicional ni despliegue extra |
| **D‑P4** | Despacho y exportación | **Fuera del alcance, documentado** | CHG‑05; el pedido cierra en Terminado |
| **D‑P5** | Tipo de cambio y moneda | **Sí, con tabla `tipo_cambio`** | CHG‑02; da sentido al "valor pactado" del 40 % (RD2) |
| **D‑P6** | Puntaje "Experiencia del equipo" | **Se deja 4 y se anota como supuesto** | La matriz de plataforma (4.30 vs 2.75) no cambia; se declara el supuesto en la sustentación |
| **D‑P7** | Gestión de las decisiones del profesor | **Se asumen las opciones recomendadas y se avanza** | Decisión local, no aprobación del docente; desviaciones en CHG‑01..CHG‑06 (§12.1) |
| **D-P8** | Formato de exportacion de pedidos | **CSV y Excel (HTML)**; el PDF pasa a E3 | CHG-07; `ExportadorTabla` sin dependencias externas |
| **D-P9** | Permisos de las acciones de pantalla | **Subruta de la opcion de menu** | CHG-08; `MenuHelper.tieneAcceso` acepta la ruta y sus subrutas |
| **D-P10** | Auditoria de las operaciones de E2 | **Objetivo: todas las operaciones críticas** | CHG-09; llamadas LN con usuario/entidad/detalle, sin prueba exhaustiva |
| **D-P11** | PDF de la orden de compra | **Si, con OpenPDF** | CHG-10; `GeneradorOrdenCompraPdf` y el adaptador `NotificadorOrdenCompra` |
| **D-P12** | Pruebas de carga | **Plan JMeter + script propio en Python** | CHG-12; ambos miden el RNF01 (respuesta menor a 2 s) |
| **D-P13** | Envio al proveedor | **Adaptador con implementacion por defecto en archivo** | CHG-10; sustituirlo por SMTP es entregar otra implementacion de la misma interfaz |

### 12.4 Supuestos declarados

| # | Supuesto | Verificación |
|---|----------|--------------|
| 1 | El profesor acepta la entrega en **Java 17 + Spring Boot + MySQL 8** (evidencia: F1 p.10, RDS1, EF‑1001‑13) | Confirmar en la sustentación; si exige .NET, se aplica el plan B del §12.2 del `.md` (cambia solo la sección 4.2 de la plataforma) |
| 2 | La versión fijada es adecuada para la entrega académica | Pendiente revisar soporte oficial y dependencias; no se programa migración automática |
| 3 | El equipo tiene experiencia en Java suficiente para el puntaje 4 de la matriz | Ajustar si la realidad del equipo difiere; no altera la decisión |
| 4 | El puntaje "deshabilitada por perfil" de la Matriz de Accesos era un error de redacción y corresponde al Supervisor | CHG‑04 lo formaliza |
| 5 | El hash usa PBKDF2-HMAC-SHA256, salt y 210 000 iteraciones | Código de `HashHelper` y `HashHelperTest`; parámetros criptográficos a reevaluar para producción, sin certificación OWASP global |
| 6 | La cuenta externa se vincula a cliente por coincidencia de nombres | Supuesto explícito en `ConsultaClienteController`; falta vínculo persistente y revisión de autorización por objeto |
| 7 | VPN, kiosko, HTTPS, respaldo y restauración estarán disponibles en destino | Diseño objetivo; no se adjuntan configuración de infraestructura ni actas de restauración o disponibilidad |

### 12.5 Lo que queda por confirmar con el profesor (no bloquea el avance)

1. Confirmar la **entrega en Java** (o, en su defecto, la decisión de rehacer la capa de presentación en .NET).
2. **Aprobar formally** los CHG‑01 a CHG‑06 por el CCB (etapa 3 del proceso GC‑1005).
3. Validar las interfaces táctiles ya construidas con supervisores y operarios; registrar resultados mediante el protocolo del Anexo E.

---

## 13. Anexo — Catálogo de diagramas

| Vista | Diagramas | Herramienta |
|---|---|---|
| Escenarios | Contexto y casos de uso: dos PNG heredados; wireframes en F2 | Fuente externa, sin editable local original |
| Lógica | Paquetes y cuatro diagramas de clases (seguridad, pedidos, abastecimiento, planta) | Mermaid + PNG; modelo resumido, no lista exhaustiva de campos |
| Procesos | Estados, tres secuencias; tres actividades y tres diagramas de roles heredados | Mermaid para estados/secuencias; PNG heredados para los CUN |
| Implementación | Componentes (11) | Mermaid + PNG |
| Física | Despliegue objetivo (12); no infraestructura desplegada acreditada | Mermaid + PNG |
| Datos | ERD resumido y DDL completo de 35 tablas; el ERD no representa todos los campos ni catálogos | Mermaid + PNG y `schema.sql` como fuente física autoritativa |
| Decisiones | Este documento + bitácora CHG-NNNN | Markdown |

El inventario original es **20 imágenes = 12 Mermaid + 8 heredadas**, no 20 fuentes Mermaid. El complemento añade diagramas documentales de objetos, actividades del sistema y patrones; no reemplaza las imágenes originales del Modelo de Negocio. Véase `docs/diagramas/README.md`.

---

## 14. Plan de entrega en 3 entregables

El proyecto se entrega en **3 entregables semanales**, no en 5 sprints de dos semanas. La
documentacion formal de proceso (manuales, bitacora de cambios, informe final) se hace
**despues** de la entrega y no computa en el plazo.

> **Nota sobre RDS2.** La propuesta inicial (§9.1) divide el trabajo en cinco bloques; este plan lo agrupa en tres entregables semanales. Son planes, no evidencia de sprints ejecutados ni ceremonias. No hay actas de planning, daily, review o retrospectiva en la carpeta. La desviación frente a las dos semanas debe reconocerse y validarse con el docente; no se declara cumplimiento pleno de Scrum ni de RUP.

### 14.1 Los tres entregables

| # | Entregable | Semana | Alcance | Demo |
|---|-----------|--------|---------|------|
| **E1** | Base + Seguridad + Diseño aplicado | 1 | `pom.xml` y estructura de 3 niveles x 5 modulos · esquema de 35 tablas + semilla · esqueleto de codigo (33 entidades, interfaces DAO, firmas LN) · **modulo de seguridad completo** · **los 12 diagramas** · plantillas de las 7 pantallas · CI en verde | "Entro con un usuario de cada perfil y veo solo mi menu" |
| **E2** | Pedidos, Clientes y Planta | 2 | EF-1001-3, EF-1001-4 (RD1, RD2, State, cotizacion, adelanto, tipo de cambio) · EF-1001-6 (RD3) · EF-1001-7 (R-Varianza, RD7, R-Merma, cierre de lote) | "Registro un pedido, lo llevo a produccion, asigno operario y registro avance con calidad" |
| **E3** | Abastecimiento, Reportes y cierre tecnico | 3 | EF-1001-5 (RD5, R-Stock, RFQ, OC en PDF + correo, Kardex con RD4) · EF-1001-8 (4 reportes, Template Method, Bridge, Estrategia) · suite de pruebas, cobertura, JMeter, OWASP | "RFQ, compra, Kardex y los 4 reportes exportados" |

### 14.2 Reparto por persona

| Persona | Rol | Semana 1 | Semana 2 | Semana 3 |
|---|---|---|---|---|
| Ushiñahua | Admin. BD y Arquitectura | Esquema, semilla, CI | Pedidos y Clientes | Abastecimiento |
| Aguirre | Analista-Desarrollador | Esqueleto de codigo | Pedidos y Clientes | Kardex |
| Arizaga | Analista-Desarrollador | Plantas y vistas | Planta: Asignacion | Reportes |
| Ventura | Project Manager | Modulo de seguridad | Planta: Avance y Calidad | Formatos e integracion |
| Ccapcha | Analista-Diseño y QA | Diagramas y checklist | Consultas transversales | Calidad, pruebas y OWASP |

### 14.3 Definicion de "Hecho" (identica para los 5 modulos)

1. La clase LN implementa la regla; no hay logica de negocio en controladores ni en DAOs.
2. Todo SQL es parametrizado; no hay concatenacion de strings.
3. Toda entidad tiene su tabla, su DAO y sus columnas de auditoria.
4. Cada vista Thymeleaf tiene control de permisos y los mensajes de error de la especificacion.
5. Cada regla del modulo tiene **un test unitario nombrado** que pasa.
6. La dependencia de DAOs es por **interfaz** (constructor), nunca `new`.
7. El modulo compila, sus tests pasan en CI, y el checklist de correspondencia esta completo.

### 14.4 Checklist de correspondencia diseno-codigo

Es el artefacto que demuestra que el diseno gobierna el codigo. 5 modulos x 7 campos = 35 filas.

| Campo | Ejemplo (modulo planta) |
|---|---|
| Requisito | RD3 - ningun operario en turnos consecutivos > 16 h |
| Clase que lo implementa | `AsignacionLN.asignar()` |
| Tabla que lo persiste | `asignacion`, `turno` |
| Pantalla | Tablero de asignacion, leyenda "bloqueado por R-Turno (16 h)" |
| Patron | Fachada (LN); no se implementa Strategy de máquina de respaldo |
| Test | `AsignacionLNTest.bloqueaAsignacionQueSuperaLasDieciseisHoras` |
| Diagrama | Diagrama de clases del modulo planta, seccion Asignacion |

### 14.5 Plan de contingencia

Si se atrasa, se sacrifica en este orden (el ultimo es el que mas duele):

1. **JMeter**: se reemplaza por medicion manual con `EXPLAIN` y tiempo de respuesta.
2. **Exportacion a PDF** de reportes: quedan Pantalla y Excel.
3. **Pruebas de integracion** contra MySQL real: solo unitarias con DAO falso.
4. **Notificación por correo real**: `NotificadorOrdenCompra` conserva su implementación local `NotificadorArchivo`.
5. **Abastecimiento completo** (RFQ y Orden de Compra): quedan insumos, MSDS y Kardex.

Nunca se sacrifican: seguridad, pedidos con RD1 y RD2, y el terminal tactil de avance.

### 14.6 Estado de avance

| Entregable | Componente | Estado | Evidencia |
|---|---|---|---|
| E1 | Esquema de base de datos | **Completo** | 35 tablas, 47 FK, 22 CHECK, 101 indices, aplicado en MySQL 8.0.46 |
| E1 | Semilla de datos | **Completo** | 8 perfiles, 31 opciones de menu, 63 permisos, 13 parametros, datos de demostracion |
| E1 | Estructura de codigo | **Completo** | 3 niveles x 5 modulos, 33 entidades, 68 clases Java |
| E1 | Modulo de seguridad | **Completo** | Login PBKDF2, bloqueo por intentos, menu por perfil desde la BD, filtro por peticion, auditoria |
| E1 | Vistas de las 7 pantallas | **Completo** | 10 plantillas Thymeleaf verificadas por render en el build |
| E1 | Diagramas 4+1 | **Completo** | 12 diagramas Mermaid exportados a PNG + 8 del Modelo de Negocio |
| E1 | Pruebas | **Completo** | 34 pruebas en verde (`mvn clean verify`) |
| E1 | Integracion continua | **Completo** | `.github/workflows/ci.yml` con `mvn clean verify` |
| E2 | ClienteDAO / ClienteLN / ClienteController | **Completo** | EF-1001-4: alta, edicion, busqueda y RUC unico (mensajes exactos de la especificacion) |
| E2 | PedidoDAO / PedidoLN / PedidoController | **Completo** | EF-1001-3: bandeja con semaforo, alta con ficha tecnica, consulta, anulacion y exportacion CSV/Excel |
| E2 | CotizacionLN y CotizacionDAO | **Completo** | Cotizacion con vigencia de 15 dias, tipo de cambio USD/PEN y adelanto verificado |
| E2 | Patron State del pedido | **Completo** | `EstadoPedido` + 5 estados + `FabricaEstadoPedido`; transiciones validas centralizadas |
| E2 | Viabilidad del pedido | **Completo** | Capacidad de telares (velocidad teorica x horas x turnos) contra el metraje del periodo |
| E2 | AsignacionLN (RD3) | **Completo** | EF-1001-6: R-Turno (16 h), maquina en mantenimiento u ocupada, orden en produccion |
| E2 | AvanceLN (R-Varianza) | **Completo** | EF-1001-7: varianza frente a la velocidad teorica, alerta de baja productividad, lote generado |
| E2 | CalidadLN (RD7, R-Merma) | **Completo** | Inspeccion contra la tolerancia de la ficha tecnica, merma sin avance, cierre de lote y parte diario |
| E2 | Auditoria | **Implementación presente** | Llamadas LN a `AuditoriaHelper`; sin prueba exhaustiva ni atomicidad global |
| E2 | Vistas | **Completo** | 13 plantillas (3 nuevas: consulta de pedido, cotizaciones y control de calidad) |
| E2 | Pruebas | **Completo** | **79 pruebas** en verde |
| E3 | ProveedorLN / InsumoLN | **Completo** | EF-1001-5: padron de proveedores y catalogo de insumos con **RD5** (MSDS) y **R-Stock** |
| E3 | CotizacionProveedorLN | **Completo** | RFQ: emision de solicitud, recepcion de cotizaciones y adjudicacion por costo-beneficio-tiempo |
| E3 | OrdenCompraLN | **Implementación presente** | Detalle, PDF OpenPDF y salida local por `NotificadorArchivo`; sin transmisión SMTP acreditada |
| E3 | KardexLN (RD4) | **Completo** | Movimientos con stock sincronizado en la misma transaccion y varianza de consumo frente al teorico |
| E3 | Reportes gerenciales (EF-1001-8) | **Completo** | 4 reportes con **Template Method**, **Bridge** y **Strategy**; 3 formatos de salida e historial en `reporte_generado` |
| E3 | Cierre tecnico | **Completo** | PDF de la OC, revision OWASP Top 10, plan JMeter y script de carga, instructivo de despliegue |
| E3 | Pruebas conservadas | **148 casos sin fallo/error/omisión** | 19 informes Surefire previos; cifra actualizada en v1.3, sin nueva ejecución |
| E3 | Pruebas de carga | **Resultado histórico declarado** | 600 peticiones, 20 usuarios, p95 global declarado 200 ms; sin muestras crudas adjuntas ni reejecución |

### 14.7 Herramientas de apoyo

| Herramienta | Uso | Como se ejecuta |
|---|---|---|
| `mermaid-cli` | Exporta los `.mmd` a PNG | `mmdc -i docs/diagramas/X.mmd -o docs/diagramas/X.png -p docs/diagramas/puppeteer.json -c docs/diagramas/mermaid-config.json -b white -s 2` |
| `pypdf` | Extrae el texto de los PDF del curso | `python -c "from pypdf import PdfReader; ..."` |
| `pytest`/`JUnit` | Pruebas | `mvn test` |

Los `.mmd` son la **fuente editable** de los diagramas; los `.png` son la version que
se inserta en el documento del curso. El tema grafico esta en
`docs/diagramas/mermaid-config.json` y se aplica a todos por igual.

### 14.8 Límites de la declaración de cierre

Los estados «Completo» del cuadro anterior identifican componentes entregados, no aceptación integral de requisitos. Las cifras de E1/E2 son hitos históricos, no conteos actuales: hay 195 archivos Java principales y 26 plantillas HTML al revisar v1.3. Permanecen sin acreditar trazabilidad integral RD6, continuidad de turnos entre días, atomicidad entre DAO, SMTP, endurecimiento de seguridad, respaldo/restauración, disponibilidad y aceptación con usuarios. El detalle y los criterios de validación están en `Complemento-Academico.md` y `cierre-tecnico.md`.
