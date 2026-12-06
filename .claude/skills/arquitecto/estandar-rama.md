# Estándar de diseño de Rama Lab

Aprendido de las webs que hizo Rama (Six Pillars Resort y Virago) y de sus correcciones a la primera demo del motor (Divers Paradise, 6-dic-2026). El arquitecto lo lee antes de diseñar; el director de arte lo usa para aprobar o rechazar.

**La idea en una línea:** la imagen manda y el texto acompaña, chico, elegante y en un rincón tranquilo. Nunca al revés.

---

## 1. El texto sobre la imagen: acompaña, no tapa

Lo que Rama marcó como error: títulos enormes, subtítulo y botón apilados en el medio, tapando toda la foto.

- **Un rincón, no el centro.** El bloque de texto va en el tercio inferior: abajo a la izquierda (lo normal) o abajo al centro (solo con títulos de 2 a 4 palabras). La mitad superior de la imagen queda limpia.
- **Ancho máximo del bloque:** 40 % de la pantalla en escritorio (unos 520 a 560 px). En el celular, el ancho completo menos los márgenes, siempre en el tercio inferior.
- **El texto nunca tapa el sujeto** de la foto: caras, el edificio del hotel, el bote, el plato. Elegí el encuadre (`object-position`) y el lado del texto para que el sujeto quede libre.
- **Escala contenida:**
  - Título del hero: `clamp(2rem, 4vw, 3.5rem)`, es decir, unos 52 a 56 px en escritorio. **Nunca más de 64 px.**
  - Títulos de sección: `clamp(1.75rem, 3vw, 2.75rem)` (unos 40 a 44 px).
  - Bajada: 17 a 19 px, una o dos líneas, de 18 palabras como máximo.
- **Pocas palabras.** Títulos de 2 a 6 palabras ("Sobre el agua", "En la selva", "Desayuno sobre el agua"). Si hace falta explicar, va en la bajada, no en el título.

## 2. Legibilidad sin oscurecer la foto

Lo que Rama marcó como error: degradados exagerados que apagan la imagen.

- **El degradado va solo donde está el texto.** Si el texto está abajo, el degradado sube desde abajo, cubre el 40 a 55 % inferior y arriba es transparente. Nunca un velo oscuro sobre toda la imagen.
- **Degradado escalonado y suave**, como en Six Pillars: varios puntos que bajan de a poco (por ejemplo, 0,72 → 0,52 → 0,32 → 0,16 → 0,05 → 0), con el color oscuro de la marca y no con negro puro. Opacidad máxima de 0,75 en el borde.
- **Respaldo:** una sombra de texto muy sutil (`0 1px 12px rgba(0,0,0,.25)`) para los cuadros más claros del video.
- **Transiciones entre secciones:** de 80 a 120 px, nunca más del 15 % del alto de la imagen. Nada de `blur` sobre las fotos.

## 3. Tipografía que sale de la marca

Lo que Rama marcó como error: siempre la misma fuente pesada y genérica.

- **Antes de elegir, mirá la marca:** su logo, su cartel, sus posteos de Instagram, el lugar. La tipografía tiene que sentirse de ese negocio.
- **Dos familias como máximo:** una de títulos con carácter y una de texto limpia. Las dos de Google Fonts.
- **Puntos de partida (no son obligatorios, pero hay que justificar el cambio en `diseno.md`):**

| Personalidad de la marca | Títulos | Texto |
|---|---|---|
| Resort boutique, natural, elegante (como Six Pillars) | Cormorant SC o Cormorant Garamond | Jost |
| Wellness, artístico, espiritual (como Virago) | Josefin Sans | Josefin Sans o Lato |
| Náutico, buceo, muelle | Bodoni Moda o DM Serif Display | Manrope o DM Sans |
| Casa caribeña, colorida, cálida | Fraunces | Figtree |
| Surf, joven, aventura | Syne o Archivo (ancha) | Archivo |
| Inmobiliaria de lujo | Cormorant Garamond | Montserrat (liviana) |

- **Recursos que elevan:**
  - Títulos en versalitas o con un espaciado de letras leve (de 0,02 a 0,05 em).
  - Super-etiquetas (eyebrow) en mayúsculas de 11 a 12 px con un espaciado de 0,2 em.
  - Peso 400 en los títulos serif: lo grueso se ve barato.
- **Composición:** `text-wrap: balance` en los títulos y `pretty` en los párrafos. Ningún renglón termina con una sola palabra: uní las dos últimas con un espacio duro.

## 4. Botones

- **En el hero, un solo botón principal:** una píldora sólida con el color de la marca y el texto en mayúsculas de 12 a 13 px con espaciado de 0,16 a 0,22 em.
- **En las secciones:** un botón fantasma (con borde de 1 px en crema sobre oscuro o en tinta sobre claro) o un enlace con flecha. Uno por sección, como mucho.
- Un solo sistema de botones en toda la página.

## 5. Variedad: no todas las secciones iguales

Lo que Rama marcó como error: todas las secciones con el mismo formato.

Hay seis composiciones. **Nunca uses la misma dos veces seguidas**, y en una página de 7 secciones o más usá al menos cuatro distintas.

| | Composición | Cuándo |
|---|---|---|
| A | **Pantalla completa, texto abajo a la izquierda** (88 svh, degradado inferior) | El lugar, las habitaciones, la experiencia principal |
| B | **Pantalla completa con video de Rama** y solo un título corto abajo al centro | Separador emocional: el agua, el atardecer, el pueblo |
| C | **Mitad y mitad**: foto al 58 % hasta el borde y texto en fondo liso, con el borde interior fundido | Detalle: habitaciones con su lista, restaurante con su horario |
| D | **Galería**: 3 fotos grandes en fila con epígrafe corto (en el celular, carrusel con `scroll-snap`) | Varias fotos buenas de un mismo tema |
| E | **Respiro**: fondo liso del color de la marca, una frase grande o una cita, sin imagen | Entre dos bloques de imagen, para que la página respire |
| F | **Datos**: 2 o 3 cifras grandes (de la ficha, verificadas) sobre fondo claro, con su etiqueta | Nota en Google, distancia al aeropuerto, cantidad de habitaciones |

**Orden de ejemplo para un hotel:** hero (A con video) → C habitaciones → B video de Rama → A experiencia principal (buceo) → D galería → E respiro → F datos → A cierre con el botón de reservar.

## 6. Cada sección muestra lo que vende

- Buceo muestra el agua por dentro; un restaurante, platos y mesas; un retiro, la práctica; una inmobiliaria, la propiedad y la vista.
- Si la marca no tiene la imagen: primero sus fotos (Instagram o web), después tomas de Rama de `biblioteca-web/` del mismo tipo y, si no hay, la composición E o F, anotando en `diseno.md` "falta foto de X: pedírsela a la marca". Nunca stock.

## 7. El encabezado

- Transparente sobre el hero, con textos en crema. Al bajar, pasa a un fondo translúcido con desenfoque.
- El logo de la marca si es un SVG o una imagen limpia. Si no, su nombre con la tipografía de títulos, en versalitas.
- En el celular, solo el logo, el idioma y el botón de reservar o de WhatsApp.

## 8. Revisión antes de entregar

- Capturas en 393, 1440 y 2560 px, y el recorrido completo en el celular y en la computadora.
- En cada pantalla del recorrido preguntate: ¿la imagen se ve más que el texto? ¿El texto está en un rincón tranquilo? ¿Esta sección se ve distinta de la anterior?
