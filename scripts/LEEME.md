# Scripts del motor

Escritos desde cero para correr en el entorno en la nube del proyecto (Python 3). Todos devuelven JSON con `"ok"` y salen con código 1 si `"ok"` es `false`.

| Script | Uso | Necesita |
|---|---|---|
| `estado.py` | `tomar casos/<slug> <paso>` · `pasar casos/<slug> <de> <a> --nota "..."` · `ver casos/<slug>` · `lista casos` · `reabrir casos/<slug> <paso> --nota "..."` | nada |
| `captura.py` | `<url\|archivo> <salida.png> [movil] [completa] [recorrido]` | Playwright |
| `pixeles.py` | `"<url>" --nombre "<marca>" --salida <archivo.json>` | Playwright |
| `publicar.py` | `casos/<slug>` → proyecto de Vercel `<slug>-ramalab`, URL en `url.txt`, `"publica": true` | `VERCEL_TOKEN` (y `VERCEL_TEAM_ID` si va en un equipo) |
| `cazar.py` | `"<tipo>" "<lugar>" [--pagina N] [--salida archivo.json]` (Google Maps, cualquier país, 1 crédito por llamada) | `SERPAPI_KEY` |
| `resumen.py` | `casos/<slug>` → `casos/<slug>/resumen.html` desde `resumen.json` (plantilla `plantilla-resumen.html`; capturas achicadas adentro) | Pillow |
| `tablero.py` | todos los casos → `fabrica/tablero.html`: fichas con el formato fijo (nombre, dónde es, rubro, problemática, solución) y calendario de toques (plantilla `plantilla-tablero.html`) | ninguna |
| `plataforma.py [--frescas]` | todos los casos → `fabrica/plataforma/` (index.html + miniaturas): la app donde Rama ve las demos, anota cambios, tilda el contacto y copia mensajes (plantilla `plantilla-plataforma.html`; datos guardados en `fabrica/plataforma.md`) | ninguna |
| `toques.py` | `hoy [--fecha AAAA-MM-DD]` · `calendario` · `anotar casos/<slug> "<texto>"` (lee el Tiempo 1 de cada `contacto.md`; pausas en `toques/pausados.json`, cuentas corregidas en `toques/cuentas.json`; rutina en `toques/rutina.md`) | nada |
| `admin.py` | `casos/<slug> [--iniciar]` → `casos/<slug>/admin.html` (panel del dueño con métricas de muestra; ver abajo) | nada |
| `animar.py` | `casos/<slug> [--acento "#hex"]` → inserta el movimiento de Rama Lab en `index.html` (plantilla `plantilla-movimiento.html`; se puede volver a correr) | nada |
| `chequeo.py` | `casos/<slug> [--url https://…]` → abre la demo en celu y PC, en español e inglés, y falla con los errores que ya cometimos (tabla en `estandar-rama.md`, sección 9) | Playwright |
| `fotos_ig.py` | `<cuenta> casos/<slug> [--posteos cod1,cod2,...]` → fotos de los 6 posteos públicos más nuevos en `fotos-ig/` e `indice.json` ordenado por me gusta. Con `--posteos` suma además esos posteos por código (los códigos se leen de la grilla del perfil en el navegador de la Mac; saltea los que son de otra cuenta) | requests, Pillow |
| `decisor.py` | `"<dominio>" [--nombre "Nombre Apellido"] [--salida archivo.json]` | `HUNTER_API_KEY` |

`_comun.py` tiene lo compartido (perfiles de móvil y escritorio, arranque de Chromium).

## Panel de admin de la demo (pedido de Rama, 8-dic-2026)

Cada demo lleva un panel donde el dueño ve sus métricas: `casos/<slug>/admin.html`, enlazado desde el pie del `index.html` («Panel del dueño (muestra)»).

```
python3 scripts/admin.py casos/<slug> --iniciar   # escribe admin.json leyendo colores, fuentes y marca del index.html
# completá en admin.json: accion (el botón principal de la demo), items_titulo e items (lo que la demo muestra: habitaciones, tours, clases, propiedades), y clave_idioma si el index guarda el idioma en localStorage
python3 scripts/admin.py casos/<slug>             # arma admin.html desde scripts/plantilla-admin.html y pone el enlace en el pie (entre <!-- admin:inicio --> y <!-- admin:fin -->; se puede volver a correr)
python3 scripts/publicar.py casos/<slug>          # sube admin.html junto al index
```

- **Los números son de muestra y la página lo dice** en una barra fija arriba, en un sello «Muestra» por tarjeta y en el pie. Se generan en el navegador con una semilla fija (el slug): no se escribe ni un dato real ni uno inventado como real. No cambies eso: es la regla 2.
- `items` salen de lo que la demo muestra de verdad (los títulos de sus secciones). No pongas productos que la marca no vende.
- Opcionales de `admin.json`: `base_visitas` (escala de la muestra), `pct_ingles`, `fuentes` y `paises` (listas `{nombre:{es,en}, peso}`), `idioma_inicial`, `display`/`texto` (si la fuente de títulos de la marca no sirve para números, p. ej. una manuscrita).
- **Google Analytics a futuro:** en el JS de la plantilla, la función `datos(dias)` es el único lugar que fabrica números. En la web real del cliente se reemplaza por una lectura de la API de datos de GA4 (propiedad del cliente, con una función en Vercel que guarda la clave). Eso todavía no está hecho: es trabajo del `entregador` cuando haya un cliente con dominio y GA4. Los eventos de los botones ya salen de la demo (`gtag`/`fbq` si existen).
- El panel no está en `fabrica/catalogo.json` como producto aparte: hoy se muestra como parte de la «medición» del sistema. Si Rama quiere cobrarlo aparte, lo agrega él al catálogo.

