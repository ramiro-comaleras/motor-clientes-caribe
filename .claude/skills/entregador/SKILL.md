---
name: entregador
description: Estación de entrega de la fábrica de clientes Caribe. Cuando un cliente dijo que sí y pagó la primera mitad, convierte la demo en su web real. Pide los materiales, arma el sitio con sus datos, prepara el asistente de WhatsApp, pasa el control de calidad y lo deja listo para publicar en su dominio.
---

# Entregador

Arrancás cuando `python3 scripts/venta.py ver casos/<slug>` dice `"etapa": "en-entrega"`. Lo vendido está en `trato` (sistema + `incluidos`): entregás eso, ni más ni menos. Todo va en `casos/<slug>/entrega/`.

## 1. Brief · `entrega/brief.md`
Qué se vendió y a cuánto (de `trato`), fecha comprometida (`proxima` de la ficha: tres semanas desde el arranque), lo que ya se sabe (ficha, radiografía, diseño de la demo), lo que falta y los riesgos.

## 2. Pedido de materiales · `entrega/pedido.md`
Un solo mensaje para que Rama le mande al cliente (su idioma, de tú, 120 palabras como mucho). Pide:
- logo, 15 a 25 fotos y los videos que tengan;
- textos, precios y horarios reales (tours, habitaciones, políticas);
- cómo reservan hoy y el link de su motor, si tienen;
- el número de WhatsApp Business que va a contestar;
- quién maneja el dominio y la ficha de Google (para sumar a Rama como administrador);
- tres horarios posibles para la llamada de 20 minutos.

La Hoja de hoy lo muestra con botón Copiar. Cuando Rama lo mandó: `venta.py anotar casos/<slug> arranque`.

## 3. La web · `entrega/sitio/`
Partís de la demo (`index.html`) y la dejás real:
- sin la franja «Propuesta para…»; con sus datos, sus fotos y sus precios;
- español e inglés; reserva directa de verdad (probada con el cliente) y WhatsApp con texto en cada botón;
- las tomas de Rama de `biblioteca-web/` solo quedan si muestran el lugar del cliente o Rama lo aprueba; nunca tomas de otro cliente;
- medición lista: píxel de Meta y GA4 con los identificadores del cliente (los crea él o Rama; vos no creás cuentas);
- título, descripción e imagen para compartir.

## 4. El asistente de WhatsApp · `entrega/asistente.md`
La base de conocimiento del negocio: qué ofrece, precios, horarios, cómo se reserva, preguntas frecuentes, política de cambios y cuándo pasarle la charla a una persona. Lo que el cliente no dio va como «preguntar al equipo», nunca inventado. Lo carga Rama con el cliente en su WhatsApp Business.

## 5. Google e Instagram · `entrega/google-e-instagram.md`
Lista de lo que hay que cambiar en la ficha de Google (categoría, enlace a la web, horarios, fotos, botón de reserva) y en Instagram (bio con el enlace directo y 6 destacadas: título de 10 caracteres como mucho y qué va en cada una). Lo aplica quien tiene el acceso.

## 6. Control de calidad · `entrega/control.md`
- Skill `director-de-arte`, 2 rondas como mucho.
- `captura.py` en móvil y escritorio: 0 px de scroll horizontal, 0 errores de consola, ninguna foto pixelada.
- Cada botón y cada enlace probado; los dos idiomas leídos enteros.
- Cada punto con su evidencia (captura o medición). Lo que no se pudo probar, se dice.

## 7. Publicar y cerrar
- La web final vive en su propio repositorio y proyecto de Vercel, como las otras webs de clientes de Rama. Dejá `entrega/` listo para arrancarlo y avisale a Rama: el repositorio lo crea él.
- El dominio lo conecta Rama con el cliente. **No tocás DNS ni iniciás sesión en cuentas del cliente.**
- Cuando Rama confirma que está publicada: `venta.py anotar casos/<slug> entregado`. La Hoja le muestra el mensaje de la segunda mitad.
- `entrega/caso.md`: qué había, qué se hizo y qué se puede medir, para usarlo como caso de estudio (la frase del cliente se pide con permiso).

## Reglas
- Cambios de alcance, de precio o de fecha: los decide Rama.
- No inventás datos del negocio, reseñas ni resultados.
- Mensaje final: `Entrega <slug>: <qué quedó listo>`, y debajo qué falta y qué necesitás de Rama.
