# Diseño · Crossing with Sugar (7 dic 2026)

**Dirección visual:** el agua de Bocas del atardecer a la noche (azul petróleo de la bahía, naranja de atardecer, crema de arena) con la sonrisa de Sugar como cara de la marca.

**Tipografía:** DM Serif Display (títulos, peso 400) + Figtree (texto). DM Serif es la serif firme que Rama aprobó para lo náutico (Bodoni no se leía); Figtree es la del par "casa caribeña, cálida" de estandar-rama, porque la marca es un guía local con buena vibra, no un resort.

**Idioma:** tú (Panamá), bilingüe ES/EN con selector; arranca en inglés si el navegador no está en español (en Bocas la mitad del público no habla español).

## Secciones y composición
1. Hero · A · video de Rama `bocas-bote-atardecer-seguimiento` (bote cruzando la bahía: el "crossing"). Texto abajo a la izquierda, el bote queda libre arriba al centro. No hay video de la marca utilizable (los del IG son de 540 px o nocturnos/personales).
2. El guía · C · foto de Sugar de su IG (1080×864), lista de 3 datos.
3. Bioluminiscencia · E · respiro azul noche sin foto. **Falta foto o video de la bioluminiscencia: pedírsela a Sugar** (es su tour estrella).
4. En el camino · D · galería de 3 fotos de su IG (perezoso, agua turquesa, fruta), 1080 px, carrusel en el celu.
5. Un día de islas · B · video de Rama `cayos-zapatilla-aerea-alta` (Zapatilla sale en sus reseñas).
6. Reserva · C invertida · foto de playa de su IG + formulario (tour, fecha, personas) que arma el WhatsApp.
7. Lo que dicen · F · 4,9 / 175 / 32 + 3 reseñas textuales de Google.
8. Cierre · A · video de Rama `playa-palmeras-botes-revelado`, texto abajo a la **derecha** para no tapar los botes (que están abajo a la izquierda).

Composiciones: A, C, E, D, B, C, F, A → 6 distintas, ninguna seguida. Transiciones de 48–72 px; degradado del hero tope 0,74 y solo el 54 % inferior (más una sombra corta arriba para que se lea el encabezado).

## Fugas tapadas
1. Sin web ni forma de reservar → página con los tours que nombran sus reseñas y formulario de reserva directa.
2. WhatsApp sin link ni texto → todos los botones abren wa.me/50769559347 con texto precargado ("…Vi tu página…" / "Quiero reservar: <tour>, el <fecha>, para <n> personas (desde tu página)"). Barra fija WhatsApp · Reservar en el celu.
3. Reseñas que nadie ve fuera de Google → sección de datos y reseñas, y la bioluminiscencia como protagonista.
Medición: comentario en el `<head>` y evento `Contact` / `reserva_whatsapp` listo para cuando pongan píxel y GA4.

## De dónde sale cada dato
- 4,9 · 175 reseñas · temas (bioluminiscencia 32): Google Maps, vista pública, 7 dic 2026 (radiografia/resenas-google-7dic.txt).
- Tours (bioluminiscencia, Bastimentos y Cayo Zapatilla, snorkel, perezosos/ranas/estrellas de mar): reseñas de Google. No se publican nombres comerciales de tours ni precios porque no aparecen.
- "Bebidas, agua de coco y piña": reseña de Chantal Martin (hace 5 meses) sobre el tour de luminiscencias.
- Citas: Crisrdelias 7, AN PAHI y Diana Sanvicens (Google), textuales.
- WhatsApp +507 6955-9347: Google Maps y posteo del IG del 30 sep 2026.
- Fotos: su Instagram (embed público, 7 dic 2026), todas de 1080 px; ninguna se muestra más grande que su tamaño real (medido en 393, 1440 y 2560).
- Videos: biblioteca-web/ de Rama.

## Números (ronda 2)
Scroll horizontal 0 (393 y 1440) · errores de consola 0 · invisibles 0 · fotos estiradas 0 en 393/1440/2560 · títulos: hero 56 px, secciones 44 px, respiro 52 px.

## Cambios 8 dic 2026 (revisión de Rama desde el celu)
- **Marca protagonista:** el h1 del hero es ahora "Crossing with Sugar" (48 px en el celu, 76 px en escritorio) y "Bocas, en bote con Sugar" pasa a bajada. Supera los 64 px del estándar a propósito: Rama pidió el nombre más grande. Encabezado más grande también.
- **Qué ofrece cada tour:** sección nueva con 4 tarjetas (foto, qué ves, datos y botón que abre el formulario con ese tour). Datos solo verificados: bioluminiscencia 1 h 30 de noche, fechas según la luna (posteo del 16 feb 2024 con el calendario y "precios dobles después de las 12"), incluye bebidas, agua de coco y piña (reseña de Chantal Martin). Snorkel: corales y "no tocar las estrellas" (posteos del 29 ago 2026 y 14 feb 2024). Perezosos en Bastimentos (posteo DWFC0YCD1Zr). Precio y horario: "te los confirma Sugar" en todos, porque no están publicados.
- **Fotos nuevas de su IG** (carrusel del 14 oct 2026, 1440 px y un cuadro del reel de coral del 29 ago): noche en la bahía, playa turquesa, arrecife, perezoso, martín pescador.
- **Falta y hay que pedírselo a Sugar:** video o foto de la bioluminiscencia (tiene reels del 21 sep 2026 y 16 feb 2024, pero el video no se puede bajar sin sesión) y fotos propias de snorkel en alta (la del arrecife es un cuadro de 640 px de TikTok, recortado sin las marcas).
- Revisión (ronda 1 de 2): 393, 1440 y 2560 px; scroll horizontal 0, errores 0, invisibles 0, fotos estiradas 0.

## Cambios 9 dic 2026 (pedido de Rama: demo increíble, animada, revisada en celu y PC)
- **Movimiento:** `scripts/animar.py` (entrada del hero, revelado escalonado, texto que flota, barra de avance, cifras que cuentan) más un bloque propio chico: cinta de palabras que corre debajo del hero, cortina en las fotos de mitad y paralaje suave (solo si la foto tiene resolución de sobra). Todo se apaga con `prefers-reduced-motion`.
- **Mapa de Google** embebido con la dirección en texto oscuro, antes de las reseñas.
- **Panel del dueño** (`admin.html`, `scripts/admin.py`): datos de muestra marcados como muestra; los ítems son los que la demo muestra de verdad.
- **Revisión:** `scripts/chequeo.py` en celu (390) y PC (1440), en español e inglés, y recorrido propio en 393, 1440 y 2560 px: desborde 0, errores de consola 0, nada invisible, ninguna foto más grande que su tamaño real. 
- **Precios: siguen sin aparecer** (buscado de nuevo el 9 dic en su Instagram, Google, GetYourGuide, Expedia y Rezdy; otros operadores publican la bioluminiscencia entre US$30 y US$65 por persona, dato solo para Rama). Pedírselos a Sugar.

