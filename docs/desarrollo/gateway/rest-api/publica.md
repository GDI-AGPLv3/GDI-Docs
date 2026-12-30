# API pública de documentos y legajos

Con esta API, la web de un municipio muestra lo que el municipio decidió publicar: documentos oficiales de tipo público y legajos de familias públicas. Sirve para un portal de transparencia, el digesto normativo o un buscador de ordenanzas.

!!! info "Quién decide qué se publica"
    Lo define el administrador del municipio en el BackOffice, por tipo de documento y por familia de registro. La guía está en [Documentos y Legajos Públicos](../../../administradores/documentos-publicos.md).

---

La información publicada se consume por un **bloque de API de solo lectura** pensado para portales de transparencia, integraciones y consultas de la ciudadanía. Vive bajo el prefijo `/api/v1/public/{muni}/...`, donde `{muni}` es el **acrónimo del municipio** (en minúsculas).

!!! abstract "Qué necesitás para integrar"
    1. La **URL base** del ambiente (la entrega GDI en la puesta en marcha).
    2. La **API Key del municipio** (la entrega GDI por un canal seguro; nunca por mail junto con la URL).
    3. El **acrónimo** del municipio, que va en la ruta.
    4. Un cliente **server-to-server** (backend propio, no un navegador).

!!! warning "Requiere API Key del municipio (no es anónima)"
    Aunque la información sea publica, la API **no es anónima**: cada pedido debe incluir el header **`X-API-Key`** con una **clave de municipio**. No lleva `X-User-ID` (la clave es del municipio, no de un usuario). La clave debe corresponder al `{muni}` de la URL; si no coincide, la respuesta es **403**. Estas claves son server-to-server: **no deben viajar a un navegador** (por eso las respuestas se sirven como `Cache-Control: private`).

## Endpoints

| Método y ruta | Que devuelve |
|---------------|--------------|
| `GET /api/v1/public/{muni}/search?q=...` | Búsqueda combinada de documentos públicos + legajos públicos en un único listado |
| `GET /api/v1/public/{muni}/registries` | Familias de registro públicas del municipio, con sus campos públicos |
| `GET /api/v1/public/{muni}/registries/{code}/records` | Legajos públicos de la familia `code` (paginado) |
| `GET /api/v1/public/{muni}/records/{record_number}` | Detalle de un legajo público |
| `GET /api/v1/public/{muni}/documents/{document_id}/content` | Contenido (texto completo, en HTML) de un documento público, identificado por su `document_id` (UUID) |

**Parámetros y notas:**

- **`search`**: `q` obligatorio (mínimo 2 caracteres). Cada resultado es de tipo `document` (con `official_number`, `document_type`, `resume`, `snippet`, `pdf_url`, ...) o `record` (legajo, con `record_number`, `display_name`, `registry_code`, `fields`).
- **`registries/{code}/records`**: acepta `page` (default 1), `page_size` (default 20, tope 25: valores mayores se ajustan a 25 sin error) y `search` (opcional, min 2 caracteres: con menos, el filtro se ignora y se devuelve el listado completo). Una familia inexistente o no pública devuelve **404** (no distingue "no existe" de "privada").
- **`records/{record_number}`**: devuelve `record_number`, `display_name`, `state`, `registry` y los `fields` públicos; además `documents`, `cases` y `related_records` **solo** si la familia los habilitó. Un legajo que no existe, cuya familia no es pública, o cuyo estado no está en `visible_states`, devuelve **404**.
    - **Resumen de los vinculados:** cada `documents` incluye `resume` **solo si el documento es público** (mismo criterio que `pdf_url`); si no es público, `resume` viene `null`. Cada `related_records` incluye `resume` **solo si el legajo destino es público y navegable** (mismo criterio que `linked`); si no, `resume` viene `null`. Los `cases` (expedientes) **nunca** incluyen resumen: siguen devolviendo solo `case_number` y `reference`.
    - **`document_id` de los vinculados:** cada `documents` incluye además un `document_id` (UUID) **solo si el documento es público**; si no lo es, viene `null`. Ese identificador es el que se usa en el endpoint de contenido (abajo). Es la única forma de obtenerlo: la API nunca expone el UUID de un documento no público.
