---
description: Novedades de GDI, mes por mes, con el link a la guía de cada funcionalidad.
---

<!-- Esta página espeja el blog https://gdilatam.com/novedades.
     Fuente: GDI-WebLanding/src/lib/data/novedades.ts.
     Cuando sale una entrega nueva, se suma allá y acá arriba (la más nueva primero). -->

# Novedades

Lo nuevo en GDI, mes por mes. Cada entrega tiene su nota completa en el [blog de Novedades](https://gdilatam.com/novedades) y cada novedad, el link a la guía que explica cómo se usa.

<!-- BORRADOR (02/12/2026): Santiago lo revisa antes de publicar. Falta fecha final. -->
## 2 de diciembre de 2026: Datos del trámite, búsqueda por número y listas que recuerdan filtros

Diciembre 2026: un formulario propio para cada tipo de expediente, documentos citados que se vinculan solos, búsqueda por número, aviso al archivar, listas que recuerdan filtros y sesión que te lleva directo al ingreso.

- **Datos del trámite** (Nueva funcionalidad). Cada tipo de expediente puede tener su propio formulario. Se arma en el BackOffice, en Tipos de expedientes › Campos del formulario, y se completa en el expediente, en la solapa «Atributos e Historial». El historial registra quién cambió qué. [Ver la guía](usuarios/expedientes/atributos.md)
- **Formularios que citan documentos** (Nueva funcionalidad). Al vincular o firmar en un expediente un formulario que cita documentos, esos documentos se vinculan solos al expediente. No se pueden citar documentos reservados ni memos. [Ver la guía](usuarios/expedientes/vincular-documentos.md)
- **Buscar por número** (Mejora). Si escribís solo un número, por ejemplo «127», GDI trae el expediente y los documentos con ese número. Al vincular, el número oficial exacto encuentra el documento. [Ver la guía](usuarios/busqueda/buscador-general.md)
- **Cartel al archivar** (Mejora). Al cerrar un expediente aparece «Tu expediente ha sido enviado al Archivo», con la constancia para descargar. [Ver la guía](usuarios/expedientes/archivo.md)
- **Listas que recuerdan los filtros** (Mejora). En el sistema y en el BackOffice, al volver de una ficha la lista sigue con la búsqueda, los filtros y la página.
- **BackOffice › Usuarios: último acceso con hora** (Administración). El último acceso se ve con fecha y hora. [Ver la guía](administradores/usuarios.md)
- **Sesión vencida** (Mejora). Si la sesión venció, GDI te lleva directo al ingreso. A las 48 horas sin uso hay que volver a entrar.
- **Seguridad y estabilidad** (Mejora). Además, arreglos de seguridad y de estabilidad: las búsquedas y los listados respetan mejor lo que cada persona puede ver.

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

