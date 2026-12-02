# Sprint Planning — Sprint 2

**Proyecto:** Sistema de gestión de banco de sangre  
**Estado:** Documentación reconstruida con el relato del equipo, los registros de GitHub y las evidencias de WhatsApp, Axosoft y pruebas automatizadas.  
**Reunión inicial:** Miércoles 18 de noviembre de 2026, online, duración aproximada de 20 minutos.  
**Período informado del sprint:** jueves 19 a domingo 29 de noviembre de 2026.

## 1. Participantes, roles y colaboración

| Integrante | Rol informado | Disponibilidad para el sprint |
|---|---|---:|
| Tomás Garrido | Scrum Master y desarrollador; desarrollo de HU10, HU12 | 12 h |
| Josefa Arriagada | Product Owner y desarrolladora; desarrollo de HU09, HU11 | 12 h |
| Ricardo Lagos | Desarrollador; desarrollo de HU08 | 12 h |
| Matías Palacios | Desarrollador; desarrollo de HU14 | 12 h |
| Diego Mellado | Desarrollador; desarrollo de HU13 | 12 h |
| **Total** | | **60 h** |

Participaron los cinco integrantes. La selección y priorización de historias se realizó mediante una dinámica de votación colectiva, en la que cada integrante pudo votar y discutir las razones de su elección hasta llegar a acuerdos. Los roles de Product Owner (PO) y Scrum Master (SM) se intercambiaron respecto del Sprint 1. La revisión del trabajo recayó normalmente en la PO; el SM revisó las historias de la PO. No se dispone de un acta ni de confirmación individual de cada revisión.

## 2. Objetivo, selección y alcance de la entrega

**Visión del producto:** gestionar donantes, donaciones, elegibilidad, inventario, laboratorio y solicitudes de abastecimiento de hospitales y clínicas con trazabilidad. El equipo confirma que mantuvo la visión original del producto y adaptó decisiones de diseño a medida que avanzó el sprint, sin modificar su propósito central.

**Problema central:** coordinar la disponibilidad de sangre y las necesidades de abastecimiento, evitando que restricciones de donantes, vencimientos, resultados de laboratorio o reservas inconsistentes afecten la gestión del inventario.

**Sprint 1:** HU01–HU07, gestión interna de donantes, extracciones, elegibilidad, vencimientos y excedentes.

**Sprint Goal:** ampliar el prototipo con autoinhabilitación voluntaria, consulta de stock por hospitales, solicitudes programadas y de emergencia, coordinación logística, redirección de emergencias y control de muestras, integrando estas funciones con los registros e inventario existentes.

**Fuera de alcance:** traslado físico, monitoreo real de cadena de frío, análisis físico de sangre, diagnóstico automático y confirmación automática de entregas externas. La redirección no equivale a entrega ni la hoja de ruta a despacho ejecutado.

## 3. Sprint Backlog: estimaciones y responsabilidades

| Historia | Prioridad publicada | Estimación | Responsable | Revisor según práctica informada | Dependencia publicada / integración | Fecha máxima inicial |
|---|---|---:|---|---|---|---|
| [HU08](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/45) Autoinhabilitación voluntaria | Alta | 10 h | Ricardo | Josefa (PO) | HU01; integrar HU03/HU04 | 19-11-2026 |
| [HU09](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/46) Consulta de stock | Alta | 6 h | Josefa | Tomás (SM) | HU05; integrar HU14 | 20-11-2026 |
| [HU10](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/47) Despacho programado | Media | 6 h | Tomás | Josefa (PO) | HU09 | 22-11-2026 |
| [HU11](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/48) Emergencias | Alta | 6 h | Josefa | Tomás (SM) | HU09; integrar HU14 | 23-11-2026 |
| [HU12](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/49) Hoja de ruta | Media | 6 h | Tomás | Josefa (PO) | HU10, HU11 | 25-11-2026 |
| [HU13](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/50) Redirección | Baja | 11 h | Diego | Josefa (PO) | HU09 publicada; funcionalmente HU11 | 27-11-2026 |
| [HU14](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/51) Muestras y análisis | Alta | 11 h | Matías | Josefa (PO) | HU04, HU05 | 29-11-2026 |
| Total | | 56 h | | | | |

