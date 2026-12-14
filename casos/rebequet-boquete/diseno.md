# Diseño — REBEQUET Boutique Hotel & Coffee Corner (14 dic 2026)

**Dirección visual en una línea:** la marca ya tiene identidad (oliva, arco y letras anchas): la demo es esa identidad convertida en web, con las habitaciones cálidas y el café de protagonistas.

- **Tipografía:** Jost (marca en mayúsculas espaciadas, como su logo, y texto) + Fraunces (títulos, serif firme y legible).
- **Color:** oliva de su logo `#777e5c` (medido en el archivo), oliva oscuro `#565d41` y `#262b1d`, crema `#f5f1e9` y el gris arena de su motor `#e5e0d8`.
- **Idioma:** español de tú e inglés, con selector; abre en el idioma del teléfono.
- **Tomas de Rama:** no se usaron. Las de `biblioteca-web/` son de Bocas del Toro y esta marca está en Boquete (mismo criterio que en Roatán y Puerto Viejo). Todo es material de la marca.
- **Fotos:** las 16 de su motor Cloudbeds miden 1500 px; ninguna va a pantalla completa en PC. Por eso el hero en PC es mitad foto de la fachada y mitad panel oliva con la marca; en el celu, la foto nocturna arriba y el texto sobre oliva oscuro. Las del café salen de su Instagram (1080 px) y van en mitad y mitad, galería y tarjetas.

## Composición por sección
1. Hero (partido en PC, foto + bloque en celu): arco de su logo, marca como h1, bajada y un solo botón "Ver disponibilidad".
2. Datos (F): 4,5 en Google · 30 m² · café 24 h · 1000 Mbps.
3. Fechas (bloque oscuro): llegada, salida y "Ver precio", que abre SU Cloudbeds.
4. Deluxe King (C, carrusel de 6 fotos) y Deluxe Double Queen (C invertida, oscura, carrusel de 6 fotos), cada una con "Ver precio".
5. En todas las habitaciones (lista + 3 fotos de detalle sin pie).
6. Respiro (E): su lema "Cozy stay & coffee experience" sobre el oliva del logo.
7. Coffee Corner (mitad y mitad) + vitrina (D): 4 croissants, empanadas, bebidas frías y bebidas de fiestas.
8. Antes de llegar: servicios y 7 preguntas (horarios, self check-in, desayuno, ocupación, aeropuerto, depósito y cancelación, descuento de jubilado).
9. Cómo llegar (mapa de Google embebido, dirección en texto oscuro) y cierre con su logo.

## Qué se hizo con cada fuga
1. **No tienen web y Google manda a un formulario de fechas:** una web que primero muestra el hotel y recién después pide fechas; cada "Ver precio" abre su mismo motor Cloudbeds (no se reemplaza nada).
2. **Su dominio muestra anuncios de GoDaddy:** la demo está pensada para vivir en rebequetpa.com, el dominio que ya usan en el correo.
3. **El Coffee Corner no existe fuera de Instagram:** sección propia con carta visible (croissants, empanadas, bebidas), abierta al público, WhatsApp con enlace y texto precargado, y eventos `gtag`/`fbq` listos en cada salida al motor y a WhatsApp. Panel del dueño de muestra en `admin.html`.

## De dónde sale cada dato
- **Habitaciones, capacidades, 30 m², servicios, check-in/out, salida tardía, self check-in, extras por persona, depósito, cancelación y descuento de jubilado:** textos y políticas públicas de su motor Cloudbeds (us2.cloudbeds.com/reservation/yLAk3o), leídos el 14 dic 2026.
- **Café:** descripción del motor ("café de especialidad, desayunos y repostería, abierto a huéspedes y al público") y sus 6 posteos más nuevos de Instagram (croissants, empanadas, bebidas frías, Geisha Nog, Geisha Nog Frappé, Chococloud).
- **Google 4,5 con 282 reseñas:** cazar.py, 14 dic 2026.
- **Tarifas por noche: no hay "desde US$X".** El motor las muestra al elegir fechas y no se pudo leer desde el navegador automático. Lo único publicado es la tarifa regular del descuento de jubilado (US$200 de lunes a viernes, US$300 sábados y domingos), que la demo cita tal cual en esa pregunta. **Abrir el motor desde un celu real y anotar la tarifa más baja con fecha.**
- **Horario y precios del Coffee Corner:** no aparecen en lo que se pudo leer. La demo dice "te lo confirmamos por WhatsApp". **Pedírselo a la marca.**
- **WhatsApp:** el +507 6381 1228 es el teléfono público (su política dice que mandan los códigos "por correo y WhatsApp"); **confirmar que ese mismo número tiene WhatsApp.**
- **Fechas precargadas:** el botón arma el enlace con `#checkin=…&checkout=…` (formato de Cloudbeds). No se pudo verificar desde la nube que el motor las tome; si no las toma, abre el motor igual y el huésped las elige ahí. **Probar desde el celu.**
- **Distancias a puntos cercanos:** no se publican; la demo dice solo "restaurantes, cafés y tiendas a pocos metros" (texto de sus políticas). **Pedir 3 o 4 puntos con distancia.**
- **Los datos de transferencia bancaria que muestra su motor no se copiaron a ningún archivo** (regla 10).
- "Self check-in": su texto dice que es porque la recepción está en remodelación; la demo solo explica cómo funciona. **Preguntar si sigue vigente.**
