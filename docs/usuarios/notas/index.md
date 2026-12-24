# Notas

Las **Notas** son un tipo especial de documento que funciona como memorandos o comunicaciones internas oficiales entre sectores del organismo. A diferencia de otros documentos, las notas incluyen **destinatarios** (sectores) y un sistema de **tracking de aperturas** que permite al remitente saber quién leyó la comunicación.

!!! video "Video tutorial"
    **GDI — Panel CCOO: gestión de Notas y Memos**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/ZztH6b83sQA?list=PLRIZqApsdJ12JCSzhUxaZ73AheVHUEpDq" title="GDI — Panel CCOO: gestion de Notas y Memos" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>



---

## Qué es una Nota

Una nota es un documento oficial con las siguientes particularidades:

| Característica | Descripción |
|----------------|-------------|
| **Destinatarios** | Sectores del organismo a los que se dirige la comunicación, en modalidades Para, CC y CCO |
| **Proceso de firma** | Pasa por el mismo proceso de firma que cualquier otro documento |
| **Envío automático** | Al completarse la firma, el sistema envía la nota automáticamente a los sectores destinatarios |
| **Tracking de aperturas** | El remitente puede ver quién abrió la nota y cuando |
| **Número oficial** | Recibe un número con formato `NOTA-{ANO}-{SECUENCIAL}-{TENANT}-{DEPTO}` |

---

## Modalidades de destinatario

Al crear una nota se asignan destinatarios en tres modalidades:

| Modalidad | Descripción | Obligatorio |
|-----------|-------------|:-----------:|
| **Para (TO)** | Sectores destinatarios principales de la comunicación | Sí (mínimo 1) |
| **CC** | Sectores en copia. Reciben la nota para su conocimiento | No |
| **CCO (BCC)** | Sectores en copia oculta. Reciben la nota pero los demás destinatarios no pueden ver que la recibieron | No |

---

## Bandeja de Notas

![Comunicaciones Oficiales - Recibidos](../capturas/ccoo-recibidos.png)

La bandeja de notas organiza las comunicaciones en tres pestañas:

| Pestaña | Contenido |
|---------|-----------|
| **Recibidas** | Notas dirigidas al sector del usuario (como Para o CC/CCO) |
| **Enviadas** | Notas creadas y firmadas por el sector del usuario |
| **Archivadas** | Notas que el usuario movio al archivo para mantener limpia la bandeja de recibidas |

El sector que manda cada nota se muestra junto con su repartición, por ejemplo `HAC#PRIV`. Así se sabe de qué repartición viene, igual que en el Inicio.

Para filtrar por fecha, usá el botón que está dentro del buscador, a la derecha. Ver [Búsqueda y filtros](../memos/index.md#busqueda-y-filtros).

---

## Flujo de una Nota

```
Crear documento tipo NOTA (con destinatarios Para/CC/CCO)
    |
    v
Editar contenido + asignar firmantes
    |
    v
Proceso de firma (igual que cualquier documento)
    |
    v
Firma completada -> Envio automatico a destinatarios
    |
    v
Nota aparece en bandeja "Recibidas" de los sectores destino
    |
    v
Remitente puede ver tracking de aperturas
```

---

## Crear una Nota

Para crear una nota, se utiliza el flujo de creación de documentos seleccionando el tipo **NOTA**. Consultar la guía completa en [Crear y Editar Documento](../documentos/crear-editar-documento.md), prestando especial atención a la sección **Destinatarios (solo para tipo NOTA)**.

El cuerpo de la nota admite imágenes. Se insertan con el botón de imagen de la barra del editor. Ver [Insertar una imagen](../documentos/crear-editar-documento.md#insertar-una-imagen).

### Archivos adjuntos en la nota

Si el administrador habilitó adjuntos en el tipo NOTA, el panel lateral del editor muestra la sección **"Archivos adjuntos"**. Ahí sumás planillas, fotos, planos u otros PDF. Al firmarse, los adjuntos quedan **dentro del PDF de la nota**, en un solo archivo.

- Los destinatarios de **PARA** y **CC** ven y descargan los adjuntos aunque sean de otro sector.
- Quien no es remitente ni destinatario, y no tiene otro permiso sobre la nota, no los ve.
- Las notas enviadas antes de este cambio no cambian.

Después de la firma, los adjuntos se ven en la sección **"Archivos adjuntos"** de la nota, en la web y en el celular. Ver también [Archivos embebidos en documentos oficiales](../expedientes/detalle-expediente.md#archivos-embebidos-en-documentos-oficiales).

---

## Secciones de esta guía

| Página | Descripción |
|--------|-------------|
| [Nota Enviada](nota-enviada.md) | Vista de una nota desde la perspectiva del remitente: PDF, destinatarios y tracking de aperturas |
| [Nota Recibida](nota-recibida.md) | Vista de una nota desde la perspectiva del receptor: PDF, destinatarios, resumen IA y botón archivar |
