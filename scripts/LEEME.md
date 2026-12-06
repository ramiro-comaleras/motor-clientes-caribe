# Scripts del motor

Copiá a esta carpeta los scripts de la sala de Hermes, que están en tu Mac en `~/Downloads/estudio-web/scripts/`:

- `estado.py` (tomar, pasar, ver, lista, reabrir)
- `captura.py` (capturas en móvil y escritorio, y el recorrido del scroll)
- `pixeles.py` (medición, botones y enlaces a las bibliotecas de anuncios)
- `publicar.py` (publica `index.html` en Vercel)
- `cazar.py` (búsqueda con SerpAPI)
- `decisor.py` (Hunter)
- `requirements.txt`

No copies `contacto_facundo.py`, `informe_pdf.py` ni `vigia.py`: eran de Rédito y de Hermes.

**Cambios que hay que hacer** (se los podés pedir al primer hilo del proyecto):
1. En `estado.py`, los pasos válidos ahora son `buscador`, `radiologo`, `arquitecto`, `comunicador` y `humano` (antes: shooter, radiologo, arquitecto, curador, comunicador).
2. En `publicar.py`, el sufijo de Vercel pasa de `-redito` a `-ramalab`.
3. En `cazar.py`, que acepte cualquier país (antes forzaba España).

**Claves:** SerpAPI, Hunter y el token de Vercel van como secretos del entorno en la nube del proyecto (Project settings › Environment), nunca en el repo. Hay que habilitar en la red del entorno: serpapi.com, api.hunter.io, api.vercel.com, www.facebook.com e instagram.com.
