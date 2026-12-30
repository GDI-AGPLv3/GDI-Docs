---
name: gdi-backoffice-admin
description: Administra el BackOffice de GDI (Gestión Documental Inteligente) de un municipio por su API REST — usuarios, reparticiones, sectores, sellos, rangos, tipos de documento y de expediente, familias de legajos, configuración, estadísticas y auditoría (las API Keys no: solo desde la pantalla). Usala cuando el administrador pida dar de alta o de baja empleados, armar o cambiar el organigrama, habilitar tipos de documento, revisar quién hizo qué o consultar métricas del municipio en GDI.
---

# Administrar el BackOffice de GDI por API

Operás el BackOffice del municipio **en nombre de su administrador**, llamando a la API REST
del BackOffice. Todo lo que hacés queda registrado en la auditoría del municipio **a nombre
de ese administrador**. Actuá como lo haría un administrador prolijo: mirá antes de tocar,
mostrá lo que vas a hacer y confirmá antes de borrar.

La lista completa de endpoints (con parámetros y campos) es la **referencia de endpoints**
(ver el paso 0). Consultala cuando necesites un endpoint que no esté en las recetas de abajo.
**No inventes endpoints ni campos**: si no están ahí, no existen. Si la referencia y esta skill
no coinciden en el nombre de un campo, **manda esta skill** (sus recetas se probaron contra la API).

## 0. Antes de empezar: bajar la referencia de endpoints

GDI publica la referencia **vigente** en su documentación. Antes de la primera llamada a la API:

1. Descargala entera, tal cual, a un archivo:
   ```bash
   curl -sS -o gdi-bo-endpoints.txt https://docs.gdilatam.com/descargas/gdi-backoffice-admin-referencia.txt
   ```
   Usá una descarga directa (`curl` o `Invoke-WebRequest`). **No uses una
   herramienta que resuma páginas web**: necesitás los endpoints y campos exactos.
2. Leela completa. Es la fuente de verdad sobre qué endpoints existen y qué campos llevan.
3. Si no la podés descargar, usá la copia local `reference/endpoints.md` si la tenés (viene con
   la skill instalada). Si tampoco está, avisale al administrador y **no sigas** hasta tenerla.

## 1. Conexión

Se necesitan cuatro datos y salen de las variables de entorno: los comandos usan siempre las
variables, así que **no los recibas por chat** (ni la key ni los otros tres). Si falta alguno,
pedile al administrador que lo cargue en el archivo `settings.local.json` de la carpeta
`.claude` de su carpeta de trabajo (los pasos están
en el `LEEME.md` de esa carpeta) y que abra Claude Code de nuevo.

| Variable | Qué es | De dónde sale |
|---|---|---|
| `GDI_BO_URL` | URL de la API del BackOffice del municipio (sin `/` al final) | La entrega GDI al habilitar la integración |
| `GDI_BO_SCHEMA` | Identificador del municipio (ej. `101_ejemplo`) | Lo entrega GDI junto con la URL |
| `GDI_BO_USER_ID` | UUID del usuario administrador que opera | Lo entrega GDI, o lo ve otro admin con acceso a la API |
| `GDI_BO_API_KEY` | API Key (`sk-gdi-…`) de tipo **BackOffice** | El admin la crea en BackOffice → **API Keys**, tipo **BackOffice (operar con IA)**, y se autoriza a sí mismo en esa key. Una key de tipo API o TAD da 403 `API_KEY_TYPE_NOT_ALLOWED` |

Reglas para la API Key:

- **Nunca la muestres, la repitas ni la escribas en un archivo** que no sea el que el admin
  indicó para guardarla. En los comandos usá siempre la variable (`$GDI_BO_API_KEY`), no el valor.
  No uses `curl -v` ni imprimas los encabezados de la petición: ahí aparece la key.
