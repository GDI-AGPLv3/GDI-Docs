# Vincular Documentos

Vincular un documento a un expediente significa incorporarlo como parte oficial del trámite. Solo los documentos firmados pueden quedar vinculados de forma definitiva. Esta página describe el proceso completo: vincular un documento ya existente o crear uno nuevo que se vincule al firmarse (o quede propuesto), confirmar la vinculación, y gestionar las propuestas pendientes.

!!! video "Video tutorial"
    **GDI — Vincular un documento existente a un expediente**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/ckvjpDItsK4?list=PLRIZqApsdJ12JCSzhUxaZ73AheVHUEpDq" title="GDI — Vincular un documento existente a un expediente" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>

    **GDI — Crear y vincular un documento nuevo al firmar**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/bigzNLoiFrs?list=PLRIZqApsdJ12JCSzhUxaZ73AheVHUEpDq" title="GDI — Crear y vincular un documento nuevo al firmar" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>

---

## Iniciar la vinculación

Hay dos formas de abrir el mismo modal:

- Desde la pestaña **Docs Oficiales** del detalle del expediente, con el botón **"Vincular Documento"** ubicado en la parte inferior de la lista de documentos.
- Desde el menú **Acciones** del encabezado del expediente, con la opción **"Vincular Documentos"**.

En ambos casos el sistema primero verifica los permisos (muestra *"Verificando permisos..."* un instante):

| Tu permiso en el expediente | Qué ves |
|-----------------------------|---------|
| Podés vincular (administrador o sector asignado) | El modal completo, con **«Vincular»** y **«Proponer al expediente»** |
| Solo podés ver el expediente | El modal en modo «solo proponer»: arriba, la franja *"No podés vincular en este expediente: lo que elijas queda como propuesta."* No aparece la pestaña Nuevo Documento |
| No ves el expediente | El aviso **"Sin permisos para actuar sobre este expediente"** |

Se abre el modal **"Vincular Documento — &lt;número&gt;"**, que tiene dos pestañas:

- **Documentos Existentes**: el flujo clásico de buscar y seleccionar un documento ya firmado para vincularlo.
- **Nuevo Documento**: crear un documento nuevo que, al firmarse, se vincula a este expediente (vinculación automática) o queda propuesto.

!!! info "Dos formas de vincular"
    Usa **Documentos Existentes** cuando el documento ya está creado (y normalmente firmado). Usa **Nuevo Documento** cuando todavía no existe y querés que se incorpore solo al expediente en el momento en que se firme.

---

## Modal "Vincular Documento" — pestaña Documentos Existentes

![Modal vincular documento](../capturas/vincular-documento-modal.png)

La pestaña **Documentos Existentes** permite buscar y seleccionar un documento existente para vincularlo al expediente.

### Buscador

En la parte superior del modal hay un campo de búsqueda con el texto guía: *"Selecciona el documento a vincular o busca por número o referencia."* Se puede buscar por:

- Número oficial del documento (ej: `IF-2026-00000134`)
- Referencia o título del documento

!!! info "Qué documentos se listan"
    - Sin escribir nada, la tabla lista los documentos **firmados del sector del usuario**. Los borradores y los documentos en proceso de firma no aparecen: no se pueden vincular.
    - Si el texto ingresado tiene forma de **número oficial**, la búsqueda se hace en **todo el sistema** y el resultado se marca con una etiqueta **"Global"** u **"Oficial"**. Es la forma de vincular un documento de otro sector.
    - Si el expediente **no** es reservado, los documentos reservados quedan excluidos de la búsqueda.