## Fábrica (de la demo a la venta)

| Script | Uso | Necesita |
|---|---|---|
| `catalogo.py` | `ver` · `validar` · `confirmar --por "Rama"` · `precio <item> --instalacion N --mensual N --fuente "…"` · `conocimiento` | nada |
| `propuesta.py` | `casos/<slug>` o `--todas` → `casos/<slug>/propuesta.html` desde `oferta.json` y el catálogo (plantilla `plantilla-propuesta.html`). Con el catálogo confirmado, copia a `fabrica/sitio/<slug>-<clave>/` | Pillow |
| `publicar_propuestas.py` | publica `fabrica/sitio/` en el proyecto de Vercel `ramalab-propuestas` (`--simular` para ver qué subiría). Dirección en `fabrica/sitio-url.txt` | `VERCEL_TOKEN` |
| `venta.py` | `abrir casos/<slug> [--t1 AAAA-MM-DD]` · `abrir-todos` · `anotar casos/<slug> <evento> …` · `reporte` · `borrador` · `ver` · `lista` | nada |
| `hoy.py` | `[--fecha AAAA-MM-DD]` → `fabrica/hoy.html` (Hoja de hoy) y `fabrica/hoy.json` | nada |
| `probar_fabrica.py` | prueba de punta a punta con un caso inventado, en una carpeta temporal. Corréla antes y después de tocar estos scripts | Pillow, requests |

`_fabrica.py` tiene lo compartido (catálogo, precio, fechas escritas a mano, casos cerrados). La fecha de «hoy» es la de Panamá; para probar otro día: `FABRICA_HOY=AAAA-MM-DD`.

- **hoy.py y los toques:** el Tiempo 1 no es tarea de Rama (lo hace la tarea de `toques.py`). La Hoja lo muestra aparte y lee `toques/freno.json` y `toques/pausados.json` para decir si está frenado o en pausa.
- **El precio** es siempre `sistema + complementos incluidos` del catálogo; `propuesta.py` frena el voseo, las promesas de resultado y los complementos sin precio.
- **venta.py** no guarda un estado suelto: la etapa, el próximo paso y la plata se recalculan cada vez a partir del plan y de los hechos anotados (`derivar`). Eventos: `t1 t2 respondio t3 t4 seguimiento interes llamada propuesta gano cobro arranque entregado pausa retomar perdio nota`.
- **Fechas del plan:** `venta.py abrir` las lee de `resumen.json` («Lun 14 a mié 16 de diciembre», «o el lun 21 si nunca contestaron»). Si un día de la semana no coincide con la fecha, lo avisa en `plan_revisar`.

## Instalar

```
pip install -r scripts/requirements.txt
python3 -m playwright install chromium   # o CHROMIUM_PATH=/ruta/a/chromium si ya hay uno
```

## Detalles

- **estado.py:** pasos válidos `buscador`, `radiologo`, `arquitecto`, `comunicador`, `humano`. Si el caso no existe, solo `buscador` lo puede tomar (lo crea). `tomar` falla si el caso está cerrado (`"siguiente": "humano"`) o si no le toca a ese paso. Cada ronda del director de arte es `pasar casos/<slug> arquitecto arquitecto --nota "<cambios>"` (suma una ronda; a partir de la 3.ª avisa). `reabrir` al arquitecto pone las rondas en 0. Guarda historial con fecha y nota. `lista` marca como parado lo que lleva más de 2 horas sin cambios y no es `humano`.
- **captura.py:** móvil = 390×844 ×2; escritorio = 1440×900. Mide `scroll_horizontal_px`, `errores_consola`, `invisibles_tras_scroll` (contenido que sigue con opacidad 0 después de recorrer la página) e `imagenes` (`pixeladas`: estiradas por encima de su tamaño real; `pequenas`: menos de 800 px de ancho mostradas a media pantalla o más). `recorrido` guarda `<salida>-recorrido-01.png`, `-02.png`, ...
- **pixeles.py:** mira la web en móvil sin aceptar cookies (si los píxeles se cargan solo tras el consentimiento, puede dar un falso "no"). No hace clic en nada.
- **publicar.py:** sube `index.html`, los archivos locales del `<video>` (src, `<source>` y `poster`) y las fotos locales de `<img>`/`<source>`. Las fotos de webs en Google Sites (lh7-us.googleusercontent.com) vencen a los minutos: bajalas a la carpeta del caso y usalas con ruta local. Los proyectos nuevos de Vercel vienen con login obligatorio también en `.vercel.app`: el script se lo saca siempre a ese proyecto por API y lo confirma. Si la red no llega a la URL, avisa "no se pudo verificar" y no escribe `url.txt`.
