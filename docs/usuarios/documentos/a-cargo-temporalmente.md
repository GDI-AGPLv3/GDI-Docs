# Licencias: poner a alguien a cargo

Cuando el titular de una repartición se va de licencia, el municipio designa a otra persona para que lo reemplace. En GDI, el administrador la pone **a cargo temporalmente** de esa repartición. Mientras dure la licencia, los pedidos de firma del titular le llegan a quien está a cargo, y los firma con el sello de la repartición.

!!! example "Ejemplo"
    En la **Municipalidad del Futuro**, Juan Pérez es el secretario de Hacienda. Se va de vacaciones y el intendente firma un decreto: María López, secretaria de Gobierno, queda a cargo de Hacienda.

    1. El administrador entra al BackOffice y pone a María a cargo de Hacienda.
    2. Juan tenía 14 documentos esperando su firma: ahora están en la lista de María.
    3. Pedro Sosa, de Compras, arma una resolución y elige a Juan como firmante. El pedido le llega directo a María.
    4. María firma. En el PDF sale **María López · Secretario (A cargo) · Secretaría de Hacienda**.
    5. Juan vuelve. El administrador saca el «a cargo». Lo que María no firmó vuelve a Juan.

---

## Cómo poner a alguien a cargo (administrador)

1. En el BackOffice, entrá a **Organigrama** y elegí la repartición.
2. Debajo del responsable, tocá **Poner a alguien a cargo**.
3. Buscá a la persona y confirmá.
4. Si querés, poné una fecha **Hasta**. Es solo un aviso: llegada la fecha, el «a cargo» **no se saca solo**.

Al confirmar, GDI te dice cuántos pedidos de firma pasaron a esa persona. En el árbol de reparticiones aparece la marca **A cargo**.

![BackOffice › Organigrama: Hacienda con la marca «A cargo» y «A cargo temporalmente: María Rodríguez»](../capturas/novedades-1112-organigrama-a-cargo.png)

Para terminar, tocá **Sacar «a cargo»**. GDI te dice cuántos pedidos volvieron al titular.

!!! info "Lo que la persona a cargo conserva"
    Su sector principal, su sello y sus propias firmas no cambian. Mientras está a cargo, también puede ver y editar en el sector privado de la repartición. Al sacar el «a cargo», vuelve todo como estaba.

