# Cola: hoteles del Caribe de Costa Rica (7 dic 2026)

Pedido de Rama: paquete conjunto de renovación de web + contenido para 2027. Rama eligió los **8 con fuga fuerte** del ranking `busquedas/2026-12-07-hoteles-caribe-cr/ranking.md` (ahí están el por qué de cada uno, los crudos de `cazar.py`, las mediciones de las webs y `instagram.json`). Reglas de cada corrida: `cola/corrida-hoteles-cr.md`.

**Regla de Instagram activo:** último posteo hace 90 días o menos.

| # | Marca | Lugar | Web | Instagram (7 dic) | Fuga medida | Tiempo 1 | Estado |
|---|---|---|---|---|---|---|---|
| 1 | Villas Inara Puerto Viejo | Puerto Viejo | villasinarapuertoviejo.com/es/ | @inara_pv (lo enlaza la web) · 14.306 seg. · último 4 dic | Anuncios activos en Meta (anunciante "Villas INARA Puerto Viejo") y la web sin píxel de Meta; web mínima (2.051 px). | mar 22 dic | listo (villas-inara) |
| 2 | Olinca Boutique Hotel | Puerto Viejo | hotelolinca.com | @olincaboutiquehotel (Maps) · 2.107 seg. · último 1 dic | Primera pantalla en negro en el celu (hero no carga), 11 fotos pixeladas, 17.000 px, sin medición. | mié 23 dic | listo (olinca) |
| 3 | Hotel 3 Bamboo Ecolodge | Cahuita | 3bamboo.com | @3_bamboo* · 2.030 seg. · último 25 sep | 157 px de scroll horizontal en el celu, logo roto, reserva en wubook. | lun 28 dic | listo (3-bamboo) |
| 4 | Black Bamboo | Puerto Viejo | blackbamboobb.com | @blackbamboo.cr* · 1.473 seg. · último 28 nov | La web enlaza un IG que ya no existe (@blackbamboo_bedandbreakfast); portada = formulario sin foto; sin medición. | mar 29 dic | listo (black-bamboo) |
| 5 | Hotel Escape Caribeño | Puerto Viejo | escapecaribeno.com | @hotelescapecaribeno (Maps) · 1.757 seg. · último 30 sep | 8 fotos pixeladas; "VER PRECIOS" sin destino según pixeles.py (confirmar a mano). | | salteada: web nueva (Next.js, coastalcode.dev) con motor de reservas propio; "VER PRECIOS" es el botón del buscador de fechas y anda (probado a mano: pide fechas); tiene GA4. Las "pixeladas" son miniaturas de 78 px. Fuga no confirmada |
| 6 | Wildlife Lodge Cahuita | Cahuita | wildlifelodge-cahuita.com | @wildlife_lodge_cahuita* ("Natural Bungalows in Cahuita") · 1.168 seg. · último 21 nov | 16 fotos chicas; "Check availability" sin destino según pixeles.py (confirmar a mano). | mié 30 dic | listo (wildlife-lodge-cahuita) |
| 7 | Umami Hotel | Puerto Viejo | umamihotel.com | @umamihotel* · 40.279 seg. · último 5 dic | Web corta y vieja que no enlaza el IG; sin Google Analytics (sí píxel de Meta). | lun 4 ene | listo (umami-hotel) |
| 8 | Playa 506 Beachfront Hostel & Ecolodge | Playa Cocles | playa506.com | @playa506 (Maps) · 1.953 seg. · último 16 nov | 913 reseñas; sin ninguna medición; reserva en motor externo (frontdeskmaster); portada oscura. | mar 5 ene | listo (playa-506) |

\* **IG que no enlaza ni la web ni Maps** (encontrado en DuckDuckGo). Antes de abrir el caso, confirmar que es de ellos: mismo teléfono/WhatsApp que en Google Maps (`busquedas/2026-12-07-hoteles-caribe-cr/cazar-*.json`) o que la web, mismas fotos del lugar, o el mismo nombre y lugar sin dudas. Si no se puede confirmar, se saltea.

## Cómo se usa (lo lee la tarea programada)

- Cada corrida toma la **primera fila `pendiente`** (o retoma un caso de esta cola que quedó a medias).
- Estados: `pendiente` → `en curso (<slug>)` → `listo (<slug>)` o `salteada: <motivo>`.
- **Fechas del Tiempo 1** (los de Bocas ocupan hasta el lun 21 dic): cada marca que llega a `listo` toma la primera fecha libre, en orden: mar 22, mié 23, lun 28, mar 29, mié 30 dic, lun 4, mar 5, mié 6 ene. Se saltean 24, 25 y 31 dic y 1 ene. Si una marca se saltea, su fecha pasa a la siguiente.
- **Fin:** la corrida que deja la última fila en `listo` o `salteada` (no queda ninguna `pendiente` ni `en curso`) apaga la tarea programada en ese mismo momento.

