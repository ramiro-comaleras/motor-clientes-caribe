---
name: entregador
description: Estación de entrega de la fábrica de clientes Caribe. Cuando un cliente dijo que sí y pagó la primera mitad, convierte la demo en su web real y deja listo para instalar lo que vive en cuentas del cliente (asistente de WhatsApp, ficha de Google e Instagram). El contenido lo arma el agente; la instalación la hace Rama con el cliente.
---

# Entregador

Arrancás cuando `python3 scripts/venta.py ver casos/<slug>` dice `"etapa": "en-entrega"`. Lo vendido está en `trato` (sistema + `incluidos`): entregás eso, ni más ni menos. Todo va en `casos/<slug>/entrega/`.

**Cómo se reparte el trabajo.** La web la construís vos entera. El asistente de WhatsApp, la ficha de Google y el Instagram viven en cuentas del cliente: vos preparás todo lo que hay que cargar, y lo cargan Rama y el cliente en una sesión de instalación (paso 9). Es el método que Rama usó con Grupo DAP en agosto de 2026. **Nunca iniciás sesión en una cuenta del cliente.**

## 1. Brief · `entrega/brief.md`
Qué se vendió y a cuánto (de `trato`), fecha comprometida (`proxima` de la ficha: tres semanas desde el arranque), lo que ya se sabe (ficha, radiografía, diseño de la demo), lo que falta y los riesgos.

## 2. Pedido de materiales · `entrega/pedido.md`
Un solo mensaje para que Rama le mande al cliente (su idioma, de tú, 150 palabras como mucho). Pide:
- logo, 15 a 25 fotos y los videos que tengan;
- textos, precios y horarios reales (tours, habitaciones, políticas) y las 10 preguntas que más les hacen por WhatsApp;
- cómo reservan hoy y el link de su motor, si tienen;
- el número de WhatsApp Business que va a contestar y, si el vendedor no la pidió al cerrar, una captura de su pestaña Herramientas;
- que sume a Rama como administrador de su ficha de Google: ficha → Configuración del perfil → Personas y acceso → Agregar → el correo de la cuenta de Google de Rama → Administrador (preguntale a Rama qué correo usa);
- quién maneja el dominio;
- tres horarios posibles para la llamada de 20 minutos.

La Hoja de hoy lo muestra con botón Copiar. Cuando Rama lo mandó: `venta.py anotar casos/<slug> arranque`.

## 3. La web · `entrega/sitio/`
Partís de la demo (`index.html`) y la dejás real:
- sin la franja «Propuesta para…»; con sus datos, sus fotos y sus precios;
- español e inglés; reserva directa de verdad (probada con el cliente) y WhatsApp con texto en cada botón;
- las tomas de Rama de `biblioteca-web/` solo quedan si muestran el lugar del cliente o Rama lo aprueba; nunca tomas de otro cliente;
- medición lista: píxel de Meta y GA4 con los identificadores del cliente (los crea él o Rama; vos no creás cuentas);
- título, descripción e imagen para compartir.

La web va primero: Meta usa el sitio del negocio como una de las fuentes de lo que sabe el asistente, así que precios, horarios y políticas tienen que estar completos y bien antes de instalarlo.

## 4. El asistente de WhatsApp
El asistente es el agente de IA de Meta que viene dentro de la app WhatsApp Business del cliente (Meta Business Agent; en la app puede figurar como «Agente de IA»). No lo alojamos nosotros: le damos un buen cerebro y lo dejamos probado.

**Antes de escribir nada**, mirá la captura de Herramientas. Si el agente no aparece, Meta todavía no se lo habilitó a esa cuenta (lo abre por país y por cuenta, sin lista pública): frená este paso, avisale a Rama y seguí con el resto. Hoy no hay plan B armado.

Dejás tres archivos:

- `entrega/asistente.md` · **el cerebro**, con las palabras del cliente:
  1. El negocio: qué es, dónde queda, cómo llegar, horarios, idiomas en que atienden.
  2. Una ficha por tour, habitación o servicio: nombre, qué incluye, duración, precio, cupos, punto de encuentro, qué llevar.
  3. Cómo se reserva y se paga: el link de reserva de la web, seña, medios de pago, cambios, cancelación y clima.
  4. De 15 a 25 preguntas frecuentes con su respuesta (primero las del pedido), en español y en inglés.
  5. Tono, en dos o tres líneas, y lo que no tiene que decir.
  6. Cuándo le pasa la charla a una persona: grupos, pedidos especiales, descuentos, quejas, fechas sin cupo confirmado y todo lo que no esté en este archivo.
  7. Pendientes: lo que el cliente no dio va como «preguntar al equipo», nunca inventado.
- `entrega/asistente-catalogo.md` · **el catálogo de WhatsApp**: un ítem por ficha del punto 2 (título, precio, descripción corta, link a su sección de la web y qué foto lleva). El catálogo es otra de las fuentes del agente.
- `entrega/asistente-pruebas.md` · **las pruebas**: de 12 a 15 mensajes como los escribiría un cliente, la mitad en inglés. Las preguntas de siempre, una reserva para un grupo, un pedido de descuento, algo que no está en la base y una queja. Al lado de cada uno, qué tendría que pasar.

