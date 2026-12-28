# Diseño — Airwolf (San Andrés)

**Dirección en una línea:** el agua de San Andrés manda; azul profundo de sus fotos, un coral de acento (el chaleco y el paracaídas) y el nombre Airwolf en serif náutica.

- **Tipografía:** DM Serif Display (títulos) + Manrope (texto). Par "náutico, buceo" del estándar; Bodoni quedó afuera porque Rama marcó que no se leía.
- **Idioma:** español de tú (Colombia) e inglés, con selector; abre en el idioma del teléfono.
- **Composiciones:** hero (A en el celu; en PC mitad y mitad, ver abajo) → F datos → C buceo por primera vez → D tarjetas de tours → E promoción del combo → armador de reserva → D galería bajo el agua → C invertida oscura (Michael) → preguntas → cómo llegar con mapa → E cierre.
- **Movimiento:** `animar.py` (entrada del hero, revelados, barra de avance, cifras que cuentan) + zoom lento en la foto del hero.

## Lo que se decidió y por qué
- **Hero sin video.** La marca no tiene un clip que se pueda bajar sin sesión y las tomas de Rama son de Bocas del Toro, no de San Andrés: ponerlas sería mostrar otro mar. Va una foto de la marca con zoom lento (opción que prevé la skill). Pedirle a Michael un clip de buceo y uno de parasail.
- **Hero en PC mitad y mitad.** Las fotos de la marca miden 1080 px; a pantalla completa en PC quedarían estiradas. En el celu sí va a pantalla completa (1080×1916). Por lo mismo no hay secciones de foto a pantalla completa en PC: las fotos van en mitades, tarjetas y galería, nunca más grandes que su tamaño real (a 2560 px el hero y las mitades tienen tope).
- **Sin toma de dron de Rama.** La regla de "una toma de Rama del lugar" vale para Bocas; de San Andrés no hay.
- **Noche Blanca sin foto.** No hay foto de ese tour en sus últimos posteos: la tarjeta se resuelve con diseño. Falta foto de Noche Blanca: pedírsela a la marca.
- **Un solo precio por experiencia.** Su web muestra 3 precios para el buceo (180, 140 y 120 mil) y 2 para el combo (350 y 300 mil). La demo usa el de la portada y la tienda ($180.000 y $350.000) y dice "precio publicado por Airwolf (dic. 2026); te lo confirmamos por WhatsApp". Hay que preguntarle cuál vale.
- **WhatsApp:** todos los botones abren wa.me/573202099879 con el pedido escrito. Es el teléfono de su web y de Google; que tenga WhatsApp no se pudo verificar: confirmarlo antes de mostrarle la demo.
- **Nombre:** "Airwolf", como su Instagram y su ficha de Google (la web vieja dice "Air Wolf SAI production").
- **Logo:** no se usó (el de su web es un círculo chico de baja resolución); el nombre va en tipografía, grande, en el hero.

## Qué hace con cada fuga
1. Paga anuncio y no tiene web propia ni medición → página propia sin cartel de Wix; cada pedido por WhatsApp dispara `consulta_whatsapp` (GA4) y `Contact` (píxel) cuando se instalen; panel del dueño de muestra.
2. No hay botón de WhatsApp y "Reservar online" tiene plantilla → armador: plan, fecha, personas, hora y hotel; el pedido llega escrito por WhatsApp. Botón flotante en toda la página.
3. Tres precios para lo mismo → un precio por experiencia, con el total calculado por cantidad de personas.

## De dónde sale cada dato
- Precios, horarios, qué incluye, impuestos, medios de pago y penalidad: su web (portada, tienda y producto "Súper promoción"), leída el 28 dic 2026.
- 5,0 · 461 reseñas: Google Maps por SerpAPI, 28 dic 2026. 31 mil seguidores: embed público de Instagram, 28 dic 2026 (31.099).
- Dirección "Siloe Cove, entrada al lado de Plácido": ficha de Google. Su web dice "Punta Padi".
- Michael: texto "Sobre" de su web.
- Fotos (todas de @airwolf.buceo.sanandres, posteos en colaboración con clientes; hay personas reconocibles en parasail: pedir el ok de la marca antes de la web real):
  - hero celu: reel del 18 dic (DhGHKyNuVPF) · hero PC, bandera, estatua, barracudas, pez globo y morena: carrusel del 16 dic (Dg_Y1Wnlub1) · parasail, paddle al atardecer, palmeras y buzo: carrusel del 27 dic (DhdY58sFlD9).

## Todo lo que publica la marca y dónde quedó
Parasail ✓ · Buceo por primera vez ✓ · Paddle board ✓ · Tour VIP islas ✓ · Noche Blanca ✓ · Súper combo ✓ · Ibiza, recorridos nocturnos, kayaks transparentes y alquileres ✓ (línea "También", sin precio porque no lo publican) · tours a medida ✓ · contacto y correo ✓. No se pasó: tienda con carrito, formulario de suscripción, fax de plantilla.

## Números
- chequeo.py: ver revision.md. Celu 390 y PC 1440, ES y EN: 0 px de desborde, sin errores de consola, sin invisibles.
- Avisos esperados: fotos de 720 px en tarjetas y galería (se muestran a 294–400 px).
