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

!!! info "Si ves pocos documentos, la búsqueda por contenido busca entre los tuyos"
    La búsqueda por contenido elige primero los documentos más parecidos de todo el municipio y después saca los que no podés ver. Si con eso te quedan menos resultados que los que entran en la página, GDI busca de nuevo, solo entre los documentos que ves. Antes hacía esa segunda búsqueda solo cuando no quedaba ninguno, y a quien ve pocos documentos le traía 1 o 2 aunque hubiera más.

---

## Qué podés escribir

### Un número de expediente a medias

No hace falta el número completo. Estas formas traen el mismo expediente, primero en la lista:

| Escribís | Encuentra |
|----------|-----------|
| `EE-2026-000038-MUNDEV-HABI` | El número completo |
| `EE-2026-000038` | Sin el final del municipio y la repartición |
| `EE-2026-38` | Sin los ceros |
| `2026-000038` | Sin la sigla del principio |
| `38/2026` | Número y año, como se dice en la oficina |

Si buscás un número de expediente, la lista trae ese expediente, no documentos sueltos que lo nombran.

### Solo un número

Podés escribir el número y nada más, sin sigla, sin ceros y sin año. El Asistente trae primero el expediente y los documentos que tienen ese número, de cualquier año y de cualquier tipo. La tarjeta dice que apareció *«por número»*.

Por ejemplo, en la **Municipalidad del Futuro** escribís `127` y aparecen primero el expediente `EE-2026-000127-MUNDEV-HABI` y el informe `IF-2026-00000127-MUNDEV-OBRAS`. Si hay varios, va primero el más nuevo.

Reglas del número suelto:

