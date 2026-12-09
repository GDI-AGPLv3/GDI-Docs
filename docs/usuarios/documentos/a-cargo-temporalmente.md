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

Para terminar, tocá **Sacar «a cargo»**. GDI te dice cuántos pedidos volvieron al titular.

!!! info "Lo que la persona a cargo conserva"
    Su sector principal, su sello y sus propias firmas no cambian. Mientras está a cargo, también puede ver y editar en el sector privado de la repartición. Al sacar el «a cargo», vuelve todo como estaba.

!!! warning "Mientras haya alguien a cargo"
    - No se puede dar de baja ni archivar al titular ni a quien está a cargo.
    - No se puede cambiar ni quitar el titular de la repartición.
    - No se puede poner a cargo a quien ya está a cargo de otra repartición, ni al titular de licencia.

    Primero hay que sacar el «a cargo».

!!! warning "Si hay una firma en curso"
    Si alguien está firmando justo en ese momento un documento de la repartición, GDI no deja poner ni sacar el «a cargo». Esperá unos minutos y probá de nuevo.

---

## Qué ve quien está a cargo

- En **Inicio** y en **Documentos › A mi firma**, los documentos del titular llevan la etiqueta **Por Juan Pérez · Secretaría de Hacienda**.
- En **Inicio** aparece un cartel: «Estás a cargo de Secretaría de Hacienda en reemplazo de Juan Pérez».
- Al firmar, el PDF sale con el sello del cargo de la repartición más **(A cargo)**. Si numera, el número lleva la sigla de esa repartición.
- En la caja **Firmantes** del documento se lee **en reemplazo de Juan Pérez**.
- Lo que firma por la repartición queda guardado en esa repartición, no en la suya.

Si María también tiene que firmar el mismo documento por su propia repartición, aparece **2 veces** en la lista de firmantes: una por Gobierno y otra por Hacienda. Firma primero una y después la otra.

Si la fecha **Hasta** ya pasó, el cartel lo avisa. Si la licencia terminó, avisale al administrador para que saque el «a cargo».

---

## Qué ve el titular de licencia

- En **Inicio** aparece un cartel: «Estás de licencia en Secretaría de Hacienda. Lo que te piden firmar lo firma María López».
- Puede abrir los documentos que pasaron a María.
- Si tiene [revisores de firma](revisor-de-firma.md), esos mismos revisores revisan lo que firma María en su lugar.

---

## Qué ven los demás

Al elegir firmantes, si alguien está de licencia, el buscador avisa: «Juan Pérez está de licencia. Firma en su lugar María López (Secretaría de Hacienda)». Se lo puede elegir igual: al guardar, el pedido le llega a María.