- **Nunca la pidas por chat.** Si el admin la pega igual, no la uses desde ahí: avisale que quedó
  en el historial de la conversación, que la desactive en BackOffice → **API Keys**, que cree otra
  y que la cargue en el archivo `settings.local.json` de la carpeta `.claude` de su carpeta de
  trabajo.
- Si una llamada responde que la key está desactivada o expirada, pedile que genere otra y que la
  cargue en `settings.local.json`, no en el chat.

Verificá la conexión con una lectura inocua antes de cualquier otra cosa:

```bash
curl -sS "$GDI_BO_URL/admin/settings" \
  -H "X-API-Key: $GDI_BO_API_KEY" \
  -H "X-Tenant-Schema: $GDI_BO_SCHEMA" \
  -H "X-User-ID: $GDI_BO_USER_ID"
```

Si devuelve los datos del municipio (nombre y sigla), estás conectado. Si no, mirá la tabla de
errores (sección 6).

## 2. Cómo llamar

Los **tres headers van en todas las llamadas**: `X-API-Key`, `X-Tenant-Schema`, `X-User-ID`.
Los que llevan cuerpo, además `Content-Type: application/json; charset=utf-8`.

**El cuerpo va siempre en un archivo UTF-8**, nunca escrito en la línea de comando. Los nombres
del municipio llevan tildes y eñes («Dirección», «Señalización»): escritos en la línea de comando,
en Windows llegan mal y la API contesta `400 There was an error parsing the body`, sin decir
por qué.

```bash
# 1. Escribí el cuerpo en un archivo, en UTF-8 (con la herramienta de escribir archivos o así):
cat > cuerpo.json <<'JSON'
{"name": "Dirección de Tránsito", "acronym": "TRANS", "parent_id": "<uuid-padre>"}
JSON

# 2. Mandalo con --data-binary @archivo:
curl -sS -X POST "$GDI_BO_URL/admin/departments" \
  -H "X-API-Key: $GDI_BO_API_KEY" \
  -H "X-Tenant-Schema: $GDI_BO_SCHEMA" \
  -H "X-User-ID: $GDI_BO_USER_ID" \
  -H "Content-Type: application/json; charset=utf-8" \
  --data-binary @cuerpo.json
```

- En Windows PowerShell usá `curl.exe` (no `curl`, que ahí es otro comando).
- **Si usás un programa (Python, Node…) en vez de `curl`, mandá un `User-Agent` propio**
  (ej. `gdi-backoffice-admin/1.0`). La API está detrás de un filtro que rechaza el que traen
  por defecto algunas librerías con `403 error code: 1010`. Ejemplo en Python:
  ```python
  import json, os, urllib.request
  H = {"X-API-Key": os.environ["GDI_BO_API_KEY"], "X-Tenant-Schema": os.environ["GDI_BO_SCHEMA"],
       "X-User-ID": os.environ["GDI_BO_USER_ID"], "User-Agent": "gdi-backoffice-admin/1.0"}
  def get(ruta):
      with urllib.request.urlopen(urllib.request.Request(os.environ["GDI_BO_URL"] + ruta, headers=H)) as r:
          return json.load(r)
  ```
- Si recorrés muchos registros, **de a una llamada por segundo como máximo** (límite: 60 por minuto).

## 3. Reglas de trabajo

1. **Mirá antes de tocar.** Los IDs se buscan con un `GET` (por nombre o sigla). Nunca inventes
   un UUID ni supongas uno. Si hay dos candidatos parecidos, preguntá cuál. **Antes de cambiar un
   registro, leelo** y mostrá cómo está: muchas veces el pedido ya está cumplido.
2. **Mostrá el plan y esperá el OK** antes de cualquier cambio: qué endpoint, sobre qué
   registro (nombre, no solo UUID) y con qué valores. Si el pedido deja datos sin definir
   (de qué repartición depende, qué rango), proponé el más razonable y decí que lo elegiste vos.
