# Diseño · Bocas Surf Sessions (7 dic 2026)

**Dirección visual:** su logo (ocre dorado sobre blanco: sol, palmeras, ola y "Local surf guide") sobre el verde del agua de sus fotos de olas: tinta verde-petróleo, crema, arena y un ocre oscuro (#9a6614) para los botones (blanco sobre ocre pasa AA).

**Tipografía:** Fraunces (títulos, peso 600, suave) + Figtree (texto). El logo tiene letras gruesas, redondeadas y de aire retro de surf; una serif firme y blanda sale de ahí mejor que una palo seco ancha (y diferencia esta demo de la de Bocas Surf Academy). Serif firme que se lee en 393 px, como pide calidad-minima-demo. Dos familias.

**Idioma:** tú (Panamá), bilingüe ES/EN con selector; arranca en inglés si el navegador no está en español (su IG está casi todo en inglés; las reseñas de Google, en español).

## Secciones y composición
1. Hero · A · móvil: su reel del 5 oct (2 tomas de surf, 5,7 s) fundido a la toma de Rama `red-frog-bahia-aerea-alta` (9,3 s, 2,5 MB). Escritorio: toma de Rama `red-frog-costa-palmeras-seguimiento` sola (su video es vertical de 720 px y estirarlo a pantalla ancha lo pixela).
2. Clases · C · foto de una alumna parada en una ola (IG 2 sep) + lista: clases, salidas en bote, alquiler de tablas. Sin precios (no los publican).
3. Separador · B · toma de Rama `playa-palmeras-botes-revelado` (salen en bote).
4. Olas · D · galería de 3 fotos de olas del crew (IG 14 sep y 7 jul).
5. La base · C invertida, fondo arena · foto de la entrada con tablas (IG 2 sep) + Klika Hostel, Calle 1 + "Cómo llegar" a su ficha de Google.
6. Respiro · E · su frase "Born in Bocas. Raised by the ocean." (posteo 5 oct) + cita de Google.
7. Reserva · C · foto de un surfista local en el agua (IG 7 jul) + formulario (qué, fecha, personas, nivel) que arma el WhatsApp.
8. Datos · F · 5,0 / 91 y 3 reseñas textuales de Google.
9. Cierre · A · toma de Rama `bocas-bote-atardecer-seguimiento` + botón WhatsApp.

## Fugas tapadas
1. Sin dónde ver ni reservar → página con lo que ofrecen y formulario de reserva; "Reservar" arriba y barra fija WhatsApp · Reservar en el móvil.
2. Contacto que no está a mano → WhatsApp con texto precargado en cada bloque ("…(desde su página)"), con servicio, fecha, personas y nivel.
3. Sin medición → comentario en el `<head>` y evento `Contact` / `reserva_whatsapp` listo para cuando pongan píxel y GA4.

## De dónde sale cada dato
- "Local surf guide", "Born in Bocas. Raised by the ocean.", base en Klika Hostel: su IG (logo y posteos del 5 oct y 15 ago).
- Calle 1: ficha de Google de Klika (mismo plus code). Clases desde la primera vez, bote, alquiler de tablas "de todo tipo": reseñas de Google.
- 5,0 · 91 reseñas · temas: Google Maps, vista pública, 7 dic 2026. Citas textuales: Gonzalo Martinez, Adriana Medina, Judit Florit, Victor Román (en inglés, la de Gonzalo va traducida y lo dice).
- WhatsApp +507 6810-4853: teléfono de Google. **No se pudo verificar que sea WhatsApp** (confirmarlo).
- Fotos y video: su Instagram (1080 px y 720 px). Videos: biblioteca-web/ de Rama. **Falta video horizontal propio de una clase: pedírselo, o filmarlo Rama con dron (bote + olas).**
- No hay precios ni horarios en la demo: no los publican en ningún lado.

## Números
Scroll horizontal 0 (393 y 1440) · errores de consola 0 · invisibles 0 · fotos estiradas 0 en 393/1440/2560 · fotos repetidas 0 · títulos: hero 56 px, secciones 44 px.

## Cambios 9 dic 2026 (pedido de Rama: demo increíble, animada, revisada en celu y PC)
- **Movimiento:** `scripts/animar.py` (entrada del hero, revelado escalonado, texto que flota, barra de avance, cifras que cuentan) más un bloque propio chico: cinta de palabras que corre debajo del hero, cortina en las fotos de mitad y paralaje suave (solo si la foto tiene resolución de sobra). Todo se apaga con `prefers-reduced-motion`.
- **Mapa de Google** embebido con la dirección en texto oscuro, antes de las reseñas.
- **Panel del dueño** (`admin.html`, `scripts/admin.py`): datos de muestra marcados como muestra; los ítems son los que la demo muestra de verdad.
- **Revisión:** `scripts/chequeo.py` en celu (390) y PC (1440), en español e inglés, y recorrido propio en 393, 1440 y 2560 px: desborde 0, errores de consola 0, nada invisible, ninguna foto más grande que su tamaño real. El chequeo marca "fotos repetidas: logo.jpg" porque el logo va en el encabezado y como sello en el hero: es a propósito.
- **Marca protagonista:** h1 = "Bocas Surf Sessions" (pasa los 64 px a pedido de Rama) con su logo como sello arriba.
- **Servicios con detalle:** 3 tarjetas (clases, salidas en bote, alquiler de tablas) con foto, descripción y qué incluye. **Duración y precio: no los publican; la demo dice "te los confirmamos por WhatsApp". Pedírselos.**
- **Más contenido de su Instagram:** el crew (posteo del 2 sep: instructor con alumno, capitán, bote, grupo en el agua), 6 fotos de olas (posteos del 14 sep "Paunch" y 7 jul), su reel del 15 ago ("This is what Bocas feels like", recomprimido a 608 px, 3 MB, sin audio) dentro de un marco de celular, y su texto del 2 sep. Fotos de 720 px solo en tamaños chicos. El reel del 26 jul no se usa: es de un tercero (marca "Tripea").
- **Horario:** "Abrimos a las 8:30" es lo que muestra Google; la demo pide confirmarlo.

