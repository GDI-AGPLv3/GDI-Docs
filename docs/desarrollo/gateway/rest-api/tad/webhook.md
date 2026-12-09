# Webhook de notificaciones

GDI envía un `POST` a la URL de callback configurada en la API Key TAD
(BackOffice → `/api-key`) cuando hay una novedad para el portal. Así el portal se
entera sin hacer polling.

| Evento | Cuando llega |
|---|---|
| [`documents.signed`](#evento-documentssigned) | Terminó de firmarse un documento que el portal dio de alta. **Trae el ID y el número oficial.** |
| [`documents.signature_failed`](#evento-documentssignature_failed) | Esa firma fallo definitivamente. |
| [`documents.notified`](#evento-documentsnotified) | Un agente municipal notificó documentos de un expediente al ciudadano. |

!!! info "Disponibilidad por ambiente"
    El campo `event` viene en todos los eventos y en todos los ambientes.

    **Webhooks sin links**: desde el 22/09/2026 los avisos no traen `pdf_url` ni
    `documents[].url` en **ningún ambiente**. La URL se pide con el ID,
    como se explica abajo.

!!! info "El webhook trae IDs, no links"
    Ningún evento trae la URL del PDF. Trae el **ID** del documento (y su número oficial), y
    el portal pide el link cuando lo va a usar:

    | Evento | Con que pedir la URL |
    |---|---|
    | `documents.signed` | [`GET /tad/documents/{document_id}`](documentos.md#consultar-el-estado-de-un-documento) → `pdf_url` |
    | `documents.notified` | [`GET /tad/cases/{case_id}/documents/{document_id}/url`](expedientes.md#obtener-la-url-de-un-documento) |

    Los links presignados duran **3 minutos** y el webhook se reintenta con backoff de
    minutos: un link adentro del aviso llegaba vencido. Hasta la versión 4.2.1 del backend
    `documents.signed` traía `pdf_url` y cada documento de `documents.notified` traía `url`;
    si tu handler los leía, cambialo a pedir la URL con el ID.

!!! tip "Cómo rutear los eventos en tu handler"
    Todos llegan a la **misma** URL de callback y todos traen el campo **`event`**:
    ruteá por ahí. Y **descartá en silencio** los `event` que no conozcas — es lo que hace
    que un evento nuevo en una versión futura de GDI no te tire el handler.

## La URL de callback: solo `https` y pública

GDI solo entrega avisos a direcciones que cumplen todo esto:

- Empiezan con **`https://`**. Una dirección `http://` no recibe avisos: el cuerpo va
  firmado, pero no viaja en claro.
- El servidor presenta un **certificado TLS válido, emitido por una autoridad pública**,
  para ese nombre. Un certificado autofirmado o vencido corta la entrega.
- El nombre es **público** y resuelve a **IPs públicas**. No se aceptan IPs privadas
  (`10.x`, `192.168.x`, `127.0.0.1`…) ni nombres internos (terminados en `.internal`,
  `.local` o `.localdomain`). Si el nombre resuelve a varias IPs, **todas** tienen que ser
  públicas.
- GDI **no sigue redirecciones**: si tu servidor responde `301` o `302`, el envío cuenta
  como fallido. Configurá la dirección final.

El chequeo se hace **en cada envío**, no solo al guardar la URL: si el DNS de tu dominio
cambia y deja de cumplir, los avisos dejan de salir.

Ejemplo válido: `https://portal.example.com/avisos-gdi`. Ejemplos que no reciben avisos:
`http://portal.example.com/avisos-gdi` (sin `https`), `https://10.0.0.5/avisos`
(IP privada), `https://portal.local/avisos` (nombre interno).

## Identificador del aviso: `event_id`

Todos los avisos traen el campo **`event_id`** en el cuerpo, y el mismo valor en el header
**`X-GDI-Event-Id`**:

```
X-GDI-Event-Id: 3f2b9c1e-7a4d-4e8b-9f10-2c5d6e7a8b90
```

- Es **el mismo en cada reintento** del mismo aviso: si llega dos veces, es el mismo aviso.
- Dos avisos distintos (aunque sean del mismo documento) tienen `event_id` distintos.
- Como está **dentro del cuerpo**, la firma HMAC ya lo cubre. La receta para verificar la
  firma **no cambió** (ver [Verificación de firma HMAC](#verificacion-de-firma-hmac)).

Usalo para descartar repetidos: ver [Entrega y reintentos](#entrega-y-reintentos).

## Evento `documents.signed`

El cierre del alta de documento: `POST /tad/documents` devolvio `202` y **esto es lo
que avisa que la firma terminó**, con el número oficial del documento.

```json
{
  "event": "documents.signed",
  "event_id": "3f2b9c1e-7a4d-4e8b-9f10-2c5d6e7a8b90",
  "document_id": "007a5613-f796-4280-8f3a-ddf60e6c6743",
  "official_number": "PROV-2026-00003039-MDEV-TAD",
  "status": "signed",
  "sent_at": "2026-07-24T18:12:31.412Z"
}
```

`sent_at` es el momento del envío y se refresca en cada reintento.

Para obtener el PDF, pedí el link con el `document_id` a
[`GET /tad/documents/{id}`](documentos.md#consultar-el-estado-de-un-documento): la respuesta
trae un `pdf_url` recién firmado, válido por **3 minutos** (180 s). Si el portal quiere guardar
el PDF, conviene descargarlo apenas pide el link. Si el link vence, se pide otro: no hay límite.

## Evento `documents.signature_failed`

La firma de ese documento no salio y no se va a reintentar sola. El documento queda
en el sistema sin numerar.

```json
{
  "event": "documents.signature_failed",
  "event_id": "9a1c4e2b-5d6f-4a7b-8c9d-0e1f2a3b4c5d",
  "document_id": "007a5613-f796-4280-8f3a-ddf60e6c6743",
  "status": "failed",
  "failure_reason": "notary_business_error",
  "sent_at": "2026-07-24T18:12:31.412Z"
}
```

`failure_reason` es un código para soporte, no un texto para mostrarle al ciudadano. Que
significa cada valor y cuando conviene escalar en vez de reintentar está en
[Documentos](documentos.md#que-hacer-con-cada-failure_reason).

Ante este evento, el portal puede volver a dar de alta el documento.

!!! danger "El re-alta va con una `Idempotency-Key` NUEVA"
    La clave del alta original ya quedó consumida: ese pedido **sí** fue aceptado, lo que
    fallo fue la firma posterior. Si reintentás con la misma clave recibis el `202` viejo
    con `Idempotent-Replay: true` y el `document_id` de siempre — **no se crea nada** y el
    trámite queda esperando para siempre un aviso que ya llegó y fracasó.

## Evento `documents.notified`

```json
{
  "event": "documents.notified",
  "event_id": "c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e0f",
  "sent_at": "2026-07-24T18:11:09.097Z",
  "municipality": {"name": "Municipalidad del Futuro", "acronym": "MDF"},
  "citizen": {
    "id": "2c6d5586-9cc7-46ad-809d-e9aa437002cc",
    "country_id": "27333444556",
    "full_name": "Maria Portal"
  },
  "case": {
    "id": "584ee1f9-2237-4d69-93dd-0dae54f43ba2",
    "number": "EE-2026-000227-MDF-INNO",
    "reference": "Habilitacion comercial local Calle Falsa 123"
  },
  "documents": [
    {
      "id": "8bd9b4a2-692d-44dc-826f-22c6533545ac",
      "official_number": "CAEX-2026-00003045-MDF-TAD",
      "name": "Creacion EE-2026-000227-MDF-INNO"
    }
  ]
}
```

Los documentos llegan con su `id`, sin link. Para descargar cada uno, pedí la URL con
[`GET /tad/cases/{case_id}/documents/{document_id}/url`](expedientes.md#obtener-la-url-de-un-documento):
devuelve un link presignado de **3 minutos** (180 s), y se puede pedir de nuevo cuando venza.

## Verificación de firma HMAC

Cada request lleva el header:

```
X-GDI-Signature: t=<unix_timestamp>,v1=<firma_base64>
```

La firma es `HMAC-SHA256` con el **webhook secret** de la API Key (se muestra una única vez al configurarlo en BackOffice), sobre el payload:

```
{t}|POST|{path_del_callback}|{sha256_hex(body)}
```

donde `path_del_callback` es el path de la URL configurada (sin query string) y `sha256_hex(body)` es el hash SHA-256 en hexadecimal del cuerpo crudo del request.

**Verificación en Python:**

```python
import base64, hashlib, hmac, time

def verify_gdi_signature(header: str, secret: str, path: str, body: bytes) -> bool:
    parts = dict(p.split("=", 1) for p in header.split(","))
    ts, received = parts["t"], parts["v1"]
    if abs(time.time() - int(ts)) > 300:   # ventana anti-replay: 5 minutos
        return False
    body_hash = hashlib.sha256(body).hexdigest()
    payload = f"{ts}|POST|{path}|{body_hash}".encode()
    expected = base64.b64encode(
        hmac.new(secret.encode(), payload, hashlib.sha256).digest()
    ).decode()
    return hmac.compare_digest(expected, received)
```

!!! danger "Verificar siempre la firma"
    Sin verificación, cualquiera que conozca la URL del callback puede inyectar notificaciones falsas. Rechazar requests con firma inválida o timestamp fuera de la ventana de 5 minutos.

## Entrega y reintentos

- El portal debe responder `2xx` rápido (idealmente encolar y procesar después).
- Cuenta como fallido todo lo que no sea `2xx`: error de conexión, error de TLS, más de
  **15 segundos** sin respuesta, una redirección (`3xx`) o un `4xx`/`5xx`.
- Si el envío falla, GDI lo reintenta con una espera que **crece de a 5 minutos**: 5 minutos
  después del primer intento fallido, 10 después del segundo, 15 después del tercero, y así.
  Son **8 intentos en total** (el último sale unas 2 horas y 20 minutos después del
  primero). Si el octavo también falla, el aviso se da por perdido y no se vuelve a mandar.
- La entrega es **al menos una vez**: ante reintentos el portal puede recibir el mismo aviso
  repetido. **Para deduplicar, usá `event_id`**: guardá los `event_id` que ya procesaste y
  descartá el que se repita. No dedupliques por `document_id`: un mismo documento puede
  tener más de un aviso distinto. **`sent_at` no sirve para deduplicar**: se refresca en cada
  reintento.

## Probar el webhook (sandbox)

```
POST /api/v1/tad/webhook/test
```

Dispara un webhook de **prueba** al `webhook_url` configurado en tu API Key TAD, firmado con el **mismo HMAC** que un webhook real. Sirve para verificar que tu receptor recibe el `POST` y valida bien la firma, **sin depender de un trámite real ni tocar producción**. No lleva `X-Citizen-ID` ni body.

El evento es `webhook.test` (no `documents.notified`) y trae datos ficticios: tu receptor debe reconocerlo y **no** procesarlo como una notificación real.

```bash
curl -X POST "https://gateway.your-domain.com/api/v1/tad/webhook/test" \
  -H "X-API-Key: tu-api-key-tad"
```

La respuesta te dice **que respondió tu propio servidor** (la llamada es sincrona):

```json
{
  "delivered": true,
  "webhook_url": "https://portal.example.com/avisos-gdi",
  "status_code": 200,
  "signature": "t=1784924465,v1=4//7q...",
  "event": "webhook.test",
  "error": null
}
```

- `delivered: true` → tu servidor respondió `2xx`: recibe y (si tu código valida la firma) el circuito funciona.
- `delivered: false` con `status_code` → tu servidor respondió, pero con un código que no es `2xx` (revisá tu handler).
- `delivered: false` con `status_code: null` → GDI no llegó a tener respuesta de tu servidor. El campo `error` dice por qué.
- `422` → tu municipio todavía no tiene una API Key TAD con `webhook_url` y secret configurados en BackOffice.

Las claves de la respuesta son siempre las mismas. Cuando `delivered` es `false`, `error`
trae **uno de estos textos fijos** (no trae detalles de la red):

| `error` | Qué pasó | Qué revisar |
|---|---|---|
| `Destino no permitido` | La URL no cumple las reglas: no es `https://`, el nombre es interno, no resuelve o resuelve a una IP privada. | [La URL de callback](#la-url-de-callback-solo-https-y-publica). |
| `No se pudo conectar` | El nombre resolvió bien, pero la conexión no se armó. | Firewall, puerto, que el servidor esté arriba. |
| `Tiempo agotado` | Tu servidor no respondió en 15 segundos. | Que el handler responda rápido (encolá y procesá después). |
| `Error de TLS` | Falló el certificado o el handshake TLS. | Que el certificado sea válido, no esté vencido, cubra ese nombre y lo emita una autoridad pública. |
| `El servidor respondió {code}` | Tu servidor respondió, con un código que no es `2xx` (ej. `El servidor respondió 401`). Viene junto con `status_code`. | Tu handler; un `401` o `403` suele ser la verificación de firma. Un `301`/`302` es una redirección: GDI no las sigue. |

Ejemplo de una prueba contra un servidor con certificado vencido:

```json
{
  "delivered": false,
  "webhook_url": "https://portal.example.com/avisos-gdi",
  "status_code": null,
  "signature": "t=1784924465,v1=4//7q...",
  "event": "webhook.test",
  "error": "Error de TLS"
}
```

El cuerpo del `webhook.test` que recibe tu servidor tiene la misma forma que `documents.notified`, más un campo `note` que aclara que es una prueba:

```json
{
  "event": "webhook.test",
  "event_id": "5e6f7a8b-9c0d-4e1f-a2b3-c4d5e6f7a8b9",
  "sent_at": "2026-07-24T20:00:00.000Z",
  "municipality": {"name": "Municipalidad del Futuro", "acronym": "MDF"},
  "citizen": {"id": "00000000-...", "country_id": "20000000001", "full_name": "Ciudadano de Prueba"},
  "case": {"id": "00000000-...", "number": "EE-2026-000000-TEST-XXXX", "reference": "Expediente de prueba (webhook.test)"},
  "documents": [{"id": "00000000-...", "official_number": "TEST-2026-00000000-XXXX-TAD", "name": "Documento de prueba"}],
  "note": "Webhook de PRUEBA disparado desde POST /api/v1/tad/webhook/test. No corresponde a un tramite real."
}
```

La prueba no se reintenta: cada llamada al botón es un aviso nuevo, con un `event_id` nuevo
(también en el header `X-GDI-Event-Id`). Sirve para probar que tu handler lee el campo.
