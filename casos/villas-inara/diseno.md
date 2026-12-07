# Diseño · Villas Inara Puerto Viejo (7 dic 2026)

**Dirección visual:** verde selva oscuro (#1f3a33) con crema y el turquesa de su logo y su piscina; la casa con piscina manda, con la tarifa y la reserva directa a la vista.

**Tipografía:** Fraunces 400 (títulos) + Figtree (texto). Tabla de estandar-rama: "casa caribeña, colorida, cálida" → Fraunces + Figtree. Fraunces es una serif firme (se lee sobre video, como pide calidad-minima-demo); su logo es redondeado y Figtree acompaña.

**Idioma:** tú (Costa Rica), nunca voseo. Bilingüe ES/EN con selector (su web tiene versión en inglés); arranca en inglés si el navegador no está en español.

## Hero
- Escritorio: su foto con dron (galería de su web, 1600×900) con zoom lento 3 s → toma de Rama `selva-sobre-arrecife-cenital` (6 s). 8,6 s, 2,4 MB.
- Celu: su fachada con la piscina de día (1200×1600) con zoom lento 3 s → toma de Rama `red-frog-bahia-aerea-alta` vertical (6 s). 8,6 s, 1,9 MB.
- "Tu villa en el Caribe", abajo a la izquierda.

## Secciones y composición
1. Hero · A (video).
2. Como en casa, con piscina · C · piscina (1200 px) + lo que incluye.
3. Hecho para descansar · D · habitación, círculo de Inara, cargador eléctrico.
4. Donde la selva toca el mar · B · video de Rama `red-frog-costa-palmeras-seguimiento`.
5. Todo el Caribe Sur, cerca · C invertida · las villas de noche (1600 px) + lugares de su página de ubicación.
6. Respiro · E · su frase de la web.
7. Elige tu villa · C · patio (1200 px) + tarifas + formulario que arma el WhatsApp + enlace a su motor.
8. Notas · F · 4,8 Google (42), 9,4 Booking, 3 villas.
9. Cierre · B · video de Rama `bocas-atardecer-aerea-alta` + WhatsApp.
Composiciones: A C D B C E C F B → 6 distintas, ninguna seguida. Las tomas de Rama son de Bocas del Toro: ningún texto dice que muestran Puerto Viejo.

## Fugas tapadas
1. Anuncios en Meta sin píxel → comentario en el head para el píxel + su GA4; cada consulta por WhatsApp dispara `Contact` y cada ida al motor `InitiateCheckout` (así Meta optimiza por reservas y se puede reimpactar a quien no reservó).
2. Web mínima que no vende el lugar → recorrido tipo revista con sus mejores fotos (dron, noche, piscina) y las tomas de Rama; tarifa y botón de reserva siempre a la vista; barra fija WhatsApp · Reservar en el celu.
3. Dependencia de Booking y del WhatsApp manual → "Reserva directa · mejor precio aquí" con su tarifa, enlace a su propio motor (HotelLink) y WhatsApp con villa y fechas precargadas ("desde su página").

## De dónde sale cada dato
- Tarifas CRC 40.000 (Villa 1 y 2, 2 adultos) y CRC 80.000 (Villa 3, 4 adultos), impuestos incluidos: su motor /es/reservas para el 13 dic 2026, visto el 7 dic.
- Capacidades (2-4 y 5-9 personas), planta baja/alta, servicios (A/C, cocina, TV IPTV + wifi, agua caliente, ropa de cama y paños, parqueo, terraza, piscina compartida, cargador eléctrico): sus anuncios en la Biblioteca de anuncios de Meta (7 dic) y sus posteos de Instagram.
- Lugares cercanos: su página /es/ubicacion. Dirección y teléfono: su web y Google Maps.
- 4,8 · 42 reseñas: Google Maps (cazar.py, 7 dic). 9,4: Booking (6 comentarios, 7 dic).
- Fotos: galería de su web (s3-cdn.hotellinksolutions.com, originales de 1200-1600 px). Tomas aéreas: biblioteca-web/ de Rama.
- Falta de la marca: fotos de las villas por dentro en alta (solo hay una habitación a 1250 px), video con dron en 4K. Es lo que vende Rama.
- WhatsApp: +506 8516 9690 (el número de sus anuncios con botón de WhatsApp).

## Números (ronda 2)
393 y 1440: scroll horizontal 0, sin errores de consola, sin invisibles, 0 fotos pixeladas o chicas. 2560: la foto más grande se muestra a 1080 px sobre un original de 1200.
