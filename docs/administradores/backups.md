# Backups (GDI Sync)

Descarga y manten una copia local, siempre actualizada, de todos los datos y documentos de tu municipio.

!!! video "Video tutorial"
    **GDI BackOffice — GDI Sync: soberanía de tus datos**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/kugDwXNUxSk?list=PLbbUEsKhLkuc" title="GDI BackOffice — GDI Sync: soberania de tus datos" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>



---

## Descripción General

**GDI Sync** es una herramienta que le permite a cada municipio tener una copia propia de su información, fuera de GDI Latam. Es el principio de **soberanía de datos**: la información es del municipio, y el municipio puede tenerla en su poder cuando quiera.

| Beneficio | Que significa |
|-----------|---------------|
| **Soberanía de datos** | El municipio manda sobre su información. No depende de nadie para tenerla. |
| **Incremental** | Solo descarga lo que cambió desde la última vez. Rápido y eficiente. |
| **Original garantizado** | Los PDF firmados se descargan tal cual fueron emitidos. |
| **Sin dependencias** | Es un script Python que corre en Windows, Mac y Linux. No instala nada raro. |

La copia queda en una base de datos **SQLite** (`backup.db`) más una carpeta con los **PDF firmados** (`pdfs/`). Se puede abrir con cualquier herramienta de SQLite, Excel o un script de análisis.

---

## Cómo funciona

```
Tu maquina (script Python)  --->  Gateway de tu municipio  --->  Base de datos GDI
   sync.py + API Key                (HTTPS, solo lectura)
        |
        v
   backup.db (SQLite) + pdfs/
```

El script se conecta al Gateway de tu municipio con una **API Key de backup**, descarga lo que cambió desde la última corrida y lo guarda localmente. Es de **solo lectura**: nunca modifica datos en GDI.

---

## Activación (una sola vez)

### Paso 1 — Generar la key del Sync

Para activar Sync necesitás una **key del Sync**, distinta de las claves de API comunes. La genera un **administrador del municipio** en el BackOffice, sin pedírsela a nadie:

1. Entrá al BackOffice, en **Sistema › Sync**, y tocá **«Generar key del Sync»**.
2. Si la PC que va a guardar la copia tiene IP fija, cargala. Es opcional, pero sin IP cualquiera que tenga la key puede bajar todos los datos desde cualquier lugar.
3. Te llega un **código de 6 números** a tu mail. Pegalo en la pantalla. Vale 10 minutos.
4. La pantalla te muestra **una sola vez** el bloque para el `.env`: la **key** (empieza con `sk-gdi-...`) y la **URL del Gateway**. Copialo y guardalo.

![BackOffice › Sync, con el botón «Generar key del Sync»](../usuarios/capturas/novedades-1112-sync-generar-key.png)

Ejemplo: Ana Prueba, administradora de la Municipalidad del Futuro, cambia la PC del archivo. Entra a Sistema › Sync, toca «Generar una nueva», copia el bloque y lo pega en el `.env` de la PC nueva. La PC vieja deja de poder bajar datos en el acto.

!!! info "Una sola key por municipio"
    Generar una nueva apaga la anterior. Se pueden generar hasta 5 por día. Cada vez que alguien genera o apaga la key, les llega un mail a todos los administradores del municipio. En la misma pantalla ves desde qué IP y con qué programa se usó la key en los últimos 30 días: si ves una IP que no conocés, generá una nueva.

### Paso 2 — Obtener el cliente

El cliente GDI Sync es **código abierto** (AGPL-3.0): podés leerlo y auditar exactamente que hace con tus datos en <https://github.com/GDI-AGPLv3/GDI-SyncSystem>.

Hay dos formas de bajarlo, y **no dan lo mismo**:

=== "Con git (recomendado)"

    ```bash
    git clone https://github.com/GDI-AGPLv3/GDI-SyncSystem.git
    cd GDI-SyncSystem
    ```

    Es la única vía en la que el script **te avisa solo** cuando publicamos una versión nueva, y actualizás con un `git pull`.

=== "Sin git"

    Desde la sección **Sync** del BackOffice, o directamente desde el repositorio, descarga el ZIP y descomprimilo en una carpeta de tu máquina.

    Funciona igual, con una diferencia: sin git el script **no puede avisarte de versiones nuevas**. Si vas por esta vía, revisa el repositorio cada tanto o pedinos que te avisemos por mail.

Necesitás tener **Python 3.8 o superior** instalado. No requiere instalar ninguna librería adicional.

