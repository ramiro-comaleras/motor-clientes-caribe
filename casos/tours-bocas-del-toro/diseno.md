# Diseño · Tours Bocas del Toro (7 dic 2026)

**Dirección visual:** el turquesa del archipiélago con el logo de pincel blanco de la marca arriba; agua, islas y precio a la vista, como una agencia que vende días de isla.

**Tipografía:** Archivo ancha (wdth 118, peso 600) para títulos + Figtree para texto. Sale de la tabla de estandar-rama ("surf, joven, aventura": Syne o Archivo ancha): la marca es una agencia de tours con logo de pincel, no un resort; una serif no le pega. Figtree para el texto, cálida y muy legible en el celu.

**Idioma:** tú (Panamá), bilingüe ES/EN con selector; arranca en inglés si el navegador no está en español.

## Secciones y composición
1. Hero · A · video de Rama `cayos-zapatilla-aerea-alta` (Cayo Zapatilla es su tour más vendido). Texto abajo a la izquierda; título 56 px.
2. Los más vendidos · D · galería de 3 fotos de su web (Cayo Zapatilla 1162 px, Playa Estrella 1800 px, letras de Bocas 804 px) en 4:3, con precio y botón por tour.
3. Del muelle a la isla · B · video de Rama `playa-palmeras-botes-revelado`.
4. Un día en Zapatilla · C · foto aérea de su web (2304 px) + itinerario real de su ficha del tour (10:00 a 16:00) y qué incluye/no incluye.
5. Reseña · E · respiro azul noche con una reseña textual de Google.
6. Reserva · C invertida · foto de isla con selva de su web (2200 px) + formulario (tour, fecha, personas) que arma el WhatsApp. Todos sus tours en el desplegable.
7. Lo que dicen · F · 5,0 / 180 / 25 mil + 3 reseñas textuales.
8. Cierre · A · video de Rama `bocas-bote-atardecer-seguimiento`.

Composiciones: A D B C E C F A → 6 distintas, ninguna seguida.

## Fugas tapadas
1. Anuncios sin píxel → la página trae el lugar para el píxel de Meta y su GA4, y cada pedido por WhatsApp dispara `Contact` (Meta) y `reserva_whatsapp` (GA4) con el tour: los anuncios pueden optimizar por reservas.
2. Web rota en el móvil → 0 px de scroll horizontal, una página corta y ordenada (los 3 más vendidos con precio en la segunda pantalla), sin cartel de notificaciones, fotos nunca estiradas.
3. WhatsApp sin texto → todos los botones abren wa.me/50765540072 con texto precargado; el formulario manda tour, fecha y personas. Barra fija WhatsApp · Reservar en el celu.

## De dónde sale cada dato
- 5,0 · 180 reseñas y las 4 citas (Marta Cambra, Patricia Calderon Fernandez, esther pinto): Google Maps, vista pública, 7 dic 2026 (radiografia/resenas-google-7dic.txt).
- Precios (Zapatilla desde US$45, Playa Estrella desde US$35, por adulto, mínimo 2), itinerario, incluye/no incluye: toursbocasdeltoro.com/tours/tours-2/ y /tours-3/, 7 dic 2026.
- Nombres de los tours del desplegable: lista de la portada de su web. Paquete completo: sin precio en la demo (el B/199 del anuncio no se pudo confirmar en la web).
- ATP 842-AV, correo, WhatsApp: pie de su web. 25.082 seguidores: embed público de Instagram, 7 dic.
- Fotos: de su web (wp-content/uploads, originales). No usé la foto de la chica con sandía (parece de banco de imágenes). La aérea de la isla con casas sobre el agua es de su web: no se pudo verificar si es propia.
- Videos: biblioteca-web/ de Rama.
- Falta de la marca: fotos propias de los tours (bote, guías, snorkel) y el precio del paquete completo.

## Números (ronda 2)
Scroll horizontal 0 (393, 1440, 2560) · errores de consola 0 · invisibles 0 · fotos estiradas 0 (escala máx. 0,82 en 393 a 2x) · títulos: hero 56 px, secciones ≤44 px; móvil 36 px.
