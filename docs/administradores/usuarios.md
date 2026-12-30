# Gestión de Usuarios

Administra los usuarios del sistema: crear, editar, asignar sectores, roles, sellos y permisos.

![Gestion de Usuarios](capturas/gestion-usuarios.png)

!!! video "Video tutorial"
    **GDI BackOffice — Usuarios: crear y gestionar el equipo**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/pd5OhkuvX1g?list=PLbbUEsKhLkuc" title="GDI BackOffice — Usuarios: crear y gestionar el equipo" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>



---

## Listado de Usuarios

La tabla muestra todos los usuarios de la organización.

| Columna | Descripción |
|---------|-------------|
| **Usuario** | Avatar con inicial (o foto de perfil), nombre completo y email. Si el usuario es titular de una repartición, se muestra la etiqueta **Titular** |
| **Repartición / Sector** | Repartición y acrónimo del sector principal al que pertenece |
| **Rol** | Rol principal asignado (ej: `Funcionario`, `Administrador`) |
| **Estado** | `Activo`, `Pendiente` (cuenta creada pero no activada) o `Inactivo` |
| **Último acceso** | Fecha del último login (*nunca* si no ha ingresado) |

### Filtros y acciones del listado

| Acción | Descripción |
|--------|-------------|
| **Buscar** | Filtrar por nombre o email |
| **Filtro por repartición** | Mostrar solo usuarios de una repartición específica |
| **Filtro por estado** | Mostrar solo Activos, Inactivos o Pendientes |
| **Creación masiva** | Crear múltiples usuarios a la vez (icono de lista) |
| **Nuevo usuario** | Crear un usuario individual (botón primario) |

### Detalle del usuario (drawer)

Al hacer clic en cualquier fila de la tabla se abre un **drawer lateral** (panel deslizable sobre la derecha del contenedor) con el detalle completo del usuario. El drawer no empuja el contenido: se superpone sobre la tabla.

---

## Crear Usuario

Al presionar **Nuevo usuario** se abre un **modal** con el formulario de creación.

### Campos del formulario

| Campo | Descripción |
|-------|-------------|
| **Email** | Correo electrónico del usuario (ej: `usuario@municipio.gob.ar`). Sin tildes ni eñes (ver abajo) |
| **Nombre completo** | Nombre y apellido. Es el nombre con el que la persona firma |
| **Sello** | Sello de firma a asignar (obligatorio) |
| **Método de acceso** | Como va a iniciar sesión el usuario (ver abajo) |
| **Sector** | Sector principal al que se asigna |

!!! warning "El email va sin tildes ni eñes"
    Una casilla con tilde o eñe no recibe correo: la invitación no llegaría nunca. Por eso el BackOffice avisa antes de guardar: *«El email no puede llevar tildes, eñes ni otros caracteres especiales (revisá: ñ)»*, y nombra la letra a revisar.

    El aviso sale en el alta, al cambiar el email de un usuario y en la carga por planilla. En la planilla se separa solo la línea con el problema; las demás se cargan.

    GDI no corrige el email solo: `peña@…` sin la eñe puede ser la casilla de otra persona. Pedile a la persona su dirección exacta.

El modal es ancho. **Repartición · Sector principal** ocupa una fila entera, así se lee completo. El **DNI** va al lado del **Sello de firma**.

