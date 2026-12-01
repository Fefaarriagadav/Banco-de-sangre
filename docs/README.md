# Banco de Sangre

Aplicación de escritorio desarrollada en *Python, CustomTkinter y SQLite* para gestionar donantes, registrar resultados de elegibilidad médica, buscar donantes aptos para convocatorias de donación de sangre, controlar el stock y los vencimientos, gestionar solicitudes de despacho y registrar resultados de laboratorio.

## Tabla de contenidos

1. [Requisitos](#requisitos)
2. [Instalación e inicio](#instalación-e-inicio)
3. [Organización del proyecto](#organización-del-proyecto)
4. [Funcionalidades](#funcionalidades)
   - [HU01: Registro de donantes](#hu01-registro-de-donantes)
   - [HU02: Registro del resultado médico](#hu02-registro-del-resultado-médico)
   - [HU03: Búsqueda de donantes aptos y envío de correos](#hu03-búsqueda-de-donantes-aptos-y-envío-de-correos)
   - [H4: Habilitación temporal de donantes](#h4-habilitación-temporal-de-donantes)
   - [H5: Registro de donaciones](#h5-registro-de-donaciones)
   - [H6: Vencimientos, alertas y stock](#h6-vencimientos-alertas-y-stock)
   - [Alertas de sobreabastecimiento y redistribución](#alertas-de-sobreabastecimiento-y-redistribución)
   - [HU10: Despacho programado](#hu10-despacho-programado)
   - [Solicitudes de emergencia y redirección](#solicitudes-de-emergencia-y-redirección)
   - [HU12: Hoja de ruta logística](#hu12-hoja-de-ruta-logística)
   - [Inhabilitación voluntaria](#inhabilitación-voluntaria)
   - [HU14: Control de muestras y resultados de laboratorio](#hu14-control-de-muestras-y-resultados-de-laboratorio)
5. [Configuración del correo electrónico](#configuración-del-correo-electrónico)
6. [Integración con H7](#integración-con-h7)
7. [Seguridad y consideraciones](#seguridad-y-consideraciones)
8. [Pruebas](#pruebas)
9. [Dependencias](#dependencias)
10. [Decisiones pendientes](#decisiones-pendientes)

## Requisitos

- Python 3.10 o superior con Tkinter y un entorno gráfico.
- Las dependencias indicadas en requirements.txt.
- Para utilizar el envío de correos, una cuenta Gmail configurada con verificación en dos pasos y contraseña de aplicación.

## Instalación e inicio

Desde la raíz del proyecto, ejecuta en PowerShell:

```powershell
python -m pip install -r requirements.txt
python scripts/crear_base_demo.py
$env:BANCO_SANGRE_BD = Join-Path $PWD "BancoDeSangre_demo.db"
python pantalla.py
```

Si la base de demo ya existe, puedes omitir su creación. Ingresa con el ID `1` como **Entrevistador**. Para probar el acceso de centros, elige **Hospital/Clínica** y selecciona **Hospital de demostración**. Para probar como **Enfermero**, usa la [demo de laboratorio](#demo-opcional).

En macOS, ejecuta los dos primeros comandos con `python3` y abre la demo con `BANCO_SANGRE_BD="$PWD/BancoDeSangre_demo.db" python3 pantalla.py`.

La aplicación utiliza `BancoDeSangre.db` en la raíz cuando `BANCO_SANGRE_BD` está sin definir. Si el archivo falta, la aplicación crea el esquema. El ingreso de personal requiere un empleado registrado. Para volver a la base habitual en PowerShell, ejecuta `Remove-Item Env:BANCO_SANGRE_BD -ErrorAction SilentlyContinue` antes de abrir la aplicación.

> *Antes de actualizar una instalación existente:* respaldar BancoDeSangre.db. La inicialización agrega los elementos de H6 a la base existente sin borrar las donaciones, pero un respaldo previo evita sorpresas.

## Organización del proyecto

| Ruta | Descripción |
|------|-------------|
| pantalla.py | Punto de entrada principal de la aplicación. |
| pantallas/ | Interfaz: inicio de sesión, menú principal, registro de donantes (HU01), resultado médico (HU02), búsqueda de donantes (HU03) y vistas de alertas y stock (H6). |
| servicios/ | Consultas, validaciones, permisos, elegibilidad (elegibilidad.py), donaciones (donaciones.py), vencimientos (vencimientos.py), alertas de stock (alertas_stock.py) y envío de correos (enviar_correos.py). |
| datos/ | Configuración de la ruta de la base de datos e inicialización de tablas. |
| scripts/ | Utilidades de ejecución manual, como actualizar_vencimientos.bat (Windows). |
| tests/ | Pruebas automatizadas con bases temporales. |
| BancoDeSangre.db | Base de datos SQLite ubicada en la raíz. |
| .env | Configuración local de las credenciales para el envío de correos. |
| .gitignore | Archivos y credenciales excluidos del control de versiones. |

## Funcionalidades

### HU01: Registro de donantes

Permite registrar donantes mediante un formulario en CustomTkinter, validando sus datos y almacenándolos en SQLite con un identificador único.

Si el peso ingresado es inferior a 50 kg, el formulario guarda al donante como **Donante NO apto temporalmente**. El umbral está definido directamente en [el formulario de registro](../pantallas/agregar_donante.py).

### HU02: Registro del resultado médico

En **Actualizar habilitación**, el Entrevistador busca al donante por ID y registra su elegibilidad.

Los estados disponibles son:

- Donante apto.
- Donante NO apto temporalmente.
- Donante NO apto PERMANENTEMENTE.

La elegibilidad se actualiza directamente en la columna ELEGIBLE de la tabla DONANTES.

### HU03: Búsqueda de donantes aptos y envío de correos

Permite al entrevistador:

- Filtrar donantes por grupo sanguíneo (A, B, AB u O) y factor Rh (positivo o negativo).
- Consultar donantes registrados como aptos (se excluyen los que tienen una inhabilitación vigente, ver H4).
- Visualizar una tabla con el ID, grupo sanguíneo y factor Rh.
- Consultar el total de donantes aptos encontrados.
- Limpiar los filtros y actualizar los resultados.
- Visualizar mensajes de validación que desaparecen automáticamente después de cinco segundos.
- Confirmar el envío de invitaciones por correo electrónico.
- Enviar mensajes individuales utilizando Gmail mediante smtplib.
- Visualizar la cantidad de correos aceptados para envío y los fallidos.

Las direcciones de correo se obtienen de la base de datos, pero no se muestran en la tabla de resultados.

La aplicación vuelve a consultar la elegibilidad antes de preparar el envío para reducir el riesgo de contactar a donantes cuyo estado haya cambiado.

*Flujo de uso:*

1. El entrevistador selecciona el grupo sanguíneo y factor Rh.
2. Presiona *Buscar*.
3. El sistema consulta SQLite y muestra los donantes aptos.
4. El entrevistador presiona *Enviar correo*.
5. El sistema vuelve a comprobar la elegibilidad registrada y solicita confirmación.
6. Al confirmar, servicios/enviar_correos.py envía las invitaciones.
7. Se presenta el número de correos aceptados y fallidos.

Los envíos se realizan individualmente, evitando compartir las direcciones de correo entre destinatarios.

### H4: Habilitación temporal de donantes

Extiende el resultado médico de HU02. En **Actualizar habilitación**, solo el rol *Entrevistador* puede cambiar el estado de un donante. Si se intenta guardar con otro rol o con un empleado inexistente, el servicio rechaza el cambio.

- *NO apto temporalmente* exige un período con fecha de inicio y fecha de fin (DD-MM-AAAA). Se rechaza si falta alguna, si la fecha no existe (por ejemplo, 31-02), si el fin es anterior al inicio, si el inicio es futuro o si el fin ya pasó. Inicio y fin iguales son válidos. Ante cualquier rechazo se conserva el estado anterior y no se escribe historial.
- *Apto* y *NO apto PERMANENTEMENTE* no dejan período guardado.
- El período se guarda en INHABILITACION_INICIO e INHABILITACION_FIN de DONANTES.
- Cada cambio exitoso queda en la tabla HISTORIAL_HABILITACION (estado anterior, estado nuevo, fechas y empleado).
- La búsqueda de candidatos de HU03 excluye a los donantes con restricción vigente, incluido el último día del período. Cuando el período termina, el donante vuelve a aparecer. Los registros antiguos marcados como temporales y sin fechas siguen excluidos.
- La actualización de la base (inicializar_base) agrega las columnas e historial sin perder datos y puede ejecutarse varias veces sin efectos adicionales.

### H5: Registro de donaciones

Permite al *Enfermero* registrar la extracción de una unidad de sangre. Solo ese rol puede hacerlo: Entrevistador, empleados inexistentes o sin identificar son rechazados. Cada registro de DONACIONES representa una unidad del modelo actual y la cantidad se guarda en centímetros cúbicos (cc).

*Datos que se guardan:* identificador autoincremental, donante, cantidad, grupo sanguíneo y Rh (tomados del donante), fecha de extracción, fecha de vencimiento (ver H6), estado Disponible y ubicación.

*Validaciones:*

- El donante debe existir (ID entero positivo) y estar habilitado en la fecha de extracción. Se admiten las restricciones temporales cuyo período ya terminó.
- **Cantidad por extracción.** El servicio acepta valores finitos de 0,1 a 450 cc, ambos inclusive.
- Si algo falla, no se escribe nada: la donación, el cambio de elegibilidad y el historial se guardan juntos o no se guarda ninguno.

*Ubicación de la donación:* cada unidad se asigna a un refrigerador según su grupo sanguíneo, sin importar el Rh, y se guarda en la columna UBICACION.

| Grupo sanguíneo | Ubicación |
|-----------------|-----------|
| O | Refrigerador 1 |
| A | Refrigerador 2 |
| B y AB | Refrigerador 3 |

La búsqueda de sangre por grupo y Rh (buscar_sangre) devuelve, para cada unidad, su ID, cantidad, grupo, Rh y ubicación.

*Inhabilitación automática tras la extracción:* al registrar una donación el donante pasa a NO apto temporalmente durante un período de espera que depende de su sexo:

| Sexo | Espera | Ejemplo (extracción el 13-11-2026) |
|------|--------|------------------------------------|
| Masculino | 3 meses | Inhabilitado hasta el 12-02-2027; habilitado desde el 13-02-2027 |
| Femenino | 4 meses | Inhabilitada hasta el 12-03-2027; habilitada desde el 13-03-2027 |

- La inhabilitación comienza el día de la extracción y termina el día anterior a la fecha de habilitación.
- Si el mes de destino tiene menos días, la fecha se ajusta al fin de mes (extracción masculina el 30-11-2026: habilitación el 28-02-2027).
- Un sexo no reconocido produce un error y no se registra la donación.
- También se actualiza FECHA_ULTIMA_DONACION y se agrega un registro a HISTORIAL_HABILITACION.
- Como el donante queda no apto, un segundo registro mientras dure la espera es rechazado.

### H6: Vencimientos, alertas y stock

Cada registro de DONACIONES representa una unidad del modelo actual.

#### H6-T1: Registro y actualización de vencimientos

*Al registrar una donación:*

- La fecha de extracción se obtiene según la zona horaria America/Santiago.
- El vencimiento se calcula automáticamente desde la extracción.
- Se guarda la fecha de vencimiento y el estado Disponible.
- La confirmación del registro muestra el vencimiento calculado.

La vida útil se configura mediante VIDA_UTIL_DIAS en servicios/vencimientos.py. Su valor inicial es *20 días*, conservando la regla previa del proyecto. Este valor es provisional (ver [Decisiones pendientes](#decisiones-pendientes)).

La unidad permanece vigente durante toda su fecha de vencimiento. A las 00:00 del día siguiente corresponde marcarla como Vencida.

*Validaciones y estados:*

- El servicio permite guardar vencimientos con formato DD-MM-AAAA y los almacena como AAAA-MM-DD.
- Rechaza fechas ausentes, inexistentes o anteriores a la extracción, sin sustituir un valor válido por un dato inválido.
- Los registros con fechas ausentes o inconsistentes quedan como Pendiente de revisión al ejecutar la actualización.
- Las unidades usadas, descartadas o vencidas no se reactivan automáticamente.
- Tampoco se permite extender la vigencia de una unidad que ya caducó.

*Actualización automática:*

Los vencimientos se actualizan:

- Al iniciar la aplicación.
- Al detectar un cambio de día mientras está abierta (se comprueba cada minuto).
- Antes de consultar el resumen o el detalle de stock.

No se ejecutan procesos con la aplicación cerrada. Al volver a abrirla se actualizan los vencimientos pendientes.

También puede ejecutarse sin interfaz desde la raíz del proyecto:

```powershell
python -m servicios.vencimientos
```

En Windows se incluye scripts/actualizar_vencimientos.bat. Este archivo *no* registra la tarea automáticamente ni instala una tarea programada: cada instalación debe configurarla y verificar su ejecución.

#### H6-T2: Alertas y stock en la ventana principal

*Panel "Próximos a expirar"* (lateral derecho de la ventana principal):

- Lista desplazable de unidades disponibles próximas a vencer.
- Identificador de unidad, grupo sanguíneo, factor Rh y vencimiento.
- Indicaciones "Vence hoy", "Vence mañana" o "En N días".
- Fecha y hora de la última actualización.
- Botón para actualizar manualmente.
- Orden por vencimiento: primero las unidades que requieren atención más pronto.

*Sección "Stocks"* (accesible desde el menú lateral):

- Totales disponibles para los ocho grupos sanguíneos y factores Rh.
- Cantidad de unidades y litros por grupo/Rh.
- Próximo vencimiento de cada grupo/Rh.
- Detalle de unidades con fechas de extracción y vencimiento.
- Tablas con desplazamiento y actualización manual y automática.

Las vistas de H6 se refrescan al mostrarse y al cambiar el minuto, además de permitir actualización manual.

*Reglas de disponibilidad y alertas:*

- El registro de H5 y la columna CANTIDAD utilizan centímetros cúbicos (cc). El resumen y la vista Stocks convierten esas cantidades a litros solo al mostrarlas (450 cc = 0,45 litros). Los datos almacenados no se modifican.
- La ventana de alerta inicial es de *7 días*, configurable mediante DIAS_ALERTA en servicios/vencimientos.py. Incluye hoy y el séptimo día.
- El stock disponible *excluye*:
  - Unidades vencidas, usadas, descartadas o reservadas.
  - Registros con fechas ausentes, inválidas o inconsistentes.
  - Extracciones futuras.
  - Cantidades ausentes, no positivas o no finitas.
- H6 conserva los datos originales inconsistentes para su revisión; los registros revisables se identifican como Pendiente de revisión.
- La fecha de vencimiento permanece vigente durante todo ese día; la unidad pasa a Vencida a partir del día siguiente, según la zona horaria America/Santiago.

### Alertas de sobreabastecimiento y redistribución

Detecta grupos sanguíneos con exceso de stock y sugiere hospitales a los que redistribuir unidades (servicios/alertas_stock.py y pantallas/alertas_redistribucion.py).

- Cada combinación grupo/Rh tiene un *umbral máximo* en la tabla UMBRALES.
- Se genera una alerta cuando las unidades Disponible superan el umbral (igual al umbral no alerta). La alerta indica stock, umbral y excedente.
- Un umbral en 0 alerta desde la primera unidad. Los grupos sin umbral y los umbrales negativos o vacíos se omiten.
- Solo se cuentan unidades en estado Disponible.
- El botón *Ver Destinos* muestra los hospitales de la tabla HOSPITALES que requieren ese grupo y Rh (con cantidad requerida mayor que 0). La consulta no modifica el inventario.
- *Actualizar Alertas* vuelve a consultar. Sin alertas, la pantalla indica "Niveles normales".

### HU10: Despacho programado

Selecciona un centro registrado en **Hospital/Clínica**, confirma el acceso y abre
**Programar despacho** desde el inventario. Completa grupo sanguíneo, factor Rh y cantidad de bolsas de sangre (un entero
positivo). Elige día, mes, año, hora y minuto en los selectores. Confirma la
dirección de entrega que se muestra, tomada del centro con el que ingresaste.
Por ahora se admite cualquier fecha y hora futura en `America/Santiago`, sin un
plazo adicional de anticipación.

Al guardar, la aplicación muestra el identificador y el estado **Pendiente**.
En **Mis solicitudes** se pueden volver a consultar los datos del centro activo,
incluso después de reiniciar. La solicitud pendiente no reserva ni descuenta stock.

El prototipo usa el catálogo `CENTROS_MEDICOS` como criterio de acceso. El servicio
verifica el centro al registrar y consultar. La selección de HU09 no autentica a
la persona que usa la aplicación. La inicialización conserva el catálogo existente
y crea las tablas faltantes. La base ficticia generada con
`python scripts/crear_base_demo.py` incluye el **Hospital de demostración** para probar
el flujo usando `BANCO_SANGRE_BD` con la ruta de esa base.

### Solicitudes de emergencia y redirección

Desde el inventario de **Hospital/Clínica**, pulsa **Solicitar emergencia** e ingresa el grupo sanguíneo, el factor Rh, el volumen en mL y el motivo. Si la reserva de bolsas completas propone un volumen distinto, la aplicación pide confirmar la cantidad. El centro puede seguir el estado en **Mis solicitudes**.

El Enfermero abre **Solicitudes de despacho** para revisar, aprobar o rechazar solicitudes pendientes. Si el stock propio es insuficiente para una emergencia, puede usar **Derivar a centro externo** y elegir un destino disponible. La vista **Redirigidas** permite consultar estas solicitudes.

### HU12: Hoja de ruta logística

1. Ingresa como **Enfermero**. Abre **Solicitudes de despacho** y selecciona **Aprobadas**.
2. En una solicitud con bolsas asignadas, pulsa **Generar hoja de ruta**. Para un despacho programado se usan el destino, la fecha y el horario registrados. En una emergencia, la dirección se carga desde el catálogo del centro solicitante. Selecciona el día, mes, año, hora y minuto del traslado en hora de Santiago. El centro debe tener una dirección registrada para que se pueda generar la hoja.
3. La hoja se guarda con el número y tipo de solicitud, origen, destino, fecha, horario, bolsas asignadas y la ficha de transporte configurada. **Consultar hoja de ruta** vuelve a abrir la misma hoja y su historial.
4. Pulsa **Notificar a logística** para enviar la hoja al departamento interno que coordina el traslado. La hoja conserva los datos del hospital de destino. El historial indica fecha, empleado, destinatario y resultado. Ante un fallo, puedes usar **Reintentar notificación**. Si la aplicación se cierra durante un intento, espera cinco minutos y verifica con logística si recibió el correo antes de reintentarlo.

El estado **Enviado** indica aceptación por el servidor SMTP. La confirmación de recepción y la entrega física son eventos distintos. Generar, consultar o enviar una hoja conserva el estado de la solicitud y de las bolsas.

Agrega estas variables al `.env` de la aplicación y reinicia el programa. El inventario vigente maneja un producto sin distinguir hemocomponentes. El equipo debe cargar el nombre de ese producto y su ficha validada de transporte. La aplicación requiere los cuatro primeros valores para generar una hoja.

```dotenv
HU12_ORIGEN=
HU12_PRODUCTO=
HU12_REQUISITOS_TERMICOS=
HU12_INSTRUCCIONES_TRANSPORTE=
HU12_CORREO_LOGISTICA=
```

`HU12_CORREO_LOGISTICA` contiene la dirección de la casilla interna que recibe todas las hojas. Si falta la dirección o su formato es inválido, el intento queda como **Fallido** antes de conectar con SMTP.

La aplicación inicia sesión en SMTP con `CORREO_REMITENTE` y su `CONTRASENA_APP`. El personal de Logística usa su propio acceso para abrir el buzón receptor. Las pruebas de HU12 utilizan un servidor SMTP simulado.

```bash
python -m unittest discover -s "tests/Sprint 2" -p "test_rutas_logisticas.py" -v
```

### Inhabilitación voluntaria

En la pantalla de inicio, el donante puede elegir **Inhabilitación voluntaria** e ingresar con su ID y código. Si elige una restricción temporal, debe indicar el inicio y el fin del período.

### HU14: Control de muestras y resultados de laboratorio

El rol Enfermero accede desde «Muestras de laboratorio». Los permisos
también se validan en los servicios.

#### Muestras y resultados

- Registro de varias muestras por donación existente, con ID único,
  fecha, hora y responsable.
- Listado de muestras y donaciones con filtros por identificador,
  responsable, situación y grupo sanguíneo/Rh.
- Al registrar una muestra, la unidad queda pendiente de análisis
  y sale del stock disponible.
- Los controles obligatorios son VIH 1/2, hepatitis B, hepatitis C,
  HTLV I/II, Chagas y sífilis.
- «Completar informe» permite registrar todos los controles juntos,
  con selección exclusiva: Pendiente, Negativo o Positivo.
- El formulario individual permite corregir un control puntual.
  Las correcciones requieren motivo y conservan las versiones anteriores.
- Las unidades vencidas y sus muestras se ocultan del listado operativo,
  conservando sus datos e historial.

#### Liberación, bloqueo y stock

La evaluación considera todas las muestras de la donación:

- Un resultado No conforme bloquea la unidad.
- Los controles incompletos o un catálogo obligatorio vacío impiden liberarla.
- Los controles completos y conformes requieren autorización explícita
  de un Enfermero, indicando un motivo.
- Una nueva muestra o modificación de resultados revoca la autorización
  anterior y vuelve a evaluar la unidad.
- La liberación no reactiva unidades vencidas, usadas, descartadas o reservadas.

Stock muestra las unidades disponibles y las unidades en revisión
en sectores separados. Las pendientes, bloqueadas o vencidas no se
consideran disponibles para despacho.

Los controles de disponibilidad y laboratorio también se aplican
a reservas, despachos y logística. Se conserva la trazabilidad
de las evaluaciones y autorizaciones.

#### Inhabilitación del donante

Un resultado No conforme en los controles de tamizaje configurados
inhabilita temporalmente al donante, sin fecha de término y pendiente
de revisión. Una inhabilitación permanente existente se conserva.

Un negativo posterior, incluso en otra muestra, no rehabilita
automáticamente al donante: requiere revisión y habilitación manual
por personal autorizado.

El historial identifica responsable, fecha, motivo, muestra,
resultado y versión. La automatización se aplica al guardar resultados
nuevos o nuevas versiones; no procesa resultados anteriores retrospectivamente.

El sistema registra resultados informados; no realiza análisis físicos
ni emite diagnósticos médicos. Un tamizaje positivo no constituye
por sí solo un diagnóstico confirmado.

#### Configuración y ejecución

Con la aplicación cerrada y `BancoDeSangre.db` respaldada,
ejecuta el siguiente comando desde la raíz. El script actúa sobre ese archivo.

```powershell
python scripts/configurar_catalogo_hu14.py
```

Este script aplica las migraciones y configura los controles obligatorios
sin crear resultados ni autorizaciones. Puede repetirse sin duplicarlos.
Si existen autorizaciones incompatibles con nuevos requisitos,
detiene la carga del catálogo para que sean revisadas.

Para abrir la base normal:

```powershell
Remove-Item Env:BANCO_SANGRE_BD -ErrorAction SilentlyContinue
python pantalla.py
```

No requiere dependencias adicionales a requirements.txt.
Las bases y respaldos locales no deben incluirse en los commits.

#### Demo opcional

```powershell
python scripts/crear_demo_hu14.py
$env:BANCO_SANGRE_BD = Join-Path $PWD "BancoDeSangre_HU14_demo.db"
python pantalla.py
```

El generador imprime los accesos y escenarios disponibles. Ingresa con ID `1` como **Enfermero** o con ID `2` como **Entrevistador**.
No sobrescribe una demo existente. Sus resultados son ficticios
y no tienen validez clínica.

## Configuración del correo electrónico

La aplicación utiliza Gmail mediante el servidor SMTP y la biblioteca smtplib, incluida en Python.

### 1. Preparar la cuenta Gmail

Es necesario disponer de una cuenta Gmail con:

- Verificación en dos pasos activada.
- Una contraseña de aplicación generada para el sistema, cuando esta opción esté disponible.

### 2. Crear el archivo .env

En la raíz del proyecto, crear un archivo llamado .env con la siguiente estructura:

```dotenv
CORREO_REMITENTE=ejemplo@gmail.com
CONTRASENA_APP=contraseña_de_aplicacion
```

Reemplazar los valores de ejemplo por las credenciales correspondientes.

*Importante:* el archivo .env no debe subirse a GitHub. Debe estar incluido en .gitignore.

## Integración con H7

H7 debe obtener el stock vigente mediante el servicio de H6:

```python
from servicios.vencimientos import consultar_stock_detallado

datos = consultar_stock_detallado()

for total in datos["totales"]:
    grupo = total["grupo"]
    rh = total["rh"]
    unidades = total["unidades"]
    litros = total["litros"]
    proximo_vencimiento = total["proximo_vencimiento"]
```

## Seguridad y consideraciones

- Las credenciales del correo se almacenan localmente en .env.
- No deben incluirse contraseñas ni información confidencial en el repositorio.
- Los correos electrónicos de los donantes permanecen ocultos en la tabla de HU03.
- El sistema requiere confirmación antes de iniciar el envío.
- Las invitaciones reales solo deben enviarse a donantes que hayan autorizado recibir comunicaciones.
- Antes de utilizar el envío con donantes reales, se deben completar las validaciones de consentimiento, vigencia de elegibilidad, prevención de duplicados y registro de envíos.
- El envío mediante SMTP todavía requiere mejoras de rendimiento para convocatorias masivas.

## Pruebas

Para ejecutar toda la suite, corre ambos comandos desde la raíz del proyecto:

```powershell
python -m unittest discover -s "tests/Sprint 1" -v
python -m unittest discover -s "tests/Sprint 2" -v
```

Para ejecutar solo las pruebas de vencimientos (H6):

```powershell
python -m unittest discover -s "tests/Sprint 1" -p "test_vencimientos.py" -v
```


Las pruebas utilizan datos ficticios y bases temporales, sin modificar la base real. Las de H6 cubren persistencia, validaciones, cambios de mes y año, corte horario chileno, migración y actualización automática.

Ejemplos de archivos de prueba por sprint:

| Archivo | Qué verifica |
|---------|--------------|
| test_registro_donantes.py | Registro de donantes (HU01): persistencia, ID automático, y rechazo de nombre/apellido vacíos, fechas inválidas, peso no numérico o no positivo, email inválido, listas sin seleccionar, y rol no autorizado. |
| test_elegibilidad.py | Búsqueda de donantes, registro y actualización de resultados (HU02), permisos e historial. |
| test_habilitacion.py | H4: períodos de inhabilitación, rechazos que conservan el estado, candidatos vigentes, vencimiento de la restricción, historial y migración sobre una copia de la base temporal. |
| test_pedir_donaciones.py | HU03: filtros, búsqueda, revalidación, confirmación y envío de correos (SMTP simulado, sin envíos reales). |
| test_registro_donaciones.py | H5: registro de donaciones, límite de 450 cc, ubicación por grupo, inhabilitación por sexo, fechas de fin de mes, permisos y reversión ante errores. |
| test_vencimientos.py | H6-T1: persistencia, validaciones, cambios de mes y año, corte horario chileno, migración y actualización automática. |
| test_stock_vencimientos.py | H6-T2: pantallas de Stocks y panel "Próximos a expirar", actualización y temporizadores. |
| test_integracion_h5_h6.py | Flujo completo H5 + H6: del formulario de donación al stock, vencimiento y estado Vencida. |
| test_alertas_redistribucion.py | Alertas de sobreabastecimiento, sugerencias de redistribución y su pantalla. |
| test_resultados_analisis.py (Sprint 2) | HU14: permisos, informes, correcciones, versiones, inhabilitación y reversión ante fallos. |

Para ejecutar un solo archivo, selecciona su sprint y pasa su nombre con `-p`:

```powershell
python -m unittest discover -s "tests/Sprint 1" -p "test_registro_donaciones.py" -v
```

La prueba de migración de `test_habilitacion.py` copia la base temporal que crea en su preparación.

El envío de correos debe probarse inicialmente con direcciones controladas por el equipo.

## Dependencias

Las dependencias externas del proyecto se encuentran en requirements.txt:

- customtkinter>=5.2,<6: interfaz gráfica.
- python-dotenv>=1.0,<2: lectura de variables de entorno.
- tzdata>=2025.2: disponibilidad de la zona horaria America/Santiago en Windows.

Otras bibliotecas utilizadas, como sqlite3, smtplib, email, os y pathlib, forman parte de la biblioteca estándar de Python.

## Decisiones pendientes

- *Vida útil de las unidades (VIDA_UTIL_DIAS):* actualmente es de 20 días, regla provisional heredada del proyecto. Podría ser de hasta 35 días; el equipo debe acordar y validar el valor definitivo.
- *Reglas de donación:* confirmar con el equipo (y con la normativa aplicable) la espera por sexo (3 meses hombres, 4 meses mujeres), la cantidad máxima de 450 cc y el umbral de peso de 50 kg.
