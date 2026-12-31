REVISIÓN — Sol del Caribe (director de arte, 30 dic 2026)

## Ronda 1 · cambios pedidos
1. El hero del celu abría con la cara de una clienta del reel de testimonios (el corte del video empezaba un segundo antes del plato). Recortar cada toma para que solo haya platos y revisar el video cuadro por cuadro.
2. Las fotos de la tira de la carta salían deformadas (281 × 1276 px): falta `height:auto` en las imágenes.
3. En PC, la nota de Google (4,7 · 1.627) quedaba debajo del botón flotante de WhatsApp: subirla.
4. Corte duro entre la toma de dron y el respiro rojo: fundir los últimos 64 px de la toma con el rojo y subir el texto.
5. En el celu, el mapa se cargaba angosto dentro de la grilla: `min-width:0` en las columnas de la reserva.

## Ronda 2 · APROBADA
Los cinco cambios están aplicados y vistos en imagen.

Lo mejor: la página está hecha entera con su material (el rótulo iluminado de noche, sus platos, sus afiches) y el menú se abre como los carteles rojos que tienen en la calle. La reserva arma el WhatsApp con día, hora y personas, que es justo lo que hoy no tienen.

Comprobado:
- `chequeo.py`: ok, 0 errores; aviso único de precios sin publicar (anotado en diseno.md).
- Visto en celu (390 y 393 px) y en PC (1440 y 2560 px), en español y en inglés; menú abierto y mapa en el celu.
- 0 px de scroll horizontal, sin errores de consola, sin contenido invisible, ninguna foto repetida ni estirada.
- `admin.html`: datos de muestra, marcados.
- No hay web original para comparar: la demo se comparó con la ficha, la bio, las destacadas (solo los nombres) y los 12 posteos visibles.
- Errores anteriores: revisados, ninguno. La marca es el h1; sin texto blanco sobre claro; cada grupo de la carta con «te lo confirmamos por WhatsApp» porque no publican precios; selector EN/ES de tú; mapa con la dirección en texto oscuro; sin barra abajo; galería sin pies descriptivos; el sol del encabezado no se repite en el hero.
- Verdad: cada dato tiene su fuente en diseno.md. Queda a la vista que la toma de dron es de muestra.

Para Rama antes de mostrarla: confirmar el número de WhatsApp (los botones abren el 6036 9252, sin verificar).
