# Archivo

El **Archivo** es donde quedan los expedientes **cerrados**. Cuando el sector administrador cierra un expediente (ver [Cerrar el expediente](atributos.md#cerrar-el-expediente)), el expediente sale de los listados de todos los sectores y de Inicio, y pasa al Archivo.

No es una oficina ni un sector: el expediente no se mueve a ningún lado. El Archivo es una pantalla que junta todos los cerrados del municipio.

---

## Quién lo ve

La pantalla **Archivo** la ven solo las personas que tienen el permiso **Archivo**. Lo da el administrador del municipio en el BackOffice, en la ficha del usuario (ver [Usuarios](../../administradores/usuarios.md#permisos-para-ver)).

- Con el permiso, ves en el menú la opción **Archivo** y encontrás **todos** los cerrados del municipio, de cualquier secretaría.
- Si sos del **sector que lo administraba** cuando se cerró, no necesitás el permiso para leerlo. No aparece en tus listados: buscalo en **Expedientes** por número o por texto. Sale con la marca **Archivado**. Lo leés completo y no lo podés modificar. Si hace falta seguir trabajándolo, lo podés [reabrir](#reabrir-un-expediente).
- Si trabajaste en el expediente desde **otro sector** y no tenés el permiso, no lo podés abrir.
- Cualquier otra persona lo encuentra en el **Asistente de Búsqueda** como **ficha**, buscando el número o la referencia. La ficha muestra el número, la referencia, el tipo de trámite, la fecha, los sectores por los que pasó y un resumen corto, y avisa *«No podés abrirlo: está archivado»*. No se abre: para leerlo hace falta el permiso **Archivo**, que lo da el administrador de GDI de tu municipio. Los expedientes reservados no aparecen ni como ficha.

Por ejemplo, Ana es de Habilitaciones, el sector que cerró `EE-2026-000414-MUNDEV-HABI`. Escribe el número en el buscador de Expedientes, lo encuentra con la marca **Archivado** y lee sus documentos.

!!! warning "Expedientes reservados"
    Un expediente [reservado](reservados.md) cerrado lo ve solo quien tiene el permiso **Archivo** y además es **titular de la repartición que lo cerró**. Si cambia el titular, lo ve el nuevo. Tener el permiso sin ser titular no alcanza, y ser titular sin el permiso tampoco.

---

## Cómo buscar

![Pantalla Archivo con la lista de expedientes cerrados](../capturas/archivo-lista.png)

La pantalla **Archivo** muestra una lista de los cerrados, con:

| Columna | Qué es |
|---------|--------|
| **Número** | El número del expediente |
| **Referencia** | El texto de la carátula |
| **Tipo** | El tipo de expediente |
| **Sector de origen** | El sector que lo administraba cuando se cerró |
| **Fecha de cierre** | Cuándo se cerró |

Podés buscar por **número** (también por una parte) o por **texto** de la referencia.

Por ejemplo, en la **Municipalidad del Futuro**, Lucía, de Mesa de Entradas, tiene el permiso Archivo. Escribe `000414` y encuentra `EE-2026-000414-MUNDEV-HABI`, "Habilitación de panadería La Espiga del Futuro", cerrado por Mesa de Entradas de Habilitaciones.

---

## Leer sin reabrir

![Expediente cerrado abierto desde el Archivo, con los botones de acción apagados](../capturas/expediente-cerrado.png)

Un expediente del Archivo se abre y se lee completo, sin reabrirlo:

- **Panel**, con los datos del expediente;
- **Docs Oficiales**, con todos sus documentos, incluido el "Cierre de Expediente" (`CIEX`);
- **Atributos e Historial**, con la línea de tiempo, los comentarios y los atributos.

**Tu Asistente** también funciona: le podés preguntar, por ejemplo, *"¿por qué se cerró este expediente?"* o *"¿qué dijo el informe de Bromatología?"*.

Todos los botones de acción están apagados. Lo único que se puede hacer es vincular un legajo y, si sos del sector que lo administraba o tenés el permiso **Archivo**, **reabrirlo**.

---

## Reabrir un expediente

![Tarjeta Estado de un expediente cerrado: cómo terminó, el motivo y la opción de reabrir](../capturas/expediente-cerrado-estado.png)

Lo reabre el sector que lo administraba cuando se cerró o quien tiene el permiso **Archivo**, desde la tarjeta **Estado** del expediente. Un expediente reservado lo reabre solo quien tiene el permiso **Archivo** y además es titular de la repartición.

Por ejemplo, en la Municipalidad del Futuro, Ana, de Habilitaciones, cerró un expediente por error. Lo busca por número, entra y lo reabre ella misma.

1. Elegí **Reabrir**.
2. Elegí el **sector que lo recibe**. Puede ser el mismo que lo cerró u otro.
3. Escribí el **motivo**.

El expediente vuelve a **En trámite** en el sector que elegiste. Ese sector pasa a ser el administrador. Además, el sistema hace un **pase** al sector elegido, con su PV. Ese PV dice **Reapertura**, para que se distinga de un pase común. En el Historial queda "Reabrió el expediente" y el pase.

Por ejemplo, el vecino de la panadería pide ampliar la habilitación. Lucía reabre `EE-2026-000414-MUNDEV-HABI` y lo manda a Bromatología con el motivo *"Pedido de ampliación del local"*. Tomás, de Bromatología, ve el expediente otra vez en su bandeja y puede seguir trabajando.

---

## Preguntas frecuentes

??? question "Trabajé en un expediente y ahora no lo encuentro. ¿Se borró?"
    No. Seguramente se cerró y está en el Archivo. Si tu sector lo administraba, buscalo en Expedientes por número o por texto. Si no, buscalo por número en el **Asistente de Búsqueda**: aparece como ficha, con la marca de archivado. Para leerlo, pedíselo a alguien con permiso de Archivo de tu municipio.

??? question "¿Puedo sacar un expediente del Archivo solo para mirarlo?"
    No hace falta. Con el permiso Archivo, o si tu sector lo administraba, lo abrís y lo leés completo sin reabrirlo.

??? question "Soy titular de la repartición y no encuentro un reservado que cerramos."
    Para verlo necesitás las dos cosas: ser titular de esa repartición y tener el permiso Archivo. Pedile el permiso al administrador del municipio.
