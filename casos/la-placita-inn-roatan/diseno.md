# Diseño · La Placita Inn (12 dic 2026)

**Dirección visual en una línea:** el bordó y la concha amarilla de su logo sobre crema, con su foto aérea de la plaza como entrada y las habitaciones blancas respirando.

**Tipografía:** Cormorant Garamond (títulos, peso 500) y Jost (texto): el par del estándar para hotel boutique; su logo es una serif romana con remates finos, espaciada.
**Color:** bordó #8f1d2c (botones), amarillo de la concha #f6d55c (etiquetas sobre oscuro), bordó profundo #2a1015, crema #fbf8f1.
**Idioma:** solo inglés (pedido del coordinador para Roatán; su web es en inglés). chequeo.py avisa "no es bilingüe": queda así a propósito. Ojo: parte de su público es hondureño (noticias viejas en español); si Rama quiere, se suma ES.

## Composiciones
Hero A (aérea con zoom lento) → barra de fechas → F datos → habitaciones (4 tarjetas con carrusel) → C playa → A La Placita de West Bay → D galería y lista de 11 locales → E respiro con cita → D fotos de Instagram y 3 citas → contacto con mapa → C inversa oscura de cierre.

## Qué hice con cada fuga
1. **Portada sin botón de reserva** → "Check availability" en el hero, en el encabezado y en la barra fija; la barra de fechas abre SU Cloudbeds con las fechas puestas (mismo formato de enlace que usan sus páginas de habitación). Cada habitación tiene "See rates".
2. **Huéspedes escribiendo en comentarios públicos** → la demo no tiene comentarios; "Talk to the front desk" con WhatsApp (su wa.link), teléfonos tocables y correo.
3. **Web a medio hacer y sin medición** → una sola página completa, sin noticias viejas ni tienda de prueba; panel del dueño de muestra y eventos listos para GA4.

## Sin video en el hero (decisión)
Las tomas de `biblioteca-web/` son de Bocas del Toro; no van en una web de Roatán. El hero es su propia foto aérea (4000 px) con zoom lento. Ya tienen fotos aéreas: el dron acá suma menos que en West End Divers.

## De dónde sale cada dato
- Textos de habitaciones, playa y locales: laplacitainn.com (leída el 12 dic 2026), acortados.
- "Sleeps up to four", check-in 15:00 y check-out 11:00, dirección: datos públicos de su página de Cloudbeds.
- **Precios: no hay "desde US$X".** La web no publica tarifas y la página de Cloudbeds no cargó en el navegador automático. El botón dice "See rates" y abre su motor. **Abrir Cloudbeds desde un celu real y anotar la tarifa más baja con fecha.**
- Junior Suite: Cloudbeds la lista; la web dice "Coming Soon". La demo lo dice tal cual. **Preguntar.**
- 4,6 con 257 reseñas: Google Maps vía cazar.py, 12 dic 2026.
- Citas de huéspedes (Rick Jones, Narelle Hanratty, Chris Blake, Alice Thornton): están publicadas en su web; la demo lo aclara. Acorté dos sin cambiar palabras.
- "Tours and activities on Roatan booked at La Placita": su web lo dice del centro comercial. Los traslados al aeropuerto que piden los huéspedes en los comentarios NO están en la demo: el hotel no los publica. **Preguntar si los ofrecen.**

## De dónde sale cada foto
- laplacitainn.com: hero-aerial-plaza, hotel-front, room-king-a/b/bath, room-dq-a/b, room-qd-a/b/bath, plaza-seafood, plaza-soup, plaza-baleada, plaza-coffee, logo.
- Su página pública de Cloudbeds: room-dq-c, room-qd-balcony, room-js-a, room-js-b.
- Instagram @laplacitainnhn, posteo DgaCaQ2oBtD (1080 px): ig-beach, ig-pool, ig-friends, ig-shops. No digo de quién es la pileta: no lo pude verificar.

## Medido
captura.py celu y PC: scroll horizontal 0, errores de consola 0, invisibles 0. chequeo.py ok true. A 2560 px: la foto de playa (1080 px) queda 1,37 veces su tamaño y el plato a pantalla completa 1,28; pedir originales.