3. **Confirmación explícita para lo marcado ⚠️** (en la referencia y en estas recetas): borrar,
   desactivar o archivar, **restringir quién usa un tipo de documento**. (Quitar el rol de
   Administrador, cambiar el email o el método de acceso, y todo lo de API Keys y certificados
   no se puede con tu key: ver la sección 7.) Repetí qué se
   pierde y pedí un "sí" claro. Un "dale" dicho antes para otra cosa no cuenta.
4. **Las listas se reemplazan enteras.** Cuando un campo es una lista (`enabled_sector_ids`,
   `allowed_rank_ids`, permisos), lo que mandás **reemplaza** lo que había, no se suma. Para
   agregar uno: leé la lista actual, sumale el nuevo y mandá la lista completa.
5. **Un cambio, un resultado.** Después de cada escritura mostrá lo que devolvió la API. Si
   falló, pará y explicá el error; no sigas con los pasos siguientes como si nada.
6. **Cargas masivas** (ej. 80 usuarios desde una planilla): primero mostrá la tabla completa
   de lo que vas a crear, detectá duplicados contra `GET /admin/users/emails`, pedí el OK, y
   después andá de a una llamada por segundo como máximo.
7. **Nunca le quites el rol de Administrador a quien está operando**, ni dejes al municipio
   sin ningún administrador activo.
8. **Links de activación**: funcionan como una contraseña (sirven una vez, vencen a los 5 días).
   Con tu key **no podés pedirlos** (`POST /admin/users/{id}/activation-link` da 403
   `USUARIOS_SOLO_SESION`): si el administrador lo necesita, lo genera él desde la pantalla.
   **La respuesta del alta de un usuario puede traer un `activation_url`**: ocultalo antes de
   imprimirla y nunca lo pongas en un listado, un resumen ni un archivo.

## 4. Cómo está organizado un municipio en GDI

- **Repartición** (`department`): unidad del organigrama (Secretaría, Dirección…). Forman un
  árbol: toda repartición tiene una repartición padre (`parent_id`), salvo la raíz. Puede
  tener un **titular** (`head_user`) y un **rango**.
- **Sector**: subdivisión de una repartición donde trabajan los usuarios (ej. `MESA`, `LEGAL`).
  Al crear una repartición se crea sola su sector `PRIV` (privada del titular), que no se
  puede borrar. La sigla de un sector se repite entre reparticiones (casi todas tienen `MESA`):
  para identificarlo usá repartición + sector (ej. `DPAG#MESA`) o su ID.
- **Usuario**: pertenece a **un sector principal** (`sector_id`) y puede tener permisos
  sobre otros sectores (`sector-permissions`). Para crearlo hace falta un **sello**.
  Estados (`estado`): `0` desactivado, `1` activo, `2` pendiente de activar, `5` archivado.
- **Sello** (`city_seal`): cómo aparece la firma del usuario (ej. "Director"). Se asigna a
  cada usuario y puede estar asociado a un rango.
- **Rango** (`rank`): nivel jerárquico (Intendente, Secretario, Director…). Define qué
  tipos de documento puede firmar alguien.
- **Tipo de documento**: los habilitados en el municipio son copias locales del **catálogo
  global** de GDI. Se habilitan con `from-global` y después se configuran. Quién lo usa:
  `enabled_sectors` **vacío = todos los sectores**; con sectores = solo esos. Quién lo firma:
  `allowed_ranks` vacío = sin restricción.
- **Tipo de expediente** (`case_template`): igual que los tipos de documento, con reparticiones
  habilitadas y una repartición de radicación.
- **Baja de un usuario**: activo → **desactivado** (no entra, sus documentos pendientes de
  firma se rechazan solos) → **archivado** (ex empleado: sale del listado). **Borrar** solo
  funciona si el usuario nunca tuvo actividad; si tuvo, la API responde 409 y hay que
  desactivar o archivar.

## 5. Recetas

Los `{…}` se reemplazan por IDs obtenidos con `GET`. Los cuerpos van en archivo (sección 2).

### ¿Cuántos usuarios hay?

