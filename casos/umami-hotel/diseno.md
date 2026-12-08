# Diseño · Umami Hotel Garden Spa (8 dic 2026)

**Dirección visual:** crema (#f6f2ea) y verde-petróleo oscuro (#1f2b2a, el de la piscina de noche) con botones en coral tostado (#b5653f): su web habla de "decoración blanca con acabados en coral y madera". Mandan sus fotos profesionales: piscina, suites, restaurante.

**Tipografía:** Fraunces 400 (títulos) + Jost (texto). Serif firme que se lee sobre video (calidad-mínima) con un aire cálido de hotel boutique; Jost geométrica limpia como el "UMAMI" de su logo (el nombre va en mayúsculas espaciadas y "Hotel Garden Spa" en itálica, como su firma). Distinta de las dos anteriores de la cola (DM Serif + Figtree, Playfair + Jost).

**Idioma:** su web es ES/EN con selector. La demo va ES con tú (Costa Rica, nunca voseo) + EN; arranca en inglés si el navegador no está en español. El motor de reservas se abre en el idioma elegido (lang=ES/EN en la URL de SimpleBooking; hoy abre siempre en inglés).

## Hero
- Escritorio: su foto de la piscina de noche (Slidehome1, 1920 px) con zoom lento 2,4 s → toma de Rama `red-frog-costa-palmeras-seguimiento` (6 s). 7,8 s, 2,3 MB.
- Celu: la misma foto recortada en vertical → la misma toma en vertical. 7,8 s, 1,8 MB.
- "Un pequeño tesoro en Puerto Viejo" (su frase de la página Rooms), bajada con spa, piscina, restaurante, centro del pueblo y 5 minutos de la playa (su web). Botón: "Ver disponibilidad" → su motor.

## Secciones y composición
1. Hero · A (video).
2. Blanco, coral y madera · C · suite (1920 px) + las 5 unidades y lo que incluyen (página Rooms).
3. Otro ritmo · B · `red-frog-orilla-cenital` ("A slower rhythm" es un caption de su IG).
4. Agua turquesa entre plantas · D · piscina cenital, piscina al atardecer, jardín de noche.
5. Umami Spa · E · los 7 tratamientos de su web, sin foto (la única foto del spa en su web parece de banco: no se usó). Falta foto del spa: pedírsela.
6. Mar & Sal · C invertida · restaurante + tours que organiza el hotel.
7. Huéspedes que vuelven · F · 4,6 y 471 en Google, 9,0 en Booking.
8. Elige tus fechas · C · fachada con piscina + su motor como botón principal y WhatsApp.
9. Cierre · B · `playa-palmeras-botes-revelado` + "Reservar directo".
Composiciones: A, C, B, D, E, C, F, C, B (nunca dos iguales seguidas, 6 tipos). Las tomas de Rama son de Bocas del Toro: ningún texto dice que muestran Puerto Viejo (el cierre dice "Te esperamos en Puerto Viejo" como saludo).

## Fugas tapadas
1. IG de 40 mil sin camino a la reserva y botón grande "CONTACT US" → el motor que ya tienen es el botón principal en el hero, la cabecera, la barra del celu, la sección de reserva y el cierre, en el idioma del visitante. IG enlazado en el pie.
2. Sin GA4 ni GTM → lugar marcado para GA4 y eventos listos: clic al motor = InitiateCheckout (píxel) / ir_al_motor (GA4); WhatsApp = Contact / consulta_whatsapp.
3. Web vieja, idiomas mezclados, errores y sello de 2019 → textos revisados en ES y EN, sin sellos viejos, video arriba.

## De dónde sale cada dato
- Unidades (Suite con bañera; Sandal, Caribbean y Two Oceans para 2–3 con terraza; apartamento de 2 habitaciones hasta 4), A/C, wifi, minibar, caja fuerte, recepción 24 h, limpieza diaria, sin estadía mínima, "a 5 minutos de la playa", "un pequeño tesoro en Puerto Viejo": su web (rooms.html y lang/es.json, lang/en.json), 8 dic 2026.
- Mar & Sal (cocina internacional, vinos, almuerzo en la piscina, cóctel en la terraza), tratamientos del spa, tours (canopy, Jungle Adventure, snorkel en Cahuita): su web.
- 4,6 y 471: cazar.py (7 dic). 9,0: ficha de Booking (8 dic). No se pusieron reseñas textuales (no se leyeron una por una).
- WhatsApp +506 8735 4617, correo: su web. Teléfono +506 2750 3200: Google Maps. Calle 219A: su motor de reservas.
- Fotos: su web (img/, originales de 1250 a 1920 px). Tomas aéreas: biblioteca-web/ de Rama.
- No se puso "Adults Only" (lo dice Booking, no su web): pregunta para la llamada.

## Números (ronda 1)
393 y 1440: scroll horizontal 0, sin errores de consola, sin invisibles, 0 fotos pixeladas o chicas. 2560: ninguna foto más grande que su original (máx. 0,86×).
