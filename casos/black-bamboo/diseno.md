# Diseño · Black Bamboo (7 dic 2026)

**Dirección visual:** negro cálido (#1c1b18) por el nombre, crema (#f5f0e6) y el miel del bambú y la madera de sus habitaciones (#8c5e1c) en los botones. Mandan sus fotos: terrazas con cortinas blancas, madera, la piscina y los cojines de tela africana.

**Tipografía:** Playfair Display (títulos, 400) + Jost (texto). Serif firme que se lee sobre video (calidad-minima: Bodoni no) y le da el tono de hotel boutique; Jost limpia para listas. Distinta de los otros de la cola (Fraunces, DM Serif, Oswald).

**Idioma:** tú (Costa Rica), nunca voseo. ES/EN con selector como su web; arranca en inglés si el navegador no está en español.

## Hero
- Escritorio: su foto de la terraza sobre la piscina (bb_13, 2560 px) con zoom lento 2,4 s → toma de Rama `red-frog-orilla-cenital` (6 s). 8,4 s, 2,3 MB.
- Celu: la misma foto recortada en vertical (piscina + terraza) → `red-frog-orilla-cenital` vertical. 8,4 s, 2,9 MB.
- "Cuatro habitaciones y una piscina", abajo a la izquierda.

## Secciones y composición
1. Hero · A (video).
2. Un espacio para desconectar · C · terraza de una habitación (2560) + equipamiento + "desde ₡35.000" (su IG).
3. Al ritmo del Caribe · B · `red-frog-costa-palmeras-seguimiento`.
4. Piscina entre bambúes · D · piscina de noche, zona común con cocina, cojines.
5. Respiro · E · sus palabras: "Cerca del corazón de Puerto Viejo, pero rodeados de paz".
6. Naturaleza en cada terraza · A · jengibre rojo de su jardín (2560).
7. Elige tus fechas · C invertida · piscina y edificio + fechas, personas → WhatsApp o su Octorate; depósito de una noche.
8. Chico y bien valorado · F · 4,7 Google, 102 reseñas, 4 habitaciones.
9. Lo que hay que saber · C · sus normas resumidas a 3 líneas (entrada/salida, parqueo cerrado, sin humo ni parlantes).
10. Cierre · B · `playa-palmeras-botes-revelado` + WhatsApp.
Las tomas de Rama son de Bocas del Toro: ningún texto dice que muestran Puerto Viejo (el cierre dice "Te esperamos en Puerto Viejo" como saludo, no como epígrafe de la toma).

## Fugas tapadas
1. Primera pantalla = formulario sin foto, con la barra de idiomas tapando el título → video y foto de la habitación arriba, "Reservar directo" lleva a fechas; las normas de la casa pasan de media portada a 3 líneas.
2. IG enlazado que no existe → pie y plan apuntan a @blackbamboo.cr.
3. Cero medición → comentario en el head para poner píxel y GA4, y eventos Contact (WhatsApp) e InitiateCheckout (Octorate) ya en el código.

## De dónde sale cada dato
- Habitaciones y equipamiento, piscina de agua salada, "cerca del corazón de Puerto Viejo, pero rodeados de paz", horarios de entrada/salida y piscina, depósito de una noche, sin humo ni parlantes: su web (portada), 7 dic 2026.
- 4 habitaciones, parqueo con cámaras y portón eléctrico, cocina, lavandería, ₡35.000 por noche: caption de su IG del 4 nov 2026.
- WhatsApp +506 8417 5543 (web y Maps), +506 6339 3775 y correo: su web. Dirección: Google Maps. 4,7 · 102: Google Maps (cazar.py, 7 dic).
- Octorate: siteKey del widget de su portada; parámetros (checkin/checkout dd/mm/aaaa, pax) del formulario form.xhtml del widget. El enlace no se probó (no se completan formularios).
- Fotos: su web (wp-content/uploads, originales de 1200 a 2560 px). Tomas aéreas: biblioteca-web/ de Rama.
- Falta de la marca: video propio y toma aérea real del hotel. Es lo que vende Rama.

## Números (ronda 2)
393 y 1440: scroll horizontal 0, sin errores de consola, sin invisibles, 0 fotos pixeladas o chicas. 2560: ninguna foto de la marca más grande que su original.
