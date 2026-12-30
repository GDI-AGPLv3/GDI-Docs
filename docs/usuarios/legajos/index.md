# Legajos (RLM)

El **Registro Legajo Multipropósito (RLM)** es un sistema de legajos digitales que permite organizar, verificar y consultar información estructurada sobre cualquier tema que el municipio necesite registrar.

Un legajo es una ficha digital que agrupa campos de datos verificables sobre un asunto específico. A diferencia de un expediente (que agrupa documentos de un trámite), un legajo agrupa **datos** que se mantienen actualizados a lo largo del tiempo.

---

![Listado de legajos](../capturas/legajos-lista.png)

El listado muestra cada legajo como una **card** con la siguiente información en una sola fila: código de familia, nombre del legajo, estado, número oficial (con botón para copiar), próxima fecha de vencimiento (en amarillo si vence en 30 días o menos) y fecha de última actualización. Si el legajo tiene un resumen generado por IA, aparece en itálica debajo del nombre.

### Filtros

Los filtros **Familia** y **Estado** están dentro del buscador, en el botón de la punta derecha. Funcionan igual que en [Documentos](../documentos/index.md#filtros). Si la lista no se puede cargar, GDI muestra un aviso y el botón **Reintentar**.

### Filtro por familia

Al elegir una **Familia**, la lista muestra solo los legajos de esa familia y el total baja. Ejemplo: en la **Municipalidad del Futuro** hay 120 legajos, 30 de la familia *Ordenanzas*. Elegís *Ordenanzas* y quedan 30.

### Filtro «Estado»

El filtro **Estado** del listado muestra los estados de la familia que elegiste. Cada familia tiene los suyos (ver [Estados de un legajo](#estados-de-un-legajo)). Si no elegiste ninguna familia, muestra los estados de todas las familias que podés ver, juntos.

!!! example "Ejemplo"
    En la **Municipalidad del Futuro**, la familia *Habilitaciones comerciales* tiene los estados *Ingresado*, *En revisión*, *Aprobado* y *Vencido*. Elegís esa familia y el filtro **Estado** te ofrece esos 4.

En el celular también podés filtrar por familia y por estado.

---

## Para qué sirve

| Uso | Ejemplo |
|-----|---------|
| Registrar habilitaciones | Legajo de un comercio con datos del titular, rubro, vencimiento de habilitación |
| Control de obras | Legajo de una obra con datos del profesional, planos aprobados, estado de inspección |
| Inventario de activos | Legajo de una luminaria con ubicación, tipo de lámpara, fecha de instalación |
| Registro normativo | Legajo de una ordenanza con número, fecha de sanción, temática |

---

## Familias de registro

Cada legajo pertenece a una **familia de registro**. La familia define qué tipo de información se registra y que campos están disponibles.

!!! example "Ejemplos de familias"
    - **Arquitectura** -- Legajos de obras, permisos de construcción, planos
    - **Luminarias** -- Legajos de puntos de luz, mantenimiento, recambios
    - **Ordenanzas** -- Legajos de normativa municipal vigente
    - **Habilitaciones Comerciales** -- Legajos de comercios habilitados

La familia determina:

- Que **campos** tiene cada legajo (ej: dirección, responsable, fecha de vencimiento)
- Que **código** se usa en la numeración
- Que **permisos** se requieren para ver, crear, editar o verificar

---

## Numeración oficial

Cada legajo recibe un **número oficial único** al momento de su creación, con el siguiente formato:

```
RLM-{ANO}-{SECUENCIAL}-{TENANT}-{CODIGO}
```

| Parte | Ejemplo | Descripción |
|-------|---------|-------------|
| RLM | `RLM` | Prefijo fijo que identifica un legajo |
| ANO | `2026` | Año de creación |
| SECUENCIAL | `00000042` | Número secuencial único por tenant (8 dígitos) |
| TENANT | `TXST` | Código de la organizacion/tenant |
| CODIGO | `ARQ` | Código de la familia de registro |

Ejemplo completo: `RLM-2026-00000042-TXST-ARQ`

---

## Estados de un legajo

Cada familia de registro define sus propios estados posibles. Los estados más comunes son:

| Estado | Descripción |
|--------|-------------|
| :material-pencil-outline: **Borrador** | El legajo fue creado pero aún no tiene todos los campos obligatorios completos |
| :material-check-circle-outline: **Activo** | El legajo está completo y vigente |
| :material-pause-circle-outline: **Suspendido** | El legajo fue suspendido temporalmente (ej: habilitación observada) |
| :material-archive-outline: **Archivado** | El legajo fue archivado y ya no está en uso activo |

!!! info "Estados personalizables"
    Cada familia puede definir sus propios estados según su necesidad. Por ejemplo, una familia de habilitaciones podría tener: *Ingresado*, *En revisión*, *Aprobado*, *Rechazado*, *Vencido*. Los estados se configuran desde el [BackOffice](../../administradores/familias-registro.md).

!!! info "Quien puede cambiar el estado"
    Solo los usuarios con permiso de edición sobre la familia de registro pueden cambiar el estado de un legajo. No hay restricción de transiciones: cualquier estado puede pasar a cualquier otro. Los cambios de estado quedan registrados en el historial.

---

## Permisos

El acceso a los legajos se gestiona con permisos granulares por familia de registro:

| Permiso | Que permite |
|---------|-------------|
| **Ver** (`can_view`) | Consultar legajos y sus campos |
| **Crear** (`can_create`) | Crear legajos nuevos dentro de la familia |
| **Editar** (`can_edit`) | Modificar campos y cargar datos en los legajos |
| **Verificar** (`can_verify`) | Confirmar datos cargados con documento oficial de respaldo |

!!! info "Ver vale para cualquier estado"
    Si podés ver una familia, ves sus legajos en cualquier estado, no solo los *Activo*: también los suspendidos, archivados o en el estado que defina la familia. Los encontrás en el listado y en el [Asistente de Búsqueda](../busqueda/buscador-general.md#un-legajo-por-numero-o-por-nombre), y abrís sus documentos y adjuntos.

!!! warning "Editar no es verificar"
    Un usuario que puede editar no necesariamente puede verificar. La verificación es un paso separado que requiere su propio permiso. Ver [Verificación](verificacion.md) para más detalle.

!!! info "Sector adicional solo para ver"
    Si el administrador te sumó a un sector adicional solo para **ver** (con **Editar** apagado), ves los legajos que ve ese sector, pero por ese sector no los creás, no los editás ni los verificás. Para eso, el administrador tiene que prenderte **Editar** en ese sector adicional.

    Ejemplo en la Municipalidad del Futuro: Laura es de Compras y la sumaron a Personal solo para ver. Laura abre los legajos de empleados que ve Personal, pero no les cambia un dato ni el estado.

---

## Solapas del detalle de legajo

Al abrir un legajo, la vista de detalle tiene cuatro solapas:

| Solapa | Contenido |
|---------|-----------|
| **Datos** | Los campos del legajo, el resumen (si tiene) y, debajo, la caja **Estado** |
| **Docs. Vinculados** | Los documentos vinculados, con su buscador, el paginador y el botón **+ Vincular** |
| **Exp Vinculados** | Los expedientes vinculados y el botón para vincular uno |
| **Legajos Vinculados** | Los legajos relacionados con este y el botón para relacionar otro |

La caja **Estado** muestra el estado actual del legajo. Si tenés permiso para editar, también tiene la lista **Nuevo estado** y el botón **Cambiar estado**. Ver [Cambiar el estado de un legajo](crear-legajo.md#cambiar-el-estado-de-un-legajo).

---

## Secciones de esta guía

| Página | Descripción |
|--------|-------------|
| [Crear y editar legajo](crear-legajo.md) | Como crear un legajo nuevo, completar campos, cambiar estado y generar informes |
| [Verificación](verificacion.md) | Workflow de verificación en 2 pasos: carga de datos y confirmación con documento oficial |
| [Relaciones y vínculos](relaciones.md) | Vincular documentos, expedientes y otros legajos. Historial de cambios |
