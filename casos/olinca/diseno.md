# Diseño · Olinca Boutique Hotel (7 dic 2026)

**Dirección visual:** verde selva oscuro (#23392c) con crema (#f3efe6, el fondo de su cabecera) y el naranja de su logo (#d8652c) en los botones; la piscina, el rancho y el jardín mandan.

**Tipografía:** DM Serif Display (títulos) + Jost (texto). Tabla de estandar-rama: entre "resort boutique, natural, elegante" y "casa caribeña"; DM Serif Display es la serif firme que calidad-minima-demo da por buena sobre video, y Jost es geométrica como el "Olinca" de su logo. Distinta de Villas Inara (Fraunces + Figtree) para que no parezcan la misma plantilla.

**Idioma:** tú (Costa Rica), nunca voseo. Bilingüe ES/EN con selector (su web tiene versión en inglés); arranca en inglés si el navegador no está en español.

## Hero
- Escritorio: su foto "Vista" (piscina, rancho y selva, 1920×1080, de su web) con zoom lento 3 s → toma de Rama `red-frog-orilla-cenital` (6 s). 8,4 s, 2,3 MB.
- Celu: la misma foto recortada en vertical (608×1080 → 720×1280) con zoom lento → `red-frog-orilla-cenital` vertical. 8,4 s, 1,6 MB.
- "Un oasis en Puerto Viejo" (de su texto "nuestro oasis… en el corazón de Puerto Viejo"), abajo a la izquierda.

## Secciones y composición
1. Hero · A (video).
2. Cinco maneras de quedarte · C · terraza de una suite (1080 px) + los 5 tipos de habitación.
3. Entre la selva y el mar · B · video de Rama `red-frog-costa-palmeras-seguimiento`.
4. Desayuno bajo el rancho · C invertida · restaurante Sage (1080 px).
5. Para no apurarse · D · sala junto a la piscina, atardecer en el jardín, desayuno.
6. Respiro · E · su frase "tu hogar lejos de casa… en el corazón de Puerto Viejo".
7. Elige tus fechas · C · la piscina (1080×608, alto tope 600 px) + formulario que arma el WhatsApp + enlace a su motor SimpleBooking.
8. Las notas de los huéspedes · F · 4,6 Google, 197 reseñas, 5 tipos de habitación + una reseña que muestra su web.
9. Cierre · B · video de Rama `bocas-atardecer-aerea-alta` + WhatsApp.
Composiciones: A C B C D E C F B → 6 distintas, ninguna seguida. Las tomas de Rama son de Bocas del Toro: ningún texto dice que muestran Puerto Viejo.

## Fugas tapadas
1. Portada negra en el celu (video de YouTube que no carga) → hero con video propio en MP4 liviano (1,6 MB en el celu), `poster` que se ve al instante y `playsinline`.
2. Sin medición → comentario en el head para el píxel de Meta y GA4; cada consulta por WhatsApp dispara `Contact` y cada ida al motor `InitiateCheckout`.
3. Fotos pixeladas y 3 toques para reservar → sus fotos a su tamaño real (0 pixeladas en 393, 1440 y 2560); "Reservar" siempre a la vista (cabecera y barra fija en el celu); WhatsApp con habitación y fechas precargadas ("desde su página") y enlace directo a SimpleBooking.

## De dónde sale cada dato
- Tipos de habitación, camas, servicios, desayuno a la carta incluido, restaurante Sage, "oasis", "hogar lejos de casa", "familias, parejas y grupos": su web (/, /nosotros), 7 dic 2026.
- Dirección (150 m al sur de De Gustibus Bakery): su motor SimpleBooking. Teléfonos +506 2229 5495 y +506 8745 4077 (el del WhatsApp de su web, wa.link/1igupg), correo info@olincahotel.com: su web /contacto.
- 4,6 · 197 reseñas: Google Maps (cazar.py, 7 dic). Reseña "Daily breakfast and service was exceptional." de Sam Bailey (3 may 2024): la muestra su web (widget de Google).
- Fotos: su web (wp-content/uploads, originales de 1080 px; "Vista" de 1920). Logo blanco: su web. Tomas aéreas: biblioteca-web/ de Rama.
- Sin precios: la web no publica ninguno y no consultamos el motor.
- Falta de la marca: video propio (el de YouTube no lo usamos), fotos en más de 1080 px, toma aérea real (la "Vista" es desde un balcón). Es lo que vende Rama.
- No usamos la foto de playa de su página de actividades: no se sabe si es de ellos.

## Números (ronda 2)
393 y 1440: scroll horizontal 0, sin errores de consola, sin invisibles, 0 fotos pixeladas o chicas. 2560: ninguna foto de la marca más grande que su original. Publicada: https://olinca-ramalab.vercel.app (200, video y fotos 200; único 404 el favicon).
