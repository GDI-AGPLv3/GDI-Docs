# Crear y Editar Documento

Esta pantalla permite crear un nuevo documento oficial o editar uno existente en estado borrador o rechazado. Se compone de dos zonas: el **panel central** (editor de contenido) y el **panel lateral derecho** (firmantes, vinculación y acciones).

!!! video "Video tutorial"
    **GDI — Crear y firmar un Informe: paso a paso**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/61pPIwHILb8?list=PLRIZqApsdJ12JCSzhUxaZ73AheVHUEpDq" title="GDI — Crear y firmar un Informe: paso a paso" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>



---

## Paso 1: Abrir el diálogo de creación

Desde la sección **Documentos**, hacer click en el botón **"+ Crear"** en la esquina superior derecha. Se abre un diálogo modal con dos campos.

![Dialogo de creacion - Selector de tipos](../capturas/crear-documento-tipos.png)

### Campo: Tipo de Documento

| Propiedad | Valor |
|-----------|-------|
| **Tipo de campo** | Selector desplegable con búsqueda |
| **Obligatorio** | Sí |
| **Búsqueda** | Se puede escribir para filtrar por nombre, sigla o descripción |

Cada fila de la lista dice `SIGLA - Nombre - Detalle`: la sigla y el nombre en negro, y el detalle en gris (si es largo, se corta con «…»). A la derecha, unos íconos indican la clase del tipo y el tipo de firma. Al pasar el mouse por cada ícono aparece su nombre.

| Ícono | Al pasar el mouse | Qué significa |
|-------|-------------------|---------------|
| Hoja | Texto | Documento de texto libre |
| Planilla | Formulario | Formulario controlado (FFCC): campos para completar |
| Sobre | Nota | Además, es una Nota. Va al lado del ícono de Texto o Formulario |
| Sobre con tilde | Memo | Además, es un Memo. Va al lado del ícono de Texto o Formulario |
| Archivo con flecha | Importado (PDF) | Se sube un PDF ya hecho |

El último ícono de la fila, un poco separado, dice qué firma lleva:

| Ícono | Al pasar el mouse |
|-------|-------------------|
| Lapicera | Firma electrónica |
| Llave redonda | Firma digital (con token) para todos |
| Llave | Firma digital solo para quien numera |

Los mismos íconos se ven al lado del tipo elegido y en **Vincular documento › Nuevo Documento**. Ejemplo:

```
DECRE - Decreto - Decreto del Departamento Ejecutivo...      [Texto] [Firma digital para todos]
ACTHAB - Acta de Inspección - Acta de la inspección...      [Formulario] [Firma electrónica]
NOTA - Nota - Comunicación entre sectores...                 [Texto] [Nota] [Firma electrónica]
```

La misma lista aparece en **+ Crear expediente**. La lista de tipos habilitados depende de la configuración de la organización. Los tipos se muestran en orden alfabético.

![Dialogo de creacion - Referencia](../capturas/crear-documento-dialogo.png)

### Campo: Referencia

| Propiedad | Valor |
|-----------|-------|
| **Tipo de campo** | Texto libre (textarea) |
| **Obligatorio** | Sí |
| **Límite** | 100 caracteres (se muestra contador `0/100`) |
| **Placeholder** | *"Ingrese referencia del documento"* |

La referencia es el título descriptivo del documento. Aparece en el listado de documentos, en las búsquedas y en el encabezado del PDF generado. Ejemplo: *"Informe situación patrimonial segundo trimestre"*.

### Botones del diálogo

| Botón | Acción |
|-------|--------|
| **Cancelar** | Cierra el diálogo sin crear nada |
| **Crear** | Crea el documento en estado borrador y abre el editor |

!!! warning "Importante"
    La referencia se puede editar después en el editor. El límite es de 100 caracteres, tanto en este diálogo como en el editor.

---

## Paso 2: Editor de documento

Al crear el documento, se abre la pantalla de edición con el panel central y el panel lateral.

![Pantalla de edicion de documento](../capturas/edicion-documento.png)

### Encabezado

En la parte superior se muestra:

- **Flecha de retorno** (`<`): vuelve al listado de documentos
- **Título**: `Crear Documento: {SIGLA} - {Nombre del tipo}` (ej: "Crear Documento: IF - Informe")

---

## Panel central: Contenido del documento

### Campo: Referencia (editable)

| Propiedad | Valor |
|-----------|-------|
| **Tipo de campo** | Texto libre (input) |
| **Obligatorio** | Sí |
| **Límite** | 100 caracteres (con contador) |
| **Ubicación** | Arriba del editor, campo con borde inferior |

