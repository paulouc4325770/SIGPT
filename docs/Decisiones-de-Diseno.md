# SIGPT — Decisiones de diseño y contraste con la implementación

**Sistema:** Sistema Integral de Gestión de Producción Textil (SIGPT) — Textiles Andinos S.A.C.
**Base:** Modelo de Negocio, Especificación de Requerimientos (Semana 15) y Modelado final de Ing. de Requisitos.
**Versión:** 1.3 — 13/12/2026. Se conserva la justificación inicial y se corrigen afirmaciones no respaldadas por el código. El DAS §6 y `Complemento-Academico.md` detallan evidencia y límites; no se modificó la aplicación.
**Criterio:** cada decisión se apoya en un requisito de esos documentos y en un tema visto en Diseño de Software (se indica la semana). No se usa nada que no esté en el curso, en el laboratorio de n-capas o en cursos previos (POO, BD).

> Cuando el PDF de Semana 15 y el "Modelado final" no coinciden, tomo el Modelado final porque está más completo (trae entero el caso de uso de abastecimiento y los requisitos de dominio con criterio de aceptación). Las diferencias están listadas en la sección 8.

---

## 1. Resumen de decisiones

| # | Tema | Decisión |
|---|------|----------|
| D1 | Estilo arquitectónico | Monolito modular en capas (multinivel, 3 niveles), cliente-servidor web |
| D2 | Infraestructura | On-premise, dentro de la LAN de la planta |
| D3 | Lenguaje y plataforma | Java 17 + Spring Boot (solo la parte web MVC) + MySQL 8 + Maven |
| D4 | Organización del código | Los 3 niveles y capas del laboratorio; dentro de cada capa, un paquete por módulo de negocio |
| D5 | Presentación | MVC con vistas generadas en el servidor; dos familias de pantallas (oficina y planta táctil) |
| D6 | Lógica de negocio | Clases de negocio (LN) como fachada de cada módulo; ahí viven las reglas RD1–RD8 |
| D7 | Acceso a datos | Clases DAO con JDBC y SQL parametrizado, detrás de interfaces |
| D8 | Seguridad | Login propio por sesión; menú y permisos por perfil leídos de la BD |
| D9 | Patrones | Fachada, Template Method, Strategy, Bridge, fábricas/registro, singleton Spring y State. Notificación por interfaz, sin Adapter GoF completo; Observer propuesto |
| D10 | Proceso | Scrum de 2 semanas es el requisito; el plan local agrupa 3 entregables semanales. No se acreditan ceremonias. Arquitectura documentada con vistas 4+1 |

---

## 2. Qué condiciona el diseño

**Alcance funcional:** 7 casos de uso del sistema (EF-1001-2 a EF-1001-8): Login, Pedido Textil, Clientes, Proveedores e Insumos, Asignar Operarios y Maquinaria, Avance y Control de Calidad, Reportes Gerenciales. 8 actores. Fuera de alcance: contabilidad, planillas y SUNAT.

**Requisitos que más pesan en la arquitectura** (Semana 3: la arquitectura se decide por los requisitos no funcionales):

| Requisito | Qué obliga a decidir |
|-----------|----------------------|
| Restricción: intranet cerrada, acceso externo solo por VPN; proteger clientes y fórmulas de tintes (RNF02) | On-premise; nada en nube pública salvo el respaldo |
| RNF03: disponible los 3 turnos, tolerancia a fallos en terminales | Terminales sin estado propio: todo se guarda en el servidor, cualquier terminal sirve |
| RNF01: respuesta < 2 s en consultas de planta | Pocas capas físicas, consultas simples con índices, sin llamadas entre servicios |
| RNF04: táctil minimalista para operarios + web responsiva para oficina | Dos familias de vistas sobre la misma lógica |
| RNF05: modular, que permita agregar módulos | Módulos por proceso de negocio con alta cohesión y bajo acoplamiento |
| RNF06 / RDS1: Windows en terminales, servidor Linux, MySQL 8, Java 17 | Aplicación web (el terminal solo necesita navegador) |
| RNF08 + RD6: auditoría y trazabilidad de insumo a despacho | Una sola BD relacional con llaves foráneas y transacciones |
| RDS6: pruebas unitarias con JUnit | La lógica de negocio debe poder probarse sin BD → interfaces e inyección |

