# Asistente de Búsqueda

El **Asistente de Búsqueda** reemplaza a la búsqueda de antes. Escribís un número, un tema o una persona y te arma **una sola lista**, con lo más probable primero. Si no encontrás lo que buscabas, al costado tenés un chat que te ayuda a afinar.

!!! video "Video tutorial"
    **GDI — Búsqueda semántica con IA: encontrá en lenguaje natural**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/L9yAzTem78o?list=PLRIZqApsdJ12JCSzhUxaZ73AheVHUEpDq" title="GDI — Busqueda semantica con IA: encontra en lenguaje natural" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>

    **GDI — Buscar y filtrar expedientes y documentos**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/16BAVkXXU4I?list=PLRIZqApsdJ12JCSzhUxaZ73AheVHUEpDq" title="GDI — Buscar y filtrar expedientes y documentos" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>


---

## Dónde está

El campo de búsqueda está en la pantalla de **Inicio**. Escribís y apretás **Enter**: se abre la pantalla del Asistente con los resultados.

Arriba de los resultados está el mismo campo, con el texto *«Buscá un número, un tema o una persona»*. Podés cambiar la búsqueda desde ahí, sin volver al Inicio.

!!! info "Si tenías guardado el link de la búsqueda vieja"
    Sigue andando. Te lleva solo al Asistente de Búsqueda, con lo que habías escrito.

---

## Cómo busca

El Asistente busca de varias formas a la vez y te va mostrando lo que encuentra:

1. **Por número y por referencia.** Es lo primero que aparece, casi al instante. Mientras tanto ves *«Buscando por número y referencia…»*.
2. **Por contenido.** Encuentra documentos que hablan del tema, aunque no usen esas palabras. Tarda unos segundos más y se suma abajo. Mientras tanto ves *«Buscando por contenido…»*.
3. **En el texto completo.** Busca las palabras adentro de los documentos. Llega último y entra en el lugar que le corresponde. Mientras tanto ves *«Buscando en el texto completo…»*.

La lista puede moverse un poco mientras llegan los resultados. Lo nuevo se acomoda donde corresponde.

Por ejemplo, en la **Municipalidad del Futuro** escribís `EE-2026-000414-MUNDEV-HABI` y el expediente aparece primero. Si escribís *«habilitación panadería»*, aparecen primero los que tienen esas palabras en la referencia. Después, los documentos que hablan del tema.

!!! tip "Si algo se encontró de dos formas, sale una sola vez"
    Cada resultado aparece en una sola fila. La tarjeta dice por qué apareció, por ejemplo *«por número»* o *«por referencia»*.

---

## Qué podés escribir

### Un número de expediente a medias

No hace falta el número completo, y podés escribirlo en mayúsculas o en minúsculas. Todas estas formas encuentran el mismo expediente:

| Escribís | Encuentra |
|----------|-----------|
| `EE-2026-000038-MUNDEV-HABI` | El número completo |
| `EE-2026-000038` | Sin el final del municipio y la repartición |
| `EE-2026-38` | Sin los ceros |
| `2026-000038` | Sin la sigla del principio |
| `38/2026` o `0038/26` | Número y año, como se dice en la oficina |
| `2026/38` | El año primero |
| `EE.2026-000038` | Con punto en lugar de guion |
| `EE-000038` o *«expediente 38»* | Sin el año. Trae los expedientes con ese número, de cualquier año |

Si escribís el número con `EE` y el año, la lista trae ese expediente, no documentos sueltos que lo nombran.

### Un número de documento a medias

También podés buscar un documento sin el número completo. Por ejemplo, para encontrar `NOTA-2026-00000016-MUNDEV-DGADM`:

| Escribís | Encuentra |
|----------|-----------|
| `NOTA-2026-00000016` | Sin la parte del final |
| *«nota 16/26»* | La nota 16 del año 2026 |
| *«nota 16»* | Las notas con el número 16, de cualquier año |

Con la sigla adelante, el número se busca solo en ese tipo de documento.

### Un número suelto

Si escribís solo el número (`16`, `000016` o `#16`), la lista trae los expedientes y los documentos con ese número, de cualquier año. Con el año (`16/2026`), trae los de ese año. Los expedientes van primero.

