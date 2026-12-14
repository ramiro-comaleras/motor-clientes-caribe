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

## 8. Revisión antes de entregar: celu Y PC, siempre las dos

- `python3 scripts/chequeo.py casos/<slug>` tiene que dar `"ok": true`. Abre la demo en celu (390 px) y en PC (1440 px), en español y en inglés, y falla con los errores de la sección 9. Los `avisos` se resuelven o se justifican en `diseno.md`.
- Después, capturas en 393, 1440 y 2560 px, y el recorrido completo en el celular y en la computadora. Una demo revisada solo en el celu, o solo en la PC, no está revisada.
- Cambiá el idioma y volvé a mirar: el español es más largo que el inglés y rompe cosas que en inglés entran.
- Abrí también `admin.html` en las dos pantallas.
- En cada pantalla del recorrido preguntate: ¿la imagen se ve más que el texto? ¿El texto está en un rincón tranquilo? ¿Esta sección se ve distinta de la anterior?

## 9. Errores que ya cometimos (y la regla que salió de cada uno)

Rama pidió el 8-dic-2026 que nadie repita un error anterior. Cada línea es un error real, con su caso. Lo que se puede medir lo frena `scripts/chequeo.py`; lo demás es de ojo y lo frena el director de arte.

| Qué pasó | Regla | Quién lo frena |
|---|---|---|
| El nombre de la marca iba chico en el encabezado y el hero decía otra cosa (8 dic, varias demos; Bocas Real Estate seguía así el 9 dic) | La marca es protagonista del hero: su logo real en grande, o su nombre como h1 aunque pase de 64 px | chequeo.py |
| Texto blanco sobre arena u orilla clara (The Experience, Surf Academy) | El texto va sobre una toma oscura o se mueve. Miralo en cada pantalla del recorrido | director de arte |
| Tours «a consultar» sin nada más (Crossing, Water Excursions) | Cada tour, clase o servicio lleva descripción, qué incluye, duración y precio si está publicado; si no, «te lo confirmamos por WhatsApp» y se anota pedírselo | chequeo.py avisa |
| La demo tenía menos que la web original (Tours Bocas: faltaban las suites) | Antes de diseñar, lista de TODO lo que la marca publica (web, Instagram, Google, Booking). La demo no puede tener menos. Rama las compara | director de arte, contra la web original |
| Habitaciones con una foto y «Consultar» (Tierra Verde, Divers) | Cada categoría con carrusel de fotos, descripción, camas o m², «Ver precio» y «desde US$X» con fuente y fecha; check-in y check-out, servicios y qué hay cerca con distancias | chequeo.py avisa |
| Demo solo en inglés para un público mezclado | Selector EN/ES, español de tú (Panamá, Costa Rica: nunca voseo), y la demo abre en el idioma del teléfono | chequeo.py |
| La dirección iba escrita sobre un video de olas (Ayanuka) | Sección «Cómo llegar» con el mapa de Google embebido (`maps?q=<marca>&output=embed`) y la dirección en texto oscuro sobre fondo liso | chequeo.py avisa |
| El plan decía «su web está suspendida» y andaba (Divers) | Nada sobre la web del cliente se afirma sin abrirla dos veces el mismo día | radiólogo |
| «La web se rompe en el celu» y no se rompía (Tours Bocas, Coral Bay) | Las fugas se prueban en celu real o en la Mac a 393 px, dos veces (skill del radiólogo) | radiólogo |
| Se vendió «reserva directa» a quien ya la tenía (Coral Bay) | Si ya reserva directo en 1 o 2 toques, el ángulo es otro: dron, contenido, medición | radiólogo |
| Fotos de 1000 px a pantalla completa (Divers, 6 dic) | Solo las tomas de Rama van a pantalla completa; las fotos del negocio, mitad y mitad o galería | chequeo.py avisa |
| Degradados que apagaban la foto, títulos gigantes al centro, Bodoni que no se leía (Divers, 6 dic) | Secciones 1, 2 y 3 de este estándar | director de arte |
| En el celu en español la página se corría 163 px de costado; en inglés no (Tierra Verde, encontrado el 9 dic: un `span:last-child` con `nowrap` agarraba el texto largo) | Se revisa en los dos idiomas y en las dos pantallas. 0 px de desborde en las cuatro combinaciones | chequeo.py |
| Demos «aprobadas» que nadie había abierto en la otra pantalla | Sin celu Y PC no hay APROBADA | director de arte |
| Un hero de baja resolución que a Rama le gustaba casi se cambia (Divers) | Si a Rama le gusta algo, no se cambia sin preguntarle, aunque rompa una regla | arquitecto |
| En el celu la primera pantalla tenía tres botones de reserva (encabezado, hero y barra fija de abajo) y tapaba la imagen (Tierra Verde, 13 dic) | Primera pantalla limpia: marca, idioma y UN solo botón en el hero. El botón del encabezado y la `.barra` de abajo aparecen recién al bajar (clase `bajo` en `html` pasado el 60 % de la pantalla) | director de arte |
| La barra fija de abajo (WhatsApp + Reservar) y el encabezado eran iguales en todas las demos: «siempre lo haces igual» (Rama, doc del 12 dic) | Sin `.barra`. WhatsApp flotante abajo a la derecha (`.wa-flota`) y menú de pantalla completa con la tipografía y el color de la marca. Esto reemplaza la parte de la `.barra` de la fila anterior | director de arte |
| A Rama le encantó la sección de Cayos Zapatilla de Tierra Verde y la quiere «en casi todas las webs» (doc del 12 dic) | Toda demo de Bocas lleva una sección a pantalla completa con una toma de dron de Rama del lugar (Zapatilla, Red Frog, Bocas Town) y un título corto. Para el hero, la mejor imagen que haya; si es un clip, mejor | arquitecto |
| Tarjetas con foto y un texto que describe la foto: «pones una hamaca y después describes que se ve una hamaca» (Pipa, doc del 12 dic) | Las fotos de galería van sin pie descriptivo. Solo se acepta un pie que suma un dato (lugar y fecha) | director de arte |
| El logo grande con fondo blanco en el hero repetía el logo del encabezado (Shanti, doc del 12 dic) | Si el logo ya está en el encabezado, el hero lleva el nombre en tipografía, no otra vez el logo | director de arte |
| Se armaron demos para marcas cuya web ya era más linda que la demo y funcionaba (Divers, The Experience, Bocas Real Estate, Ayanuka; Rama las dio de baja el 13 dic) | Si la web de la marca funciona y se ve bien, NO se hace demo web: se descarta o se cambia el ángulo (dron, agente de WhatsApp). Problemas menores no justifican una web nueva | buscador y radiólogo |
| Rama dejó su feedback escrito dentro del doc que le pasamos y nadie lo leyó (12 y 13 dic) | Antes de decir que no hay feedback, leer el texto de los docs entregados, no solo el chat | coordinador |