Prioridad MoSCoW de los propios documentos: RNF01, RNF02, RNF03 y RNF07 son obligatorios; el resto, deseables. Si hay conflicto, mandan esos cuatro.

---

## 3. Arquitectura

### 3.1 Estilo: monolito modular en capas (D1)

Una sola aplicación web desplegable, organizada en capas (presentación, negocio, datos) y dividida por dentro en módulos.

| Alternativa (Semana 3) | Por qué no |
|------------------------|-----------|
| Microservicios | Exigen descubrimiento de servicios, balanceo, trazas distribuidas y transacciones distribuidas. Somos un equipo chico, hay una sola planta y RD6 pide trazabilidad completa, que es mucho más simple con una sola BD y transacciones locales. La diapositiva misma lo dice: complejidad alta en gestión y orquestación. |
| Basada en eventos | Sirve para sistemas distribuidos y asíncronos. Aquí las alertas (stock mínimo, varianza) se resuelven dentro de la misma aplicación con un patrón de diseño, sin colas ni mensajería. |
| Monolito sin capas | Es lo más rápido al inicio, pero mezcla pantalla, reglas y SQL, y eso choca con RNF05 (mantenibilidad) y con cohesión/acoplamiento de Semana 1. |

Lo que se gana: simplicidad de desarrollo, prueba y despliegue (un solo artefacto), y comunicación eficiente entre componentes, que ayuda con RNF01. La desventaja conocida del monolito (hay que redesplegar todo ante un cambio) es aceptable para una sola planta; la división en módulos deja abierta una separación futura.

Se combina con **cliente-servidor**: el cliente es el navegador de la PC de oficina o del terminal en modo kiosko; el servidor concentra lógica y datos. Combinar estilos es válido según Semana 3.

### 3.2 Infraestructura on-premise (D2)

El Modelo de Negocio restringe el sistema a una intranet cerrada, con acceso externo solo por VPN, y ya presupuesta servidor propio, sala técnica y UPS. La nube aportaría elasticidad que una planta con usuarios fijos no necesita, y sacaría de la empresa la cartera de clientes y las fórmulas de tintes. Único uso externo: la copia diaria de respaldo (RNF07), que el documento ya permite guardar en nube o servidor secundario.

### 3.3 Niveles y capas (D4)

Se respeta la estructura del laboratorio "Menús y Seguridad en capas" (3 niveles, n capas):

```
02 FrontEnd     presentacion   controladores MVC + vistas
01 BackEnd      negocio        clases LN: reglas, estados, reportes
                datos          interfaces DAO + implementación JDBC
03 Transversal  entidades      clases del dominio
                utiles         hash de claves, log, correo, exportación
                utilesweb      filtros de sesión y permisos, armado del menú
```

**Reglas de dependencia**

- presentacion → negocio → datos. Todas pueden ver entidades y utiles.
- presentacion **no** ve datos. En el laboratorio la capa web sí podía ver AccesoDatos; aquí se prohíbe porque en Semana 3 cada capa habla solo con la inmediatamente inferior, y así ninguna pantalla puede saltarse una regla de negocio.
- negocio depende de las **interfaces** DAO, no de la implementación (DIP, Semana 6).
- entidades no depende de negocio/datos/presentación; utilidades de documentos/notificación sí usan entidades. Las LN también dependen del componente concreto `AuditoriaHelper`.

### 3.4 Módulos (D4)

