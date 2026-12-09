# Diseño · Bocas Surf Academy (7 dic 2026)

**Dirección visual:** el logo de BSA (círculo blanco sobre negro con una línea azul de ola) sobre el verde turquesa de sus propias fotos de olas; tinta azul-petróleo, crema y un azul de botón sacado de la línea del logo.

**Tipografía:** Archivo (ancha, 112 % en títulos, peso 600) para títulos y texto. Es la opción de la tabla para surf; las letras del logo son de palo seco, anchas y en mayúsculas, así que una serif no salía de la marca. Se lee firme en 393 px (lo que pide calidad-minima-demo). Una sola familia.

**Idioma:** tú (Panamá), bilingüe ES/EN con selector; arranca en inglés si el navegador no está en español (su web e IG están en inglés; las primeras reseñas de Google, en español).

## Secciones y composición
1. Hero · A · video armado: 4 s de su foto de una ola en Bocas (de su web, 6000 px → 2400) con zoom lento, fundido a la toma de Rama `red-frog-costa-palmeras-seguimiento` (costa con olas rompiendo). No hay video propio de la marca en la web; los 3 videos de su IG son de alumnas (no se usan).
2. Coaching · C · foto de un aéreo (su web) + precios de 1 sesión (privada, semi, grupo).
3. Surf guiding · D · galería de 3 fotos de olas (su web) + precios de medio día.
4. Separador · B · toma de Rama `playa-palmeras-botes-revelado` (botes: el guiding y las clases salen en bote).
5. Surf camps · C invertida · foto de movilidad/yoga (su web) + precios de 4, 6 y 8 noches.
6. Fundador · E · respiro: Joshua Caraballo, 14+ años, y una cita de Google.
7. Reserva · C · foto del grupo en tablas (su web) + formulario (servicio, fecha, personas) que muestra el precio publicado y arma el WhatsApp.
8. Datos · F · 5,0 / 146 / 14+ y 2 reseñas textuales de Google.
9. Cierre · A · toma de Rama `red-frog-orilla-cenital`.

## Fugas tapadas
1. Reserva por mail + depósito a ciegas → formulario de reserva directa con precio publicado y WhatsApp precargado ("¿me pasan el link del depósito?"); botón Reservar arriba y barra fija WhatsApp · Reservar en el móvil. El paso siguiente que se le ofrece es cobrar el depósito en la misma página (no se armó en la demo para no tocar su link de pago real).
2. WhatsApp que no está y mail del pie roto (info@mysite.com) → WhatsApp en cada bloque y mail correcto (bocasurfacademy@gmail.com) en el pie.
3. Sin medición → comentario en el `<head>` y evento `Contact` / `reserva_whatsapp` con el servicio, listo para cuando pongan píxel y GA4.

## De dónde sale cada dato
- Precios, qué incluye cada servicio, "Joshua Caraballo", "más de 14 años", "Bocas Pirates Dive Center": web bocassurfacademy.com (7 dic 2026).
- 5,0 · 146 opiniones · temas (olas, teoría, bote, paciente): Google Maps, vista pública, 7 dic 2026.
- Citas textuales: Dario Muriel y Jaime Cristóbal Ramírez Ordóñez (Google). En inglés, la cita de Dario va traducida y lo dice.
- WhatsApp +507 6922-3607: teléfono de la web y Google; su posteo del 4 dic pide escribir "via WhatsApp", pero **no se pudo verificar que ese número sea el WhatsApp** (confirmarlo).
- Fotos: todas de su web (originales de Wix). Videos: biblioteca-web/ de Rama. **Falta video propio de la marca (clases y tubos): pedírselo, o filmarlo Rama con dron.**

## Números
Scroll horizontal 0 (393 y 1440) · errores de consola 0 · invisibles 0 · fotos estiradas 0 en 393/1440/2560 · títulos: hero 56 px, secciones 44 px.

## Cambios 8 dic 2026 (revisión de Rama desde el celu)
- **Logo original protagonista:** el sello circular "Bocas Surf Academy · BSA · Elevated surf experience" (PNG de 1254 px de su web, pasado a blanco sobre transparente) va grande en el hero, con un disco oscuro suave detrás para que se lea sobre la espuma, y en el encabezado.
- **Más contenido de su web:** qué incluye el coaching (bote privado, tabla, teoría de 45 min, 1,5 a 2 h de agua, video, cooler con fruta y música), tabla de precios por sesiones (1, 3, 5 y 7; privado, semi y grupo), coaching exclusivo, surf guiding con 3 h y 6 h para privado, dúo y 3 a 6, qué incluye el camp y la historia de la familia (padre shaper, padre y hermano campeones nacionales). Todo de bocassurfacademy.com (/coaching, /guidings, /surf-camps, inicio), leído el 8 dic.
- **Sección nueva "Progreso con propósito":** el método en 5 pasos de su posteo de IG del 4 dic 2026 ("The Method").
- **Cierre legible:** atardecer en lugar de la orilla clara, velo dentro del estándar.
- Revisión (ronda 1 de 2): 393, 1440 y 2560 px; scroll horizontal 0, errores 0, invisibles 0, fotos estiradas 0.

## Cambios 9 dic 2026 (pedido de Rama: demo increíble, animada, revisada en celu y PC)
- **Movimiento:** `scripts/animar.py` (entrada del hero, revelado escalonado, texto que flota, barra de avance, cifras que cuentan) más un bloque propio chico: cinta de palabras que corre debajo del hero, cortina en las fotos de mitad y paralaje suave (solo si la foto tiene resolución de sobra). Todo se apaga con `prefers-reduced-motion`.
- **Mapa de Google** embebido con la dirección en texto oscuro, antes de las reseñas.
- **Panel del dueño** (`admin.html`, `scripts/admin.py`): datos de muestra marcados como muestra; los ítems son los que la demo muestra de verdad.
- **Revisión:** `scripts/chequeo.py` en celu (390) y PC (1440), en español e inglés, y recorrido propio en 393, 1440 y 2560 px: desborde 0, errores de consola 0, nada invisible, ninguna foto más grande que su tamaño real. El chequeo marca "fotos repetidas: logo-blanco.png" (encabezado y hero): es a propósito.
- **Diagnóstico vuelto a mirar el 9 dic** en perfil de celu: su web sigue sin enlace de WhatsApp y con `mailto:info@mysite.com` en el pie (además de un correo mal escrito, bocasurfacademy@gamail.com).

