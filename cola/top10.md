# Cola de marcas para la corrida nocturna (7 dic 2026)

Armado sin gastar créditos: releí lo que dejaron las 3 búsquedas ya hechas con `cazar.py` (hoteles, inmobiliarias y yoga/wellness, todas en Bocas del Toro, 6 y 7 dic) en las fichas de los casos y en los hilos del buscador. Los JSON crudos de esas búsquedas no se guardaron en el repo, así que los nombres y notas de Google salen de las fichas (`casos/*/ficha.md`) y de los mensajes del buscador.

Instagram: verificado el 7 dic 2026 (madrugada) con el embed público de cada perfil (`instagram.com/<usuario>/embed/`) desde el navegador integrado, sin sesión. La fecha es la del último posteo que se ve ahí.

**Regla de Instagram activo para esta cola:** último posteo hace 90 días o menos. Si no, la marca se saltea (estado `salteada`) y se anota el motivo.

Excluidas: los casos ya hechos (divers-paradise-bocas, hotel-tierra-verde, bocas-real-estate-group, ayanuka), Buena Vista Realty (IG inactivo, Ryan es amigo de Rama), Bluff Beach and Forest (IG sin posteos desde 2022), franquicias (United Country, RE/MAX), Tropical Suites (ya tiene motor propio y 15 mil seguidores), Santuarios del Mar (IG parado desde 2023), Casa Acuario (IG @casa.acuario sin posteos desde el 1 jul 2023), Paradise Found (IG sin posteos desde jul 2022), Bocas Best Property Intl. (el IG que aparece tiene 0 publicaciones).

## La cola (rehecha el 7 dic 2026, 00:35 de Panamá)

Rama pidió sumar las de tours y sacar las que no valen la pena. Quedan **8**, todas con fuga fuerte (sin web, web rota o reserva que no anda) e Instagram activo. Las de tours salen de `busquedas/2026-12-07-tours-bocas/ranking.md` (crudos y mediciones en esa carpeta).

| # | Marca | Tipo | Instagram (7 dic) | Por qué está acá | Tiempo 1 | Estado |
|---|---|---|---|---|---|---|
| 1 | Crossing With Sugar | tours en bote | @crossingwithsugar* · 4.528 seg. · último 24 nov 2026 | 4,9 con 175 reseñas y **sin web**: todo pasa por IG y teléfono. Web con reserva directa + agente de WhatsApp. | vie 11 dic | listo (crossing-with-sugar) · Tiempo 1 vie 11 dic |
| 2 | Tours Bocas del Toro | tours | @tours.islacolon · 25.082 seg. · último 24 nov 2026 | 5,0 con 180 reseñas y el IG más grande de todo. Web rota en el móvil (scroll horizontal), larguísima (17.077 px), 24 imágenes chicas y 1 pixelada; arriba solo un botón "TOURS". | lun 14 dic | listo (tours-bocas-del-toro) · Tiempo 1 lun 14 dic |
| 3 | Coral Bay Bungalows (Isla Solarte) | hotel boutique sobre el agua | @coralbaybungalows · 232 seg. · último 3 dic 2026 | 5,0 con 85 reseñas y $599 la noche. En el móvil el botón "Direct Booking" queda invisible; sin WhatsApp ni medición. Ticket alto e ideal para dron. | mar 15 dic | listo (coral-bay-bungalows) · Tiempo 1 mar 15 dic |
| 4 | Bocas Water Excursions | tours en bote | @bocas_water_excursions* · 6.545 seg. · último 12 oct 2026 | 4,8 con 126 reseñas y **sin web**; el IG más grande entre las que no tienen web. | mié 16 dic | listo (bocas-water-excursions) · Tiempo 1 mié 16 dic |
| 5 | Bocas Surf Academy | escuela de surf | @bocassurfacademy_ · 1.363 seg. · último 4 dic 2026 | 5,0 con 146 reseñas. Web sin WhatsApp, sin ninguna medición y con fotos chicas. Surf = video y dron. | jue 17 dic | listo (bocas-surf-academy) · Tiempo 1 jue 17 dic |
| 6 | Bocas surf sessions | escuela de surf | @bocassurfsessions* · 1.643 seg. · último 5 oct 2026 | 5,0 con 91 reseñas y **sin web**. | vie 18 dic | listo (bocas-surf-sessions) · Tiempo 1 vie 18 dic |
| 7 | SurfnSail | surf y vela | @surfnsail.pa · 630 seg. · último 28 nov 2026 | El "BOOK NOW" de la primera pantalla no lleva a ningún lado. Solo 18 reseñas. | — | salteada: la web anda; el BOOK NOW abre un menú con WhatsApp y correo (la fuga de la cola no se confirmó) y lo demás es fino (sin píxel, WhatsApp sin texto). Ver casos/surfnsail/ficha.md |
| 8 | The Experience Surf Camp | surf camp | @theexperiencesurfcamp · 329 seg. · último 4 dic 2026 | 11 imágenes pixeladas, sin botón arriba y sin WhatsApp. Solo 16 reseñas. | lun 21 dic | listo (the-experience-surf-camp) · Tiempo 1 lun 21 dic |

\* **Sin web:** el IG se encontró probando el nombre como usuario. Antes de abrir el caso, la corrida tiene que confirmar que es de ellos: que en la bio o en los posteos aparezca el mismo teléfono/WhatsApp que en Google Maps (está en `busquedas/2026-12-07-tours-bocas/cazar-*.json`), o el mismo nombre y lugar sin dudas. Si no se puede confirmar, se saltea.