Dentro de cada capa hay un paquete por módulo. La división sigue los procesos de negocio (Semana 1: los módulos se definen por la lógica del negocio), que son los tres casos de uso del negocio más dos transversales:

| Módulo | Casos de uso | Proceso de negocio |
|--------|--------------|--------------------|
| seguridad | EF-1001-2 | Transversal |
| pedidos | EF-1001-3, EF-1001-4 | Atención al Cliente |
| abastecimiento | EF-1001-5 | Gestión de Materias Primas |
| planta | EF-1001-6, EF-1001-7 | Gestión de Tareas de Operarios |
| reportes | EF-1001-8 | Transversal (solo lectura) |

La separación por módulos es organizativa, no aislamiento estricto: planta consulta DAO de pedidos y reportes consulta DAO de varios módulos. `PedidoLN` usa `CapacidadProduccionLN`. Una frontera exclusivamente LN → LN es un objetivo futuro, no una propiedad demostrada en toda la implementación. Se conserva el beneficio de separar presentación, reglas y SQL, reconociendo ese acoplamiento.

### 3.5 Vista física

| Nodo | Contenido |
|------|-----------|
| Servidor de aplicación (Linux Ubuntu) | La aplicación SIGPT (un solo .jar) |
| Servidor de BD (Linux) | MySQL 8. Puede ser la misma máquina al inicio y separarse después |
| PC de oficina (Windows 10/11) | Navegador: Jefes, Logística, Gerencia |
| Terminal táctil de planta (Windows, kiosko, WiFi) | Navegador limitado al SIGPT: Operario, Supervisor, Almacén |
| Usuarios externos (Cliente, Proveedor, Gerencia fuera de planta) | Navegador a través de la VPN |
| Respaldo externo | Copia diaria de BD y configuración |

---

## 4. Plataforma tecnológica (D3)

### 4.1 Matriz de evaluación

Semana 3 pide elegir la plataforma con una matriz de criterios ponderados y dejar la razón documentada. Los dos candidatos reales son el stack que ya fijan los requisitos y el stack del laboratorio.

| Criterio | Peso | A: Java 17 + Spring Boot + MySQL | B: C# ASP.NET MVC + SQL Server (laboratorio) |
|----------|------|:--:|:--:|
| Cumple los requisitos ya aprobados (RNF05, RNF06, RDS1) | 30 % | 5 | 1 |
| Coincide con lo practicado en el curso | 25 % | 3 | 5 |
| Experiencia del equipo | 20 % | 4 | 3 |
| Costo y encaje con servidor Linux on-premise | 15 % | 5 | 2 |
| Madurez y soporte | 10 % | 5 | 3 |
| **Total ponderado** | 100 % | **4.30** | **2.75** |

Notas sobre los puntajes:

- B saca 1 en requisitos porque obliga a cambiar RNF05, RNF06 y RDS1 por el proceso de gestión de cambios (EF-1001-15), y ASP.NET MVC como en el laboratorio corre sobre Windows, no sobre el servidor Linux pedido.
- A saca 3 y no 1 en "curso" porque los ejemplos de patrones de las clases (Adapter, Template Method, Factoría, Singleton, Prototipo) están en Java y porque la arquitectura n-capas no depende del lenguaje (ver 4.3).
- "Experiencia del equipo" es el único criterio que no sale de los documentos: el Modelado dice que el equipo tiene experiencia en Java, pero ajusten ese puntaje a su realidad.

**Decisión: opción A.** Lo que la haría cambiar: que el profesor exija entregar en .NET como el laboratorio. En ese caso el resto de este documento se mantiene igual, solo cambia la tabla 4.2 y hay que registrar el cambio de RNF05/RNF06/RDS1.

### 4.2 Stack

