# Nota Enviada

Esta pantalla muestra el detalle de una nota desde la perspectiva del **remitente** (el sector que la creo y firmo). Además del contenido de la nota, permite consultar los destinatarios, el tracking de aperturas y el resumen generado por inteligencia artificial.

![Nota enviada](../capturas/nota-enviada.png)

!!! video "Video tutorial"
    **GDI — Crear y firmar una Nota: paso a paso**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/kNeby5kBpdc?list=PLRIZqApsdJ12JCSzhUxaZ73AheVHUEpDq" title="GDI — Crear y firmar una Nota: paso a paso" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>



---

## Header

En la parte superior de la pantalla se muestra la información de identificación de la nota.

| Elemento | Descripción | Ejemplo |
|----------|-------------|---------|
| **Breadcrumb** | Flecha de retorno (`<`) con el número oficial de la nota para volver a la bandeja | `< NOTA-2026-00000105-TXST-HAC` |
| **Remitente** | Sector que envió la nota y fecha de envío | *Enviado por: Hacienda, 18 de febrero de 2026* |

---

## PDF de la nota

El área central muestra el documento PDF generado con los siguientes elementos:

| Elemento | Descripción |
|----------|-------------|
| **Membrete** | Encabezado oficial con el tipo "NOTA - Nota" y datos de la organización |
| **Lugar y fecha** | Localidad y fecha de emisión (ej: *LATAM, 18 de febrero de 2026*) |
| **Número oficial** | Identificador único de la nota (ej: `NOTA-2026-00000105-TXST-HAC`) |
| **Referencia** | Título descriptivo de la nota (ej: *Informe ejecución presupuestaria trimestral*) |
| **Recuadro de destinatarios** | Bloque destacado con los sectores destinatarios agrupados por modalidad (PARA / CC) |
| **Cuerpo** | Contenido redactado de la nota |
| **Firma** | Nombre, cargo y sector del firmante (ej: *ANA LOPEZ / Secretario / Hacienda*) |

!!! info "Destinatarios en el PDF"
    Los destinatarios aparecen dentro del cuerpo del PDF en un recuadro destacado, indicando las modalidades **PARA** y **CC**. Los destinatarios en **CCO** no se muestran en el PDF.

    Cada sector sale con el nombre de la repartición, el sector y la sigla completa `DPTO#SECTOR`. Ejemplo: *Secretaría de Cultura, Sector TEATRO (CULTU#TEATRO)*. Las notas firmadas antes de este cambio conservan su PDF como estaba.

---

## Panel lateral

A la derecha del PDF se encuentra el panel lateral con tres secciones. Si la nota está vinculada a un expediente, se suma una cuarta: **Vinculada a expediente**.

### Destinatarios

Muestra los sectores a los que fue dirigida la nota, agrupados por modalidad. Cada sector se identifica con un badge de color y su código.

| Modalidad | Descripción | Ejemplo |
|-----------|-------------|---------|
| **PARA** | Sectores destinatarios principales | `OOPU#PRIV`, `OOPA#PRIV` |
| **CC** | Sectores en copia | `TESO#PRIV` |

Los badges usan colores diferentes para distinguir visualmente cada sector.

### Aperturas

La sección de aperturas muestra un **contador** con la cantidad de sectores que abrieron la nota. Si ningún sector la abrió aún, se muestra:

- Contador: **0**
- Mensaje: *"Nadie ha abierto esta nota aún"*

A medida que los destinatarios abren la nota, el contador se actualiza y se lista quiénes la leyeron.

!!! note "Tracking solo para el remitente"
    La sección de aperturas solo es visible para el sector que **envió** la nota. Los destinatarios no pueden ver quién más la leyó.

### Resumen IA

Tarjeta violeta con un resumen automático del contenido de la nota, generado por inteligencia artificial. Permite obtener una visión rápida del contenido sin necesidad de leer el PDF completo.

### Vinculada a expediente

Si la nota está vinculada a un expediente, la caja **«Vinculada a expediente»** muestra su número. El número es un enlace: lo tocás y abrís el expediente. Es la misma caja que ves cuando abrís la nota desde **Documentos**.

- Si alguien propuso vincularla a un expediente y la propuesta todavía no se aceptó, ese expediente va en otra caja: **«Propuesto para vincular a:»**.
- Un expediente [reservado](../expedientes/reservados.md) solo aparece si tenés permiso para verlo.

---

## Preguntas frecuentes

??? question "Puedo saber exactamente quién leyó mi nota?"
    Sí. La sección de aperturas en el panel lateral muestra los sectores que abrieron la nota. El contador se actualiza en tiempo real.

??? question "Los destinatarios en CCO aparecen en el PDF?"
    No. Los destinatarios en copia oculta (CCO) no se muestran en el PDF ni son visibles para los demás destinatarios. Solo el remitente puede ver la lista completa.

??? question "Puedo editar una nota después de enviarla?"
    No. Una vez firmada y enviada, la nota es un documento oficial que no puede ser modificado.

??? question "El resumen IA se envía junto con la nota?"
    No. El resumen IA es un apoyo informativo que se muestra únicamente en el panel lateral. No forma parte del documento oficial ni se incluye en el PDF.
