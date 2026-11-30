# Importar desde PC

**Importar desde PC** sirve para mandar a GDI lo que sale de cualquier programa de la PC. Es útil con los programas que no guardan archivos y solo imprimen, como muchos sistemas contables.

Imprimís en la impresora **«Enviar a GDI»** y se abre GDI con el PDF a la vista. Elegís el tipo, escribís la referencia, elegís el expediente y firmás. El documento queda firmado y vinculado al expediente, en un solo paso.

!!! example "Ejemplo"
    En la **Municipalidad del Futuro**, Ana López, de Contaduría, imprime la Orden de Pago 0001 desde el sistema contable en la impresora «Enviar a GDI». Se abre el navegador con el PDF. Elige el tipo de documento, escribe la referencia y toca el expediente `EX-2026-00123-MUNDEV`. Firma. Termina en ese expediente, con la orden ya vinculada.

---

## Qué hace falta en la PC

La impresora funciona con un programa para Windows 10 y 11: **GDI Connection**. Lo instala **Sistemas del municipio**, una sola vez por PC. El empleado no tiene que hacer nada.

- Al entrar a Windows, cada usuario ya tiene **su propia impresora «Enviar a GDI»**. Solo esa persona puede imprimir en ella y solo ella recibe sus impresiones.
- En una PC que usan varias personas, la impresora del segundo usuario en adelante lleva su nombre. Ejemplo: «Enviar a GDI (jperez)».
- El programa arranca solo al entrar a Windows. No tiene ventana.
- El programa **no guarda tu usuario ni tu clave de GDI**. El documento se crea con la sesión que tenés abierta en el navegador.

!!! warning "La primera vez, el navegador pide permiso"
    La primera vez en cada PC, el navegador pregunta si permitís que el sitio acceda a los dispositivos de tu red local. Tocá **Permitir**. No vuelve a preguntar.

    Sistemas del municipio puede dejarlo aprobado de antemano para todas las PC.

---

## Qué hace falta en tu usuario

Además del programa en la PC, tu usuario tiene que tener prendida la casilla **Importar desde PC directo**. La prende el administrador del municipio, en el BackOffice, usuario por usuario. Arranca apagada para todos.

Si no la tenés, al imprimir en la impresora de GDI la pantalla te dice *«Tu usuario no tiene habilitada la Impresora GDI. Pedíselo al administrador del municipio.»*. No se sube nada y no se crea ningún documento.