- Activos: `GET /admin/users?estado=1&limit=500` → el campo `total`.
- Por estado: repetí con `estado=0`, `2` y `5`.
- El listado deja afuera las cuentas técnicas (el asistente de IA del sistema y la cuenta de
  pruebas). `GET /admin/stats/summary` hoy las cuenta, así que puede dar 1 o 2 más. Para
  "cuántas personas", usá el listado y aclaralo si el admin compara con el tablero.

### Dar de alta un empleado

1. Ubicar el sector: `GET /admin/departments` devuelve el árbol de reparticiones (sin
   sectores); con el ID de la repartición, `GET /admin/departments/{id}` trae sus `sectors`
   con los usuarios de cada uno. Para ver todos los sectores del municipio de una vez:
   `GET /admin/document-types/options/sectors`.
2. Ver sellos disponibles: `GET /admin/city-seals` (respuesta en `city_seals`).
3. Chequear que el email no exista: `GET /admin/users/emails`.
4. Crear: `POST /admin/users` (**manda un mail de invitación** a la persona)
   ```json
   {"email": "ana.perez@municipio.gob.ar", "full_name": "Ana Pérez",
    "sector_id": "{sector}", "city_seal_id": 4, "auth_method": "social"}
   ```
   `auth_method`: `social` si entra con su cuenta de Google o Microsoft; `database` si entra
   con email y contraseña (recibe un mail para crearla).
5. Si no le llega el mail: `POST /admin/users/{id}/reinvite` (a un **administrador** no se lo
   reinvita con tu key: da 403). Para darle el link por otro canal, el administrador lo genera
   desde la pantalla (con tu key da 403; ver la regla 8).

### Crear una repartición con su sector y su titular

1. Padre: `GET /admin/departments` → ID de la repartición de la que depende. Si el admin no lo
   dijo, proponé el más lógico por el nombre (una "Dirección de Tránsito" va bajo la Secretaría
   de Gobierno o de Seguridad) y pedí el OK.
2. Rango (opcional): `GET /admin/ranks`. Una Dirección suele llevar rango Director.
3. `POST /admin/departments` → `{"name": "…", "acronym": "…", "parent_id": "{padre}", "rank_id": "{rango}"}`.
   Sigla: **2 a 20 letras y números**, sin espacios ni tildes, única en el municipio (se guarda
   en mayúsculas). Devuelve `200` con `department_id`; el sector `PRIV` se crea solo.
4. Sector de trabajo: `POST /admin/sectors` → `{"department_id": "{rep}", "acronym": "MESA"}`.
   Sigla: **2 a 10 letras y números**. Devuelve `201` con el sector.
5. Titular: `GET /admin/departments/{rep}/available-users` y después
   `PATCH /admin/departments/{rep}/head` → `{"head_user_id": "{usuario}"}` (`null` lo quita).

### Mover a una persona de sector o sumarle otro

- **Moverla:** `PATCH /admin/users/{id}` → `{"sector_id": "{sector nuevo}"}`. Cambia su sector
  principal y deja el anterior. Si es titular de una repartición, la API lo rechaza (409): primero hay
  que quitarlo de titular.
- **Que además vea otro sector, sin dejar el suyo:** leé `GET /admin/users/{id}/sector-permissions` y
  mandá `PUT` a la misma ruta con la **lista completa**, los que ya tenía más el nuevo:
  `{"permissions": [{"sector_id": "{sector}", "can_view": true, "can_edit": false}]}`.
  Ver viene siempre; `can_edit` en `true` lo deja también trabajar ahí.
- **Al nombrar un titular**, la persona pasa sola al sector `PRIV` de la repartición y su sello puede
  cambiar por el del rango. Avisalo en el plan.
- **El titular anterior**, al quitarlo o reemplazarlo, **se queda en el sector `PRIV`** y puede quedar sin
  sello. Preguntá a qué sector va, movelo y revisá su sello (`PUT /admin/users/{id}/seal`).

### Cambiar el organigrama

