# Diseño · Pipa Beach Bocas (9 dic 2026)

**Dirección visual:** verde selva oscuro (#10261d), crema y el fucsia de sus flyers y de su sello (#c2255c). Todo sale de sus fotos: palmeras, arena y guirnaldas de luces.

**Tipografía:** Fraunces (títulos, con la segunda palabra en cursiva: "Pipa *Beach*") + Figtree (texto). Fraunces tiene la curva playera de su sello sin perder firmeza; se lee bien en 393 px.

**Idioma:** tú (Panamá). Bilingüe ES/EN con selector; arranca en español salvo que el navegador esté en inglés. Ojo: sus posteos mezclan voseo ("venite", "podes"), tuteo e inglés.

**Marca en el hero:** "Pipa Beach" como h1 (102 px en PC). Su logo solo existe a 150 px (foto de perfil), así que va chico en el encabezado y el nombre hace de protagonista.

## Secciones y composición
1. Hero · A · su foto de la playa con palmeras (posteo del 13-nov-2026) con zoom lento; encima se funde la toma de Rama `red-frog-costa-palmeras-seguimiento`. La foto queda siempre visible debajo.
2. Cinta con su lema "Eat, drink, beach & repeat" (posteo del 23-nov-2026).
3. La playa · C · foto de la mesa larga en la arena (9-feb-2026) + 3 datos (reposeras y hamacas, mar tranquilo, ducha/juegos/pool: de sus reseñas de Google).
4. La carta · D' · tarjetas deslizables con platos de sus posteos + fichas de lo demás + "te lo confirmamos por WhatsApp".
5. Separador · B · toma de Rama `bocas-atardecer-aerea-alta`: "Cae el sol en Isla Colón".
6. Un día en Pipa · D · galería (cartel Bienvenidos, hamaca, reposera).
7. Las noches · A · su foto de las guirnaldas de luces (13-nov-2026).
8. Respiro · E · cita de su posteo del 16-ago-2025.
9. Eventos · lista: Pipa's Beach Market, Merry Island Kids Market, Halloween en Pipa.
10. Datos · F · 4,8 / 454 reseñas / 7 días.
11. Reserva y cómo llegar · mapa de Google + formulario (día, hora, personas) que arma el WhatsApp.

## Fugas tapadas
1. **No tienen web** (Google ofrece «Añadir sitio web» con 4,8 y 454 reseñas) → esta página es la web: carta, horario, eventos, mapa y reserva en un solo lugar.
2. **El link de su Instagram va solo a Google Maps; no hay WhatsApp ni reserva** → botón Reservar arriba, barra fija WhatsApp · Reservar en el celu y formulario con el mensaje ya escrito.
3. **Carta, horario y eventos están repartidos en posteos, casi todo en español** → todo junto y con botón ES/EN para el turista.

## De dónde sale cada cosa
| Qué | Fuente |
|---|---|
| playa-palmeras, noche-luces, bienvenidos | posteo Dfsd9TzFP1X (13-nov-2026) |
| mesa-en-la-arena | DUjmJt2kTSM (9-feb-2026) |
| camarones-ajillo y su descripción | DRM-C5TjRls (18-nov-2025) |
| milanesa-napolitana y su descripción | DUZaKyoERPt (6-feb-2026) |
| ensalada | DXwnY2_ETVA (30-abr-2026) |
| desayuno-tostada | DZx_rl4xbo0 (19-jun-2026) |
| hamaca, "cerveza fría mirando el mar", "Big Creek antes del puente" | DObxt7_gc4r (10-sep-2025) |
| reposera, lema | DgFiBBSBQYE (23-nov-2026) |
| "Cena con amigos mirando el mar" | DQkTCzOgSNq (2-nov-2025) |
| Pizzas | DYhu8CBR_GU (19-may-2026) |
| Market + pilates | DdCO074xOgA (8-sep-2026), DVv-8zJkZFF |
| Merry Island Kids Market | Dga0bQspHi8 (1-dic-2026) |
| Halloween | DfHiF-0RDIK (30-oct-2026) |
| Horario 7 am a 10 pm, todos los días | DfqOdgnlfZc (12-nov-2026) y ficha de Google |
| 4,8 · 454 reseñas, teléfono, dirección | ficha de Google, 9-dic-2026 |
| Resto de la carta (fichas) | menciones en posteos y reseñas; sin precios publicados |

## Movimiento
Kit de `animar.py` (revelado al entrar, barra de progreso) + zoom lento y fundido foto→video en el hero, cinta que corre, cortina en las fotos de mitad y mitad, tarjetas deslizables. Con "reducir movimiento" se apaga.

## Panel del dueño
`admin.html` (link en el pie) con datos de muestra: visitas, toques a WhatsApp, reservas pedidas, idioma.

## Pendientes / pedir al dueño
- **Carta con precios:** no están publicados en ningún lado; la demo dice "te lo confirmamos por WhatsApp".
- **WhatsApp sin verificar:** el +507 6507 9574 es el teléfono de Google; no se confirmó que tenga WhatsApp.
- Logo en buena resolución (solo hay 150 px).
- Toma aérea propia de Big Creek: las tomas de Rama son de Red Frog y de Isla Colón al atardecer, no de su playa. Es el gancho para vender el dron.
- Quién decide: no aparece.
