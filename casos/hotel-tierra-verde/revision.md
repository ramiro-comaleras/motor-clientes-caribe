# Revisión · director de arte · Hotel Tierra Verde (7 dic 2026)

Ronda 1 de 2. Recorrido completo en 393, 1440 y 2560 px (recorrido/movil-393.jpg, recorrido/escritorio-1440.jpg, recorrido/escritorio-2560.jpg).

Medido con Playwright:
- Scroll horizontal: 0 en los tres anchos. Errores de consola: 0. Contenido invisible tras el scroll: 0.
- Títulos: hero 44 / 63 / 64 px; secciones 36 / 49 / 52 px. Bloques de texto en el tercio inferior (61–87 % del alto) y a 39 % del ancho en 1440 (22 % en 2560).
- Fotos estiradas: solo la del hero (1,02× en 1440, 1,8× en 2560). Las demás se muestran a su tamaño real o menos.

Mirada:
- La imagen manda en todas las pantallas; el texto queda en un rincón tranquilo y el edificio libre a la derecha.
- Ninguna composición se repite seguida (A, reserva, B, D, C, A, C inv., E, D, F, A).
- Degradados escalonados solo abajo (tope 0,72) y transiciones de 48–72 px: sin escalones.
- Caveat a 500/600 se lee bien en títulos; los textos chicos van en Figtree.
- Celu: barra fija WhatsApp + Reservar, carruseles con scroll-snap, el hero muestra el edificio.

Veredicto: APROBADA. Única excepción: el hero en 2560 se ve blando (foto de 1536 px de su web, la pidió Rama); anotado en diseno.md.


## Ronda de ajustes de Rama · 8 dic 2026

Pedido de Rama tras revisar desde el celu. Qué cambió:
- "Consultar" pasó a "Ver habitaciones y casas" y lleva a una sección nueva con 4 tarjetas (suites del edificio, suite del último piso, casitas, Garden House), cada una con carrusel de fotos, descripción de su web y botón "Ver precio".
- Precio: "Desde US$110 la noche" (tarifa más baja publicada en Booking para 2 adultos, enero 2027). Por habitación: "Tarifa según fecha".
- Servicios (piscina, playa privada y alquiler de equipo, desayuno opcional, Wi-Fi, traslado del aeropuerto, excursiones, cocina compartida y bar, jardines/hamacas, juegos y cuna gratis 0–4) + check-in 14:00–18:00, check-out 8:00–11:00, silencio 21:00–8:00, sin mascotas. Fuente: hoteltierraverde.com y Booking.com, 8 dic 2026.
- Puntos cercanos con distancias + botón a Google Maps.
- No se pudo verificar: lavandería y atención 24 h (Rama las mencionó; no aparecen en su web ni en Booking) — no se incluyeron. La asignación de fotos a cada tipo de habitación se infirió de Booking: confirmar con el hotel.

Revisión director de arte (393, 1440 y 2560 px, en ES): sin scroll horizontal, sin errores de consola, sin fotos rotas. Única foto estirada: la del hero en 2560 px donde Rama ya la había aprobado (Divers, Tierra Verde). Aprobada en la primera ronda.

## Revisión del 9 dic 2026 (puesta al día de Bocas)
APROBADA.
- `scripts/chequeo.py`: True | errores: 0 | avisos: ninguno
- Visto en celu (393 px) y en PC (1440 px), recorrido completo en español; el chequeo pasó además las dos pantallas en inglés. `admin.html` visto en celu y PC: la barra «Datos de muestra» está siempre a la vista.
- Errores anteriores (estandar-rama.md, sección 9): revisados. Ver diseno.md, «9 dic 2026 · puesta al día», para lo que se arregló en esta demo.
- Lo mejor del cambio: la página ahora se mueve (entrada del hero, revelados, barra de avance) y el dueño tiene su panel con el ejemplo de métricas.
