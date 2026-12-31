# Cobro online para hoteles y hostels de Bocas (31 dic 2026)

Rama pidió el 30 dic resolver la pasarela de cobro en la web de hoteles y hostels. Primera prueba: la demo de Hotel Tierra Verde (`casos/hotel-tierra-verde/`), con un cobro simulado de seña. En el catálogo ya existe el complemento `reservas` («Reservas con seña en línea»); acá no se tocó ningún precio.

## Cómo funciona para el huésped
Elige fechas y alojamiento, ve el total, paga una seña en línea y el resto al llegar. La plata entra directo a la cuenta del hotel en la pasarela; Rama Lab no la toca (regla 10).

## Pasarelas en Panamá, lo que se pudo leer el 31 dic 2026

| | Tilopay | PagueloFacil | Yappy Comercial directo |
|---|---|---|---|
| Qué cobra | Visa, Mastercard, Amex, Yappy y Clave | Tarjetas, Clave y Yappy | Solo a quien tiene Yappy (cuenta en Panamá) |
| Comisión | Su página de tarifas muestra 4,25 % + US$0,35 por tarjeta, sin mensualidad, pero no separa por país y avisa que cambia según el país: **la de Panamá hay que pedirla por escrito** | **No se pudo verificar** en su web (la página de planes no abrió). Referencia: su app de Shopify dice 3,5 % + US$0,50; retiro a la cuenta US$1 | 1 % + ITBMS, mínimo US$0,02, sin mensualidad (dato de una comparativa, no de Banco General) |
| Tarjetas extranjeras | **No se pudo verificar.** Ninguna fuente oficial lo dice | **No se pudo verificar** | No aplica |
| Para hoteles | Link de pago, página de pago alojada y conector con Cloudbeds y otros sistemas de hotel | Link de pago | Botón de pago |
| Alta | Digital, validación en hasta 48 h según su web | No se pudo verificar | Con cuenta comercial de Banco General, inmediata |

Stripe: las fuentes se contradicen; la más reciente dice que Panamá no está en su lista para abrir cuenta. No contar con Stripe.

Recomendación: **Tilopay** como primera opción (tarjeta y Yappy en una sola cuenta, y tiene página de pago alojada, así la web nunca toca datos de tarjeta), con PagueloFacil de alternativa.

## Antes de vendérselo a un hotel
1. Preguntarle a Tilopay por escrito: comisión en Panamá, si acepta tarjetas emitidas en el exterior (sin eso no sirve para turistas), qué documentos pide y en cuánto liquida. La cuenta la abre el hotel a su nombre.
2. Saber dónde lleva el hotel su calendario. Si vende por Booking o Airbnb y la web no está conectada, se puede vender dos veces la misma noche. Opciones: sincronizar calendarios por iCal, usar el sistema del hotel si ya tiene uno (Tilopay conecta con Cloudbeds), o que la reserva web quede «por confirmar» unas horas.
3. Pedirle al hotel tarifas por alojamiento y temporada, porcentaje de seña y política de cancelación.

## Fuentes
- https://tilopay.com/tarifas
- https://tilopay.com/llms.txt
- https://gonlinenow.com/blog/pasarela-de-pago-en-panama/
- https://apps.shopify.com/paguelofacil
- https://soporte.paguelofacil.com/portal/en/kb/articles/frequently-asked-questions-yappy
- https://payrequest.io/guides/accept-international-payments-panama-without-stripe
