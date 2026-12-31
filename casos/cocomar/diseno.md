# Diseño — Cocomar (demo del 30-dic-2026)

**Dirección visual en una línea:** la carta de Cocomar hecha web: su negro, su amarillo y su naranja, sus fotos de plato sobre la mesa de madera y la carta completa con precios que hoy no abre.

## Tipografía
- Títulos: **Fugaz One**. La carta impresa de Cocomar titula con una sans gruesa e inclinada («ENTRADAS», «PLATOS FUERTES»); Fugaz One es la de Google Fonts que más se le parece. Es pesada a propósito: sale de la marca, no del punto de partida «casa caribeña» (Fraunces), que ya usó Sol del Caribe a 4 km. Se usa en tamaños contenidos (h2 de 30 a 44 px).
- Texto: **Poppins**, la misma familia de los nombres de plato y descripciones de su carta.
- El h1 es el nombre «Cocomar» (58 a 102 px): pasa de 64 px porque la marca es la protagonista del hero (regla del 8-dic). El logo real va en el encabezado, en su círculo blanco, como lo usan ellos en el Linktree; por eso el hero lleva el nombre en tipografía y no otra vez el logo.

## Colores (sacados de su carta y su logo)
negro #171310 · amarillo #f7d51d · naranja #f05a23 · verde #1e8f4a · azul de la ola #1f6fb5 · rojo de la estrella «Best Seller» #e3262d · crema #fff9e8

## Secciones y composición
1. Hero — A con video. Celu: video vertical de su cocina a pantalla completa. PC: foto de su carta (62 %) + el mismo video en una ventana vertical (38 %), porque solo publican material vertical.
2. Franja de hoy (amarilla): «Hoy abrimos de 12 a 9» o «Hoy jueves descansamos», calculado con la hora de Costa Rica.
3. El lugar — dos fotos escalonadas (mural y rótulo) + texto y lista.
4. Portada de la carta — A, foto de su carta a pantalla completa (2.400 px).
5. La carta — fondo negro como el centro de su carta: 7 grupos, 36 renglones con precio, estrellas de «Best Seller», atajos fijos por grupo. Después, D: tira de 6 cuadros de su cocina (carrusel en el celu).
6. Toma de Rama — B, `playa-palmeras-botes-revelado` (dron de Bocas), rotulada como «toma de muestra»: es el pie para vender el dron de Puerto Viejo.
7. Respiro — E, naranja, con una frase textual de su posteo del 10-nov-2026.
8. Rice and beans — C, mitad y mitad al borde con foto de su carta.
9. Datos — F, amarillo: 4,7 · 1.080 · 23,6 mil y lo que más nombran las reseñas.
10. Para llevar — texto + dos placas de su posteo del 4-nov-2026 (el rice and beans que viajó a Portugal).
11. Pedir y llegar — formulario de pedido para llevar que arma el mensaje de WhatsApp, «Preguntar si hay mesa», teléfono, mapa de Google, dirección en texto oscuro, horario de la semana con el día de hoy marcado y botón de Waze (su mismo enlace).
Composiciones distintas: A, dúo, A, lista, D, B, E, C, F, dúo, formulario. Ninguna repetida seguida.

## Qué hace con cada fuga
1. **La carta no abre (PDF de 533 MB):** la carta entera está en la página, en texto, con precios, en español e inglés. Pesa lo que pesa una página.
2. **Sin web ni forma de avisar:** todo en un lugar (carta, horario, mapa, teléfono) y dos caminos por WhatsApp con el mensaje escrito: pedir para llevar con hora de retiro y preguntar si hay mesa. No se promete reserva: no consta que tomen reservas.
3. **Anuncio sin medición:** los botones ya disparan eventos (`fbq` y `gtag` si existen) y el panel del dueño (admin.html, datos de muestra marcados) muestra qué se mediría. El píxel y GA4 se instalan al entregar.