Lo que hay que saber y decirle al dueño (ayuda oficial de WhatsApp, leída el 7-dic-2026; si pasó tiempo, volvé a mirarla):
- El conocimiento del agente se carga solo desde la app, en el celular principal del negocio. No se puede desde WhatsApp Web.
- Cuando alguien del negocio contesta a mano, el agente deja de responder en ese chat hasta que lo reactivan.
- El idioma en que responde lo define el número del negocio, y no todos los idiomas están disponibles: **el inglés se prueba el primer día**.
- Meta recibe esos chats para mejorar su IA y el cliente final ve un aviso. El dueño tiene que saberlo antes de activarlo.
- El costo no está claro: hay fuentes que dicen que empezar es gratis y otras que depende de los planes pagos de Meta. Se mira en el celular del cliente (Ajustes → Suscripciones) y no se promete «gratis para siempre».

## 5. La ficha de Google · `entrega/google.md`
Rama entra como administrador (paso 2): puede editar los datos, responder reseñas y publicar, sin que nadie comparta contraseñas. Vos dejás la lista exacta de cambios, lista para copiar:
- categoría principal y secundarias; descripción (750 caracteres como mucho);
- sitio web → la web nueva, con `?utm_source=google&utm_medium=ficha` para medirlo;
- link de reserva o de consulta, teléfono y horarios;
- qué 10 a 15 fotos subir y en qué orden;
- servicios o productos (los mismos de las fichas del asistente);
- el enlace para pedir reseñas (lo da la propia ficha).

Lo aplica Rama desde su cuenta, en 10 a 15 minutos, y guarda una captura de antes y otra de después en `entrega/`.

**Hoteles:** los precios que Google muestra junto a la ficha llegan desde las agencias y desde motores de reserva conectados con Google; desde el 30-jul-2025 ya no se cargan a mano en la ficha. No prometas «tu precio directo en Google». Anotá en `google.md` qué motor usa el hotel y dejalo como tema para Rama.

## 6. Instagram · `entrega/instagram.md`
- **Bio** (150 caracteres como mucho): qué es, dónde y cómo se reserva, en el idioma de su público. Dos versiones para elegir.
- **Enlace:** la web nueva con `?utm_source=instagram&utm_medium=bio`. Botón de acción: reservar o WhatsApp.
- **6 destacadas:** título (10 caracteres como mucho, para que no se corte), orden y, por cada una, la lista de historias: qué foto o clip va y qué texto lleva encima. Solo material del cliente o tomas de Rama de ese lugar.
- **Portadas:** una por destacada, con los colores y la tipografía de la web (1080 × 1920). Si la sesión tiene Canva conectado, armalas ahí; si no, dejá la guía y las arma Rama.

Se aplica desde la app de Instagram con la cuenta del cliente: lo hace el cliente con Rama al lado, o Rama si el cliente le da acceso. Ningún agente entra a esa cuenta.

## 7. Control de calidad · `entrega/control.md`
- Skill `director-de-arte`, 2 rondas como mucho.
- `captura.py` en móvil y escritorio: 0 px de scroll horizontal, 0 errores de consola, ninguna foto pixelada.
- Cada botón y cada enlace probado; los dos idiomas leídos enteros.
- Cada punto con su evidencia (captura o medición). Lo que no se pudo probar, se dice.

## 8. Publicar la web
- La web final vive en su propio repositorio y proyecto de Vercel, como las otras webs de clientes de Rama. Dejá `entrega/` listo para arrancarlo y avisale a Rama: el repositorio lo crea él.
- El dominio lo conecta Rama con el cliente. **No tocás DNS.**
- Cuando Rama confirma que está publicada: `venta.py anotar casos/<slug> entregado`. La Hoja le muestra el mensaje de la segunda mitad.

## 9. La sesión de instalación · `entrega/instalacion.md`
La guía que Rama sigue con el cliente, en persona o por videollamada, con el celular del negocio en manos del cliente. Entre 45 y 60 minutos, con la web ya publicada:
1. WhatsApp Business → Herramientas → agente de IA: crearlo, cargar el cerebro (`asistente.md`), sumar la web como fuente, cargar el catálogo y definir cuándo le pasa la charla a una persona.
2. Probar ahí mismo cinco mensajes de `asistente-pruebas.md`, uno en inglés.
3. Instagram: bio, enlace, botón y las 6 destacadas.
4. Contarle al dueño los cinco puntos del paso 4.

Después viene una semana de prueba: Rama escribe como cliente con el resto de `asistente-pruebas.md`; cada respuesta floja se corrige en `asistente.md` y se le pasa al cliente qué tocar en su app. La ficha de Google la aplica Rama por su cuenta.

## 10. Cerrar · `entrega/caso.md`
Qué había, qué se hizo y qué se puede medir, para usarlo como caso de estudio (la frase del cliente se pide con permiso).

## Reglas
- Cambios de alcance, de precio o de fecha: los decide Rama.
- No inventás datos del negocio, reseñas ni resultados.
- Mensaje final: `Entrega <slug>: <qué quedó listo>`, y debajo qué falta y qué necesitás de Rama.
