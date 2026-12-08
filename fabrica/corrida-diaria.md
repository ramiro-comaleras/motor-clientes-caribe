# Corrida diaria de la fábrica

Instrucciones de la corrida de cada mañana. La corre el coordinador cuando Rama pide «la hoja», o una tarea programada («Fábrica: hoja de hoy») **cuando Rama la apruebe: al 7-dic-2026 todavía no existe**. Cada corrida puede ser una sesión nueva. No le hables a nadie más que a Rama, y solo con el mensaje final.

1. **Repo.** Si no estás ya en el repo, sumá `ramiro-comaleras/motor-clientes-caribe` con permiso para empujar (add_repo) y clonalo; si ya estás, traé `origin/main` y trabajá sobre `origin/main` (empujá con `git push origin HEAD:main`; si hay cambios nuevos, `git pull --rebase origin main` y de nuevo). `pip install -r scripts/requirements.txt` si falta Pillow. Leé `CLAUDE.md` y `fabrica/LEEME.md`.
2. **Fichas.** `python3 scripts/venta.py abrir-todos`. Si un caso da aviso de fechas, anotalo para el mensaje final.
3. **Propuestas que faltan.** Para cada caso cerrado sin `oferta.json` (4 por corrida como mucho, primero el que tiene el próximo paso más cerca según `python3 scripts/venta.py lista`), seguí `.claude/skills/ofertador/SKILL.md` al pie de la letra. Si el catálogo cambió, `python3 scripts/propuesta.py --todas`.
4. **Publicar propuestas.** Solo si `python3 scripts/catalogo.py ver` dice `"confirmado": true` y existe la variable `VERCEL_TOKEN`: `python3 scripts/publicar_propuestas.py`. Sin el token, no publiques: lo hace el coordinador del proyecto del motor; decilo en el mensaje final.
5. **La Hoja.** `python3 scripts/hoy.py`. Publicá `fabrica/hoy.html` como artifact privado sobre el mismo de siempre: el link está en `fabrica/hoja-url.txt` (pedí su versión con get_artifact y republicá con publish_files: `index.html` = `fabrica/hoy.html`). Si el archivo no existe, creá el artifact «Hoja de hoy · Rama Lab» y guardá el link ahí.
6. **Commit y push** de lo que cambió (`fabrica/`, `casos/*/venta.json`, ofertas nuevas). Mensaje: `fabrica: hoja del AAAA-MM-DD`.
7. **Sin correo.** Esta corrida no manda correos ni mensajes a nadie: Rama todavía no pidió el correo diario. El aviso es el mensaje final. Si Rama lo pide, se cambia este paso.
8. **Mensaje final** (5 líneas como mucho, en rioplatense): qué toca hoy y con quién, cuántos minutos, el link de la Hoja (`fabrica/hoja-url.txt`), propuestas nuevas, y qué necesitás de Rama. Si hoy no hay nada para hacer, una sola línea.

Reglas: esta corrida no toca Instagram (el Tiempo 1 es de la tarea «Instagram: toques del día» y los mensajes son de Rama). Ningún mensaje a clientes. No cambies precios ni confirmes el catálogo: eso lo dice Rama. No publiques propuestas con el catálogo sin confirmar. No inventes datos. Si falta una herramienta, un acceso o una clave, hacé lo que se pueda, anotá qué faltó en el mensaje final y terminá.
