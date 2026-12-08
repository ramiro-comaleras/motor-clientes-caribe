# Revisión de arte · plantilla de la propuesta con números (7-dic-2026)

Revisada con la skill `director-de-arte` sobre tres casos reales: `coral-bay-bungalows` (inglés), `black-bamboo` (español) y `crossing-with-sugar` (español, marca sin web). Página completa en 390 px y 1440 px.

## Ronda 1 · cambios pedidos
1. **Faltaba un momento visual.** Era casi todo texto después de la portada. Se sumó la primera pantalla de la demo en escritorio, a lo ancho, antes de «Lo que cambia con la propuesta» (en el celu va de borde a borde y abre la demo al tocarla).
2. **La captura «Tu web hoy» estaba apagada con un filtro.** Ahora se muestra tal cual es: no se le baja el color a la web del cliente para que la propuesta luzca más.
3. **Aire e interlineado.** Bandas a `clamp(72px, 12vw, 128px)`; títulos con tope de 64 px (estándar de Rama) e interlineado 1,04; párrafos con `text-wrap: pretty`.
4. **Una sola grilla.** En escritorio el encabezado, la portada y las bandas no compartían margen. Ahora todo cuelga de 1120 px: título a la izquierda, contenido a la derecha.
5. **Texto.** Apóstrofos tipográficos en inglés; español neutro de tú («empezar», «cancelar», «poner en marcha»); cuando la marca no tiene web no se dice «entré a tu web».

## Ronda 2 · APROBADA
Lo mejor: se entiende en la primera pantalla del celu qué es y para quién, y el precio aparece una sola vez, grande, con sus condiciones al lado.

Comprobado en las tres páginas:
- scroll horizontal 0 px en 390 y 1440; 0 errores de consola; nada queda invisible después del scroll; 0 imágenes pixeladas;
- botón principal visible sin scroll en el celu; barra fija con el precio y «Empezar» desde que aparece la inversión;
- WhatsApp con texto precargado que dice de qué propuesta viene;
- contraste AA (texto secundario sobre el fondo 7,5:1; botón principal 9,4:1); foco visible con teclado; sin movimiento salvo la barra;
- verdad: cada cifra y cada hallazgo sale del caso (solo fugas `[comprobada]`) o del catálogo; ningún resultado prometido.

Notas:
- Usa tres familias (Instrument Serif, Geist y Geist Mono) porque así lo define el manual de marca de Rama Lab.
- No tiene revelados al entrar: es un documento para leer en dos minutos, no la web de un hotel.
- Desde el entorno donde se revisó no se llega a Google Fonts: las capturas se hicieron con las mismas fuentes instaladas en local. **Falta verla en el celu de Rama.**
