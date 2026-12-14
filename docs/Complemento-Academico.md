# SIGPT — Complemento académico y trazabilidad con el curso

**Versión:** 1.3 · **Fecha:** 13/12/2026 · **Destino:** Anexo E del Documento de Arquitectura en Word.

Este complemento corrige y completa la documentación, sin modificar código, requisitos originales ni datos. Usa los 24 documentos de `../Diseno de software/` como temario. Las especificaciones e historias se reconstruyen a partir de las clases y rutas existentes: no son actas de levantamiento, un backlog histórico ni requisitos aprobados retroactivamente. Los ejemplos de instancias son ficticios y no representan una consulta a la BD.

**Convenciones de evidencia:** «Observado» = existe código/artefacto local; «Parcial» = solo parte del criterio está respaldada; «Propuesto» = diseño o validación no ejecutada; «No aplicado» = tema evaluado sin implementación propia. Una prueba conservada no acredita aceptación por usuarios. La consulta del temario no obliga a copiar los ejercicios de otros dominios ni a introducir todos los patrones.

## E.1 Correspondencia de los 24 documentos del temario

La carpeta contiene **17 PPTX, 5 DOCX y 2 PDF**. Se corrige el conteo preliminar de formatos. Los temas históricos/conceptuales son marco de razonamiento; los ejercicios son referencias de aplicación, no requerimientos funcionales de SIGPT.

| N.º | Documento del curso | Aplicación o decisión en SIGPT | Evidencia y límite |
|---|---|---|---|
| 1 | 01 El Diseño Concepto General.pptx | Necesidad, alternativas, planificación y construcción | DAS §1–3; no se inventa investigación de campo |
| 2 | Fundamentos de Diseño de Software.pptx | Abstracción, modularidad, cohesión, acoplamiento y refactoring | Capas, LN/DAO, E.8; independencia entre módulos parcial |
| 3 | El Proceso del Diseño de Software - 01.pptx | Requisitos → diseño → implementación → evaluación | E.2 y matriz DAS §10; aceptación pendiente |
| 4 | El Proceso del Diseño de Software RUP-Agil -02.pptx | Contraste RUP/ágil y elección del proceso | E.2; no hay actas que acrediten Scrum o fases RUP realizadas |
| 5 | DISEÑO ARQUITECTÓNICO.pptx | Contexto, plataforma, estilos, infraestructura y vistas | DAS §3, §6, §7; decisiones con ventajas/costos |
| 6 | Ejercicios Diagramas de Contexto.pptx | Frontera y flujos de información con actores | Contexto base y E.3; SMTP/infraestructura no son integraciones activas |
| 7 | CASOS DE USO E HISTORIAS DE USUARIO Parte 1.pptx | Actores, escenarios, relaciones, HU, INVEST, slicing | E.3–E.4; especificaciones reconstruidas |
| 8 | CASOS DE USO E HISTORIAS DE USUARIO Parte 2.pptx | Especificación, clases, secuencias, backlog, prioridades, tareas, DoD y prototipos | E.3–E.5 y E.7; sin estimaciones históricas fabricadas |
| 9 | DISEÑO ORIENTADO A OBJETOS Y UML.pptx | Objetos, clases, paquetes, responsabilidades y relaciones | Diagramas base y nueva instantánea de objetos; Java usa IDs/String en varias entidades |
| 10 | Clase Principios SOLID.pptx | SRP, OCP, LSP, ISP y DIP | DAS §6.4 y E.6; se declaran excepciones concretas |
| 11 | ACTIVIDADES Y TRANSICIONES.pptx | Actividades, interacción y ciclo de vida | Tres secuencias, estados y actividad nueva del sistema; sin exigencia de timing para un sistema no tiempo-real |
| 12 | DISEÑO DE LA INTERFAZ GRÁFICA DE USUARIO.pptx | GUI, Nielsen, DCU, accesibilidad y fidelidad | E.7; código de vistas observado, pruebas UX no ejecutadas |
| 13 | Patrones de Diseno OO.pptx | Contexto, problema, solución, participantes y consecuencias | E.6; catálogo razonado, no conteo de etiquetas |
| 14 | IS_clase_09_patrones_diseno.pdf | Patrones/antipatrones, categorías, Facade, Singleton, Composite y Command | E.6/E.8; Composite y Command no acreditados como patrones propios |
| 15 | DesignPatterns Elements Of Reusable O-O Software.pdf | Catálogo GoF y selección según variaciones | E.6; distingue fábrica/registro de Factory Method, y bean singleton de singleton GoF |
| 16 | Patrones de Creacion.pptx | Singleton, Abstract Factory y Factory Method | E.6; dos variantes parciales, Abstract Factory descartado |
| 17 | Clase Practica de Patrones de Diseño.docx | Familias gráficas, documentos, reloj/fábrica y recurso único | Registro de reportes y parámetros; no familias nativas Windows/Linux/Mac |
| 18 | Ejemplo de Metodo Factoria.docx | Producto, creador abstracto y creadores concretos | Comparación E.6: SIGPT no tiene creadores concretos redefiniendo creación |
| 19 | Patron de Diseño Prototipo.pptx | Clonación y datos repetidos; copia superficial/profunda | No aplicado: ficha nueva por pedido. Clonar IDs/estado/auditoría sería incorrecto |
| 20 | Patrones de Diseño Estructurales01.pptx | Adapter, Bridge y Facade | LN y reportes; notificación local no demuestra Adaptee incompatible |
| 21 | Ejemplo de Patron Bridge.docx | Separar abstracción e implementación (vehículo/taller) | Reporte/formato; el formato se pasa como argumento, variante frente al atributo del ejemplo |
| 22 | Ejemplo de patrón Bridge ejercicio.docx | Elegir implementador (panadería/tipo de pan) | Selección dinámica de formato sin producto cartesiano de subclases |
| 23 | Patrón de diseño Adapter Ejercicio.docx | Traducir interfaz existente (Filtrable/Registro y motores) | Evaluación explícita de Target/Adapter/Adaptee: falta Adaptee SMTP en SIGPT |
| 24 | Patrones de Comportamineto1.pptx | Template Method, operaciones primitivas/hooks y Strategy | `ReporteBase.generar` final + `codigo/titulo` + `CalculoReporte`; no métodos sobreescritos `consultar/calcular` |

