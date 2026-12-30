# Archivos revisados por el antivirus

Los archivos que cargás en documentos y trámites pasan por un **antivirus** antes de guardarse: un PDF que importás, un adjunto de un documento (PDF, Word, Excel, imágenes) o lo que manda un vecino desde un trámite a distancia. Si el archivo trae un virus conocido, **no entra**. Así nadie del municipio baja un archivo infectado desde GDI.

No tenés que hacer nada: la revisión es automática y tarda menos de un segundo en un archivo común. Un PDF muy grande puede tardar unos segundos más.

!!! example "Ejemplo"
    En la **Municipalidad del Futuro**, Juan Pérez, de Compras, adjunta a una nota un Excel que le llegó por mail. El Excel trae un virus conocido. GDI no lo guarda y le avisa en la pantalla. María, que iba a abrir la nota, nunca recibe ese archivo.

---

## Qué revisa

- El archivo que subís, sea del tipo que sea.
- **Lo que un PDF trae adentro.** Un PDF puede llevar otros archivos adjuntos dentro. GDI los revisa uno por uno. Si uno tiene virus, se rechaza el PDF entero.

---

## Qué mensajes podés ver

| Mensaje | Qué pasó | Qué hacer |
|---|---|---|
| *«El archivo tiene un virus (nombre). No se cargó.»* | El antivirus encontró un virus conocido. El archivo no se guardó | No lo vuelvas a subir. Avisale a Sistemas del municipio: la PC o el mail de donde salió puede estar infectado |
| *«El PDF tiene clave para abrirlo y no lo podemos revisar. Guardalo sin clave y subilo de nuevo.»* | El PDF pide una clave para abrirse. Así el antivirus no puede ver lo que tiene adentro | Abrilo con su clave, guardalo sin clave (o imprimilo como PDF) y subilo de nuevo |
| *«No pudimos revisar todo el contenido del archivo (trae demasiados archivos adentro o alguno no se puede leer). No se cargó.»* | El PDF trae demasiados archivos adentro, o alguno está dañado y no se puede leer | Sacale los adjuntos que no hacen falta, o subí esos archivos por separado |
| *«No pudimos revisar el archivo. Probá en unos minutos.»* | El antivirus no estaba disponible en ese momento. El archivo no se guardó sin revisar | Esperá unos minutos y subilo de nuevo. No se perdió nada |

!!! note "Un PDF con clave solo para editar sí entra"
    Algunos PDF se abren sin pedir clave, pero tienen una clave para no dejarlos editar o imprimir. Esos se revisan normalmente y entran.

---

## Límites

- El antivirus reconoce los virus **conocidos**. Su lista se actualiza sola varias veces por día.
- No revisa la foto de perfil ni las imágenes que pegás dentro del texto de un documento.
- Además del antivirus, GDI le saca a cada PDF el contenido activo (por ejemplo, programas escondidos que se ejecutan al abrirlo). Así también se frena lo que todavía no está en la lista.
