# Diseño · The Experience Surf Camp (7 dic 2026)

**Dirección visual:** su logo (sol naranja #fbb03b sobre negro #111, rayas de mar azul petróleo #164f62 y turquesa #3e9db3) llevado a la página: botones naranja con texto negro, respiro en negro con el atardecer, fondo crema.

**Tipografía:** DM Serif Display (títulos, peso 400) + Poppins (texto). El logo usa una serif fina; DM Serif Display es la serif firme que pide calidad-minima-demo (se lee en 393 px). Poppins es la que ya usa su web, así la propuesta se siente de ellos.

**Idioma:** tú (Panamá), bilingüe ES/EN con selector; arranca en inglés si el navegador no está en español (su web, IG y reseñas están en inglés; su traductor Weglot está dado de baja).

## Secciones y composición
1. Hero · A · móvil: sus reels del 4 y 30 nov (bote saliendo al pico, alumna en la ola, ola desde arriba) + toma de Rama `red-frog-costa-palmeras-seguimiento`. Escritorio: su foto de una alumna parada en la ola con zoom lento + la misma toma de Rama. 8,2–8,4 s, 2,5 MB (vertical) y 2,7 MB (horizontal).
2. Packs · C · foto del grupo en el bote + los 3 packs con su precio "desde".
3. Clases · D · galería de 3 fotos (alumna en la tabla, grupo en tablas, pareja) + Escuela del Mar.
4. Separador · B · toma de Rama `playa-palmeras-botes-revelado`.
5. Alojamiento · C invertida · muelle con hamacas + Caribbean Oceanfront / Island Villas / tipo de habitación.
6. Un día en el camp · E · horario de su web (8:00 a 19:30).
7. Reserva · C · foto del surfista al atardecer + formulario: pack, domingo de llegada (avisa si no es domingo), personas y habitación → muestra el precio publicado y arma el WhatsApp.
8. Datos · F · 4,9 / 16 / 3 packs y 2 reseñas textuales de Google.
9. Cierre · A · toma de Rama `red-frog-orilla-cenital` + "Temporada 26/27, abierta" (de su barra de anuncio).

## Fugas tapadas
1. Sin botón de reserva arriba en el móvil y formulario de 7 preguntas + 24 h → botón "Reserva tu semana" en el hero, "Reservar" en la cabecera y barra fija WhatsApp · Reservar; formulario de 4 campos que muestra el precio y abre WhatsApp con todo escrito. Paso siguiente que se le ofrece: cobrar el depósito en la misma página (no se armó para no tocar su cobro real).
2. Sin WhatsApp en la web → WhatsApp con texto precargado en la barra, el cierre, el pie y el formulario.
3. Traductor roto (solo inglés) → ES/EN propio, sin servicios externos. Medición: comentario en el `<head>` con su píxel y GA4 actuales y evento Contact / reserva_whatsapp por pack.

## De dónde sale cada dato
- Packs, qué incluye, precios "from", inicio en domingo, horario diario, Caribbean Oceanfront / Island Villas y tipos de habitación, depósito del 50 % con 60+ días: su web (home, /surf-camp-packs-bocas-del-toro-panama, /panama-bocas-del-toro-surf-camp-experience, formulario de reserva y términos), 7 dic 2026.
- Precio de la habitación privada: la web dice "From $1600 → Private Room" sin aclarar si es por persona o por habitación; en la demo dice "desde US$1.600 (habitación privada)", sin "por persona". **Confirmarlo con ellos.**
- WhatsApp +507 6899-3824: su página de reserva dice "Whatsapp: +507 68993824".
- 4,9 · 16 reseñas, citas de Jillian Sclar y Mathilde Haus (textuales, idioma original): Google Maps, 7 dic 2026.
- Escuela del Mar y su método (explicación, 30 min de preparación, bote): /surfschool.
- Fotos: todas de su web (originales de Squarespace). Videos: 3 reels de su Instagram + tomas de Rama de biblioteca-web/. No se usaron las fotos aéreas de su web porque no se pudo confirmar que fueran propias. **Falta toma aérea propia de Carenero y sus olas: la filma Rama con dron.**

## Números
Scroll horizontal 0 (393 y 1440) · errores de consola 0 · invisibles 0 · fotos estiradas 0 en 393/1440/2560 · títulos: hero 56 px, secciones 44 px.

## Cambios 8 dic 2026 (revisión de Rama desde el celu)
- **Logo más grande:** su logo (sol, olas y "The Experience Surf Camp", PNG de su web pasado a fondo transparente) va grande arriba del título del hero (150 a 230 px) y a 46 px en el encabezado.
- **Letras blancas sobre fondo claro:** el cierre usaba la orilla de Red Frog desde arriba (arena casi blanca). Ahora usa `bocas-atardecer-aerea-alta` (oscuro) y un velo un poco más firme (0,75 en el borde, 56 % de alto, dentro del estándar). El separador "Llegas, surfeas y disfrutas" también lleva ese velo.
- **Fotos de las habitaciones:** galería nueva "Tu casa en la isla" con las 4 fotos de su página /accommodation: Front Beach Surf Houses, la galería de la casa, Island Villas (con piscina) y Doña Mara. Todas las habitaciones con baño privado (lo dice su página de packs). Packs con "qué incluye" (desayuno, sesiones con bote, cenas, traslados, anfitrión).
- **Falta:** su web no tiene ninguna foto del interior de las habitaciones. Pedírselas al camp.
- Revisión (ronda 1 de 2): 393, 1440 y 2560 px; scroll horizontal 0, errores 0, invisibles 0, fotos estiradas 0 (Doña Mara es de 634 px y va en tarjeta chica).

## Cambios 9 dic 2026 (pedido de Rama: demo increíble, animada, revisada en celu y PC)
- **Movimiento:** `scripts/animar.py` (entrada del hero, revelado escalonado, texto que flota, barra de avance, cifras que cuentan) más un bloque propio chico: cinta de palabras que corre debajo del hero, cortina en las fotos de mitad y paralaje suave (solo si la foto tiene resolución de sobra). Todo se apaga con `prefers-reduced-motion`.
- **Mapa de Google** embebido con la dirección en texto oscuro, antes de las reseñas.
- **Panel del dueño** (`admin.html`, `scripts/admin.py`): datos de muestra marcados como muestra; los ítems son los que la demo muestra de verdad.
- **Revisión:** `scripts/chequeo.py` en celu (390) y PC (1440), en español e inglés, y recorrido propio en 393, 1440 y 2560 px: desborde 0, errores de consola 0, nada invisible, ninguna foto más grande que su tamaño real. El chequeo marca "fotos repetidas: logo-transparente.png" (encabezado y hero): es a propósito.
- **Diagnóstico vuelto a mirar el 9 dic** en perfil de celu: sin abrir el menú, el primer "Book Now" visible está a más de 4.000 px; ningún enlace de WhatsApp; el traductor sigue dado de baja.

