# La fábrica · de la demo a la plata

El motor fabrica una demo por hora. El 7-dic-2026 había 16 demos listas, 0 toques anotados y nada preparado para después de «¿cuánto cuesta?»: ni precio, ni propuesta, ni cobro, ni entrega. La fábrica es esa otra mitad. Vive en este mismo repo porque trabaja sobre las mismas carpetas de caso.

## La línea

| Estación | Quién | Recibe | Deja |
|---|---|---|---|
| 1. Detectar | `buscador`, `radiologo` | un lugar y un tipo de negocio | marca, quién decide y 3 fugas medidas |
| 2. Fabricar | `arquitecto` ⇄ `director-de-arte` | las fugas | la demo publicada |
| 3. Acercarse | `comunicador`, `resumen` | la demo | plan de contacto en 4 tiempos, página del caso y `venta.json` |
| 3b. Calentar | tarea «Instagram: toques del día» (`toques.py`, `toques/rutina.md`) | el Tiempo 1 del plan | cuenta seguida, me gusta e historias vistas, anotado con `venta.py … --por Claude` |
| 4. Ofrecer | `ofertador` | caso cerrado + catálogo | `oferta.json` y `propuesta.html` (la página del precio) |
| 5. Vender | `vendedor` + **Rama** | el plan y la propuesta | Hoja de hoy, bitácora, respuestas listas, el sí |
| 6. Cobrar | **Rama** | el sí | la primera mitad en su cuenta (Yappy o transferencia) |
| 7. Entregar | `entregador` | la seña | la web real, el asistente de WhatsApp, Google e Instagram |
| 8. Cuidar | `cuidador` | cliente con mensualidad | reporte mensual y el próximo complemento |
| Medir | `hoy.py`, `venta.py lista` | todas las fichas | embudo y plata, todos los días |

## Lo que hace Rama, y solo Rama

1. **Los mensajes de Instagram**, a mano, desde la Hoja de hoy: responder una historia, conversar, mandar la demo y la propuesta. El Tiempo 1 (seguir, me gusta, mirar historias) lo hace la tarea diaria «Instagram: toques del día» desde su Chrome, por decisión de Rama del 7-dic-2026; se frena sola ante cualquier bloqueo. La Hoja muestra en qué anda, no se lo carga a Rama.
2. **Pegar el reporte** que arma la Hoja (o contarlo con sus palabras) en el chat.
3. **Los precios:** confirmarlos una vez («precios ok») y decidir todo lo que se salga del catálogo.
4. **La plata:** mandar los datos de pago y avisar cuando entra.
5. Las llamadas, los dominios y cualquier inicio de sesión.

Todo lo demás lo hacen los agentes.

## El día a día

- La corrida diaria sigue `fabrica/corrida-diaria.md`: abre fichas de casos nuevos, arma las propuestas que falten, genera la Hoja de hoy y la republica siempre en el mismo link (`fabrica/hoja-url.txt`). No manda correos. Rama aprobó la tarea programada de cada mañana el 7-dic-2026; mientras no esté creada (ver `fabrica/pendientes.md`), corre cuando pide «la hoja».
- Rama abre la Hoja, hace los toques, marca «Hecho» y pega el reporte en el chat.
- El coordinador corre `venta.py reporte`: queda la bitácora y se calcula el próximo paso.
- Si alguien contesta, el `vendedor` deja la respuesta lista en la Hoja. Si pregunta el precio, la respuesta es el link de la propuesta.

## Archivos

```
fabrica/catalogo.json            qué se vende, a cuánto y en qué condiciones (los precios los pone Rama)
fabrica/conocimiento-ventas.md   lo que sabe quien contesta por Rama (sale del catálogo)
fabrica/hoy.html · hoy.json      la Hoja de hoy (hoja-url.txt = el artifact donde se publica)
fabrica/sitio/                   las propuestas publicables, una carpeta por caso (sitio-url.txt = dónde quedaron)
fabrica/corrida-diaria.md        lo que hace la tarea programada de cada mañana
fabrica/pendientes.md            dónde quedó la fábrica y qué sigue (lo mantiene el coordinador)
casos/<slug>/oferta.json         qué se le ofrece a esa marca y con qué palabras
casos/<slug>/propuesta.html      la página del precio
casos/<slug>/venta.json          plan de toques con fechas, lo que pasó, el trato y la plata
casos/<slug>/bitacora.md         lo mismo, legible
casos/<slug>/entrega/            la web real, cuando pagó
casos/<slug>/cuidado/            reportes mensuales
```

## Las compuertas

- **Precios sin confirmar** (`"confirmado": false`): las propuestas llevan la franja BORRADOR, no se copian a `fabrica/sitio/` y `publicar_propuestas.py` se niega a publicar. Rama confirmó el catálogo el 7-dic-2026.
- **Texto para el cliente:** `propuesta.py` frena el voseo, las promesas de resultado y los complementos sin precio.
- **Propuestas publicadas:** cada una va en una dirección con una clave que no se adivina, sin indexar en buscadores. La manda Rama, a quien ya preguntó.
- **Nadie envía nada:** ni la Hoja ni ningún script mandan mensajes a clientes.
- **Freno de Instagram:** mientras `toques/freno.json` esté vigente no hay toques automáticos, y la Hoja lo dice arriba. Las marcas de `toques/pausados.json` tampoco se tocan.

## Etapas de la venta

`lista` → `calentando` → `conversando` → `ofrecida` → `propuesta` → `ganada` → `en-entrega` → `entregada` → `cuidando`. También `pausada` y `perdida`. Las calcula `venta.py` a partir de lo anotado; nadie las escribe a mano.

## Lo que todavía no hace

- **Entrada sola.** Hoy cada venta empieza con un toque de Rama. El paso siguiente es una página pública («pedí tu demo») para que la marca llegue sola y la fábrica le arme demo y propuesta.
- **Cobro con link.** Con un link de cobro de Yappy Comercial en `pagos.yappy_link`, la propuesta puede llevar el botón de pago.
- **Asistente de ventas en WhatsApp Business** de Rama, alimentado con `fabrica/conocimiento-ventas.md`.
- **Plan B del asistente.** El asistente que se entrega es el agente de IA de Meta dentro de WhatsApp Business. Si Meta no se lo habilitó a la cuenta del cliente, no hay otro camino armado; sería un asistente propio sobre la plataforma de WhatsApp.
