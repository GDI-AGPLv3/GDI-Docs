# Memo Enviado

Cuando abrís un memo que vos enviaste, ves la vista de remitente con información adicional que los destinatarios no pueden ver.

!!! video "Video tutorial"
    **GDI — Crear y firmar un Memo: paso a paso**

    <div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/MCx4_fklYH8?list=PLRIZqApsdJ12JCSzhUxaZ73AheVHUEpDq" title="GDI — Crear y firmar un Memo: paso a paso" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>



---

## Vista del remitente

La pantalla de detalle del memo enviado muestra:

### Contenido

- **PDF del memo** firmado, con el encabezado de destinatarios inyectado automáticamente. En PARA y CC, cada persona sale con su nombre y la sigla completa de su sector: `Nombre (DPTO#SECTOR)`. Ejemplo: *Juana Pérez (CULTU#TEATRO)*
- **Número oficial** con formato `MEMO-{ANO}-{SECUENCIAL}-{TENANT}-{DEPTO}`

### Panel de destinatarios

Muestra todos los destinatarios organizados por tipo:

| Grupo | Que ves |
|-------|---------|
| **Para (TO)** | Nombre completo y sector de cada destinatario |
| **CC** | Nombre completo y sector de cada destinatario |
| **CCO (BCC)** | Nombre completo y sector de cada destinatario |

!!! info "Solo vos ves los CCO"
    Los destinatarios en copia oculta solo son visibles en tu vista de remitente. Los demás destinatarios no pueden verlos.

### Panel de aperturas

Como remitente, podés ver un registro detallado de quien abrió el memo:

| Dato | Descripción |
|------|-------------|
| **Usuario** | Nombre del destinatario que abrió |
| **Fecha y hora** | Cuando abrió el memo por primera vez |

Este panel solo es visible para el remitente. Los destinatarios no pueden ver quién más abrió el memo.

### Resumen IA

Si el sistema generó un resumen automático del contenido, se muestra en un panel aparte.

### Vinculado a expediente

Si el memo está vinculado a un expediente, a la derecha aparece la caja **«Vinculado a expediente»** con su número. El número es un enlace: lo tocás y abrís el expediente. Es la misma caja que ves cuando abrís el memo desde **Documentos**.

- Si alguien propuso vincularlo a un expediente y la propuesta todavía no se aceptó, ese expediente va en otra caja: **«Propuesto para vincular a:»**.
- Un expediente [reservado](../expedientes/reservados.md) solo aparece si tenés permiso para verlo.