## E.2 Proceso de diseño y elección metodológica

El diseño es la transformación razonada de necesidades en estructuras y comportamientos. En SIGPT la necesidad es centralizar pedidos, abastecimiento y planta; los modelos separan interfaz, reglas, persistencia y recursos del negocio. Se priorizan RD1/RD2 y operación de planta, no la originalidad visual o el número de patrones.

| Etapa | Artefacto disponible | Interpretación |
|---|---|---|
| Observar y analizar | Modelo de Negocio y requisitos referenciados por el DAS | Fuentes documentales, no entrevistas o visitas acreditadas |
| Evaluar alternativas | Matriz Java/.NET y comparación de estilos en Decisiones §3–4 | Justificación con supuestos explícitos de experiencia y costos |
| Proyectar | Vistas 4+1, clases, secuencias, estados, datos y wireframes F2 | Decisiones previas y modelo contrastado con implementación |
| Construir | Módulos Java MVC/LN/DAO y plantillas | Un JAR; acceso JDBC; sin SPA ni servicios distribuidos |
| Evaluar y ajustar | 148 casos conservados, correcciones de filtros y revisión v1.3 | No sustituye validación de negocio, WCAG, seguridad o disponibilidad |

**RUP:** organiza inicio, elaboración, construcción y transición; es iterativo, guiado por casos de uso, centrado en arquitectura y riesgos. El DAS y UML son compatibles con esas ideas, pero no prueban que se ejecutaran sus cuatro fases. No se declara que usar UML implique usar RUP.

**Ágil/Scrum:** favorece incrementos, retroalimentación y diseño/refactoring continuo. RDS2 fija sprints de dos semanas; la planificación local agrupa tres entregables semanales. No se encontraron actas de planificación, revisiones, retrospectivas ni burndown. El plan E1/E2/E3 y este backlog son herramientas documentales, no evidencia de ceremonias realizadas.

**Decisión metodológica:** conservar la trazabilidad por casos y un diseño evolutivo. No adoptar simultáneamente RUP y Scrum como procesos «cumplidos» sin evidencia. La línea base de requisitos sigue en los PDF; toda ampliación funcional requiere validación y gestión de cambios.

## E.3 Especificaciones de casos de uso reconstruidas

### E.3.1 EF-1001-2 — Iniciar sesión

**Objetivo:** acceder a las funciones permitidas por el perfil. **Actor principal:** cualquier cuenta habilitada de los ocho perfiles. **Disparador:** envío del formulario de login. **Precondiciones:** aplicación y BD disponibles; cuenta registrada. **Entradas:** código y contraseña.

**Flujo principal:**
1. El actor abre `/seguridad/login` e ingresa credenciales.
2. `LoginController` llama a `SeguridadLN.autenticar`.
3. El negocio consulta la cuenta y verifica estado, bloqueo y hash.
4. Obtiene las opciones del perfil y registra el acceso.
5. El controlador almacena usuario/opciones en `HttpSession`, fija inactividad en 15 minutos y redirige a `/inicio`.

**Alternativas:** credencial inválida incrementa intentos; al alcanzar el umbral se bloquea temporalmente. Cuenta inactiva/bloqueada se rechaza. Sesión ausente en ruta protegida redirige a login; ruta no autorizada devuelve 403. **Postcondición de éxito:** sesión con opciones del perfil. **Garantía de fallo:** no concede sesión autenticada; no se asegura rollback global de contadores y auditoría.

**Evidencia:** `LoginController`, `SeguridadLN`, `HashHelper`, `SesionUsuario`, `InterceptorPermisos`; `SeguridadLNTest`, `HashHelperTest`, `MenuHelperTest`. **Límite:** sin rotación explícita de ID de sesión ni prueba temporal completa de expiración; no afirmar seguridad integral.

### E.3.2 EF-1001-3 — Gestionar pedido textil

**Objetivo:** registrar el pedido, cotizarlo y habilitar producción por adelanto. **Actor principal:** Jefe de Producción. **Actor de consulta:** Cliente para su pantalla de estado, con vinculación nominal declarada. **Precondiciones:** sesión/permisos, cliente activo y catálogos. **Entradas:** ficha técnica, metraje, fecha, monto de cotización y adelanto.

**Flujo principal:**
1. El actor filtra `/pedidos/bandeja` o abre `/pedidos/nuevo`.
2. Registra cliente, hilado, gramaje, Pantone, composición, metros y entrega.
3. `PedidoLN.registrar` valida campos, RD1, cliente activo y capacidad teórica de telares.
4. `PedidoDAO.insertarConFicha` persiste pedido/ficha y se registra auditoría desde LN.
5. `CotizacionLN.emitir` genera cotización vigente y transición a `COTIZADO`.
6. `registrarAdelanto` registra y suma adelantos verificados de esa cotización.
7. Si alcanza el 40 %, valida State, mueve a `EN_PRODUCCION` y genera orden.

**Alternativas:** metraje bajo mínimo, cliente inactivo o capacidad insuficiente impiden alta. Adelanto insuficiente no emite orden. Cotización vencida rechaza nuevo adelanto. Puede consultar detalle, exportar CSV/Excel HTML o anular antes de producción; State rechaza anular en producción y desde estados terminales. **Postcondición:** pedido/ficha registrados; orden solo cuando se cumple el umbral. **Límites:** vencimiento no implica anulación automática diaria; no atomicidad global entre adelanto/estado/orden; planificación de tintorería y mano de obra no acreditada. Despacho/exportación física excluidos.

