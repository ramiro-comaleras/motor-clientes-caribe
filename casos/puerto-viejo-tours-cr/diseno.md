# Diseño — Puerto Viejo Tours CR (14 dic 2026)

**Dirección visual en una línea:** agua verde y selva del Caribe Sur con el naranja de su logo; la foto manda y el texto va chico, abajo a la izquierda.

- **Tipografía:** Fraunces (títulos, peso 500) + Figtree (texto). Es la fila "casa caribeña, colorida, cálida" del estándar: su logo es un círculo naranja con letra a pincel, y la marca habla en primera persona y de cerca.
- **Color:** verde petróleo `#0a2a2b` (el agua profunda de sus fotos aéreas), crema `#fbf6ec`, naranja `#d5611a` (el de su logo, un punto más oscuro para que el texto blanco del botón se lea) y arena clara `#ffcf8a` para etiquetas sobre oscuro.
- **Idioma:** español de tú e inglés, con selector; abre en el idioma del teléfono. En Facebook dicen que atienden en inglés, francés y español; el armador deja elegir el idioma del guía.
- **Tomas de Rama:** no se usaron. Las de `biblioteca-web/` son de Bocas del Toro y la marca está en Punta Uva (mismo criterio que Ride The Rainforest y Roatán).

## Composición por sección
1. Hero (A): en el celu, 8 segundos de su reel de Playa Arrecife (agua transparente y selva); en PC, foto `hero-pc.jpg` (2400 px) con zoom lento, porque el reel es vertical de 720 px. Nombre de la marca como h1, bajada y un botón. Su logo va chico en el encabezado.
2. Datos (F): 4,9 en Google · 5 tours · 3 idiomas · 2020.
3. Kayak en Punta Uva (C) y Punta Mona (C invertida, oscura).
4. Cacao bribri, snorkel en Manzanillo y plan a medida (D, tarjetas).
5. Reserva (bloque oscuro): armador que abre WhatsApp con el pedido escrito.
6. Caribe sin filtros (A, foto aérea de 2400 px; es la frase de su bio).
7. La selva desde el kayak (C): qué animales se ven.
8. Respiro (E): una frase de una reseña de Google.
9. Galería (D): 4 fotos sin pie.
10. Preguntas, Cómo llegar (mapa de Google embebido y dirección en texto oscuro) y cierre (A) con su atardecer.

## Qué se hizo con cada fuga
1. **Tienen la gente y su dominio da error:** esta página es el lugar que falta. Cuando digan que sí, se apunta puertoviejotours.com a la web y el botón "Sitio web" de Google deja de llevar a Instagram.
2. **No se ve qué venden:** los 5 tours con su descripción, duración cuando se conoce y qué incluye, más qué animales se ven y las preguntas de siempre.
3. **Sin enlace para reservar:** armador con tour, fecha, hora, personas, idioma del guía y si vienen niños; abre WhatsApp con el pedido escrito. Botón flotante de WhatsApp en toda la página y el número como enlace en Cómo llegar. Los botones disparan eventos `gtag` y `fbq`, listos para cuando haya GA4 y píxel. Panel del dueño de muestra en `admin.html`.

