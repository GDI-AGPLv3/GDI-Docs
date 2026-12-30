# GDI Docs

El manual de GDI, el sistema de Gestión Documental Inteligente para gobiernos: cómo se usa, cómo se administra y cómo se conecta con otros sistemas.

Sitio publicado: **[https://docs.gdilatam.com/](https://docs.gdilatam.com/)**

## Qué hay en el manual

| Sección | Para quién | Carpeta |
|---|---|---|
| Usuarios | El empleado del municipio: documentos, firma, expedientes, legajos, notas y memos | `docs/usuarios/` |
| Administradores | Quien configura el municipio en el BackOffice, instala GDI en un servidor propio o lleva la implementación | `docs/administradores/` |
| Integrar con GDI | Quien conecta otro sistema o una IA por la API | `docs/desarrollo/` |
| Empezá acá | Una página de entrada por cada perfil | `docs/empezar/` |
| Novedades y Glosario | Todos | `docs/novedades.md`, `docs/glosario.md` |

## Verlo en tu PC

```bash
pip install --require-hashes --only-binary :all: -r requirements.lock
python scripts/build_skill_zips.py
mkdocs serve
```

Después abrí `http://localhost:8000`.

## Estructura del repo

- `docs/`: las páginas del manual, en Markdown. Las capturas de pantalla van en `docs/usuarios/capturas/` y `docs/administradores/capturas/`.
- `mkdocs.yml`: la configuración del sitio y el menú. Cada página nueva se suma al menú ahí.
- `skills/` y `plantillas/`: la skill y el proyecto que se descargan desde «Operar con IA». Los archivos para bajar se arman solos al publicar (`scripts/build_skill_zips.py`).
- `scripts/check_publishable.py`: la guarda. Frena la publicación si encuentra algo que no debe salir al sitio.
- `requirements.lock`: las versiones exactas con las que se arma el sitio.

## Cómo se publica

El sitio se publica **solo desde la rama `prd`**. El camino es `feature/*` → `dev` → `hml` → `prd`. Antes de publicar corre la guarda; si falla, el sitio no cambia.

## Cómo escribimos

- Para el empleado del municipio: voseo, frases cortas y un ejemplo.
- Los ejemplos usan siempre la «Municipalidad del Futuro» (sigla `MUNDEV`) y personas ficticias. Nunca un municipio real.
- Los nombres de botones y pantallas se escriben igual que en el sistema.

## Repos relacionados

- [GDI-Backend](https://github.com/GDI-AGPLv3/GDI-Backend): la API y el Gateway
- [GDI-Frontend](https://github.com/GDI-AGPLv3/GDI-Frontend): la aplicación de los empleados
- [GDI-BD](https://github.com/GDI-AGPLv3/GDI-BD): la base de datos

## Licencia

Este proyecto está licenciado bajo la **GNU Affero General Public License v3.0 (AGPL-3.0)**.

Ver el archivo [LICENSE](LICENSE) para los términos completos.
