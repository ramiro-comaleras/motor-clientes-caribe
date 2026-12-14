# Motor de clientes Caribe · Rama Lab

Este repo es el motor que consigue clientes para Rama Lab en el Caribe. Antes era la sala "Motor de clientes" de Hermes; ahora corre como un proyecto de Claude Code: un coordinador y un hilo por cada paso. Desde el 7-dic-2026 tiene dos mitades: **el motor** fabrica la demo de cada marca y **la fábrica** la lleva hasta la venta, el cobro, la entrega y la mensualidad.

Rama vive en Bocas del Toro (Panamá) y vende video con dron, webs con reserva directa, agentes de IA en WhatsApp, y eventos y retiros wellness. Hablale en español rioplatense con voseo, directo, como un socio.

## La cadena

**Motor (la demo):** buscador → radiologo → arquitecto ⇄ director-de-arte (2 rondas como mucho) → comunicador → resumen
**Fábrica (la venta):** ofertador → vendedor (Rama da los toques; el Tiempo 1 lo hace la tarea de toques, regla 3) → entregador → cuidador · detalle en `fabrica/LEEME.md`; dónde quedó y qué sigue, en `fabrica/pendientes.md`

| Paso | Skill | Qué deja en `casos/<slug>/` |
|---|---|---|
| Elegir la marca y quién decide | `buscador` | `ficha.md`, `antes-movil.png`, `antes-escritorio.png` |
| Fugas, Instagram y camino a la reserva | `radiologo` | `radiografia/radiografia.md` y capturas |
| La demo web (hero de video) | `arquitecto` | `index.html`, `diseno.md`, `despues-*.png`, `url.txt` |
| Revisión visual | `director-de-arte` (skill del repo) | `revision.md` |
| Plan de contacto por Instagram | `comunicador` | `contacto.md` |
| Página resumen para el celu (artifact) | `resumen` | `resumen.json`, `resumen.html`, `resumen-url.txt`, `venta.json` |
| Propuesta con números | `ofertador` | `oferta.json`, `propuesta.html` (la página del precio; `propuesta-movil.png` es una captura de la demo) |
| Hoja de hoy, reportes de Rama y respuestas | `vendedor` | `venta.json`, `bitacora.md`; `fabrica/hoy.html` |
| La web real del cliente que pagó | `entregador` | `entrega/` |
| Reporte mensual y próximo complemento | `cuidador` | `cuidado/` |
| Estado, informes y reparto de todo lo anterior | `coordinador` | `informe.md` |
| Tablero de todos los casos, con calendario de toques (artifact) | `resumen` y `coordinador` | `fabrica/tablero.html`, `fabrica/tablero-url.txt` |
| Plataforma de demos: todas las webs, cambios pedidos, checklist de contacto y mensajes (artifact con datos guardados) | `resumen` y `coordinador` | `fabrica/plataforma/`, `fabrica/plataforma-url.txt` |

## El tablero de casos

Rama pidió el 13-dic-2026 ver todos los casos juntos, siempre con el mismo formato: **nombre del lugar, dónde es, rubro, si tiene web hoy, problemática y solución**, más los links a la demo y al resumen. Ese formato no se cambia. Vive en una sola página para el celu (link en `fabrica/tablero-url.txt`) con dos vistas: **Casos** (una ficha por marca, agrupadas por lugar) y **Calendario** (cada marca aparece sola en los días de sus toques; al tocar una marca se abre su ficha con los mensajes para copiar).

- La arma `python3 scripts/tablero.py` leyendo cada `casos/<slug>/`: problemática = `radiologo.fugas` de `resumen.json`; solución = `demo_web.como_tapa_las_fugas`; fechas = el plan de `venta.json`. No se escribe nada a mano en el tablero.
- **Cada vez que se cierra un caso, se pausa, se descarta o se anota un toque**, se corre el script y se republica sobre el mismo artifact (versión con `get_artifact`, después `publish_files` con `index.html` = `fabrica/tablero.html`). También en la corrida diaria de la fábrica.
- Las marcas en pausa, dadas de baja o descartadas van juntas al final, en «Fuera del plan»: sin links, sin toques y fuera del calendario. Una baja se anota con `venta.py anotar casos/<slug> perdio` y se suma a `toques/pausados.json`.
- Rubros fijos: Hotel, Tours, Surf, Buceo, Inmobiliaria, Restaurante, Wellness. El script lo deduce de `tipo`; si se equivoca, poné `"rubro"` en `resumen.json`.

## La plataforma de demos

