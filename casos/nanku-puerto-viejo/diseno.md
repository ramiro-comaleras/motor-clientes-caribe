# Diseño · Nanku (30 dic 2026)

**Dirección visual:** su propia carta manda. El carbón de la tapa y del logo (#2e2c2d), el papel crema de las páginas (#fffdf0), el marco negro con sombra dura de cada hoja y los títulos en mayúsculas espaciadas. De acento, el turquesa de las sillas de cuerda de la terraza (#16a394) y el ámbar del cartel de neón del salón (#f6cf8b). Un lugar de playa, cómodo y sin vueltas: nada de restaurante fino.

**Tipografía:** Young Serif (títulos) + DM Sans (texto). La carta de Canva usa una serif firme y pesada para los títulos y DM Sans para las descripciones; Young Serif es su pariente en Google Fonts y se lee en el celu. El nombre no va en tipografía: va **su logo real**, sacado de la tapa de la carta (blanco, con fondo transparente).

**Idioma:** la carta y los posteos están en español de vos; las reseñas de Google llegan en español y en inglés. Selector ES/EN, abre en el idioma del teléfono. Español de tú (Costa Rica), aunque ellos escriben de vos: avisarle a Rama por si prefieren su tono. El inglés de la carta es traducción nuestra: tienen que revisarla.

**Marca en el hero:** el logo como h1 (289 px de ancho en celu, 300 px en PC, dentro de la primera columna para no pisar el plato). En el encabezado no hay logo: el nombre «Nanku» aparece recién al bajar.

**Primera pantalla limpia:** idioma, Menú y un solo botón («Ver la carta»). El botón «La carta» del encabezado aparece al bajar y solo en PC. Sin barra abajo; WhatsApp flotante. Menú de pantalla completa en carbón, con el marco fino de su carta.

## Secciones y composición
1. Hero · A con video. En celu, cuatro planos de su reel del 8 oct 2026 con zoom lento (720×1280, 8,3 s): el café frente al mar, la terraza, el rice and beans con langosta bajo el neón y la playa. En PC, un tríptico de tres columnas verticales (1920×1080, 9,7 s) con los mismos planos. Es tríptico porque todo su material es vertical de 720 px: cada columna se ve a su tamaño y no se estira un video chico a 1440 px. Los planos del reel duran cinco cuadros cada uno; por eso van como foto con zoom lento y fundido, no como video corrido.
2. Cinta · carbón · plato del día ₡3.300, desayunos desde las 7, rice and beans, sushi los lunes, cocteles.
3. Plato del día · C · foto de los casados saliendo de la cocina + el precio grande + tres renglones + «¿Qué hay hoy?» por WhatsApp.
4. La carta · la pieza central · hoja crema con marco negro como la suya, nueve pestañas (desayunos, almuerzos, para picar, entre panes y tacos, bowls, especiales, sushi, café y jugos, cocteles) y 73 renglones con precio. Sin JavaScript se ven todas las secciones una debajo de otra.
5. Platos · D · cuatro fotos (langosta, desayuno, bowl, rice and beans), carrusel con scroll-snap en celu y fila escalonada en PC, sin pies de foto.
6. Separador · B · toma de Rama `bocas-bote-atardecer-seguimiento`: «El Caribe, de fondo». Es de Bocas del Toro y la página lo dice. Se funde con el respiro.
7. Respiro · E · carbón, con la frase de una reseña de Google.
8. El lugar · D escalonada · terraza, playa y salón desde la calle + tres líneas.
9. Datos · F · 4,3 / 1.626 / 106 reseñas que nombran el mar / 7–11.
10. El bar · C oscura, con la foto al otro lado · mesa de noche + tres renglones de cocteles + enlace a la pestaña de cocteles.
11. Grupos y cómo llegar · formulario (día, hora, personas) que arma el WhatsApp, «Llamar al 8835 4041», horario, dónde estacionar y mapa de Google con la dirección en texto oscuro.

Composiciones distintas: A, C, D (dos variantes, separadas), B, E, F. Ninguna se repite seguida.

## Fugas tapadas
1. **La carta es una presentación de 10 páginas** → la carta entera en una sola página: nueve pestañas que se tocan con el pulgar, letra de 14,5 a 18,5 px, precio alineado a la derecha.
2. **Quien los busca en Google no llega a la carta** → esta página es el «sitio web» que le falta a la ficha. Ponerla en la ficha es parte de la instalación, no de la demo.
3. **Solo en español y sin por dónde escribir** → selector ES/EN en toda la página, WhatsApp flotante con texto precargado, «¿Qué hay hoy?», «Pregunta por un plato» y el aviso para grupos.

## De dónde sale cada cosa (fuente)
| Qué | Fuente |
|---|---|
| Todos los platos, descripciones y precios de la carta | su carta en Canva (nanku.my.canva.site/nanku-men-tama-o-original), leída entera el 30 dic 2026: texto en radiografia/carta-canva.json, capturas en radiografia/. La página de sushi es una imagen y se leyó de la captura |
| fotos/logo.png | la tapa de esa carta (logo blanco sobre carbón), recortado y con el fondo hecho transparente |
| hero-vertical.mp4, hero-horizontal.mp4; fotos langosta, bowl, playa, fachada, terraza-sombra, noche | su reel DePau-gz_Fp (8 oct 2026), cuadros sueltos. La marca de agua chica del reel («Vacaciones en Nanku») se borró de cada cuadro. No se usó ningún plano con clientes en primer plano ni el plano aéreo (no se sabe si es de ellos) |
| fotos casado, gallo-pinto, rice-and-beans | su reel DfFvNTzTrcG (29 oct 2026, «Abrimos todos los días»), recortados por debajo del rótulo del día |
| «Restaurante · Cafetería · Bar», «en el centro de Puerto Viejo», «todos los días de 7 am a 11 pm», plato del día ₡3.300 | su bio de Instagram, leída el 30 dic 2026. Google dice lo mismo del cierre («Cierra a las 11 p.m.») |
| «Frente al mar» | sus posteos («📍 Puerto Viejo, frente al mar») y 106 reseñas de Google que nombran el mar |
| Almuerzos «desde el mediodía» | la carta dice «disponible a partir de las 12 am»; se entiende mediodía. A confirmar |
| Sushi los lunes de 5 a 9 pm | página 9 de la carta |
| 4,3 · 1.626 reseñas; 106 menciones de «mar»; temas de las reseñas | Google Maps, 30 dic 2026, 20:13 de Panamá (radiografia/google-maps.json) |
| «Bueno, bonito y barato» | reseña de Google de hace dos meses («es un lugar las tres B, bueno, bonito y barato»). Va sin el nombre de quien la escribió |
| «Se puede pagar con tarjeta», «estacionar en la orilla de la calle» | reseña de Google de hace tres meses. A confirmar con ellos |
| Opciones vegetarianas | la carta (nachos vegetarianos, tacos de vegetales, gyosas veggie) |
| Baldes de cerveza, partidos en pantalla | sus reels del 20 y del 17 nov 2026 |
| Dirección | ficha de Google |
| Teléfono 8835 4041 | ficha de Google |
| Toma del separador | `biblioteca-web/bocas-bote-atardecer-seguimiento` (Rama) |

## Precios sin publicar y cosas para pedirle a la marca
- **El número de WhatsApp.** Los botones abren wa.me con el 8835 4041, el celular de la ficha de Google: no se pudo verificar que tenga WhatsApp. Es lo primero a confirmar antes de mostrarles la demo.
- **El pargo:** la carta no trae su precio (entero de 250 g o 450 g, y en el rice and beans dice «consultar»). La demo dice «te lo confirmamos por WhatsApp». El coco loco no trae descripción.
- **Si toman reservas.** La demo no promete reserva: ofrece «avisar» que viene un grupo. Si no guardan mesas, se cambia por un botón de consulta.
- El horario: la bio y Google dicen hasta las 11 pm; su reel del 29 oct decía hasta las 10 pm.
- Las fotos y los videos originales (lo de la demo sale de cuadros de reels de 720 px), sobre todo de los platos de la carta que no tienen foto: sushi, cocteles, tablas.
- La carta en inglés la tradujimos nosotros: que la revisen.

## Lo que la demo no muestra, a propósito
- Las caras de los clientes y del equipo que aparecen en sus reels, y las reseñas con nombre y apellido.
- Los posteos de terceros de su grilla (Afrotican Vibes, Azúcar Fest, Jamvill, creadores de viajes) y los sorteos.
- El rice and beans figura dos veces en su carta (almuerzos y especiales) y las papas y los nachos también: en la demo van una sola vez.
- El coctel «La Descontrolada» y los baldes de Sol con precio: no están en la carta, solo en reels.

## Números del chequeo
`chequeo.py`: ok, 0 errores, 0 px de desborde en celu y PC, español e inglés. Aviso único: precios sin publicar (el pargo, anotado arriba). `captura.py`: 0 px de scroll horizontal, sin errores de consola, sin contenido invisible, ninguna foto pixelada. En PC las fotos de 720 px se muestran a 613 px como mucho. A 2560 px el tríptico del hero queda a 853 px por columna (1,3 veces su tamaño) y se deja así, igual que en Lidia's Place.
