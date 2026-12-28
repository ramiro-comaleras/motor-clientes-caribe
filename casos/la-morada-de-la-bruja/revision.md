# Revisión de arte — La Morada de la Bruja (28 dic 2026)

Mirado en imagen: página completa y recorrido en celu (390 px) y PC (1440 px), primera pantalla a 2560 px, español e inglés. No hay web anterior con la que comparar: se comparó contra sus 4 anuncios de Airbnb, y la demo trae las cuatro casas con su capacidad, camas, baños y servicios.

## Ronda 1: CAMBIOS
1. La foto de noche del cierre figuraba dos veces (PC y celu) → recorte vertical propio para el celu.
2. La casilla "Quiero saber del transporte y las excursiones" heredaba el estilo de los campos y se veía como un cuadro vacío → casilla normal con el color de la marca.
3. El pie salía con un azul de otra demo → berenjena de la marca.
4. En PC, la foto del mural cortaba el nombre "La Morada de la Bruja" → encuadre corrido a la derecha.
5. La foto del cierre (1440 px) se estiraba en pantallas anchas → tope de 1440 px.

## Ronda 2: APROBADA
- chequeo.py: ok, 0 errores, 0 avisos; 0 px de desborde en celu y PC, en ES y EN; sin errores de consola ni contenido invisible tras el scroll.
- Marca protagonista: "La Morada de la Bruja" como h1 (90 px en PC), texto en el tercio de abajo, un solo botón en la primera pantalla.
- Composiciones alternadas: hero pleno, datos, mitad, mitad invertida oscura, tarjetas, reseña, formulario, mitad, galería, preguntas, mapa, cierre pleno.
- Cada casa con su carrusel (flechas, deslizar y contador); probado: avanza y cuenta "2 / 5".
- Formulario probado: Casa Roja, 5 huéspedes, 5 al 8 de marzo, con excursiones → "La Casa Roja · 5 huéspedes · 3 noches" y mensaje completo a wa.me/50765280679, en español y en inglés. El cupo de huéspedes cambia con la casa.
- Fotos: todas de la marca, cada una una sola vez, ninguna pixelada. A 2560 px el hero queda en 1920 px (más el 8 % del zoom lento).
- admin.html generado con datos de muestra.

## Queda anotado (no frena)
- Sin video ni toma de dron en el hero: no hay clip de la marca ni tomas de Rama en Portobelo. Es el complemento natural para ofrecer.
- Sin precios: la marca no publica precio directo.
- Los campos de fecha muestran el formato del teléfono de cada visitante.
