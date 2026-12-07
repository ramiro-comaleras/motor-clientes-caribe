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
| `decisor.py` | `"<dominio>" [--nombre "Nombre Apellido"] [--salida archivo.json]` | `HUNTER_API_KEY` |

`_comun.py` tiene lo compartido (perfiles de móvil y escritorio, arranque de Chromium).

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