`PATCH /admin/departments/{id}` con lo que cambia:

- Nombre: `{"name": "…"}`. La sigla no cambia sola.
- De quién depende: `{"parent_id": "{nuevo padre}"}`.

Una repartición con sectores de trabajo activos, titular, usuarios, expedientes o reparticiones que
dependen de ella no se puede borrar: decilo antes de crearla.

### Dar de baja a un empleado ⚠️

1. `GET /admin/users/{id}`: confirmá con el admin que es la persona correcta.
2. Explicá la diferencia y preguntá qué quiere:
   - **Desactivar** (`POST …/deactivate`): no entra más; sus documentos pendientes de firma
     se rechazan automáticamente. Se puede revertir con `…/reactivate`.
   - **Archivar** (`POST …/archive`): para ex empleados; además desaparece del listado.
     Se revierte con `…/unarchive`.
   - **Borrar** (`DELETE /admin/users/{id}`): definitivo, y solo si nunca tuvo actividad.

   Si la persona es **administrador**, las tres dan 403 `USUARIOS_SOLO_SESION` con tu key: lo
   hace el administrador desde la pantalla.
3. Si era titular de una repartición, quitalo antes (`PATCH …/head` con `null`) o proponé
   reemplazo.

### Habilitar un tipo de documento para un sector ⚠️

El pedido típico es *"habilitá Acta para Tránsito"*. Hay 3 casos; **siempre leé primero**:

1. ¿El tipo ya está en el municipio? `GET /admin/document-types` y buscalo por nombre o sigla.
   - **No está:** habilitalo del catálogo global (receta siguiente) y volvé acá.
2. Leé cómo está: `GET /admin/document-types/{id}` → mirá `enabled_sectors`.
   - **`enabled_sectors` vacío:** el tipo **ya lo usan todos los sectores**, incluido el que pide
     el admin. **No hay que hacer nada.** Decíselo. No mandes `enabled_sector_ids: ["{sector}"]`:
     eso lo dejaría **solo** para ese sector y se lo sacaría a todos los demás.
   - **`enabled_sectors` con sectores:** el tipo está restringido. Para sumar el sector nuevo,
     `POST /admin/document-types/{id}/sectors/{sector_id}`. Suma ese solo y no toca a los demás.
     Para sacar uno: `DELETE` a la misma ruta ⚠️.
   - **Lista completa de una vez** (solo para restringir, punto 3):
     `PATCH /admin/document-types/{id}` → `{"enabled_sector_ids": ["{sector1}", "{sector2}"]}`.
     Ojo: la lectura devuelve `enabled_sectors` (objetos con `sector_id`); la escritura recibe
     `enabled_sector_ids` (solo los IDs).
3. **Si el admin quiere restringir** (*"que Acta la use solo Legales"*): es una restricción ⚠️.
   Mostrale cuántos sectores lo usan hoy y cuáles lo van a seguir usando, y pedí un "sí" claro.
4. **El admin nombra reparticiones; la API habilita sectores.** Si dice *"para Legales"*,
   buscá la repartición (`GET /admin/departments`, por nombre o sigla) y sus sectores.
   Preguntale cuáles entran: ¿solo la MESA o también el sector privado del titular (PRIV)?
   Si restringís a la MESA sola, avisale que el titular, desde su sector privado, deja de poder usarlo.
5. Volvé a leer el tipo y mostrá cómo quedó.

### Habilitar un tipo de documento del catálogo global

1. `GET /admin/document-types/global` → los que están disponibles. Para ver también los que ya están
   en el municipio (`is_copied: true`, con su `local_id`), agregá `?include_copied=true`.
2. `POST /admin/document-types/from-global` → `{"global_document_type_id": "{id}"}`.
   Opcional `"type"` (`HTML`, `Importado`, `NOTA`, `MEMO`) si el municipio lo usa distinto
   del catálogo (ej. decretos escaneados = `Importado`).
