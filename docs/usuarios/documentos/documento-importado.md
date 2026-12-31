# Documento Importado (PDF)

Un documento importado permite subir un archivo PDF externo al sistema para que forme parte del circuito oficial de firma y numeración. A diferencia del documento HTML que se redacta en el editor Quill, el documento importado **no tiene editor de texto**: el contenido es el PDF que se carga.

![Pantalla de documento importado](../capturas/documento-importado.png)

---

## Diferencias con el documento HTML

| Característica | Documento HTML | Documento Importado |
|----------------|:--------------:|:-------------------:|
| Editor Quill (texto enriquecido) | Sí | No |
| Barra de herramientas de formato | Sí | No |
| Zona de carga de PDF | No | Sí |
| Panel lateral (Firmantes, Vincular expediente) | Sí | Sí |
| Archivos adjuntos | Sí, si el tipo lo permite | Sí, si el tipo lo permite |
| Proceso de firma y numeración | Sí | Sí |

!!! info "El flujo de firma es idéntico"
    Una vez cargado el PDF, el documento importado sigue exactamente el mismo circuito de previsualización, firma y numeración que un documento HTML. La única diferencia es como se genera el contenido.

!!! tip "Desde un programa que solo imprime"
    Si el PDF sale de un programa de la PC que solo imprime (por ejemplo, el sistema contable), usá [Importar desde PC](importar-desde-pc.md): imprimís, elegís tipo y expediente, y firmás en una sola pantalla.

