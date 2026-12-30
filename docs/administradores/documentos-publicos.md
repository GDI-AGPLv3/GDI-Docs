# Documentos y Legajos Públicos

La **visibilidad pública** es la tercera pata del modelo de visibilidad del sistema. Junto con **Interno** y **Reservado**, permite abrir información a la ciudadanía **sin necesidad de login**: cualquier persona en internet puede consultar los documentos oficiales y los legajos que el municipio decida publicar.

!!! abstract "La idea en una frase"
    La publicidad se define **por TIPO** (no ítem por ítem), igual que la reserva. Un administrador marca un **Tipo de Documento** como *Público* o una **Familia de Registro** como *Pública*; a partir de ahí, todos los ítems de ese tipo quedan expuestos por una API pública de solo lectura, con reglas fijas y sin dar permisos a mano.

!!! tip "Caso de uso completo: el Digesto Normativo"
    La aplicación más común de este modelo es publicar la normativa del municipio. La guía paso a paso está en [Digesto Normativo Público](digesto-normativo.md).

---

## Las tres visibilidades

Cada Tipo de Documento tiene una **visibilidad**, con una de tres opciones:

| Visibilidad | Quien lo ve | Donde se configura |
|-------------|-------------|--------------------|
| **Interno** | Visibilidad estándar del municipio (conducta actual por defecto) | Tipos de Documento / Tipos de Expediente |
| **Reservado** | Solo firmantes, creador y responsables directos (ver [Reservados](reservados.md)) | Tipos de Documento / Tipos de Expediente |
| **Público** | **Cualquiera en internet, sin login** | Solo Tipos de Documento |

!!! warning "Los expedientes NUNCA son públicos"
    La opción *Público* **solo existe para Tipos de Documento**. Los **Tipos de Expediente** admiten únicamente *Interno* o *Reservado*. El BackOffice rechaza con error cualquier intento de crear o editar un tipo de expediente como público.