**Evidencia:** `PedidoLN`, `CotizacionLN`, `CapacidadProduccionLN`, `FabricaEstadoPedido`; `PedidoLNTest`, `CotizacionLNTest`, `FabricaEstadoPedidoTest`, `PedidosBandejaTest`. Consulta externa: `ConsultaClienteController` no usa una interfaz `ConsultaPedido`.

### E.3.3 EF-1001-4 — Gestionar clientes

**Objetivo:** mantener clientes para pedidos. **Actor principal:** Jefe de Producción. **Precondiciones:** sesión con opción clientes. **Entradas:** razón social, RUC/Tax ID, país, contacto, correo, teléfono y estado.

**Flujo principal:**
1. Consulta la bandeja `/pedidos/clientes` con búsqueda opcional.
2. Selecciona alta o edición y completa datos.
3. El controlador delega en `ClienteLN.guardar`.
4. Se validan datos requeridos y duplicidad de identificador fiscal.
5. El DAO inserta/actualiza; la LN registra auditoría y devuelve confirmación.

**Alternativas:** campos inválidos o RUC duplicado generan mensaje y no completan el alta prevista. Consulta vacía informa ausencia de coincidencias. **Postcondición:** cliente guardado para futuras operaciones. **Límites:** no existe `ClienteLNTest` dedicado en los informes; render no demuestra todos los flujos de alta/edición. La matriz de accesos original y el menú efectivo deben distinguirse; no se presume acceso de Gerencia solo por una X del PDF.

**Evidencia:** `ClienteController`, `ClienteLN`, `ClienteDAO`, `clientes.html`, pruebas de plantillas. La confirmación funcional completa queda pendiente de guion manual.

### E.3.4 EF-1001-5 — Gestionar proveedores e insumos

**Objetivo:** abastecer y registrar movimientos de almacén. **Actor principal:** Jefe de Logística; Almacén en las opciones permitidas. **Participación externa prevista:** Proveedor mediante rutas habilitadas, sin acreditar autorización fina por proveedor/acción. **Precondiciones:** permisos, proveedor/insumo existente según operación; orden en producción para RFQ.

**Flujo principal:**
1. Mantiene proveedores e insumos; químicos/tintes requieren ruta MSDS y carga desde controlador.
2. `CotizacionProveedorLN.emitirSolicitud` registra RFQ asociada a una orden en producción.
3. Se registran respuestas con precio, plazo y certificaciones.
4. `adjudicar` compara puntajes (60/25/15) y cierra la solicitud.
5. `OrdenCompraLN.emitir` registra orden/detalle, genera PDF y solicita salida al notificador.
6. La implementación local guarda PDF y mensaje, sin transmitir SMTP.
7. Al confirmar/recibir, se registran ingresos de kardex; cada movimiento actualiza stock dentro de su transacción DAO.
8. Se consultan stock mínimo y varianza frente al consumo teórico.

**Alternativas:** químico/tinte sin MSDS, proveedor inactivo o precio/cantidad no válido se rechazan según LN. RFQ sin respuestas no se adjudica; salida sin stock se rechaza. **Postcondición:** registros de abastecimiento y stock por movimiento actualizados. **Límites:** sin suite integral RFQ/OC, sin recepción atómica global, sin correo entregado, sin validación exhaustiva del contenido MSDS y sin traza operativa completa de `lote_insumo`.

**Evidencia:** `ProveedorLN`, `InsumoLN`, `CotizacionProveedorLN`, `OrdenCompraLN`, `KardexLN`, `MovimientoKardexDAOImpl`; `InsumoLNTest`, `KardexLNTest`. RFQ y orden tienen implementación pero no suite de negocio específica conservada.

### E.3.5 EF-1001-6 — Asignar operarios y maquinaria

**Objetivo:** asignar recursos a una orden. **Actor principal:** Supervisor. **Precondiciones:** sesión/permisos, orden en producción, operario activo, máquina/turno existentes. **Entradas:** orden, fecha, operario, máquina, turno y meta.

**Flujo principal:**
1. Abre `/planta/asignacion` y selecciona recursos.
2. `AsignacionLN.asignar` valida formulario, operario, máquina, turno y orden.
3. Comprueba ocupación de la máquina en fecha/turno y horas ya asignadas del operario en esa fecha.
4. Rechaza superar 16 horas; admite el segundo turno de ocho horas.
5. Inserta asignación, actualiza máquina a ocupada cuando corresponde y registra auditoría.

**Alternativas:** recursos no disponibles, máquina en mantenimiento, turno ocupado u orden no productiva generan rechazo. **Postcondición:** asignación registrada. **Límites:** horas por fecha no demuestran jornada continua que cruza medianoche; «seleccione otra máquina» no es una estrategia automática de respaldo; las escrituras no tienen atomicidad global de servicio acreditada.

**Evidencia:** `AsignacionController`, `AsignacionLN.asignar`, DAO de planta y órdenes; cuatro casos de `AsignacionLNTest`.

### E.3.6 EF-1001-7 — Registrar avance y control de calidad

**Objetivo:** registrar producción y consolidar solamente metraje conforme. **Actores:** Operario/Supervisor para avance; Supervisor para calidad. **Precondiciones:** asignación y permisos; lote pendiente para inspección. **Entradas:** metros producidos, merma, observación/incidencia y varianza de color.

