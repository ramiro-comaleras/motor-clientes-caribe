# Diseño — SACRA (Palomino) · 31 dic 2026

**Dirección visual en una línea:** la identidad que SACRA ya usa en sus afiches (terracota, crema y pasteles, títulos tipo Cooper) llevada a una página donde el horario y las experiencias se tocan y se reservan.

- **Tipografías:** Caprasimo en títulos (es la más cercana de Google Fonts a la serif gruesa de sus afiches «YOGA», «RITUALES», «TALLERES») y Figtree en texto. Me aparto de la tabla del estándar (wellness → Josefin Sans) porque la marca ya tiene una voz tipográfica propia y fuerte.
- **Colores:** terracota #d45f50, crema #fbf6ea, menta, rosa y manteca: muestreados del catálogo «Experiencias expansivas».
- **Composiciones:** hero (en celu, A con la portada del catálogo; en PC, mitad terracota y mitad shala) → E «La vida te trajo» → C horario de la semana → E terracota «Cada día es un ritual» → A experiencias (foto del spa playero) → D tarjetas de las 15 experiencias (carrusel en celu, rejilla en PC) → B «Fluimos como el agua» → datos para grupos → C retiro Buena Vida → F cifras → cómo llegar con mapa → C cierre.
- **Hero sin video:** la marca no tiene video público utilizable (el único reel visto es de 480 px) y Rama no tiene tomas de Palomino; no se usaron tomas de Bocas para no mostrar otro lugar. Va la foto con zoom lento. En PC el hero es mitad y mitad porque la foto de la shala mide 1440 px: a pantalla completa se estiraba en monitores grandes. **Falta toma de dron del río y la Sierra: es el segundo ofrecimiento.**

## Qué se hizo con cada fuga
1. Catálogo en un PDF de 21 MB → las 15 experiencias como tarjetas con descripción, qué incluye, duración, precio y botón «Reservar» que abre WhatsApp con el nombre de la experiencia ya escrito.
2. Horario solo en afiches de Instagram → «Esta semana en SACRA»: selector de día que abre en el día de hoy (hora de Colombia), cada clase con su hora y su botón «Reservar» con clase, día y hora ya escritos.
3. WhatsApp vacío y solo español → todos los botones llevan mensaje precargado; selector ES/EN y la página abre en el idioma del teléfono. Español de tú.

## De dónde sale cada dato (fuente)
- **Textos, experiencias, precios, duraciones, condiciones de reserva y fotos de las experiencias:** catálogo «Experiencias expansivas» (PDF de 22 páginas enlazado desde campsite.to/sacrapalomino, bajado el 31 dic 2026). Fotos en `fotos/` con el nombre de la experiencia.
- **Precios:** escritos como en el catálogo («COP$80»). La demo aclara al pie «en miles de pesos colombianos»: es una lectura mía (80 pesos no es un precio posible). **A confirmar con SACRA.**
- **Astrología:** el catálogo repite ahí el texto del sahumerio (error de ellos); la demo solo dice «Lectura de tu carta natal», que sale de su línea «incluye».
- **Horario:** carrusel de Instagram del 28 dic 2026 (afiches «Yoga», «Rituales», «Talleres», «Unión» y «Meditación», en `fotos-ig/Dhedub0oDlE-1..5.jpg`). Yoga en el río figura «Mié & Dom 10am» en un afiche y «Miércoles 10am, Domingo 2pm» en otro: se usó el primero. **A confirmar.** El horario cambia cada semana: en la web real lo cargaría SACRA.
- **Retiro Buena Vida:** posteo del 30 dic 2026 (`fotos/buena-vida.jpg` es su primera imagen). Sin precio: no lo publican.
- **Foto del cierre y firma «Mati & Sofi»:** posteo del 29 dic 2026.
- **5,0 · 27 reseñas, Plaza Numen, «abre a las 7 a. m.»:** ficha de Google Maps, 31 dic 2026.
- **Logo:** rana del catálogo (página 2), recortada con su máscara.
- 38 = sesiones del cronograma de esa semana; 15 = experiencias del catálogo.

## Chequeo
`chequeo.py`: ok, sin errores ni avisos (celu y PC, español e inglés). `captura.py`: 0 px de scroll horizontal, sin errores de consola, sin contenido invisible. A 2560 px no hay fotos estiradas. Aviso de captura: la foto de yoga en el río mide 735 px y va solo en tarjeta chica.

## Pedirle a SACRA
Fotos propias de yoga en la shala, sound healing, spa playero y encuentros ancestrales para sus tarjetas (hoy van con color); video de una clase; precio de la clase suelta y del retiro; confirmar la unidad de los precios.
