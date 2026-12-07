RADIOGRAFÍA — Hotel Tierra Verde (Isla Carenero, Bocas del Toro)
Medido el 7 dic 2026, 02:45–03:00 UTC (6 dic, 21:45–22:00 en Panamá).

Cómo la encuentran: Booking.com (291 reseñas), Airbnb, Google Maps (4,5 · 104 reseñas), metabuscadores (Kayak, Momondo) y guías (Fodor's). Instagram @hoteltierraverdebocas enlazado desde la web. Anuncios de Meta: ninguno activo.
Reserva: formulario + OTAs. En la portada lo primero son los logos de Airbnb y Booking.com; "Book Directly with us!" aparece recién bajando (y ≈ 923 px en móvil) y lleva a /home/booking, un Jotform gratuito ("Booking Request", con la franja "Cree su propio Jotform") sin disponibilidad ni pago · toques hasta reservar directo: bajar + 1 toque + llenar formulario y esperar respuesta por mail; nunca se confirma fecha ni se paga en el momento (reserva-movil.png).
OTAs: Booking: 8,4 con 291 reseñas, ubicación 9,3, pareja 9,5 (booking.png) · precio en Booking vs. directo: no se pudo verificar el de Booking (no mostró tarifas al navegador automático); directo: no hay precio a la vista antes de mandar el formulario · Airbnb: perfil de anfitrión "Jason", 4,4 con 10 reseñas, 4 años como anfitrión (airbnb-perfil-anfitrion.png) · TripAdvisor y Expedia: no se pudo verificar.
Instagram: no se pudo verificar nada (seguidores, link en bio, destacadas, último posteo, material aéreo): Instagram mandó al login al navegador automático (instagram-pide-login.png). Pendiente para Rama: mirarlo desde su celu antes del primer toque.
WhatsApp: sin link. El número está como texto, sin wa.me ni texto precargado (pixeles.json: 0 links). Y hay dos números distintos: portada +507 6423 4929; página de reserva "For Reservations WhatApp +1 905 706 1164" (canadiense, igual al de Google Maps).
Idiomas: web en inglés (html marcado "es", pero los textos están en inglés) · Instagram: no se pudo verificar.
Medición: píxel de Meta no · GA4 no · GTM no (pixeles.json del buscador, 6 dic; hoy la web cortó la conexión a pixeles.py, la página de reserva sí cargó).
Anuncios: 0 activos en la Biblioteca de anuncios de Meta buscando "Hotel Tierra Verde", contados el 7 dic 2026 02:48 UTC (biblioteca-anuncios-meta.png). Google: no revisado.

Quién decide: Jason y su esposa, dueños. En el perfil de Airbnb que enlaza su propia web: "My wife and I have recently acquired the property". Apellido: no aparece. Edgar es el encargado (property manager), nombrado en reseñas de Airbnb (feb 2026) y de Booking. El correo info@ de Hunter no es confiable (fuentes de otro "Tierra Verde").

Fugas (máx. 3, de más a menos plata perdida, cada una con su dato):
1. [comprobada] La web empuja a las OTAs: los botones de Airbnb y Booking.com van antes que la reserva directa, así que quien entra a la web propia termina pagando por la OTA (comisión típica de 15 % o más).
2. [comprobada] La "reserva directa" es un Jotform gratuito sin disponibilidad ni pago: el huésped no confirma nada en el momento y queda esperando un mail a una casilla de Gmail. El que tiene apuro reserva en Booking, que confirma al instante.
3. [comprobada] WhatsApp sin link y con dos números distintos (+507 y +1 canadiense), y cero medición (sin píxel ni GA4): pierden consultas en el camino y no pueden saber cuántas.

Qué le vendemos primero: web con reserva directa (motor con disponibilidad y pago en lugar del Jotform), con botón de WhatsApp de verdad. El agente de WhatsApp va de segunda; el dron, después (frente al agua en Carenero, con muelle y pileta).
Prioridad: A (depende de OTAs y pierde reservas hoy).

Para la llamada (con Jason):
- ¿Qué parte de las reservas les entra por Booking y Airbnb, y cuánto les queda después de la comisión?
- Cuando alguien manda el formulario de la web, ¿cuánto tardan en contestarle y cuántos terminan reservando?
- ¿Cuál es el WhatsApp bueno para reservas, el de Panamá o el de Canadá?
Frase: "Tienen 8,4 en Booking con 291 reseñas, pero el que entra a su web ve primero los botones de Airbnb y Booking, y el 'Book Directly' es un formulario sin fechas ni pago. Ahí se les va la comisión."

## Nota para el arquitecto
Las preferencias de diseño de Rama están en ficha.md (hero igual al actual: foto del edificio entre palmeras, Caveat + Amatic SC, en loop lento tipo video; abajo, imágenes grandes de playas de Bocas con su texto). La demo tiene que tapar las 3 fugas: reserva directa como botón principal arriba (no los logos de OTAs), un solo WhatsApp con texto precargado y lugar para el píxel y GA4.

Fuentes: pixeles.json (buscador, 6 dic), reserva-movil.png (captura.py, 7 dic), booking.png, airbnb-perfil-anfitrion.png, biblioteca-anuncios-meta.png, instagram-pide-login.png, búsqueda web (Fodor's, Kayak, Momondo, anywhere.com), ficha.md.
