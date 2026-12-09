# Diseño · Divers Paradise Boutique Hotel

## Quinta vuelta: pedido de Rama (6 dic 2026, 18:49 en Panamá)
- Hero: vuelve la foto del hotel al anochecer con el barco del centro de buceo, con zoom lento en loop (20 s, ida y vuelta). Rama la prefiere a la toma aérea, aunque es de 1000 px y se estira en pantallas grandes.
- **Tipografía: DM Serif Display + Manrope** (también es de la fila "náutico, buceo, muelle" del estándar). Se cambió Bodoni Moda porque sus trazos finos no se leían sobre las imágenes. DM Serif Display tiene el mismo aire clásico del logo, pero con trazos firmes.
- Legibilidad sobre imagen: super-etiquetas en blanco 700, bajadas en blanco 500 y sombra de texto un poco más marcada.
- Difuminados más chicos: transiciones de 48 a 72 px, y los bordes fundidos de las fotos mitad y mitad pasan del 30 % al 14 % del ancho (6 % arriba y abajo).
- Se quitaron de la carpeta las tomas bocas-atardecer-aerea-alta, que ya no se usan.

## Cuarta vuelta, con estandar-rama.md (6 dic 2026, 23:33 UTC)
**Dirección visual:** cuaderno de bitácora de un hotel de buceo: azul de la bahía de noche (#0f2a33) como color oscuro de la marca, rojo de sus techos (#a3232b) solo en los botones principales, crema y arena de fondo. Texto chico en un rincón; la imagen manda.

**Par tipográfico: Bodoni Moda (títulos, 400) + Manrope (texto).** Es la fila "náutico, buceo, muelle" del estándar. Por qué Bodoni Moda: el logo del hotel (visto en su Instagram) es un serif clásico en mayúsculas, y el Bodoni de alto contraste recuerda a los nombres pintados en los cascos y a las cartas náuticas. Con espaciado leve (0,02 em) y en mayúsculas con 0,14 em para el nombre del encabezado, se ve de un hotel boutique y no de una cadena. Manrope es limpia, de buena lectura en el celular, y sus mayúsculas espaciadas funcionan para las super-etiquetas y los botones. Se descartó DM Serif Display porque es más pesada y no combina con lo delgado del logo.

**Composición por sección (ninguna repetida seguida, seis distintas):**
1. Hero · A: toma de Rama bocas-atardecer-aerea-alta (horizontal, y su vertical en el móvil). Texto abajo a la izquierda: "Sobre el agua".
2. Reserva: franja de formulario (fuga 1).
3. El hotel · C: aérea del hotel al borde izquierdo, borde fundido.
4. Buceo · A: toma de Rama arrecife-manglar-cenital. **Falta foto bajo el agua: pedírsela al hotel** (no hay en su web, en HotelsCombined ni en sus 22 últimos posteos de Instagram).
5. Centro de buceo · D: galería de 3 fotos con epígrafe (carrusel en el móvil).
6. Habitaciones · C invertida: foto al borde derecho con la lista al lado.
7. Bocas Town · B: toma de Rama bocas-town-pilotes-aerea-alta con título corto abajo al centro.
8. Pier 19 · C sobre azul: foto del restaurante al borde izquierdo.
9. Datos · F: 24 habitaciones · 4,7 en Google (336 reseñas) · 1,3 km del aeropuerto (fuentes abajo).
10. Cierre · E: respiro en azul con "Tu habitación sobre el agua" y los dos botones.

**Números (393, 1440 y 2560, script propio con Playwright):** scroll horizontal 0, errores 0, fotos estiradas 0. Título del hero 56 px en escritorio y 32 px en el móvil; títulos de sección 43 a 44 px. Bloques de texto al 39 % del ancho en 1440 y al 22 % en 2560; empiezan al 64 a 66 % del alto en 1440 y al 78 % en 2560. Degradado 0,72 → 0,52 → 0,32 → 0,16 → 0,05 → 0 en el 54 % inferior; transiciones de 80 a 112 px.

**Hero:** ahora es una toma de Rama (1920 px), así la imagen ya no se estira. La foto del hotel al anochecer se dejó de usar.
- Se quitaron de la carpeta las tomas que ya no se usan (bocas-atardecer-muelles-aerea-alta).

## Tercera vuelta (reabierta por Rama, 6 dic 2026, 23:16 UTC)

## Tercera vuelta (reabierta por Rama, 6 dic 2026, 23:16 UTC)
- **Falta foto bajo el agua: pedírsela al hotel.** Revisé su web (caída), la galería de HotelsCombined (26 fotos) y los 22 últimos posteos de @diversparadiseboutiquehotel vistos por el embed público: ninguna foto bajo el agua. La sección de buceo abre con la toma de Rama arrecife-manglar-cenital, como pidió.
- Mitad y mitad: todas las fotos con el mismo ancho `min(56vw, 960px)` y alto `min(70vh, 640px)`, pegadas al borde, con degradado en el lado del texto y arriba y abajo. Sin escalones.
- Ninguna foto del hotel se muestra más grande que su tamaño real (1000×666) en 390, 1440 ni 2560: galerías con tope de 1560 y 1640 px de ancho. A pantalla completa solo van las tomas de Rama.
- Transiciones: los videos se funden arriba y abajo con el color de la sección vecina (80 a 160 px). Las fotos no llevan radio en ningún lado.
- Excepción: el hero sigue con la foto del hotel de 1000 px a pantalla completa (×1,44 en 1440 y ×2,56 en 2560) porque Rama pidió que quede como está. Alternativa lista: la toma bocas-atardecer-muelles-aerea-alta.
- Español con tú (Panamá), no voseo: "Reserva", "Consulta".
- En el Instagram hay fotos de platos de Pier 19, pero con texto encima y en URLs que vencen: no se usaron.

## Versión revista (reabierta por Rama, 6 dic 2026)
- Hero igual (foto del hotel al anochecer con zoom lento).
- Debajo, bloques alternados: mitad y mitad al borde (hotel, habitaciones con la lista al lado, cierre), 3 separadores de video a pantalla completa con tomas de Rama copiadas de biblioteca-web/ (arrecife-manglar-cenital para buceo, horizontal y vertical; bocas-atardecer-aerea-alta horizontal + bocas-atardecer-muelles-aerea-alta vertical para Pier 19; bocas-town-pilotes-aerea-alta horizontal para ubicación) y galerías a todo el ancho (carrusel con scroll-snap en el móvil).
- Las fotos del hotel (1000 px) ya no van a pantalla completa. La foto del atardecer pasó a la galería de Pier 19.
- Videos con preload="none": arrancan al entrar en pantalla y frenan al salir; con prefers-reduced-motion queda el poster.
- Números: scroll horizontal 0, errores 0, invisibles 0 en móvil y escritorio; única imagen estirada: la del hero.
- Las tomas de Rama son genéricas de Bocas: los textos sobre ellas no dicen que muestren el hotel.

## Versión 1

**Dirección visual:** casa de muelle caribeña: rojo de sus techos (#a3232b), azul de la bahía de noche (#0f2a33) y blanco cal; Young Serif en los títulos + Figtree en el texto; editorial, mucho aire.

## Números (captura.py, 6 dic 2026)
- Móvil 390: scroll horizontal 0 · errores de consola 0 · invisibles tras scroll 0 · 1 imagen marcada como estirada (el hero: 1000 px mostrados a 393×749 a ×2).
- Escritorio 1440: scroll horizontal 0 · errores 0 · invisibles 0 · 3 imágenes estiradas (hero, atardecer y cierre: 1000 px a todo el ancho).
- Fotos repetidas: 0. Hero SIN video (decisión de Rama: biblioteca-web vacía): foto del hotel al anochecer con zoom lento de 18 s; con `prefers-reduced-motion` queda quieta.

## Fugas de la radiografía
1. **Sin reserva directa:** bloque "Consultá tus fechas" arriba de todo (llegada, salida, huéspedes, habitación) que arma un WhatsApp a recepción con todo escrito; botón "Reservá directo con el hotel" en el hero, en el cierre y en la barra fija del móvil; cada habitación tiene "Consultar →" que la preselecciona. Es el paso previo a un motor de reservas real (Cloudbeds o similar) que se le ofrece en la llamada.
2. **Link de la bio a "Account Suspended":** la demo es la web que reemplaza ese link; mensajes de WhatsApp precargados dicen "Vengo de bocasdiversparadise.com" para que sepan de dónde llegó la consulta.
3. **Cero medición:** no se pone píxel ni GA4 en una demo (no es su cuenta); se deja para la propuesta: GA4 + píxel de Meta + evento en cada botón de WhatsApp.
Extra: bilingüe EN/ES (detecta el idioma del navegador y guarda la elección).

## De dónde sale cada dato
- **Fotos (13):** galería del hotel en HotelsCombined (fotos que el hotel cargó en Expedia Group), servidas desde content.r9cdn.net/himg/… a su tamaño original (1000 px, dos de 2000 px). Se usan por URL absoluta porque publicar.py solo sube index.html y videos. Riesgo: si Kayak/HotelsCombined cambia esas rutas, las fotos dejan de cargar; revisar antes de que Rama mande la demo.
- **Dirección "Calle 4ta con Avenida Sur, Isla Colón", teléfono +507 6611 2760, entrada 15:00 / salida 10:00, aeropuerto a 0,8 mi (1,3 km):** HotelsCombined, 6 dic 2026.
- **Habitaciones y medidas** (King Balcony Town View 269 ft² = 25 m², Twin Balcony Caribbean Sea View 269 ft² = 25 m², King Suite Balcony Oceanfront 280 ft² = 26 m², Twin Balcony Limited View sin medida), aire acondicionado y TV: HotelsCombined, 6 dic 2026. Se dejaron los nombres en inglés como los publica el hotel.
- **24 habitaciones en 3 pisos:** ficha.md (listados de OTAs). **4,7 en Google con 336 reseñas:** ficha.md.
- **Centro de buceo propio:** ficha.md + reseña en HotelsCombined ("The Diving center belongs to the Hotel"). **Snorkel:** servicios en HotelsCombined. **Pier 19 restaurante y bar:** ficha.md + HotelsCombined.
- **WhatsApp:** se usa el +507 6611 2760 en wa.me. **No se pudo verificar** que ese número tenga WhatsApp: confirmarlo en la llamada.
- **Precios:** no se muestran (cambian por fecha y proveedor). No hay reseñas citadas, premios ni años.
- Textos de ambiente ("Cada tarde termina en el muelle", etc.) describen lo que se ve en sus fotos, no son datos.


## Ronda de ajustes de Rama · 8 dic 2026

Pedido de Rama tras revisar desde el celu. Qué cambió:
- Título del hero más grande y legible: "Divers Paradise" con velo más firme y degradado lateral; foto del hero sin cambios (la eligió Rama).
- Buceo: video + galería de 4 fotos reales (avión Mayday, nocturno, caverna, equipo en el barco) y precios, horarios, grupos, requisitos y políticas tomados de bocasdivecenter.com (8 dic 2026).
- Habitaciones: 5 categorías con carrusel de fotos, m², camas y vista, de su página de habitaciones. Precio: "Tarifa según fecha" (su motor SimpleBooking cotiza por fecha; no se extrajo un precio fijo).
- Pier 19: formulario "Reserva una mesa" (fecha, hora, personas, a WhatsApp del restaurante) + link al menú digital (cluvi) e Instagram, galería de platos.
- Experiencias: noches de Pier 19 (lunes salsa, martes velitas, viernes menú degustación con música en vivo), tours a Cayo Zapatilla y Bastimentos, limpieza de arrecife mensual, kayak/paddle/snorkel/bicis, vuelos Divers Air, eventos privados.
- No se pudo verificar: sunset cruise (no aparece en su web ni en su IG) — no se incluyó.

Revisado por director de arte (393, 1440 y 2560 px, en ES): sin scroll horizontal, sin errores de consola, sin fotos rotas. Única foto estirada: la del hero en 2560 px donde Rama ya la había aprobado (Divers, Tierra Verde). Aprobada en la primera ronda.

## 9 dic 2026 · puesta al día
- **Sunset Cruise:** tarjeta nueva en «Más que un hotel». Datos del posteo de su Instagram del 5 dic 2026 (instagram.com/p/DgQWe_2Hw4-/): 8 de diciembre, 5:00 a 7:30 p. m., US$55 por persona, música en vivo, 25 % en la cena de Pier 19. Va como «en fechas especiales» porque solo se vio esa fecha. Foto: su posteo del 29 oct 2026 (DfD8zFRlkwP, 1440 px), el atardecer con veleros.
- **Cómo llegar:** mapa de Google embebido y dirección (Avenida Sur con Calle 4a; aeropuerto a 1,3 km: HotelsCombined, 6 dic 2026).
- **Movimiento:** `scripts/animar.py`. **Panel del dueño:** `admin.html` con datos de muestra marcados (`scripts/admin.py`).
- **Hero:** sigue la foto de 1000 px del hotel al anochecer (en PC se muestra a 1454 px). No se cambia sin preguntarle a Rama. Opción para ofrecerle: su posteo del 29 oct trae la misma vista a 1440 px (`fotos-ig/DfD8zFRlkwP-1.jpg`).
- Fotos de Instagram revisadas con `scripts/fotos_ig.py` (23 fotos de 6 posteos; índice en `fotos-ig/indice.json`): la mayoría son piezas con texto encima (eventos de Pier 19), no sirven como foto limpia.
