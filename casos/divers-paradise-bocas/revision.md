# Revisión del director de arte · Divers Paradise (cuarta vuelta, con estandar-rama.md)

Leí `.claude/skills/arquitecto/estandar-rama.md` antes de mirar. Recorrido en 393 (×2), 1440 y 2560 px, frontera por frontera.

## Ronda 1 · NO APROBADA

Medido (script propio con Playwright, porque captura.py no hace 393 ni 2560): scroll horizontal 0 en los tres · errores de consola 0 · fotos estiradas 0 en los tres (el hero ahora es tu toma de 1920 px) · títulos: h1 56 px en escritorio, h2 43 a 44 px, 32 y 28 px en el móvil (ninguno pasa de 64) · bloques de texto sobre imagen: 39 % del ancho en 1440 y 22 % en 2560, empiezan al 64 a 66 % del alto en 1440 y al 78 % en 2560 (tercio inferior) · degradado escalonado 0,72 → 0,52 → 0,32 → 0,16 → 0,05 → 0, solo en el 54 % inferior · composiciones A, C, A, D, C, B, C, F, E: ninguna repetida seguida y seis distintas.

Cambios:
1. En el móvil (393) el encabezado no entra: el botón "RESERVAR" queda cortado a la derecha. Bajá el espaciado del nombre a .08em y el tamaño a 1rem por debajo de 420 px, y achicá el botón.
2. En "En pleno Bocas Town" (B), el título cae justo en la transición que se aclara hacia el crema de la sección siguiente: texto crema sobre fondo claro, no se lee (en el móvil es peor). Hacé que la toma se funda en azul y poné Pier 19 sobre fondo azul.
3. En el móvil, la super-etiqueta del hero corta "BOCAS / DEL TORO". Uní "Bocas del Toro" con espacios duros.

## Ronda 2 · APROBADA

Lo mejor: la imagen manda. El texto ahora es chico, elegante y en el tercio inferior, el degradado solo acompaña abajo, y la página alterna seis composiciones distintas (A, C, A, D, C, B, C, F, E). Bodoni Moda le da el aire náutico de un nombre pintado en un casco.

Comprobado en 393, 1440 y 2560: los 3 cambios de la ronda 1 están aplicados (encabezado entero en el móvil, Bocas Town se funde en azul y Pier 19 va sobre azul, "Bocas del Toro" sin cortar) · scroll horizontal 0 · errores 0 · contenido invisible 0 (las fotos del carrusel ya no dependen del revelado) · fotos estiradas 0 · títulos de 2 a 6 palabras y 56 px como máximo · bloques de texto al 39 % del ancho como máximo · degradado con tope de 0,72 · dos familias tipográficas · ningún dato nuevo.
A tener en cuenta: en 2560 las secciones con fotos del hotel se ven más chicas que la pantalla, porque las fotos son de 1000 px y no se estiran. Se arregla con fotos más grandes del hotel o con tomas de dron del edificio.

## Quinta vuelta (pedido de Rama, 6 dic 23:49 UTC) · APROBADA

Rama pidió volver al hero con la foto del hotel y el barco, que las letras se lean mejor y que los difuminados sean más chicos.
Comprobado en 393, 1440 y 2560: el hero es la foto del hotel al anochecer con zoom lento en loop (apagado con reduced-motion) · títulos en DM Serif Display (más firme que Bodoni, se lee bien sobre imagen); super-etiquetas en blanco 700 y bajadas en blanco 500, con sombra sutil · transiciones de 48 a 72 px (antes 80 a 112) y bordes fundidos de las fotos mitad y mitad al 14 % (antes 30 %) · en el móvil, el texto sobre imagen sube para que la barra fija no tape el botón · scroll horizontal 0, errores 0, invisibles 0.
Excepción, por pedido de Rama: la foto del hero es de 1000 px y se estira (×1,56 en 1440 y ×2,76 en 2560). Es la única foto estirada.


## Ronda de ajustes de Rama · 8 dic 2026

Pedido de Rama tras revisar desde el celu. Qué cambió:
- Título del hero más grande y legible: "Divers Paradise" con velo más firme y degradado lateral; foto del hero sin cambios (la eligió Rama).
- Buceo: video + galería de 4 fotos reales (avión Mayday, nocturno, caverna, equipo en el barco) y precios, horarios, grupos, requisitos y políticas tomados de bocasdivecenter.com (8 dic 2026).
- Habitaciones: 5 categorías con carrusel de fotos, m², camas y vista, de su página de habitaciones. Precio: "Tarifa según fecha" (su motor SimpleBooking cotiza por fecha; no se extrajo un precio fijo).
- Pier 19: formulario "Reserva una mesa" (fecha, hora, personas, a WhatsApp del restaurante) + link al menú digital (cluvi) e Instagram, galería de platos.
- Experiencias: noches de Pier 19 (lunes salsa, martes velitas, viernes menú degustación con música en vivo), tours a Cayo Zapatilla y Bastimentos, limpieza de arrecife mensual, kayak/paddle/snorkel/bicis, vuelos Divers Air, eventos privados.
- No se pudo verificar: sunset cruise (no aparece en su web ni en su IG) — no se incluyó.

Revisión director de arte (393, 1440 y 2560 px, en ES): sin scroll horizontal, sin errores de consola, sin fotos rotas. Única foto estirada: la del hero en 2560 px donde Rama ya la había aprobado (Divers, Tierra Verde). Aprobada en la primera ronda.

## Revisión del 9 dic 2026 (puesta al día de Bocas)
APROBADA.
- `scripts/chequeo.py`: True | errores: 0 | avisos: pc-es: fotos más grandes que su tamaño real: expedia_group-3370359-17830043-665740.jpg 1000 px mostrada a 1455; pc-en: fotos más grandes que su tamaño real: expedia_group-3370359-17830043-665740.jpg 1000 px mostrada a 1455
- Visto en celu (393 px) y en PC (1440 px), recorrido completo en español; el chequeo pasó además las dos pantallas en inglés. `admin.html` visto en celu y PC: la barra «Datos de muestra» está siempre a la vista.
- Errores anteriores (estandar-rama.md, sección 9): revisados. Ver diseno.md, «9 dic 2026 · puesta al día», para lo que se arregló en esta demo.
- Lo mejor del cambio: la página ahora se mueve (entrada del hero, revelados, barra de avance) y el dueño tiene su panel con el ejemplo de métricas.