**Sacadas por fuga floja** (no se gastan corridas): Island Realty Panama (web sin medir), The Sea Monkey (IG no verificable), Roam Yoga & Wellness, Discover Bocas Realty, Bird Island Bungalows, Bluff Beach Retreat, Oasis Bluff Beach y Kawi Voyage (la web anda; la fuga es fina), Villa Paraiso y La Selva (IG sin posteos desde el 22 ago), Solarte EcoLodge (IG flojo). Sin reservas: si una se saltea, no entra otra.

## Cómo se usa (lo lee la tarea programada)

- Cada corrida toma la **primera fila con estado `pendiente`** (o retoma un caso de esta cola que haya quedado a medias).
- Estados: `pendiente` → `en curso (<slug>)` → `listo (<slug>)` o `salteada: <motivo>`.
- **Fechas del Tiempo 1:** cada marca que llega a `listo` toma la primera fecha libre de esta lista, en orden: vie 11, lun 14, mar 15, mié 16, jue 17, vie 18, lun 21, mar 22 dic. Si una se saltea, su fecha pasa a la siguiente. Ya ocupadas: lun 7 (Divers), mar 8 (Tierra Verde), mié 9 (BREG), jue 10 (AYANUKA).
- Cuando no quedan filas `pendiente`, la cola está terminada y la tarea se apaga.

## Tarea programada

"Motor: una marca por hora (cola de 8)" · id `trig_01NNQfPdsRkmKzornDikisJn` · primera corrida ya (7 dic 00:33 de Panamá), después a los :33 de cada hora. Se apaga con update_trigger enabled=false cuando la cola termina. (La tarea anterior, trig_01QSPgwZ7y4mfUEj3S3TdmaN, quedó apagada.)

## Bitácora de la cola

- 2026-12-07 04:48 UTC · cola armada y tarea programada creada (hilo "Armar top 10 y correr casos de noche").
- 2026-12-07 05:35 UTC · cola rehecha a pedido de Rama: 8 marcas (tours + Coral Bay), sin reservas.
- 2026-12-07 05:34 UTC · tarea reemplazada para arrancar ya (pedido de Rama): trig_01NNQfPdsRkmKzornDikisJn.
- 2026-12-07 05:49 UTC · Crossing With Sugar listo: IG confirmado (mismo WhatsApp que Google), demo https://crossing-with-sugar-ramalab.vercel.app, página https://claude.ai/artifact/SJ6eduZ7HkM1VEhfuvGp88, Tiempo 1 vie 11 dic.
- 2026-12-07 06:47 UTC · Tours Bocas del Toro listo: IG activo (24 nov, la web lo enlaza), 2 anuncios de Meta activos sin píxel en la web, demo https://tours-bocas-del-toro-ramalab.vercel.app, página https://claude.ai/artifact/7hPMh1gUJMxewKd3nGUgrh, Tiempo 1 lun 14 dic.
- 2026-12-07 07:53 UTC · Coral Bay Bungalows listo: IG @coralbaybungalows activo (3 dic; la web enlaza otro perfil, roto), Google manda la reserva a Expedia/Hotels.com, demo https://coral-bay-bungalows-ramalab.vercel.app, página https://claude.ai/artifact/1XKSSwrwYGRZXEwUmsJKoT, Tiempo 1 mar 15 dic.
- 2026-12-07 08:50 UTC · Bocas Water Excursions listo: IG confirmado por el logo (mismo que en su ficha de Google; el teléfono no aparece en los posteos), último posteo 12 oct, 0 anuncios, demo https://bocas-water-excursions-ramalab.vercel.app, página https://claude.ai/artifact/RSV9inYQJUebaAKqTS1uSq, Tiempo 1 mié 16 dic.
- 2026-12-07 09:55 UTC · Bocas Surf Academy listo: IG @bocassurfacademy_ activo (4 dic; la web lo enlaza), reserva por mail + depósito del 50 % a ciegas y mail del pie a info@mysite.com, 0 anuncios, demo https://bocas-surf-academy-ramalab.vercel.app, página https://claude.ai/artifact/DZBbGQwcVZaVvXapBC1ZYr, Tiempo 1 jue 17 dic.
- 2026-12-07 10:48 UTC · Bocas surf sessions listo: IG @bocassurfsessions activo (último posteo 5 oct, 63 días) y confirmado por lugar (su base es Klika Hostel, mismo plus code que su ficha de Google; el teléfono no aparece en los posteos), sin web, 0 anuncios, demo https://bocas-surf-sessions-ramalab.vercel.app, página https://claude.ai/artifact/4EbWwyiRbgpjw9v7VCyjQM, Tiempo 1 vie 18 dic.
- 2026-12-07 11:45 UTC · SurfnSail salteada: IG activo (28 nov), pero la web anda (el BOOK NOW abre un menú con WhatsApp y correo; sin scroll horizontal, sin fotos pixeladas, precios publicados). Fuga floja: sin píxel y WhatsApp sin texto. Su fecha (lun 21) pasa a The Experience Surf Camp.
- 2026-12-07 11:57 UTC · The Experience Surf Camp listo: IG activo (4 dic; la web lo enlaza), sin botón de reserva en la primera pantalla del móvil (primer Book Now a 4.513 px), sin link de WhatsApp, traductor Weglot dado de baja, 0 anuncios, demo https://the-experience-surf-camp-ramalab.vercel.app, página https://claude.ai/artifact/Cb5CHU5dzzbrszftLxrVyn, Tiempo 1 lun 21 dic.
- 2026-12-07 11:58 UTC · Cola terminada: 7 listas y 1 salteada (SurfnSail). Se apaga la tarea programada trig_01NNQfPdsRkmKzornDikisJn.