El equipo acordó las prioridades mediante votación y discusión. La siguiente justificación funcional se deriva de las historias publicadas: valor, seguridad y dependencias. HU09 y HU14 sustentan la disponibilidad; HU10/HU11 habilitan logística y redirección. Las tareas de HU13 mencionan H9 como emergencia, pero la historia de emergencia vigente es HU11: conciliar referencias con PO.

### Historias de usuario verificables

Las formulaciones siguientes sintetizan las historias enlazadas en la tabla, manteniendo el formato rol–acción–beneficio. Los criterios de aceptación se operacionalizan en las secciones 5 y 6.

| Historia | Como… quiero… para… |
|---|---|
| HU08 | Como donante, quiero reportar voluntariamente mi inhabilitación mediante identidad verificada para suspender mi disponibilidad en convocatorias. |
| HU09 | Como hospital o clínica autorizada, quiero consultar stock vigente por grupo y Rh para conocer existencias antes de solicitar sangre. |
| HU10 | Como hospital o clínica, quiero solicitar un despacho con cantidad, fecha, horario y destino para planificar procedimientos. |
| HU11 | Como hospital o clínica autorizada, quiero solicitar sangre de emergencia por volumen para atender necesidades críticas mediante revisión autorizada. |
| HU12 | Como personal del banco, quiero generar una hoja de ruta y notificar a logística para organizar el traslado y apoyar la cadena de frío. |
| HU13 | Como personal del banco, quiero redirigir una emergencia con stock insuficiente a un centro externo para buscar una alternativa de abastecimiento. |
| HU14 | Como personal autorizado, quiero registrar muestras y resultados asociados a donaciones para determinar si una unidad puede habilitarse. |

### Distribución de capacidad

| Integrante | Desarrollo estimado (h) | Capacidad aproximada (h) | Diferencia (h) |
|---|---:|---:|---:|
| Josefa | 12 | 12 | 0 |
| Tomás | 12 | 12 | 0 |
| Ricardo | 10 | 12 | 2 |
| Matías | 11 | 12 | 1 |
| Diego | 11 | 12 | 1 |
| Total | 56 | 60 | 4 |

La carga de implementación queda equilibrada entre 10 y 12 horas por integrante. No obstante, las 4 horas de diferencia agregada no son una reserva formal ni horas reales. Josefa y Tomás alcanzan su capacidad estimada antes de contabilizar revisiones, coordinación y reuniones; existe riesgo de sobrecarga. La votación colectiva y el cambio de roles evidencian participación y rotación de liderazgo según el relato, pero no eliminan la concentración de revisiones en PO/SM. Como mejora futura se recomienda repartir revisiones técnicas y estimarlas explícitamente.

## 4. Plan operativo y secuencia de integración

El equipo acordó trabajar secuencialmente (en cascada, según su denominación), integrando historias por etapas para reducir conflictos. La mejora frente al Sprint 1 consistió en acordar fechas de inicio y término de las historias y realizar Daily Scrum para resolver dudas y bloqueos oportunamente. El calendario compartido en WhatsApp precisa las fechas y horas inicialmente distribuidas. Se utiliza como referencia del plan original, diferenciándolo del período formal informado (19–29 de noviembre). Incluye 5 horas de HU08 el día 18, fecha de la reunión inicial.

| Historia | Inicio planificado | Término planificado | Distribución diaria | Dependencias / meta |
|---|---|---|---|---|
| HU08 | 18-11 | 19-11 | 5 + 5 h | HU01; identidad, restricción y exclusión de convocatorias |
| HU09 | 20-11 | 20-11 | 6 h | HU05; consulta de stock |
| HU10 | 21-11 | 22-11 | 3 + 3 h | HU09; solicitud programada |
| HU11 | 23-11 | 23-11 | 6 h | HU09; reserva y aprobación |
| HU12 | 24-11 | 25-11 | 3 + 3 h | HU10/HU11; hoja de ruta |
| HU13 | 26-11 | 27-11 | 5 + 6 h | HU11; redirección |
| HU14 | 28-11 | 29-11 | 5 + 6 h | HU04/HU05; liberación y stock |
| Total | | | 56 h | |