3. Configurar con `PATCH /admin/document-types/{id}` (ver la receta anterior para los sectores):
   - `allowed_rank_ids`: rangos que lo firman (vacío = sin restricción). Misma regla: lista completa.
   - `required_signature`: `electronic` (firma electrónica), `digital_all` (todos con firma digital)
     o `digital_num` (firma digital solo quien numera). En el catálogo global este dato se llama
     `signature_policy`; para cambiarlo, el campo es `required_signature`.
   - Opciones: `GET /admin/document-types/options/sectors` y `…/options/ranks`.
4. No se borran: se desactivan con `{"is_active": false}` ⚠️.

### Crear un tipo de documento propio del municipio

1. Fijate primero si ya existe uno que sirva, en el municipio y en el catálogo global con
   `?include_copied=true`. La sigla no puede estar usada en ninguno de los dos y **no se cambia después**.
2. `POST /admin/document-types` con `name`, `acronym`, `type`, `signature_policy` (los mismos valores que
   `required_signature`, que es el nombre al cambiarlo) y `visibility` (`interno`, `reservado` o `publico`:
   **preguntala siempre**; si no la mandás queda `interno`). Nace **abierto a todos los sectores**: el alta
   no acepta sectores.
3. Si es solo para algunos, restringilo enseguida con `PATCH /admin/document-types/{id}` →
   `{"enabled_sector_ids": ["{sector}"]}`.

### Crear o cambiar un tipo de expediente

1. Si está en el catálogo: `GET /admin/case-templates/global` y `POST /admin/case-templates/from-global`,
   con `filing_department_id` y `filing_sector_id` (obligatorios: dónde se radica).
2. Si es propio: `POST /admin/case-templates` con `type_name`, `acronym` (2 a 6 letras, **no se cambia
   después**), `filing_department_id` y `filing_sector_id` (dónde se radica) y `visibility` (`interno` o
   `reservado`, **no se cambia después**: preguntala siempre).
3. Cambiarlo: `PATCH /admin/case-templates/{id}`. Desactivarlo: `{"is_active": false}` ⚠️.

### ¿Qué tipos de documento puede usar un sector?

1. `GET /admin/sectors/{sector_id}/document-types` → una sola llamada.
2. Mostrá primero los que lo nombran a él en particular y después "y todos los de uso general (N)".

### ¿Quién cambió qué? (auditoría)

`GET /admin/audit` **sin más trae solo reparticiones y sectores.** Para cambios de personas,
pedí las tablas explícitamente:

```
GET /admin/audit?tables=departments&tables=sectors&tables=ranks&tables=users&tables=user_roles&tables=user_seals&tables=user_sector_permissions&from=2026-01-01&to=2026-01-07&limit=500
```

- `from` / `to` en formato `AAAA-MM-DD`, ambos incluidos. *"Últimos 7 días"* = `from` hace 7 días
  y `to` hoy (decí las fechas que usaste).
- **Qué no registra:** la auditoría cubre el organigrama y las personas (las 7 tablas de arriba).
  Los cambios en tipos de documento, tipos de expediente, API Keys y configuración **no quedan
  ahí**. Si el admin pide "todo", decíselo: no contestes "esto es todo lo que cambió".
- La respuesta viene en `items` (y `total`). En cada uno: `author_name` / `author_email` (quién),
  la tabla, la acción, `changed_fields` y `changes` (antes → después).
- `auth_source` dice desde dónde: `jwt` = desde la pantalla; `api_key` = por API (una IA o una
  integración, a nombre del usuario de la key); `system` = automático (por ejemplo, al aceptar una
  invitación); `testing` = pruebas.
- Resumí por persona: quién, cuántos cambios y qué hizo, en lenguaje simple.

### Otras consultas

- Resumen del municipio: `GET /admin/stats/summary`.
- Últimos accesos: `GET /admin/stats/last-access`.
- Organigrama completo en Excel: `GET /admin/organigrama/export` (guardá la respuesta en un
  archivo `.xlsx`, no la imprimas).