- **`documents/{document_id}/content`**: devuelve el **texto completo del documento en HTML**, además de `official_number`, `reference`, `document_type` y `signed_at`. El `document_id` es el UUID que trae el detalle de legajo (`documents[].document_id`). Solo responde para documentos **públicos y firmados**; para cualquier otro caso —no existe, no es público, no está firmado, o el `document_id` no es un UUID válido— devuelve **404** con el mismo cuerpo (`{"error": "Documento no encontrado"}`), sin distinguir el motivo. El PDF de ese mismo documento se sigue descargando por `pdf_url`; el endpoint de contenido es el complemento en texto (para indexar, mostrar en HTML, etc.).

## Ejemplos de uso

Listar las familias públicas del municipio:

```bash
curl -H "X-API-Key: $API_KEY" \
  "https://URL-BASE/api/v1/public/muni/registries"
```

```json
{
  "registries": [
    {
      "code": "NORMA",
      "name": "Normativa HCD",
      "description": "Registro de normativa emitida por el Honorable Concejo Deliberante",
      "fields": ["materia", "tipo_norma", "numero_norma", "fecha_sancion"]
    }
  ],
  "total": 1
}
```

Listar los legajos de una familia, paginados:

```bash
curl -H "X-API-Key: $API_KEY" \
  "https://URL-BASE/api/v1/public/muni/registries/NORMA/records?page=1&page_size=5"
```

```json
{
  "records": [
    {
      "record_number": "RLM-2026-00000036-MUNI-NORMA",
      "display_name": "Ordenanza 5383 - Regula contrataciones municipales",
      "state": "Vigente",
      "registry_code": "NORMA",
      "fields": {
        "materia": {"value": "Presupuesto"},
        "tipo_norma": {"value": "Ordenanza"},
        "numero_norma": {"value": "5383"}
      }
    }
  ],
  "total": 10,
  "page": 1,
  "page_size": 5,
  "total_pages": 2
}
```

Detalle de un legajo, con sus documentos públicos:

```bash
curl -H "X-API-Key: $API_KEY" \
  "https://URL-BASE/api/v1/public/muni/records/RLM-2026-00000036-MUNI-NORMA"
```

```json
{
  "record_number": "RLM-2026-00000036-MUNI-NORMA",
  "display_name": "Ordenanza 5383 - Regula contrataciones municipales",
  "state": "Vigente",
  "registry": {"code": "NORMA", "name": "Normativa HCD"},
  "fields": {
    "materia": {"value": "Presupuesto"},
    "tipo_norma": {"value": "Ordenanza"},
    "numero_norma": {"value": "5383"}
  },
  "documents": [
    {
      "official_number": "NORPU-2026-00001234-MUNI-HCD",
      "reference": "5383/26",
      "document_id": "07669375-29d9-4446-b18c-239e8038d60c",
      "pdf_url": "https://URL-PDF/NORPU-2026-00001234-MUNI-HCD.pdf",
      "resume": "Resumen del contenido generado automaticamente..."
    },
    {
      "official_number": "ANEXO-2026-00001235-MUNI-HCD",
      "reference": "Anexo interno",
      "document_id": null,
      "pdf_url": null,
      "resume": null
    }
  ]
}
```

!!! tip "pdf_url: null NO es un error"
    Un documento vinculado al legajo que **no** sea de tipo público aparece en la lista con `pdf_url: null` y `resume: null`. Es el comportamiento esperado: el legajo muestra que el documento existe, pero su contenido no es publico. El PDF de los documentos públicos se descarga directo de `pdf_url`, **sin API Key** (es un link público).

Contenido (texto completo en HTML) de un documento publico. El `document_id` sale del detalle de legajo de arriba (`documents[].document_id`):

```bash
curl -H "X-API-Key: $API_KEY" \
  "https://URL-BASE/api/v1/public/muni/documents/07669375-29d9-4446-b18c-239e8038d60c/content"
```

```json
{
  "document_id": "07669375-29d9-4446-b18c-239e8038d60c",
  "official_number": "NORPU-2026-00001234-MUNI-HCD",
  "reference": "5383/26",
  "document_type": {"name": "Norma Publicada", "acronym": "NORPU"},
  "content": {"html": "<div class=\"transcription\">...texto completo del documento...</div>", "format": "html"},
  "signed_at": "2026-07-21T18:57:14+00:00"
}
```