!!! info "Cuatro cifras que parecen un año"
    Si escribís solo `2026`, el Asistente lo toma como un año, no como un número de expediente. Para buscar el expediente 2026, sumale el año: `2026/2026`.

### Una fecha

Escribí solo la fecha, con el día primero: `16/12/2026`, `16/12/26` o `16-12-2026`. La lista trae los **expedientes creados** y los **documentos firmados** ese día que podés ver, con lo más nuevo primero dentro de cada grupo. La tarjeta dice *«de esa fecha»*.

Para buscar un tema en un período, escribí el tema y usá los filtros **Desde** y **Hasta**.

### Un legajo, por número o por nombre

Escribís el número del legajo (por ejemplo `RLM-2026-35`) o su nombre (por ejemplo *«Panadería La Espiga»*) y el legajo aparece primero.

Ves los legajos **en cualquier estado** (Activo, Suspendido, Archivado o los que defina su familia), siempre que tengas permiso para ver esa familia. Ver [Permisos de los legajos](../legajos/index.md#permisos).

### Con errores de tipeo

El Asistente corrige errores de tipeo y busca también palabras parecidas. Por ejemplo:

- escribís *«pananeria»* y te trae lo de **panadería**;
- escribís *«panaderías»* y te trae los documentos que dicen **panadería**;
- escribís *«habilitación del local»* y encuentra *«habilitación local»*: las palabras cortas como «del», «de» o «la» no son obligatorias.

**Singular y plural dan lo mismo.** Escribís *«subsidios»* y también encuentra *«subsidio»*, y al revés. A veces puede traer algún resultado de más: si buscás el apellido *«Torres»*, también aparece *«torre»*.

**«¿Quisiste decir…?»** Si una búsqueda por palabras no encuentra nada y parece un error de tipeo, el chat te propone la palabra correcta. Por ejemplo, escribís *«adquisiciom»* y te pregunta *«¿Quisiste decir «adquisición»?»*. Tocá el botón con la palabra y se hace la búsqueda nueva. La sugerencia sale solo de lo que vos podés ver, así que no aparece siempre.

!!! info "Con «Sin IA» no corrige solo"
    La corrección automática usa la IA. Si prendés **Sin IA**, o si la IA no está disponible, busca lo que escribiste, en singular y en plural. La sugerencia *«¿Quisiste decir…?»* funciona igual.

Dentro de cada grupo de resultados, lo más parecido a lo que escribiste va primero. Si dos se parecen igual, va primero el más nuevo.

---

## Atajos a pantallas

Si escribís el nombre de una pantalla o de una acción, arriba de los resultados aparece un botón que te lleva directo. Por ejemplo, Gastón escribe *«crear nota»*, toca **Crear nota** y se abre la ventana para crear el documento, con el tipo Nota ya elegido.

| Escribís, por ejemplo | Atajo |
|-----------------------|-------|
| *«crear nota»*, *«nueva nota»* | **Crear nota** |
| *«crear memo»*, *«nuevo memo»* | **Crear memo** |
| *«crear documento»*, *«subir archivo»*, *«importar pdf»* | **Crear documento** |
| *«documentos»*, *«mis documentos»* | **Ir a Documentos** |
| *«notas»*, *«memos»*, *«notas recibidas»* | **Ir a CCOO** |
| *«notas enviadas»*, *«memos enviados»* | **Ir a CCOO, Enviados** |
| *«expedientes»*, *«crear expediente»* | **Ir a Expedientes** |
| *«mis expedientes»* | **Mis expedientes** |
| *«legajos»* | **Ir a Legajos** |
| *«inicio»*, *«tareas»*, *«pendientes»*, *«para firmar»* | **Ir a Inicio** |

- **Tiene que coincidir todo lo que escribiste.** *«nota aclaratoria»* no muestra ningún atajo: busca esas palabras.
- **No cambia la búsqueda.** La lista de resultados sale igual, abajo. Aparecen como máximo 2 atajos.
- **Crear nota** y **Crear memo** aparecen solo si tu municipio usa esos tipos de documento.
- **En el celular** no aparecen los atajos para crear, ni **Mis expedientes**, ni **Ir a CCOO, Enviados**.

---

## Filtros

Arriba de la lista hay **una sola fila** de filtros:

| Filtro | Qué hace |
|--------|----------|
| **Todo** / **Documentos** / **Expedientes** | Muestra todo o solo un tipo |
| **Legajos** | Aparece solo si la búsqueda encontró legajos |
| **Desde** y **Hasta** | Acotan por fecha |
| **Sin IA** | Busca solo por número y por texto. No busca por contenido, y el chat contesta solo lo simple, sin IA |

En el celular, la fila se desliza de costado.

Si una fecha no sirve, ves el aviso *«Ese filtro no se puede usar. Probá con otras fechas.»*.

---

## Las tarjetas de resultados

![Resultados de una búsqueda: el campo, los filtros, las tarjetas y el chat a la derecha](../capturas/busqueda-resultados.png)

Cada resultado es una tarjeta. Tiene una etiqueta que dice qué es: **Documento**, **Expediente**, **Legajo** o **Ficha**. Además muestra el número, la referencia y un resumen corto de hasta 2 líneas.

Si un documento está dentro de un expediente, la tarjeta lo dice: *«en el expediente EE-…»*.

### Desplegar y abrir

![Tarjeta de un expediente desplegada, con el resumen y «Abrir el expediente»](../capturas/busqueda-tarjeta-expediente.png)

- **Un clic en la tarjeta la despliega.** No salís de la lista.
- **Para entrar**, desplegala y tocá la franja de abajo: **«Abrir el documento»**, **«Abrir el expediente»** o **«Abrir el legajo»**.
- **Un clic en «en el expediente EE-…»** abre ese expediente, no el documento. En la computadora se abre en una pestaña nueva.

Qué ves al desplegar:

| Tarjeta | Qué muestra desplegada |
|---------|------------------------|
| **Documento** | El resumen largo |
| **Expediente** | El estado, con su color; el **Trámite** (tipo de expediente); el **Administrador**; los sectores **Con actuación** y el resumen largo |
| **Legajo** | El resumen del legajo |
| **Ficha** | El Trámite, el Administrador, los sectores Con actuación y el resumen corto. No se abre |

---

## Ficha: lo que no podés abrir

A veces buscás un expediente que existe, pero no podés abrir porque no es de tu sector. En vez de no mostrarte nada, el Asistente te muestra una **ficha**. Es una tarjeta gris con un candado que te dice por qué no lo podés abrir:

| Qué dice la ficha | Qué hacer |
|-------------------|-----------|
| *«No podés abrirlo: lo tiene…»*, con la repartición y el sector | Pedile a ese sector que le asigne una actuación a tu área, con el botón **«Asignar»** |
| *«No podés abrirlo: está archivado»* | Hace falta un permiso. Pedíselo al administrador de GDI de tu municipio |

Tocá la ficha para desplegarla. Ahí ves el mismo consejo, quién administra el expediente y qué sectores tienen actuación. La ficha no se abre, aunque la toques varias veces.

Por ejemplo, Lucía, de Mesa de Entradas de la Municipalidad del Futuro, busca `EE-2026-000414-MUNDEV-HABI`. El expediente ahora lo tiene Bromatología. Lucía ve la ficha con el candado, que nombra a Bromatología, y le pide a ese sector que le asigne una actuación a Mesa de Entradas.

Reglas de la ficha:

- **Se encuentra solo por número o por referencia del expediente.** Nunca por lo que dicen sus documentos. El número puede ser corto: `116` o *«expediente 116»* también traen la ficha.
- **Es solo para expedientes.** Un documento o un legajo que no podés ver no aparece.
- **Un expediente reservado** que no podés ver **no aparece nunca**, tampoco como ficha.
- **Un expediente cerrado** que no podés abrir sale como ficha, con el aviso de que está archivado (ver [Archivo](../expedientes/archivo.md)).
- **Hay topes:** hasta 10 fichas por búsqueda y un tope por persona por día.
- Si tenés el permiso **Ver todos los expedientes**, no ves fichas: abrís todos los expedientes, salvo los reservados y los cerrados.

!!! info "Busco solo en lo que podés ver"
    Fuera de las fichas, el Asistente te muestra solo lo que podés abrir. Los permisos los controla el sistema, no el chat.

---

## Chat «Ayudame a buscar»

![El asistente repregunta con botones: Documento, Expediente o Legajo](../capturas/busqueda-repregunta.png)

En la computadora, el chat del **Asistente** está a la derecha de la lista. En el celular, arriba.

- Tocá **«Ayudame a buscar»** cuando no encontraste lo que buscabas.
- También podés escribirle en el campo *«Contame qué buscás»*.
- A veces arranca solo, cuando hace falta afinar la búsqueda.

Qué hace el chat:

- te dice en una línea qué entendió que buscás;
- si hace falta, te repregunta con botones (por ejemplo, si es un documento o un expediente, o de qué año);
- con lo que respondés, **filtra la lista**;
- te puede proponer buscar con otra palabra parecida;
- si no hay resultados, te sugiere qué probar;
- si le preguntás cómo se hace algo en GDI, te da el link a esta ayuda.

El chat **no inventa resultados**: solo nombra lo que está en la lista. No te dice que existe algo que no podés ver. Y no cambia nada: solo busca.

Abajo del chat siempre está el aviso *«Busco solo en lo que podés ver»*.

---

## Cuando no hay resultados

La pantalla dice *«No encontramos nada con…»* y el chat te explica qué probar:

| Buscaste | Qué puede pasar | Qué probar |
|----------|-----------------|------------|
| **Un número** | El papel es de antes de que tu municipio usara GDI, está escrito distinto o lo tiene un área a la que no tenés acceso | Revisá el número. Si sabés qué área lo tiene, pedíselo |
| **Palabras** | Las palabras no están en nada que puedas ver | Usá menos palabras, otra parecida o el número completo |
| **Una fecha** | Ese día no se creó ningún expediente ni se firmó ningún documento que puedas ver | Probá con otro día |

Si tenés puestas las fechas **Desde** o **Hasta**, el chat también te sugiere sacarlas.

!!! info "El aviso es siempre el mismo"
    El chat no te dice si el papel existe y no lo podés ver. Solo te cuenta los motivos posibles.

Si escribiste una pregunta, como *«¿cómo giro un expediente?»*, y no hay resultados, el chat busca la respuesta en esta ayuda. Para eso usa la IA.

---

## Topes y avisos

| Aviso | Qué significa | Qué hacer |
|-------|---------------|-----------|
| *«Hiciste muchas búsquedas seguidas. Esperá un momento y volvé a probar.»* | Pasaste el tope de búsquedas. Repetir muchas veces la misma búsqueda también cuenta | Esperá un momento y buscá de nuevo |
| *«La IA no está disponible en este momento.»* | La parte inteligente no puede responder ahora | Nada. La búsqueda sigue andando por número y por texto |
| *«Son muchos resultados: sumá otra palabra o elegí las fechas para achicar la lista.»* | Hay 100 resultados o más y la IA no puede ayudarte a afinar | Agregá una palabra o usá **Desde** y **Hasta** |
| *«El chat no pudo responder. La lista sigue andando.»* | Falló el chat, o mandaste muchos mensajes seguidos | Seguí con la lista. Esperá un momento y probá de nuevo |
| *«Una parte de la búsqueda tardó demasiado: puede haber más resultados.»* | Una de las formas de buscar no llegó a tiempo | Volvé a buscar o usá un filtro |
| *«Hay más resultados: probá con un filtro para achicar la lista.»* | La lista es muy larga | Usá los filtros, o tocá **Ver más** si aparece |

**El chat tiene un tope diario por persona.** Cuando lo pasás, el chat sigue andando para lo simple: un número completo, un número suelto o una búsqueda sin resultados. Para el resto, no usa IA hasta el día siguiente. La lista de resultados no se corta.

---

## Preguntas frecuentes

??? question "¿El Asistente me muestra todo el municipio?"
    Te muestra lo que podés abrir. De los expedientes que no podés abrir, te muestra solo la ficha, si los buscás por número o por referencia.

??? question "Busqué por el número y me salió una ficha con candado. ¿Qué hago?"
    Leé el motivo en la ficha. Si lo tiene otra área, pedile a ese sector que le asigne una actuación a la tuya. Si está archivado, pedile el permiso al administrador de GDI de tu municipio.

??? question "¿Puedo buscar sin IA?"
    Sí. Prendé **Sin IA** en la fila de filtros. Busca solo por número y por texto.

??? question "No encontré lo que buscaba. ¿Puedo avisar?"
    Sí. Al final de la lista está el botón **«Reportalo así podemos mejorar»**.