**Flujo principal:**
1. El actor selecciona asignación en `/planta/avance` y registra metros.
2. `AvanceLN.registrar` calcula desviación respecto al teórico y devuelve alerta si está por debajo del umbral.
3. Guarda avance y crea lote pendiente de inspección; registra incidencia si se informa.
4. El Supervisor abre `/planta/calidad` y envía inspección.
5. `CalidadLN.inspeccionar` compara color con tolerancia de ficha, o parámetro por defecto.
6. Si es conforme, actualiza lote/avance y suma metros consolidados a orden/pedido.
7. Con consolidado ≥ 100 %, marca terminado; `generarParteDiario` permite el parte diario.

**Alternativas:** lote no conforme queda en merma y no aumenta progreso; lote ya inspeccionado se rechaza; parte diario con progreso insuficiente se rechaza. **Postcondición:** avance, lote e inspección asociados a su orden según el flujo. **Límites:** no hay transacción única para todas las escrituras; vincular inspección al último avance de la asignación requiere revisión con varios avances/lotes; reproceso completo y trazabilidad RD6 no acreditados.

**Evidencia:** `AvanceLN`, `CalidadLN`, `IncidenciaLN`, controladores; `AvanceLNTest` y `CalidadLNTest` (cuatro casos cada una). No se afirma aprobación de toda la ficha técnica de exportación por medir solo color/metraje.

### E.3.7 EF-1001-8 — Generar reportes gerenciales

**Objetivo:** consultar avance, productividad, consumo/merma y eficiencia. **Actores principales:** Jefe de Producción y Gerencia. **Precondiciones:** sesión, permiso de reporte y catálogo habilitado. **Entradas:** tipo, filtros soportados y formato.

**Flujo principal:**
1. Abre la ruta del reporte; la vista presenta solo filtros declarados por su estrategia.
2. Envía filtros; se conserva la selección y los enlaces de exportación.
3. `ReporteLN.generar` resuelve reporte con `FabricaReportes.porCodigo` y formato localmente.
4. `ReporteBase.generar` obtiene columnas, indicadores y filas de `CalculoReporte`.
5. `EstrategiaFormato.escribir` produce salida de pantalla, PDF o Excel HTML.
6. Se registra historial/auditoría y se entrega el resultado.

**Alternativas:** código o formato no habilitado genera excepción de negocio; rango sin datos muestra resultado vacío. **Postcondición:** reporte generado e historial intentado; los filtros se conservan en pantalla/exportación. **Límites:** generar/consultar no significa ausencia de escrituras, porque hay historial/auditoría; fechas opcionales, cálculos parcialmente en memoria, sin garantía de lectura consistente entre múltiples consultas.

**Evidencia:** `ReporteBase`, `ReporteLN`, `FabricaReportes`, `CalculoReporte`, `EstrategiaFormato`; `ReporteLNTest`, `ReportesFiltrosTest`, `FiltrosReporteTest`.

## E.4 Backlog reconstruido e historias de usuario

Cada historia tiene actor, intención, valor y un escenario verificable. **Prioridad propuesta**, no aprobada por Product Owner: Must = núcleo o seguridad; Should = gestión/consulta; Could = conveniencia; Won't en esta versión = funcionalidad excluida. «Presente» significa código observado, no aceptación final ni Definition of Done demostrada.