El formulario también trae las casillas **Importar desde PC directo** y **MCP, Conexión Agente Personal**. Arrancan apagadas. Qué hace cada una: [Impresora GDI y MCP](#impresora-gdi-y-mcp).

### Método de acceso

Al crear un usuario se elige cómo va a iniciar sesión:

| Método | Descripción |
|--------|-------------|
| **Login Social (Google / Microsoft)** | El usuario ingresa con su cuenta de Google o Microsoft. Ideal para emails institucionales con Google Workspace o Microsoft 365. Es la opción por defecto |
| **Email y Contraseña** | El usuario recibe un email con un link de activación para crear su contraseña. El link vence en 5 días. Usar para emails que no son Google ni Microsoft |

!!! tip "Cuándo usar cada método"
    - **Login Social**: Para la mayoría de los casos. Si el email es de Google (`@gmail.com`, dominios con Google Workspace) o Microsoft (`@outlook.com`, dominios con Microsoft 365), elegir esta opción.
    - **Email y Contraseña**: Para dominios que no usan Google ni Microsoft como proveedor de email (ej: servidores de correo propios del municipio).

### Flujo según método de acceso

Dependiendo del método elegido, el sistema dispara un flujo diferente:

**Login Social (Google / Microsoft)**

1. El admin crea el usuario y selecciona **Login Social**
2. El usuario recibe un **email de bienvenida** con un link directo a la aplicación
3. El usuario hace clic en el link e inicia sesión con su cuenta de Google o Microsoft
4. El sistema lo reconoce automáticamente y le da acceso

**Email y Contraseña**

1. El admin crea el usuario y selecciona **Email y Contraseña**
2. El usuario recibe un **email de activación** con un link para crear su contraseña
3. El usuario hace clic en el link, establece su contraseña y queda activado
4. A partir de ahí, inicia sesión con su email y la contraseña que creó

!!! warning "El link de activación vence en 5 días"
    Si el usuario no completa la activación dentro de los 5 días, el link expira. En ese caso, el admin puede reenviar la invitación desde el detalle del usuario (ver sección [Activación pendiente y reinvitación](#activacion-pendiente-y-reinvitacion)).

#### Cuando GDI no manda el email de activación

A veces el usuario se crea pero GDI no le manda el email. En ese caso el modal no se cierra: muestra **Usuario creado**, un cartel amarillo con el motivo y el enlace de activación con el botón **Copiar enlace**. Copialo y entregaselo al usuario por otro medio. El enlace sirve una sola vez y vence a los 5 días: tratalo como una contraseña.

| Motivo | Que dice el cartel |
|--------|--------------------|
| La instalación no tiene servidor de correo (lo común en un servidor propio sin correo) | *"No hay servidor de correo configurado, así que la invitación no se envió. Entregale el enlace de activación al usuario por otro medio."* |
| El email es de **prueba** | Empieza con *"Cuenta de prueba: GDI no le manda mails"* |

GDI nunca manda emails a las cuentas de prueba: las casillas que empiezan con `k6-` y los dominios reservados para pruebas, que no tienen casillas reales. Son los terminados en `.example`, `.test`, `.invalid` o `.localhost` (ej: `ana.perez@municipio.test`).

---

## Creación Masiva (CSV)

El botón **Creación masiva** abre una ventana para crear muchos usuarios juntos. No se sube un archivo: pegás el texto, una línea por usuario, tocás **Analizar** para revisar la lista y después **Crear N Usuarios**.

### Formato de cada línea

Los datos van separados por comas, en este orden. **No lleva fila de títulos**: la primera línea ya es un usuario.

| Orden | Dato | Obligatorio | Descripción |
|:-----:|------|:-----------:|-------------|
| 1 | Email | Sí | Correo electrónico del usuario |
| 2 | Nombre completo | Sí | Nombre y apellido |
| 3 | Sello | Sí | Nombre del sello, tal como figura en **Roles y Sellos** |
| 4 | Sector principal | Sí | Sigla de la repartición, `#` y sigla del sector. Ejemplo: `HAC#MESA` |
| 5 | Ver todos los documentos | No | `1` para habilitar, `0` para no |
| 6 | Ver todos los expedientes | No | `1` para habilitar, `0` para no |
| 7 | Archivo | No | Permiso **Archivo**: `1` para habilitar, `0` para no. Si lo usás, también tenés que completar los datos 5 y 6 |
| 8 | Sectores adicionales | No | Con el mismo formato que el sector principal. Si son varios, se separan entre sí con punto y coma |
| Al final | Método de acceso | No | `; social` o `; database`, después de un punto y coma. Si no lo ponés, queda `social` |

La ventana muestra abajo los sellos y los sectores disponibles, para copiarlos sin errores.

!!! example "Ejemplo"
    ```text
    juan.perez@municipio.gob.ar, Juan Pérez, Director, HAC#MESA
    maria.lopez@municipio.gob.ar, María López, Secretario, HAC#PRIV, 1, 0
    ana.gomez@municipio.gob.ar, Ana Gómez, Director, LEGAL#PRIV, 1, 1, 1
    carlos.ruiz@municipio.gob.ar, Carlos Ruiz, Director, OOPU#MESA, 0, 0, HAC#MESA; LEGAL#MESA
    laura.diaz@correo-propio.gob.ar, Laura Díaz, Director, OOPU#PRIV, 0, 0, ; database
    ```

    - Juan queda solo con su sector principal.
    - María, además, ve todos los documentos.
    - Ana tiene los 3 permisos, incluido Archivo.
    - Carlos trabaja también en 2 sectores adicionales.
    - Laura entra con email y contraseña (`database`).

!!! tip "Armar la lista con una IA"
    El botón **Copiar instrucciones** de la ventana copia un texto con el formato, tus sellos y tus sectores. Pegáselo a un asistente de IA junto con tu lista de personas y te devuelve las líneas listas para pegar.

### Qué pasa según el método de acceso

| Valor | Qué pasa al crear |
|-------|-------------------|
| `social` (o sin indicar) | El usuario recibe un email de bienvenida con el enlace a la app. Inicia sesión con Google o Microsoft |
| `database` | El usuario recibe un email de activación con un enlace para crear su contraseña. El enlace vence en 5 días |

!!! tip "Mezclar métodos en una misma lista"
    Podés combinar usuarios con `social` y `database` en la misma lista. El sistema le manda a cada uno el email que le corresponde.

---

## Detalle de Usuario

Al hacer clic en un usuario se muestra su ficha completa:

![Detalle de Usuario](capturas/detalle-usuario.png)

### Información

| Campo | Descripción |
|-------|-------------|
| **Nombre completo** | Nombre y apellido del usuario. Es el nombre que sale en la firma. Se cambia solo acá, en el BackOffice: la persona no lo puede cambiar por su cuenta |
| **Email** | Correo electrónico institucional |
| **Método de acceso** | Como inicia sesión: `Email y Contrasena`, `Google`, `Microsoft` o `Pendiente activacion` si todavía no activo su cuenta |
| **Sector** | Sector principal asignado (ej: *Tesorería # PRIV*) |
| **Número de Identificación Nacional (ID)** | Documento de identidad del usuario (si fue cargado) |

### Responsable de Departamento

Si el usuario es titular de un departamento, se muestra aquí.

| Campo | Descripción |
|-------|-------------|
| **Titular** | Indica que el usuario es responsable del departamento |
| **Departamento** | Nombre del departamento (ej: *Tesorería*) |

### Sectores Adicionales

Lista de sectores adicionales a los que el usuario tiene acceso, además de su sector principal.

- **Ver siempre está incluido.** Si sumás a una persona a un sector adicional, puede ver lo de ese sector. No se puede sumar a alguien sin «ver».
- **Editar** es el único interruptor de cada sector adicional. Apagado, la persona solo ve. Prendido, además puede trabajar con lo de ese sector (por ejemplo, crear, editar y verificar legajos).

!!! tip "Buscar un sector por su sigla"
    En los buscadores de sector (agregar sector adicional, sector principal, alta de usuario, familias de legajos, sectores habilitados de un tipo de documento y radicación de un tipo de expediente) podés escribir la sigla completa `DPTO#SECTOR`, por ejemplo `SOP#MESA`. También encuentra por el nombre de la repartición o por una sola de las siglas, sin importar mayúsculas ni tildes («secretaria» encuentra «Secretaría»).

### Firma / Sello

| Campo | Descripción |
|-------|-------------|
| **Sello actual** | Nombre y descripción del sello de firma asignado (ej: *Director - Sello de Director*) |

### Permisos para ver

| Permiso | Descripción |
|---------|-------------|
| **Ver todos los documentos** | Puede **abrir** cualquier documento del municipio, aunque no sea de su sector. No incluye los reservados |
| **Ver todos los expedientes** | Puede **abrir** cualquier expediente del municipio, aunque no sea de su sector. No incluye los reservados ni los cerrados. En la lista de expedientes, los de otros sectores aparecen cuando se busca por número |
| **Archivo** | Puede entrar al [Archivo](../usuarios/expedientes/archivo.md): ve **todos** los expedientes cerrados del municipio, de cualquier secretaría, los lee y los puede reabrir |

!!! info "Antes se llamaban «Búsqueda global»"
    Son los mismos permisos de siempre, con otro nombre. El nombre nuevo dice lo que hacen: no solo dejan encontrar, también dejan abrir.

Sin el permiso **Archivo**, un expediente cerrado lo puede leer solo el sector que lo administraba cuando se cerró, que lo encuentra con el buscador. Ese sector también lo puede reabrir. Quienes trabajaron en él desde otro sector no lo ven. Dáselo a quien tenga que consultar los cerrados de todo el municipio o reabrir los de cualquier sector (por ejemplo, la persona a cargo del archivo de Mesa de Entradas). Si se lo sacás, deja de ver los cerrados de los demás sectores desde ese mismo momento.

!!! warning "Reservados cerrados"
    Un expediente [reservado](reservados.md) cerrado lo ve solo quien tiene el permiso **Archivo** y además es **titular de la repartición que lo cerró**. Un titular sin este permiso no encuentra los reservados que cerró su repartición. Y alguien con el permiso que no es el titular, tampoco.

### Impresora GDI y MCP

Debajo de los permisos para ver hay 2 casillas más. Las ves en la ficha del usuario y en **Crear Nuevo Usuario**.

| Casilla | Ayuda en pantalla | Qué permite |
|---------|-------------------|-------------|
| **Importar desde PC directo** | *«Puede mandar PDF a GDI desde cualquier programa con la impresora "GDI". Hay que instalarla en su PC»* | Usar la [Impresora GDI](../usuarios/documentos/importar-desde-pc.md): imprimir desde cualquier programa y que se abra GDI con el PDF |
| **MCP, Conexión Agente Personal** | *«Puede usar GDI desde Claude, ChatGPT u otro asistente de IA»* | Conectar su asistente de IA a GDI. La IA trabaja con los mismos permisos que la persona. Ver [Conectar una IA (MCP)](../desarrollo/gateway/mcp-server.md) |

**Las 2 arrancan apagadas para todos los usuarios.** Las prendés vos, usuario por usuario. Una no depende de la otra: podés prender solo una.

!!! example "Ejemplo"
    En la **Municipalidad del Futuro**, Ana López, de Contaduría, imprime órdenes de pago desde el sistema contable. Le prendés **Importar desde PC directo**. Juan Pérez no la tiene: si imprime en la impresora de GDI, la pantalla le dice *«Tu usuario no tiene habilitada la Impresora GDI. Pedíselo al administrador del municipio.»* y no se sube nada.

Qué ve la persona sin la casilla:

| Sin la casilla | Qué pasa |
|----------------|----------|
| **Importar desde PC directo** | La pantalla de la Impresora dice *«Tu usuario no tiene habilitada la Impresora GDI. Pedíselo al administrador del municipio.»* |
| **MCP, Conexión Agente Personal** | Su asistente de IA recibe *«Tu usuario no tiene habilitado el MCP. Pedíselo al administrador del municipio.»* |

Si le prendés o le apagás una casilla, el cambio vale desde su próximo pedido. No hace falta que cierre la sesión.

!!! info "Importar un PDF a mano sigue abierto para todos"
    La casilla **Importar desde PC directo** cierra solo la Impresora. Cualquier usuario puede seguir guardando el PDF y [crear el documento importado a mano](../usuarios/documentos/documento-importado.md).

Los usuarios que cargás con la [Creación masiva](#creacion-masiva-csv) también quedan con las 2 casillas apagadas.

### Roles

Roles asignados al usuario: `Funcionario`, `Administrador`.

### Estado

Estado actual del usuario: `Activo` o `Inactivo`.

### Activación pendiente y reinvitación

Si el usuario todavía no activo su cuenta o necesita recibir nuevamente el email de acceso, se muestra esta sección con la opción de reenviar la invitación.

- **Email y Contraseña**: Genera un nuevo link de activación y envía email para crear contraseña. El link anterior queda invalidado.
- **Login Social**: Reenvía el email de bienvenida con el link directo a la aplicación.

| Acción | Descripción |
|--------|-------------|
| **Reenviar invitación** | Genera un nuevo link de activación y envía un email al usuario para que cree su contraseña. El link anterior queda invalidado |

!!! info "Cuándo usar reinvitar"
    Usa esta opción cuando:

    - El link de activación original ya venció (pasaron más de 5 días)
    - El usuario perdio o no encontro el email original
    - Necesitás reenviar la invitación por cualquier motivo

    El nuevo link también tiene una validez de **5 días**. Podés reenviar la invitación todas las veces que sea necesario.

### Zona de Peligro

| Acción | Descripción |
|--------|-------------|
| **Desactivar usuario** | Desactiva el acceso del usuario al sistema. El usuario no podrá iniciar sesión |

### Actividad

| Campo | Descripción |
|-------|-------------|
| **Último acceso** | Fecha y hora del último login |
| **Fecha de creación** | Fecha en que se creó el usuario en el sistema |
