# Revisión del director de arte · Divers Paradise

## Ronda 1 · NO APROBADA (6 dic 2026)

Medido: scroll horizontal móvil 0 · errores de consola 0 · invisibles tras scroll 0 · fotos repetidas 0 · capturas completas y recorrido en móvil (390) y escritorio (1440), los dos idiomas.

Cambios:
1. En el logo del móvil, "BOCAS DEL / TORO" corta y deja "TORO" huérfana. Poné `white-space:nowrap` en la bajada y bajá el `letter-spacing` a .16em por debajo de 420 px.
2. El h1 del hero cae encima de las guirnaldas de luz y el poste: "Un hotel de" pierde contraste. Oscurecé el degradado desde el 40 % (llegar a .6 a la altura del título) y agregá `text-shadow: 0 2px 24px rgba(0,0,0,.35)` al h1.
3. La etiqueta "DIVE CENTER" queda en inglés con la web en español. Hacela bilingüe: "Centro de buceo".
4. En los datos del móvil, "CHECK-IN · CHECK-OUT" corta en dos líneas. En español poné "Entrada · Salida" y en inglés "Check-in · out".
5. El botón del formulario y la barra fija: bien. Pero en escritorio el formulario queda pegado al hero sin respiro; subí el padding de `.reserva` a `clamp(40px,6vw,64px)`.

Nota (no se arregla con código): las fotos del hotel que están públicas llegan a 1000 px de ancho, así que en el hero y en las secciones a todo el ancho de escritorio se ven algo blandas. Es el mejor material disponible; el arreglo real son tomas nuevas de dron de Rama (es justamente lo que se le vende de segundo).

## Ronda 2 · APROBADA (6 dic 2026)

Lo mejor: pasa de una página de "Account Suspended" a una web que se ve como el hotel (techos rojos, muelle, Pier 19) y que lleva al huésped a reservar directo por WhatsApp con fechas, huéspedes y habitación ya escritos. Todo el material es del propio hotel: no hay nada inventado.

Comprobado: los 5 cambios de la ronda 1 aplicados (logo sin huérfana, hero más legible, "Centro de buceo" bilingüe, etiqueta de horarios en una línea, aire en el formulario) · scroll horizontal móvil 0 · errores de consola 0 · invisibles tras scroll 0 · fotos repetidas 0 · franja "Propuesta para … · Rama Lab" visible · barra fija WhatsApp · Reservar en móvil · EN y ES revisados · `prefers-reduced-motion` apaga zoom, revelados y parallax · cada dato tiene fuente en diseno.md. Queda la nota de las fotos de 1000 px (no es un fallo de la demo).