| HU / épica / prioridad | Historia | Criterio Dado–Cuando–Entonces | Evidencia / estado |
|---|---|---|---|
| HU-01 Seguridad · Must | Como usuario habilitado quiero iniciar sesión para acceder a mis funciones | Dadas credenciales válidas, cuando ingreso, entonces obtengo sesión con opciones del perfil | `SeguridadLNTest.autenticaConCredencialesCorrectas`; presente |
| HU-02 Seguridad · Must | Como responsable de seguridad quiero limitar intentos para reducir acceso indebido | Dado el umbral de intentos, cuando se alcanza por claves erróneas, entonces la cuenta queda bloqueada temporalmente | `SeguridadLNTest.bloqueaCuentaAlSuperarIntentos`; presente |
| HU-03 Seguridad · Must | Como usuario quiero que se restrinjan rutas para no acceder a funciones ajenas | Dado un perfil sin opción, cuando solicita esa ruta, entonces se deniega acceso; sin sesión se redirige a login | `MenuHelperTest.niegaAccesoNoPermitido`, `PruebasPlantillasTest.pantallaProtegidaExigeSesion`; parcial por acción/objeto |
| HU-04 Clientes · Should | Como Jefe de Producción quiero mantener clientes para asociar pedidos a datos vigentes | Dado un RUC ya usado, cuando guardo un alta duplicada, entonces se informa el conflicto sin completar el alta | `ClienteLN.guardar`; guion funcional específico pendiente |
| HU-05 Pedidos · Must | Como Jefe de Producción quiero registrar ficha y metraje para formalizar una solicitud viable | Dado un pedido bajo el mínimo, cuando lo registro, entonces se rechaza; con datos válidos y capacidad se guarda pedido/ficha | `PedidoLNTest.rechazaPedidoPorDebajoDelMetrajeMinimo`, `registraPedidoValido`; presente |
| HU-06 Pedidos · Must | Como Jefe de Producción quiero emitir cotización para acordar valor y vigencia | Dado un pedido admitido, cuando emito cotización, entonces guarda monto/moneda y vigencia configurada | `CotizacionLNTest.emiteCotizacion`; presente |
| HU-07 Pedidos · Must | Como Jefe de Producción quiero habilitar producción por adelanto para respetar RD2 | Dada cotización vigente, cuando el verificado alcanza 40 %, entonces emite orden; por debajo no la emite | `CotizacionLNTest.adelantoSuficienteHabilitaProduccion`, `adelantoInsuficienteNoHabilitaProduccion`; presente |
| HU-08 Pedidos · Should | Como Jefe de Producción quiero anular antes de planta para retirar solicitudes canceladas | Dado un pedido registrado, cuando lo anulo, entonces pasa a anulado; en producción se rechaza | `PedidoLNTest.anulaPedidoRegistrado`, `noAnulaPedidoEnProduccion`; presente |
| HU-09 Consulta · Should | Como Cliente quiero consultar mis pedidos para conocer el avance | Dada cuenta vinculada, cuando abro estado, entonces veo pedidos del cliente asociado; sin vínculo veo aviso | `ConsultaClienteController`; parcial, asociación por nombre y sin suite propia |
| HU-10 Abastecimiento · Must | Como Logística quiero exigir MSDS para registrar químicos/tintes documentados | Dado químico o tinte sin ruta MSDS, cuando registro, entonces se rechaza; fibra puede no requerirla | `InsumoLNTest.rechazaQuimicoSinMsds`, `rechazaTinteSinMsds`, `registraFibraSinMsds`; contenido del archivo no acreditado |
| HU-11 Abastecimiento · Should | Como Logística quiero comparar ofertas para adjudicar una RFQ | Dadas respuestas, cuando adjudico, entonces puntúa costo/plazo/certificaciones; sin respuestas rechaza | `CotizacionProveedorLN.adjudicar`; presente, prueba específica pendiente |
| HU-12 Abastecimiento · Should | Como Logística quiero emitir orden PDF para documentar la compra | Dada orden válida, cuando emito, entonces genera PDF y registra salida local; no se presume entrega SMTP | `OrdenCompraLN.emitir`, `NotificadorArchivo.enviar`; validación integral pendiente |
| HU-13 Almacén · Must | Como Almacén quiero registrar movimientos para mantener stock coherente | Dado stock insuficiente, cuando registro salida, entonces se rechaza; ingreso actualiza movimiento/stock en el DAO | `KardexLNTest.rechazaSalidaSinStock`, `registraIngreso`; concurrencia no cubierta |
| HU-14 Planta · Must | Como Supervisor quiero asignar recursos para ejecutar una orden sin exceder jornada | Dadas 16 h en la misma fecha, cuando agrego otro turno, entonces se rechaza; 8 + 8 se permite | `AsignacionLNTest`; parcial frente a continuidad entre días |
| HU-15 Planta · Must | Como Operario quiero registrar avance para reportar producción e incidencias | Dado rendimiento inferior al umbral, cuando guardo avance, entonces se registra lote pendiente y devuelve alerta | `AvanceLNTest.alertaPorBajaProductividad`, `generaLotePendienteDeInspeccion`; presente |
| HU-16 Calidad · Must | Como Supervisor quiero inspeccionar lotes para consolidar solo metros conformes | Dado color fuera de tolerancia, cuando inspecciono, entonces queda merma y no aumenta progreso | `CalidadLNTest.loteNoConformeSeRegistraComoMerma`; presente, atomicidad parcial |
| HU-17 Reportes · Should | Como Gerencia quiero reportes filtrados y exportados para decidir con la misma información | Dados filtros soportados, cuando genero/exporto, entonces resultados y selección corresponden a esos filtros | `ReportesFiltrosTest`, `FiltrosReporteTest`; presente |
| HU-18 Consulta · Could | Como Jefe de Producción quiero exportar la bandeja para compartir resultados filtrados | Dada bandeja filtrada, cuando exporto CSV/Excel HTML, entonces aplica los mismos criterios | `PedidosBandejaTest.exportacionAplicaFiltros`; presente |

**Won't en esta versión:** despacho/exportación física, SUNAT, contabilidad profunda y planillas. **Backlog futuro no implementado:** SMTP real, Observer, vínculo externo persistente, continuidad entre fechas, traza integral RD6 y endurecimiento de seguridad. No se les asigna falsamente estado «hecho» por documentarlos.

### E.4.1 INVEST y slicing

- **Independent:** separar alta, cotización, adelanto, asignación e inspección; reconocer dependencias de datos, sin fingir independencia absoluta.
- **Negotiable:** historias reconstruidas pendientes de ratificación; criterios técnicos no sustituyen conversación con usuarios.
- **Valuable:** cada «para» explica una decisión o reducción de riesgo de negocio, no una tarea técnica.
- **Estimable:** identificar UI/LN/DAO/prueba por historia; no asignar puntos u horas sin estimación del equipo.
- **Small:** EF-1001-3 se divide en HU-05 a HU-08; EF-1001-5 en HU-10 a HU-13. Son slices funcionales, no solo capas técnicas.
- **Testable:** escenarios Dado–Cuando–Entonces vinculados a métodos reales o guiones pendientes; falla en uno no invalida automáticamente otros.

**Priorización:** seguridad y restricciones de producción antes que exportaciones de conveniencia. Dependencias sugeridas: HU-01/03 → HU-04/05 → HU-06/07 → HU-14/15/16; abastecimiento y reportes consumen esos datos. La secuencia orienta planificación, no certifica fechas de ejecución. RICE/Kano u otra técnica no se simulan sin datos de alcance, impacto y esfuerzo.

### E.4.2 Tareas técnicas y Definition of Done propuesta

Ejemplo de desglose de HU-07, reconstruido para trazabilidad:

| Tarea | Componente real | Criterio de terminación / evidencia |
|---|---|---|
| Recibir adelanto | `CotizacionController`, formulario | Validación de importe y cotización seleccionada |
| Validar negocio | `CotizacionLN.registrarAdelanto` | Vigencia y suma de adelantos verificados comparada con parámetro |
| Validar ciclo | `FabricaEstadoPedido.puedeTransitar` | Solo transición compatible con origen/destino |
| Persistir | `AdelantoDAO`, `PedidoDAO`, `OrdenProduccionDAO` | Escrituras observadas; rollback global no demostrado |
| Registrar traza | `AuditoriaHelper.registrar` | Usuario/operación registrados; sin transacción compartida |
| Comprobar | `CotizacionLNTest` | Escenarios suficiente, insuficiente y vencida en informes previos |

