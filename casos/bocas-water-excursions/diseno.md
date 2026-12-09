# Diseño · Bocas Water Excursions (7 dic 2026)

**Dirección visual:** los colores de su logo (azul marino de las letras, turquesa del agua, verde del techo de la lancha "Jaty", amarillo del sol) sobre crema de arena; el agua de Zapatilla manda.

**Tipografía:** DM Serif Display (títulos, peso 400) + Figtree (texto). El logo usa una serif gruesa de letras abiertas: DM Serif es la serif firme que Rama aprobó para lo náutico (Bodoni no se leía); Figtree, limpia y cálida, porque es un operador familiar ("Lorenzo y su hijo"), no un resort.

**Idioma:** tú (Panamá), bilingüe ES/EN con selector; arranca en inglés si el navegador no está en español (su IG está todo en inglés; sus reseñas, en español).

## Secciones y composición
1. Hero · A · video de Rama `cayos-zapatilla-aerea-alta` (Zapatilla es su tour estrella: 19 reseñas y 3 de sus 6 posteos). No hay video de la marca: los 6 posteos visibles son fotos.
2. A bordo · C · foto de la estela de la lancha (ficha de Google, 2400 px → 1400).
3. El día · D · galería: embarque en el muelle, arrecife, playa (ficha de Google).
4. Snorkel · B · video de Rama `arrecife-manglar-cenital`.
5. Cada parada · E · respiro azul con cita textual de Tanysha Howell (Google).
6. Reserva · C invertida · foto de manglar (ficha de Google) + formulario (tour, fecha, personas) que arma el WhatsApp.
7. Lo que dicen · F · 4,8 / 126 / 21 + 3 reseñas textuales de Google.
8. Cierre · A · video de Rama `playa-palmeras-botes-revelado`, texto abajo a la derecha (los botes quedan a la izquierda). Título "Tu lancha. Tu Bocas." sale de su propio IG ("Your boat. Your adventure. Your Bocas.").

Composiciones: A, C, D, B, E, C, F, A → 6 distintas, ninguna seguida. Transiciones de 48–72 px; degradado del hero tope 0,74 en el 54 % inferior.

## Fugas tapadas
1. "Book your adventure" sin dónde → página con los tours y formulario de reserva directa; botón Reservar arriba y barra fija WhatsApp · Reservar en el celu.
2. Tours y precio invisibles → tours ordenados con lo que cuentan las reseñas; el precio queda para el WhatsApp ("te los pasamos al confirmar"), porque no está publicado.
3. IG cortado → el link de esta página sirve para la bio y para cada posteo; las tomas de Rama muestran lo que el dron les daría.
Medición: comentario en el `<head>` y evento `Contact` / `reserva_whatsapp` listo para cuando pongan píxel y GA4.

## De dónde sale cada dato
- 4,8 · 126 reseñas · temas (estrellas de mar 21, Zapatilla 19): Google Maps, vista pública, 7 dic 2026.
- Tours (Zapatilla, Cayo Coral, delfines, snorkel, estrellas de mar) y "water taxi": reseñas de Google y el logo ("Water Taxi & Tours"). No hay nombres comerciales ni precios porque no aparecen.
- "Incluso la noche anterior": reseña de Claire Liu. "Lancha limpia, manejo seguro, capitán que explica cada parada": reseñas de Claire Liu, Irene Pérez Vaca y Tanysha Howell.
- Citas textuales: Irene Pérez Vaca, Claire Liu, Walter Flores Blanco y Tanysha Howell (Google).
- WhatsApp +507 6796-1233: es el teléfono de Google Maps; **no se pudo verificar que sea WhatsApp** (confirmarlo antes de mostrar la demo funcionando).
- Fotos: ficha de Google del negocio (no se sabe cuáles subió el dueño y cuáles clientes; avisar en la charla). Ninguna se muestra más grande que su tamaño real (medido en 393, 1440 y 2560).
- Videos: biblioteca-web/ de Rama. **Falta video propio de la marca y fotos de los delfines: pedírselos.**

## Números
Scroll horizontal 0 (393 y 1440) · errores de consola 0 · invisibles 0 · fotos estiradas 0 en 393/1440/2560 · fotos repetidas 0 · títulos: hero 56 px, secciones 44 px, respiro 52 px.

## Cambios 8 dic 2026 (revisión de Rama desde el celu)
- **Marca protagonista:** h1 del hero = "Bocas Water Excursions" (más de 64 px en escritorio, a pedido de Rama); su logo en el encabezado (en el celu solo el logo, para que no se corte el nombre).
- **Descripción de cada tour:** sección nueva con 3 tarjetas (Zapatilla y delfines, Cayo Coral y estrellas, water taxi) con lo que se ve según sus reseñas e IG, la parada para almorzar (11 reseñas lo mencionan) y el botón a WhatsApp.
- **Precios: no se pudo verificar.** No están en Google, ni en su IG, ni en Expedia/Viator con su nombre (búsqueda del 8 dic). Cada tarjeta dice "te los confirmamos por WhatsApp". **Pedirle la lista de precios al cliente** antes de mostrarla como propia.
- **Fotos de su Instagram** (posteos de feb y oct 2026, 1600 a 4032 px): estela de la lancha, banco de arena, cala con gente nadando, lancha en la cala, playa larga, lanchas sobre el arrecife, playa entre ramas. Las de la ficha de Google quedan solo en la reserva (manglar).
- OJO: el IG sigue "sin confirmar" para los toques (toques/pausados.json). Las fotos se tomaron de @bocas_water_excursions porque su foto de perfil es el mismo logo que la ficha de Google; si Rama descarta esa cuenta, hay que volver a las fotos de Google.
- Revisión (ronda 1 de 2): 393, 1440 y 2560 px; scroll horizontal 0, errores 0, invisibles 0, fotos estiradas 0; corregidos dos cortes duros (video → galería → respiro).

## Cambios 9 dic 2026 (pedido de Rama: demo increíble, animada, revisada en celu y PC)
- **Movimiento:** `scripts/animar.py` (entrada del hero, revelado escalonado, texto que flota, barra de avance, cifras que cuentan) más un bloque propio chico: cinta de palabras que corre debajo del hero, cortina en las fotos de mitad y paralaje suave (solo si la foto tiene resolución de sobra). Todo se apaga con `prefers-reduced-motion`.
- **Mapa de Google** embebido con la dirección en texto oscuro, antes de las reseñas.
- **Panel del dueño** (`admin.html`, `scripts/admin.py`): datos de muestra marcados como muestra; los ítems son los que la demo muestra de verdad.
- **Revisión:** `scripts/chequeo.py` en celu (390) y PC (1440), en español e inglés, y recorrido propio en 393, 1440 y 2560 px: desborde 0, errores de consola 0, nada invisible, ninguna foto más grande que su tamaño real. 
- **Precios: siguen sin aparecer** (buscado de nuevo el 9 dic en su Instagram, Google, Expedia, Viator y GetYourGuide). La demo dice "te los confirmamos por WhatsApp". Pedírselos.
- **Ángulo nuevo (Rama, 8 dic): contenido + web.** Ver `plan-contenido.md` y el Tiempo 3 y 4 de `contacto.md`.