| Elemento | Elección | Justificación |
|----------|----------|---------------|
| Lenguaje | Java 17 | Lo fija RDS1; es orientado a objetos y es el lenguaje de los ejemplos de patrones del curso |
| Framework web | Spring Boot, usando solo MVC e inyección de dependencias | Lo fija RNF05. Hace el papel de ASP.NET MVC del laboratorio |
| Vistas | Plantillas HTML en el servidor (Thymeleaf) + Bootstrap | Equivale a las vistas Razor del laboratorio; no se necesita un frontend separado. Se puede reutilizar la plantilla AdminLTE que ya se usó |
| Base de datos | MySQL 8 (InnoDB) | Lo fija RNF06; transacciones y llaves foráneas para RD6 |
| Acceso a datos | JDBC con SQL parametrizado dentro de los DAO | Igual que las clases DA del laboratorio; solo requiere SQL de BD. Sin ORM |
| Construcción | Maven | RDS1 |
| Pruebas | JUnit 5 | RDS6 |
| Versiones | Git + GitHub con Pull Request | RDS3, RDS4 |
| Modelado | Mermaid y PNG heredados | Fuentes locales en `docs/diagramas`; no se acredita un proyecto StarUML editable |

**Versión de Spring Boot:** `pom.xml` fija **3.5.16** y Java 17; la propuesta de migrar a 4.x (CHG-01) figura anulada en el DAS. No se verifica aquí que sea la última versión ni su soporte o vulnerabilidades; evaluar dependencias y fuentes oficiales antes de producción.

### 4.3 Lo aprendido en el laboratorio se traslada directo

| Laboratorio (.NET) | SIGPT (Java) |
|--------------------|--------------|
| Solución con 01 BackEnd / 02 FrontEnd / 03 Transversal | Paquetes negocio+datos / presentacion / entidades+utiles+utilesweb |
| Controlador (UsuarioController) | Controlador MVC |
| Vista Razor + _Layout | Plantilla HTML + plantilla base |
| UsuarioLN | SeguridadLN |
| UsuarioDA + LlenarEntidad | UsuarioDAO (interfaz) + implementación JDBC |
| Tablas Usuario y Opcion, MenuHelper | Lo mismo, más Perfil |
| VariablesWeb (usuario y opciones en sesión) | Usuario y opciones en la sesión HTTP |
| Filtros y páginas de error 500/404 | Interceptor de sesión/permisos y páginas de error |
| log4net | Log estándar de la plataforma |
| web.config | Archivo de propiedades |

**Diferencias deliberadas con el laboratorio**

1. La capa web no ve la capa de datos (3.3).
2. LN no hace `new UsuarioDA()`: recibe la interfaz por constructor. Es el mismo caso del ejemplo de DIP de Semana 6 (`new EmailService()`).
3. La clave se guarda con hash de un solo sentido, no con cifrado reversible con la llave en el código.
4. La cadena de conexión y otras claves van fuera del repositorio (RDS5).
5. El menú se filtra por perfil; en el laboratorio se listaban todas las opciones.

---

## 5. Diseño detallado

### 5.1 Clases del dominio por módulo

Salen de las listas de entidades de los tres casos de uso del negocio.

| Módulo | Clases |
|--------|--------|
| seguridad | Usuario, Perfil, Opcion, RegistroAuditoria |
| pedidos | Cliente, Pedido, FichaTecnica, Cotizacion, Adelanto, OrdenProduccion |
| abastecimiento | Proveedor, Insumo, SolicitudCotizacion (RFQ), CotizacionProveedor, OrdenCompra, MovimientoKardex |
| planta | Operario, Maquina, Turno, Asignacion, RegistroAvance, Lote, InspeccionCalidad, Incidencia |
| reportes | Entidades de catálogo ReporteGerencial y FormatoSalida; comportamiento en ReporteBase y cuatro subclases |

Decisiones de modelado (Semana 5 y repaso de POO):

