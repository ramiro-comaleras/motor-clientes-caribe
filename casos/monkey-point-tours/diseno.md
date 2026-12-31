# Diseño · Monkey Point Tours (30 dic 2026)

**Dirección visual:** su logo y su lancha. Fondo verde selva casi negro (#0d231c, el círculo del logo), y los tres colores del casco de la «Kimerly» y de las letras del logo: rojo (#d93a2b), amarillo (#f7c531) y verde (#1c7a52), más el esmeralda del agua de Playa Sonny Boy (#16b596), sobre crema. La franja de tres colores del casco es la firma de la página: va en el ícono del menú, en cada enlace del menú, en el respiro y en el pie.

**Tipografía:** Archivo, una sola familia en dos anchos: ancha (118 %), en mayúsculas y peso 700 a 800 para títulos; normal para el texto. Es el punto de partida «surf, joven, aventura: Archivo (ancha)» del estándar y sale de sus afiches, que titulan en mayúsculas gruesas y redondas («CAMINATA EN CAHUITA») y de las letras del logo. No se usa la letra manuscrita de sus afiches: en títulos largos no se lee.

**Idioma:** selector ES/EN, abre en el idioma del teléfono. Español de tú (Costa Rica), nunca voseo. Las reseñas vienen en cinco idiomas y sus afiches ya salen en español y en inglés; el afiche de Cahuita cambia con el idioma.

**Marca en el hero:** «Monkey Point Tours» como h1 (40 px en celu, 64 px en PC), con «Point» en amarillo como en el logo. El logo redondo va chico en el encabezado (la única versión pública mide 150 px) y no se repite en el hero.

**Primera pantalla limpia:** logo, idioma, menú «Tours» y un solo botón («Reserva tu tour»). El «Reservar» del encabezado aparece al bajar y solo en PC. Sin barra abajo; WhatsApp flotante.

**Hero propio de esta demo:** todo el video de la marca es vertical (720 × 1280). En el celu va un solo video de 8,3 s (el bote desde el aire, la estela desde el aire y el acantilado). En la PC, en vez de estirar un vertical, el hero son tres ventanas verticales una al lado de la otra: el bote desde el aire (video), su foto del islote (zoom lento por CSS) y el acantilado (video en ida y vuelta para que el loop no salte). Cada ventana se muestra a 476 px en 1440 y a 850 px en 2560: a ese último ancho el video se ve algo blando y se deja así porque es su mejor material.

## Secciones y composición
1. Hero · A con video (tres ventanas en PC).
2. Cinta oscura · «Agencia familiar de ecoturismo» y las tres zonas.
3. Delfines y Punta Mona · C, foto a la izquierda (su lancha, 1536 px al 52 %) + ficha: qué se ve, qué incluye, duración y precio por WhatsApp, y el aviso de que los delfines son libres.
4. Snorkel en el arrecife · C invertida, con video (su agua transparente de Manzanillo) + ficha.
5. Separador · B · toma de Rama `arrecife-manglar-cenital`: «El Caribe desde arriba». Es de Bocas del Toro y la página lo dice: «Toma de dron de muestra de Rama Lab, en Bocas del Toro. La de Punta Mona se filma con ustedes». Es la puerta para ofrecer el dron en el viaje.
6. Más salidas · bitácora numerada sobre verde selva (combo, Laguna de Gandoca, finca de Punta Mona, Cahuita, nocturna, equipo y kayaks), cada una con su descripción y su enlace que abre WhatsApp con la pregunta escrita + su afiche de Cahuita al costado.
7. Galería · D · seis fotos en tira (carrusel con scroll-snap), sin pies.
8. Respiro · E · verde, con su frase: «Ven a recorrer este rincón del Caribe con nosotros».
9. Datos · F · 4,9 / 153 / 6.954 + lo que más nombran las reseñas + «casi todas nombran a Bett y al capitán Greivin».
10. Reserva y cómo llegar · formulario (tour, día, personas) que arma el WhatsApp, «Llamar», foto del puesto, mapa de Google y dirección en texto oscuro.

Composiciones distintas: A, C (dos variantes), B, lista, D, E, F. Ninguna se repite seguida, salvo las dos C, que van espejadas y una es foto y la otra video.

## Fugas tapadas
1. **No tienen web y otros venden su paseo en línea** → esta página, en español y en inglés, con su nota de Google y su propio material.
2. **Lo que venden no está junto en ningún lado** → las ocho actividades en una sola página, cada una con su descripción y lo que se sabe que incluye.
3. **Cada reserva arranca de cero** → formulario que abre WhatsApp con tour, día y personas ya escritos, y un enlace por salida con la pregunta armada.

## De dónde sale cada cosa (fuente)
| Qué | Fuente |
|---|---|
| hero-vertical.mp4, hero-a.mp4, hero-b.mp4; fotos playa-aerea, mono, fruta, playa-arbol, orilla | su reel Dd8-YqqzdsQ (Playa Sonny Boy, 1 oct 2026). El texto del posteo agradece el video a @raquelalvaradomurillo: no lo filmaron ellos. Se dejaron afuera los 2 segundos en que se ven pasajeros |
| agua.mp4 | su reel DffcpxvvFNu (8 nov 2026), recortado por debajo del rótulo «Manzanillo 8 de Noviembre» |
| fotos/puesto.jpg | cuadro final de su reel DeIDGf1J2wr (5 oct 2026), sin la creadora que lo presenta |
| fotos/bote.jpg, isla.jpg, bote-colores.jpg | fotos subidas por «Monkey Point Tours» a su ficha de Google (ene 2023); se comprobó el autor de cada una. Las fotos de clientes de la ficha no se usaron |
| fotos/cahuita-es.jpg y cahuita-en.jpg | su afiche del posteo Dc9IZetFh_g (6 sep 2026), recortado arriba de la ola del pie. El afiche dice «Elegí»: es su texto, no el de la demo |
| fotos/logo.jpg | foto de perfil de Instagram (150 px) |
| «Agencia familiar de ecoturismo» | bio de TikTok («Family Ecotourism Agency») |
| Tucuxi, nariz de botella y pintados | texto de su posteo del 24 nov 2026 |
| Lancha con techo, parada en la playa de Punta Mona, fruta | reseñas de Google («la embarcación tiene techo», «nos ofrecieron frutas», «a boat with shade») |
| «A la que no se llega en carro» | la playa de Punta Mona solo se alcanza en bote o caminando unas 3 horas (descripción del mismo paseo en Expedia, vista el 30 dic 2026) |
| «Los delfines… no todos los días se dejan ver» | una reseña cuenta dos salidas sin verlos; varias destacan que no los molestan |
| Snorkel: equipo incluido, peces, corales, mantarrayas, tortugas, estrellas de mar | reseñas de Google y los temas que cuenta Google («corales» 5) |
| Combo; Laguna de Gandoca con guía local; finca de Punta Mona; caminata nocturna | reseñas de Google (radiografia/resenas-google.json) |
| Caminata en Cahuita: 2,5 horas por Playa Blanca o de extremo a extremo | texto de su posteo del 6 sep 2026 |
| Equipo de snorkel y kayaks en el puesto de la plaza | subtítulos y cuadros del reel del 5 oct 2026. No queda claro si es alquiler suelto o parte de los tours: confirmar |
| «Ven a recorrer este rincón del Caribe con nosotros» | texto de su posteo del 1 oct 2026 |
| 4,9 · 153 y la cuenta de temas | Google Maps, 30 dic 2026 |
| 6.954 seguidores | embed público de Instagram, 30 dic 2026 |
| Bett y el capitán Greivin | nombres de pila que repiten las reseñas públicas de Google |
| Plaza de Manzanillo, banderines, frente a la playa | reel del 5 oct 2026 |
| «Al final de la ruta 256, a unos 13 km de Puerto Viejo» | mapa de Google |
| Teléfono y WhatsApp +506 6125 8674 | Google, TikTok y su afiche; las reseñas dicen que reservaron por WhatsApp |
| Toma del separador | `biblioteca-web/arrecife-manglar-cenital` (Rama, Bocas del Toro) |

## Precios sin publicar y cosas para pedirle a la marca
- **Precio, duración, horario de salida y qué incluye cada tour**: no publican nada de eso. La demo dice «te lo confirmamos por WhatsApp» y cada botón pregunta justo eso.
- **Falta foto de delfines**: es el tour que más venden y no hay una sola imagen propia de delfines en lo que se ve sin sesión (el reel del 24 nov es de otra cuenta). La sección muestra su lancha. Pedirles fotos o video de delfines, y de snorkel bajo el agua.
- Fotos de la Laguna de Gandoca, de la finca y de la caminata nocturna: esas tres salidas van solo con texto.
- El logo en buena calidad.
- Confirmar si el equipo de snorkel y los kayaks se alquilan sueltos.
- Dron de Punta Mona, el arrecife y la lancha: el separador usa una toma de muestra y lo dice.

## Lo que la demo no muestra, a propósito
- Los pasajeros del reel y las fotos que subieron clientes a Google.
- Reseñas con nombre y apellido.
- Horarios: Google muestra un horario que no cierra («abre a las 12:30 a.m.») y no hay otro publicado.

## Números del chequeo
`chequeo.py`: ok, 0 errores, 0 px de desborde en celu y PC, español e inglés. Aviso único: precios sin publicar (anotado arriba). `captura.py`: 0 px de scroll horizontal, sin errores de consola, sin contenido invisible, ninguna foto pixelada; avisa cuatro cuadros de 720 px en la galería del celu, que se muestran a 281 px.
