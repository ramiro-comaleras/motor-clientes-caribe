# Diseño · Hotel Tierra Verde (7 dic 2026)

## Dirección
Arranca como su web actual, como pidió Rama: la foto del edificio turquesa entre palmeras, con su tipografía (Caveat para el nombre, Amatic SC para "Serendipity of Bocas"), y la foto se mueve en loop lento (zoom 1 → 1,09 con un paneo leve, 22 s ida y vuelta) para que se sienta como un video. Abajo, playas grandes de Bocas con tomas de Rama y el hotel con sus fotos, cada sección con su texto.

Colores sacados del lugar: verde selva #1d3a2c (fondos y degradado), turquesa #2f8f8a (el edificio; sección respiro), teja #b4552f (el techo; botón principal), crema y arena.

## Tipografía (decisión con excepción)
- Títulos: **Caveat** 500/600 (la del hero de su web, medida: Caveat 400, ~93 px). Subí el peso a 500/600 para que se lea mejor (en Divers Rama marcó letras finas que no se leían).
- Lema del hero: **Amatic SC** 700, solo en "Serendipity of Bocas". Es una tercera familia: el estándar pide 2 como máximo, pero Rama pidió explícitamente la tipografía del hero, así que va solo ahí.
- Texto, etiquetas, listas y botones: **Figtree** (limpia; Caveat en textos chicos no se lee).
- Título del hero a 64 px como máximo (su web usa ~93 px; el estándar manda ≤ 64).

## Composición por sección
1. A · Hero: foto de su web, texto abajo a la izquierda (el edificio queda libre a la derecha), botón "Reserva directo".
2. Banda de reserva: fechas + huéspedes + alojamiento → WhatsApp con texto precargado.
3. B · Video de Rama: Cayos Zapatilla, "Las playas de Bocas".
4. D · Galería de playas (tomas de Rama): Red Frog, palmeras y botes, selva sobre el arrecife.
5. C · Edificio principal (balcón corrido) con lista de suites.
6. A · Video de Rama: Red Frog (costa con palmeras), botón de excursiones por WhatsApp.
7. C invertida · Casitas y The Garden House con lista.
8. E · Respiro turquesa: "A minutos de Bocas Town" (taxis acuáticos frente al hotel).
9. D clara · Galería del hotel: piscina, jardín de noche, suite.
10. F · Datos: 8,4 Booking (291), 4,5 Google (104), 8 suites + 2 casitas + The Garden House.
11. A · Cierre: video de Rama del bote al atardecer, "Reserva directo".
Seis composiciones distintas, ninguna repetida seguida.

## Cómo tapa las fugas
1. OTAs primero → no hay logos de Booking ni Airbnb; el botón principal es "Reserva directo" (hero, cabecera, barra del celu, cierre).
2. Jotform sin fechas → formulario de fechas arriba que arma el mensaje y abre WhatsApp. (Con el hotel: motor con disponibilidad y pago.)
3. WhatsApp sin link y dos números → un solo número, botón wa.me con texto precargado; cada toque llama a medir() para el píxel de Meta y GA4 (hueco marcado en el head).

## Fuentes
- Fotos del hotel: su web hoteltierraverde.com (Google Sites), bajadas el 7 dic y servidas desde la demo porque las URLs de Google vencen: hotel-entre-palmeras.jpg (1536×1024), balcon-corrido.jpg, jardin-de-noche.jpg, casita-porche.jpg, piscina.jpg, suite-azul.jpg.
- Playas: tomas de Rama de biblioteca-web/ (cayos-zapatilla, red-frog-costa-palmeras, red-frog-orilla-cenital, playa-palmeras-botes, selva-sobre-arrecife, bocas-bote-atardecer). Los epígrafes nombran solo el lugar que dice el nombre de la toma; no digo que sean playas de Carenero.
- Datos: ficha.md y radiografia.md (Booking 8,4 · 291; Google 4,5 · 104; 8 suites, casitas, Garden House, piscina, jardines, desayuno opcional, equipo de playa, excursiones con guías, taxis acuáticos frente al hotel).
- WhatsApp: +507 6423 4929 (el de la portada). El +1 905 706 1164 de la página de reserva y de Google Maps queda afuera: preguntar en la llamada cuál es el bueno.

## Excepción a revisar con Rama
- La foto del hero mide 1536 px y es la más grande que da su web. En 1440 se estira 1,02× (nada), pero en 2560 se estira 1,8× y se ve blanda. Rama pidió esa foto; la solución de verdad es pedirle al hotel el original o filmarla con dron.

