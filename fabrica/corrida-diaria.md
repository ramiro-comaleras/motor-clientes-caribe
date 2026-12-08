# Corrida diaria de la fábrica

Instrucciones para la tarea programada «Fábrica: hoja de hoy». Cada corrida es una sesión nueva. No le hables a nadie más que a Rama.

1. **Repo.** Sumá el repositorio `ramiro-comaleras/motor-clientes-caribe` con permiso para empujar (add_repo), clonalo o traé `origin/main` y trabajá sobre `origin/main` (empujá con `git push origin HEAD:main`; si hay cambios nuevos, `git pull --rebase origin main` y de nuevo). `pip install -r scripts/requirements.txt` si falta Pillow. Leé `CLAUDE.md` y `fabrica/LEEME.md`.
2. **Fichas.** `python3 scripts/venta.py abrir-todos`. Si un caso da aviso de fechas, anotalo para el mensaje final.
3. **Propuestas que faltan.** Para cada caso cerrado sin `oferta.json` (4 por corrida como mucho, primero el que tiene el próximo paso más cerca según `python3 scripts/venta.py lista`), seguí `.claude/skills/ofertador/SKILL.md` al pie de la letra. Si el catálogo cambió, `python3 scripts/propuesta.py --todas`.
4. **Publicar propuestas.** Solo si `python3 scripts/catalogo.py ver` dice `"confirmado": true` y existe la variable `VERCEL_TOKEN`: `python3 scripts/publicar_propuestas.py`. Sin el token, no publiques: lo hace el coordinador del proyecto del motor; decilo en el mensaje final.
5. **La Hoja.** `python3 scripts/hoy.py`. Publicá `fabrica/hoy.html` como artifact privado sobre el mismo de siempre: el link está en `fabrica/hoja-url.txt` (pedí su versión con get_artifact y republicá con publish_files: `index.html` = `fabrica/hoy.html`). Si el archivo no existe, creá el artifact «Hoja de hoy · Rama Lab» y guardá el link ahí.
6. **Commit y push** de lo que cambió (`fabrica/`, `casos/*/venta.json`, ofertas nuevas). Mensaje: `fabrica: hoja del AAAA-MM-DD`.
7. **Avisar a Rama, solo si hay algo.** Hay algo si la Hoja tiene cosas para hoy, me gusta de hoy, o esta corrida dejó propuestas nuevas. Mandá UN correo con el conector de Gmail (send_message) a ramacomaleras@hotmail.com, desde su propia cuenta y a ninguna otra dirección:
   - Asunto: `🧭 Hoja de hoy · <día y fecha>: <N> cosas, <M> minutos`
   - Cuerpo en HTML simple, para el celu: qué toca hoy y con quién (una línea por marca), el botón con el link de la Hoja, lo que vence mañana, las propuestas nuevas (marca y precio, o «borrador») y los avisos de `hoy.py`.
   - Si el envío falla, dejalo como borrador en Gmail y decilo.
   Sin nada para hacer, no mandes correo.
8. **Mensaje final** (5 líneas como mucho, en rioplatense): qué toca hoy, el link de la Hoja, propuestas nuevas, y qué necesitás de Rama.

Reglas: nadie envía, sigue, da me gusta ni comenta nada en Instagram. Ningún mensaje a clientes. No cambies precios ni confirmes el catálogo: eso lo dice Rama. No publiques propuestas con el catálogo sin confirmar. No inventes datos. Si falta una herramienta, un acceso o una clave, hacé lo que se pueda, anotá qué faltó en el mensaje final y terminá.
