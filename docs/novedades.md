---
description: Novedades de GDI, mes por mes, con el link a la guía de cada funcionalidad.
---

<!-- Esta página espeja el blog https://gdilatam.com/novedades.
     Fuente: GDI-WebLanding/src/lib/data/novedades.ts.
     Cuando sale una entrega nueva, se suma allá y acá arriba (la más nueva primero). -->

# Novedades

Lo nuevo en GDI, mes por mes. Cada entrega tiene su nota completa en el [blog de Novedades](https://gdilatam.com/novedades) y cada novedad, el link a la guía que explica cómo se usa.

## 27 de diciembre de 2026: los mismos filtros en todas las listas y un historial más completo

Diciembre 2026: los filtros están en el mismo lugar en Documentos, Expedientes, CCOO y Legajos, el historial cuenta cómo terminó cada propuesta y tu asistente de IA entiende números abreviados.

- **Los filtros, siempre en el mismo lugar** (Mejora). En Documentos, Expedientes, CCOO y Legajos, los filtros están dentro del buscador, en el botón de la punta derecha. El botón muestra cuántos tenés puestos. Por ejemplo, en la Municipalidad del Futuro, Juana Pérez busca los informes firmados de esta semana: elige **Firmado**, **Esta semana** e **IF**, y el botón muestra un **3**. [Ver la guía](usuarios/documentos/index.md#filtros)
- **El historial cuenta cómo terminó cada propuesta** (Mejora). Cuando alguien propone un documento para un expediente, la propuesta queda en el Historial con la etiqueta **Vinculada** o **Rechazada**. Así se sabe quién la hizo, cuándo y qué pasó. [Ver la guía](usuarios/expedientes/movimientos.md#propuestas-aceptadas-y-rechazadas)
- **Tu cuenta, en una sola ventana** (Mejora). Tocás tu nombre, abajo a la izquierda, y ves tu foto, la repartición con la que firmás, tu sello y tus revisores de firma. Es la misma ventana para todos, trabajes en un sector o en varios. [Ver la guía](usuarios/inicio/index.md#tu-cuenta)
- **GDI revisa los PDF que importás** (Mejora). Si un PDF sin firmas trae contenido que se ejecuta solo al abrirlo, GDI se lo saca. Si el PDF ya viene firmado y algo llama la atención, te avisa en Previsualizar y al firmar. Si es peligroso, no lo guarda y te dice por qué. [Ver la guía](usuarios/documentos/documento-importado.md#avisos-al-importar-un-pdf)
- **Tu asistente de IA entiende números abreviados** (Mejora). Si conectaste GDI con Claude, ChatGPT u otro asistente, le podés pedir *«abrí el 533/2026»* sin escribir el número completo. Si hay varios, te muestra las opciones para que elijas. [Ver la guía](desarrollo/gateway/mcp-server.md)

## 23 de diciembre de 2026: elegís en qué orden se firma y firmás sin salir del expediente

Diciembre 2026: quien prepara un documento decide en qué orden firma cada persona, los documentos propuestos se firman desde el expediente y cada sector reabre los expedientes que cerró.

- **Elegí en qué orden firma cada uno** (Nueva funcionalidad). Al lado de cada firmante hay un desplegable: **Indistinto**, **1, 2, 3…** o **Último**. Los que tienen el mismo número firman a la vez, y el Último le da el número al documento. Por ejemplo, en la Municipalidad del Futuro, Jorge tiene el 1 y Juan el 2: a Juan se le habilita la firma cuando firmó Jorge. [Ver la guía](usuarios/documentos/crear-editar-documento.md#cuando-firma-cada-uno)
- **Firmá sin salir del expediente** (Nueva funcionalidad). Si un documento propuesto espera tu firma, lo elegís en el expediente, ves *«Te toca firmar este documento»* y lo firmás ahí mismo. Si todavía no es tu turno, ves quién falta. [Ver la guía](usuarios/expedientes/vincular-documentos.md#firmar-una-propuesta-sin-salir-del-expediente)
- **Tu sector reabre los expedientes que cerró** (Mejora). El sector que administraba un expediente cuando se cerró ahora lo puede reabrir, sin pedírselo a quien tiene el permiso **Archivo**. Un expediente reservado lo reabre solo quien tiene ese permiso y es titular de la repartición. Por ejemplo, Ana, de Habilitaciones, cerró uno por error: lo busca por número y lo reabre ella misma. [Ver la guía](usuarios/expedientes/archivo.md#reabrir-un-expediente)
- **El Asistente lee todos los documentos del expediente que podés ver** (Mejora). También los que entraron por una propuesta. No lee los reservados ni los desvinculados. [Ver la guía](usuarios/asistente-ai/index.md)
- **La sesión dura más** (Mejora). GDI te pide entrar de nuevo después de 3 días sin uso, o a los 30 días de haber entrado. Antes eran 48 horas y 10 días.
- **Una carpeta lista para manejar el BackOffice con IA** (Administración). El administrador descarga una carpeta, carga sus datos una sola vez y la abre con Claude Code. Desde ahí pide las tareas de todos los días, como dar de alta a una persona. Lo delicado, como las keys o el rol Administrador, se hace solo desde la pantalla. [Ver la guía](administradores/operar-por-api.md)

## 16 de diciembre de 2026: un buscador que entiende más y los expedientes archivados de tu sector

Diciembre 2026: el Asistente de Búsqueda entiende números a medias, fechas y plurales, te lleva directo a las pantallas y te dice por qué no podés abrir un expediente. Además, cada sector puede leer los expedientes que archivó.

- **Buscá un número como te salga** (Mejora). El Asistente de Búsqueda encuentra el expediente aunque escribas el número sin los ceros, con espacios o solo el número y el año. Por ejemplo, en la Municipalidad del Futuro, `EE 2026 414` y `414/2026` encuentran `EE-2026-000414-MUNDEV-HABI`. [Ver la guía](usuarios/busqueda/buscador-general.md#que-podes-escribir)
- **Buscá por fecha, en singular o en plural** (Mejora). Si escribís `16/12/2026`, la lista trae los expedientes creados y los documentos firmados ese día que podés ver. *«Subsidios»* también encuentra *«subsidio»*. Si parece un error de tipeo, el chat te pregunta *«¿Quisiste decir…?»*. [Ver la guía](usuarios/busqueda/buscador-general.md#una-fecha)
- **Escribí la acción y entrá directo** (Nueva funcionalidad). Escribís *«crear nota»* o *«mis expedientes»* y arriba de los resultados aparece un botón que te lleva a esa pantalla. [Ver la guía](usuarios/busqueda/buscador-general.md#atajos-a-pantallas)
- **Si no lo podés abrir, te dice por qué** (Mejora). Un expediente de otro sector sale como una ficha con candado, que dice qué sector lo tiene y qué pedirle. Los reservados que no podés ver no aparecen nunca. Y cuando no hay resultados, el chat te sugiere qué probar. [Ver la guía](usuarios/busqueda/buscador-general.md#ficha-lo-que-no-podes-abrir)
- **Tu sector lee los expedientes que archivó** (Nueva funcionalidad). El sector que administraba un expediente cuando se cerró lo encuentra en Expedientes, por número o por texto, con la marca **Archivado**, y lo lee completo. Para reabrirlo hace falta el permiso **Archivo**. Por ejemplo, Ana, de Habilitaciones, busca un expediente que su sector cerró y lee sus documentos. [Ver la guía](usuarios/expedientes/archivo.md)

## 14 de diciembre de 2026: Documentos relacionados, PDF importado de hasta 20 MB y el Sync con un agente de IA

Diciembre 2026: un documento se relaciona con otros documentos oficiales, el PDF importado sube a 20 MB y el BackOffice da el texto para que un agente de IA instale el GDI Sync.

- **Documentos relacionados** (Nueva funcionalidad). Al redactar, en la caja «Relacionar documento», elegís los documentos oficiales con los que se relaciona el tuyo, hasta 30. Se ven en Previsualizar, en la firma y en el documento firmado, como «Relación con:» y «Relación desde:». Si podés abrir un documento firmado, podés abrir sus relacionados. Los reservados y los memos no se relacionan. Por ejemplo, en la Municipalidad del Futuro, Laura Méndez relaciona su informe con el decreto que llamó a licitación: quien abre el decreto ve «Relación desde:» con el informe. [Ver la guía](usuarios/documentos/documentos-relacionados.md)
- **Importar un PDF de hasta 20 MB** (Mejora). Al importar un documento por pantalla, el PDF puede pesar hasta 20 MB (antes, 10 MB). [Ver la guía](usuarios/documentos/documento-importado.md)
- **El Sync, con un agente de IA** (Administración). En BackOffice › Sistema › Sync, el bloque «Con un agente de IA» trae el texto para copiarle a un agente de IA en la PC del municipio, que instala y corre el Sync. La key no va en el texto: la pegás vos en el `.env`. [Ver la guía](administradores/backups.md#paso-2-obtener-el-cliente)

## 11 de diciembre de 2026: Licencias con firma «a cargo», revisor de firma y keys que maneja el municipio

Diciembre 2026: un funcionario firma «a cargo» de la repartición de otro que está de licencia, un firmante elige quién revisa lo que le mandan a firmar, el administrador genera la key del GDI Sync y el BackOffice acepta solo keys de tipo BackOffice. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-12-licencias-revisor-de-firma-key-del-sync).

- **Licencias: otro firma «a cargo» de la repartición** (Nueva funcionalidad). Cuando el titular de una repartición se va de licencia, el administrador pone a otra persona a cargo, en BackOffice › Organigrama. Los pedidos de firma del titular le llegan a esa persona. El documento lo dice: en la Municipalidad del Futuro, Ana López, secretaria de Hacienda, se va de licencia y María Rodríguez queda a cargo: el PDF sale firmado por **María Rodríguez · Secretario (A cargo) · Secretaría de Hacienda**. Cuando el titular vuelve, el administrador saca el «a cargo» y lo que no se firmó vuelve al titular. [Ver la guía](usuarios/documentos/a-cargo-temporalmente.md)

    ![BackOffice › Organigrama: Hacienda con la marca «A cargo» y «A cargo temporalmente: María Rodríguez»](usuarios/capturas/novedades-1112-organigrama-a-cargo.png)

- **Revisor de firma: alguien lee el documento antes de que lo firmes** (Nueva funcionalidad). Si firmás muchos documentos, elegís hasta 5 personas que los revisen antes que vos. Tocás tu nombre, abajo a la izquierda, y en «Mi perfil» tocás **«Gestionar revisores de firma»**. Mientras nadie lo aprueba, el documento está en «A mi firma» con la etiqueta **«En revisión»**, y lo podés firmar igual. El revisor aprueba o devuelve el documento: no firma y no sale en el PDF. Por ejemplo, en la Municipalidad del Futuro, Ana Gómez revisa lo que le mandan a firmar a Carlos Ruiz, secretario de Hacienda. Ana toca «Aprobar» y a Carlos le llega para firmar, con la marca «Revisado por Ana Gómez». [Ver la guía](usuarios/documentos/revisor-de-firma.md)

    ![Mi perfil › Revisores de firma, con Ana Gómez en «Tus revisores» y el buscador «Sumar un revisor»](usuarios/capturas/novedades-1112-panel-revisores-de-firma.png)

    ![Documentos › A mi firma: un informe con las etiquetas «Firmar ahora» y «En revisión · Ana Gómez»](usuarios/capturas/novedades-1112-a-mi-firma-en-revision.png)

- **La key del GDI Sync la genera el municipio** (Administración). Un administrador entra al BackOffice, en Sistema › Sync, y toca «Generar key del Sync». Le llega al mail un código de 6 números para confirmar. La pantalla muestra la key una sola vez: la copiás en la PC que guarda la copia del municipio. Si generás una nueva, la anterior deja de andar y todos los administradores reciben un mail. Las keys del Sync que ya andaban siguen andando. [Ver la guía](administradores/backups.md#paso-1-generar-la-key-del-sync)

    ![BackOffice › Sync, con el botón «Generar key del Sync»](usuarios/capturas/novedades-1112-sync-generar-key.png)

- **Al BackOffice solo entran keys de tipo BackOffice** (Administración). Para operar el BackOffice por API, por ejemplo con un asistente de IA, hace falta una key de tipo **BackOffice**. Una key de tipo API, la del Gateway, ya no entra al BackOffice: la respuesta es un error 403. Si usabas una key de tipo API para el BackOffice, creá una nueva en BackOffice › API Keys › Nueva API Key, tipo «BackOffice (operar con IA)». Las keys de tipo API siguen andando en el Gateway, para documentos y expedientes. [Ver la guía](administradores/operar-por-api.md#paso-1-crear-la-api-key)

    ![BackOffice › API Keys › Nueva API Key, con el tipo «BackOffice (operar con IA)» elegido](usuarios/capturas/novedades-1112-api-key-tipo-backoffice.png)

## 27 de noviembre de 2026: Estado y cierre del expediente, Asistente de Búsqueda e Impresora GDI

Noviembre 2026: estado y cierre del expediente con su Archivo, un Asistente de Búsqueda con chat, la Impresora GDI para mandar a GDI desde cualquier programa y el panel de atributos del expediente.

- **Estado del expediente y cierre** (Nueva funcionalidad). El sector administrador marca si el expediente está En trámite o Paralizado, siempre con un motivo. Para cerrarlo elige cómo terminó y el sistema genera el documento de cierre (`CIEX`). [Ver la guía](usuarios/expedientes/atributos.md#estado)
- **Archivo: los expedientes cerrados, en un solo lugar** (Nueva funcionalidad). Quien tiene el permiso Archivo ve todos los cerrados del municipio, los lee sin reabrirlos y, si hace falta, los reabre mandándolos a un sector. [Ver la guía](usuarios/expedientes/archivo.md)
- **Asistente de Búsqueda: una sola lista y un chat que te ayuda** (Nueva funcionalidad). Escribís un número, un tema o una persona y ves primero lo más probable, con filtros en una fila. De un expediente que no podés abrir ves una ficha con candado que te dice qué sector lo tiene. Si no lo encontrás, tocás «Ayudame a buscar». [Ver la guía](usuarios/busqueda/buscador-general.md)
- **Impresora GDI: de cualquier programa al expediente, firmado** (Nueva funcionalidad). Imprimís en la impresora «Enviar a GDI» desde cualquier programa, aunque solo sepa imprimir. Se abre GDI con el PDF: elegís el tipo, la referencia y el expediente, y tocás «Firmar y vincular». [Ver la guía](usuarios/documentos/importar-desde-pc.md)
- **El editor de un documento compartido puede cancelar la firma** (Mejora). Si te compartieron el documento como editor, ves «Cancelar Firma» igual que quien lo creó. [Ver la guía](usuarios/documentos/rechazar-y-subsanar.md)
- **Íconos de clase y de firma en la lista de tipos** (Mejora). Cada tipo de documento muestra si es texto, formulario, nota, memo o importado, y qué firma lleva. [Ver la guía](usuarios/documentos/crear-editar-documento.md)
- **Movimientos finalizados con los cambios de estado** (Mejora). En el Panel del expediente, la línea de tiempo también muestra cada cambio de estado, el cierre y la reapertura. [Ver la guía](usuarios/expedientes/panel.md#movimientos-finalizados)
- **Permisos para ver, con nombres claros** (Administración). En el BackOffice, «Búsqueda global» pasa a llamarse «Ver todos los documentos» y «Ver todos los expedientes». El Excel del organigrama trae esas columnas y la de Archivo. [Ver la guía](administradores/usuarios.md#permisos-para-ver)
- **Panel de atributos y objetivo del expediente** (Nueva funcionalidad). Cada tipo de expediente puede tener un objetivo, y el expediente muestra sus atributos en un panel propio. [Ver la guía](usuarios/expedientes/atributos.md)
- **Documentos: solapas con ícono y punto rojo** (Mejora). Las solapas de Documentos llevan ícono y texto, y un punto rojo te avisa dónde hay algo nuevo. [Ver la guía](usuarios/documentos/index.md#punto-rojo)
- **Crear un documento desde el expediente y dejarlo propuesto** (Mejora). En Vincular › Nuevo Documento podés destildar «Vincular automáticamente cuando se firme»: al firmarse, queda en Documentos propuestos. [Ver la guía](usuarios/expedientes/vincular-documentos.md#4-bis-resultado-con-el-checkbox-destildado-documento-firmado-y-propuesto)
- **Aviso de documento ya vinculado** (Mejora). Si el documento ya está en el expediente, GDI te avisa en vez de dar un error. [Ver la guía](usuarios/expedientes/vincular-documentos.md#reglas-de-negocio)
- **Adjuntos del PDF importado, en el documento oficial** (Mejora). Si el PDF que importás ya trae archivos adjuntos, aparecen en el documento firmado. [Ver la guía](usuarios/documentos/documento-importado.md#pdf-que-ya-trae-adjuntos)
- **Formularios controlados con grupos dentro de grupos** (Mejora). Un grupo que se repite puede tener adentro otro grupo. [Ver la guía](usuarios/documentos/documento-ffcc.md#grupos-que-se-repiten)
- **Contenido de un formulario por API** (Integraciones). `/content` de un formulario controlado trae los campos y los datos cargados. [Ver la guía](desarrollo/gateway/rest-api/documentos.md#contenido-del-documento)

## 20 de noviembre de 2026: Borradores que se escriben entre dos y formularios con grupos que se repiten

Noviembre 2026: borradores compartidos por turnos, formularios controlados con grupos de campos que se repiten, documentos firmados propuestos a un expediente y adjuntos dentro del PDF de Notas y Memos. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-11-borradores-compartidos-formularios-grupos).

- **Borradores compartidos, una persona escribe por vez** (Nueva funcionalidad). Compartís un borrador desde la caja «Compartir» y otra persona lo edita y lo puede mandar a firma. Uno escribe y los demás miran: «Tomar edición» y «Soltar» pasan el turno. El editor también suma tablas. [Ver la guía](usuarios/documentos/crear-editar-documento.md#compartir-un-borrador-y-editarlo-por-turnos)
- **Lo que editaste, en Mis Documentos** (Mejora). Cuando se firma un borrador que editaste, el documento aparece en tu lista de Mis Documentos y lo encontrás por referencia. [Ver la guía](usuarios/documentos/index.md#solapas)
- **Formularios controlados con grupos que se repiten** (Nueva funcionalidad). El administrador arma un grupo de campos (por ejemplo, Nombre, Apellido y DNI) y el usuario lo repite con «+ Agregar persona», sin saber de antemano cuántas personas van. Si el grupo no tiene campos obligatorios y no lo tocás, el documento se firma igual. [Ver la guía](usuarios/documentos/documento-ffcc.md#grupos-que-se-repiten)
- **Formularios controlados con texto redactado** (Nueva funcionalidad). El administrador carga una plantilla y el documento sale como un texto redactado con los datos del formulario. El resumen de IA lee también ese texto, así dice qué resolvió el acto. [Ver la guía](administradores/plantilla-ffcc.md)
- **Proponer un documento a un expediente que ves** (Nueva funcionalidad). Si ves el expediente pero no podés vincular, igual le proponés un documento firmado. El área responsable lo acepta o lo rechaza. [Ver la guía](usuarios/expedientes/vincular-documentos.md)
- **Adjuntos dentro de Notas y Memos** (Mejora). Una nota o un memo lleva sus adjuntos dentro del PDF firmado, y los destinatarios los ven y los descargan. [Ver la guía](usuarios/notas/index.md#archivos-adjuntos-en-la-nota)
- **El legajo, ordenado en solapas** (Mejora). El detalle del legajo se divide en solapas, y el estado se cambia desde la caja Estado de la solapa Datos. [Ver la guía](usuarios/legajos/index.md#solapas-del-detalle-de-legajo)
- **Etiquetas de sector que se leen siempre** (Mejora). Toda etiqueta de sector lleva el color del sector de fondo y un texto que se lee sobre cualquier color. Al pasar el mouse dice la repartición y el sector. [Ver la guía](usuarios/expedientes/index.md#etiquetas-de-sector)
- **El PDF se abre bien en el celular** (Mejora). En el celular, «Ver PDF» abre el documento en una pestaña nueva con la dirección de GDI de tu municipio. [Ver la guía](usuarios/documentos/index.md#ver-el-pdf-desde-el-celular)
- **Sellos de firma parejos** (Firma). Todos los sellos llevan letra del mismo tamaño: una línea larga se parte en dos renglones. [Ver la guía](usuarios/documentos/proceso-de-firma.md#como-queda-la-firma-en-el-pdf)
- **Se firma un importado con muchas firmas de afuera** (Firma). Un PDF que ya trae muchas firmas de otro sistema se firma en GDI, y sus firmas de origen siguen válidas. [Ver la guía](usuarios/documentos/proceso-de-firma.md#como-queda-la-firma-en-el-pdf)
- **Aviso claro cuando un archivo es demasiado grande** (Mejora). Si un archivo pasa el tope, GDI dice cuál es el máximo y qué hacer. [Ver la guía](usuarios/documentos/documento-importado.md#avisos-al-importar-un-pdf)
- **Cuentagotas para el color institucional** (Administración). En el BackOffice tomás el color del logo con un clic. [Ver la guía](administradores/informacion-general.md#tomar-el-color-del-logo-con-el-cuentagotas)
- **Alta de legajo sin duplicados por API** (Integraciones). Si un sistema reintenta el alta de un legajo, GDI no crea uno repetido. [Ver la guía](desarrollo/gateway/rest-api/legajos.md#reintentos-seguros-idempotency-key)

## 27 de octubre de 2026: Cada uno ve lo de su sector, y los documentos llevan imágenes

Octubre 2026: filtro por sector para todo GDI, imágenes en Notas y Memos, buscador dentro de los legajos y alta del vecino desde el expediente. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-10-filtro-por-sector-imagenes-en-notas).

- **Si trabajás en varios sectores, elegís desde cuál mirar** (Nueva funcionalidad). Tocás tu foto en el menú y aparece el organigrama: marcás uno o varios sectores y el Inicio, Expedientes, Documentos, Legajos y Comunicaciones muestran solo lo de esos sectores. Si no elegís nada, ves todo como siempre. Los buscadores siguen buscando en todo el municipio. [Ver la guía](usuarios/inicio/index.md)
- **Imágenes adentro de Notas y Memos** (Mejora). El botón de imagen del editor ahora también está en Notas y Memos. Subís la foto del lugar, un plano o una captura y queda dentro del documento, sin mandarla aparte. [Ver la guía](usuarios/notas/index.md)
- **Buscador en los documentos vinculados de un legajo** (Mejora). Un legajo con muchos documentos ya no se recorre a mano: escribís el número o la referencia y lo encontrás. La lista viene por páginas, así que abre rápido aunque tenga cientos. [Ver la guía](usuarios/legajos/index.md)
- **Cargás al vecino sin salir del expediente** (Mejora). Si el vecino que inicia el trámite todavía no está cargado en GDI, lo das de alta ahí mismo, desde el expediente. No hace falta ir a otra pantalla y volver. [Ver la guía](usuarios/expedientes/index.md)

## 16 de septiembre de 2026: Entrás, ves qué te toca y firmás todo junto

Septiembre 2026: menciones con @ en el Inicio, PortaFirma para firmar varios documentos con un solo PIN y un tablero de uso del sistema para administradores. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-09-portafirma-menciones-logs).

- **Entrás y ves qué te toca hoy, y dónde te mencionaron** (Nueva funcionalidad). La pantalla de Inicio junta todo lo que depende de vos: lo que esperás firmar, los memos sin leer, las notas al sector y los expedientes donde te nombraron responsable. Si alguien te menciona con @ en un comentario, la mención aparece en tu Inicio aunque el expediente no sea de tu área. [Ver la guía](usuarios/inicio/index.md)
- **PortaFirma: firmá varios documentos a la vez** (Firma). En el PortaFirma seleccionás los documentos que querés firmar juntos y los firmás de una, escribiendo el PIN del token una sola vez (con el FirmadorGDI actualizado). Mientras el sistema los numera y los guarda, seguís con lo tuyo. [Ver la guía](usuarios/documentos/firmar-con-token.md)
- **LOGs del Sistema: el pulso del municipio en una pantalla** (Administración). En el panel de administración: cuántos de los usuarios cargados entraron en los últimos 30 días, qué se firmó esta semana y qué áreas del organigrama están activas. Seis indicadores en una vista, con rango de fechas, tablas que se exportan a CSV y un modo VIVO que se actualiza solo. [Ver la guía](administradores/logs.md)

## 18 de agosto de 2026: GDI te organiza el día: el sistema te busca a vos

Agosto 2026: pantalla de Inicio con lo que te toca hoy, firma desde el celular y expedientes que nacen con el vecino adentro. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-08-home-nuevo-firma-en-el-celular).

- **El Inicio nuevo: entrás y ves qué te toca hoy** (Nueva funcionalidad). Una sola pantalla al entrar: qué esperás firmar, qué expedientes te asignaron y dónde te nombraron responsable. Cada aviso se cierra solo cuando entrás al expediente. Se acabó recorrer bandejas para saber por dónde empezar. [Ver la guía](usuarios/inicio/index.md)
- **La firma llegó al celular** (Firma). Botón "Firmar ahora" en el teléfono, con las comunicaciones oficiales completas y el detalle de cada documento. El que está en una recorrida o en una reunión firma igual: el expediente no espera a que nadie vuelva a la oficina. [Ver la guía](usuarios/documentos/proceso-de-firma.md)
- **El vecino, en el expediente desde el minuto cero** (Nueva funcionalidad). Al crear un expediente elegís qué vecino lo inicia, con un buscador integrado. El trámite nace con el ciudadano adentro, y todo lo que pasa le llega a él también. [Ver la guía](usuarios/expedientes/index.md)

## 28 de julio de 2026: Trámites a Distancia, mejor lectura de escaneados y GDI en el celular

Julio 2026: el vecino recibe notificaciones y firma dentro del expediente, GDI lee documentos escaneados viejos y el expediente se ve bien en el teléfono. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-07-tramites-a-distancia-escaneados-celular).

- **Trámites a Distancia: el vecino, dentro del expediente** (Nueva funcionalidad). El vecino ya no necesita ir al municipio: recibe las notificaciones oficiales, ve los documentos de su trámite y firma desde donde esté. Todo queda registrado en el expediente. Si el municipio ya tiene portal de trámites, se conecta. [Ver la guía](usuarios/expedientes/index.md)
- **Ahora lee bien hasta los papeles viejos** (Inteligencia Artificial). Subís una ordenanza escaneada de hace veinte años y GDI la lee, la resume y la deja buscable por texto. Lo que estaba en una caja del archivo aparece en segundos. [Ver la guía](usuarios/documentos/documento-importado.md)
- **El expediente, también desde el celular** (Mejora). Abrís el expediente desde el teléfono y ves primero lo importante: en qué está, quién lo tiene y qué falta firmar. Para resolver fuera de la oficina, sin volver a la computadora. [Ver la guía](usuarios/expedientes/detalle-expediente.md)

## 16 de julio de 2026: Expedientes reservados, un editor más completo y adjuntos embebidos

Julio 2026: expedientes y documentos con acceso restringido, editor con imágenes y formato, y archivos adjuntos dentro de cualquier documento. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-07-reservados-editor-adjuntos).

- **Expedientes y documentos Reservados** (Nueva funcionalidad). Podés marcar un expediente o un documento como Reservado: solo acceden las personas designadas. El resto no lo ve en los listados ni puede abrirlo por link, y un candado lo identifica en todo el sistema. Pensado para legajos, sumarios y temas de personal. [Ver la guía](usuarios/expedientes/reservados.md)
- **El editor inserta imágenes y da formato** (Mejora). El editor de documentos suma imágenes, títulos, tipografía y tamaño de texto. Redactás actos, notas y memos con mejor presentación, directo dentro de GDI y sin depender de Word. [Ver la guía](usuarios/documentos/crear-editar-documento.md)
- **Archivos adjuntos dentro de cualquier documento** (Mejora). Podés embeber archivos (PDF, imágenes) dentro de cualquier documento, verlos listados en el visor del documento oficial y descargarlos con un clic. Todo el respaldo del trámite queda en un solo lugar. [Ver la guía](usuarios/documentos/previsualizar-documento.md)

## 29 de junio de 2026: Integración con X-Road, historial de expedientes e IA que lee documentos

Junio 2026: GDI se integra con X-Road EDI-RIL, el expediente suma un historial tipo conversación y el asistente de IA lee los documentos del trámite. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-06-x-road-historial-ia-lee-documentos).

- **GDI se conecta con X-Road EDI-RIL** (Integración). GDI se integra con X-Road EDI-RIL, el estándar de interoperabilidad entre organismos públicos. Los expedientes intercambian datos con otros sistemas de gobierno de forma directa, sin carga manual ni intermediarios.
- **El historial del expediente, con mensajes y anotaciones** (Mejora). Cada expediente tiene una solapa de Historial: todos los movimientos como una conversación, con la posibilidad de agregar mensajes o anotaciones sin generar un documento nuevo. Menos correos paralelos, más contexto donde corresponde. [Ver la guía](usuarios/expedientes/movimientos.md)
- **El asistente de IA del expediente lee tus documentos** (Inteligencia Artificial). El asistente de IA integrado en cada expediente accede a los documentos adjuntos y responde con el contexto real del trámite. Le podés preguntar lo que quieras sobre cualquier expediente abierto. [Ver la guía](usuarios/asistente-ai/index.md)

## 11 de junio de 2026: Tres novedades para mover más rápido los expedientes

Junio 2026: crear el documento desde el propio expediente, formularios controlados para los trámites de siempre y reparto de tareas por persona y por sector. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-06-documento-desde-el-expediente-ffcc-tareas).

- **Creá el documento desde el propio expediente** (Nueva funcionalidad). Crear o importar un documento, firmarlo y vincularlo al expediente es un solo paso, sin salir de la pantalla. Al firmar, se vincula solo. [Ver la guía](usuarios/expedientes/vincular-documentos.md)
- **Formularios controlados para los trámites de siempre** (Nueva funcionalidad). Completás unos pocos campos y GDI arma el documento y guarda el dato. Menos tipeo, menos errores y la información queda ordenada para consultar o reportar después. [Ver la guía](usuarios/documentos/documento-ffcc.md)
- **Repartí tareas por persona y por sector** (Nueva funcionalidad). Dentro del expediente asignás tareas a una persona puntual o a un sector, con responsables y seguimiento. Sabés quién tiene que hacer qué, no solo en qué área está el expediente. [Ver la guía](usuarios/expedientes/detalle-expediente.md)

## 5 de junio de 2026: Responsables, favoritos y mejoras de administración

Junio 2026: responsables asignados a cada expediente, expedientes favoritos y una administración más completa de reparticiones y usuarios. [Leer la nota en el blog](https://gdilatam.com/novedades/2026-06-responsables-favoritos-administracion).

- **Asigná responsables a cada expediente** (Nueva funcionalidad). Podés asignar uno o varios responsables a un expediente. Cada movimiento queda registrado con nombre, foto y sector, así sabés quién tiene qué en todo momento. [Ver la guía](usuarios/expedientes/panel.md)
- **Marcá expedientes como favoritos** (Nueva funcionalidad). Poné una estrella en los expedientes que seguís de cerca y tenelos siempre a mano. [Ver la guía](usuarios/expedientes/index.md)
- **Mejoras en Administración** (Administración). Transferencia de reparticiones y gestión de nombres, jerarquías y colores. Gestión de usuarios completa, con exportaciones y auditoría detallada. [Ver la guía](administradores/organigrama.md)