El calendario documentado difiere de algunas fechas máximas recordadas inicialmente (HU10: 23, HU11: 24, HU12: 26 de noviembre y HU14: 1 de diciembre). Para comparar el plan original se utiliza la captura de WhatsApp, sin asumir que las fechas posteriores fueran acuerdos formales. La captura acredita una propuesta comunicada al equipo, no las horas efectivamente trabajadas.

**Ajuste realizado:** HU08 no se completó en su fecha acordada, por lo que el equipo discutió el bloqueo durante una Daily Scrum y decidió trasladarla al final de la secuencia y continuar con las demás historias. El orden ajustado fue HU09 → HU10 → HU11 → HU12 → HU13 → HU14 → HU08, coincidente con el orden de integración registrado. HU08 se integró el 29-11, diez días después de su plazo inicial y dentro del período informado. No se conoce la fecha exacta del acuerdo de replanificación ni el nuevo plazo formal de HU08.

La consulta y reserva de stock de HU09/HU11 deben verificarse nuevamente tras integrar HU14, porque la liberación de laboratorio afecta la disponibilidad. El cierre requiere además comprobar la integración de HU08 con HU03/HU04 y la regresión del Sprint 1.

## 5. Tareas implementables y verificaciones

Las tareas y asignaciones se extrajeron de GitHub. Cada fila incluye casos válidos y erróneos derivados de los criterios de aceptación o Definition of Done. **Se trata del diseño de verificación, no de resultados ejecutados individualmente en esta revisión.** Se deben utilizar datos sintéticos, una base aislada y correo simulado.

### HU08 — Ricardo Lagos; revisión habitual de Josefa Arriagada