## De dónde sale cada dato
- **Carta y precios:** PDF «MENU COCOMAR ESPAÑOL» de su Drive público (enlazado desde linktr.ee/Cocomar; creado el 3-jul-2026, título interno «MENU COCOMAR FINAL2026»), leído el 30-dic-2026. Copiados tal cual, en colones. El pargo entero figura «Consultar precio»: en la demo va «A consultar» (pedírselo). «Bebidas caribeñas ₡2.300» se abrió en sus dos renglones (hiel y flor de Jamaica).
- **Nombres en inglés:** los platos fuertes salen de su carta en inglés, que se ve en su reel del 10-nov-2026 («Chicken in caribbean sauce», «Oxtail in caribbean sauce», «Seafood dish»…). El resto es traducción nuestra: revisarla contra su PDF en inglés (469 MB, no se bajó).
- **Horario:** ficha de Google del 30-dic-2026 (12 a 9 p. m., jueves cerrado).
- **Dirección y teléfono:** Google (ruta 256, +506 2750 3227). Coordenadas de Waze: las de su propio Linktree.
- **4,7 · 1.080 reseñas y palabras más nombradas:** Google Maps, 30-dic-2026. **23,6 mil:** Instagram, 30-dic-2026.
- **Frases:** «Comida auténtica caribeña en el corazón de Puerto Viejo» es la descripción de su Linktree. «Nuestro tradicional rice & beans preparado con leche de coco y especias caribeñas» es de su carta. La cita del respiro y la historia de Portugal son de sus posteos del 10-nov y 4-nov-2026.

## De dónde sale cada foto y cada video
- `hero-vertical.mp4` y `.jpg`, `fotos/cocina-2` a `-6.jpg`: su reel propio del 2-sep-2026 (DczK28DP2NB), del segundo 7,5 al 16,3: solo cocina y platos, sin caras ni rótulos.
- `fotos/pollo-coco-curry.jpg`, `pollo-caribeno.jpg`, `camarones-coco-curry.jpg`, `sopa-mariscos.png`: las fotos incrustadas en el PDF de su carta (4.200 a 4.800 px; achicadas a 2.400).
- `fotos/mural.jpg`, `fachada.jpg`, `costilla.jpg`: cuadros del reel del 10-nov-2026 publicado en su cuenta (Dfi0ZOTvJ9J, el mismo que usan de anuncio), recortados para dejar afuera los rótulos y a la creadora. Son de 720 px: van chicos (dúo y tira).
- `fotos/portugal-0.jpg` y `-3.jpg`: placas 1 y 4 de su posteo del 4-nov-2026 (DfVjk3LGAaP).
- `logo-cocomar.jpg`: la foto de perfil de su Linktree (439 px).
- `playa-palmeras-botes-revelado-*`: toma de Rama, de `biblioteca-web/`.
- Cada foto se usa una sola vez. No hay stock ni imágenes generadas.

## Avisos del chequeo y decisiones
- **WhatsApp sin número:** Cocomar no publica WhatsApp. Los botones abren WhatsApp con el mensaje ya escrito y sin destinatario (la persona elige el contacto), para no mandar mensajes a un número equivocado. Al entregar va su número. **Pedírselo.**
- Las fotos de 720 px de la tira se muestran a 273–290 px de ancho: dentro de su tamaño.
- En PC la foto del hero lleva un zoom lento de 1,02 a 1,10 y está corrida hacia arriba para que el título no tape el plato.
- Lo que publican y NO está en la demo: la entrevista de Teletica (el texto no nombra a Cocomar; el video no se vio) y los enlaces a Restaurant Guru y Tripadvisor (son de terceros). El afiche de horarios de fiestas se resumió en el horario.

## Falta pedirle a la marca
Número de WhatsApp · precio del pargo entero · si toman reservas o es solo por orden de llegada · confirmar la carta en inglés · fotos del salón sin gente · quién decide.

## Números (30-dic-2026)
Celu 390 px y PC 1440 px: desborde 0 px, 0 errores de consola, 0 contenido invisible, 0 fotos pixeladas. Probado también a 2560 px y en inglés (0 px de desborde).
