# Cómo usar esta carpeta

Esta carpeta sirve para operar el BackOffice de GDI con ayuda de la IA (Claude Code). Adentro viene la skill de GDI: el manual que la IA sigue para dar de alta usuarios, armar sectores, cargar tipos de documento y demás tareas del administrador.

No hace falta saber programar. Seguí los pasos en orden.

## 1. Descomprimir

Descomprimí el ZIP donde quieras, por ejemplo en `Documentos`. Te queda una carpeta llamada `GDI-BackOffice`. En Windows, «Extraer todo» puede crear una carpeta dentro de otra: abrí la carpeta que tiene adentro `CLAUDE.md` y `LEEME.md`. Esa es tu carpeta de trabajo. Podés cambiarle el nombre (por ejemplo, `BackOffice Municipalidad del Futuro`): funciona igual.

Adentro hay una carpeta `.claude`. En Mac está oculta: para verla, en el Finder apretá **Cmd + Shift + punto**. En Windows, si no la ves, activá «Elementos ocultos» en el menú **Vista** del Explorador.

## 2. Cargar tus datos de conexión

1. Entrá a la carpeta `.claude`.
2. Hacé una copia de `settings.local.json.ejemplo` y llamala `settings.local.json` (sin el `.ejemplo` del final).
3. Abrí `settings.local.json` con el Bloc de notas (o TextEdit en Mac) y completá las 4 variables, entre las comillas:

| Variable | Qué va | Dónde la sacás |
|---|---|---|
| `GDI_BO_URL` | La dirección de la API del BackOffice | Te la da GDI (soporte@gdilatam.com) |
| `GDI_BO_SCHEMA` | El identificador de tu municipio | Ídem |
| `GDI_BO_USER_ID` | Tu usuario (un código largo con guiones) | Ídem |
| `GDI_BO_API_KEY` | Tu key del BackOffice | La generás vos en el BackOffice, en «API Keys» → «Nueva API Key». Tiene que ser de tipo **«BackOffice (operar con IA)»**: con otro tipo, la API responde error 403. Al crearla, conviene ponerle fecha de vencimiento (recomendado: 30 días). Después abrí la key y, en «Usuarios autorizados», agregate a vos mismo |

Ejemplo de cómo queda (con datos inventados):

```json
{
  "env": {
    "GDI_BO_URL": "https://backoffice-api.your-domain.com",
    "GDI_BO_SCHEMA": "100_mundev",
    "GDI_BO_USER_ID": "11111111-2222-3333-4444-555555555555",
    "GDI_BO_API_KEY": "la-key-que-generaste"
  }
}
```

4. Guardá el archivo.

Si le pusiste vencimiento (recomendado: **30 días**), cuando vence generás una nueva en el BackOffice y la reemplazás en este mismo archivo.

## 3. Abrir la carpeta con Claude Code

Claude Code abre carpetas. Tenés 3 formas; elegí la que te quede más cómoda:

- **Claude Desktop:** pestaña **Code**, y elegís esta carpeta.
- **VS Code:** abrís la carpeta (Archivo → Abrir carpeta) y usás la extensión de Claude Code.
- **Terminal:** entrás a la carpeta y escribís `claude`.

El chat común de Claude Desktop y la página web de Claude no abren carpetas: con esos no funciona.

## 4. Confiar en la carpeta

La primera vez, Claude Code pregunta si confiás en esta carpeta. Decí que **sí**. Si no confiás en la carpeta, Claude Code no trabaja en ella.

## 5. Comprobar que tomó tus datos

Escribí `/status`. En la lista tiene que aparecer **«Project local settings»**. Si aparece, la IA ya tiene tus datos de conexión.

**Claude Code te va a pedir permiso** antes de cada comando que usa tus datos de conexión. Es normal: leé qué va a hacer y aceptá. Así nada se hace en el BackOffice sin que lo veas.

La skill guarda en la carpeta un archivo `gdi-bo-endpoints.txt`: es la lista de lo que se puede hacer en el BackOffice. Es normal; si lo borrás, se vuelve a bajar solo.

Ahora pedile lo que necesites, por ejemplo: «Dame de alta a Ana Gómez en el sector Mesa de Entradas».

## Actualizar la skill de GDI

Cuando GDI publica una versión nueva de la skill:

1. Bajá el ZIP nuevo.
2. Reemplazá **solo** la carpeta `.claude/skills/gdi-backoffice-admin/` por la del ZIP nuevo.
3. No toques `settings.local.json` ni tus skills propias: siguen como estaban.

## Crear una skill propia

Si hacés seguido una tarea con los mismos pasos, podés escribirla una vez como skill y pedírsela a la IA por su nombre.

1. Dentro de `.claude/skills/`, creá una carpeta con el nombre de la tarea, por ejemplo `alta-de-empleado`.
2. Adentro, creá un archivo `SKILL.md` con este formato:

```markdown
---
name: alta-de-empleado
description: Alta completa de un empleado nuevo de la Municipalidad del Futuro. Usala cuando pidan dar de alta a un empleado.
---

# Alta de empleado

1. Pedí nombre, apellido, mail y sector.
2. Crealo con la skill gdi-backoffice-admin.
3. Asignale el sector que te dijeron.
4. Mostrame un resumen al final.
```

3. Abrí de nuevo la carpeta con Claude Code y pedile, por ejemplo: «Usá alta-de-empleado para Juan Pérez, de Rentas».

Tus skills quedan al lado de la de GDI. Al actualizar la de GDI no se pierden.

## Cuidados

- `settings.local.json` es un archivo de texto común: **quien entra a tu PC puede leer la key**. Usá una PC que sea solo tuya.
- **No subas esta carpeta** a GitHub, a un Drive compartido ni la mandes por mail: viaja con tu key adentro.
- Si creés que alguien vio tu key, revocala en el BackOffice («API Keys») y generá una nueva.
- No le pegues la key a la IA en el chat: ya la tiene en el archivo.