## De dónde sale cada dato
- **Los tours y lo que incluyen:** no hay ninguna lista publicada por la marca. Salen de 30 reseñas de Google leídas el 14 dic 2026 (`radiografia/resenas-google.json`) y de los nombres de sus destacadas de Instagram. Recorrido del kayak (mar, río, caminata al mirador, fruta o cocos): 8 reseñas. "Unas 2 a 3 horas": la etiqueta de duración de una reseña. Punta Mona en bote con delfines: 3 reseñas. Punta Mona caminando, con barro y frutas: 4 reseñas. Cacao con la comunidad bribri: una reseña del 7 dic 2026 y su posteo del 8 dic. Snorkel en Manzanillo: una reseña. **Pedirle a la marca que confirme la lista, la duración de cada tour y qué incluye.**
- **Precios:** no publican ninguno. La demo dice "Precio por WhatsApp" y el armador no calcula nada. Una reseña dice que hay precio para locales: no se puso en la demo. **Pedírselos a la marca.**
- **Horarios y punto de encuentro:** no están publicados. El armador pide "hora que prefieres" y la demo dice que el punto exacto se confirma al reservar. **Pedírselos a la marca.**
- **Animales:** los que nombran las reseñas (perezosos, monos aullador, araña y cara blanca, tortugas, iguanas, basiliscos, tucanes, murciélagos). "33 reseñas hablan de perezosos" es el contador de temas de su ficha de Google. Las reseñas también nombran caimanes; no se pusieron.
- **"Si el mar está movido, el guía adapta el recorrido" y "vienen viajeros solos, familias con niños y grupos":** salen de reseñas (una cuenta que se acortó el recorrido por seguridad; otras son de un viajero solo, de una familia con un niño y de un grupo de 12). **Confirmar con la marca antes de la web real.**
- **3 idiomas y 2020:** página de Facebook (idiomas; fecha de fundación 31 ago 2020).
- **4,9 y 106 reseñas:** Google Maps, 14 dic 2026.
- **Cita del respiro:** reseña de Google de hace 8 meses; se muestra con nombre e inicial. La versión en inglés es traducción y lo dice.
- **"Refugio Gandoca-Manzanillo":** Punta Mona está dentro de ese refugio; las reseñas hablan de "habitantes del refugio".
- **WhatsApp +506 8951 4609:** Google Maps y Facebook. Correo: Facebook. Dirección: ficha de Google.

## De dónde sale cada foto y video
Todo de su Instagram @puertoviejotours_cr, bajado el 14 dic 2026 con fotos_ig.py (`fotos-ig/indice.json`). Ningún pie dice qué lugar es cada foto: los textos alternativos describen lo que se ve y no nombran el lugar, salvo el kayak de Punta Uva (posteo con esa etiqueta).
- `hero-vertical.mp4`: reel DeafEmeuEfk (13 oct 2026), primeros 8 segundos, sin audio. Traía escrito "Playa Arrecife" en el medio: se borró con un filtro porque chocaba con el texto del hero; queda una zona apenas más lisa en el agua.
- `hero-pc`, `islote` y `atardecer`: posteo DeIQaufnXCQ (5 oct 2026), fotos de 3000 px.
- `kayak-mar`: DepCPGWDkHb (18 oct) · `kayak-rio` y `gal-rio`: Dgd3y0VHYpn (3 dic, "kayak en el río") · `punta-aerea`: DSOjH9yDj3X (14 dic 2025) · `cacao`: DgqxDSfjs6k (8 dic) · `arrecife`: CyPVrDou9JA (11 oct 2023) · `kayaks-playa`: DfqfZhJnSE3 (13 nov) · `gal-playa`: DeS5dNjDsSm (10 oct) · `gal-poza`: DPphmkeDgeB (11 oct 2025) · `gal-selva`: DgWahAbjmHa (30 nov) · `logo`: su foto de perfil (150 px, solo en el encabezado).
- **Falta foto de:** fauna (perezosos, monos), el bote de Punta Mona, el snorkel bajo el agua y los guías. Pedírselas a la marca; hoy esas secciones usan paisaje.
- El reel De0YxbvO7rF tiene fauna y el bote, pero lleva "Costa Rica · Caribe Sur" escrito en el centro de cada toma: no se usó.

## Números (14 dic 2026)
- chequeo.py: `ok: true` en celu y PC, español e inglés, sin avisos.
- captura.py: celu y PC con 0 px de desborde, 0 errores de consola, 0 invisibles, sin fotos pixeladas. `cacao.jpg` es de 720 px y va solo en tarjeta chica.
- Revisado también a 393 y 2560 px: desde 1800 px los bloques mitad y mitad se limitan a 1720 px de ancho para no estirar las fotos de 1080 px.
