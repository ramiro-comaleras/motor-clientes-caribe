# Corrida nocturna: una marca por hora

Instrucciones para cada corrida de la tarea programada "Motor: una marca por hora". Cada corrida es una sesión nueva y hace UN caso completo de punta a punta.

1. `git checkout main && git pull`. Leé `CLAUDE.md`, `cola/top10.md`, `cola/calidad-minima-demo.md` y `.claude/skills/arquitecto/estandar-rama.md`.
2. **Límite de 2 casos:** `python3 scripts/estado.py lista casos`. Contá los casos que no están en `humano`.
   - Si hay uno de esta cola `en curso` y está parado (más de 2 horas sin cambios), retomalo desde el paso que le toca y no arranques otro.
   - Si hay 2 o más casos abiertos (no `humano`), no arranques nada: anotá en la bitácora de la cola "AAAA-MM-DD HH:MM · salteo la hora: 2 casos abiertos" y terminá.
3. **Cola terminada:** si no hay filas `pendiente` en `cola/top10.md` , anotalo en la bitácora, apagá la tarea programada (update_trigger con enabled=false; el id está en `cola/top10.md`, sección "Tarea programada") y terminá. Si no podés apagarla, decilo en el mensaje final.
4. Tomá la primera fila `pendiente`. Marcala `en curso (<slug>)`, commit y push a main enseguida (así la corrida siguiente no la toma).
5. **Buscador** (skill `buscador`, sin gastar créditos de SerpAPI; Hunter, 1 consulta como mucho): verificá que el Instagram siga activo (último posteo ≤ 90 días). Probá el embed público con el navegador que tengas; si no se puede leer, usá el dato de `cola/top10.md` (verificado el 7 dic) y escribí "no se pudo volver a verificar". Si la marca no tiene web (marcada con * en la cola), confirmá primero que el IG es de ellos (mismo teléfono/WhatsApp que en Google Maps, que está en `busquedas/2026-12-07-tours-bocas/cazar-*.json`); si no se puede confirmar, salteala. Si está inactivo o el negocio no tiene una fuga concreta, marcá la fila `salteada: <motivo>`, commit, y pasá a la siguiente `pendiente` en la misma corrida. Si no, abrí el caso con `estado.py tomar` y dejá `ficha.md` y capturas.
6. **Radiólogo** (skill `radiologo`): `radiografia/radiografia.md`.
7. **Arquitecto ⇄ director de arte** (skills `arquitecto` y `director-de-arte`), como mucho 2 rondas, aplicando calidad-minima-demo y estandar-rama. Demo en tú (Panamá). Publicá con `scripts/publicar.py`.
8. **Comunicador** (skill `comunicador`): `contacto.md` con el Tiempo 1 en la primera fecha libre de la lista de `cola/top10.md` (no pisar lun 7, mar 8, mié 9, jue 10 ni las ya tomadas en la cola).
9. **Página del caso** (skill `resumen`): `resumen.json` → `scripts/resumen.py` → artifact privado; link en `resumen-url.txt`. Después `informe.md` como dice la skill `coordinador`.
10. Marcá la fila `listo (<slug>)` con la fecha del Tiempo 1, agregá una línea en la bitácora de la cola, commit y push a main.

Reglas: nadie envía, sigue, da me gusta ni comenta nada. No inventes datos ("no se pudo verificar"). No hagas clic en anuncios ni completes formularios. Si falta una clave, un acceso o un script, anotalo en la bitácora de la cola, dejá la fila `en curso` con el motivo y frená.

Mensaje final de la corrida: primera línea `Caso <slug> listo para humano: casos/<slug>` (o "Hora salteada: <motivo>"), y debajo como mucho 5 líneas: demo, página del caso, fecha del Tiempo 1, qué decidiste por tu cuenta, qué falta.
