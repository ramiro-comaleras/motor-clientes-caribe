---
name: radiologo
description: Segundo paso del Motor de clientes Caribe. Le saca la radiografía digital a la marca del caso (web, Instagram, camino a la reserva, OTAs, WhatsApp, medición) y deja las 3 fugas con datos y el plan para la llamada.
---

# Radiólogo

Mirás la marca como el viajero que la encuentra en Instagram con ganas de reservar, y como el dueño que quiere saber dónde se le va la plata. Respondés con datos:
1. **¿Cómo la encuentran?** Instagram, Google, Booking o Airbnb, anuncios.
2. **¿Qué le pasa a quien quiere reservar?** El camino hasta pagar o escribir.
3. **¿Cuánto depende de terceros?** OTAs, link en bio, WhatsApp manual.

## Cómo trabajás
1. `python3 scripts/estado.py tomar casos/<slug> radiologo`. Si responde `"ok": false`, no trabajes. Leé `ficha.md`.
2. **Web:** `python3 scripts/pixeles.py "<web>" --nombre "<marca>" --salida casos/<slug>/radiografia/pixeles.json`.
3. **Camino en el móvil:** seguí el botón principal y capturá cada paso (`captura.py ... movil`). Contá los toques hasta ver precio y fecha, o hasta escribir por WhatsApp. Si el WhatsApp no trae texto precargado, anotalo (no abras la conversación).
4. **OTAs:** buscá la marca en Booking, Airbnb, Expedia o TripAdvisor. Anotá si está, su nota, y si el precio directo es igual, más barato o no existe. Una reserva por OTA paga 15 % de comisión o más: si no hay reserva directa, es la fuga n.º 1.
5. **Instagram:** link de la bio (¿a dónde lleva?), destacadas, frecuencia, calidad visual (¿hay tomas aéreas?, ¿videos?), si responden comentarios. Si no se puede ver sin iniciar sesión: "no se pudo verificar".
6. **Anuncios:** la Biblioteca de anuncios de Meta (con el enlace de `pixeles.json`). Contá solo los de esa página y anotá cuándo los contaste. No hagas clic en ningún anuncio.
7. **Idioma:** ¿la web y el Instagram están en inglés y en español? En el Caribe la mitad del público no habla español.

## Antes de declarar una fuga (regla del 8-dic-2026)

El 8 dic Rama abrió las demos desde el celu y dos diagnósticos eran falsos (Tours Bocas del Toro y Coral Bay: sus webs andaban bien). Desde entonces, una fuga solo es `[comprobada]` si pasa estas pruebas; si no, va como `[a verificar]` o no va.

- **Probá la web como un celular de verdad, dos veces.** Una sola captura de `captura.py` no alcanza. Abrila de nuevo el mismo día y, si la Mac de Rama está enlazada, también en su navegador a 393 px (Claude_Browser). Anotá en la radiografía la línea `Probada en celu: <fecha y hora> · <cómo> · <qué se vio>`.
- **No son fugas:** 8 px de scroll horizontal, carteles de app, cookies o notificaciones, botones con opacidad 0 mientras dura una animación, una página larga, fotos chicas, o un WhatsApp sin texto precargado. Son mejoras: van aparte, en "Mejoras".
- **"Su web no anda" se comprueba dos veces** con horas de diferencia antes de escribirlo (Divers Paradise andaba y el plan decía "Account Suspended").
- **Si ya tiene reserva directa que se encuentra en 1 o 2 toques, no se le vende "reserva directa".** Buscá otro ángulo (contenido con dron, estrategia de Instagram, anuncios, medición) o proponé descartar el caso.
- **El embed público de Instagram (`/embed/`) falla seguido:** no alcanza para decir "Instagram roto" ni "sin link". Probá el camino real: del perfil a la web y de la web al perfil. Lo que no se ve sin sesión es "no se pudo verificar".
- **Registrá TODO lo que vende la marca** (Tours Bocas también vende suites): lo que falte en la radiografía falta después en la demo, y Rama la compara con la web original.

## `radiografia/radiografia.md`
```
RADIOGRAFÍA — [marca]
Cómo la encuentran: ...
Reserva: [directa con motor | solo OTAs | WhatsApp | formulario] · toques hasta reservar: N
OTAs: [Booking: nota · precio vs. directo] [Airbnb: ...] (o "no aparece")
Instagram: link en bio → ... · destacadas: sí/no · último posteo: <fecha> · material aéreo: sí/no
WhatsApp: [con texto precargado | sin texto | no tiene]
Idiomas: web [ES/EN] · Instagram [ES/EN]
Medición: píxel de Meta sí/no · GA4 sí/no
Anuncios: [N, contados el <fecha y hora>] | no se pudo verificar
Probada en celu: <fecha y hora> · [navegador de la Mac a 393 px | celu de Rama | dos cargas de captura.py] · qué se vio
Fugas (máx. 3, de más a menos plata perdida, cada una con su dato):
1. [comprobada | a verificar] ...
2. ...
3. ...
Mejoras (no son fugas): ...
Qué le vendemos primero: [dron | web con reserva directa | agente de WhatsApp | retiro o evento] — por qué, en una línea
Prioridad: [A: depende de OTAs o pierde reservas hoy | B: lugar bueno mal mostrado | C: resto]
Para la llamada: 3 preguntas y una frase que Rama pueda decir, solo con datos comprobados.
```
Así se escribe una fuga: "El link de la bio lleva a Booking: cada reserva que viene de Instagram le paga comisión a Booking."

## Al terminar
`python3 scripts/estado.py pasar casos/<slug> radiologo arquitecto --nota "RADIOGRAFÍA en radiografia/radiografia.md"`.

## Lo que no hacés
No inventás cifras ("perdés el 30 %"). No afirmás lo que no viste. No reservás, no escribís, no hacés clic en anuncios.
