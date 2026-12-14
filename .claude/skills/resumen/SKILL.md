---
name: resumen
description: Último paso de cada caso del Motor de clientes Caribe, después del comunicador. Arma una página simple para el celu que resume todo lo que hicieron los agentes (buscador, radiólogo, demo, plan de contacto con botón Copiar en cada mensaje) y la publica como artifact privado.
---

# Resumen del caso

Cuando el comunicador pasa el caso a `humano`, armás la página que Rama abre en el celu para ver el caso entero en dos minutos y copiar cada mensaje con un toque. No cambiás `estado.json` ni tocás la demo.

## 1. Leé el caso
`ficha.md`, `radiografia/radiografia.md`, `diseno.md`, `revision.md`, `contacto.md`, `url.txt`, `estado.json` y las capturas (`antes-*.png`, `radiografia/*.png`, `despues-*`, `instagram-ultimos-posteos.png`). Para la demo usá las capturas más nuevas (las de la última vuelta: mirá `git log -- casos/<slug>/<archivo>`).

## 2. Escribí `casos/<slug>/resumen.json`
Copiá la forma de `casos/divers-paradise-bocas/resumen.json`. Claves:
- `marca`, `tipo`, `lugar`, `instagram` (sin @), `demo` (si falta, se toma de `url.txt`), `en_una_frase` (2 frases como mucho), `ofrecer_primero`.
- `portada`: `{"antes": "<captura móvil de su web o perfil hoy>", "despues": "<primera pantalla de la demo en el móvil>"}`.
- `buscador`: `titulo` (el hallazgo, no "Buscador"), `por_que` (lista), `datos` (pares `[etiqueta, valor]`), `descartadas` (pares `[marca, motivo]`), `capturas` (pares `[ruta, epígrafe]`).
- `radiologo`: `titulo`, `fugas` (pares `[título, dato]`, máx. 3), `datos`, `frase`, `capturas`.
- `demo_web`: `titulo`, `como_tapa_las_fugas`, `capturas` (5 a 7, móvil primero), `vueltas` (pares `[versión, qué pidió el director de arte o Rama y cómo terminó]`), `medido`.
- `contacto`: `idioma`, `antes` (lo que hay que mirar antes del tiempo 4), `tiempos` (4 objetos con `titulo`, `cuando`, `pasos`, `mensajes` = pares `[cuándo usarlo, texto exacto]`), `si_contestan`, `si_no_contestan`.
- `pendientes`, `no_decir`, `preguntas_llamada`.

Reglas:
- **Nada nuevo.** Cada dato y cada mensaje sale tal cual de los archivos del caso. Lo que no está, no va. "No se pudo verificar" se deja así.
- **Mensajes exactos:** copiá los DMs y respuestas de `contacto.md` letra por letra (cada uno tiene su botón Copiar). Van en el idioma del cliente (Panamá, Costa Rica, Colombia: tú).
- Lo que es para Rama (títulos, pasos, pendientes) va en voseo, corto y directo.
- Rutas de capturas relativas a la carpeta del caso.

## 3. Generá y revisá
```
python3 scripts/resumen.py casos/<slug>
```
Deja `casos/<slug>/resumen.html` (un solo archivo, capturas achicadas adentro). Mirala en 390 px con Playwright: sin scroll horizontal, sin errores de consola, los botones Copiar copian.

## 4. Publicá
Con la herramienta de artifacts (`publish_files`): `index.html` = `casos/<slug>/resumen.html`, título `Caso <marca>`, queda privado. Si ya existe `resumen-url.txt`, republicá sobre el mismo artifact (slug y versión con `get_artifact`). Guardá el link en `casos/<slug>/resumen-url.txt`.

## 5. Abrí la ficha de venta
```
python3 scripts/venta.py abrir casos/<slug>
```
Lee las fechas de los tiempos que escribiste en `contacto.tiempos[].cuando` y deja `casos/<slug>/venta.json`: con eso el caso entra en la Hoja de hoy el día que le toca. Escribí las fechas siempre con día y número («Lun 14 a mié 16 de diciembre») y cada paso del tiempo 1 empezando por su día («Lun 14: seguí…»). Si el script avisa que no entendió una fecha: `python3 scripts/venta.py abrir casos/<slug> --t1 AAAA-MM-DD`.

## 6. Sumá el caso al tablero
```
python3 scripts/tablero.py
```
Rehace `fabrica/tablero.html`: la página con todos los casos en el formato fijo de Rama (nombre, dónde es, rubro, problemática, solución) y el calendario de toques. El caso nuevo entra solo: la problemática sale de `radiologo.fugas`, la solución de `demo_web.como_tapa_las_fugas` y las fechas de `venta.json`. Por eso las fugas van con título corto y dato medido, y cada línea de `como_tapa_las_fugas` responde a una fuga. Mirá en la salida que el rubro deducido esté bien (Hotel, Tours, Surf, Buceo, Inmobiliaria, Restaurante, Wellness); si no, agregá `"rubro"` a `resumen.json` y corré de nuevo. Republicá sobre el mismo artifact: el link está en `fabrica/tablero-url.txt` (versión con `get_artifact`, después `publish_files` con `index.html` = `fabrica/tablero.html`).

## 7. Al terminar
Commit de `resumen.json`, `resumen.html`, `resumen-url.txt`, `venta.json` y `fabrica/tablero.html`. Primera línea del mensaje: `Caso <slug> listo para Rama: casos/<slug>`, y debajo el link de la página.