**DoD propuesta para una historia:** criterios acordados; validación en LN; SQL con valores enlazados; autorización por acción/objeto; pruebas unitarias y de integración apropiadas; tratamiento de fallos/rollback; mensajes accesibles; documentación y diagramas alineados; revisión del equipo y aceptación registrada. El estado actual no acredita todos esos puntos. La corrección documental no declara aprobadas las historias.

## E.5 Trazabilidad de negocio, clases y pruebas

La matriz DAS §10.1 conserva los nombres de métodos de prueba existentes y declara la evidencia parcial de RD3/RD6/RD8. Para cada HU de E.4, la ruta de trazabilidad es: proceso de negocio → EF de E.3 → HU → LN/DAO → vista → prueba o guion pendiente.

| Ejemplo | Trazabilidad | Objetivo verificable |
|---|---|---|
| Adelanto | Atención al Cliente → EF-1001-3 → HU-07 → `CotizacionLN.registrarAdelanto` → tablas adelanto/pedido/orden → cotizaciones → `CotizacionLNTest` | No habilitar orden por debajo del porcentaje verificado |
| Calidad | Tareas de Operarios → EF-1001-7 → HU-16 → `CalidadLN.inspeccionar` → inspección/lote/orden → calidad → `CalidadLNTest` | No consolidar lote con color fuera de tolerancia |
| Reportes | Transversal → EF-1001-8 → HU-17 → `ReporteLN`/`ReporteBase` → cálculos/DAO → reporte/exportación → `ReportesFiltrosTest` | Conservar y aplicar filtros en pantalla y archivo |

Estos objetivos son criterios, no KPIs medidos en planta. No se inventan porcentajes de reducción de errores, ahorro o productividad sin línea base y medición posterior.

## E.6 Diseño OO, SOLID y catálogo de patrones

### E.6.1 Responsabilidades y relaciones

**Frontera:** controladores MVC y vistas. **Control:** clases LN, que coordinan reglas y DAO. **Entidad:** datos del dominio como `Pedido`, `FichaTecnica`, `Lote` y `Insumo`. El reparto se relaciona con Entidad-Control-Frontera del curso, sin afirmar que las entidades contengan todas las reglas: muchas son JavaBeans y las reglas viven en LN.

La composición Pedido/Ficha describe dependencia de existencia en el dominio; físicamente se expresa con FK e inserción conjunta, no con un campo Java `Pedido.ficha`. Usuario/Operario se asocian, no son una jerarquía. Los IDs materializan relaciones; no deben confundirse atributos FK con referencias a objetos de la JVM.

**Instantánea documental:** `13-objetos-pedido` muestra un cliente, pedido, ficha, cotización, adelanto y orden en un escenario ficticio. Nombres `objeto : Clase` y valores concretos ilustran la diferencia entre diagrama de objetos y de clases. Es una representación esquemática, no salida de base de datos ni notación UML completa.

![Instantánea ficticia de objetos del pedido](diagramas/13-objetos-pedido.png)

**Comportamiento:** `14-actividad-pedido-calidad` resume acciones y decisiones del sistema con mínimo de metraje, adelanto, avance e inspección. No sustituye los tres diagramas de actividades del negocio heredados: un proceso empresarial puede incluir tareas fuera del software. No se añade concurrencia/fork-join artificial si el flujo no la necesita. Diagramas de tiempo o comunicación no se exigen al no existir un requisito temporal estricto o interacción adicional que los justifique.

![Actividad del sistema: pedido a calidad](diagramas/14-actividad-pedido-calidad.png)

**SOLID:** SRP separa cálculo/formato/persistencia; OCP es parcial al existir selección central de formatos; LSP requiere respetar contratos y no se prueba evitando toda herencia; ISP se evidencia con interfaces específicas, no con una inexistente `ConsultaPedido`; DIP se usa con DAO/notificador, pero quedan dependencias concretas a auditoría/generación PDF. Ver DAS §6.4.

### E.6.2 Fichas de los patrones principales

Cada ficha identifica contexto/problema, participantes/colaboración y consecuencias, siguiendo la forma de documentación del curso y GoF.

| Patrón / estado | Problema y participantes reales | Colaboración y consecuencias |
|---|---|---|
| Facade · observado | Controlador no debe coordinar persistencia/reglas; `PedidoLN`, `SeguridadLN`, `ReporteLN` | Una operación LN simplifica uso. Reduce acoplamiento del controlador; la fachada puede acumular responsabilidades y no aísla todos los módulos |
| Template Method · observado | Flujo repetido de reportes; `ReporteBase`, cuatro subclases | `generar` final arma datos, da formato y registra; `codigo/titulo` son operaciones primitivas. Reutiliza orden del algoritmo; introducir otro flujo requiere revisar la base |
| Strategy · observado | Cálculos/filtros y formatos variables; `CalculoReporte`, `EstrategiaFormato` | El contexto delega a interfaces. Permite probar por separado, a costa de más clases y selección explícita |
| Bridge · intención/variante | Evitar una subclase por cada combinación reporte × formato | `ReporteBase` recibe formato como argumento de `generar`; cuatro tipos y tres implementadores. Variación independiente, aunque difiere del campo implementador en ejemplos de clase |
| Fábricas/registro · variante | Seleccionar reporte/estado sin exponer clases al controlador | `FabricaReportes.porCodigo` busca beans ya construidos; `FabricaEstadoPedido.de` selecciona estados. No son una jerarquía GoF de Creator/ConcreteCreator con método de creación redefinido |
| Singleton · contenedor | Reutilizar parámetros comunes; `ParametrosNegocio` y contexto Spring | Bean único por contexto, carga inicial y acceso por inyección. Mejora consistencia; puede quedar obsoleto y no impide instancias manuales como un singleton GoF |
| State · observado | Validar destinos según fase; interfaz `EstadoPedido`, cinco estados y fábrica | Las LN preguntan a la fábrica y verifican condiciones de negocio. Evita dispersar transiciones; no mueve todas las reglas del pedido a los estados |
| Adapter · parcial/no completo | Interfaz de notificación desacopla salida local | Target: `NotificadorOrdenCompra`; implementación: `NotificadorArchivo`. Falta Adaptee externo incompatible. Una futura clase SMTP sería Adapter solo si traduce esa interfaz; no basta con `implements` |