- **Sale solo lo que podés ver.** Un expediente o un documento con ese número que no es tuyo no aparece.
- **Vale cuando escribís solo el número.** *«calle 127»* o *«decreto 127»* se buscan como texto, igual que antes.
- **Un año suelto** (`2026`) no se busca como número.
- **La ficha con candado** de un expediente que no podés abrir sigue pidiendo 4 cifras o más. Ver [Ficha: lo que no podés abrir](#ficha-lo-que-no-podes-abrir).

### Un legajo, por número o por nombre

Escribís el número del legajo (por ejemplo `RLM-2026-35`) o su nombre (por ejemplo *«Panadería La Espiga»*) y el legajo aparece primero.

Ves los legajos **en cualquier estado** (Activo, Suspendido, Archivado o los que defina su familia), siempre que tengas permiso para ver esa familia. Ver [Permisos de los legajos](../legajos/index.md#permisos).

### Con errores de tipeo

El Asistente corrige errores de tipeo y busca también palabras parecidas. Por ejemplo:

- escribís *«pananeria»* y te trae lo de **panadería**;
- escribís *«panaderías»* y te trae los documentos que dicen **panadería**;
- escribís *«habilitación del local»* y encuentra *«habilitación local»*: las palabras cortas como «del», «de» o «la» no son obligatorias.

!!! info "Con «Sin IA» no corrige"
    La corrección de errores de tipeo usa la IA. Si prendés **Sin IA**, busca exactamente lo que escribiste. Si la IA no está disponible, también busca lo que escribiste y te avisa.

Dentro de cada grupo de resultados, lo más parecido a lo que escribiste va primero. Si dos se parecen igual, va primero el más nuevo.

---

## Filtros

Arriba de la lista hay **una sola fila** de filtros:

| Filtro | Qué hace |
|--------|----------|
| **Todo** / **Documentos** / **Expedientes** | Muestra todo o solo un tipo |
| **Legajos** | Aparece solo si la búsqueda encontró legajos |
| **Desde** y **Hasta** | Acotan por fecha |
| **Sin IA** | Busca solo por número y por texto. No busca por contenido ni usa el chat |

En el celular, la fila se desliza de costado.

Si una fecha no sirve, ves el aviso *«Ese filtro no se puede usar. Probá con otras fechas.»*.

---

## Las tarjetas de resultados

Cada resultado es una tarjeta. Tiene una etiqueta que dice qué es: **Documento**, **Expediente**, **Legajo** o **Ficha**. Además muestra el número, la referencia y un resumen corto de hasta 2 líneas.

Si un documento está dentro de un expediente, la tarjeta lo dice: *«en el expediente EE-…»*.

### Desplegar y abrir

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

A veces buscás un expediente que existe, pero no podés abrir porque no es de tu sector. En vez de no mostrarte nada, el Asistente te muestra una **ficha**. Es una tarjeta gris con un candado y la leyenda *«Solo ficha: no tenés acceso a este expediente»*.

La ficha te dice qué sector lo administra y qué sectores tienen actuación. Así sabés a quién pedírselo.

Por ejemplo, Lucía, de Mesa de Entradas de la Municipalidad del Futuro, busca `EE-2026-000414-MUNDEV-HABI`. El expediente ahora lo tiene Bromatología. Lucía ve la ficha con el candado y sabe que se lo tiene que pedir a ese sector.

Reglas de la ficha:

- **Se encuentra solo por número o por referencia del expediente.** Nunca por lo que dicen sus documentos.
- **Es solo para expedientes.** Un documento o un legajo que no podés ver no aparece.
- **Un expediente reservado** que no podés ver **no aparece nunca**, tampoco como ficha.
- **Un expediente cerrado** sale como ficha si no tenés el permiso **Archivo** (ver [Archivo](../expedientes/archivo.md)).
- **Hay topes:** hasta 10 fichas por búsqueda y un tope por persona por día.
- Si tenés el permiso **Ver todos los expedientes**, no ves fichas: abrís todos los expedientes, salvo los reservados y los cerrados.

!!! info "Busco solo en lo que podés ver"
    Fuera de las fichas, el Asistente te muestra solo lo que podés abrir. Los permisos los controla el sistema, no el chat.

---

## Chat «Ayudame a buscar»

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

## Topes y avisos

| Aviso | Qué significa | Qué hacer |
|-------|---------------|-----------|
| *«Hiciste muchas búsquedas seguidas. Esperá un momento y volvé a probar.»* | Pasaste el tope de búsquedas | Esperá unos segundos y buscá de nuevo |
| *«La IA no está disponible en este momento.»* | La parte inteligente no puede responder ahora | Nada. La búsqueda sigue andando por número y por texto |
| *«El chat no pudo responder. La lista sigue andando.»* | Falló el chat | Seguí con la lista o probá de nuevo |
| *«Una parte de la búsqueda tardó demasiado: puede haber más resultados.»* | Una de las formas de buscar no llegó a tiempo | Volvé a buscar o usá un filtro |
| *«Hay más resultados: probá con un filtro para achicar la lista.»* | La lista es muy larga | Usá los filtros, o tocá **Ver más** si aparece |

**El chat tiene un tope diario por persona.** Cuando lo pasás, el chat sigue andando para lo simple: un número completo, un número suelto o una búsqueda sin resultados. Para el resto, no usa IA hasta el día siguiente. La lista de resultados no se corta.

---

## Preguntas frecuentes

??? question "¿El Asistente me muestra todo el municipio?"
    Te muestra lo que podés abrir. De los expedientes que no podés abrir, te muestra solo la ficha, si los buscás por número o por referencia.

??? question "Busqué por el número y me salió una ficha con candado. ¿Qué hago?"
    La ficha te dice qué sector lo administra. Pedíselo a ese sector.

??? question "¿Puedo buscar sin IA?"
    Sí. Prendé **Sin IA** en la fila de filtros. Busca solo por número y por texto.

??? question "No encontré lo que buscaba. ¿Puedo avisar?"
    Sí. Al final de la lista está el botón **«Reportalo así podemos mejorar»**.
