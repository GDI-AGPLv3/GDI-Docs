# Documentos relacionados

Al redactar un documento podés decir con qué documentos oficiales se relaciona. Por ejemplo: «este informe se relaciona con el DECRE-12/2026 y con la NOTA-40/2026». La relación es **informativa**: no vincula el documento a un expediente, no anula ni rectifica nada. Sirve para que quien lea un documento llegue a los otros con un clic.

!!! example "Ejemplo"
    En la Municipalidad del Futuro, Laura Méndez redacta el IF-25/2026-MUNDEV sobre la licitación de luminarias. Lo relaciona con el DECRE-12/2026-MUNDEV, que llamó a licitación, y con la NOTA-40/2026-MUNDEV, del proveedor. Cuando el informe queda firmado, cualquiera que abra el decreto ve «Relación desde: IF-25/2026-MUNDEV».

## Cómo relacionar un documento

![Ventana «Relacionar un documento oficial» con los resultados de una búsqueda](../capturas/relacionar-ventana.png)

![Caja «Relacionar documento» del editor con dos documentos sumados](../capturas/relacionar-caja.png)

Las relaciones se arman **solo mientras el documento está en edición**.

1. Abrí el borrador. En el panel de la derecha, abrí la caja **«Relacionar documento»** (arranca cerrada).
2. Buscá el documento oficial y elegilo en la ventana **«Relacionar un documento oficial»**.
3. Repetí para cada documento que quieras sumar. Para sacar uno, tocá la cruz de **«Quitar relación»**.
4. Tocá **Guardar**. Las relaciones quedan guardadas con el borrador.

| Regla | Detalle |
|-------|---------|
| **Solo documentos oficiales** | Se relaciona con documentos ya firmados. Un borrador o un documento en firma no se puede elegir |
| **Solo lo que podés abrir** | Solo podés elegir documentos que ves con tus permisos de siempre |
| **Tope** | Hasta **30** documentos relacionados por documento. Al llegar, la caja dice *«Llegaste al tope de 30 documentos.»* |
| **Sin repetidos** | Si elegís uno que ya está, el sistema avisa *«Ese documento ya está relacionado.»* |
| **Reservados y memos, no** | Un documento reservado o un memo no puede tener relaciones y tampoco se puede elegir como relacionado. En un reservado, la caja aparece gris, con el texto *«No disponible para reservados»*. En un memo, la caja no aparece |

!!! warning "Al mandar a firma, las relaciones quedan fijas"
    Desde que el documento se manda a firmar, ya no se agregan ni se quitan relaciones. Si hace falta cambiarlas, el documento tiene que volver a edición (por ejemplo, si un firmante lo rechaza).

## Dónde se ven las relaciones

![Documento firmado con la caja «Relación con:» y sus dos documentos](../capturas/relacionar-firmado.png)

![El otro documento, con «Vinculado a:» y «Relación desde:»](../capturas/relacionar-desde.png)

| Pantalla | Qué se ve |
|----------|-----------|
| **Previsualizar** (antes de «Comenzar proceso de firma») | La caja **«Relación con:»**, con la cantidad y el link a cada documento. Ver [Previsualizar documento](previsualizar-documento.md) |
| **Firma** | **«Relación con:»**: los documentos con los que se relaciona este |
| **Documento firmado** | **«Relación con:»** (los que eligió este documento) y **«Relación desde:»** (los documentos firmados que eligieron a este) |

El otro documento muestra la relación recién cuando el primero ya es oficial. Mientras el IF-25/2026 del ejemplo es borrador o está en firma, el DECRE-12/2026 no dice nada.

## Quién puede abrir los relacionados

**Si podés abrir un documento firmado, podés abrir todos sus relacionados**, de los dos lados («Relación con:» y «Relación desde:») y en cadena: si A se relaciona con B y B con C, quien abre A abre también B y C, con su PDF.

!!! info "Lo que se abre por estar relacionado no sale en el buscador"
    Un documento que solo podés abrir por estar relacionado no aparece en el buscador ni en el Asistente. Llegás a él desde el documento relacionado.

!!! note "Mientras el documento está en firma"
    El firmante ve el número y el resumen de cada relacionado. Si no lo puede abrir con sus permisos de siempre, lo ve con un candado hasta que el documento queda firmado.
