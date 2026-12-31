# Diseño · Bohemia (Pedasí)

Demo de una sola página, en español de tú e inglés, pensada primero para el celu.

## Qué fuga tapa cada parte
- **Ficha de Google sin dueño ni web:** esta página es el «sitio web» que falta en la ficha (4,7 · 315 reseñas). Las cifras de Google están arriba de la reserva.
- **Carta y novedades solo como afiches de Instagram:** secciones Pizzas, Pastas y horno, y Las mañanas (Mimosa Mornings 2 × USD 7 de 8 a 10 a. m. y los tres platos nuevos del 8 dic), en texto que se lee y se traduce.
- **Reserva solo por teléfono fijo:** formulario día / hora / personas que arma el mensaje de WhatsApp, más botón para llamar al +507 995-2950.

## Look
Fondo noche (#16130f), verde lima (#b7cd2e) y mostaza (#f2b417) tomados de las paredes y del cartel del local; tomate para acentos. Fraunces itálica para títulos y Figtree para texto. Hero en celu: video a pantalla completa; en PC: panel de texto y dos ventanas verticales (el material es todo vertical de 720 px, no se estira).

## Fuente de cada cosa (de dónde sale)
- `cocina.mp4`, `fotos/pizza.jpg`, `pasta-negra.jpg`, `lasana.jpg`, `pizza-vegetales.jpg`, `letras.jpg`: reel publicado en el perfil de Bohemia el 12 ago 2026 (Db8kXm1v6od, filmado por @beillanue).
- `salon.mp4`, `fotos/letrero.jpg`: reel del 20 jul 2026 (DbBuKa7i20U, de @socialquality.cr), publicado en su perfil.
- `fotos/mimosas.jpg` (afiche del 1 dic 2026) y `fotos/nuevos-platos.jpg` (afiche del 8 dic 2026): Instagram de Bohemia.
- Frase «Los mejores momentos se disfrutan alrededor de una mesa»: su posteo de Navidad (25 dic 2026).
- 4,7 · 315 reseñas · 107 que nombran «pizza», dirección, teléfono y «abre a las 8»: ficha de Google Maps leída el 31 dic 2026.
- Nombres de platos de pizza y pasta: lo que se ve en el reel; no son nombres de su carta.
- No se usó material de Rama: Pedasí no es Bocas.

## Pendiente de pedirle a la marca
- **Número de WhatsApp:** no publican ninguno. Los botones abren wa.me sin destinatario hasta que lo den (variable `TEL` en el script).
- **Carta con precios:** la demo no muestra ningún precio de carta (solo la promo 2 × USD 7 que ellos publican). Precios sin publicar: se piden al cliente.
- Días de cierre y horario exacto (el reel dice 8 a. m. a 10 p. m.; sin verificar por día).
- Fotos horizontales del salón y la fachada para PC.

## Cómo se rearma
`sh casos/bohemia-pedasi/armado/armar.sh` (copia `armado/plantilla.html`, corre `animar.py --acento "#b7cd2e"` y `admin.py`).
