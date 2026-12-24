# Diseño — La Casa de Pucha (21 dic 2026)

**Dirección visual en una línea:** casa caribeña cálida: el rojo teja de sus techos, el verde del jardín y una serif con carácter; las fotos de las cabañas y del jardín mandan.

- **Tipografía:** Fraunces (títulos; el "Pucha" del hero va en cursiva, como guiño a la letra manuscrita de su logo) + Figtree (texto). Es el par de la tabla del estándar para "casa caribeña, colorida, cálida".
- **Color:** teja `#b4512c` (sus techos), verde jardín `#17301f` y `#1f3d2a`, crema `#fbf6ea`, arena `#f0e6cf` y un amarillo suave `#f3d9a4` para etiquetas sobre oscuro.
- **Idioma:** español de tú e inglés, con selector; abre en el idioma del teléfono.
- **Hero:** foto de la marca (jardín con dos cabañas y la hamaca, 1620 px) con zoom lento. No hay video: la marca no tiene clip público utilizable y las tomas de `biblioteca-web/` son de Bocas del Toro, no de Pedasí (mismo criterio que en Boquete, Roatán y Puerto Viejo). En PC el hero va partido (foto + panel verde con la marca) para que la foto no se estire; revisado a 2560 px sin fotos estiradas.
- **Tomas de Rama:** ninguna. Todo es material de la marca. La marca ya usa tomas de dron en Booking (la aérea de la sección "El lugar" es de ellos, 1919 px, con tope de 1920 px de ancho).

## Composición por sección
1. Hero (partido en PC; foto + bloque en celu): marca como h1 y un solo botón "Ver fechas".
2. Datos (F): 9,4 en Booking · 4,8 en Google · 9 años · 3 cabañas.
3. Fechas (bloque oscuro): llegada, salida, personas y cabaña; "Ver precio" abre WhatsApp con todo escrito.
4. Bungalow Familiar (C, carrusel de 6 fotos).
5. Cuádruple Clásica (C invertida, oscura, carrusel de 6 fotos).
6. Kalani (C mitad y mitad parejo, carrusel de 5 fotos cuadradas de Instagram).
7. El lugar (A): la aérea de la marca, texto abajo a la izquierda.
8. Afuera (D): 3 fotos del jardín sin pie + servicios en chips.
9. Respiro (E): su frase "Más que una estadía, una forma de vivir el paraíso".
10. Una casa de surf (C pareja): las medallas en la pared.
11. Dos noches e Isla Iguana (bloque de texto + tarjeta de precio, sin foto: falta foto propia de Isla Iguana).
12. Qué hay cerca (C invertida): foto de la playa y tabla de distancias.
13. Antes de llegar: 6 preguntas.
14. Cómo llegar: mapa de Google embebido y contacto en texto oscuro.
15. Cierre (C pareja sobre teja): su cartel de la entrada.

## Qué se hizo con cada fuga
1. **No tiene web y todo pasa por Booking:** una web propia donde "Ver precio" abre el WhatsApp de Pucha con fechas, personas y cabaña ya escritas. No se cobra ni se reserva en la página.
2. **El paquete de Isla Iguana y la Kalani solo existen en flyers:** cada uno tiene su sección, con texto que Google puede leer y botón de WhatsApp con el mensaje armado.
3. **Su historia no está contada:** sección "Una casa de surf" y el nombre de Booking ("Surf History") en la etiqueta del hero. Eventos `gtag`/`fbq` listos en cada salida a WhatsApp. Panel del dueño de muestra en `admin.html`.

## De dónde sale cada dato
- **Cabañas, camas, m² (46, 37), servicios, check-in/out, mascotas, niños, pago en efectivo, actividades y distancias:** su ficha de Booking (booking.com/hotel/pa/la-casa-de-pucha), leída el 21 dic 2026.
- **9,4 con 133 comentarios:** Booking, 21 dic 2026. **4,8 con 94 reseñas:** Google Maps (cazar.py), 21 dic 2026.
- **9 años, Kalani remodelada con cocina, frase del respiro y paquete de US$70 por persona (2 noches + tour + entrada a Isla Iguana, mínimo 3 y máximo 5 por cabaña):** sus posteos de Instagram del 17 sep al 2 oct 2026. El paquete era la promoción de aniversario de octubre: la demo lo dice y el botón pregunta "si sigue vigente". **Preguntarle si lo mantiene.**
- **"Desde US$62 la noche para dos":** HotelsCombined, 21 dic 2026 (Google mostraba US$70). No es una tarifa publicada por ella: **pedirle su tarifa más baja y reemplazar.**
- **Fotos:** 23 de su ficha de Booking (hasta 1919 px) y 5 del carrusel de Instagram del 17 sep 2026 (posteo DdZL7qIFFez, 1080 px, solo en el carrusel de la Kalani a media pantalla). Cada foto una sola vez.
- **Qué fotos son de qué cabaña:** Booking asocia fotos a "Bungalow Familiar" y a "Cuádruple Clásica (2 camas dobles)". Las de cocina, altillo y sala del lote de nov 2024 no traen cabaña asociada: se pusieron en el Bungalow Familiar porque son del mismo lote y muestran el mismo interior. **Confirmar con Pucha.**
- **Kalani:** el nombre y las fotos salen de Instagram. Booking lista una tercera unidad ("Cuádruple Clásica" con cocina, 1 cama doble y 1 doble grande, 37 m²) que probablemente sea la Kalani, pero no se pudo confirmar: la demo dice "camas y capacidad: te las confirmamos por WhatsApp". **Preguntar los nombres de las tres cabañas.**
- **"Una casa de surf":** el nombre en Booking es "Surf History & Tropical Stay", su logo es una surfista y las fotos muestran tablas y medallas. La demo no afirma de quién son ni qué títulos hay. **Pedirle la historia en dos líneas.**
- **WhatsApp +507 6672-1502:** flyer del 19 sep 2026 ("Reservas al 6672-1502" con ícono de WhatsApp), cartel de la entrada y Google Maps. **Correo:** puchasurf@gmail.com (posteo del 20 sep 2026).
- **Dirección:** solo "Pedasí, Los Santos" (Booking dice "Unnamed Road"); el mapa embebido ubica la ficha de Google. **Pedirle una referencia para llegar.**
- **No se usaron** las fotos de huéspedes y niños de su ficha de Booking.

## Números
chequeo.py: ok en celu y PC, español e inglés (0 px de desborde, sin invisibles, sin estiradas, sin consola). captura.py: scroll horizontal 0 en móvil y escritorio. 2560 px: ninguna foto mostrada por encima de su tamaño real.
