# Plataforma de demos

Pedido de Rama (13-dic-2026): una app tipo panel, con barra lateral, para ver todas las webs que vamos creando, anotar los cambios que quiere en cada una, tildar si ya ofreció o no, y tener los mensajes para mandar. Es la evolución del Tablero de casos (que sigue publicado).

- Link: `fabrica/plataforma-url.txt` · slug del artifact: `52f40f71-8f97-445c-9398-5532314d689e` · privado de Rama.
- Secciones: Resumen, Demos (tarjetas con captura), ficha de cada demo (capturas, cambios, checklist de contacto, mensajes, ficha fija, bitácora), Cambios, Contacto (tabla de tildes), Mensajes, Calendario y Fuera del plan.
- Nada se envía desde la plataforma: los mensajes son para copiar (regla 3).

## Cómo se rehace

```
python3 scripts/plataforma.py            # con las capturas que ya hay
python3 scripts/plataforma.py --frescas  # saca capturas nuevas de cada demo publicada (unos 10 minutos)
```

Lee lo mismo que `tablero.py` (resumen.json, venta.json, estado.json, ficha.md, url.txt) y escribe `fabrica/plataforma/index.html` y `fabrica/plataforma/thumbs/`. Después se republica sobre el mismo artifact: `get_artifact` para la versión y `publish_files` con todos los archivos que lista el script (`index.html` y cada `thumbs/...`). **No hace falta volver a declarar capacidades** (`db` y `ui` quedan). Usá `--frescas` cuando una demo cambió de aspecto o entró un caso nuevo.

Se rehace en los mismos momentos que el tablero: al cerrar, pausar o descartar un caso y al anotar toques.

## Lo que escribe Rama (base del artifact, no el repo)

Republicar no borra nada de esto. Se lee con `db_list` / `db_get` y se escribe con `db_write` (herramientas `mcp__claude-artifacts__*`, con el slug de arriba).

| Colección | Documento | Campos |
|---|---|---|
| `notas` | uno por cambio pedido (id automático) | `slug` (caso, o `""` si es general), `texto`, `hecho` (bool), `creado` (ISO), `hechoEl` (AAAA-MM-DD), `respuesta` |
| `demos` | uno por caso (`demos/<slug>`) | `checks.<paso> = {v: bool, f: AAAA-MM-DD}` y `enviados.<tiempo>-<n> = AAAA-MM-DD` (o `false`) |

**Cambios pedidos (`notas`).** Cuando Rama pide "aplicá los cambios": `db_list` de `notas`, tomar las que tienen `hecho: false`, aplicar cada una en `casos/<slug>/` (arquitecto + chequeo + republicar la demo), y recién ahí `db_write` con `op: "update"` sobre `notas/<id>`: `{"hecho": true, "hechoEl": "<hoy>", "respuesta": "qué se hizo, en una línea"}`. Si algo no se puede (dato que la marca no publica), dejar `hecho: false` y escribir el motivo en `respuesta`. No borrar notas de Rama.

**Checklist de contacto (`demos/<slug>.checks`).** Las claves son los eventos de `venta.py`: `t1`, `t2`, `t3`, `t4`, `respondio`, `propuesta`, `gano`. Un paso se ve tildado si Rama lo tildó o si la bitácora (`venta.json`) ya tiene ese evento. Cuando Rama tilda algo que la bitácora no tiene, pasarlo con `python3 scripts/venta.py anotar casos/<slug> <paso> --fecha <f> --por Rama` (regla 11) en la corrida diaria. Si Rama lo destildó (`v: false`), no anotar nada: preguntarle.

No guardar ahí precios, datos de pago ni nada privado.
