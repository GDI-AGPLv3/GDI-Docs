# Tipos de Expedientes

Configura los tipos de expedientes disponibles en el sistema. Cada organización selecciona del catálogo global los tipos de expediente que necesita.

![Tipos de Expedientes](capturas/tipos-de-expedientes.png)

!!! video "Video tutorial"
    **GDI BackOffice — Tipos de expediente**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/h1Rj1y41ydk?list=PLbbUEsKhLkuc" title="GDI BackOffice — Tipos de expediente" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>



---

## Listado de Tipos

La tabla muestra todos los tipos de expediente habilitados para la organización.

| Columna | Descripción |
|---------|-------------|
| **Código** | Acrónimo único del tipo (ej: *COMP*, *DEM*, *HABI*) |
| **Nombre** | Nombre completo y descripción |
| **Canal** | Canal de creación: `Web` (desde la aplicación) |
| **Depto. Radicación** | Departamento responsable de radicar expedientes de este tipo |
| **Estado** | `Activo` o `Inactivo` |

---

## Detalle de un Tipo de Expediente

Al hacer clic en un tipo se muestra su ficha completa:

![Detalle Tipo de Expediente](capturas/tipo-expediente-detalle.png)

### Información General

| Campo | Descripción |
|-------|-------------|
| **Nombre** | Nombre del tipo de expediente |
| **Acrónimo** | Código único |
| **Descripción** | Descripción del propósito |
| **Canal de Creación** | Web |
| **Depto. Radicación** | Departamento donde se radican los expedientes |
| **Estado** | Activo / Inactivo |
| **Fecha de Creación** | Fecha en que se agregó a la organización |

### Objetivo

El **objetivo** es el instructivo del trámite: para qué sirve, qué documentos lleva y cuándo termina. Es **opcional**: un tipo de expediente sin objetivo se crea y se guarda sin problema.

Dónde se usa:

- Se ve en cada expediente de este tipo, en la tarjeta **Objetivo** del panel de atributos (pestaña **Atributos e Historial**). Lo ven todos los que pueden ver el expediente.
- Lo leen **Tu Asistente** y el **resumen del expediente** hecho por IA, para saber qué trámite es y qué documentos le faltan.

Cómo cargarlo:

1. Abrí el tipo de expediente.
2. En el bloque **Objetivo**, escribí el texto. El contador muestra cuántos caracteres llevás (hasta **4.000**).
3. Tocá **Guardar**.

Por ejemplo, para *Habilitación Comercial* en la **Municipalidad del Futuro**:

```text
Habilitar un local comercial en el municipio.

Documentos que lleva:
- Solicitud del titular
- Plano aprobado
- Informe de Bromatología
- Pago de la tasa

Termina con el certificado de habilitación.
```

!!! info "Texto plano, con formato Markdown"
    El objetivo se escribe como texto. Podés usar formato **Markdown** sencillo: listas con `-`, **negrita** con `**texto**`. **No se admite HTML**: si el texto tiene etiquetas como `<b>` o `<script>`, el sistema no lo guarda y te avisa.

!!! warning "Un cambio afecta a todos los expedientes del tipo"
    El objetivo no tiene versiones. Si lo cambiás, el texto nuevo se ve enseguida en todos los expedientes de ese tipo, también en los que están en trámite.

!!! tip "El objetivo no da permisos"
    El asistente de IA lee el objetivo como información del trámite. No cambia sus reglas ni lo que cada persona puede hacer, aunque el texto lo pida.

### Campos del formulario

En el bloque **Campos del formulario** definís los **datos del trámite** de este tipo de expediente: datos de gestión que los usuarios completan y corrigen mientras trabajan. Se ven en cada expediente del tipo, en la tarjeta **Datos del trámite** de la pestaña **Atributos e Historial** (ver [Atributos del expediente](../usuarios/expedientes/atributos.md#datos-del-tramite)).

Si el tipo no tiene campos, la tarjeta no aparece en sus expedientes.

Tipos de campo:

| Tipo de campo | Para qué sirve | Ejemplo |
|---------------|----------------|---------|
| **Texto corto** | Una línea de texto | Nombre del local |
| **Texto largo** | Varias líneas | Observaciones de la inspección |
| **Email** | Una dirección de correo | Contacto del titular |
| **Número** | Un valor numérico | Superficie en m² |
| **Fecha** | Un día del calendario | Fecha de inspección |
| **Selección** | Una opción de una lista que armás vos | Rubro: Panadería, Kiosco, Farmacia |
| **Sí/No** | Una casilla | ¿Tiene salida de emergencia? |

Un **Texto corto** admite hasta **1.000 caracteres**; un **Texto largo**, hasta **5.000**; y un **Email**, hasta **64**. Son los mismos largos que en los formularios FFCC y en los legajos. No hay campos de adjuntos, ni grupos de campos, ni campos obligatorios.

Por ejemplo, para *Habilitación Comercial* en la **Municipalidad del Futuro**:

| Campo | Tipo de campo |
|-------|---------------|
| **Rubro** | Selección (Panadería, Kiosco, Farmacia) |
| **Superficie** | Número |
| **Fecha de inspección** | Fecha |

Cómo agregar un campo:

1. Abrí el tipo de expediente.
2. En el bloque **Campos del formulario**, agregá el campo: nombre y tipo de campo. Si es de **Selección**, cargá las opciones.
3. Tocá **Guardar**.

El campo aparece enseguida en todos los expedientes del tipo, también en los que están en trámite.

#### Campos con datos

Al lado de cada campo se ve **en cuántos expedientes tiene datos**. Si un campo ya tiene datos en algún expediente:

- **no se puede eliminar**;
- **no se puede cambiar de tipo** (por ejemplo, de Texto corto a Número).

En ese caso, **desactivalo**:

- deja de aparecer en los expedientes donde está vacío;
- sigue visible, con su valor, en los expedientes donde ya está cargado;
- lo podés **reactivar** cuando quieras.

Un campo sin datos se puede eliminar o cambiar sin problema.

!!! info "Viajan al copiar la configuración"
    Si se copia la configuración de un municipio a otro, los campos del formulario viajan con el tipo de expediente. Los valores cargados en los expedientes no viajan.

!!! tip "¿Campo del formulario, documento FFCC o legajo?"
    Usá un **campo del formulario** para datos de gestión de este expediente que se corrigen (la superficie medida). Usá un **documento FFCC** para lo que tiene que quedar firmado y con valor legal (el acta de inspección). Usá un **legajo** para datos de una persona o un bien que se reusan en otros trámites (los datos del comercio).

### Origen Global

Muestra los datos del tipo en el catálogo global (nombre, acrónimo y descripción global).

### Departamentos Permitidos

Define qué departamentos pueden crear expedientes de este tipo.

- **Todos los departamentos**: Cualquier departamento puede crear expedientes de este tipo
- **Departamentos específicos**: Solo los departamentos listados

---

## Catálogo Global

Botón **+ Catálogo Global** muestra todos los tipos de expediente disponibles para agregar.

![Catalogo Global de Expedientes](capturas/tipos-expedientes-catalogo-global.png)

| Columna | Descripción |
|---------|-------------|
| **Código** | Acrónimo del tipo en el catálogo global |
| **Nombre** | Nombre y descripción |
| **Agregar** | Botón para habilitar el tipo en la organización |

!!! info "Departamento de Radicación"
    Al agregar un tipo de expediente desde el catálogo global, el sistema solicita seleccionar el **Departamento de Radicación** antes de confirmar. Este departamento será donde se radiquen los expedientes de este tipo.