- **Pedido compone a FichaTecnica**: la ficha no existe sin su pedido (composición).
- **Pedido y OrdenProduccion son clases distintas**: la orden interna nace recién cuando el pedido pasa a "En Producción" (RD2).
- **Usuario no es Operario**: Usuario es la cuenta de acceso; Operario es el recurso de planta que se asigna a turnos. Se asocian, no se heredan.
- **Los perfiles son datos, no subclases**: no hay `JefeProduccion extends Usuario`. Los ocho perfiles se diferencian por sus opciones de menú (tabla), no por comportamiento. Evita herencia que no cumpliría Liskov y permite crear un perfil sin tocar código.
- **Maquina con atributo tipo (telar/teñidora) y estado**, sin subclases mientras no tengan comportamiento distinto.
- **Asignacion** es la clase que une Operario, Maquina, Turno, fecha y OrdenProduccion, con su meta de metros.
- **Turno** es una entidad de catálogo; estado de máquina y resultado de calidad son `String`, no enums Java. `Pedido.estado` también es `String`; `EstadoPedido` es una interfaz de comportamiento con cinco implementaciones.

### 5.2 Dónde vive cada regla de negocio (D6)

Todas en la capa de negocio. La pantalla solo adelanta la validación para dar respuesta rápida; la BD solo protege integridad.

| Regla | Clase responsable | Comportamiento |
|-------|-------------------|----------------|
| RD1: mínimo 1 000 m | PedidoLN al registrar | No guarda y avisa |
| RD2: adelanto ≥ 40 % | `CotizacionLN.registrarAdelanto` | Suma adelantos verificados y emite la orden cuando corresponde |
| Cotización vencida | `CotizacionLN.listarCotizaciones` / `registrarAdelanto` | Marca vencimiento y rechaza adelantos tardíos; sin revisión diaria programada |
| RD3: no más de 16 h seguidas | `AsignacionLN.asignar` | Suma horas por fecha; no acredita continuidad entre días |
| Máquina ocupada o en mantenimiento | `AsignacionLN.asignar` | Rechaza y pide otra máquina; sin selección automática de respaldo |
| Varianza > 15 % | AvanceLN al registrar avance | Genera alerta, no bloquea |
| Lote no conforme | `CalidadLN.inspeccionar` | Lote queda como Merma; el progreso no sube |
| RD5: MSDS en químicos y tintes | InsumoLN | No registra sin el archivo |
| Stock mínimo | `InsumoLN.alertasStockMinimo` | Consulta de insumos bajo mínimo y aviso visual |
| 3 intentos fallidos, sesión de 15 min | SeguridadLN / filtro web | Bloqueo temporal, cierre por inactividad |
| RNF08: usuario y hora en todo registro | Un solo punto en la capa de datos | Columnas de auditoría + tabla histórica |

Los umbrales principales viven en `parametro` y se cargan al arranque. Persisten constantes en código (sesión, turnos y pesos 60/25/15 de adjudicación). Cambiar parámetros exige reinicio o recarga, no actualización automática de los beans.

### 5.3 Patrones de diseño (D9)

Solo donde hay un problema real que el patrón resuelve; un patrón puesto a la fuerza agrega clases sin beneficio.

**Prioridad 1 — vistos en clase**

