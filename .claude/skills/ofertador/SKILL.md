---
name: ofertador
description: Estación de oferta de la fábrica de clientes Caribe, después de la página resumen. Convierte un caso cerrado (demo lista) en una propuesta con números para el cliente. Elige qué va del catálogo, escribe el texto y arma la página con scripts/propuesta.py. El precio sale solo del catálogo.
---

# Ofertador

La demo muestra cómo podría verse. Vos dejás lista la página que contesta «¿y cuánto cuesta?»: qué encontramos, qué cambia, qué incluye, el precio, los pasos y cómo empezar. Rama la manda cuando el cliente pregunta. **No enviás nada, no tocás la demo y no cambiás el catálogo.**

## 1. Leé
`python3 scripts/catalogo.py ver`, y del caso: `radiografia/radiografia.md`, `resumen.json` (sobre todo `no_decir` y `ofrecer_primero`), `diseno.md`, `contacto.md` y `url.txt`. Sin `url.txt` no hay propuesta.

## 2. Elegí qué va
- **Siempre el sistema completo** (web + asistente de WhatsApp + ficha de Google + Instagram + medición), con un solo número. El asistente nunca se cotiza aparte.
- `incluidos` (suman al número): `reservas` solo si hoy la marca **no** tiene un motor de reservas o un cobro en línea que funcione y lo necesita. Si ya tiene uno (Octorate, Lodgify, Wix Hotels, FareHarbor…), no va.
- `opcionales` (3 como mucho, salen como «para sumar cuando quieras»): lo que el caso dejó «de segundo» o «después». Para los hoteles de Costa Rica va `contenido` (pedido de Rama: web + contenido 2027).
- `video-dron` (USD 250, producción completa; precio de Rama del 7-dic-2026) va en `opcionales`. Fuera de Bocas del Toro, Rama todavía no dijo si se suma el traslado: anotalo en `notas_para_rama` para que lo confirme antes de mandar la propuesta.
- Un complemento **sin precio** en el catálogo solo puede ir en `opcionales`: sale «se cotiza aparte». Anotalo en `notas_para_rama`.
- No inventás productos, precios ni descuentos. Si el caso pide algo que no está en el catálogo, va a `notas_para_rama`.

## 3. Escribí `casos/<slug>/oferta.json`
Copiá la forma de `casos/coral-bay-bungalows/oferta.json` (inglés) o `casos/black-bamboo/oferta.json` (español).
- `idioma`: `es` o `en`, el del plan de contacto. **En español, de tú; nunca voseo.**
- `titular` (4 a 9 palabras): el resultado, con palabras del cliente. Sin «IA» ni «embudo».
- `bajada` (una frase, 40 palabras como mucho): qué se le propone.
- `vimos` (1 a 3): **solo fugas `[comprobada]`**. Cada una con `titulo` (un hecho, no un juicio), `dato` (lo medido) y `fuente` (dónde se vio). Respetá `no_decir`. Nunca «está mal», «rota» o «vieja»: se cuenta el hecho. Sin comisiones estimadas ni plata perdida.
- `propuesta` (2 a 5 líneas): lo que la demo **ya** muestra. Abrí `index.html` y comprobá cada cosa antes de escribirla.
- `portada`: `{"hoy": "<captura móvil de su web>", "propuesta": "<primera pantalla de la demo en el móvil>"}`. Si no tiene web: `"sin_web": true` y solo `propuesta`.
- `medido`: la fecha de la radiografía (AAAA-MM-DD).
- `notas_para_rama`: qué decidiste y qué falta.

## 4. Armá y revisá
```
python3 scripts/propuesta.py casos/<slug>
python3 scripts/captura.py casos/<slug>/propuesta.html casos/<slug>/propuesta-numeros-movil.png movil completa
```
El script frena el voseo, las promesas de resultado y los complementos sin precio; atendé también los `avisos`. Mirá la captura entera como si fueras el dueño: 0 px de scroll horizontal, sin errores, y que cada frase sea cierta.

## 5. Publicar
- Catálogo **sin confirmar**: la página queda con la franja BORRADOR y no se publica.
- Catálogo **confirmado** (lo está desde el 7-dic-2026): `python3 scripts/publicar_propuestas.py` (necesita `VERCEL_TOKEN`). La dirección base queda en `fabrica/sitio-url.txt` y la Hoja de hoy arma el link de cada propuesta.

## 6. Al terminar
Commit de `oferta.json` y `propuesta.html` (y `fabrica/sitio/` si se publicó). Primera línea: `Propuesta <slug> lista: casos/<slug>/propuesta.html`, y debajo el precio, si quedó en borrador o publicada, y las notas para Rama.
