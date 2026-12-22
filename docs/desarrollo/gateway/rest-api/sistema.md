# Sistema y Catálogos

**7 endpoints** de datos maestros y catálogos del sistema.

Todos los endpoints usan la base URL `https://gateway.your-domain.com/api/v1` y requieren los headers `X-API-Key` y `X-User-ID`.

!!! info "Datos de referencia"
    Estos endpoints devuelven datos maestros que cambian con poca frecuencia. Se recomienda cachear las respuestas localmente y refrescar periódicamente en lugar de consultar en cada operación.

---

### Tipos de documentos

```
GET /api/v1/system/document-types
```

Devuelve la lista de tipos de documentos activos en el tenant.

**Ejemplo:**

```bash
curl -X GET "https://gateway.your-domain.com/api/v1/system/document-types" \
  -H "X-API-Key: tu-api-key" \
  -H "X-User-ID: 550e8400-e29b-41d4-a716-446655440000"
```

**Respuesta `200 OK`:**

```json
{
  "document_types": [
    {
      "acronym": "INF",
      "name": "Informe",
      "description": "Documento informativo emitido por un area",
      "is_active": true
    },
    {
      "acronym": "DICT",
      "name": "Dictamen",
      "description": "Opinion tecnica o legal vinculante",
      "is_active": true
    },
    {
      "acronym": "RESO",
      "name": "Resolucion",
      "description": "Acto administrativo de caracter resolutorio",
      "is_active": true
    },
    {
      "acronym": "NOTA",
      "name": "Nota",
      "description": "Comunicacion formal entre areas",
      "is_active": true
    }
  ]
}
```

---

### Estados de documentos

```
GET /api/v1/system/document-states
```

Devuelve el catálogo de estados posibles para documentos.

**Ejemplo:**

```bash
curl -X GET "https://gateway.your-domain.com/api/v1/system/document-states" \
  -H "X-API-Key: tu-api-key" \
  -H "X-User-ID: 550e8400-e29b-41d4-a716-446655440000"
```

**Respuesta `200 OK`:**

```json
{
  "document_states": [
    {
      "code": "draft",
      "name": "Borrador",
      "description": "Documento en edicion, aun no enviado a firma"
    },
    {
      "code": "sent_to_sign",
      "name": "Enviado a firma",
      "description": "Documento esperando firma de los firmantes asignados"
    },
    {
      "code": "signed",
      "name": "Firmado",
      "description": "Documento firmado por todos los firmantes, con numero oficial"
    },
    {
      "code": "rejected",
      "name": "Rechazado",
      "description": "Documento rechazado por un firmante"
    }
  ]
}
```

---

### Sectores

```
GET /api/v1/system/sectors
```

Devuelve la estructura de sectores y departamentos del municipio.

**Ejemplo:**

```bash
curl -X GET "https://gateway.your-domain.com/api/v1/system/sectors" \
  -H "X-API-Key: tu-api-key" \
  -H "X-User-ID: 550e8400-e29b-41d4-a716-446655440000"
```

**Respuesta `200 OK`:**

```json
{
  "sectors": [
    {
      "sector_id": "b2c3d4e5-f6a7-8901-bcde-f12345678901",
      "name": "Administracion General",
      "acronym": "ADGEN",
      "department": "Secretaria de Gobierno",
      "is_active": true
    },
    {
      "sector_id": "c3d4e5f6-a7b8-9012-cdef-123456789012",
      "name": "Obras Publicas",
      "acronym": "OBPUB",
      "department": "Secretaria de Infraestructura",
      "is_active": true
    },
    {
      "sector_id": "d4e5f6a7-b8c9-0123-defa-234567890123",
      "name": "Hacienda",
      "acronym": "HAC",
      "department": "Secretaria de Economia",
      "is_active": true
    }
  ]
}
```

---

### Plantillas de expedientes

```
GET /api/v1/system/case-templates
```

Devuelve las plantillas disponibles para crear expedientes.

**Ejemplo:**

```bash
curl -X GET "https://gateway.your-domain.com/api/v1/system/case-templates" \
  -H "X-API-Key: tu-api-key" \
  -H "X-User-ID: 550e8400-e29b-41d4-a716-446655440000"
```

**Respuesta `200 OK`:**

```json
{
  "case_templates": [
    {
      "case_template_id": "f1e2d3c4-b5a6-7890-fedc-ba0987654321",
      "name": "Expediente General",
      "description": "Expediente de tramitacion general sin tipo especifico",
      "is_active": true
    },
    {
      "case_template_id": "e2d3c4b5-a6f7-8901-edcb-a09876543210",
      "name": "Habilitacion Comercial",
      "description": "Tramite de habilitacion para actividad comercial",
      "is_active": true
    }
  ]
}
```

!!! tip "Uso al crear expedientes"
    El campo `case_template_id` es requerido al crear un expediente con `POST /api/v1/cases/`. Consultar este endpoint para obtener los IDs válidos.

---

### Listar usuarios

```
GET /api/v1/system/users/list
```

Devuelve los usuarios del tenant **por páginas**: 50 por defecto y 200 como máximo. Para traer todos, pedí la página siguiente mientras `has_more` sea `true`.

**Parámetros query:**

