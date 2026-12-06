# Revisión del director de arte · Divers Paradise (versión revista, reabierta por Rama el 6 dic)

## Ronda 1 · NO APROBADA

Medido: scroll horizontal móvil 0 · errores de consola 0 · invisibles tras scroll 0 · fotos repetidas 0 · recorrido de 14 cuadros en móvil y 9 en escritorio. La única imagen estirada es la foto del hero (Rama pidió dejarlo como está).

Cambios:
1. En el móvil, las dos galerías apilan 3 fotos de 70svh cada una: son 6 pantallas seguidas de fotos sueltas y se pierde el ritmo. Pasalas a carrusel con `scroll-snap` (cada foto al 86 % del ancho, se asoma la siguiente).
2. En escritorio, "Twin Balcony Caribbean Sea / View" deja "View" huérfana en la lista de habitaciones. Agregá `text-wrap: balance` a los nombres de la lista.
3. Los separadores de video tienen que arrancar solos al entrar en pantalla y frenar al salir (ya lo hacen con IntersectionObserver); confirmá que con `prefers-reduced-motion` quede solo el poster.

## Ronda 2 · APROBADA

Lo mejor: ahora se recorre como una revista: cada sección abre con una imagen grande, y tus tomas de dron (arrecife, atardecer sobre los muelles, Bocas Town desde arriba) separan buceo, Pier 19 y ubicación a pantalla completa. Las fotos del hotel ya no se estiran: van en bloques mitad y mitad al borde o en galerías.

Comprobado: los 3 cambios de la ronda 1 aplicados (carrusel con scroll-snap en móvil, nombres de habitación balanceados, videos que arrancan y frenan con la vista y quedan en poster con reduced-motion) · scroll horizontal 0 · errores de consola 0 · invisibles 0 · fotos repetidas 0 · títulos de 8 palabras como máximo · franja "Propuesta para … · Rama Lab" · barra fija en móvil · EN/ES · ningún dato nuevo sin fuente.
