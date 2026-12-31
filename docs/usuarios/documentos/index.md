# Documentos

La sección **Documentos** es el módulo principal de GDI. Desde aquí se crean, editan, firman y gestionan todos los documentos oficiales del organismo.

![Listado de documentos](../capturas/tabla-documentos.png)

## Acceso

Desde el **menú lateral izquierdo**, hacer click en **Documentos**. Se muestra el listado de documentos visibles para el usuario.

## Pantalla principal: Listado de documentos

### Solapas

Arriba del listado hay 4 solapas. Cada una tiene un ícono y su nombre, estés en ella o no. Al pasar el mouse se ve qué muestra.

| Solapa | Ícono | Qué muestra |
|---------|-------|-------------|
| **A mi firma** | Lapicera | Los documentos que podés firmar ahora: sos firmante, todavía no firmaste y te toca el turno. Incluye los que piden token |
| **Mis Documentos** | Hoja | Los documentos que creaste o en los que sos firmante o numerador |
| **Compartidos conmigo** | Dos personas | Los documentos que otra persona te compartió para que los edites |
| **Documentos de mi sector** | Papeles apilados | Los documentos de otros usuarios de tus sectores (el principal y los adicionales), en proceso de firma o firmados |

!!! info "Notas y memos en «Documentos de mi sector»"
    Las **notas** de tu sector aparecen en esta solapa. Los **memos** no: un memo lo ven solo las personas involucradas. Ver [Quién ve un memo](../memos/index.md#quien-ve-un-memo).

### Punto rojo

Un **punto rojo** (sin número) arriba del ícono avisa que hay algo para mirar:

| Dónde | Cuándo aparece | Cuándo se apaga |
|-------|----------------|-----------------|
| Solapa **A mi firma** | Hay al menos un documento para firmar | Cuando ya no queda nada para firmar. Entrar a la solapa no lo apaga |
| Solapa **Compartidos conmigo** | Hay al menos un documento compartido que todavía no abriste | Al abrir cada documento, como un mail sin leer. Entrar a la solapa no alcanza |
| **Documentos**, en el menú de la izquierda | Hay algo para firmar o algo compartido sin abrir | Cuando se apagan los dos de arriba |
| **CCOO**, en el menú de la izquierda | Hay memos sin leer o notas del sector sin leer | Al leerlos |

Ejemplo: en la Municipalidad del Futuro, Juana Pérez le comparte a Carlos Gómez un borrador de nota. Carlos ve el punto rojo en **Documentos** y en **Compartidos conmigo**. Cuando abre el borrador, el punto se apaga.

!!! info "Lo que editaste en un borrador compartido"
    Cuando un borrador que te compartieron se firma, el documento aparece en **Mis Documentos** de cada persona que lo editó. Lo encontrás con el buscador, por referencia, como cualquier otro tuyo. Ejemplo: en la Municipalidad del Futuro, Lucía Fernández arma un informe y lo comparte con Castor Gómez. Castor lo termina y lo manda a firma. Una vez firmado, el informe está en Mis Documentos de Lucía y también en el de Castor.

    Mientras el borrador está en curso, lo ves en **Compartidos**. Al firmarse, sale de Compartidos. Ver [Compartir un borrador](crear-editar-documento.md#compartir-un-borrador-y-editarlo-por-turnos).

!!! info "Los documentos que arma el sistema no aparecen acá"
    La carátula, el pase y el documento de cierre (`CIEX`) los genera el sistema solo. No aparecen en **Mis Documentos**, ni en **Documentos mi sector**, ni en **A mi firma**, aunque salgan a tu nombre. Los encontrás en el expediente, en **Docs Oficiales**.

### Filtros

![Panel de filtros del listado de documentos, con tres filtros puestos y «Limpiar filtros»](../capturas/documentos-filtros.png)

Los filtros están **dentro del buscador**, en el botón de la punta derecha. Funcionan igual en Documentos, [Expedientes](../expedientes/index.md#filtros), [CCOO](../memos/index.md#busqueda-y-filtros) y [Legajos](../legajos/index.md#filtros).

1. Tocá el botón de filtros, a la derecha del buscador. Se abre un panel.
2. Elegí una opción en cada filtro que necesites. La lista cambia sola.
3. Para sacar todos los filtros, tocá **Limpiar filtros**, abajo en el panel.

Cuando hay filtros puestos, el botón muestra **cuántos**. Al pasar el mouse por el botón, ves cuáles son. Un filtro sin nada elegido dice **Todos** o **Todas**.

En Documentos hay 3 filtros:

| Filtro | Opciones |
|--------|----------|
| **Estado** | Todos, En edición, En proceso de firma, Firmar ahora, Firmado. No está en la solapa **A mi firma** |
| **Fecha** | Todas, Hoy, Ayer, Esta semana, Este mes |
| **Tipo** | Todos, o un tipo de documento. Tiene un buscador adentro: escribís la sigla o el nombre |

!!! example "Ejemplo"
    En la Municipalidad del Futuro, Juana Pérez busca los informes firmados de esta semana. Toca el botón de filtros y elige **Estado: Firmado**, **Fecha: Esta semana** y **Tipo: IF**. El botón muestra un **3**.

### Si la lista no carga

Cuando GDI no puede traer la lista, te lo dice con un aviso y el botón **Reintentar**. Ya no muestra una lista vacía, como si no hubiera nada.

| Aviso | Qué hacer |
|-------|-----------|
| *«Hiciste muchos pedidos seguidos. Esperá unos segundos y volvé a intentar.»* | Esperá unos segundos y tocá **Reintentar** |
| *«No se pudo cargar la lista. Probá de nuevo en unos segundos.»* | Tocá **Reintentar**. Si sigue, avisale al administrador del municipio |

Pasa lo mismo en Expedientes, el Archivo, CCOO, Legajos y el buscador para vincular documentos. También en el celular.

### Tarjetas del listado

Cada documento se muestra como una tarjeta de dos filas.

**Fila 1** (de izquierda a derecha):

| Elemento | Descripción |
|----------|-------------|
| **Sigla** | Acrónimo del tipo de documento en badge primario (ej: `IF`, `NOTA`) |
| **Referencia** | Título descriptivo del documento (truncado si es largo) |
| **Estado** | Badge de color redondeado con el estado actual (ej: `Firmado`, `En edicion`) |
| **Número oficial** | Número asignado al firmar (ej: `IF-2026-00000122-TXST-INTE`), con botón de copiar al portapapeles. Solo aparece si el documento ya tiene número |
| **Fecha** | Fecha y hora de última modificación |
| **`>`** | Flecha de navegación, se resalta al pasar el cursor |

**Fila 2** (de izquierda a derecha):

| Elemento | Descripción |
|----------|-------------|
| **Resumen IA** | Resumen automático del contenido generado por IA (`short_resume`), en texto itálico gris. Solo aparece si el documento ya fue procesado |
| **Avatar + nombre del último editor** | Foto de perfil (o iniciales en círculo) del último usuario que editó, seguido de su nombre |
| **Avatares de firmantes** | Fotos de perfil (o iniciales) de los firmantes asignados. Se muestran hasta 2; si hay más, aparece un contador `+N`. Solo aparece si el documento tiene firmantes |

### Buscador

En la parte superior central hay un campo de búsqueda con el texto *"Buscá por número o referencia"*. Permite buscar por **referencia o número**. No busca dentro del cuerpo del documento: para eso está la [búsqueda inteligente](../busqueda/buscador-general.md) del Home.

### Botón Crear

En la esquina superior derecha, el botón **"+ Crear"** abre el diálogo para crear un nuevo documento. Ver [Crear y Editar Documento](crear-editar-documento.md).

## Ver el PDF desde el celular

En la versión para celular, al tocar **Ver PDF** el documento se abre en una pestaña nueva con la dirección de GDI de tu municipio (por ejemplo, `https://mundev.gdilatam.com/api/documents/...`). El PDF pasa por GDI, que controla en ese momento que puedas verlo.

## Páginas de esta sección

| Página | Descripción |
|--------|-------------|
| [Crear y Editar Documento](crear-editar-documento.md) | Como crear un documento nuevo, completar campos, agregar firmantes y previsualizar |
| [Documento Importado (PDF)](documento-importado.md) | Como crear un documento subiendo un archivo PDF externo |
| [Documento tipo NOTA](documento-nota.md) | Como crear una nota oficial con destinatarios, copia y copia oculta |
| [Previsualizar Documento](previsualizar-documento.md) | Vista previa en formato PDF antes de enviar a firma |
| [Proceso de Firma](proceso-de-firma.md) | Como funciona el circuito de firmas, orden de firmantes y numerador |
| [Rechazar y Subsanar](rechazar-y-subsanar.md) | Como rechazar un documento y corregirlo en el ciclo de subsanación |
