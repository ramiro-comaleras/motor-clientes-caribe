# Diseño · SOCA Restaurant (24 dic 2026)

**Dirección visual:** el café casi negro de su sello (#1d1412), la luz ámbar de sus velas y lámparas (#e3a850) y el rojo de las cintas de Día de Muertos y de la teja crocante del plato (#b9522b), sobre crema. La página se lee como una carta impresa: renglones finos, mucho aire, esquinas rectas.

**Tipografía:** Cormorant Garamond (títulos, peso 600 para que se lea sobre video) + Jost (texto). Sale de su menú de fin de año, que combina una serif fina con versalitas espaciadas. El nombre va en mayúsculas muy espaciadas, como las letras separadas de su sello. No se repite el par de El Último Refugio (Yeseva + Outfit) ni el de Pinches Hermanos.

**Idioma:** su cuenta escribe en español y el menú de fin de año está en inglés: selector ES/EN, abre en el idioma del teléfono. Español de tú (Costa Rica), nunca voseo.

**Marca en el hero:** «SOCA» como h1 (82 px en celu, 151 px en PC). Su sello (150 px, foto de perfil) va chico en el encabezado.

**Primera pantalla limpia:** sello, idioma, Menú y un solo botón. «Reservar» del encabezado aparece al bajar y solo en PC. Sin barra abajo; WhatsApp flotante. Menú de pantalla completa en café, alineado a la izquierda, con renglones como la carta.

## Secciones y composición
1. Hero · su reel del corbata steak (21 nov 2026, 720×1280). En celu va a pantalla completa; en PC, mitad nombre y mitad video, porque el clip es vertical y de 720 px (no se estira).
2. Franja «hoy» · según el día y la hora en Costa Rica (abierto, abre a las 5, lunes cerrado).
3. El lugar · C · cuadro del salón de noche + horario, dirección y reserva.
4. La carta · tipográfica sobre café · el corbata steak con su foto y 10 renglones con lo que más nombran las reseñas + «te lo confirmamos por WhatsApp».
5. El bar · C inversa · la mezcalita de tamarindo + los cócteles que nombran las reseñas.
6. Separador · B · toma de Rama `bocas-bote-atardecer-seguimiento`: «Cuando cae el sol, abrimos». Es una toma genérica del Caribe al atardecer (es de Bocas, no de Puerto Viejo): el título no nombra el lugar.
7. Noches especiales · tarjeta de «After Dark» (menú de tres tiempos y precio publicados) + cata de mezcal y Día de Muertos (dos fotos altas, escalonadas).
8. El salón en video · E · recorrido del salón (clip de 5 s, 720 px, en columna) + cita del propietario.
9. Datos · F · 4,8 / 872 / 17.
10. La casa hermana · E · KOKi Beach.
11. Reserva y cómo llegar · formulario (día, hora, personas) que arma el WhatsApp + mapa de Google. Avisa si eligen lunes.

## Fugas tapadas
1. **No tienen web** → esta página: carta, bar, horario, mapa y reserva en un solo lugar.
2. **Las noches especiales se venden con un posteo sin enlace** → sección propia con el menú, el precio y un botón que abre WhatsApp con el mensaje escrito. Como la demo se va a mostrar después del 31 de diciembre, la cena de fin de año queda como «Así recibimos el 2027» y el botón pregunta por la próxima.
3. **kokibeach.com abre una casa de apuestas** → no se arregla desde la demo; la sección «La casa hermana» muestra dónde iría KOKi Beach y es el pie para ofrecerles la segunda web.

## De dónde sale cada cosa
| Qué | Fuente |
|---|---|
| plato.mp4 y plato.jpg (hero) | reel de @socarestaurant DgBctgnvfWu (21 nov 2026) |
| Descripción del corbata steak, mezcalita de tamarindo | texto de ese reel y subtítulos del reel DgGoQhQNgSy (24 nov 2026) |
| salon-1.jpg, mezcalita.jpg, emplatado.jpg, salon.mp4 | cuadros del reel DgGoQhQNgSy (Ruta Gastronómica, hecho por @jamvillcostarica y publicado en el perfil de SOCA), recortados sin los rótulos. Si la marca dice que sí, pedirle el video original sin texto |
| «La originalidad, la creatividad: en eso nos especializamos» y «Comida contemporánea aquí en el Caribe Sur», Jorge, propietario | subtítulos de ese mismo reel |
| cata-mezcal.jpg | portada del reel DgBcTT9hPt6 (21 nov 2026) |
| dia-de-muertos.jpg | portada del reel DfMECXKNkN4 (1 nov 2026) |
| After Dark: menú, música, DJ, fuegos, ₡85.000 por persona | carrusel Dgh6-ItlYdg (4 dic 2026), dos placas |
| Platos y cócteles «que nombran las reseñas» | reseñas de Google resumidas por Wanderlog (24 dic 2026). No se abrieron las reseñas una por una |
| Horario (martes a domingo, 5 a 11 pm), dirección, teléfono | ficha de Google vía SerpAPI y Wanderlog (24 dic 2026) |
| 4,8 · 872 reseñas | Google Maps vía SerpAPI (24 dic 2026) |
| 17 locales en la Ruta Gastronómica | texto del reel DgGoQhQNgSy |
| KOKi Beach y SOCA, «una sola familia» | posteo de @kokibeach DXSyEYbDYVD (19 abr 2026) |
| Toma del separador | `biblioteca-web/bocas-bote-atardecer-seguimiento` (Rama) |

## Precios sin publicar y cosas para pedirle a la marca
- La carta con precios (no la publican en ningún lado): hoy la demo dice «te lo confirmamos por WhatsApp».
- Fotos propias de pulpo, langosta, tomahawk y postres: no hay ninguna en sus posteos; por eso la carta va en renglones.
- Confirmar que el +506 8505 1414 tiene WhatsApp: los botones de la demo abren ese número.
- El video original de la Ruta Gastronómica sin subtítulos, y el sello en buena calidad.
- Dron del frente de mar de SOCA y KOKi: el separador usa una toma genérica.

## Números del chequeo
`chequeo.py`: ok, 0 errores, 0 px de desborde en celu y PC, español e inglés. Aviso único: precios sin publicar (anotado arriba). `captura.py`: 0 px de scroll horizontal, sin errores de consola, sin contenido invisible. A 2560 px no hay fotos estiradas; solo la toma de Rama (1920 px) va a pantalla completa.