Se carga con el valor ingresado en el diálogo de creación. Se puede modificar libremente.

### Campo: Cuerpo del documento

| Propiedad | Valor |
|-----------|-------|
| **Tipo de campo** | Editor de texto enriquecido (Quill) |
| **Obligatorio** | Sí (para documentos tipo HTML) |
| **Límite** | Sin límite de caracteres |

#### Barra de herramientas del editor

| Herramienta | Función |
|-------------|---------|
| **Normal** | Selector de estilo de párrafo (texto normal o título de nivel 1, 2 o 3) |
| Tamaño | Selector del tamaño de letra |
| Fuente | Selector del tipo de letra |
| **B** | Negrita |
| **I** | Cursiva |
| **U** | Subrayado |
| Lista numerada | Lista con números (1, 2, 3...) |
| Lista con puntos | Lista con puntos |
| Alineación | Alinear el párrafo a la izquierda, al centro, a la derecha o justificado |
| Ícono de imagen | Insertar una imagen. Ver [Insertar una imagen](#insertar-una-imagen) |
| Ícono de tabla | Insertar una tabla. Ver [Insertar una tabla](#insertar-una-tabla) |

El editor soporta copiar y pegar texto desde procesadores de texto (Word, Google Docs) manteniendo formato básico.

#### Insertar una tabla

1. Ubicar el cursor donde va la tabla.
2. Hacer click en **«Insertar tabla»** en la barra. Se abre una grilla.
3. Pasar el mouse por la grilla para elegir filas y columnas (hasta 20 filas por 10 columnas) y hacer click.

Con el cursor dentro de una tabla aparecen los botones para cambiarla:

| Botón | Qué hace |
|-------|----------|
| **Insertar fila arriba** / **Insertar fila abajo** | Suma una fila |
| **Insertar columna a la izquierda** / **a la derecha** | Suma una columna |
| **Eliminar fila** / **Eliminar columna** | Quita la fila o la columna donde está el cursor |
| **Eliminar tabla** | Quita la tabla entera |

- También podés **pegar una tabla** copiada de Word o Google Docs.
- En el PDF firmado la tabla sale con bordes, y una fila no se corta entre dos páginas.
- No hay fila de encabezado especial ni celdas combinadas.

#### Insertar una imagen

![Diálogo Insertar imagen](../capturas/insertar-imagen.png)

El botón de imagen de la barra está en los documentos redactados en el editor, incluidos NOTA y MEMO. No está en los documentos importados ni en los formularios (FFCC).

1. Ubicar el cursor donde va la imagen.
2. Hacer click en el ícono de imagen de la barra. Se abre el diálogo **"Insertar imagen"**.
3. Hacer click en *"Click para elegir una imagen"* y elegir el archivo.
4. Completar el **"Texto alternativo (alt)"**: una descripción breve de la imagen.
5. Elegir la **"Alineación"**: **Izquierda**, **Centro** o **Derecha**.
6. Elegir el **"Ancho"**: **200px**, **400px** o **600px**.
7. Hacer click en **"Insertar"**.

| Propiedad | Valor |
|-----------|-------|
| **Formatos** | PNG, JPEG o WEBP |
| **Tamaño máximo** | 5 MB |
| **Texto alternativo** | Opcional, hasta 255 caracteres |
| **Valores iniciales** | Centro y 400px |

Para cambiar la imagen antes de insertarla, hacer click en *"Elegir otra imagen"*.

!!! warning "Las imágenes no se pegan"
    Si se pega o se arrastra una imagen dentro del texto, el editor no la inserta. Muestra el aviso *"La imagen no se pegó. Para insertar una imagen usá el botón de imagen de la barra."* La imagen se agrega solo con el botón de la barra.

!!! info "Documentos importados (PDF)"
    Para tipos de documento marcados como "Importado" (ej: Informe Gráfico Importado, Contrato, Plano), en lugar del editor de texto se muestra una **zona de carga de PDF**. Se puede arrastrar un archivo o hacer click para seleccionarlo.

---

## Compartir un borrador y editarlo por turnos

Un borrador se puede compartir con otras personas del municipio para que lo editen. **Escribe una persona por vez**: los demás miran los cambios mientras se guardan.

### Caja «Compartir»

![Caja Compartir con una persona sumada y el aviso «Estás escribiendo vos», con el botón Soltar](../capturas/compartir-caja.png)

La caja **«Compartir»** está en el panel derecho, arriba de Firmantes. Se despliega en el lugar, sin ventana aparte.

- **Quien creó el borrador** busca personas por nombre (por ejemplo, *"Cast"*), las suma y las quita. Cada persona aparece con su foto, su sector (DPTO#SECTOR con su color) y su cargo.
- **Quien recibió el borrador compartido** ve quién se lo compartió y puede tocar **«Quitarme»** en su propia fila para dejar de editarlo.
- Las personas sumadas pueden editarlo y **enviarlo a firma**. Borrar el borrador sigue siendo solo de quien lo creó.
- Los documentos **reservados no se comparten**: la caja lo avisa (*"Los reservados no se comparten"*).
- Los borradores que te compartieron aparecen en la pestaña **«Compartidos conmigo»** de Documentos.

### Quién escribe ahora: «Tomar edición» y «Soltar»

En la caja hay una línea que siempre dice quién tiene la edición:

| Lo que ves | Qué significa | Qué podés hacer |
|------------|---------------|-----------------|
| *"Estás escribiendo vos. Los demás ven tus cambios."* | Tenés la edición | Tocar **«Soltar»** para que otra persona pueda tomarla |
| *"Lucía Gómez está escribiendo"* | Otra persona tiene la edición | Mirar el documento en modo lectura. Los cambios aparecen solos cada unos segundos |
| *"Nadie está escribiendo. Tomá la edición para cambiarlo."* | La edición está libre | Tocar **«Tomar edición»** |

- El primero que abre el borrador toma la edición.
- La edición se suelta sola al cerrar el documento, al enviarlo a firma, al rechazarlo o al borrarlo. Si alguien deja la pestaña abierta sin usarla, se libera sola a los pocos minutos.
- Si intentás guardar sin tener la edición, aparece: *"No se guardó: ahora no tenés la edición de este documento. Tocá «Tomar edición» arriba y probá de nuevo."*
- Si perdiste la edición mientras escribías, GDI te ofrece **«Copiar mi texto»** o **«Recargar la última»** versión: no se pierde trabajo.

!!! example "Ejemplo"
    En la Municipalidad del Futuro, Lucía Gómez (Hacienda) crea un informe y lo comparte con Martín Ruiz (Legal). Lucía escribe la primera parte y toca **«Soltar»**. Martín toca **«Tomar edición»**, completa la parte legal y lo envía a firma. En la pantalla de firma, la línea «Envía:» dice Martín Ruiz.

---

## Panel lateral derecho

El panel lateral contiene tres secciones colapsables y los botones de acción.

### Sección: Firmantes

![Seccion firmantes en el panel lateral](../capturas/edicion-documento.png)

| Propiedad | Valor |
|-----------|-------|
| **Obligatorio** | Sí (mínimo 1 firmante) |
| **Buscador** | Escribir al menos 2 caracteres para buscar usuarios por nombre |

#### Cómo agregar firmantes

1. Escribir en el campo de búsqueda (ej: *"Sant"*)
2. Se despliega una lista de usuarios que coinciden
3. Hacer click en un usuario para agregarlo a la lista de firmantes
4. Repetir para agregar más firmantes
5. Elegir en el desplegable de cada uno cuándo firma

#### Cuándo firma cada uno

![Lista de firmantes con el orden elegido para cada uno: 1, 1, 2 y Último](../capturas/firmantes-orden.png)

Al lado de cada firmante hay un desplegable:

| Opción | Qué significa |
|--------|---------------|
| **Indistinto** | Firma cuando quiere. No espera a nadie, y los que tienen número no lo esperan. Es la opción que viene puesta |
| **1, 2, 3…** | Firman en ese orden. Si dos personas tienen el mismo número, firman a la vez. El 2 se habilita cuando firmaron todos los del 1 |
| **Último** | Firma cuando terminaron todos, también los indistintos, y le da el **número oficial** al documento |

!!! example "Ejemplo"
    Jorge tiene **1**, Juan tiene **2**, Roberto está en **Indistinto** y Ana es la **Última**. Al empezar pueden firmar Jorge y Roberto. Cuando firma Jorge, se habilita Juan, aunque Roberto no haya firmado. Ana firma cuando terminaron los tres.

Si todos quedan en Indistinto, firman en cualquier orden y Último cierra.

#### Firmante numerador

El **firmante numerador** es quien otorga el número oficial al documento. Es el que tiene **«Último»** en el desplegable.

| Regla | Descripción |
|-------|-------------|
| Solo puede haber **1 numerador** | Al elegir «Último» en otro firmante, el anterior pasa a «Indistinto» |
| Siempre hay uno | Si nadie tiene «Último», al guardar lo toma el primer firmante de la lista |
| El numerador **firma último** | Independientemente de su posición en la lista, siempre firma al final |
| Requiere **rango adecuado** | El numerador debe tener el rango necesario para el tipo de documento (ej: un Decreto requiere rango de Intendente) |

#### Acciones sobre firmantes

| Acción | Como |
|--------|------|
| **Elegir cuándo firma** | Desplegable junto al nombre |
| **Eliminar firmante** | Click en el icono de papelera roja |

!!! warning "Validación de permisos"
    Al previsualizar, el sistema verifica que el numerador tenga el rango necesario para firmar el tipo de documento seleccionado. Si no tiene permisos suficientes, se muestra una advertencia en color amarillo y no se puede iniciar el proceso de firma.

---

### Sección: Proponer vinculación (opcional)

| Propiedad | Valor |
|-----------|-------|
| **Obligatorio** | No |
| **Buscador** | Escribir al menos 2 caracteres para buscar expedientes por número o referencia |
| **Colapsable** | Sí (se puede expandir/contraer con la flecha) |

#### Cómo vincular

1. Expandir la sección "Proponer vinculación"
2. Escribir en el campo "Buscar expediente..." (ej: *"EE-2026"* o *"Habilitación"*)
3. Se despliega una lista de expedientes que coinciden
4. Hacer click en un expediente para proponerlo como vinculación
5. El expediente aparece en la lista "Expedientes vinculados" con su número y referencia

!!! warning "En un documento reservado no está disponible"
    La caja **«Proponer vinculación»** aparece gris, con el texto *«No disponible para reservados»*, y no se abre. Para sumarlo a un expediente reservado, ver [Documentos reservados](../expedientes/vincular-documentos.md#documentos-reservados).

#### Eliminar vinculación propuesta

Click en el icono de papelera junto al expediente.

!!! info "Vinculación propuesta vs. oficial"
    La vinculación desde esta pantalla es una **propuesta**. El documento aparecerá como "Propuesto para vincular" en el expediente destino. El administrador del expediente deberá **aceptar o rechazar** la propuesta para que se convierta en vinculación oficial.

---

### Sección: Destinatarios (solo para tipo NOTA)

!!! note "Solo visible para documentos tipo NOTA"
    Esta sección aparece únicamente cuando el tipo de documento es **NOTA**. Para otros tipos no se muestra.

| Propiedad | Valor |
|-----------|-------|
| **Obligatorio** | Sí (al menos 1 destinatario en "Para") |

Los destinatarios son **sectores** del organismo (no usuarios individuales):

| Campo | Descripción | Obligatorio |
|-------|-------------|-------------|
| **Para (TO)** | Sectores destinatarios principales | Sí (mínimo 1) |
| **CC** | Sectores en copia | No |
| **CCO (BCC)** | Sectores en copia oculta | No |

---

## Acciones: Guardar y Previsualizar

En la parte inferior del panel lateral se encuentran los dos botones de acción.

### Botón: Guardar

| Propiedad | Valor |
|-----------|-------|
| **Estilo** | Botón con borde, texto "Guardar" |
| **Habilitado cuando** | La referencia no está vacía |

Guarda el estado actual del documento como **borrador**. Se pueden guardar cambios parciales sin necesidad de completar todo. El documento queda en estado **"En edición"** y se puede continuar editando después.

Al guardar se envían al servidor: referencia, contenido HTML, lista de firmantes con su orden y numerador, destinatarios (si es NOTA) y expedientes propuestos.

### Botón: Previsualizar

| Propiedad | Valor |
|-----------|-------|
| **Estilo** | Botón azul (primario), texto "Previsualizar" |
| **Habilitado cuando** | La referencia no está vacía Y el contenido tiene texto |

Guarda automáticamente y luego navega a la **vista previa del documento en formato PDF**.

![Vista previa del documento](../capturas/previsualizacion-documento.png)

La vista previa muestra:

- El **PDF generado** con membrete oficial de la organización, referencia y contenido
- Marca de agua **"PREVISUALIZACION"** en diagonal
- Panel lateral con tipo de documento, firmantes y expedientes propuestos
- Botones **"Volver"** (regresa al editor) y **"Comenzar proceso de firma"**

---

## Ciclo de vida del documento

### Estados posibles

| Estado | Descripción | Se puede editar |
|--------|-------------|:---------------:|
| **En edición** | Documento en borrador, creado pero no enviado a firmar | Sí |
| **En proceso de firma** | Se inició el proceso de firma. Cada firmante firma cuando le toca | No |
| **Firmar ahora** | Es el turno del usuario actual para firmar | No |
| **Firmado** | Todos firmaron. El documento tiene número oficial | No |
| **Rechazado** | Un firmante o el creador rechazo el documento | Sí |

### Flujo completo

```
Crear documento (borrador)
    |
    v
Editar contenido + firmantes + vincular expediente
    |
    v
Previsualizar (genera PDF con marca de agua)
    |
    v
Comenzar proceso de firma (solo el creador puede hacerlo)
    |
    +----> Firmantes firman cuando les toca
    |          |
    |          +----> Numerador firma ultimo
    |                     |
    |                     v
    |              Documento FIRMADO
    |              (se asigna numero oficial)
    |
    +----> Rechazar (creador o firmante)
               |
               v
          Documento RECHAZADO
          (vuelve a ser editable, ciclo de subsanacion)
```

![Documento en proceso de firma](../capturas/documento-proceso-firma.png)

Al iniciar el proceso de firma, el panel lateral muestra:

- Banner verde: *"El documento se encuentra en proceso de firmas"*
- **Resumen IA**: Se genera automáticamente un resumen del documento
- **Firmantes** en el orden en que firman, con su estado (Le toca / Espera / Firmado)
- **Expedientes propuestos** vinculados
- Botones: **"Firmar Documento"**, **"Cancelar Firma"**, **"Cerrar"**

![Firma realizada con exito](../capturas/firma-realizada.png)

Al firmar exitosamente se muestra un diálogo de confirmación con el **número oficial** asignado al documento (ej: `ANEXO-2026-00000150-TXST-INTE`).

---

## Reglas de negocio

!!! abstract "Resumen de reglas"

    1. **Solo el creador** puede iniciar el proceso de firma
    2. **Solo el creador o un firmante** pueden rechazar un documento en proceso de firma
    3. El **numerador** debe tener el **rango adecuado** para el tipo de documento (ej: un Decreto requiere rango de Intendente)
    4. Los **firmantes regulares firman primero**: los que tienen número, en ese orden; los indistintos, cuando quieran. El numerador firma al final
    5. Al firmar el numerador, se genera el **número oficial** del documento (ej: `IF-2026-00000122-TXST-INTE`)
    6. Un documento **rechazado** puede ser editado y enviado nuevamente a firma (ciclo de subsanación)
    7. Los tipos **CAEX** (Carátula de Expediente) y **PV** (Pase de Vista) son autogenerados por el sistema y no aparecen en el selector

---

## Catálogo de tipos de documento

Para ver la lista completa de tipos de documento disponibles en el sistema (HTML, Importados e Internos), consultar el [Catálogo de Tipos de Documento](../catalogos/tipos-de-documento.md).

!!! info "Tipos habilitados"
    Cada organización define su propia lista de tipos habilitados a partir del catálogo global. La lista que ves en el selector depende de la configuración de tu organización.

---

## Formato del número oficial

Al firmar el numerador, se genera un número único con el siguiente formato:

```
{SIGLA}-{ANO}-{SECUENCIAL}-{TENANT}-{DEPARTAMENTO}
```

| Parte | Ejemplo | Descripción |
|-------|---------|-------------|
| SIGLA | `IF` | Acrónimo del tipo de documento |
| ANO | `2026` | Año de creación |
| SECUENCIAL | `00000122` | Número secuencial (8 dígitos, único por tenant) |
| TENANT | `TXST` | Código de la organizacion/tenant |
| DEPARTAMENTO | `INTE` | Acrónimo del departamento del numerador |

Ejemplo completo: `IF-2026-00000122-TXST-INTE`

---

## Preguntas frecuentes

??? question "Puedo editar un documento después de guardarlo?"
    Sí. Mientras el documento esté en estado **"En edición"** o **"Rechazado"**, se puede editar libremente: cambiar la referencia, el contenido, los firmantes y los expedientes vinculados.

??? question "Puedo cambiar el tipo de documento después de crearlo?"
    No. El tipo de documento se define al momento de la creación y no se puede cambiar después.

??? question "Qué pasa si el numerador no tiene rango suficiente?"
    Al previsualizar se muestra una advertencia. No se podrá iniciar el proceso de firma hasta que se cambie el numerador por uno con el rango adecuado.

??? question "Puedo vincular un documento a más de un expediente?"
    Sí. Se pueden proponer vinculaciones a múltiples expedientes desde esta pantalla.

??? question "Qué pasa si rechazo un documento en proceso de firma?"
    El documento vuelve al estado **"Rechazado"** y se puede editar nuevamente. Esto permite corregir errores y volver a enviarlo a firma (ciclo de subsanación).

??? question "Quién puede firmar un documento?"
    Solo los usuarios que fueron agregados como firmantes. Los que tienen número firman en ese orden, los indistintos cuando quieren y el numerador siempre último.