!!! note "Si buscás un documento reservado desde un expediente común"
    No aparece. Cuando una búsqueda no trae resultados, debajo dice: *«Los documentos reservados solo se pueden vincular a un expediente reservado.»* El aviso sale siempre que no hay resultados, exista o no el documento que buscabas. Ver [Documentos reservados](#documentos-reservados).

### Tabla de resultados

Los documentos se muestran en una tabla paginada con las siguientes columnas:

| Columna | Descripción |
|---------|-------------|
| **Última modificación** | Fecha de la última edición del documento |
| **Sector Creador** | Sector que creó el documento, mostrado como badge de color |
| **Último Editor** | Avatar y nombre del usuario que editó por última vez |
| **Tipo** | Sigla del tipo de documento (ej: CONST, RESOL, IF, DICTA) |
| **Referencia** | Título descriptivo del documento |
| **Número** | Número oficial del documento, con botón para copiar |

### Paginación

La tabla muestra 10 documentos por página. En la parte inferior se indica la página actual y el total (ej: *"Página 2 de 10 (10 documentos)"*) con botones **"Anterior"** y **"Siguiente"** para navegar.

### Botones del modal

| Botón | Acción |
|-------|--------|
| **Cancelar** | Cierra el modal sin vincular nada |
| **Continuar** | Pasa al segundo paso (vista previa y confirmación). Solo se habilita con un documento seleccionado |

La selección es **de a un documento por vez**: al elegir una fila, sobre los botones aparece la tarjeta *"Seleccionado: &lt;número&gt; - &lt;referencia&gt;"*.

---

## Segundo paso: vista previa y confirmación

![Vista previa del documento elegido, con los botones Vincular, Proponer al expediente y Volver](../capturas/vincular-vista-previa.png)

Al presionar **"Continuar"** el modal cambia de paso (no se abre una ventana nueva) y muestra:

| Elemento | Descripción |
|----------|-------------|
| **Vista previa PDF** | Preview del documento seleccionado con su membrete y contenido |
| **Panel lateral** | Documento seleccionado, sector creador y resumen automático del documento |
| **Aviso de confirmación** | Cartel azul **"Atención"**: *"Al presionar Vincular, el documento &lt;número&gt; será vinculado al Expediente."* |

### Botones del paso de confirmación

Los botones están apilados en el panel derecho:

| Botón | Acción |
|-------|--------|
| **Vincular** | Incorpora el documento al expediente como documento oficial. Solo aparece si podés vincular |
| **Proponer al expediente** | Deja el documento como **propuesta**: *"Queda pendiente hasta que un responsable lo acepte o rechace."* Si no podés vincular, es el único botón |
| **‹ Volver** | Regresa al buscador sin vincular ni proponer |

Después de proponer, el modal se cierra y aparece la ventana **"Documento propuesto"**: *"El documento fue propuesto en el expediente. Quien tenga permisos para actuar sobre el expediente lo verá y podrá aprobarlo o rechazarlo."* Tocá **"Entendido"** para cerrarla.

!!! info "Cuándo conviene proponer"
    Proponer sirve cuando el documento tiene que entrar al expediente pero lo tiene que aprobar el área responsable. Ejemplo: en la Municipalidad del Futuro, Legal ve un expediente de Obras Públicas y propone su dictamen; Obras Públicas lo acepta o lo rechaza desde **Vinculaciones Propuestas**.

!!! warning "Cuándo no se puede proponer"
    GDI no deja proponer un documento que **ya está propuesto** a ese expediente y espera respuesta, uno que **ya está vinculado**, ni proponer a un expediente **archivado**. En esos casos muestra el motivo.

!!! info "Un documento que ya está vinculado"
    Si elegís **Vincular** con un documento que ya está vinculado a ese expediente, GDI no lo vincula de nuevo y avisa que ya está vinculado. El documento sigue una sola vez en **Docs Oficiales**.

---

## Crear y vincular un documento nuevo (vinculación automática)

Además de vincular documentos ya existentes, podés crear un documento nuevo directamente desde el expediente. Al firmarse, el documento hace una de estas dos cosas:

- **Se vincula solo** al expediente (opción por defecto), sin esperar que nadie acepte una propuesta.
- **Queda propuesto** al expediente, si destildás la casilla **"Vincular automáticamente cuando se firme"**. El responsable lo ve en **Documentos propuestos** y decide si lo acepta.

### 1. Pestaña "Nuevo Documento" del modal

![Pestana Nuevo Documento](../capturas/vincular-nuevo-documento.png)

En el modal **"Vincular Documento — &lt;número&gt;"**, abrir la pestaña **"Nuevo Documento"**. El texto guía indica: *"Crea un documento nuevo y vinculalo a este expediente al firmar."* Completar los campos:

| Campo | Descripción |
|-------|-------------|
| **Tipo de Documento** | Obligatorio. Buscador que filtra por nombre o sigla del tipo (ej: IF, RESOL, NOTA) |
| **Referencia** | Título descriptivo del documento a crear |

Presionar **"Crear y Vincular"**. El sistema abre el editor del documento ya con el expediente cargado como destino de la vinculación.

### 2. Editor del documento: "Proponer vinculación (opcional)"

![Editor con vinculacion automatica](../capturas/vincular-automatico-firma.png)

En el editor (título **"Crear Documento: TIPO - Nombre"**), además de redactar el contenido, vas a ver la sección **"Proponer vinculación"**, que muestra:

- **Expedientes vinculados: &lt;número&gt;** — el expediente desde el que se inició la creación.
- Un checkbox **"Vincular automáticamente cuando se firme"**, **tildado**, con la nota: *"Al firmarse el documento, se vinculará solo a los expedientes propuestos, sin esperar aceptación manual."*

El checkbox arranca tildado y **se puede destildar**:

| Checkbox | Qué pasa al firmarse el documento |
|----------|-----------------------------------|
| **Tildado** (por defecto) | El documento se vincula solo al expediente y queda en **Docs Oficiales** |
| **Destildado** | El documento queda **propuesto** al expediente. Aparece en **Documentos propuestos** y el responsable decide si lo acepta o lo rechaza |

Lo que elegís se guarda con el borrador. Si cerrás el borrador y lo volvés a abrir, el checkbox sigue como lo dejaste.

Más abajo se configuran los **Firmantes** y, cuando todo está listo, se presiona **"Comenzar Proceso de Firma"**.

!!! example "Ejemplo"
    En la Municipalidad del Futuro, Ana Pérez (Mesa de Entradas) está en el expediente `EX-2026-00000012-MUNDEV`. Toca **Vincular › Nuevo Documento** y escribe un informe. Quiere que el área responsable lo revise antes de sumarlo, así que destilda el checkbox. Al firmarse, el informe aparece en **Documentos propuestos** del expediente, y el área responsable lo acepta.

!!! warning "El expediente de origen no se puede quitar"
    Cuando el documento se crea **desde el expediente** (pestaña "Nuevo Documento"), el expediente de origen queda fijo en la lista: no se puede quitar ni se pueden agregar otros. Lo único que se puede cambiar es el checkbox.

#### Documentos reservados

Si creás un documento **reservado** desde **Documentos › Crear documento**, la caja **«Proponer vinculación»** aparece gris, con el texto *«No disponible para reservados»*. No se puede elegir un expediente desde ahí.

Un documento reservado solo puede ir dentro de un expediente reservado. Tenés dos caminos:

- **Crearlo desde el expediente reservado**, con **Vincular › Nuevo Documento**. El expediente ya viene cargado y fijo.
- **Vincularlo cuando ya está firmado**, desde el expediente reservado.

Si un borrador reservado ya tenía un expediente propuesto, lo seguís viendo y lo podés quitar, pero no podés agregar otro.

### 3. Confirmación en el paso de firma

![Firma con vinculacion automatica](../capturas/firmar-vinculacion-automatica.png)

En el modal **"Firmar — &lt;número&gt;"**, antes de confirmar la firma, el sistema avisa qué va a pasar con el documento:

| Checkbox | Texto del aviso |
|----------|-----------------|
| Tildado | *"Al numerarse será vinculado a: &lt;número&gt; &lt;título del expediente&gt;"* |
| Destildado | *"Al numerarse quedará propuesto a: &lt;número&gt; &lt;título del expediente&gt;"* |

Si el documento es un [PDF certificado de origen](../documentos/documento-importado.md#pdf-certificado-de-origen), al terminar la firma aparece el mismo aviso que en la bandeja de firma: GDI no firmó el PDF y quedó registrada tu conformidad. Pasa también cuando la firma se completa unos segundos después (firma diferida).

### 4. Resultado: documento firmado y vinculado

![Resultado vinculacion automatica](../capturas/vincular-automatico-resultado.png)

Al firmar, aparece la confirmación **"Documento firmado y numerado — El documento se firmó correctamente y quedó vinculado al expediente."**, con el número asignado al documento y la leyenda *"Se vinculó al Expediente &lt;número&gt;"*.

El documento queda **directamente como documento oficial** del expediente, sin pasar por la sección "DOCUMENTOS PROPUESTOS" ni requerir aceptación manual.

### 4 bis. Resultado con el checkbox destildado: documento firmado y propuesto

Si destildaste el checkbox, al firmar aparece el cartel **"Documento firmado y propuesto"**: *"El documento fue propuesto en el expediente. Quien tenga permisos para actuar sobre el expediente lo verá y podrá aprobarlo o rechazarlo."* El documento no entra a **Docs Oficiales** hasta que el responsable lo acepta. Ver [Aceptar vinculación](#aceptar-vinculacion).

Si vos no numerás el documento (por ejemplo, firma otra persona después), el cartel dice **"Se inició el proceso de firmas"**: *"Al numerarse, el documento quedará propuesto en el expediente. Quien tenga permisos para actuar sobre el expediente lo verá y podrá aprobarlo o rechazarlo."*

!!! note "Diferencia clave con la vinculación clásica"
    Con la **vinculación automática** el documento se incorpora solo al firmarse. El flujo clásico —queda como propuesta que el administrador del expediente acepta o rechaza— es el que se da cuando se destilda el checkbox (desde el expediente o desde **Documentos › Crear documento**), o cuando se elige **«Proponer al expediente»** sobre un documento existente.

---

## Vinculaciones propuestas

Los documentos cuya vinculación fue propuesta (pero aún no aceptada) aparecen en una sección desplegable al final de la lista de documentos, dentro de la pestaña Documentos del expediente, con el título **"Vinculaciones Propuestas (N)"**.

![Aceptar vinculacion](../capturas/aceptar-vinculacion.png)

Cada documento propuesto muestra:

| Elemento | Descripción |
|----------|-------------|
| **Badge "Vinculación Propuesta"** | Etiqueta que identifica al documento como pendiente de aceptación |
| **Estado de firma** | Badge con el estado del documento: "Borrador", "En firma", "Firmado", "Rechazado" o "Cancelado" |
| **Menú "Acciones"** | Desplegable con las opciones disponibles |

Al seleccionar una propuesta, el panel derecho del expediente muestra su contenido (el PDF si ya está firmado, o el borrador si todavía no), junto con quien la propuso, la fecha y el resumen del documento.

### Firmar una propuesta sin salir del expediente

![Propuesta «En firma» dentro del expediente, con la franja «Te toca firmar»](../capturas/expediente-propuesta-en-firma.png)

Si la propuesta está **«En firma»**, al elegirla se ve el PDF y, arriba, una franja que dice a quién le toca:

| La franja dice | Botón | Qué hace |
|----------------|-------|----------|
| **Te toca firmar** este documento | **Firmar** | Abre el panel de firma ahí mismo, en el expediente |
| **Te toca revisar** este documento | **Revisar** | Abre el panel para aprobarlo o devolverlo. Ver [Revisor de firma](../documentos/revisor-de-firma.md) |
| Faltan firmas | **Ver firmas** | Muestra quiénes firman y quién falta. No es tu turno, o no sos firmante |
| Hay una firma en curso | **Ver firmas** | GDI está firmando en ese momento. Esperá a que termine |

No hace falta ir a **Documentos** para firmarla. El panel es el mismo del [Proceso de Firma](../documentos/proceso-de-firma.md).

Ejemplo: en la Municipalidad del Futuro, Carlos Gómez propone un informe en un expediente de Habilitaciones y pone a Ana Ruiz como firmante. Ana abre el expediente, elige la propuesta, ve *«Te toca firmar este documento»* y toca **Firmar**.

---

## Aceptar vinculación

Para aceptar la vinculación de un documento propuesto:

1. Ubicar el documento en la sección **"Vinculaciones Propuestas"**
2. Hacer click en el botón **"Acciones"** del documento
3. Seleccionar **"Aceptar Vinculación"** (icono check verde)
4. Confirmar en el mensaje que aparece en la misma fila: *"Se vinculará &lt;referencia&gt; al expediente. Confirmar?"*

El documento se incorpora a la lista de **documentos oficiales** del expediente y recibe un número de orden secuencial.

!!! warning "Solo documentos firmados"
    La opción "Aceptar Vinculación" solo está disponible para documentos con estado **"Firmado"**. Un documento que aún está "En firma" no puede ser aceptado.

---

## Rechazar vinculación

![Rechazar propuesta](../capturas/rechazar-propuesta.png)

Para rechazar la vinculación de un documento propuesto:

1. Ubicar el documento en la sección **"Vinculaciones Propuestas"**
2. Hacer click en el botón **"Acciones"** del documento
3. Seleccionar **"Rechazar Vinculación"** (icono X rojo)
4. Confirmar en el mensaje que aparece en la misma fila: *"Se descartará la propuesta de &lt;referencia&gt;. Confirmar?"*

El documento se elimina de la lista de propuestos. No se incorpora al expediente.

La propuesta queda en el [Historial](movimientos.md#propuestas-aceptadas-y-rechazadas), con la etiqueta **Rechazada**.

!!! note "Rechazar documentos en firma"
    A diferencia de la aceptación, la opción de rechazar está disponible **siempre**, tanto para documentos "En firma" como para documentos "Firmados".

---

## Reglas de negocio

!!! abstract "Resumen de reglas"

    1. Solo el **sector administrador** del expediente puede aceptar o rechazar propuestas de vinculación
    2. Un documento debe estar **completamente firmado** para poder ser aceptado como vinculación oficial
    3. Un documento **en proceso de firma** solo puede ser rechazado, no aceptado
    4. Al aceptar una vinculación, el documento recibe un **número de orden** secuencial dentro del expediente
    5. Rechazar una vinculación **no afecta** al documento original; solo lo quita de la lista de propuestos del expediente
    6. Un mismo documento puede ser propuesto para vinculación en **múltiples expedientes**
    7. Con la **vinculación automática** (checkbox tildado al crear el documento), al firmarse el documento se incorpora directo como oficial, sin pasar por "Vinculaciones Propuestas" ni requerir aceptación manual
    8. Desde el modal solo se pueden vincular documentos **firmados**; para traer uno de otro sector hay que buscarlo por su **número oficial**
    9. Un documento **ya vinculado** a un expediente no se vincula de nuevo: GDI avisa que ya está vinculado
    10. Solo se puede **proponer** un documento a un expediente que **ves**. Si no ves el expediente, GDI rechaza la propuesta, también cuando se hace por la API o por el asistente

---

## Preguntas frecuentes

??? question "Cuál es la diferencia entre vincular un documento existente y crear uno nuevo?"
    En la pestaña **Documentos Existentes** seleccionas un documento que ya fue creado (normalmente firmado) y lo vinculás. En la pestaña **Nuevo Documento** creas el documento desde cero y el sistema te lleva al editor con el expediente ya cargado para que se vincule al firmarse.

??? question "Qué significa el checkbox 'Vincular automáticamente cuando se firme'?"
    Tildado, el documento se incorpora solo al expediente en el momento de firmarse, sin esperar la aceptación de una propuesta. Destildado, el documento queda como propuesta de vinculación que el administrador del expediente debe aceptar manualmente.

??? question "Puedo crear el documento desde el expediente y que quede propuesto, sin vincularse solo?"
    Sí. En **Vincular › Nuevo Documento**, destildá el checkbox **"Vincular automáticamente cuando se firme"** en el editor. Al firmarse, el documento queda en **Documentos propuestos** y el responsable del expediente decide si lo acepta.

??? question "Si uso la vinculación automática, el documento queda en 'Vinculaciones Propuestas'?"
    No. Con el checkbox tildado, al firmarse el documento queda directamente como documento oficial del expediente. Solo aparece en "Vinculaciones Propuestas" si se deja la vinculación como propuesta pendiente.

??? question "Por qué no encuentro en el buscador un documento que existe?"
    Tres motivos posibles: todavía no está **firmado** (los borradores y los documentos en firma no se listan), es de **otro sector** (hay que buscarlo por su número oficial completo) o es un documento **reservado** y el expediente no lo es.
