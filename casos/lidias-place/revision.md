# Revisión · Lidia's Place (director de arte, 30 dic 2026)

## Ronda 1 · cambios pedidos
1. En celu y en PC el «Reservar» amarillo del encabezado aparecía desde la primera pantalla y en celu tapaba el nombre: la primera pantalla lleva un solo botón. Que aparezca al bajar y solo en PC; en celu, sin nombre al lado del logo.
2. En PC, «ES/EN» y «Menú» en blanco quedaban sobre el cielo claro de la toma aérea de la tercera columna y no se leían: degradado corto arriba del hero.
3. El «30 años» de los datos salía partido (el 30 chico y «años» grande) y las etiquetas de «lo que más nombran» tenían doble borde.
4. En la columna de Lidia del tríptico, el primer plano de su cara quedaba debajo del nombre: usar solo planos medios, con la cara arriba y el texto sobre la blusa.
5. Las fotos se estiraban a lo alto en el celu (alto fijo de 1280 px) y en la cinta los separadores salían dobles al cortar de renglón.

## Ronda 2 · APROBADA
Lo mejor: la primera pantalla es Lidia, su comida y su pueblo, con su propio material y a su tamaño real; y la página entera usa los tres colores de su logo, así que se siente de ellos y no una plantilla.

Comprobado:
- `chequeo.py`: ok, 0 errores; aviso único de precios sin publicar, anotado en diseno.md.
- Visto en celu (390 y 393 px) y en PC (1440 y 2560 px), en español y en inglés: 0 px de desborde en las cuatro combinaciones, sin contenido invisible, ninguna foto por encima de su tamaño real.
- Recorrido completo en celu y en PC: ninguna composición se repite seguida; el separador se funde con el respiro; texto blanco siempre sobre fondo oscuro.
- `admin.html` enlazado, con la barra de datos de muestra.
- Errores anteriores (estándar, sección 9): revisados, ninguno. La marca es el h1, hay selector ES/EN, mapa, tú y no voseo, sin barra fija, sin pies descriptivos en las fotos, cada foto una sola vez.
- Verdad: cada dato tiene su fuente en diseno.md. Pendiente que no es de diseño: el WhatsApp abre el fijo 2750 0598, sin verificar.
- Contra «la web original»: no tienen. La demo incluye lo que publican en Instagram y lo que dicen Google y la prensa; quedan afuera, a propósito, los posteos de terceros.