!!! tip "Con un agente de IA"
    Si en la PC del municipio usás un agente de IA que trabaja en la terminal, el BackOffice te da el texto listo para pegarle. En **Sistema › Sync**, en la tarjeta **«Instalar en la PC»**, abajo de los pasos, está el bloque **«Con un agente de IA»** con el botón **Copiar**. Se ve con el Sync activo y sin activar.

    El texto le pide al agente que revise que haya Python 3.8 o más nuevo, que baje el cliente en la carpeta que le digas, que arme el `.env` con la URL del Gateway del municipio, que corra el Sync y lo programe una vez por día dentro del horario permitido, y que al final te informe qué copió y dónde.

    **El texto no trae la key.** El agente te pide que la pegues vos en el `.env` y solo revisa que esté cargada, sin mostrarla. No le pases la key por el chat.

    Ejemplo: Ana Prueba, administradora de la Municipalidad del Futuro, toca **Copiar**, pega el texto en el agente de la PC del archivo y, cuando el agente se lo pide, pega la key en el `.env`. El agente corre la primera copia y la deja programada para todos los días.

### Paso 3 — Configurar las credenciales

Dentro de la carpeta, copia el archivo `config.example.env` a un nuevo archivo llamado **`.env`** y pegá el bloque que te mostró el BackOffice al generar la key:

```bash
GDI_API_KEY=sk-gdi-xxxxxxxxxxxxxxxxxxxx
GDI_GATEWAY_URL=https://tu-municipio-gateway.gdilatam.com
```

Opcionalmente podés cambiar donde se guarda la copia:

```bash
# GDI_DB_PATH=backup.db   # archivo SQLite (default: backup.db)
# GDI_PDF_DIR=pdfs        # carpeta de PDF (default: pdfs)
```

!!! warning "Cuida tu API Key"
    La key del Sync da acceso de lectura a toda la información de tu municipio. Tratala como una contraseña: no la compartas ni la subas a repositorios públicos. Si se perdió o la viste donde no debía estar, generá una nueva en Sistema › Sync: la anterior deja de andar en el acto.

---

### Ver quién usó la key

Con el Sync activo, la pantalla **Sistema › Sync** muestra el **Estado**, el **Último acceso del Sync** y desde qué IP fue.

Más abajo, **Últimos accesos con la key** lista cada vez que una PC bajó datos en los últimos 30 días: **Día**, **Horario**, IP, **Programa**, cuántos **Pedidos** hizo y **Qué bajó**.

- Si la copia se hace todos los días, vas a ver una fila por día. Si falta un día, la PC no corrió el programa.
- Si ves una IP que no conocés, generá una key nueva: la anterior deja de andar en el acto.
- Para que la key ande solo desde la PC del municipio, cargá su IP en **IP permitida** (botón **Cargar IP**). Podés poner varias, separadas por coma. Para confirmar, te llega un código de 6 números al mail.
- **Apagar el Sync** corta la key. Para volver a usarlo, generás una nueva.

## Uso cotidiano

**Una vez configurado, cada vez que quieras actualizar tu copia, abrí una terminal en la carpeta del cliente y ejecuta el script.** Eso es todo.

=== "Sync incremental (lo normal)"

    ```bash
    python sync.py
    ```

    Descarga **solo lo que cambió** desde la última vez: los datos y los **PDF de los documentos firmados**. Es lo que vas a usar el 99% de las veces. Rápido, aunque tengas miles de documentos.

=== "Descarga completa"

    ```bash
    python sync.py --full
    ```

    Vuelve a descargar **todo desde cero**, ignorando lo que ya tenías: datos y PDF. Útil si querés regenerar la copia. Los PDF que ya tenés en la carpeta no se vuelven a bajar.

=== "Solo datos, sin PDF"

    ```bash
    python sync.py --sin-pdfs
    ```

    Copia los datos y **no** baja los PDF. Útil si en ese momento no tenés espacio en disco o querés una corrida rápida.

!!! info "Los PDF se bajan siempre desde la versión 3.4.0"
    Hasta la versión 3.3.1 los PDF solo se bajaban con la opción `--pdfs`: sin ella, la copia tenia todos los datos pero ningún documento. Desde la 3.4.0 se bajan en cada corrida. La opción `--pdfs` se sigue aceptando, así que no hace falta cambiar scripts ni tareas programadas.

    La **primera corrida después de actualizar** baja todos los PDF firmados de la historia del municipio y tarda bastante más que de costumbre. Las siguientes solo bajan los nuevos.

### Qué vas a ver

