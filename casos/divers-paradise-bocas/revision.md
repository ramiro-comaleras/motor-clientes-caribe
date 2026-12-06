# Revisión del director de arte · Divers Paradise (tercera vuelta, reabierta por Rama el 6 dic)

## Ronda 1 · NO APROBADA

Recorrido mirado en móvil (390), escritorio 1440 y 2560, frontera por frontera.
Medido: scroll horizontal 0 en los tres · errores de consola 0 · invisibles 0 · fotos repetidas 0. Fotos mostradas por encima de su tamaño real: ninguna, salvo la del hero (ver nota).
Lo que pidió Rama, comprobado: las dos fotos mitad y mitad tienen el mismo ancho (`min(56vw, 960px)`) y el mismo alto (`min(70vh, 640px)`), así que no hay escalón; el borde que da al texto se funde con degradado, y arriba y abajo también. Las galerías tienen tope de ancho para que ninguna foto de 1000 px pase su tamaño real. Los videos se funden con el color de la sección vecina, arriba y abajo. Buceo abre con la toma del arrecife.

Cambio:
1. En 2560 px, el texto de "Balcones y aire de mar" queda pegado al borde izquierdo de la pantalla, a 1000 px de su foto. Limitá `.mitad > .texto` a 760 px y pegalo del lado de la foto (`justify-self: end` en el bloque invertido).

Nota sobre el hero: la foto del hotel al anochecer es de 1000 px y a pantalla completa se estira (×1,44 en 1440 y ×2,56 en 2560). Por el estándar de Rama sería rechazo, pero Rama pidió dos veces que el hero quede como está, así que se deja y se le avisa. Alternativa lista: hero con su toma bocas-atardecer-muelles-aerea-alta.

## Ronda 2 · APROBADA

Lo mejor: la página fluye sin cortes. Las fotos del hotel se ven nítidas porque nunca pasan su tamaño real, los bloques mitad y mitad quedan alineados y fundidos, y cada video entra y sale con un degradado al color de la sección vecina. Buceo abre con la toma del arrecife.

Comprobado en 390, 1440 y 2560: el cambio de la ronda 1 está aplicado (en 2560 el texto queda junto a su foto) · scroll horizontal 0 · errores 0 · invisibles 0 · fotos repetidas 0 · ninguna foto estirada salvo el hero (excepción pedida por Rama, avisada) · ningún dato nuevo · franja de propuesta, barra fija y EN/ES en su lugar.
