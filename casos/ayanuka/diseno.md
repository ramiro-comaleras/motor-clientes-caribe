# Diseño · AYANUKA (7 dic 2026)

## Dirección
Espacio wellness en Bocas Town: la demo arranca con **su estudio** (gongs, cuencos y colchonetas; foto de su web de 2560 px, entra a pantalla completa sin estirarse) y lo primero debajo es **la agenda de la semana en texto**, con un botón "Book" por sesión. Tomas de Rama como separadores (orilla de Red Frog, Bocas al atardecer, costa de Red Frog). En inglés: su web, sus sesiones y su público (viajeros) son en inglés.

Colores sacados de su material (agenda y precios en dorado): marrón #2e2116, dorado #b8843f (respiro), bronce #8f5f26 en botones, crema y arena.
Tipografía: **Cormorant Garamond** 500/600 en títulos (la serif de sus placas de agenda y precios) y **Lato** en el texto (la que ya usa su web). No usé Lusitana, la serif de su web, para no pasar de 2 familias.

## Composición por sección
1. A · Hero: su estudio, "Yoga, sound & ecstatic dance", botón "Book a session".
2. Agenda "Weekly flow" (23 nov – 1 mar) en texto: 6 días, 11 sesiones con horario y precio, selector de personas, botón Book por sesión.
3. C · Sound healing (su foto con el mandala dorado) + horarios.
4. B · Toma de Rama red-frog-orilla-cenital: "Come back to yourself".
5. C invertida · Yin & Yang (su foto en el estudio, con el cartel AYANUKA).
6. E · Respiro dorado: ecstatic dance con sus palabras ("No choreography. No judgment.").
7. A · Toma de Rama bocas-atardecer-aerea-alta: Full Moon Kirtan & Sound Bath.
8. F · Precios en texto: clases, combos de domingo y pases, con precio de residente.
9. C · Macramé (su foto).
10. A · Cierre con la toma de Rama red-frog-costa-palmeras: dirección y "Book a session".

## Cómo tapa las fugas
1. Reserva a mano → cada botón Book abre WhatsApp con la sesión, la **próxima fecha real** de ese día (hora de Panamá), la hora y la cantidad de personas: "Hi! I'd like to book Yang Yoga on Tuesday 9 December at 15:00 for 2 people." Es la muestra del agente de WhatsApp.
2. Comisión de Expedia → la reserva directa queda a un toque desde la agenda (el pago online va con el agente o el motor).
3. Agenda y precios en imágenes, sin píxel → todo en texto (Google lo lee, se ve bien en el celu); hueco para el píxel de Meta y evento por sesión en medir().

## Fuentes
- Agenda y precios: sus placas "Weekly Flow" (good hour 1.png) y "Pricing" (AYANUKA_Pricing.png) de ayanuka.com, transcritas el 7 dic 2026.
- Textos: ayanuka.com (portada, /schedule-1, /bookings).
- Fotos: originales de su web (img1.wsimg.com, sin recorte): estudio-gongs (2560×1432), sound-healing-mandala (1440×2560), yoga-estudio (1122×1402), macrame (1206×2126).
- **No usé** las fotos de baile, abrazo grupal y tai chi de su portada ni las de /schedule-1: varias son de bancos de imágenes (pexels, getty) y en las demás no se puede verificar que sean de AYANUKA. Por eso ecstatic dance va como respiro sin foto: **falta foto de ecstatic dance y de Lumina: pedírselas a Yalisa** (o filmarlas, que es lo que vende Rama).
- WhatsApp +507 6933-4601 (el de su web y sus placas). Dirección: Calle 5a 46-12, Local 2, Isla Colón (de sus placas).


## Ronda de ajustes de Rama · 8 dic 2026

Pedido de Rama tras revisar desde el celu. Qué cambió:
- Nombre protagonista: el logo real de AYANUKA (las tres lunas + nombre, SVG de su web) en grande en el hero, en crema sobre el marrón de la marca.
- Portada nueva: su sound healing frente al mandala dorado (foto de su web, 1440×2560). En celu va arriba a pantalla completa y el logo abajo; en escritorio, mitad y mitad (foto sin estirar). La foto del estudio con gongs pasó a la sección de sound healing.
- Dirección legible: el cierre sobre las olas ya no lleva la dirección; velo más firme y bajada en negrita. La dirección completa va en texto oscuro en la nueva sección "Cómo llegar".
- Mapa: Google Maps con el pin de AYANUKA (Google lo ubica en Calle 5a 46-12, Local 2, cerca de Av. F) + botón "Abrir en Google Maps".
- Botón EN/ES con todo traducido (tú), también los mensajes de WhatsApp y las fechas.

Revisado por director de arte (393, 1440 y 2560 px, en ES): sin scroll horizontal, sin errores de consola, sin fotos rotas. Única foto estirada: la del hero en 2560 px donde Rama ya la había aprobado (Divers, Tierra Verde). Aprobada en la primera ronda.

## 9 dic 2026 · puesta al día
- **Idioma:** ahora abre en el idioma del teléfono (antes siempre en inglés).
- **Instagram:** revisado con `scripts/fotos_ig.py` (9 piezas de 6 posteos, 29.732 seguidores, último posteo 8 dic 2026). Las fotos son verticales de 640 a 720 px o piezas con texto: no se suman. La temporada nueva (desde el 23 nov), Lumina y el precio del sound healing (US$20 turistas, US$16 residentes) ya estaban en la demo.
- **Movimiento:** `scripts/animar.py`. **Panel del dueño:** `admin.html` con datos de muestra marcados.