Cuando Rama corrija algo nuevo: 1) se arregla, 2) se suma una fila acá, y 3) si se puede medir, se suma el chequeo a `scripts/chequeo.py`. Así el error no depende de la memoria de nadie.

## 10. Movimiento: webs bien animadas

Pedido de Rama (8-dic-2026): que las demos se sientan vivas. Se pone con `python3 scripts/animar.py casos/<slug>` (se puede volver a correr), que suma, encima de los `.revela` de la demo:

- **Entrada del hero** por partes: etiqueta, nombre, bajada y botón suben uno detrás del otro.
- **Revelado escalonado** de todo lo que entra en pantalla: títulos, párrafos, listas, tarjetas (90 ms entre hermanos).
- **Fotos que entran con un zoom corto** (de 1,045 a 1), solo si no llegan al borde.
- **Texto que flota** unos 30 px sobre las imágenes a pantalla completa mientras bajás.
- **Barra de avance** fina arriba, con el color de la marca.
- **Cifras que cuentan** hasta su valor (el valor final es el que estaba escrito y verificado).
- **Botones y tarjetas que responden** al mouse y al toque.

Los límites no cambian: solo `transform` y `opacity`, nada de scroll secuestrado ni de `background-attachment: fixed`, todo se apaga con `prefers-reduced-motion`, y sin JS se ve todo. El movimiento acompaña a la imagen: si distrae de la foto, sobra. Si una demo pide algo propio (un carrusel que avanza solo, un video que arranca al entrar), se suma en su `index.html` y se anota en `diseno.md`.

## 11. Panel del dueño

Cada demo lleva `admin.html` (`python3 scripts/admin.py casos/<slug>`, detalle en `scripts/LEEME.md`): visitas, de dónde llegan, qué miran y cuántos escriben, con **datos de muestra marcados como muestra** y la lista de lo que se conecta después (Google Analytics 4, perfil de Google, píxel de Meta). Los `items` del panel son lo que la demo muestra de verdad. Nunca un número presentado como real.

## 12. Fotos del Instagram de la marca

`python3 scripts/fotos_ig.py <cuenta> casos/<slug>` baja las fotos de los 6 posteos públicos más nuevos (con carruseles) y deja `fotos-ig/indice.json` ordenado por me gusta y resolución. Elegí mirándolas: la más votada no siempre muestra lo que vende. Son fotos de la marca para SU demo; en `diseno.md` va de qué posteo sale cada una. Las de menos de 1000 px, solo en galería chica.
