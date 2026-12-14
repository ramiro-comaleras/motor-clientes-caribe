# Diseño — Ride The Rainforest (14 dic 2026)

**Dirección visual en una línea:** establo en la selva frente al mar: verde selva oscuro, arena y cuero, con la foto mandando y el texto chico abajo a la izquierda.

- **Tipografía:** Zilla Slab (títulos, peso 500 a 600) + Karla (texto). El cartel del local está pintado a mano con letras gruesas y rectas sobre madera negra; una slab con serifas firmes da ese aire de rancho sin caer en la letra "western". Karla es limpia y se lee bien en el celu. Es un cambio respecto de la tabla del estándar (no hay fila para "rancho o caballos"): se justifica por el cartel.
- **Color:** verde selva `#10241b`, arena `#f5efe2`, cuero `#b4532a` (botones) y amarillo `#f1c768` (etiquetas sobre oscuro). Salen de sus fotos: selva, arena y monturas.
- **Idioma:** español de tú e inglés, con selector; abre en el idioma del teléfono.
- **Tomas de Rama:** no se usaron. Todas las de `biblioteca-web/` son de Bocas del Toro y esta marca está en Puerto Viejo (mismo criterio que en Roatán). El hero y el separador usan el video de la propia marca.

## Composición por sección
1. Hero (A): en el celu, clip vertical de 8 s del video de su portada (galope en la orilla); en PC, foto `hero-orilla.jpg` (2339 px) con zoom lento, porque el video es vertical de 1080 px y a pantalla completa se vería estirado. Marca como h1, bajada y un botón.
2. Datos (F): 8 caballos · 0 frenos · 2 años (edad mínima del paseo de niños) · 4,8 en Google.
3. Tour 1,5 h (C) y tour 2,5 h (C invertida, oscura).
4. Otros tours (D, tarjetas): pareja, montaña, niños. Debajo, clases y tours a medida.
5. Reserva (bloque propio, oscuro): armador que abre WhatsApp con el pedido escrito.
6. La manada (A, foto 2390 px) y sus 7 caballos con historia (D, tarjetas).
7. Respiro (E): la frase de su página About sobre las riendas de cuerda.
8. Tu primera vez (C) y Al agua con tu caballo (C invertida, con su video del río).
9. Galería (D): 4 fotos sin pie.
10. Preguntas, Cómo llegar (mapa de Google embebido y dirección en texto oscuro) y cierre (A) con su cartel.

## Qué se hizo con cada fuga
1. **Se paga sin fecha:** armador de reserva con tour, fecha, hora preferida, jinetes y experiencia; muestra el precio publicado y abre WhatsApp con el pedido ya escrito. No cobra nada.
2. **WhatsApp sin enlace y portada sin botón:** un botón en el hero, botón flotante de WhatsApp en toda la página y el número como enlace en Cómo llegar, todos con texto precargado.
3. **Solo inglés y sin medición:** español e inglés; los botones de WhatsApp disparan eventos `gtag` y `fbq` (quedan listos para cuando se conecten GA4 y el píxel). Panel del dueño de muestra en `admin.html`.

## De dónde sale cada dato
- **Precios, duraciones, variantes, seña y cancelación:** página "Book a Tour" y fichas de producto de ridetherainforest.com, leídas el 14 dic 2026. Los precios en efectivo son los que ellos ponen en el título de cada tour; los "online" son los del carrito (suman 13 % de IVA, lo dice su página).
- **Kiddie Ride:** solo publican US$45,20 online. El precio en efectivo no está publicado: la demo dice "te lo confirmamos por WhatsApp". **Pedírselo a la marca.**
- **Nado con el caballo (+US$40):** la web no aclara si es por jinete. La demo lo suma como "+US$40" sin multiplicar y lo avisa. **Pedírselo a la marca.**
- **Horarios:** no publican horarios de salida. El armador pide "hora que prefieres" (mañana, tarde, atardecer) y la marca confirma. **Pedírselos a la marca.**
- **Caballos, peso máximo, ruta, qué llevar:** páginas Our Horses, About y Book a Tour. La web dice "8 horses" y describe 7: la demo muestra los 7 con nombre.
- **4,8 y 166 reseñas:** Google Maps vía cazar.py, 14 dic 2026.
- **Teléfono y correo:** pie de su web. Instagram: enlace del pie de su web.

## De dónde sale cada foto y video
Todas de ridetherainforest.com (Squarespace, pedidas a 2500 px), 14 dic 2026. `hero-orilla` y `tour-largo`: ficha del tour de 2,5 h · `tour-playa-selva` y `primera-vez`: ficha del tour de 1,5 h · `tour-pareja`: ficha Private Couple · `tour-montana`: ficha Jungle Mountain · `tour-ninos`: ficha Kiddie Ride · `manada-playa` y `caballo-*`: página Our Horses · `nado-rio` y `cierre-familia`: portada · `establo`: About · `camino-playa`: Book a Tour · `cartel`: Contact Us · `hero-vertical.mp4` (segundos 8 a 16) y `rio.mp4` (segundos 19 a 28): video de 45 s de su portada, sin audio.
No se usaron fotos de Instagram: los 6 posteos más nuevos son portadas de reels y una sesión de fotos de una visitante (no es material de la marca). Fotos sin usar de la web: vaca y cabra del tour de montaña (653 y 720 px, no muestran la cabalgata), "Tips" y "Holding a spot".

## Números (14 dic 2026)
- chequeo.py: `ok: true` en celu y PC, español e inglés. Aviso único: precios sin publicar (Kiddie Ride en efectivo), anotado arriba.
- captura.py: celu 0 px de desborde, 0 errores de consola, 0 invisibles; PC igual. Sin fotos pixeladas.
- Revisado también a 393 y 2560 px.