!!! tip "PDF y contenido son complementarios"
    El detalle de legajo entrega, para cada documento público, tanto el `pdf_url` (para descargar el PDF firmado) como el `document_id` (para pedir el texto en HTML por este endpoint). Sirven a fines distintos: el PDF es el documento oficial descargable; el contenido HTML es útil para indexar, buscar o mostrar el texto embebido en un portal sin abrir el PDF.

!!! warning "Sanitizar el HTML antes de mostrarlo en un navegador"
    El `content.html` es el texto del documento tal como quedo en el sistema; la API lo devuelve **sin sanitizar** (es una API server-to-server, no pensada para render directo en un browser). Si el portal del municipio lo va a inyectar en una página, **debe pasarlo antes por un sanitizador** (por ejemplo DOMPurify) — nunca hacer `dangerouslySetInnerHTML` / `innerHTML` con el HTML crudo. Es la misma precaución que con cualquier contenido de origen externo.

!!! info "Flujo típico de integración"
    1. `GET /registries` -> familias públicas del municipio.
    2. `GET /registries/{code}/records` -> legajos de una familia.
    3. `GET /records/{record_number}` -> detalle del legajo; de acá sale, por cada documento público, su `pdf_url` y su `document_id`.
    4. `GET /documents/{document_id}/content` -> texto completo en HTML de ese documento.

Búsqueda combinada:

```bash
curl -H "X-API-Key: $API_KEY" \
  "https://URL-BASE/api/v1/public/muni/search?q=ordenanza%205383"
```

Cada resultado trae `type` (`record` o `document`). Los resultados `document` incluyen además `linked_records`, con los legajos públicos a los que está vinculado el documento.

## Respuestas de error

| Caso | Código | Cuerpo |
|------|--------|--------|
| Sin header `X-API-Key` | 401 | `{"error": "X-API-Key requerido"}` |
| Clave inválida, inactiva, vencida o revocada | 401 | `{"error": "API Key invalida"}` (mensaje genérico a propósito) |
| Clave válida pero de **otro** municipio | 403 | `{"error": "API Key no valida para este municipio"}` |
| Familia inexistente o no pública | 404 | `{"error": "Familia no encontrada"}` |
| Legajo inexistente, no público o en estado no visible | 404 | `{"error": "Legajo no encontrado"}` |
| Documento inexistente, no público, sin firmar, o `document_id` mal formado | 404 | `{"error": "Documento no encontrado"}` |
| `q` de búsqueda con menos de 2 caracteres | 400 | `{"error": "q requerido (min 2 caracteres)"}` |
| Exceso de consultas | 429 | `{"error": "Rate limit exceeded. Retry after 60s"}` |

!!! tip "Buenas prácticas de integración"
    - **Cachear en el servidor** las respuestas hasta 60 segundos (las respuestas ya lo indican con `Cache-Control: private, max-age=60`). Un portal de transparencia no necesita pegarle a la API en cada visita.
    - Ante un **429**, esperar 60 segundos y reintentar: es la protección contra abuso funcionando, no una falla.
    - La API Key vive **solo en el backend** del municipio. Si aparece en el código del frontend, en un repositorio o en un navegador, hay que pedir a GDI que la **rote** (revocar y emitir una nueva).
    - Al reportar un problema a GDI, enviar URL completa, fecha/hora, código HTTP y cuerpo de la respuesta. **Nunca incluir la API Key** en el reporte.

## URLs de los PDFs

Los PDFs públicos se sirven con una URL plana y estable, cuyo nombre de archivo es el **número oficial** del documento:

```
{url-base-de-publicacion}/{numero_oficial}.pdf
```

La URL base de publicación depende del ambiente; el integrador **no necesita construirla**: siempre llega completa en el campo `pdf_url` de las respuestas. La URL se incluye solo para documentos de **tipo público**; para el resto el campo `pdf_url` viene `null`. La descarga del PDF **no requiere API Key**.

---

## Seguridad

Las garantías de este bloque (solo lectura, aislado por municipio, nunca expone reservados) están en [Seguridad del bloque público](../../../administradores/documentos-publicos.md#seguridad-del-bloque-publico).