| Tarea y fuente | Estimación | Verificación explícita |
|---|---:|---|
| [HU08-T1 #74](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/74) Pantalla | 2 h | **Caso válido:** Motivo y período válidos permiten continuar. **Caso erróneo:** Campos vacíos o período incoherente: rechazo. |
| [HU08-T2 #76](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/76) Códigos | 1 h | **Caso válido:** Donante existente dispone de código. **Caso erróneo:** ID inexistente: sin asociación inválida. |
| [HU08-T3 #75](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/75) Validación | 4 h | **Caso válido:** ID y código correctos verifican identidad. **Caso erróneo:** Código incorrecto: rechazo; límite de intentos: bloqueo temporal. |
| [HU08-T4 #77](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/77) Cambio código | 3 h | **Caso válido:** Enfermero autorizado y código válido actualizan datos. **Caso erróneo:** Rol o código inválido: conserva valor anterior. |

Secuencia funcional: Pantalla y códigos → validación de identidad → cambio de código → integración con HU03/HU04. Total de tareas: 10 h.

### HU09 — Josefa Arriagada; revisión habitual de Tomás Garrido

| Tarea y fuente | Estimación | Verificación explícita |
|---|---:|---|
| [HU09-T1 #58](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/58) Interfaz | 1 h | **Caso válido:** Hospital autorizado visualiza grupos/Rh. **Caso erróneo:** Centro no autorizado: denegación. |
| [HU09-T2 #59](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/59) SQLite | 2 h | **Caso válido:** Stock elegible coincide con registros. **Caso erróneo:** Vencidas, reservadas, utilizadas o bloqueadas: excluidas. |
| [HU09-T3 #60](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/60) Actualización | 2 h | **Caso válido:** Cambio confirmado se refleja al actualizar. **Caso erróneo:** Inventario vacío: cero; fallo: mensaje de error. |
| [HU09-T4 #61](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/61) Pruebas | 1 h | **Caso válido:** Cantidades coinciden con datos de prueba. **Caso erróneo:** Discrepancia detectada y documentada. |

Secuencia funcional: Interfaz → consulta de SQLite → actualización → pruebas. Total de tareas: 6 h.

### HU10 — Tomás Garrido; revisión habitual de Josefa Arriagada

| Tarea y fuente | Estimación | Verificación explícita |
|---|---:|---|
| [HU10-T1 #52](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/52) Validaciones | 1,5 h | **Caso válido:** Fecha futura, cantidad positiva, destino válido. **Caso erróneo:** Fecha pasada, cantidad no positiva, campos vacíos: rechazo. |
| [HU10-T2 #53](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/53) Persistencia | 2 h | **Caso válido:** ID único y estado Pendiente. **Caso erróneo:** Fallo de guardado: sin solicitud parcial. |
| [HU10-T3 #54](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/54) Formulario | 2,5 h | **Caso válido:** Hospital crea y consulta su solicitud. **Caso erróneo:** Rol o datos inválidos: rechazo. |

Secuencia funcional: Validaciones → persistencia → formulario y consulta. Total de tareas: 6 h.

### HU11 — Josefa Arriagada; revisión habitual de Tomás Garrido

| Tarea y fuente | Estimación | Verificación explícita |
|---|---:|---|
| [HU11-T1 #62](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/62) Formulario | 1 h | **Caso válido:** Grupo, Rh, mL positivos y motivo: pendiente. **Caso erróneo:** Cero, negativo o motivo vacío: rechazo. |
| [HU11-T2 #63](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/63) Reserva | 2 h | **Caso válido:** Volumen suficiente: reserva provisional. **Caso erróneo:** Déficit: sin reserva inválida. |
| [HU11-T3 #64](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/64) Aprobación | 2 h | **Caso válido:** Enfermero resuelve y registra decisión. **Caso erróneo:** Entrevistador, doble resolución o rechazo sin motivo: denegación. |
| [HU11-T4 #65](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/65) Integración | 1 h | **Caso válido:** Reserva y liberación mantienen inventario. **Caso erróneo:** Segunda reserva de misma bolsa: rechazo. |

Secuencia funcional: Formulario → volumen y reserva → aprobación → pruebas de integración. Total de tareas: 6 h.

### HU12 — Tomás Garrido; revisión habitual de Josefa Arriagada

| Tarea y fuente | Estimación | Verificación explícita |
|---|---:|---|
| [HU12-T1 #55](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/55) Validar despacho | 2 h | **Caso válido:** Aprobado y configuración válida recuperan datos. **Caso erróneo:** Inexistente, pendiente o configuración incompleta: rechazo. |
| [HU12-T2 #56](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/56) Hoja | 2 h | **Caso válido:** Hoja con origen, destino, horario y bolsas. **Caso erróneo:** Datos obligatorios ausentes: no se genera hoja incompleta. |
| [HU12-T3 #57](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/57) Notificación | 2 h | **Caso válido:** Envío simulado exitoso: historial. **Caso erróneo:** Fallo SMTP: error registrado y reintento. |

Secuencia funcional: Validación del despacho → hoja de ruta → notificación. Total de tareas: 6 h.

### HU13 — Diego Mellado; revisión habitual de Josefa Arriagada

| Tarea y fuente | Estimación | Verificación explícita |
|---|---:|---|
| [HU13-T1 #69](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/69) Déficit | 4 h | **Caso válido:** Déficit y centro compatible: alternativa. **Caso erróneo:** Sin centro: alerta sin inventar disponibilidad. |
| [HU13-T2 #70](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/70) Trazabilidad | 4 h | **Caso válido:** Guarda solicitud original, centro y motivo. **Caso erróneo:** Error de persistencia o duplicado: sin registro inconsistente. |
| [HU13-T3 #71](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/71) Interfaz | 3 h | **Caso válido:** Muestra centro y estado. **Caso erróneo:** Sin alternativas: alerta sin bloquear aplicación. |

Secuencia funcional: Detección de déficit → trazabilidad → interfaz y alertas. Total de tareas: 11 h.

### HU14 — Matías Palacios; revisión habitual de Josefa Arriagada

| Tarea y fuente | Estimación | Verificación explícita |
|---|---:|---|
| [HU14-T1 #66](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/66) Muestras | 3 h | **Caso válido:** Donación existente: muestra pendiente. **Caso erróneo:** Donación inexistente: rechazo. |
| [HU14-T2 #67](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/67) Resultados | 4 h | **Caso válido:** Autorizado registra resultados e historial. **Caso erróneo:** Sin permiso: rechazo; incompletos: pendiente. |
| [HU14-T3 #68](https://github.com/Fefaarriagadav/Banco-de-sangre/issues/68) Liberación | 4 h | **Caso válido:** Controles conformes y autorización: liberada. **Caso erróneo:** No conforme: bloqueada y fuera del stock. |

Secuencia funcional: Muestras → resultados → liberación/bloqueo e integración con stock. Total de tareas: 11 h.

## 6. Criterios de aceptación y condiciones de término

Los criterios completos se encuentran en las siete historias y sus tareas enlazadas en las secciones 3 y 5. Las verificaciones permiten comprobar resultados observables. Las condiciones de término se consolidan a partir de las fichas; no se atribuye al equipo una Definition of Done global formal que no se haya confirmado.

| ID | Precondición y pasos | Resultado esperado |
|---|---|---|
| CP-I01 | Donante habilitado; autoinhabilitar con identidad válida; repetir búsqueda HU03 | Excluido durante restricción; permanente no se convierte en apto |
| CP-I02 | Stock elegible A+ 750 mL en bolsas de 250, 300, 200 mL por FEFO; solicitar 500 mL | Reserva 550 mL, quedan 200 mL; diferencia visible, sin fraccionar |
| CP-I03 | Mismo stock; solicitar 800 mL | No reserva; stock intacto; evaluar flujo externo |
| CP-I04 | Crear programada válida y consultar stock antes de aprobación | Registro pendiente sin descuento inicial |
| CP-I05 | Reservar emergencia; rechazar con motivo | Liberación de bolsas aún vigentes; decisión trazable |
| CP-I06 | Despacho aprobado; generar hoja; simular fallo y reintento SMTP | Historial de ambos intentos; estados de bolsas y despacho intactos |
| CP-I07 | Déficit local y candidato externo; redirigir y repetir acción | Solicitud externa pendiente, no duplicada; stock local intacto |
| CP-I08 | Muestra pendiente; ingresar controles parciales; completar conformes y autorizar | No disponible hasta liberación y cumplimiento de vigencia/resto de reglas |
| CP-I09 | Tamizaje no conforme según reglas configuradas; consultar inventario y donante | Unidad bloqueada; verificar ajuste de inhabilitación del PR #81 y preservación de restricción permanente |
| CP-I10 | Ejecutar pruebas de Sprint 1 tras integrar cambios | Sin regresiones; documentar cualquier fallo |

**Definition of Done propuesta:** código integrado mediante PR revisado; criterios funcionales satisfechos; casos válidos, erróneos y de integración ejecutados y documentados; permisos y consistencia de datos verificados; documentación actualizada; estado real en Axosoft y conformidad del PO. Las casillas de issues por sí solas no acreditan ejecución.

## 7. Estrategia de pruebas y evidencia disponible

El equipo indicó que realizó pruebas automatizadas en Python. La captura aportada muestra una ejecución de **121 pruebas en 16,580 segundos, resultado OK**, en la rama `feature/HU8-Ricardo-Lagos`. No consta el comando exacto, fecha ni commit de esa ejecución. No se afirma que corresponda a la versión final de `main`.

| Cobertura a contrastar con los criterios | Evidencia disponible |
|---|---|
| HU08: identidad e inhabilitación | PR #82 y casos de la sección 5; cobertura específica por comprobar |
| HU09: stock por hospitales | `test_stock_hospitales`, visible en la captura |
| HU10: solicitudes programadas | PR #79 reporta pruebas de despacho programado y HU12 |
| HU11: reservas y aprobación | PR #78 y casos de integración; cobertura específica por comprobar |
| HU12: logística y errores de notificación | `test_rutas_logisticas`, visible en la captura; PR #79 |
| HU13: redirección | PR #80 y casos de integración; cobertura específica por comprobar |
| HU14: laboratorio y disponibilidad | PR #81 y verificaciones de liberación visibles en pruebas de logística |

[Directorio de pruebas](https://github.com/Fefaarriagadav/Banco-de-sangre/tree/main/tests).

- **Comando de referencia para una nueva ejecución:** `python -m unittest discover -s "tests/Sprint 2" -v` (verificar la estructura local antes de ejecutarlo).
- **Evidencia:** captura de terminal aportada por el equipo (E2). El resultado de esa ejecución es satisfactorio, pero no acredita por sí solo la cobertura de todos los criterios ni las pruebas de la versión posterior al cierre.
- PR #79 reporta 19 pruebas satisfactorias; PR #81 reporta 110 pruebas del Sprint 1 y 109 del Sprint 2, antes de integrar HU08. No deben sumarse a las 121 pruebas como si fueran una misma ejecución.

## 8. Coordinación, revisión e integración

El equipo informó que mantuvo comunicación diaria mediante un grupo de WhatsApp y realizó las Daily Scrum Meetings a través de Discord. Las reuniones permitieron identificar bloqueos, dudas y resolverlos lo antes posible. Se incorporó esta dinámica como mejora respecto al Sprint 1, junto con el acuerdo de fechas por historia.

La PO revisó normalmente el trabajo de los desarrolladores; el SM revisó el trabajo de la PO. GitHub registra la integración de los PR. Para acreditar liderazgo distribuido, adjuntar las intervenciones reales de cada integrante, acuerdos de planificación y seguimiento de bloqueos. No se afirma asistencia individual a cada Daily ni una revisión específica sin evidencia.

- **Seguimiento en Axosoft:** la grabación aportada muestra las historias y tareas, estados Completed y fichas con responsables, estimaciones, fechas y criterios. No se verificaron individualmente todas las fichas.
- **Ramas e integración:** los siete PR se integraron en GitHub; sus fechas se detallan en la sección 10.

## 9. Riesgos, ajustes y diferencias respecto del plan

| Riesgo / ajuste | Tratamiento |
|---|---|
| HU13 referencia H9 como emergencia | Conciliar con HU11 vigente |
| HU08 dice portal web; PR #82 describe códigos e inhabilitación | Verificar modalidad de interfaz y explicar ajuste si corresponde |
| Cambio de unidades a mL y FEFO (PR #78) | Actualizar criterios de HU09/HU10/HU11, probar bolsas de distinto volumen |
| Laboratorio modifica disponibilidad (HU14) | Integrar pruebas de stock, reserva y liberación |
| Inhabilitación por tamizaje (PR #81) | Documentar ajuste y verificar trazabilidad; no equivale a diagnóstico |
| Fallos de integración y correo | Pruebas de regresión y SMTP simulado |
| Carga PO/SM | Capacidad aproximada agotada por historias; riesgo de sobrecarga por revisiones y coordinación. Proponer revisión distribuida futura. |
| Retraso de HU08 | Replanificación confirmada: se movió al final para permitir continuidad del desarrollo. |
| Diferencias de fechas recordadas y calendario | Usar el calendario de WhatsApp como plan original; registrar diferencias sin atribuirles carácter de cambio formal. |
| Ajustes posteriores al cierre | El 1 de diciembre se informó el commit local `f015be7` en `feature/HUsprint2-final`, con cambios en `pantallas/stocks.py` y `BancoDeSangre.db`. Se documenta aparte del compromiso del sprint; no consta aquí su integración remota. |

## 10. Contraste de cronología con GitHub

Los merges siguientes son evidencia posterior de integración, no fechas planificadas ni prueba suficiente de aceptación. Fechas en horario de Chile.

| Historia | PR | Merge (Chile) | Fecha máxima inicial | Comparación por fecha de integración |
|---|---|---|---|---|
| HU09 | [#72](https://github.com/Fefaarriagadav/Banco-de-sangre/pull/72) | 20-11, 12:43 | 20-11 | En la fecha |
| HU10 | [#73](https://github.com/Fefaarriagadav/Banco-de-sangre/pull/73) | 20-11, 17:11 | 22-11 | 2 días antes |
| HU11 | [#78](https://github.com/Fefaarriagadav/Banco-de-sangre/pull/78) | 21-11, 13:42 | 23-11 | 2 días antes |
| HU12 | [#79](https://github.com/Fefaarriagadav/Banco-de-sangre/pull/79) | 21-11, 21:52 | 25-11 | 4 días antes |
| HU13 | [#80](https://github.com/Fefaarriagadav/Banco-de-sangre/pull/80) | 25-11, 23:49 | 27-11 | 2 días antes |
| HU14 | [#81](https://github.com/Fefaarriagadav/Banco-de-sangre/pull/81) | 27-11, 10:05 | 29-11 | 2 días antes |
| HU08 | [#82](https://github.com/Fefaarriagadav/Banco-de-sangre/pull/82) | 29-11, 19:02 | 19-11 | 10 días después; replanificada |

## 11. Evidencias y pendientes para cerrar el documento

| Pendiente | Evidencia o respuesta necesaria | Estado |
|---|---|---|
| Respaldar colaboración y planificación | Captura de WhatsApp con calendario, responsables y horas (E1). | Aportada; falta adjuntar al repositorio |
| Respaldar control de tareas | Grabación de Axosoft con historias, tareas, estados y fichas (E3). | Aportada; falta exportación o capturas individuales si se requieren |
| Acreditar pruebas del incremento | Captura de 121 pruebas OK (E2); registrar comando, fecha y commit. | Captura aportada; versión exacta pendiente |
| Acreditar aceptación | Conformidad del PO y revisión del SM para el trabajo de la PO. | Práctica informada; evidencia individual pendiente |
| Aclarar replanificación HU08 | Acuerdo de Daily Scrum en Discord (E4). | Confirmado por el equipo; fecha y acta pendientes |
| Distinguir ajustes posteriores | Commit local f015be7 del 1 de diciembre. | Informado; integración remota no comprobada |

- E1: captura de WhatsApp con calendario de 18–29 de noviembre, asignaciones y 56 horas distribuidas.
- E2: captura de terminal con 121 pruebas exitosas en 16,580 segundos; rama HU08 visible.
- E3: grabación de pantalla de Axosoft (aprox. 5 min), con listado de historias y tareas completadas y fichas de detalle. En particular se observan HU09-T1, HU11-T3, HU12-T1 y HU14-T1; se visualizan campos de fechas, responsable, estimación, criterios y, en HU11-T3, verificaciones explícitas. No se afirma que se hayan comprobado individualmente todas las fichas.
- E4: relato del equipo sobre la decisión de posponer HU08 durante una Daily Scrum; fecha exacta y acta pendientes.

## 12. Fuentes y relación con la pauta

- Registro del equipo: fechas, roles, disponibilidad, votación, seguimiento y ajustes.
- [Historias y tareas en GitHub](https://github.com/Fefaarriagadav/Banco-de-sangre/issues?q=is%3Aissue): enlaces específicos en las secciones 3 y 5.
- [Pull Requests](https://github.com/Fefaarriagadav/Banco-de-sangre/pulls?q=is%3Apr): referencias individuales en la sección 10.
- Evidencias E1–E4 descritas en la sección 11 y rúbrica de Sprint 2.

| Criterio de la pauta | Secciones que lo respaldan |
|---|---|
| Identificación del problema y visión del producto | 2 |
| Formulación de historias verificables | 3 y 5 |
| Priorización y planificación del desarrollo | 3 y 4 |
| Visión de la entrega parcial y metas del sprint | 2, 3 y 6 |
| Colaboración y distribución de responsabilidades | 1, 3 y 8 |
| Plan operativo del sprint | 3, 4, 5 y 10 |
| Traducción de requerimientos en tareas implementables | 5 |
| Diseño de tests o verificaciones | 5, 6 y 7 |

Este documento respalda la planificación. Los reportes de Daily Scrum, la Sprint Review, la ejecución del prototipo y la retrospectiva corresponden a sus apartados de evaluación respectivos.