Los **legajos** (RLM) tienen su propio mecanismo de publicación, a nivel de **Familia de Registro** (ver [Familias públicas](#familias-de-registro-publicas) más abajo).

---

## Publicar un Tipo de Documento

Al **crear un tipo de documento propio** (botón *Nuevo tipo propio* en [Tipos de Documentos](tipos-de-documentos.md)), el modal incluye un selector obligatorio de **Visibilidad** con las tres opciones:

| Opción | Descripción que muestra el selector |
|--------|-------------------------------------|
| **Interno** | *Visibilidad estándar del municipio (conducta actual).* |
| **Reservado** | *Confidencial e irreversible. Solo firmantes/responsables directos podrán verlo.* |
| **Público** | *Sin login, accesible por cualquiera en internet. Irreversible.* |

Al elegir **Público** y presionar *Crear tipo*, el sistema pide una **confirmación explícita** antes de dar de alta el tipo:

!!! quote "Diálogo de confirmación — Crear tipo como Público"
    Este tipo de documento va a nacer como PUBLICO.

    Esto es IRREVERSIBLE: no se va a poder volver a "Interno" después de creado. Los PDFs firmados de este tipo van a quedar accesibles por cualquier persona en internet, SIN necesidad de login. Una vez publicado un PDF, aunque se borre después puede seguir cacheado o indexado por buscadores. Asegurate de que este tipo de documento nunca vaya a contener datos sensibles (DNI, CBU, domicilios, etc.).

    **Botones:** *Cancelar* / *Si, crear como Público*

### Qué se publica exactamente

Cuando un documento de un tipo público se **firma**, su **PDF oficial** se copia automáticamente a un espacio público y queda accesible por un enlace estable. Solo se publican **documentos oficiales firmados**: un borrador nunca sale a internet.

!!! danger "Irreversibilidad y prudencia"
    - La visibilidad de un tipo de documento se define **una sola vez, al crearlo**, y es **irreversible**: un tipo público no se puede volver a interno.
    - En el detalle del tipo la visibilidad aparece como una etiqueta de **solo lectura** (*"La visibilidad se define al crear el tipo y no se puede cambiar."*).
    - Una vez que un PDF se publicó, aunque después se despublique o borre, **puede seguir cacheado o indexado** por buscadores. Nunca marques como publico un tipo que pueda contener datos personales o sensibles.

!!! info "Solo tipos sin usar"
    El único cambio de visibilidad que el sistema acepta después del alta es de Interno a Público (o de Interno a Reservado), y **solo si el tipo no tiene ningún documento creado todavía**. En la práctica esto se resuelve eligiendo la visibilidad en el momento del alta.

---

## Familias de Registro públicas

Los legajos se publican a nivel de **Familia de Registro**. En el detalle de una familia ([Familias de Registro](familias-registro.md)) hay una tarjeta **"Publicación Pública"**.

!!! quote "Publicación Pública"
    *Expone los legajos de esta familia sin login, en internet. Reversible en cualquier momento.*

A diferencia de los tipos de documento, **publicar una familia es reversible**: se puede prender y apagar cuando se quiera. Al apagarlo, la API pública deja de servir esos legajos de inmediato.

### Configuración de una familia pública

Al activar el toggle **"Familia pública"** el sistema pide confirmación:

!!! quote "Diálogo — Publicar familia de legajos"
    Los legajos de esta familia van a ser visibles públicamente en internet, sin necesidad de login, mostrando solo los campos y estados que marques a continuación.

    Podés desactivarlo en cualquier momento (es reversible): al apagarlo, la API pública deja de servir estos legajos.

    **Botones:** *Cancelar* / *Sí, activar*

Con la familia pública, se configura **exactamente qué se expone**:

| Opción | Que controla |
|--------|--------------|
| **Campos públicos** | Subconjunto de los campos del esquema de datos de la familia que se muestran. Solo se publican los campos tildados; el resto nunca sale |
| **Estados visibles** | Solo los legajos que están en alguno de estos estados salen por la API pública |
| **Mostrar documentos vinculados** | Expone los documentos públicos vinculados al legajo |
| **Mostrar expedientes vinculados** | Expone **solo número y carátula** de los expedientes vinculados, sin acceso al contenido |
| **Mostrar legajos relacionados** | Expone los legajos relacionados que también pertenezcan a familias públicas |

!!! tip "Los estados filtran en vivo"
    Solo los legajos en los **estados marcados** salen por la API publica. Un legajo que cambia a un estado **no** marcado **desaparece de lo público automáticamente**, sin ninguna acción manual. Es la forma natural de despublicar un legajo puntual: cambiarlo de estado.

!!! warning "Validaciones"
    - Los **campos públicos** deben ser un subconjunto de los campos definidos en el esquema de la familia.
    - Los **estados visibles** deben ser un subconjunto de los estados de la familia.
    - Si se borra un campo del esquema que estaba marcado como publico, el sistema lo saca de la configuración pública automáticamente.

---

## El acrónimo queda congelado

Las URLs públicas dependen del **acrónimo del municipio** (viaja en la ruta, ver [API pública](#api-publica)). Por eso, mientras el municipio tenga **algún tipo de documento público** o **alguna familia pública** activa, **no se puede cambiar el acrónimo** del municipio.

!!! danger "Error al cambiar el acrónimo"
    Si se intenta cambiar el acrónimo de un municipio con publicaciones activas, el sistema responde:

    > *No se puede cambiar el acrónimo: el tenant tiene tipos de documento o familias de legajos públicos activos. Las URLs públicas dependen del acrónimo.*

    Para cambiar el acrónimo, primero hay que despublicar (apagar) las familias publicas. Los tipos de documento públicos, al ser irreversibles, hacen que esta decisión sea de fondo: elegir bien el acrónimo antes de publicar.

---

## Publicación de PDFs: viene lista de fábrica

El almacenamiento público donde se sirven los PDFs **viene habilitado de fábrica**: toda instancia nace con su espacio de publicación propio, creado automáticamente en el alta del municipio. El administrador **no tiene que configurar ni pedir nada** — alcanza con marcar un tipo de documento como público para que sus PDFs firmados empiecen a publicarse.

- Cuando se firma un documento de un tipo público, el PDF oficial se copia automáticamente al espacio público y queda con un enlace propio.
- Un documento vinculado que **no** es de tipo público no tiene enlace: es lo esperado, no una falla.

!!! note "Auditoría"
    Todo cambio de visibilidad (crear un tipo público, prender/apagar una familia, cambiar su configuración pública) queda registrado en la auditoría del sistema, en la misma transacción que el cambio.

---

## API pública

Lo que el municipio publica se puede mostrar en su propia web: un portal de transparencia, el digesto normativo o un buscador de ordenanzas. Para eso existe una **API pública de solo lectura**: la web del municipio le pide los datos a GDI y los muestra.

Esto lo arma el equipo técnico del municipio o quien le hace la web. El administrador solo tiene que pasarle tres datos:

1. La **URL base** del ambiente (la entrega GDI en la puesta en marcha).
2. La **API Key del municipio** (la entrega GDI por un canal seguro; nunca por mail junto con la URL).
3. El **acrónimo** del municipio.

[:material-code-braces: Guía para el equipo técnico](../desarrollo/gateway/rest-api/publica.md){ .md-button }

!!! note "Los PDFs se abren sin clave"
    El PDF firmado de un documento público tiene un enlace propio, que cualquier persona puede abrir. La API Key hace falta solo para buscar y listar.

---

## Seguridad del bloque público

El bloque público se diseñó con la seguridad como prioridad. Sin entrar en detalles de implementación, estas son las garantías que ofrece:

| Garantía | Que significa |
|----------|---------------|
| **Acceso autenticado y aislado** | Cada pedido se valida contra una clave de municipio y queda acotado a ese municipio: no hay forma de acceder a la información de otro |
| **Solo lectura y protegida contra abuso** | La API no permite modificar nada y limita la cantidad de consultas por origen; los excesos se rechazan automáticamente |
| **Solo se expone lo que marcás** | Únicamente salen los campos que el administrador tilda explícitamente en la configuración publica; el resto nunca se publica |
| **Nunca expone reservados** | Documentos y expedientes reservados jamás aparecen: se filtran en origen, antes de armar la respuesta |
| **No revela la estructura interna** | La respuesta nunca incluye datos internos del sistema ni de la base de datos |

!!! info "Búsqueda inteligente"
    La búsqueda pública combina coincidencia por palabras con una búsqueda que entiende el **significado** de la consulta, para devolver resultados relevantes aunque no coincidan exactamente los términos. Si el servicio inteligente no está disponible en un momento dado, la búsqueda sigue funcionando de forma transparente por coincidencia de texto.