| Patrón | Dónde | Problema que resuelve |
|--------|-------|-----------------------|
| **Capas + MVC** (Semana 3, laboratorio) | Toda la aplicación | Separa pantalla, reglas y datos |
| **Fachada** (Semana 12) | Cada clase LN es la puerta de entrada de su módulo. `PedidoLN.registrar()` coordina validación, viabilidad, generación de código, guardado y auditoría | El controlador hace una sola llamada y no conoce las clases internas. Es el uso que da la clase: la fachada como punto de entrada de cada subsistema al dividir en capas |
| **Template Method** | `ReporteBase.generar` final; subclases definen `codigo/titulo` y reciben `CalculoReporte` | Flujo común de construir resultado, formatear y registrar historial |
| **Strategy** | `CalculoReporte` y `EstrategiaFormato` | Cálculos y formatos intercambiables. `FormatoSalida` es catálogo; la bandeja usa `ExportadorTabla`, no esas estrategias |
| **Fábricas/registro** | `FabricaReportes.porCodigo` y `FabricaEstadoPedido.de`; selección de formatos en `ReporteLN.crear` | Selección encapsulada; no existe `FabricaFormatos`, ni jerarquía de creadores Factory Method GoF |
| **Notificación por interfaz** | `NotificadorOrdenCompra` y `NotificadorArchivo` | Salida local PDF/mensaje; sin librería SMTP adaptada. La etiqueta Adapter se considera intención parcial, no patrón GoF completo |
| **Singleton Spring** | `ParametrosNegocio` como `@Component` | Una instancia por contexto; no constructor privado ni `getInstance` global GoF. Nada propio de usuario se guarda allí |

Reportes × formatos realizan la intención de **Bridge**: cuatro reportes y tres formatos varían por separado. Variante: el formato se pasa como parámetro de `generar`, no queda guardado como campo. Incorporar un formato todavía exige modificar `ReporteLN.crear`.

La **Estrategia** también decide qué filtros ofrece cada reporte: cada cálculo de reporte declara los criterios que aplica de verdad (cliente, operario, máquina o rango de fechas) y la pantalla dibuja solo esos controles. Así ningún filtro visible queda sin efecto y la pantalla y la exportación comparten los mismos criterios.

**State implementado y Observer propuesto**

| Patrón | Dónde | Alternativa mínima |
|--------|-------|--------------------|
| **State** | Cinco estados: Registrado, Cotizado, En Producción, Terminado, Anulado | Implementado con interfaz, clases y fábrica; despacho excluido |
| **Observer** | Posible evolución si hay varios suscriptores de alertas | No implementado: hoy se consultan indicadores o devuelven mensajes; no existe `ServicioAlertas` |

En ambos casos primero va el diagrama de estados del Pedido (Semana 7, que usa justo un Pedido como ejemplo).

**Evaluados y descartados**

| Patrón | Motivo |
|--------|--------|
| Factoría Abstracta | No hay familias de objetos intercambiables (una sola plataforma, una sola BD) |
| Prototipo | Solo serviría si entra al alcance copiar fichas técnicas del portafolio de la empresa (flujo alterno 4.1 del negocio). Hoy no hay caso de uso |
| Singleton hecho a mano para la conexión | El pool de conexiones ya lo administra la plataforma |
| Composite | Una lista jerárquica de opciones no acredita operación uniforme Component/Leaf/Composite |
| Command | No existe cola de órdenes ni historial de deshacer; no forzar el patrón |

### 5.4 SOLID aplicado (Semana 6)

| Principio | Cómo se cumple en SIGPT |
|-----------|-------------------------|
| **SRP** | Controlador: atender la petición. LN: reglas. DAO: SQL. Entidad: datos y validaciones propias. En reportes se separa calcular, dar formato y auditar: el mismo caso de `InformeDeVentas` de la clase |
| **OCP** | Extensión de reportes/cálculos por clases; selección central de formatos sigue requiriendo edición |
| **LSP** | Subclases de `ReporteBase` y DAO que heredan `DaoBase`; no se acredita validación exhaustiva de contratos |
| **ISP** | Interfaces `CalculoReporte`, `EstrategiaFormato`, `NotificadorOrdenCompra` y DAO específicos. No existe `ConsultaPedido` ni contrato LN separado de solo lectura |
| **DIP** | LN recibe DAO por interfaz y notificador por constructor; hay excepciones concretas como `AuditoriaHelper` y `GeneradorOrdenCompraPdf` |

### 5.5 Datos (D7)

