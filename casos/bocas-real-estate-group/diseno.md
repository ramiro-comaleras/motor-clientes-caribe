# Diseño · Bocas Real Estate Group (7 dic 2026)

## Dirección
Inmobiliaria, no hotel: la demo vende **propiedades reales con su precio** y el argumento de Rama, el **video aéreo**. Las tomas de dron de Rama van a pantalla completa (hero, separador y cierre); las fotos de las propiedades van en mitad y mitad o en galería, nunca a pantalla completa. Todo en inglés: su web es solo en inglés y los compradores vienen de EE. UU., Canadá y Europa (texto de su web).

Paleta: azul petróleo #0f2e35 (agua de Bocas al atardecer), arena y crema, bronce #9a6430 para los botones.
Tipografía (estándar, fila "Inmobiliaria de lujo"): **Cormorant Garamond** 500/600 en títulos y precios (no 300: en Divers Rama marcó las letras finas), **Montserrat** 400–700 en el texto.

## Composición por sección
1. A · Hero: toma de Rama bocas-atardecer-aerea-alta, "Property in Bocas del Toro", botón "Message us on WhatsApp".
2. Banda de búsqueda: tipo + isla + presupuesto → WhatsApp con todo escrito (ellos prometen "listings that match").
3. C · Hotel frente a la playa en Carenero, US$4.000.000 (foto de su ficha).
4. B · Toma de Rama red-frog-costa-palmeras: "See it before you fly" (video walk-throughs y drone footage, como dice su web).
5. D · Galería: casa en Paunch, US$750.000 (3 fotos de su ficha).
6. C invertida · Isla privada en Solarte, US$269.000.
7. E · Respiro: titulado o derechos posesorios (de sus FAQ).
8. C · Cinco bungalows con piscina en Big Creek, US$695.000.
9. F · Datos: 22 lotes, 11 casas, 7 comerciales (portada) + licencia PJ-1424-2022.
10. A · Cierre: toma de Rama bocas-bote-atardecer, "Start with a message".

## Cómo tapa las fugas
1. WhatsApp en blanco → cada propiedad tiene su botón con texto precargado que nombra la propiedad y el precio; el buscador manda tipo, isla y presupuesto. Botón de WhatsApp arriba en el hero y en la cabecera (hoy no hay ninguno hasta los 10.000 px).
2. Fichas sin video → la demo muestra lo que se ve con video aéreo (tomas de Rama) y cada botón pide drone footage o un walk-through.
3. Fotos de 390 px y sin píxel → las fotos van con el archivo grande de su web (2048 px, el "-scaled" de WordPress), nunca estiradas; hueco para el píxel de Meta en el head y evento por propiedad en medir().

## Fuentes
- Propiedades, precios y datos: sus 4 fichas, leídas el 7 dic 2026 (private-island-for-sale-isla-solarte, beachfront-hotel-property-isla-carenero, house-for-sale-paunch-beach-isla-colon, income-property-bungalows-big-creek). Elegí 4 "For Sale" (las 80 hectáreas y el comercial de Isla Colón figuran como "Sold").
- Fotos de propiedades: de esas fichas, bajadas y servidas desde la demo (carenero-playa-muelle, paunch-casa-piscina, paunch-terraza, paunch-casa-noche, solarte-isla-casa, big-creek-piscina).
- Tomas: biblioteca-web/ de Rama (bocas-atardecer-aerea-alta, red-frog-costa-palmeras-seguimiento, bocas-bote-atardecer-seguimiento). Son tomas genéricas de Bocas: la página no dice que sean de las propiedades.
- WhatsApp +507 6949-6463 (Maria, el de la burbuja de su web). Juan +507 6379-5715 (de las fichas).

## Falta
- Video real de cada propiedad: es lo que vende Rama (el dron de la isla de Solarte o del frente de playa de Carenero sería la muestra ideal).
- La isla de Solarte es ROP con titulación en curso: lo dejé dicho tal cual.


## Ronda de ajustes de Rama · 8 dic 2026

Pedido de Rama tras revisar desde el celu. Qué cambió:
- Botón EN/ES en el encabezado; todo traducido con tú (Panamá), también los textos de WhatsApp.
- Carenero, Solarte y Big Creek ahora tienen carrusel de fotos con flechas y contador; galería de Paunch con 6 fotos.
- Nueva sección "Más casas y negocios" con 5 fichas y precios publicados en su web (Solarte overwater $795.000, Casa Santa Rita $1.200.000, casa jardín botánico $850.000, Villa Inti $320.000, 3 habitaciones cerca del pueblo $300.000) + tarjeta al catálogo.

Revisado por director de arte (393, 1440 y 2560 px, en ES): sin scroll horizontal, sin errores de consola, sin fotos rotas. Única foto estirada: la del hero en 2560 px donde Rama ya la había aprobado (Divers, Tierra Verde). Aprobada en la primera ronda.

## 9 dic 2026 · puesta al día
- **La marca es el título del hero** («Bocas Real Estate Group»); «Propiedades en Bocas del Toro» pasó a la bajada. Antes el h1 no nombraba a la marca (regla del 8 dic).
- **Sección «Para dueños»** (composición E/F, sin imagen): vender, alquilar o cuidar. Todo sale de su Instagram @bocasrealestate, carrusel del 7 dic 2026 (instagram.com/p/DgqDiJXkjdl/): 14 propiedades vendidas y cuáles, rangos de alquiler mensual («typical ranges, not a guarantee», se dice igual en la demo), administración de propiedades, «mother-and-son agency… since 2000» y la licencia PJ-1424-2022.
- **Precio rebajado, casa autosuficiente en Isla Solarte, $225,000 (antes $250,000):** posteo del 2 dic 2026 (instagram.com/p/Dgc-CeSFRaO/). Va en una franja de texto, sin foto: sus imágenes de ese posteo llevan texto encima. **Falta: pedirles las fotos limpias de esa casa.**
- **Dónde estamos:** mapa de Google embebido. No se encontró una dirección de oficina publicada: dice solo «Isla Colón».
- **Fotos de Instagram:** revisadas con `scripts/fotos_ig.py` (18 de 6 posteos). Son todas piezas gráficas con texto; no hay fotos limpias que sumar. Las fotos de la demo siguen saliendo de su web.
- **Movimiento:** `scripts/animar.py`. **Panel del dueño:** `admin.html` con datos de muestra marcados.