Las pruebas de `ReporteLNTest` usan cálculos simulados: acreditan orquestación, no fórmulas exhaustivas de las cuatro estrategias reales. `15-patrones-reportes` representa las colaboraciones actuales, no nuevos componentes. `FormatoExcel` produce HTML para Excel, no XLSX nativo.

![Colaboraciones del subsistema de reportes](diagramas/15-patrones-reportes.png)

### E.6.3 Patrones no aplicados y motivos

| Patrón GoF | Decisión en SIGPT |
|---|---|
| Abstract Factory | No hay familias coherentes de productos alternativos (p. ej. widgets nativos por plataforma). Una sola BD no es por sí sola una prueba; se evaluó la ausencia de familias requeridas |
| Prototype | No existe operación de clonar fichas. Si se ampliara, definir copia profunda y excluir ID, estado, adelantos y auditoría |
| Builder | Formularios simples se mapean con setters; no se necesita construcción por pasos con representaciones alternativas |
| Composite | Árbol de menú no acredita Component/Leaf/Composite con operación uniforme; no se etiqueta como implementado |
| Decorator | No hay envoltorios que añadan responsabilidades dinámicas a reportes manteniendo el mismo contrato |
| Proxy | El interceptor HTTP y los proxies internos de Spring no se presentan como implementación propia de Proxy GoF |
| Flyweight | No se ha medido un problema de memoria que justifique compartir gran cantidad de objetos ligeros |
| Observer | Útil como evolución si tablero, correo y auditoría suscriben eventos; hoy hay consulta/retorno de alertas, no sujeto y suscriptores |
| Command | No hay necesidad actual de cola, reintento o deshacer de órdenes. Una acción POST no acredita Command |
| Chain of Responsibility | Validación e interceptor no forman una cadena de manejadores de dominio implementada con este propósito |
| Interpreter | No existe lenguaje o gramática de reglas que interpretar |
| Iterator | Se usan colecciones y recorridos estándar Java; no se diseña un iterador propio de dominio |
| Mediator | LN coordina operaciones, pero no se identifica red de colegas comunicándose exclusivamente mediante un mediador |
| Memento | No hay captura/restauración de estado para deshacer; auditoría histórica no equivale a Memento |
| Visitor | No se requiere añadir operaciones cruzadas a una jerarquía estable mediante double dispatch |

Factory Method se cubre como comparación con la fábrica/registro observada, no como patrón GoF completo. Los otros siete patrones/variantes y Adapter están en E.6.2: en conjunto se consideran los 23 nombres del catálogo sin forzar implementación. MVC, capas, DAO e inyección son decisiones adicionales y no incrementan el catálogo GoF.

## E.7 Interfaz, prototipos y validación de UX

### E.7.1 Fidelidad y contexto de uso

Los wireframes de F2 describen disposición/campos. El HTML Thymeleaf implementa las pantallas; no se halló archivo Figma ni prototipo clicable independiente. `layout.html` y `layoutLogin.html` diferencian aplicación/login, no planta/oficina. Los controles táctiles de avance son una adaptación concreta, no demostración de «tres toques» ni de satisfacción de operarios.

El ciclo centrado en usuario propuesto es investigación → wireframe → prototipo → prueba → mejora. Solo se acreditan fuentes documentales, diseño y código; la investigación con personas y la validación permanecen pendientes. Herramientas Figma/Balsamiq son opciones, no tecnologías usadas por el proyecto sin archivos que lo prueben.

### E.7.2 Heurísticas de Nielsen y evidencia

| Heurística | Manifestación / revisión pendiente |
|---|---|
| Visibilidad del estado | Barra de avance, estados y confirmaciones; comprobar feedback de operaciones largas |
| Correspondencia con el mundo real | Lote, telar, merma y turno; validar comprensión con operarios |
| Control y libertad | Cancelación/limpieza de filtros; no existe deshacer general y no se exige para toda operación irreversible |
| Consistencia y estándares | Layout y Bootstrap compartidos; revisar orden y nombre de botones en todas las vistas |
| Prevención de errores | Selectores, tipos numéricos, validación LN; comprobar límites, duplicidad y confirmación de acciones críticas |
| Reconocer antes que recordar | Selección de clientes/asignaciones; medir si exige memorizar identificadores |
| Flexibilidad y eficiencia | Filtros y controles táctiles; no hay métricas de pasos ni atajos validados |
| Estética minimalista | Paneles por tarea; evaluar tablas extensas y terminales pequeños |
| Reconocer/recuperar errores | Mensajes de regla; revisar preservación de datos y foco sobre error |
| Ayuda y documentación | Manuales por perfil pendientes; el README técnico no es ayuda contextual del usuario |

Accesibilidad: hay etiquetas de formulario y algunos atributos ARIA, pero no auditoría WCAG. Probar navegación solo con teclado, orden de foco, lectores de pantalla, ampliación, contraste y etiquetas. Los semáforos deben conservar texto/ícono además del color. Responsividad no equivale a accesibilidad.

### E.7.3 Protocolo propuesto — no ejecutado

**Participantes:** invitar perfiles representativos (producción, logística, supervisor, operario, almacén y consulta); no se inventa cantidad de participantes ya evaluados. Solicitar consentimiento y anonimizar resultados. Usar una BD de ensayo y una terminal táctil representativa, nunca pedidos reales.

