# Diseño · 3 Bamboo Ecolodge (7 dic 2026)

**Dirección visual:** verde selva oscuro (#1f3529) con crema (#f3efe6) y el verde bambú de su logo (#4f8a2a) en los botones; las casas de madera, la piscina y el jardín mandan.

**Tipografía:** Oswald (títulos) + Manrope (texto). Oswald es la letra que ya usa su web en "3 Bamboo EcoLodge": la demo se siente de ellos, y una condensada firme se lee bien sobre video (lo que pide calidad-minima). Manrope, limpia, para listas y precios. Distinta de Villas Inara (Fraunces + Figtree) y Olinca (DM Serif + Jost).

**Idioma:** tú (Costa Rica), nunca voseo. ES/EN con selector (su web está en 4 idiomas; arranca en inglés si el navegador no está en español). FR y DE quedan para la web real.

## Hero
- Escritorio: su foto de la piscina con los ranchos (2560 px, de su web) con zoom lento 2,6 s → toma de Rama `selva-sobre-arrecife-cenital` (6 s). 8,6 s, 2,5 MB.
- Celu: la misma foto recortada en vertical con zoom lento → `red-frog-palmera-cenital` vertical. 8,6 s, 2,3 MB.
- "Seis casas en la selva", abajo a la izquierda.

## Secciones y composición
1. Hero · A (video).
2. Dormir entre las ramas · C · terraza de una casa del árbol (2560) + Sula, Iriria, Diro con su "desde".
3. Donde la selva toca el arrecife · B · video de Rama `arrecife-manglar-cenital`.
4. Espacio para todos · C invertida · una villa (2560) + Tami, Ureke, Akekol.
5. Respiro · E · su frase "Todas las casas fueron construidas por nosotros, incluido el mobiliario" + el cedro varado.
6. En el centro del lodge · D · piscina, salón-biblioteca, barbacoa.
7. Una hectárea de jardín · A · foto del jardín (2560) + sus prácticas de sostenibilidad.
8. Elige tu casa · C · pasarela a Sula + formulario que arma el WhatsApp + enlace a su WuBook.
9. Bien valorado, bien ubicado · F · 4,6 Google, 151 reseñas, 5 min al Parque.
10. Monika y Martin · C invertida · su foto (página Nuestra historia) + horarios de recepción.
11. Cierre · B · video de Rama `red-frog-costa-palmeras-seguimiento` + WhatsApp.
Las tomas de Rama son de Bocas del Toro: ningún texto dice que muestran Cahuita.

## Fugas tapadas
1. Web rota en el celu (157 px de costado, logo roto, "Haga clic aquí") → 0 px de scroll horizontal, marca en texto (su logo es un PNG de 427 px con fondo blanco), botón "Reservar directo" que lleva a reservar, barra fija WhatsApp · Reservar.
2. Banner de WPML, precios que no coinciden, sin WhatsApp → sin banner; un solo juego de precios (los de su página Alojamientos) con la aclaración del IVA del motor; WhatsApp con casa y fechas precargadas ("desde su página").
3. Contenido parado → la demo muestra lo que el IG no cuenta: las casas hechas a mano, el cedro varado, los dueños. El video es lo que vende Rama.
Medición: su píxel de Meta y GA4 ya existen; comentario en el head para ponerlos, y eventos Contact (WhatsApp) e InitiateCheckout (WuBook).

## De dónde sale cada dato
- Casas, camas, capacidades, precios "desde", madera local, cedro varado, madera de deriva: su web /es/our-lodges/, 7 dic 2026. Precio con IVA aparte: WuBook ("Precios no incluyen impuestos IVA (13%)").
- Piscina y jacuzzi 8–20 h, recepción 7–11 y 15–19 h, WhatsApp fuera de horario: /es/services/. "Desde 2012", sin químicos, desmalezado a mano, poca luz de noche: /es/sustainibility/. 1 hectárea, 5 min del Parque: portada y contacto. Monika y Martin, pareja suiza: /es/our-story/.
- WhatsApp +506 6102 4155 y correo contact@3bambooecolodge.com: su web (contacto). 4,6 · 151: Google Maps (cazar.py, 7 dic).
- Fotos: su web (wp-content/uploads, originales de 1420 a 2560 px). Tomas aéreas: biblioteca-web/ de Rama.
- Falta de la marca: video propio y toma aérea real del lodge. Es lo que vende Rama. No usamos la foto aérea de su web (37706215_…): no se sabe si es de ellos.

## Números (ronda 2)
393 y 1440: scroll horizontal 0, sin errores de consola, sin invisibles, 0 fotos pixeladas o chicas. 2560: ninguna foto de la marca más grande que su original (máx. 1,02×).