Cómo la prende el administrador: [Impresora GDI y MCP](../../administradores/usuarios.md#impresora-gdi-y-mcp).

---

## Imprimir en GDI

1. En tu programa, elegí **Imprimir**.
2. Elegí la impresora **«Enviar a GDI»**.
3. Imprimí. No aparece «Guardar como».
4. Se abre el navegador en la pantalla **Importando desde PC**, con el PDF a la izquierda.

Si no tenías la sesión abierta, primero entrás con tu usuario de siempre. Después volvés solo a la pantalla, con el PDF.

---

## Mandar un PDF guardado: «Enviar a › GDI»

Si el PDF ya está guardado en la PC, no hace falta imprimirlo.

1. En la carpeta, hacé clic derecho sobre el PDF.
2. Elegí **Enviar a** y después **GDI**.
3. Se abre el navegador en la pantalla **Importando desde PC**, igual que al imprimir.

El PDF original queda donde estaba: a GDI va una copia.

**Varios PDF a la vez:** marcalos juntos (con la tecla Ctrl apretada) y mandalos con **Enviar a › GDI**. Se abren **de a uno**: el siguiente aparece cuando terminás de cargar el anterior. Hasta 10 por vez.

!!! example "Ejemplo"
    En la **Municipalidad del Futuro**, Ana López tiene guardadas 3 notas: `nota-1.pdf`, `nota-2.pdf` y `nota-3.pdf`. Las marca, hace clic derecho y elige **Enviar a › GDI**. Se abre la pantalla con `nota-1.pdf`. La firma y la vincula. Enseguida se abre `nota-2.pdf`, y después `nota-3.pdf`.

Solo se mandan **PDF de hasta 10 MB**. Si elegís otro tipo de archivo, Windows muestra un cartel con los archivos que no se mandaron.

---

## Pantalla «Importando desde PC»

A la izquierda está el PDF. A la derecha, 3 datos. Los 3 son obligatorios.

| Dato | Qué hacés |
|------|-----------|
| **Tipo de documento** | Escribís o elegís el tipo. Solo aparecen los tipos de documento **importado** que **vos podés numerar** |
| **Referencia** | Escribís de qué trata el documento |
| **Vincular a** | Buscás el expediente por número o motivo, o tocás uno de los sugeridos |

En **Vincular a** solo aparecen los expedientes **donde podés vincular documentos**: los que administra o tiene asignados uno de tus sectores. Primero salen aquellos donde sos responsable.

Abajo hay 2 botones:

- **Cancelar:** no se crea nada en GDI.
- **Firmar y vincular:** se habilita con los 3 datos completos.

---

## Firmar y vincular

Al tocar **Firmar y vincular**, GDI hace todo solo: crea el documento, sube el PDF, lo manda a firma y lo firma.

- **Firmás solo vos.** No hay otros firmantes ni se comparte.
- La firma es la que pide el tipo de documento: firma electrónica o firma con token (ver [Firmar con Token](firmar-con-token.md)).
- Al terminar, se abre el **expediente** que elegiste, en la solapa de documentos, con el documento nuevo a la vista.

!!! info "Firmado, pero no vinculado"
    Es raro, pero puede pasar que no se pueda vincular. Por ejemplo, si entre que elegiste el expediente y firmaste te sacaron la asignación. En ese caso el documento queda **firmado** y **propuesto** al expediente. La pantalla te lo avisa y no te lleva al expediente.

!!! tip "Si algo falla antes de firmar"
    El borrador queda en **Mis documentos**, como cualquier documento importado. Tocá **Reintentar**: GDI sigue desde donde quedó y no crea otro borrador.

---

## Avisos que podés ver

| Aviso | Qué hacer |
|-------|-----------|
| **Tu usuario no tiene habilitada la Impresora GDI. Pedíselo al administrador del municipio.** | Pedile al administrador del municipio que te prenda la casilla **Importar desde PC directo**. Mientras tanto, podés [crear el documento importado a mano](documento-importado.md) |
| **Esta impresión ya se usó o venció** | Cada impresión se abre una sola vez y dura 10 minutos. Volvé a imprimir |
| **El programa GDI Connection no responde** | Cerrá la sesión de Windows y volvé a entrar: el programa arranca solo. Después volvé a imprimir. Si se repite, avisale a Sistemas |
| **El navegador no deja leer la impresión** | El sitio tiene bloqueado el acceso a la red local. Entrá a la configuración del sitio (el ícono a la izquierda de la dirección), poné **Acceso a la red local** en **Permitir** y tocá **Reintentar** |
| **No hay ninguna impresión para cargar** | La pantalla se abre sola cuando imprimís en «Enviar a GDI». Volvé a imprimir desde tu programa |
| **Lo que llegó no es un PDF** | Volvé a imprimir. Si se repite, avisale a Sistemas |
| Cartel de Windows **«GDI recibe solo PDF de hasta 10 MB, hasta 10 por vez»** (con «Enviar a › GDI») | Los archivos de la lista no se mandaron. Mandá solo PDF de hasta 10 MB, de a 10 como máximo |

Si la impresora no anda, siempre podés seguir por el camino de siempre: guardar el PDF y [crear el documento importado a mano](documento-importado.md).

---

## Para Sistemas del municipio: instalar GDI Connection

El instalador es un solo archivo: **`GDIConnection.msi`**. Es el mismo archivo para el GDI de todos los días y para el de pruebas. Sirve para Windows 10 y 11 de 64 bits.

[:material-download: Bajar el instalador (GDIConnection.msi)](https://github.com/GDI-AGPLv3/GDI-Docs/releases/download/impresora-gdi/GDIConnection.msi){ .md-button .md-button--primary }

Pide permiso de administrador una sola vez por PC.

!!! warning "Si Windows dice «Windows protegió su PC»"
    Es el aviso de Windows para los programas bajados de internet que todavía no tienen firma digital. Tocá **Más información** y después **Ejecutar de todas formas**.

    Si tu municipio bloquea los programas sin firma, pedile a GDI Latam el instalador para cargarlo en la lista de programas permitidos.

### En pocas PC: doble clic

1. Doble clic en `GDIConnection.msi`.
2. Aceptá los términos y tocá **Siguiente**.
3. Aparece **«¿A qué GDI se conecta esta impresora?»**. Viene marcado **ARG (Oficial)**, el GDI de todos los días. La otra opción es solo para el ambiente de pruebas.
4. Tocá **Instalar**.

Listo. Cada usuario que entre a Windows en esa PC tiene su impresora «Enviar a GDI». Si alguien ya tenía la sesión abierta, la impresora le aparece sola; el programa le arranca la próxima vez que entre.

### En muchas PC: sin pantallas

Se reparte con la herramienta de siempre (directivas de grupo, Intune, PDQ o parecida) con este comando:

```
msiexec /i GDIConnection.msi /qn AMBIENTE=ARG
```

- `AMBIENTE=ARG` es el GDI de todos los días. Para el ambiente de pruebas, el valor te lo pasa GDI Latam.
- Sin `AMBIENTE`, la primera instalación queda en ARG. Una actualización deja el que la PC ya tenía.

### Bueno saber

- **El GDI elegido es uno para toda la PC.** Vale para todos sus usuarios. Solo un administrador lo cambia, instalando de nuevo.
- **Se actualiza solo** (desde la versión 2.1.0). Unos minutos después de prender la PC, y después cada 48 horas, busca una versión nueva. Si la hay, la baja, comprueba que sea de GDI Latam (lleva una firma propia) y la instala sin pantallas. El GDI elegido no cambia. No cierra los programas de nadie: la versión nueva queda andando del todo cuando se **reinicia** la PC (con «Apagar», Windows a veces no la termina de cambiar).
- **PC con la versión 2.0.0:** no se actualiza sola. Hay que instalarle una vez, a mano, el instalador de esta página. Desde ahí se actualiza sola.
- **PC que sale a internet por un proxy:** no se actualiza sola, porque el programa no ve el proxy. Instalale cada versión nueva a mano.
- **Si repartís las versiones con tu herramienta** (directivas de grupo, Intune, PDQ), apagá la actualización automática agregando `ACTUALIZAR=0` al comando. La PC se acuerda en las versiones siguientes.
- **Instalar una versión nueva a mano:** se instala arriba de la anterior. No hace falta desinstalar. No cierra los programas de nadie; si un archivo está en uso, se reemplaza al reiniciar la PC.
- **«Enviar a › GDI»:** el programa crea el acceso **GDI** en el menú «Enviar a» de cada usuario, cada vez que arranca. Si alguien lo borra, vuelve a aparecer al entrar a Windows. Si ya había otro acceso llamado «GDI» en ese menú, se reemplaza. Al desinstalar, el acceso queda; si alguien lo usa, Windows avisa que falta el programa y se puede borrar.
- **PC con la versión anterior** (la impresora «GDI - <usuario>»): el instalador nuevo la reemplaza por «Enviar a GDI». Sin pantallas, la PC sigue en el GDI que tenía; con pantallas, queda en el que marques.
- **Desinstalar:** desde **Agregar o quitar programas**, «GDI Connection». Borra las impresoras «Enviar a GDI». No toca otras impresoras.

---

## Preguntas frecuentes

??? question "¿A nombre de quién queda el documento?"
    A nombre de la persona que tiene la sesión abierta en el navegador. El programa de la PC no sabe tu usuario de GDI.

??? question "No veo la impresora «Enviar a GDI»."
    Cerrá la sesión de Windows y volvé a entrar. Si sigue sin aparecer, avisale a Sistemas: puede que GDI Connection no esté instalado en esa PC.

??? question "Sin la Impresora, ¿puedo importar un PDF?"
    Sí. Importar un PDF a mano sigue abierto para todos: guardás el PDF y [creás el documento importado](documento-importado.md). La casilla del administrador cierra solo la Impresora.

??? question "No me aparece el tipo de documento que quiero."
    Solo aparecen los tipos de documento importado que podés numerar. Si te falta uno, pedíselo al administrador de tu municipio.

??? question "No me aparece el expediente."
    Solo aparecen los expedientes donde podés vincular documentos. Un expediente cerrado o que todavía espera su carátula no aparece.

??? question "¿Qué controles tiene el PDF?"
    Los mismos que un PDF que subís desde la web. Ver [Documento Importado (PDF)](documento-importado.md).
