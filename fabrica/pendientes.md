# Fábrica · dónde quedó y qué sigue

Al 7-dic-2026, 20:45 de Panamá. Lo mantiene el coordinador: al cerrar una sesión, pasá a «Hecho» lo que se hizo y sumá lo nuevo. Rama pidió seguir todo lo del motor y la fábrica en este proyecto; el chat de Agencia IA queda para otra cosa.

## Hecho

- **Catálogo confirmado por Rama el 7-dic-2026** («los precios me parece bien»): sistema USD 790 + 190 por mes y la escalera de complementos del 25-ago. No pidió un precio distinto para hoteles.
- **Dron con precio:** USD 250, producción completa (videos en alta calidad, fotos, subidos a la web y versiones para Instagram y redes). Sus palabras: «alrededor de 250 dólares la producción completa».
- 3 propuestas sin franja de borrador en `fabrica/sitio/`: black-bamboo, crossing-with-sugar y playa-506. La de coral-bay-bungalows se sacó el 8-dic (vendía la web con reserva directa y Coral Bay ya la tiene; caso en pausa con ángulo dron). Su oferta quedó como `oferta-web-descartada.json`.
- `entregador` reescrito con el método de instalación del asistente de WhatsApp, la ficha de Google e Instagram. `vendedor` pide la captura de Herramientas antes de cobrar.
- `python3 scripts/probar_fabrica.py` pasa las 40 pruebas.

## Sigue, en este orden

1. **Publicar las propuestas.** Aprobado por Rama el 7-dic. Primero `python3 scripts/publicar_propuestas.py --simular`, después sin `--simular` (necesita `VERCEL_TOKEN`). Nunca corrió contra el Vercel real: si falla, comparalo con `publicar.py`. Abrí una propuesta publicada con `captura.py` en móvil y comprobá que lleva `noindex`. Después `python3 scripts/hoy.py` y republicá la Hoja (`fabrica/hoja-url.txt`).
2. **Crear la tarea programada «Fábrica: hoja de hoy».** Aprobada por Rama el 7-dic: todos los días a las 7:43 de Panamá, sin correo, siguiendo `fabrica/corrida-diaria.md`. Cuando exista, anotalo acá.
3. **Las 13 propuestas que faltan** (tours-bocas-del-toro salió: en pausa, ángulo dron) (skill `ofertador`, 4 por corrida, primero las de Tiempo 1 más cercano): divers-paradise-bocas, hotel-tierra-verde, bocas-real-estate-group, ayanuka, bocas-water-excursions, bocas-surf-academy, bocas-surf-sessions, the-experience-surf-camp, villas-inara, olinca, 3-bamboo, wildlife-lodge-cahuita y umami-hotel.
4. **Toques de Instagram: siguen frenados.** `toques/freno.json` no se toca hasta que Rama diga que Instagram ya lo deja seguir cuentas. Cuando avise, se borra el freno y se retoma con los topes bajos de `toques/rutina.md`.

## Esperando a Rama

- Si el dron de USD 250 vale igual fuera de Bocas (8 casos están en Costa Rica) o ahí se suma el traslado.
- Qué correo de Google usa, para que los clientes lo sumen como administrador de su ficha.
- Confirmar que @bocas_water_excursions y @bocassurfsessions son de esas marcas (`toques/pausados.json`).
- Ver una propuesta publicada en su celu.
- De antes: cobro a clientes de afuera (¿Yappy Comercial, PayPal?), qué se lleva el cliente si cancela, ITBMS (contador).

## Riesgos a la vista

- **El asistente depende de Meta.** Es el agente de IA que Meta trae dentro de WhatsApp Business y lo habilita por país y por cuenta. Se comprueba con una captura antes de cobrar (skill `vendedor`). Si a un cliente no le aparece, hoy no hay plan B.
- **El inglés del asistente está sin probar.** Meta dice que el idioma lo define el número del negocio. Se prueba en la primera instalación.
- **El volumen.** Un cliente con este catálogo deja USD 2.880 el primer año (790 + 11 × 190). Las ventas salen del ritmo de toques, y los toques están frenados.
