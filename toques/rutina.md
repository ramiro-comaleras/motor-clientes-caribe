# Rutina diaria · Instagram: toques del día

La sigue la tarea programada "Instagram: toques del día" (todos los días, 12:41 hora de Panamá). Rama la pidió el 7 dic 2026: Claude hace el **Tiempo 1** de cada caso con demo (seguir, me gusta, mirar historias) desde @ramacomaleras, en el navegador de su Mac. **Nada más:** nunca DMs, comentarios, respuestas a historias, reacciones, ni dejar de seguir. El Tiempo 2 en adelante lo hace Rama.

## 0. Qué hace falta
- La sesión de Instagram de @ramacomaleras está en **Chrome de la Mac** (extensión Claude in Chrome, herramientas `mcp__claude-in-chrome__*`). El navegador integrado de la app Claude NO tiene la sesión iniciada. Abrí una pestaña propia (`tabs_create_mcp`) y cerrala al terminar.
- Antes de tocar nada, confirmá que la barra lateral dice "Foto del perfil de ramacomaleras". Si aparece "Iniciar sesión", frená y pedile a Rama que entre. Nunca escribas usuario ni contraseña.
- Si no hay Chrome conectado (Mac apagada o Chrome cerrado): avisale a Rama en una línea ("los toques de hoy quedan para mañana") y terminá. Mañana se recupera lo atrasado.

## 1. Calendario
```
git fetch origin main && git checkout -B toques-hoy origin/main
python3 scripts/toques.py hoy
```
- `frenado` con datos → Instagram bloqueó hace poco: no hagas nada, no escribas a Rama, terminá.
- `toques` = lo de hoy (si el caso está en `toques/plan.json`, las fechas salen de ahí y no del `contacto.md`: seguir un día, me gusta al siguiente, historia de Rama al tercero). `pausados` = casos que no se tocan (`toques/pausados.json`; se sacan de ahí cuando Rama confirma la cuenta).
- `responder_historia_rama` = casos donde hoy arranca el Tiempo 2: eso lo hace Rama a mano; nombralos en el mensaje.

## 2. Pendientes
1. **Follows atrasados:** Rama quiere seguidas todas las cuentas con demo (las de `python3 scripts/toques.py calendario` que no estén pausadas), aunque su Tiempo 1 sea más adelante. Las que todavía no seguís, seguilas de a poco, primero las de Tiempo 1 más cercano.
2. **Me gusta atrasados:** los toques de los 3 días anteriores que no figuren en `casos/<slug>/bitacora.md` como `(Claude)`, hacelos hoy.

## 3. Cada toque
1. Abrí `https://www.instagram.com/<usuario>/`. Si el perfil no existe o es privado, no hagas nada y anotalo.
2. **Seguir:** tocá el botón solo si dice "Seguir". Si dice "Siguiendo" o "Solicitado", ya está.
3. **Me gusta:** abrí el link del posteo. Si no hay link, buscalo en la grilla por la descripción (mirá una captura; ojo con los fijados) y si no estás seguro de cuál es, no des me gusta y anotá "no se encontró el posteo N". Si el toque dice "posteo nuevo si subieron algo", dale al más nuevo cuando sea posterior a los de `contacto.md`. Antes de tocar el corazón, leé su etiqueta: si dice "Ya no me gusta" ya está dado, **no lo toques**.
4. **Historias:** si el perfil tiene historia activa, mirala sin reaccionar ni responder y anotá en una línea de qué es (le sirve a Rama para el Tiempo 2). Cerrala con Escape.
5. Después de cada acción, captura: confirmá que el botón cambió ("Siguiendo", corazón rojo) y que no apareció ningún aviso.

## 4. Ritmo humano y frenos
- Entre una acción y la otra, 20 a 60 segundos; entre una cuenta y la otra, 1 a 2 minutos.
- Topes por día, contando todo: **8 follows y 15 me gusta** (la cuenta tuvo un bloqueo de follows el 7 dic; el 8 dic se siguieron 7 cuentas espaciadas sin problema). Lo que pase del tope queda para el día siguiente.
- **Frená todo en el acto**, sin reintentar, si aparece "Vuelve a intentarlo más tarde", "Limitamos la frecuencia", "Restringimos cierta actividad", "Acción bloqueada", un captcha, "Confirma que eres tú", un pedido de código o cualquier verificación. Tocá solo "Aceptar" para cerrar el aviso (nunca "Avísanos"). Escribí `toques/freno.json` con `"hasta"` = hoy + 2 días y el motivo, commit, avisale a Rama y terminá.

## 5. Bitácora y cierre
La bitácora la escribe `scripts/venta.py` (no se edita a mano). Cada acción, en el momento:
- Primer día del Tiempo 1 de un caso, hecho completo: `python3 scripts/venta.py anotar casos/<slug> t1 --por Claude --nota "seguí @<usuario> y me gusta al posteo N"`
- Todo lo demás (follow adelantado, me gusta de los días 2 y 3, historia vista, posteo no encontrado, bloqueo): `python3 scripts/venta.py anotar casos/<slug> nota --por Claude --nota "<qué hice>"`

Al final: `git add casos toques && git commit -m "Toques de Instagram del <fecha>" && git push origin HEAD:main` (Rama quiere todo en main; si rechaza, `git pull --rebase origin main` y de nuevo).

Mensaje a Rama, corto: a quién se siguió, cuántos me gusta, qué historias había, si hubo algún freno, y a quién le toca hoy responder una historia. Si no había nada que hacer, no escribas.