## Tarea programada

"Motor: hoteles CR, uno por hora" · id `trig_01ArePUF7X1BT2U4mJkQXa1b` · primera corrida ya (7 dic, disparada a mano), después a los :59 de cada hora (UTC). Se apaga con update_trigger enabled=false cuando la cola termina.

## Bitácora de la cola

- 2026-12-07 19:05 UTC · cola armada con los 8 que eligió Rama (hilo "Conseguir 10 hoteles del Caribe tico").
- 2026-12-07 19:00 UTC · tarea programada creada: trig_01ArePUF7X1BT2U4mJkQXa1b (a los :59 de cada hora); primera corrida disparada a mano.
- 2026-12-07 19:20 UTC · villas-inara listo: demo https://villas-inara-ramalab.vercel.app · página https://claude.ai/artifact/TzVBkwQaSUEz4bFP4sK3DA · Tiempo 1 mar 22 dic. Fuga: anuncios en Meta sin píxel. 0 créditos SerpAPI, 1 de Hunter.
- 2026-12-07 20:17 UTC · olinca listo: demo https://olinca-ramalab.vercel.app · página https://claude.ai/artifact/6W7YzvZvj1HRpEnRcnoi3B · Tiempo 1 mié 23 dic. Fuga: portada negra en el celu (video de YouTube que no carga) y sin ninguna medición. 0 créditos SerpAPI, 1 de Hunter.
- 2026-12-07 20:17 UTC · aviso: la demo publicada de villas-inara tiene texto roto en dos títulos (respiro "…en el CaribeNo es solo…nbsp;Sur" y datos "Notas que hablanHuéspedes que…", en ES y EN). Caso en humano: no lo toqué; lo decide Rama o el coordinador.
- 2026-12-07 20:18 UTC · villas-inara: arreglados dos títulos rotos de la demo (respiro y notas; un sed con & los había duplicado). Demo republicada y página del caso con capturas nuevas.
- 2026-12-07 21:13 UTC · 3-bamboo listo: demo https://3-bamboo-ramalab.vercel.app · página https://claude.ai/artifact/32Wr2EtRYeeCPuRr711mAS · Tiempo 1 lun 28 dic. Fuga: web rota en el celu (157 px de costado, logo roto) y sin WhatsApp; IG casi parado. IG confirmado (la web lo enlaza). 0 créditos SerpAPI, 1 de Hunter.
- 2026-12-07 22:14 UTC · black-bamboo listo: demo https://black-bamboo-ramalab.vercel.app · página https://claude.ai/artifact/KSoB6E16BkZfzKN7eM3WbM · Tiempo 1 mar 29 dic. Fuga: primera pantalla del celu = formulario sin foto, la web enlaza un IG que no existe y cero medición. IG confirmado por fotos. 0 créditos SerpAPI, 1 de Hunter.
- 2026-12-07 23:05 UTC · escape-caribeno salteada: la web es nueva y anda ("VER PRECIOS" = buscador de fechas con motor propio, probado sin completar nada; GA4). IG activo (último 30 sep). Falso positivo de pixeles.py, como SurfnSail. Paso a Wildlife Lodge en la misma corrida.
- 2026-12-07 23:16 UTC · wildlife-lodge-cahuita listo: demo https://wildlife-lodge-cahuita-ramalab.vercel.app · página https://claude.ai/artifact/ExBDhmm4UZNVRayE2trv6G · Tiempo 1 mié 30 dic. Fuga: sin reserva directa (el botón pide el correo; la demanda se va a Booking, 293 comentarios) y la web no enlaza el IG. IG confirmado por captions. 0 créditos SerpAPI, 1 de Hunter.
- 2026-12-08 00:15 UTC · umami-hotel listo: demo https://umami-hotel-ramalab.vercel.app · página https://claude.ai/artifact/3uGV2ArB1KPVDUj2zAKv7V · Tiempo 1 lun 4 ene. Fuga: 40 mil seguidores sin camino a la reserva (la web no enlaza el IG, botón grande "CONTACT US", motor escondido y en inglés) y sin GA4. IG confirmado por captions. 0 créditos SerpAPI, 1 de Hunter.
- 2026-12-08 01:15 UTC · playa-506 listo: demo https://playa-506-ramalab.vercel.app · página https://claude.ai/artifact/8QcczLpVy5zVWMsPgmQFfq · Tiempo 1 mar 5 ene. Fuga: cero medición (ni GA4, ni GTM, ni píxel), web solo en inglés y portada apagada. IG confirmado (la web lo enlaza). Motor frontdeskmaster no probado (Cloudflare bloquea la nube). 0 créditos SerpAPI, 1 de Hunter.
- 2026-12-08 01:16 UTC · cola terminada: 7 listos y 1 salteado (escape-caribeno). Tarea programada trig_01ArePUF7X1BT2U4mJkQXa1b apagada (enabled=false).