| Parámetro | Tipo | Default | Descripción |
|-----------|------|---------|-------------|
| `page` | int | `1` | Número de página |
| `page_size` | int | `50` | Usuarios por página. Máximo `200`; más de 200 da `400` |

**Campos de paginación de la respuesta:**

| Campo | Descripción |
|-------|-------------|
| `page` | Página devuelta |
| `page_size` | Tamaño de página usado |
| `count` | Usuarios en esta página |
| `has_more` | `true` si hay más usuarios en la página siguiente |

!!! warning "Cambio para integraciones existentes"
    Antes, sin parámetros, la ruta devolvía la lista completa. Ahora devuelve solo los primeros 50. Si tu integración necesita todos los usuarios, recorré las páginas con `page` hasta que `has_more` sea `false`.

**Ejemplo:**

```bash
curl -X GET "https://gateway.your-domain.com/api/v1/system/users/list" \
  -H "X-API-Key: tu-api-key" \
  -H "X-User-ID: 550e8400-e29b-41d4-a716-446655440000"
```

**Respuesta `200 OK`:**

```json
{
  "users": [
    {
      "user_id": "550e8400-e29b-41d4-a716-446655440000",
      "full_name": "Juan Perez",
      "email": "juan.perez@municipio.gob.ar",
      "sector": "Administracion General",
      "role": "director",
      "is_active": true
    },
    {
      "user_id": "660f9511-f3ac-52e5-b827-557766551111",
      "full_name": "Ana Lopez",
      "email": "ana.lopez@municipio.gob.ar",
      "sector": "Obras Publicas",
      "role": "empleado",
      "is_active": true
    }
  ],
  "page": 1,
  "page_size": 50,
  "count": 2,
  "has_more": false
}
```

---

### Buscar usuarios

```
GET /api/v1/system/users/search
```

Busca usuarios por nombre o email. Pensado para funciones de autocompletado en interfaces.

**Parámetros query:**

| Parámetro | Tipo | Requerido | Default | Descripción |
|-----------|------|-----------|---------|-------------|
| `q` | string | Sí | - | Texto de búsqueda (mínimo 2 caracteres) |
| `limit` | int | No | `10` | Cantidad máxima de resultados, de `1` a `100` |

**Ejemplo:**

```bash
curl -X GET "https://gateway.your-domain.com/api/v1/system/users/search?q=pere&limit=5" \
  -H "X-API-Key: tu-api-key" \
  -H "X-User-ID: 550e8400-e29b-41d4-a716-446655440000"
```

**Respuesta `200 OK`:**

```json
{
  "users": [
    {
      "user_id": "550e8400-e29b-41d4-a716-446655440000",
      "full_name": "Juan Perez",
      "email": "juan.perez@municipio.gob.ar",
      "sector": "Administracion General"
    }
  ]
}
```

**Errores:**

| Código | Descripción |
|--------|-------------|
| `400` | El parámetro `q` es requerido y debe tener al menos 2 caracteres |

!!! warning "Mínimo 2 caracteres"
    La búsqueda requiere al menos 2 caracteres en el parámetro `q`. Consultas con un solo carácter devolverían demasiados resultados y serán rechazadas.

---

### Información de usuario

```
GET /api/v1/system/users/{user_id}
```

Devuelve la ficha de un usuario del mismo municipio: la propia o la de cualquier otro usuario activo.

La ficha de otro usuario no trae `last_access` (último acceso). Ese dato sale solo en la propia.

**Parámetros path:**

| Parámetro | Tipo | Descripción |
|-----------|------|-------------|
| `user_id` | UUID | Identificador del usuario |

**Ejemplo:**

```bash
curl -X GET "https://gateway.your-domain.com/api/v1/system/users/550e8400-e29b-41d4-a716-446655440000" \
  -H "X-API-Key: tu-api-key" \
  -H "X-User-ID: 550e8400-e29b-41d4-a716-446655440000"
```

**Respuesta `200 OK`:**

```json
{
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "full_name": "Juan Perez",
  "email": "juan.perez@municipio.gob.ar",
  "profile_picture_url": null,
  "estado": 1,
  "last_access": "2025-07-01T12:30:00+00:00",
  "created_at": "2025-01-15T08:00:00+00:00",
  "sector": {
    "id": "b2c3d4e5-f6a7-8901-bcde-f12345678901",
    "acronym": "PRIV",
    "department_id": "c3d4e5f6-a7b8-9012-cdef-123456789012",
    "department_name": "Secretaría de Gobierno",
    "department_acronym": "SEGOB"
  },
  "roles": ["Administrador"],
  "additional_sectors": [
    {
      "sector_id": "d4e5f6a7-b8c9-0123-defa-234567890123",
      "sector_acronym": "PRIV",
      "department_acronym": "HAC",
      "department_name": "Secretaría de Hacienda",
      "can_view": true,
      "can_edit": false
    }
  ]
}
```

`sector` es `null` si el usuario no tiene sector. `additional_sectors` son los otros sectores donde tiene permiso.

**Errores:**

| Código | Descripción |
|--------|-------------|
| `400` | `user_id inválido (se espera UUID)` |
| `404` | `Usuario no encontrado`: no existe, está dado de baja o es de otro municipio (la respuesta es la misma a propósito) |
