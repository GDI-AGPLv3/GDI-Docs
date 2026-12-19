#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arma las descargas de cada skill de `skills/`: ZIP, prompt y referencia.

Fuente unica: `skills/<nombre>/` (SKILL.md + archivos de apoyo). Todo se genera
en el deploy y NO se versiona, asi nunca queda una descarga vieja publicada.

Escribe en docs/descargas/:
- `<nombre>.zip`: la carpeta `<nombre>/` con el SKILL.md adentro, que es lo que
  pide claude.ai para subir una skill y lo que Claude Code espera en
  `~/.claude/skills/`.
- `<nombre>-prompt.txt`: la MISMA skill (el SKILL.md sin su cabecera) con los
  datos de conexion arriba, para pegarla en una conversacion sin instalar nada.
  El prompt ES la skill: no hay un texto aparte que se pueda desfasar.
- `<nombre>-referencia.txt`: los archivos de apoyo (la referencia de endpoints)
  en texto plano. El paso 0 del SKILL.md le pide al agente bajarla de aca, asi
  trabaja siempre con la version vigente.
- `gdi-backoffice-proyecto.zip` (GDI-1335D): la carpeta de trabajo del
  administrador, lista para abrir con Claude Code:
      GDI-BackOffice/CLAUDE.md
      GDI-BackOffice/LEEME.md
      GDI-BackOffice/.gitignore
      GDI-BackOffice/.claude/settings.local.json.ejemplo
      GDI-BackOffice/.claude/skills/gdi-backoffice-admin/...
  Las plantillas salen de `plantillas/proyecto-backoffice/` (el `gitignore` de
  ahi se guarda como `.gitignore`); la skill, de `skills/gdi-backoffice-admin/`.
  El ZIP de skill sola (`gdi-backoffice-admin.zip`, el que se sube a claude.ai)
  sigue igual.

Al final verifica los ZIP y corta con codigo 1 si algo esta mal (falta un
archivo, viaja un settings.local.json o un .env, el .gitignore no protege la
key, el ejemplo no es JSON valido o hay algo con forma de key real). Corre en
el deploy y en la guarda de publicacion de cada PR.

Uso:
    python scripts/build_skill_zips.py
"""
import json
import os
import re
import sys
import zipfile

SRC = "skills"
OUT = os.path.join("docs", "descargas")

# GDI-1335D: carpeta de trabajo del administrador del BackOffice.
PROYECTO_SKILL = "gdi-backoffice-admin"
PROYECTO_PLANTILLAS = os.path.join("plantillas", "proyecto-backoffice")
PROYECTO_ZIP = "gdi-backoffice-proyecto.zip"
PROYECTO_RAIZ = "GDI-BackOffice"
# plantilla -> ruta dentro de GDI-BackOffice/
PROYECTO_ARCHIVOS = [
    ("CLAUDE.md", "CLAUDE.md"),
    ("LEEME.md", "LEEME.md"),
    ("gitignore", ".gitignore"),
    ("settings.local.json.ejemplo", ".claude/settings.local.json.ejemplo"),
]
PROYECTO_OBLIGATORIOS = [PROYECTO_RAIZ + "/" + destino for _, destino in PROYECTO_ARCHIVOS] + [
    PROYECTO_RAIZ + "/.claude/skills/%s/SKILL.md" % PROYECTO_SKILL,
]
CLAVES_ENV = ["GDI_BO_URL", "GDI_BO_SCHEMA", "GDI_BO_USER_ID", "GDI_BO_API_KEY"]
# Forma de una key real. NO buscar "sk-gdi" a secas: los ejemplos traen "sk-gdi-…".
KEY_REAL = re.compile(rb"sk-gdi-[A-Za-z0-9_-]{20,}")
# Fecha fija: el mismo contenido produce el mismo ZIP byte a byte.
FIXED_DATE = (2026, 1, 1, 0, 0, 0)

CABECERA_PROMPT = """\
Esta es la skill "{name}" de GDI. Seguí estas instrucciones durante toda la conversación.