| Tarea | Medida | Umbral propuesto para acordar con el equipo |
|---|---|---|
| Registrar pedido válido y corregir uno bajo mínimo | Éxito sin asistencia, errores y duración | Completar y comprender rechazo sin perder datos relevantes |
| Asignar máquina disponible e intentar una ocupada | Errores recuperados, comprensión del mensaje | Entender y corregir conflicto sin apoyo del facilitador |
| Registrar avance con incidencia en táctil | Tiempo, toques, errores, comodidad | Comparar contra una línea base; la meta ≤ 3 toques no se da por lograda |
| Inspeccionar lote no conforme | Interpretación de tolerancia y efecto en progreso | No confundir merma con avance conforme |
| Filtrar/exportar reporte | Coincidencia de filtros y resultado | Selección conservada en pantalla y archivo |
| Recorrido de teclado/lector de pantalla | Foco, nombre accesible, estado y recuperación | Sin bloqueo crítico; revisión WCAG separada del render |

Registrar por intento: fecha/versión/entorno, rol anonimizado, tarea, resultado, duración, errores, asistencia, comentarios, severidad y recomendación. Medir eficacia (éxitos/intentos), eficiencia (tiempo/esfuerzo) y satisfacción (escala acordada). Realizar una segunda iteración y comparar; no rellenar métricas antes de las sesiones. Formato de resultados: **pendiente**, sin usuarios ni tiempos ficticios.

## E.8 Código limpio, antipatrones y refactoring

Refactoring cambia estructura preservando comportamiento, respaldado por regresión; no equivale a corregir una regla funcional ni a renombrar en el documento una clase inexistente. Esta actualización **solo registra análisis**, no aplica refactorizaciones al código.

| Observación concreta | Riesgo / concepto del curso | Recomendación no aplicada y verificación |
|---|---|---|
| `ReporteLN.crear` instancia una lista fija de formatos | Selección central limita OCP y duplica creación | Registro inyectado de formatos; conservar pruebas de formato habilitado/no habilitado |
| `CalidadLN.inspeccionar` coordina varias escrituras | Baja separación de responsabilidades y atomicidad parcial | Separar cálculo/resultado y unidad transaccional; probar rollback y varios lotes por asignación |
| `CalculoProductividad` consulta recursos/avances durante recorridos | Acoplamiento de reportes y posible N+1 | Consulta agregada o precarga; comparar resultados y número de consultas antes/después |
| `CotizacionProveedorLN.puntuar` contiene pesos 60/25/15 | Números mágicos de negocio | Parametrizar solo si cambia la política; pruebas de empate/certificación/plazo cero |
| `usuarioActual` se repite en varios controladores | Duplicación / DRY | Centralizar contexto autenticado si se acuerda; comprobar permisos y auditoría de todos los perfiles |
| Estados como `String` | Posibles valores inconsistentes | Validadores o tipos apropiados sin convertir catálogos variables en enums innecesarios |
| `CapacidadProduccionLN.esViable` usa capacidad agregada de telares | Modelo simplificado, no planificación de recursos completa | Documentar supuesto actual; ampliar con reservas, tintorería y operarios solo mediante nuevo alcance |

**Refinamientos respaldados por comentarios/pruebas existentes:** `ReportesFiltrosTest` explica la corrección de filtros ignorados y pérdida de selección; `PedidosBandejaTest` protege exportación/semáforo filtrados; `FiltrosReporte` centraliza rango y consulta. Son evidencias del estado probado, no reconstrucción de commits ni medición de mejora histórica. Evitar «God Class», «spaghetti» o porcentajes de calidad sin análisis cuantitativo suficiente.

## E.9 Límites que no se corrigen escribiendo documentación

| Área | Estado real y evidencia necesaria |
|---|---|
| RD3 continuidad de jornada | Control por fecha; faltan casos que crucen medianoche y días consecutivos |
| RD6 trazabilidad | Tablas/DAO existentes; falta acreditar carga operativa lote-insumo y consulta integral de origen/turnos/calidad |
| RD8 exportación | Se controla color/metraje dentro del alcance; despacho excluido, no cumplimiento completo de exportación |
| Transacciones | Agrupación local pedido/ficha o movimiento/stock; falta atomicidad entre LN/DAO/auditoría |
| Seguridad | Revisar CSRF, sesión, acción/objeto, vínculo externo, archivos y dependencias. Checklist no es pentest |
| Infraestructura | HTTP local y salida por archivos; HTTPS, SMTP, VPN, kiosko, monitoreo y backups no acreditados como desplegados |
| Calidad | 148 casos conservados no equivalen a cobertura del 100 % ni aceptación del negocio; falta evidencia cruda de carga |
| UX y metodología | Protocolo/backlog propuestos no prueban entrevistas, aceptación ni ceremonias Scrum realizadas |

No se cambia la aplicación para cerrar esos puntos en este encargo. Esta distinción permite presentar la documentación con rigor sin introducir patrones o funcionalidades solo para completar una lista.

## E.10 Control de actualización documental

En v1.3 se alinean DAS, Decisiones, README, cierre técnico, catálogo/diagramas y Word. Se incorporan siete especificaciones reconstruidas, 18 HU con prioridades propuestas, INVEST/slicing/tareas/DoD, protocolo UX, análisis OO/SOLID, catálogo GoF y refactoring recomendado. La documentación editable y el Word se generan con las mismas fuentes, no mediante un resumen independiente.

Validación: conteo y nombres desde Surefire y pruebas fuente; referencias de archivos/métodos; integridad ZIP/XML del DOCX; imágenes incorporadas y ausencia de marcadores «Imagen pendiente». No se ejecutan aplicación, migraciones ni pruebas contra datos durante esta actualización. La aprobación académica sigue correspondiendo al docente/equipo y la aceptación funcional a sus usuarios.