## 6. Errores

| Código | Qué significa | Qué hacer |
|---|---|---|
| 400 `There was an error parsing the body` | El cuerpo no llegó en UTF-8 (casi siempre, tildes escritas en la línea de comando) | Mandá el cuerpo desde un archivo UTF-8 con `--data-binary @archivo.json` (sección 2) |
| 400 (otros) | Falta un header o un dato mal formado (ej. UUID inválido) | Revisá los tres headers y el cuerpo |
| 401 | API Key inválida o sin enviar | Revisá `GDI_BO_API_KEY` |
| 403 `error code: 1010` (texto plano, no JSON) | No es GDI: el filtro de la red rechazó al programa por su `User-Agent` | Mandá un `User-Agent` propio (sección 2). **No es un problema de la key** |
| 403 `API Key desactivada` / `expirada` | La key ya no sirve | El admin genera otra en BackOffice → API Keys |
| 403 `API_KEY_TYPE_NOT_ALLOWED` | La key no es de tipo BackOffice (por ejemplo, una del Gateway) | El admin crea una de tipo **BackOffice (operar con IA)** en BackOffice → API Keys |
| 403 `Usuario no autorizado para esta API Key` | El usuario no está autorizado en esa key | En BackOffice → API Keys → la key → agregar al usuario |
| 403 `API Key no autorizada para este tenant` | La key es de otro municipio | Revisá `GDI_BO_SCHEMA` |
| 403 `NOT_ADMIN` | El usuario no tiene rol Administrador | Tiene que operar un administrador |
| 403 `USER_INACTIVE` | El usuario que opera está desactivado | Usar otro administrador |
| 403 `API_KEYS_SOLO_SESION` / `USUARIOS_SOLO_SESION` / `CERTIFICADOS_SOLO_SESION` | Esa acción no se hace con una API Key (ver sección 7) | Que la haga el administrador desde la pantalla, con su usuario |
| 403 por licencia | La licencia del municipio no está operativa | Contactar a GDI |
| 404 | No existe (o el usuario de `X-User-ID` no está en el municipio) | Volvé a buscar el ID con un `GET` |
| 409 | Conflicto de negocio (ej. sigla repetida, usuario con actividad, sector con usuarios) | Leé `detail`: dice qué resolver primero |
| 422 | Falta un campo obligatorio, tiene un tipo inválido o un campo que no existe | `detail` indica el campo. Revisá el nombre contra la receta |
| 429 | Más de 60 pedidos por minuto | Esperá lo que indique `Retry-After` y seguí más despacio |

## 7. Qué no se puede hacer por acá

- **Crear el municipio, el onboarding y la licencia**: se hacen desde la pantalla, con login.
- **Aprobar propuestas al catálogo global**: es tarea de GDI, no del municipio.
- **Documentos y expedientes** (crear, firmar, asignar): no son del BackOffice; van por la API
  del Gateway, que es otra integración.
- **Ver, crear, cambiar o borrar API Keys**: con una key no se puede, ni siquiera ver la lista
  (403 `API_KEYS_SOLO_SESION`). Así, si una key se filtra, no sirve para crearse otra.
- **Acciones que permiten quedarse con una cuenta** (403 `USUARIOS_SOLO_SESION`): dar o quitar
  el rol Administrador, cambiar el email o el método de ingreso de un usuario, pedir el link de
  activación, y desactivar, archivar, borrar o reinvitar a un **administrador**. A los usuarios comunes se
  los sigue creando, editando, desactivando y reinvitando por acá.
- **Certificados de firma** (subir, generar el pedido, terminar y borrar): solo desde la pantalla
  (403 `CERTIFICADOS_SOLO_SESION`). El logo conviene subirlo desde la pantalla.
- **Borrar una repartición en uso**: la API lo rechaza si tiene sectores de trabajo activos, titular,
  usuarios, expedientes o reparticiones que dependen de ella. El error dice qué la traba.
