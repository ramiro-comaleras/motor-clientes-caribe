# Revisión del director de arte · Aqua Lounge

## Ronda 1 (30 dic 2026, noche de Panamá) · cambios pedidos y aplicados
1. Las galerías tenían 4 fotos de 285 px en escritorio: parecían miniaturas. Pasan a 3 fotos grandes y el contenedor de galería se ensancha a 1360 px.
2. En 2560 px todo quedaba chico dentro de 1180 px: contenedor de 1560 px y texto de 20 px desde 1900 px de ancho.
3. La frontera entre "Dormir" y la foto de la barra era un corte en seco: la foto ahora se funde con el fondo arena.
4. La cita en inglés se cortaba a la derecha en 393 px: letra más chica en el celu y sin espacio duro.
5. La etiqueta dorada del hero se perdía sobre las palmeras: tono más claro y sombra.
También: "La semana" y "Fiestas" comparten fondo, para que la foto de la pista no arranque contra otro color.

## Ronda 2 · APROBADA
- Lo mejor: la primera pantalla dice qué es Aqua y deja reservar en un toque, y la agenda de la semana con el día de hoy marcado resuelve lo que hoy está repartido entre historias y destacadas.
- La torre, la piscina y la gente al sol ocupan el lugar que no tienen en su Instagram.

### Qué comprobé
- `chequeo.py`: `"ok": true`, sin errores ni avisos, en local y en la versión publicada.
- Visto en celu (393 px) y en PC (1440 y 2560 px), en español y en inglés. Sin desborde en ninguna combinación. `admin.html` visto en celu y PC, con la barra de datos de muestra.
- Sin fotos repetidas (solo el logo, en encabezado y pie).
- Errores anteriores: revisados. Queda uno conocido y anotado: **las camas van sin fotos**, porque Aqua no tiene fotos de habitaciones en su web y no pude abrir su Cloudbeds ni su ficha de Hostelworld desde la nube. Cada cama tiene "desde US$X" con fuente y fecha y "Ver precio". Hay que pedirle las fotos a Aqua.
- Contra la web original: la demo tiene todo lo que hoy abre de su web (restaurante, carta, galería, contacto) más camas, agenda, entradas y mapa.
- Hero: es foto con zoom lento, no video. No encontré un video público de la marca que se pueda usar; si Rama filma Aqua con el dron, va ahí.
- Verdad: cada dato tiene fuente y fecha en `diseno.md`. Los precios, los puntajes y la agenda son del 23 dic (auditoría de Rama) y la demo lo dice.