## Falta
- Precios: no aparecen (Google Maps muestra "$304" sin habitación ni fecha); no puse ninguno.
- Fotos de la Garden House por dentro y de la suite del último piso: pedírselas a la marca.


## Ronda de ajustes de Rama · 8 dic 2026

Pedido de Rama tras revisar desde el celu. Qué cambió:
- "Consultar" pasó a "Ver habitaciones y casas" y lleva a una sección nueva con 4 tarjetas (suites del edificio, suite del último piso, casitas, Garden House), cada una con carrusel de fotos, descripción de su web y botón "Ver precio".
- Precio: "Desde US$110 la noche" (tarifa más baja publicada en Booking para 2 adultos, enero 2027). Por habitación: "Tarifa según fecha".
- Servicios (piscina, playa privada y alquiler de equipo, desayuno opcional, Wi-Fi, traslado del aeropuerto, excursiones, cocina compartida y bar, jardines/hamacas, juegos y cuna gratis 0–4) + check-in 14:00–18:00, check-out 8:00–11:00, silencio 21:00–8:00, sin mascotas. Fuente: hoteltierraverde.com y Booking.com, 8 dic 2026.
- Puntos cercanos con distancias + botón a Google Maps.
- No se pudo verificar: lavandería y atención 24 h (Rama las mencionó; no aparecen en su web ni en Booking) — no se incluyeron. La asignación de fotos a cada tipo de habitación se infirió de Booking: confirmar con el hotel.

Revisado por director de arte (393, 1440 y 2560 px, en ES): sin scroll horizontal, sin errores de consola, sin fotos rotas. Única foto estirada: la del hero en 2560 px donde Rama ya la había aprobado (Divers, Tierra Verde). Aprobada en la primera ronda.

## 9 dic 2026 · puesta al día
- **Arreglo:** en el celu en español la página se corría 163 px de costado (un `span:last-child` con `nowrap` agarraba «Restaurantes del sendero…»). En inglés no pasaba, por eso no se vio antes. Ahora 0 px en los dos idiomas.
- **Cómo llegar:** mapa de Google embebido; «se llega en bote» sale de su propia lista de cercanía (Bocas Town a minutos en taxi acuático).
- **Instagram:** @hoteltierraverdebocas tiene 227 seguidores, 8 publicaciones y el último posteo es del 15 nov 2023 (embed público, 9 dic 2026). Sus 7 fotos son de 2023 y de paisaje; no suman a lo que ya hay de su web y de Booking.
- **Movimiento:** `scripts/animar.py`. **Panel del dueño:** `admin.html` con datos de muestra marcados (títulos del panel en Figtree: la manuscrita de la marca no sirve para cifras).

## 31 dic 2026 · cobro de prueba (seña en línea)
Pedido de Rama (30 dic): los hoteles y hostels de Bocas quieren cobrar desde su web. Detalle de pasarelas en `fabrica/cobro-online.md`.
- **Qué cambió:** la banda de fechas ahora se llama «Reserva tu estadía» y su botón principal es «Ver precio y reservar». Abre una hoja de 3 pasos: tu estadía (noches × tarifa, seña hoy, resto al llegar, nombre y correo), pago de la seña (tarjeta o Yappy) y reserva confirmada con código. La consulta por WhatsApp sigue como segunda opción debajo del botón.
- **Es una prueba:** franja «Demo · cobro de prueba, no se cobra nada» siempre a la vista. No hay campos de tarjeta: se muestra una tarjeta de prueba ya cargada, para que nadie escriba una real. Nombre y correo no se envían a ningún lado. La confirmación no abre WhatsApp, para que al hotel no le llegue un «ya pagué» falso.
- **Cifras de ejemplo, marcadas en la hoja:** US$110 la noche para cualquier alojamiento (es la única tarifa publicada que tenemos: la más baja de Booking, 2 adultos, enero 2027) y seña del 30 % (elegida por nosotros; el hotel define la suya). Son las constantes `TARIFA` y `SENA` del script.
- **Eventos de medición nuevos:** `reserva-ver-precio`, `reserva-paso-2`, `reserva-sena-pagada`.
- **De paso:** en escritorio el formulario cortaba las fechas y el nombre del alojamiento; se ensanchó y el botón quedó alineado con los campos.
- **Revisado** en 393 y 1440 px, en español e inglés: `chequeo.py` da `ok true`, sin desborde ni errores de consola.
- **Falta para que sea real:** tarifas por alojamiento y temporada, porcentaje de seña y política de cancelación del hotel; cuenta del hotel en la pasarela; y saber dónde llevan hoy el calendario (Booking, Airbnb u otro) para no vender dos veces la misma noche.