DATOS DE CONEXIÓN (completar antes de pegar)
- GDI_BO_URL (URL de la API): <completar>
- GDI_BO_SCHEMA (identificador del municipio): <completar>
- GDI_BO_USER_ID (mi usuario, UUID): <completar>
- GDI_BO_API_KEY: la tenés en la variable de entorno GDI_BO_API_KEY o te la paso aparte. Nunca la muestres ni la escribas en archivos.

Empezá por el paso 0 (bajar la referencia de endpoints), después probá la conexión y esperá mi pedido.
"""


def build(name):
    base = os.path.join(SRC, name)
    skill = os.path.join(base, "SKILL.md")
    if not os.path.isfile(skill):
        sys.exit("%s no tiene SKILL.md" % base)
    files = _archivos_de_skill(base)
    build_zip(name, files)
    build_prompt(name, skill)
    build_referencia(name, base, [f for f in files if f != skill])


def build_zip(name, files):
    target = os.path.join(OUT, name + ".zip")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for path in files:
            arc = os.path.relpath(path, SRC).replace(os.sep, "/")
            info = zipfile.ZipInfo(arc, FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            with open(path, "rb") as f:
                z.writestr(info, f.read())
    print("OK: %s (%d archivos)" % (target, len(files)))


def _sin_cabecera(texto):
    """Saca el bloque `---` del principio: es metadata de la skill, no instrucciones."""
    if texto.startswith("---"):
        fin = texto.find("\n---", 3)
        if fin != -1:
            return texto[fin + 4:].lstrip("\n")
    return texto


def _escribir(target, texto):
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(texto)


def build_prompt(name, skill):
    with open(skill, encoding="utf-8") as f:
        cuerpo = _sin_cabecera(f.read()).strip()
    target = os.path.join(OUT, name + "-prompt.txt")
    _escribir(target, CABECERA_PROMPT.format(name=name) + "\n" + "=" * 78 + "\n\n" + cuerpo + "\n")
    print("OK: %s" % target)


def build_referencia(name, base, apoyo):
    if not apoyo:
        return
    partes = [
        "REFERENCIA DE ENDPOINTS: %s\n"
        "Fuente: https://docs.gdilatam.com (se regenera en cada publicacion).\n"
        "Es la lista completa y vigente de endpoints de la API: si un endpoint o un campo\n"
        "no esta aca, no existe." % name
    ]
    for path in apoyo:
        with open(path, encoding="utf-8") as f:
            texto = f.read().strip()
        rel = os.path.relpath(path, base).replace(os.sep, "/")
        partes.append("=" * 78 + "\nARCHIVO: %s\n" % rel + "=" * 78 + "\n\n" + texto)
    target = os.path.join(OUT, name + "-referencia.txt")
    _escribir(target, "\n\n".join(partes) + "\n")
    print("OK: %s (%d archivos)" % (target, len(apoyo)))


def _zip_entry(z, arc, path, lf=False):
    info = zipfile.ZipInfo(arc, FIXED_DATE)
    info.compress_type = zipfile.ZIP_DEFLATED
    with open(path, "rb") as f:
        datos = f.read()
    if lf:
        # Las plantillas salen con LF siempre: el ZIP es igual en Windows y en CI.
        datos = datos.replace(b"\r\n", b"\n")
    z.writestr(info, datos)


def build_proyecto():
    """GDI-1335D: arma la carpeta de trabajo del administrador del BackOffice."""
    entradas = []
    for plantilla, destino in PROYECTO_ARCHIVOS:
        path = os.path.join(PROYECTO_PLANTILLAS, plantilla)
        if not os.path.isfile(path):
            _fallo("falta la plantilla %s" % path)
        entradas.append((PROYECTO_RAIZ + "/" + destino, path, True))
    for path in _archivos_de_skill(os.path.join(SRC, PROYECTO_SKILL)):
        rel = os.path.relpath(path, SRC).replace(os.sep, "/")
        entradas.append((PROYECTO_RAIZ + "/.claude/skills/" + rel, path, False))
    target = os.path.join(OUT, PROYECTO_ZIP)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for arc, path, lf in entradas:
            _zip_entry(z, arc, path, lf)
    print("OK: %s (%d archivos)" % (target, len(entradas)))


def _fallo(msg):
    print("ERROR: %s" % msg, file=sys.stderr)
    sys.exit(1)


def _archivos_de_skill(base):
    """Archivos de la carpeta de una skill. Solo se aceptan `*.md`: cualquier
    otro archivo (un .env, un settings.json olvidado) corta el armado."""
    files = []
    for root, dirs, names in os.walk(base):
        dirs.sort()
        for n in sorted(names):
            path = os.path.join(root, n)
            if not n.lower().endswith(".md"):
                _fallo("%s: en la carpeta de una skill solo van archivos .md" % path)
            files.append(path)
    return files


def _prohibido(arc):
    """Nombres que nunca viajan en un ZIP (comparados en minuscula)."""
    nombre = arc.rsplit("/", 1)[-1].lower()
    return (nombre.startswith(".env")
            or (nombre.startswith("settings") and nombre.endswith(".json"))
            or nombre.endswith(".local.json"))


def verificar(names):
    """Revisa los ZIP generados. Cualquier problema corta con codigo 1."""
    errores = []

    # 1. Ningun ZIP lleva archivos prohibidos (.env*, settings*.json, *.local.json)
    #    ni algo con forma de key real.
    zips = [os.path.join(OUT, n + ".zip") for n in names] + [os.path.join(OUT, PROYECTO_ZIP)]
    for target in zips:
        with zipfile.ZipFile(target) as z:
            for arc in z.namelist():
                if _prohibido(arc):
                    errores.append("%s: no puede viajar %s" % (target, arc))
                if KEY_REAL.search(z.read(arc)):
                    errores.append("%s: %s tiene algo con forma de key real (sk-gdi-...)" % (target, arc))

    # 2. El ZIP de skill sola tiene <skill>/SKILL.md arriba de todo.
    sola = os.path.join(OUT, PROYECTO_SKILL + ".zip")
    with zipfile.ZipFile(sola) as z:
        if PROYECTO_SKILL + "/SKILL.md" not in z.namelist():
            errores.append("%s: falta %s/SKILL.md en la raiz del ZIP" % (sola, PROYECTO_SKILL))

    # 3. El ZIP del proyecto.
    proyecto = os.path.join(OUT, PROYECTO_ZIP)
    with zipfile.ZipFile(proyecto) as z:
        arcs = z.namelist()
        for obligatorio in PROYECTO_OBLIGATORIOS:
            if obligatorio not in arcs:
                errores.append("%s: falta %s" % (proyecto, obligatorio))
        gi = PROYECTO_RAIZ + "/.gitignore"
        if gi in arcs:
            lineas = [l.strip() for l in z.read(gi).decode("utf-8").splitlines()]
            if ".claude/settings.local.json" not in lineas:
                errores.append("%s: el .gitignore no tiene la linea .claude/settings.local.json" % proyecto)
        ej = PROYECTO_RAIZ + "/.claude/settings.local.json.ejemplo"
        if ej in arcs:
            try:
                datos = json.loads(z.read(ej).decode("utf-8"))
            except ValueError as e:
                datos = None
                errores.append("%s: %s no es JSON valido (%s)" % (proyecto, ej, e))
            if datos is not None:
                env = datos.get("env") if isinstance(datos, dict) else None
                if not isinstance(env, dict) or sorted(env) != sorted(CLAVES_ENV) \
                        or any(env[k] != "" for k in CLAVES_ENV):
                    errores.append("%s: %s tiene que traer \"env\" con %s vacias"
                                   % (proyecto, ej, ", ".join(CLAVES_ENV)))

    if errores:
        for e in errores:
            print("ERROR: %s" % e, file=sys.stderr)
        sys.exit(1)
    print("OK: verificacion de los ZIP (%d revisados)" % len(zips))


def main():
    os.makedirs(OUT, exist_ok=True)
    names = sorted(d for d in os.listdir(SRC) if os.path.isdir(os.path.join(SRC, d)))
    if not names:
        sys.exit("No hay skills en %s/" % SRC)
    for name in names:
        build(name)
    if PROYECTO_SKILL not in names:
        _fallo("no esta la skill %s en %s/" % (PROYECTO_SKILL, SRC))
    build_proyecto()
    verificar(names)


if __name__ == "__main__":
    main()