!!! tip "PDF que ya viene certificado"
    Si el PDF ya trae una firma de certificación de otro organismo (por ejemplo, un título universitario o una escritura de un escribano), GDI no lo modifica. Lo numera sin firmarlo encima. Ver [PDF certificado de origen](#pdf-certificado-de-origen).

---

## Panel central: Zona de carga de PDF

Al abrir un documento de tipo importado, el panel central muestra la zona de importación en lugar del editor de texto.

### Encabezado

En la parte superior se muestra:

- **Flecha de retorno** (`<`): vuelve al listado de documentos
- **Título**: `Crear Documento: {SIGLA} - {Nombre del tipo}` (ej: "Crear Documento: IFGRA - Informe Gráfico Importado")

### Campo: Referencia

| Propiedad | Valor |
|-----------|-------|
| **Tipo de campo** | Texto libre (input) |
| **Obligatorio** | Sí |
| **Límite** | 100 caracteres (con contador) |
| **Ubicación** | Arriba de la zona de carga, campo con borde inferior |

Se carga con el valor ingresado en el diálogo de creación. Se puede modificar libremente.

### Zona de importación

![Zona de carga vacía de un documento importado](../capturas/importado-zona-de-carga.png)

La zona central muestra el título **"Importar PDF"** con el texto descriptivo: *"Selecciona el archivo PDF que deseás importar. Luego haz clic en "Previsualizar" para procesarlo."*

| Propiedad | Valor |
|-----------|-------|
| **Formato aceptado** | PDF únicamente |
| **Tamaño máximo** | 20 MB |
| **Drag & drop** | Sí (arrastrar archivo desde el explorador de archivos) |
| **Click para seleccionar** | Sí (abre el selector de archivos del sistema operativo) |
| **Icono** | Flecha de carga (upload) |
| **Texto principal** | *"Arrastra un archivo PDF aquí"* |
| **Texto secundario** | *"o haz clic para seleccionar"* |
| **Indicador de límite** | *"Máximo 20 MB"* |

![PDF elegido, con «Eliminar archivo» y el aviso de tocar «Previsualizar»](../capturas/importado-archivo-elegido.png)

Mientras se sube el archivo, la pantalla muestra *"Subiendo PDF... N%"* y después *"Procesando PDF..."*.

### Reemplazar el PDF

Cuando el documento ya tiene un PDF, el panel central muestra el visor. Arriba a la derecha está el botón **"Reemplazar PDF"**.

1. Hacer click en **"Reemplazar PDF"**. Aparece la zona de carga con el texto *"Selecciona un nuevo archivo PDF para reemplazar el actual."*
2. Arrastrar o elegir el PDF nuevo.
3. Hacer click en **"Previsualizar"** para procesarlo.

Para dejar el PDF anterior sin cambios, hacer click en **"Cancelar"**.

Mientras el PDF sube, el botón dice *"Subiendo PDF…"* y no se puede tocar. Esperá a que termine: la vista previa se abre sola.

El PDF se puede reemplazar mientras el documento está en edición o rechazado.

!!! warning "Si ya lo enviaste a firmar, el PDF no se cambia"
    Desde que el documento se envía a firmar, GDI no deja reemplazar el PDF. Así, lo que se firma es lo que se vio en la vista previa. Si hace falta cambiarlo, rechazá el documento y después reemplazá el PDF. Ver [Rechazar y Subsanar](rechazar-y-subsanar.md#rechazar-un-documento-importado).

!!! note "Un PDF principal por documento"
    Cada documento importado tiene un solo PDF principal. Si el tipo de documento lo permite, se le pueden sumar archivos adjuntos. Ver [Archivos adjuntos](#archivos-adjuntos).

---

## Archivos adjuntos

Algunos tipos de documento importado aceptan **archivos adjuntos**: planillas, fotos, planos u otros PDF que acompañan al PDF principal. Si el tipo lo permite, el panel lateral muestra la sección **"Archivos adjuntos"**. Si la sección no aparece, el tipo no acepta adjuntos.

### Cómo agregar un adjunto

![Sección «Archivos adjuntos» con dos archivos cargados y los botones de bajar y quitar](../capturas/documento-archivos-adjuntos.png)

1. En la sección **"Archivos adjuntos"**, arrastrar los archivos a la zona *"Arrastrá archivos acá o hacé clic"*.
2. O hacer click en la zona y elegir los archivos desde la computadora.

| Propiedad | Valor |
|-----------|-------|
| **Formatos** | PDF, Excel, Word, ODT/ODS, CSV, TXT, imágenes o DXF |
| **Tamaño por archivo** | Hasta 10 MB |
| **Tamaño total** | Hasta 10 MB entre todos los adjuntos del documento. Además, el PDF principal más los adjuntos no pueden pasar de 25 MB |
| **Cantidad** | Hasta 10 adjuntos por documento. Al llegar al tope, la zona dice *"Alcanzaste el máximo de adjuntos"* |

Cada adjunto de la lista tiene un botón para descargarlo y otro para quitarlo.

!!! info "Cada adjunto pasa por el antivirus"
    Antes de guardarse, cada adjunto se revisa con un antivirus. Si trae un virus, o si es un PDF con clave para abrirlo, no se carga y la pantalla te dice por qué. Ver [Archivos revisados por el antivirus](archivos-revisados.md).

### Qué pasa con los adjuntos al firmar

Al comenzar el proceso de firma, GDI guarda los adjuntos **dentro del PDF firmado**. Los adjuntos viajan con el documento oficial: no quedan como archivos sueltos.

Después de la firma, los adjuntos se ven y se descargan desde el expediente. Ver [Archivos embebidos en documentos oficiales](../expedientes/detalle-expediente.md#archivos-embebidos-en-documentos-oficiales).

!!! warning "Los adjuntos se cargan antes de firmar"
    Un documento firmado no admite adjuntos nuevos. Si falta un archivo, se carga como documento aparte en el mismo expediente.

### PDF que ya trae adjuntos

Algunos PDF ya traen archivos adjuntos adentro, puestos por el programa que los generó. Por ejemplo, un informe con su planilla de Excel. Cuando el documento importado recibe su número, GDI muestra esos adjuntos en el documento oficial, igual que los subidos en GDI:

- aparecen en la barra **"📎 Archivos embebidos"** y en el clip de la lista del expediente;
- figura como autor la persona que importó el PDF;
- se ven y se descargan igual que los otros. Ver [Archivos embebidos en documentos oficiales](../expedientes/detalle-expediente.md#archivos-embebidos-en-documentos-oficiales).

GDI lista solo estos formatos: **PDF, Word (DOC, DOCX), Excel (XLS, XLSX) e imágenes (PNG, JPG, JPEG)**. Un adjunto de otro formato (por ejemplo, CSV o TXT) no aparece en la lista, pero sigue dentro del PDF: se saca descargando el PDF.

---

### PDF con un campo de firma vacío

Algunos programas dejan en el PDF un **campo de firma vacío** (un recuadro para firmar, sin firma). Si ese campo tiene el nombre que usa GDI para sus firmas, GDI **no firma** el PDF: la firma podría quedar invisible en la hoja. El documento no avanza.

Al firmar, GDI te avisa: *"Este PDF trae un campo de firma vacío y no se puede firmar"*. Volver a intentar no sirve. Hacé esto:

1. Rechazá el documento y borralo.
2. Volvé a exportar el PDF, sin campos de firma.
3. Importalo de nuevo.

Si firmás con token, el aviso puede ser otro y pedirte que vuelvas a intentar. Si se repite con el mismo PDF, revisá si trae un campo de firma vacío.

---

## PDF certificado de origen

Algunos PDF llegan ya certificados por el organismo que los emitió. Por ejemplo: un título universitario, un certificado bancario o una escritura de un escribano. Esa **firma de certificación** cierra el archivo: cualquier cambio la rompe.

GDI reconoce la firma de certificación solo, al importar el PDF. El usuario no tiene que marcar nada.

### Qué hace GDI con un PDF certificado de origen

| Documento importado común | PDF certificado de origen |
|---------------------------|---------------------------|
| GDI le agrega la hoja de firma al final | GDI lo guarda tal cual, sin la hoja de firma |
| Cada firmante firma digitalmente el PDF | Cada firmante da su **Conformidad** en GDI. Nadie firma el PDF |
| El número oficial queda impreso en el PDF | El número oficial figura en GDI, **no dentro del PDF** |
| Acepta adjuntos si el tipo lo permite | No acepta adjuntos |

### Cómo se firma

1. Cada firmante hace click en **"Firmar Documento"**, como siempre.
2. GDI no pide el token ni abre FirmadorGDI.
3. GDI registra la conformidad del firmante.
4. Cuando firma el numerador, GDI asigna el número oficial.

El diálogo de firma exitosa lo explica: *"El documento viene certificado de origen: no se usó el token ni se firmó el PDF. Quedó registrada tu conformidad en GDI. El número oficial figura en GDI, no dentro del PDF."*

### Dónde se ve que un documento es certificado de origen

![Certificado de origen firmado, con el aviso azul y la insignia Conformidad](../capturas/documento-certificado-conformidad.png)

| Lugar | Qué muestra |
|-------|-------------|
| Previsualización, firma y detalle del documento | Un aviso azul con un escudo. Dice **"Número oficial: ..."** (cuando ya lo tiene) y *"Documento certificado de origen: GDI no lo modifica ni le agrega su firma. El número oficial figura acá, no dentro del PDF."* |
| Lista de firmantes | La insignia **"Conformidad"** en lugar de la firma. Al pasar el mouse: *"Dio conformidad en GDI; no firmó digitalmente el PDF porque viene certificado de origen."* |
| Documentos del expediente | Un escudo junto al número del documento y el aviso arriba del visor. Ver [Detalle del Expediente](../expedientes/detalle-expediente.md#documentos-certificados-de-origen) |
| Firma de varios documentos juntos con token | Los documentos certificados de origen aparecen aparte. Ver [Firmar con Token](firmar-con-token.md#documentos-certificados-de-origen-en-la-firma-conjunta) |
| Celular | El mismo aviso y la insignia "Conformidad" |

!!! example "Ejemplo"
    En la Municipalidad del Futuro, Laura Gómez importa un contrato que un escribano ya certificó. El documento queda numerado como `CONT-2026-00000012-MUNDEV-LEGAL`. El PDF sigue igual al original. El número se ve en GDI, en el aviso azul.

!!! warning "Subí siempre el archivo original"
    Si el PDF se comprime, se edita o se imprime y escanea, la firma de certificación se rompe o desaparece. Hay que subir el archivo tal como lo entregó el organismo emisor.

---

## Avisos al importar un PDF

GDI revisa cada PDF que importás o adjuntás, antes de guardarlo:

- **Si el PDF no tiene firmas y trae contenido activo**, GDI le saca ese contenido y guarda el PDF limpio. El contenido activo es, por ejemplo, un programa que corre solo al abrir el archivo. Mirá cómo quedó en **Previsualizar** antes de mandarlo a firma.
- **Si el PDF ya viene firmado**, GDI no lo limpia, porque rompería la firma. Lo guarda como está o lo rechaza. Antes de bajarlo y abrirlo en tu PC, confirmá de quién viene.

    Si lo guarda y algo llama la atención, lo ves en **Previsualizar** y al firmar:

    - *"Este PDF firmado trae contenido activo (por ejemplo, JavaScript). Abrilo solo si confiás en quien lo firmó."*
    - *"Atención: El PDF importado fue modificado luego de ser firmado. Se importó igual."*
- **Si el PDF es peligroso o no se puede revisar**, GDI no lo guarda y te dice por qué.

Si GDI no importa el archivo, muestra uno de estos avisos:

| Aviso | Qué hacer |
|-------|-----------|
| *"La firma de este PDF está rota o el documento fue modificado después de firmarse (puede pasar si lo comprimiste o editaste). Subí el archivo original."* | Subir el archivo original, sin comprimir ni editar |
| *"El PDF dice venir certificado, pero ninguna de sus firmas respalda esa certificación. No se importó: volvé a generar o exportar el PDF desde su origen e importalo de nuevo."* | Pedir el PDF de nuevo al organismo emisor, o exportarlo otra vez |
| *"No se pudo leer bien el PDF por dentro (archivo dañado o firmas incompletas). No se importó: volvé a generar o exportar el PDF desde su origen e importalo de nuevo."* | Pedir el PDF de nuevo al organismo emisor, o exportarlo otra vez |
| *"El PDF está protegido con contraseña para abrirse. No se importó: importá una copia sin contraseña de apertura."* | Guardar una copia sin contraseña de apertura e importarla |
| *"El archivo tiene un virus (nombre). No se cargó."* | No lo vuelvas a subir y avisale a Sistemas del municipio. Ver [Archivos revisados por el antivirus](archivos-revisados.md) |
| *"No pudimos revisar el archivo. Probá en unos minutos."* | El antivirus no estaba disponible en ese momento. Esperá unos minutos y volvé a subirlo |
| *"El PDF tiene más de 250 páginas. Partilo en varios documentos."* | Partir el PDF en varios archivos de hasta 250 páginas e importar cada uno como un documento. El mismo aviso sale al firmar un importado de más de 250 páginas |
| *"El pedido es demasiado grande: el máximo para esta operación es N MB. Achicá el archivo o partilo en varios."* | El archivo pasa el tope de esa operación (el aviso dice cuál es). Partir el PDF en varios documentos, o achicar un archivo que todavía no tiene firmas. Vale también para los adjuntos |
| *"El archivo no se pudo abrir como PDF: está dañado o no es un PDF de verdad. Probá exportarlo de nuevo desde el programa original."* | Exportar el PDF otra vez desde el programa que lo hizo |
| *"El PDF está armado de una forma que no podemos procesar. Probá exportarlo de nuevo desde el programa original."* | Exportar el PDF otra vez desde el programa que lo hizo |
| *"El PDF tiene una página de un tamaño fuera de lo normal (más de 5 metros de lado). Probá exportarlo de nuevo con un tamaño de hoja común (A4, oficio)."* | Exportarlo con hojas A4 u oficio |
| *"El PDF trae una imagen demasiado grande para procesarla. Bajale la resolución o exportalo de nuevo con las imágenes comprimidas."* | Bajar la resolución de las imágenes. Pasa, por ejemplo, con un plano escaneado en muy alta calidad |
| *"El PDF es demasiado complejo para revisarlo a tiempo. Probá exportarlo de nuevo desde el programa original o partilo en varios documentos."* | Exportarlo otra vez, o partirlo en varios |
| *"El PDF trae contenido que no se pudo quitar de forma segura. Probá exportarlo de nuevo desde el programa original (por ejemplo, con "Imprimir como PDF")."* | Abrir el PDF, elegir **Imprimir** y guardarlo como PDF nuevo |
| *"El PDF firmado trae una orden para abrir un programa. Por seguridad no se puede cargar."* | Pedirle a quien lo firmó una versión sin esa orden |

### Aviso al firmar: el PDF todavía no está disponible

Si mandás a firmar un importado y GDI todavía no tiene su PDF, la firma no arranca. GDI muestra este aviso:

*"El PDF todavía no está disponible. Si lo acabás de subir, esperá unos segundos y probá de nuevo; si no, volvé a subirlo."*

El documento queda en borrador, sin perder nada. Qué hacer:

1. Si acabás de subir el PDF, esperá unos segundos y tocá **Firmar** de nuevo.
2. Si el aviso sigue, volvé a subir el PDF y firmá.

---

## Tipos de documento importados

Los tipos de documento importados disponibles dependen de la configuración de cada organización. Algunos ejemplos comunes son: Informe Gráfico Importado (IFGRA), Contrato (CONT), Oficio Judicial (OFJUD), Plano (PLANO), entre otros.

Para ver la lista completa de tipos de documento importados, consultar el [Catálogo de Tipos de Documento](../catalogos/tipos-de-documento.md#documentos-importados-18-tipos).

---

## Panel lateral derecho

El panel lateral es idéntico al del documento HTML y contiene las secciones de **Firmantes** y **Proponer vinculación**. Para una descripción detallada de cada sección, consultar [Crear y Editar Documento - Panel lateral derecho](crear-editar-documento.md#panel-lateral-derecho).

### Resumen de secciones

| Sección | Obligatorio | Descripción |
|---------|:-----------:|-------------|
| **Firmantes** | Sí (mínimo 1) | Usuarios que firmaran el documento. Uno se marca como numerador |
| **Proponer vinculación** | No | Permite proponer la vinculación a uno o más expedientes |

!!! note "Sin sección Destinatarios"
    Los documentos importados no tienen sección de Destinatarios. Esa sección es exclusiva del tipo NOTA.

---

## Acciones: Guardar y Previsualizar

En la parte inferior del panel lateral se encuentran los dos botones de acción.

### Botón: Guardar

| Propiedad | Valor |
|-----------|-------|
| **Estilo** | Botón con borde gris, texto "Guardado" cuando ya se guardó |
| **Habilitado cuando** | La referencia no está vacía |

Guarda el estado actual del documento como borrador, incluyendo el archivo PDF cargado, la lista de firmantes y los expedientes propuestos.

### Botón: Previsualizar

![Vista previa de un documento importado, con el PDF y el botón «Comenzar proceso de firma»](../capturas/importado-vista-previa.png)

| Propiedad | Valor |
|-----------|-------|
| **Estilo** | Botón azul (primario), texto "Previsualizar" |
| **Habilitado cuando** | La referencia no está vacía Y se cargó un archivo PDF |

Guarda automáticamente y navega a la vista previa del documento en formato PDF. Desde allí se puede iniciar el proceso de firma.

---

## Preguntas frecuentes

??? question "¿Qué pasa si el archivo PDF supera los 20 MB?"
    El sistema no permite cargar archivos que excedan el límite de 20 MB. Muestra el aviso *"El archivo pesa N MB y el máximo es 20 MB."* Se debe reducir el tamaño del archivo (por ejemplo, comprimiendo imágenes o eliminando páginas innecesarias) antes de intentar subirlo nuevamente.

??? question "Puedo reemplazar el PDF después de cargarlo?"
    Sí, con el botón **"Reemplazar PDF"**, mientras el documento está en edición o rechazado. Ver [Reemplazar el PDF](#reemplazar-el-pdf).

??? question "Si rechazan el documento, se pierde el PDF?"
    No. Al rechazar un documento importado, el PDF queda cargado. El creador puede cambiarlo con **"Reemplazar PDF"** o enviarlo a firma de nuevo. Ver [Rechazar y Subsanar](rechazar-y-subsanar.md#rechazar-un-documento-importado).

??? question "El PDF importado se modifica al firmarse?"
    Sí, salvo que sea un [PDF certificado de origen](#pdf-certificado-de-origen). Al igual que los documentos HTML, el sistema agrega el membrete oficial, la referencia, los datos de firma y el número oficial al PDF resultante. Los adjuntos quedan dentro del PDF firmado.

??? question "Se pueden agregar adjuntos a un PDF certificado de origen?"
    No. Cualquier cambio rompería su firma de certificación. GDI muestra el aviso *"Este documento viene certificado de origen y no admite adjuntos desde GDI. Cargá el archivo como documento aparte en el mismo expediente."*