```
GDI Sync System
  Gateway : https://tu-municipio-gateway.gdilatam.com
  DB      : backup.db
  Modo    : INCREMENTAL

  Tenant  : 101_municipio
  Tablas  : 33

  OK   cases                                      +12 nuevas
  OK   official_documents                         +47 nuevas
  OK   users                                      sin cambios
  ...

  Total: 59 filas nuevas/actualizadas.

  Sincronizando PDFs en 'pdfs'...
  OK   documentos (PDFs)                          +8 descargados
```

La **primera corrida** descarga todo (puede tardar varios minutos según el volumen). Las **siguientes** son casi instantáneas porque solo traen lo nuevo.

---

## Qué obtenés

| Resultado | Descripción |
|-----------|-------------|
| **`backup.db`** | Base de datos SQLite con todas las tablas de tu municipio (usuarios, expedientes, documentos, notas, legajos, etc). |
| **`pdfs/`** | Carpeta con los PDF de los documentos firmados (salvo que uses `--sin-pdfs`). El nombre de cada archivo es su número oficial. |

!!! tip "Si un PDF no se pudo bajar"
    La copia no se corta: el PDF queda anotado en la tabla `_pdfs_pendientes` de `backup.db` y se reintenta en las corridas siguientes. Si falla 5 veces seguidas queda como `no_disponible` y se deja de reintentar (`python sync.py --full` los vuelve a intentar). Para ver cuáles faltan, abrí `backup.db` y consulta:

    ```sql
    SELECT * FROM _pdfs_pendientes;
    ```

Para abrir `backup.db` podés usar herramientas gratuitas:

- [DB Browser for SQLite](https://sqlitebrowser.org/) — Windows, Mac y Linux
- [DBeaver](https://dbeaver.io/) — multiplataforma
- También desde Excel, Python, o cualquier herramienta de análisis de datos

---

## Qué se sincroniza

La copia incluye **36 tablas** con toda la información operativa del municipio:

| Grupo | Contenido |
|-------|-----------|
| **Estructura** | Reparticiones, sectores, rangos, sellos |
| **Usuarios** | Usuarios, roles, sellos asignados, permisos de sector, estados |
| **Documentos** | Documentos oficiales, firmantes, rechazos |
| **Tipos** | Tipos de documento y sus habilitaciones por sector y rango |
| **Expedientes** | Expedientes, movimientos, templates, documentos vinculados, responsables, favoritos |
| **Notas y Memos** | Destinatarios, aperturas, memos |
| **Legajos (RLM)** | Familias de registro, permisos, registros, historial, relaciones y vínculos |
| **Ciudadanos (TAD)** | Ciudadanos que iniciaron trámites a distancia |
| **Actividad por usuario** | Vistas de expedientes y avisos descartados |

!!! note "Datos sensibles protegidos"
    De la tabla de usuarios solo se exporta información segura (nombre, email, sector). **Nunca** se descargan contrasenas, tokens ni credenciales de acceso.

---

## Automatizar (opcional)

Podés programar el sync para que corra solo, por ejemplo una vez por día o por hora.

=== "Windows (Programador de tareas)"

    1. Abrí el **Programador de tareas**
    2. **Crear tarea básica**
    3. Acción: iniciar un programa → `python`
    4. Argumentos: `C:\ruta\gdi-sync\sync.py`
    5. Disparador: diario o cada X horas

=== "Linux / Mac (cron)"

    Para correr cada hora:

    ```bash
    0 * * * * cd /ruta/gdi-sync && python sync.py >> sync.log 2>&1
    ```

---

## Preguntas frecuentes

??? question "Si corro el sync dos veces seguidas, se duplican los datos?"
    No. El sync actualiza los registros existentes y agrega solo los nuevos. Podés correrlo cuantas veces quieras.

??? question "Cada cuánto debería correrlo?"
    Depende de cuan actualizada quieras tu copia. Para la mayoría de los municipios, una vez por día es suficiente. Si necesitás algo más fresco, podés automatizarlo cada hora.

??? question "Qué pasa si pierdo la conexión a mitad de la descarga?"
    No pasa nada: la próxima vez que corras el script retoma desde donde quedo. El sync es incremental y seguro de reintentar.

??? question "Puedo mover la copia a otra carpeta o disco?"
    Sí. El archivo `backup.db` y la carpeta `pdfs/` son autocontenidos. Podés copiarlos, moverlos o respaldarlos donde quieras.

??? question "La key del Sync se vence?"
    No se vence sola. Deja de andar si alguien genera una nueva o apaga el Sync en Sistema › Sync (los administradores reciben un mail cada vez). Si deja de funcionar, entrá a esa pantalla, mirá el estado y, si hace falta, generá una nueva y pegala en el `.env`.