Rama pidió el 13-dic-2026 una app tipo panel para **ver todas las webs, anotar cambios para cada una, tildar si ya ofreció y copiar los mensajes** (link en `fabrica/plataforma-url.txt`). Tiene adentro la ficha fija y el calendario del tablero. Detalle en `fabrica/plataforma.md`.

- La arma `python3 scripts/plataforma.py` (con `--frescas` saca capturas nuevas de cada demo) y se republica sobre el mismo artifact con `publish_files`, en los mismos momentos que el tablero.
- **Lo que Rama escribe no está en el repo:** vive en la base del artifact. Sus cambios pedidos son la colección `notas`; sus tildes, `demos/<slug>`. Antes de tocar una demo, leé sus notas pendientes con `db_list`; al terminar un cambio, marcá la nota como hecha con una línea de respuesta. Los tildes de contacto se pasan a la bitácora con `venta.py anotar`.

## Mercado

- **Dónde:** el Caribe. Primero Bocas del Toro y el resto de Panamá; después Costa Rica, Colombia (San Andrés, Cartagena, Santa Marta), República Dominicana, México (Riviera Maya) y las islas.
- **Quiénes, en este orden:** hoteles y resorts boutique, operadores de turismo (tours, buceo, surf), inmobiliarias de propiedades turísticas, retiros y negocios wellness, marcas boutique y restaurantes con experiencia.
- **Descartá:** cadenas, franquicias y grandes grupos; negocios sin Instagram activo; los que ya tienen caso abierto (existe `casos/<slug>/estado.json`); los que ya son clientes de Rama.

## Reglas de todos los hilos

1. **La carpeta del caso es la fuente de verdad.** El estado vive en `estado.json` y solo se cambia con `scripts/estado.py` (tomar, pasar, ver, lista, reabrir). `"siguiente": "humano"` = caso cerrado: nadie lo toca salvo el coordinador.
2. **No inventes nada:** datos, precios, reseñas, cifras ni nombres. Lo que no aparece es "no aparece"; lo que no pudiste ver es "no se pudo verificar".
3. **Nadie envía nada.** Ni DM, ni WhatsApp, ni correo, ni comentarios. Los agentes preparan; Rama manda cada mensaje desde su cuenta. Única excepción (pedida por Rama el 7 dic 2026): el Tiempo 1 (seguir, me gusta y mirar historias) lo hace la tarea diaria "Instagram: toques del día" desde Chrome en la Mac de Rama (donde está su sesión de Instagram), siguiendo `toques/rutina.md`, con ritmo humano y frenando ante cualquier bloqueo o captcha.
4. **No hagas clic en anuncios**, no inicies sesión en cuentas de terceros y no completes reservas ni formularios.
5. **Cada demo es una propuesta, no la web oficial:** franja fina arriba que diga "Propuesta para <marca> · Rama Lab".
6. **Material de Rama:** solo las tomas de `biblioteca-web/` o del Context del proyecto. Nunca uses tomas de la carpeta "mita gami".
7. **Al pasar el turno:** primera línea del mensaje final `Caso <slug> listo para <siguiente>: casos/<slug>`, y debajo 5 líneas como mucho. El detalle queda en el archivo.
8. Correos y reportes: ramacomaleras@hotmail.com.
9. **Los precios salen solo de `fabrica/catalogo.json` y solo los cambia Rama.** Nadie escribe un número a mano, hace un descuento ni promete reservas o ingresos. Mientras el catálogo diga `"confirmado": false`, las propuestas son borradores y no se publican.
10. **La plata la maneja Rama.** Cobra por Yappy o transferencia a su cuenta; ningún agente pide, guarda ni escribe datos de pago ni números de cuenta. Los cobros se anotan con `venta.py` cuando Rama avisa.
11. **La venta se anota con `scripts/venta.py`** (`anotar`, `reporte`): eso escribe `bitacora.md` y calcula el próximo paso. No se edita a mano.

## Scripts (`scripts/`)

Motor: `estado.py`, `captura.py`, `pixeles.py`, `publicar.py`, `cazar.py`, `decisor.py`, `resumen.py`, `tablero.py`, `plataforma.py`, `toques.py`. Fábrica: `catalogo.py`, `propuesta.py`, `publicar_propuestas.py`, `venta.py`, `hoy.py`, `probar_fabrica.py`. Uso e instalación en `scripts/LEEME.md`.
Claves como variables del entorno en la nube, nunca en el repo: `SERPAPI_KEY`, `HUNTER_API_KEY`, `VERCEL_TOKEN` (y `VERCEL_TEAM_ID` si la demo va en un equipo de Vercel).
