# Carpeta de trabajo del BackOffice de GDI

Esta carpeta es el lugar de trabajo del administrador del municipio para operar el BackOffice de GDI con Claude Code.

- Para cualquier tarea del BackOffice (usuarios, sectores, reparticiones, tipos de documento, plantillas de expediente y demás), usá la skill `gdi-backoffice-admin`, que está en `.claude/skills/gdi-backoffice-admin/`.
- Las reglas de trabajo están en esa skill. Seguilas tal cual: este archivo no las repite.
- Los datos de conexión llegan como variables de entorno desde `.claude/settings.local.json`.
- La key (`GDI_BO_API_KEY`) nunca se muestra, nunca se imprime y nunca se copia a otro archivo, ni completa ni en parte. Nunca la pidas por chat: si falta, la persona la carga en `.claude/settings.local.json`.
- Las skills propias del administrador van en `.claude/skills/<nombre>/SKILL.md`, al lado de la de GDI.