!!! warning "Mientras haya alguien a cargo"
    - No se puede poner a cargo a quien ya está a cargo de otra repartición, ni al titular de licencia.
    - No se puede borrar la repartición. Primero hay que sacar el «a cargo».
    - Sí se puede dar de baja, archivar o quitar al titular, y cargar un titular nuevo: mirá [Licencia larga y cargo vacante](#licencia-larga-y-cargo-vacante).

!!! warning "Si hay una firma en curso"
    Si alguien está firmando justo en ese momento un documento de la repartición, GDI no deja poner ni sacar el «a cargo». Esperá unos minutos y probá de nuevo.

---

## Qué ve quien está a cargo

- En **Inicio** y en **Documentos › A mi firma**, los documentos del titular llevan la etiqueta **Por Juan Pérez · Secretaría de Hacienda**.
- En **Inicio** aparece un cartel: «Estás a cargo de Secretaría de Hacienda en reemplazo de Juan Pérez».
- Al firmar, el PDF sale con el sello del cargo de la repartición más **(A cargo)**. Si numera, el número lleva la sigla de esa repartición.
- En la caja **Firmantes** del documento se lee **en reemplazo de Juan Pérez**.
- Lo que firma por la repartición queda guardado en esa repartición, no en la suya.

Si María también tiene que firmar el mismo documento por su propia repartición, aparece **2 veces** en la lista de firmantes: una por Gobierno y otra por Hacienda. Son 2 firmas distintas.

Si le tocan las 2 a la vez, al tocar **Firmar** GDI le pregunta **Vas a firmar como:** y le muestra las 2 opciones. Por ejemplo, «Secretario · Secretaría de Hacienda — en reemplazo de Juan Pérez». Elige una, firma, y después firma la otra. En la firma en tanda no hay pregunta: firma primero la que está antes en la lista.

Si la fecha **Hasta** ya pasó, el cartel lo avisa. Si la licencia terminó, avisale al administrador para que saque el «a cargo».

---

## Qué ve el titular de licencia

- En **Inicio** aparece un cartel: «Estás de licencia en Secretaría de Hacienda. Lo que te piden firmar lo firma María López».
- Puede abrir los documentos que pasaron a María.
- Si tiene [revisores de firma](revisor-de-firma.md), esos mismos revisores revisan lo que firma María en su lugar.

---

## Qué ven los demás

Al elegir firmantes, Juan Pérez aparece en el buscador como siempre y se lo puede elegir. Mientras está de licencia, el pedido le llega a María. En la caja **Firmantes** del documento se lee **en reemplazo de Juan Pérez**.

---

## Licencia larga y cargo vacante

A veces la licencia se alarga, el titular renuncia o el cargo queda vacío por un tiempo. GDI deja que la repartición siga firmando con la persona a cargo hasta que haya un titular nuevo.

!!! example "Ejemplo"
    En la **Municipalidad del Futuro**, María López está a cargo de Hacienda porque Juan Pérez, el titular, se fue de licencia.

    1. Juan renuncia. El administrador lo da de baja (o lo quita de titular). Hacienda queda **sin titular** y María **sigue a cargo**. Nada de lo que esperaba la firma de Juan se rechaza: ya lo tenía María.
    2. Pedro Sosa, de Compras, arma una resolución. En el buscador de firmantes elige **Secretaría de Hacienda · a cargo María López**. El pedido le llega a María, que firma con el sello **Secretario (A cargo)**.
    3. El intendente designa a Pedro Gómez como nuevo secretario de Hacienda. El administrador lo carga como titular. El «a cargo» de María **termina solo**, y lo que María no firmó por Hacienda **pasa a Pedro Gómez**.

### Qué se puede hacer

| Situación | Qué pasa |
|---|---|
| Dar de baja, archivar o quitar al titular mientras hay alguien a cargo | Se puede. La repartición queda sin titular y la persona a cargo sigue. No se rechaza nada |
| Repartición sin titular, con alguien a cargo | Los pedidos de firma nuevos para esa repartición le llegan a la persona a cargo, con el sello «(A cargo)» |
| Cargar un titular nuevo | Termina el «a cargo». Lo que la persona a cargo no firmó por esa repartición pasa al titular nuevo. Lo que firma por su propio cargo no cambia |
| Sacar el «a cargo», o dar de baja o archivar a la persona a cargo, si la repartición **no tiene titular** | No se puede. GDI avisa: «Hacienda no tiene titular: cargá uno nuevo» |
| Dar de baja o archivar a la persona a cargo, si la repartición **tiene titular** | Se puede. Termina el «a cargo» y lo que tenía por el titular vuelve al titular. No se rechaza nada |
| Poner a alguien a cargo de una repartición que **ya no tenía titular** | Se puede (por ejemplo, una repartición nueva). No hay pendientes para pasarle: le llegan los pedidos nuevos |

!!! example "Una repartición que ya estaba sin titular"
    Cultura está sin titular desde hace un mes. El administrador entra a **Organigrama**, elige Cultura, toca **Poner a alguien a cargo** y elige a María López. Desde ese momento, al elegir firmantes aparece **Secretaría de Cultura · a cargo María López**. Cuando el administrador cargue al titular de Cultura, termina el «a cargo».

### En el BackOffice

- En una repartición sin titular, el bloque **A cargo temporalmente** avisa que no tiene titular y deja poner a alguien a cargo.
- Si la repartición no tiene titular, no aparece el botón **Sacar «a cargo»**: el «a cargo» termina al cargar un titular nuevo.
- Al cambiar el titular con alguien a cargo, la confirmación avisa: «Termina el «a cargo» de María López y lo que no firmó por Secretaría de Hacienda pasa al titular nuevo».
- Al quitar al titular con alguien a cargo, la confirmación avisa: «María López sigue a cargo de Secretaría de Hacienda».

### Al elegir firmantes

Quien está a cargo de una repartición sin titular aparece **2 veces** en el buscador: una por su propio cargo y otra como **Secretaría de Hacienda · a cargo María López**. Se pueden elegir las 2 en el mismo documento: son 2 firmas distintas.