- Modelo relacional con FK. La estructura `lote_insumo` existe, pero no se acredita su mantenimiento operativo ni reporte integral RD6; despacho está excluido.
- Los DAO usan sentencias parametrizadas, nunca SQL armado concatenando texto (RDS5, inyección SQL).
- Procedimientos almacenados no: el laboratorio los usa, pero aquí las reglas quedan en un solo lugar (capa de negocio) y los DAO solo hacen altas, cambios y consultas.
- Transacciones locales en DAO mediante `DaoBase.enTransaccion`, por ejemplo movimiento + stock. Las operaciones que coordinan varios DAO y auditoría no comparten una transacción LN acreditada.
- Columnas de auditoría en cada tabla y tabla histórica (RNF08).
- Archivos MSDS en carpeta del servidor; en la BD solo la ruta.
- Para RNF01: índices y filtros. No hay paginación `Pageable`; las fechas son opcionales y algunos reportes filtran en memoria. Paginación SQL y planes EXPLAIN quedan recomendados.
- Tablas de seguridad: Usuario, Perfil, Opcion y Perfil–Opcion. Es la tabla Opcion del laboratorio más el perfil, que la Matriz de Accesos (Anexo 2) pide para armar el menú.

### 5.6 Seguridad (D8)

- Autenticación propia con sesión, como en el laboratorio. No se usa un framework de seguridad aparte porque no se ha visto y oculta justo la parte que hay que diseñar.
- Al iniciar sesión se cargan en la sesión el usuario, su perfil y sus opciones; con eso se arma el menú (EF-1001-2).
- Ocultar la opción del menú no basta: un filtro revisa en **cada petición** que haya sesión y que la dirección pedida esté entre las opciones del perfil.
- Clave con hash usando una librería conocida; nunca un algoritmo propio.
- Las consultas se restringen por ruta y perfil, no mediante interfaces LN de solo lectura; revisar autorización por objeto y método HTTP antes de producción.
- Errores: páginas propias y registro en log, sin mostrar detalles técnicos al usuario.
- Lo de red (VPN, kiosko, antivirus) es de infraestructura; la aplicación no lo implementa.

### 5.7 Interfaz de usuario (D5, Semana 9)

`layout.html` y `layoutLogin.html` separan aplicación y acceso, no oficina y planta. Las vistas de avance adaptan controles para uso táctil sobre servicios comunes:

| | Oficina | Planta táctil |
|--|---------|---------------|
| Usuarios | Jefes, Logística, Gerencia, Cliente, Proveedor | Operario, Supervisor, Almacén |
| Diseño | Menú, filtros, formularios y tableros | Controles ampliados y entrada numérica; tres toques es una meta no medida |
| Casos de uso | EF-1001-3, 4, 5, 8 | EF-1001-6, 7 |

Heurísticas de Nielsen que se aplican de forma concreta:

- **Visibilidad del estado**: barra de progreso del pedido, semáforo en el tablero, confirmación tras cada registro.
- **Lenguaje del usuario**: lote, telar, merma, turno. Nada de términos técnicos.
- **Prevención de errores**: listas para turno y máquina, selector de fecha, aviso inmediato si el metraje es menor a 1 000 m.
- **Reconocer antes que recordar**: el operario ve solo su orden asignada, no escribe códigos.
- **Consistencia**: layout y estilos compartidos; revisar nombres/orden de botones en la validación UX.
- **Mensajes de error útiles**: los que ya define la especificación, con qué falta y cómo corregirlo.

Validación pendiente: no se adjuntan pruebas con usuarios ni resultados WCAG. El protocolo propuesto está en `Complemento-Academico.md`; las plantillas y pruebas de render no sustituyen una evaluación UX.

---

## 6. Lo que no se usa, a propósito

