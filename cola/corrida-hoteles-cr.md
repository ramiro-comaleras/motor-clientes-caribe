# Corrida: un hotel del Caribe de Costa Rica por hora

Instrucciones para cada corrida de la tarea programada "Motor: hoteles CR, uno por hora". Cada corrida es una sesión nueva y hace UN caso completo de punta a punta.

1. `git fetch origin main` y trabajá sobre origin/main (si el clon local diverge, creá una rama desde origin/main y empujá con `git push origin HEAD:main`). `pip install -r scripts/requirements.txt`. Leé `CLAUDE.md`, `cola/hoteles-cr.md`, `cola/calidad-minima-demo.md`, `.claude/skills/arquitecto/estandar-rama.md` y `busquedas/2026-12-07-hoteles-caribe-cr/ranking.md`.
2. **Límite de 2 casos:** `python3 scripts/estado.py lista casos`. Contá los casos que no están en `humano`.
   - Si hay uno de esta cola `en curso` y está parado (más de 2 horas sin cambios), retomalo desde el paso que le toca y no arranques otro.
   - Si hay 2 o más casos abiertos, no arranques nada: anotá en la bitácora de la cola "AAAA-MM-DD HH:MM UTC · salteo la hora: 2 casos abiertos" y terminá.
3. **Cola terminada:** si no quedan filas `pendiente` ni `en curso` en `cola/hoteles-cr.md`, anotalo en la bitácora, apagá la tarea programada (update_trigger con enabled=false; id en la sección "Tarea programada") y terminá.
4. Tomá la primera fila `pendiente`. Marcala `en curso (<slug>)`, commit y push a main enseguida.
5. **Buscador** (skill `buscador`, **sin gastar créditos de SerpAPI**; Hunter, 1 consulta como mucho): verificá que el IG siga activo (≤ 90 días) con curl (UA de iPhone) a `https://www.instagram.com/<usuario>/embed/` o el navegador integrado; si no se puede, usá el dato de la cola y escribí "no se pudo volver a verificar". Si el IG tiene *, confirmá primero que es de ellos (ver la nota de la cola); si no se puede, salteala. Confirmá también la fuga medida (los botones "sin destino" se prueban a mano: pixeles.py dio un falso positivo con SurfnSail). Si está inactivo o la fuga no se confirma, marcá `salteada: <motivo>`, commit, y pasá a la siguiente `pendiente` en la misma corrida. Si no, abrí el caso con `estado.py tomar` y dejá `ficha.md` y capturas.
6. **Radiólogo** (skill `radiologo`): `radiografia/radiografia.md`.
7. **Arquitecto ⇄ director de arte** (skills `arquitecto` y `director-de-arte`), como mucho 2 rondas, aplicando calidad-minima-demo y estandar-rama. **Demo en español de Costa Rica con tú, nunca voseo** (si la web del hotel está solo en inglés, la demo puede ir en inglés). Franja "Propuesta para <marca> · Rama Lab". Tomas de Rama solo de `biblioteca-web/`. Publicá con `scripts/publicar.py`.
8. **Comunicador** (skill `comunicador`): `contacto.md` con el Tiempo 1 en la primera fecha libre de la lista de `cola/hoteles-cr.md`. El ofrecimiento es el paquete web + contenido para 2027.
9. **Página del caso** (skill `resumen`): `resumen.json` → `scripts/resumen.py` → artifact privado; link en `resumen-url.txt`. Después `informe.md` como dice la skill `coordinador`.
10. Marcá la fila `listo (<slug>)` con la fecha del Tiempo 1, agregá una línea en la bitácora de la cola (demo, página, Tiempo 1), commit y push a main.
11. **Si esa fue la última** (no queda ninguna `pendiente` ni `en curso`): apagá la tarea programada ya (update_trigger enabled=false), anotalo en la bitácora y empujá.
12. **Fábrica** (después de todo lo anterior, con el caso ya empujado): `python3 scripts/venta.py abrir casos/<slug>` y la skill `ofertador` para dejar su propuesta con números (`oferta.json` y `propuesta.html`; si el catálogo no está confirmado queda en borrador y no se publica). Commit y push. Si algo de este paso falla, anotalo en la bitácora de la cola y terminá igual: el caso ya está listo.

Reglas: nadie envía, sigue, da me gusta ni comenta nada. No inventes datos ("no se pudo verificar"). No hagas clic en anuncios ni completes formularios. Si falta una clave, un acceso o un script, anotalo en la bitácora de la cola, dejá la fila `en curso` con el motivo y frená.

Mensaje final de la corrida: primera línea `Caso <slug> listo para humano: casos/<slug>` (o "Hora salteada: <motivo>"), y debajo como mucho 5 líneas: demo, página del caso, fecha del Tiempo 1, qué decidiste por tu cuenta, qué falta.