| Descartado | Razón |
|------------|-------|
| Microservicios y colas en producción | Complejidad operativa que el problema no pide; la CI sí usa un contenedor MySQL |
| Frontend separado (SPA) y API REST | Con vistas en el servidor alcanza. La API tipo Web API del laboratorio queda para cuando haya integraciones (SUNAT, contabilidad) |
| ORM | Agrega conceptos no vistos; JDBC con DAO es lo que ya se practicó |
| Framework de seguridad completo | Ver 5.6 |
| Modo sin conexión en terminales | Fuera de alcance. Contingencia: el registro manual en paralelo que ya prevé EF-1001-10 |
| Nube | Restricción de intranet cerrada |

---

## 7. Documentación y orden de construcción (D10)

**Documento de arquitectura** con las vistas de Semana 3:

| Vista | Diagramas |
|-------|-----------|
| Escenarios | Casos de uso del sistema y prototipos (ya existen) |
| Lógica | Diagrama de paquetes (capas y módulos), diagrama de clases por módulo |
| Procesos | Secuencia de Registrar Pedido, Asignar Operarios y Registrar Avance; estados del Pedido |
| Implementación | Diagrama de componentes |
| Física | Diagrama de despliegue (3.5) |
| Decisiones | Este documento |

**Orden sugerido** (Scrum, sprints de 2 semanas, índice de Semana 9):

Es el plan inicial, no un registro de sprints ejecutados. El DAS §14 agrupa estos bloques en tres entregables semanales. El Anexo E reconstruye historias, prioridades y tareas para trazabilidad académica, sin inventar estimaciones, fechas reales o actas.

1. Arquitectura base + seguridad (login, perfiles, menú): es el laboratorio llevado a Java.
2. Clientes y Pedido con sus estados.
3. Asignación y Avance/Calidad: el núcleo operativo que los requisitos piden priorizar; necesita que exista un pedido "En Producción".
4. Abastecimiento y Kardex.
5. Reportes y exportación.

---

## 8. Pendientes por confirmar

**Con el profesor**

1. Si el proyecto debe entregarse en .NET como el laboratorio (cambia solo 4.2).
2. Aceptación del alcance local de siete casos y sus límites declarados (RD6/RD8, jornadas entre días, infraestructura y SMTP).

**Inconsistencias en los documentos base** (conviene cerrarlas antes de diagramar)

| # | Hallazgo | Propuesta |
|---|----------|-----------|
| 1 | El código EF-1001-5 se usa para "Gestionar Proveedores e Insumos", "Registrar Insumos" y "Editar Cliente" | Renumerar; Editar Cliente va dentro de Gestionar Clientes |
| 2 | En el PDF, EF-1001-5 solo desarrolla "Registrar Insumos"; el Modelado final tiene el flujo completo (RFQ, orden de compra, recepción) | Tomar el del Modelado final |
| 3 | "Consultar Estado de Pedido" está en la Matriz de Accesos pero no tiene especificación | Especificarlo o tratarlo como consulta de solo lectura dentro de pedidos |
| 4 | Reportes: diferencia de perfiles | CHG-04 local: Jefe de Producción y Gerencia; no se adjunta acta externa de aprobación |
| 5 | Bajo el 15 % hay dos reglas distintas: varianza del avance contra la velocidad teórica del telar (EF-1001-7) y consumo de insumos contra el teórico (RD4) | Separarlas en dos reglas con nombre propio |
| 6 | El pedido "genera el código de Orden de Producción" al registrarse, pero la orden interna solo puede emitirse con el 40 % | Código de pedido al registrar; orden interna al pasar a En Producción (ya asumido en 5.1) |
| 7 | La avería "notifica a Mantenimiento", pero no hay actor ni caso de uso de mantenimiento (el propio Modelado lo deja como recomendación) | Por ahora solo registrar la incidencia y cambiar el estado de la máquina |
| 8 | Despacho sin caso de uso formal | CHG-05 lo excluye; termina en `TERMINADO` |
| 9 | Versión y soporte del framework | 3.5.16 fijada; CHG-01 anulado. Soporte/vulnerabilidades pendientes de comprobación |
