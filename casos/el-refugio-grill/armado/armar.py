# Arma casos/el-refugio-grill/index.html. Texto bilingüe con t(es,en).
import os
AQUI=os.path.dirname(os.path.abspath(__file__))
# Después de correrlo: python3 scripts/animar.py casos/el-refugio-grill --acento "#f0b04a" && python3 scripts/admin.py casos/el-refugio-grill
def t(es,en,tag='span',cls=''):
    c=f' class="{cls}"' if cls else ''
    return f'<{tag}{c} data-lang="es">{es}</{tag}><{tag}{c} data-lang="en">{en}</{tag}>'
platos=[
 ('pulpo-pimenton',1079,1079,'Pulpo al pimentón','Octopus with paprika','Especialidad de la casa','House specialty','Pulpo al pimentón con ensalada y papas'),
 ('atun',1440,1440,'Atún al ajillo','Garlic tuna','Especialidad de la casa','House specialty','Atún al ajillo con yuca frita y ensalada'),
 ('pulpo-ensalada',1440,1800,'Ensalada de pulpo','Octopus salad','Con tomate, palmito y cebolla morada','With tomato, heart of palm and red onion','Ensalada de pulpo'),
 ('congrio',1440,1564,'Congrio en crema de puerros','Kingclip in leek cream','Del mar, según la pesca','From the sea, when the catch allows','Congrio en crema de puerros'),
 ('camarones',1440,1799,'Ensalada de camarones','Shrimp salad','Fresca, con palmito y tomate','Fresh, with heart of palm and tomato','Ensalada de camarones'),
 ('tagliatelle',1080,1343,'Tagliatelle con langosta','Lobster tagliatelle','En la pizarra de diciembre de 2026','On the board in December 2026','Tagliatelle con langosta'),
 ('carne',1080,1069,'Carne a la parrilla','Beef from the grill','Al punto que la pidas','Cooked the way you like it','Carne a la parrilla en su punto, con el logo de El Refugio Grill'),
 ('guacamole',1080,1080,'Guacamole de la casa','House guacamole','Para empezar, con chips','To start, with chips','Guacamole con chips'),
]
tarjetas=''.join(f'''<article class="plato"><img src="fotos/{f}.jpg" width="{w}" height="{h}" alt="" data-alt-es="{alt}" loading="lazy"><div><h3>{t(es,en)}</h3><p>{t(ses,sen)}</p></div></article>
''' for f,w,h,es,en,ses,sen,alt in platos)
nombran=[('Pulpo','Octopus',51),('Guacamole','Guacamole',31),('Ravioles','Ravioli',20),('Hummus','Hummus',16),('Chimichurri','Chimichurri',13),('Entraña','Skirt steak',10),('Mejillones','Mussels',10),('Curry de camarones','Shrimp curry',7),('Dulce de leche','Dulce de leche',6)]
chips=''.join(f'<li>{t(a,b)}<b>{n}</b></li>' for a,b,n in nombran)
dias=[(1,'Lunes','Monday'),(2,'Martes','Tuesday'),(3,'Miércoles','Wednesday'),(4,'Jueves','Thursday'),(5,'Viernes','Friday'),(6,'Sábado','Saturday'),(0,'Domingo','Sunday')]
horario=''.join(f'<li data-dia="{d}"{" class=\"cerrado\"" if d==3 else ""}>{t(a,b)}{t("Cerrado","Closed") if d==3 else t("12 a 9 p. m.","12 to 9 pm")}</li>' for d,a,b in dias)
horas=''.join(f'<option{" selected" if h=="7:00 pm" else ""}>{h}</option>' for h in ['12:00 md','12:30 pm','1:00 pm','1:30 pm','2:00 pm','3:00 pm','4:00 pm','5:00 pm','6:00 pm','6:30 pm','7:00 pm','7:30 pm','8:00 pm'])
personas=''.join(f'<option{" selected" if n==2 else ""}>{n}</option>' for n in range(1,11))

CSS=open(AQUI+'/estilo.css').read()
JS=open(AQUI+'/guion.js').read()
doc=f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='22' fill='%23405a24'/%3E%3Ctext x='50' y='68' font-size='54' text-anchor='middle' fill='%23f3ead2' font-family='Georgia,serif' font-style='italic'%3ER%3C/text%3E%3C/svg%3E">
<title>El Refugio Grill · Bar &amp; Grill en Playa Grande, Caribe sur de Costa Rica</title>
<meta name="description" content="El Refugio Grill: parrilla, mar y pastas bajo los árboles, frente a la entrada de Playa Grande, entre Punta Uva y Manzanillo. De 12 a 9 p. m., miércoles cerrado. Reserva tu mesa.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#16210f">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400;1,9..144,500&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="wa" viewBox="0 0 32 32"><path fill="currentColor" d="M16 3C8.8 3 3 8.8 3 16c0 2.3.6 4.500 1.700 6.400L3 29l6.800-1.700c1.900 1 4 1.600 6.200 1.600 7.200 0 13-5.800 13-13S23.200 3 16 3zm0 23.600c-2 0-3.900-.5-5.600-1.500l-.4-.2-4 1 1.100-3.900-.3-.4c-1.100-1.700-1.700-3.700-1.700-5.700C5.100 10 10 5.200 16 5.200S26.900 10 26.900 16 22 26.600 16 26.600zm6-7.900c-.3-.2-1.900-1-2.200-1.100-.3-.1-.5-.2-.7.2-.2.300-.8 1.100-1 1.300-.2.200-.4.200-.7.100-.3-.2-1.400-.5-2.600-1.600-1-.9-1.600-1.900-1.800-2.300-.2-.3 0-.5.100-.7.100-.1.300-.4.5-.6.200-.2.200-.3.300-.5.100-.2.100-.4 0-.6-.1-.2-.7-1.800-1-2.400-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.100-.9.400-.3.300-1.200 1.100-1.200 2.800s1.200 3.200 1.400 3.500c.2.200 2.400 3.700 5.800 5.200.8.400 1.500.6 2 .700.800.300 1.600.200 2.200.100.700-.1 1.900-.8 2.200-1.600.3-.8.300-1.400.2-1.600-.1-.1-.3-.2-.600-.4z"/></symbol>
<symbol id="hoja" viewBox="0 0 120 30"><path d="M4 22C24 2 44 2 60 16S98 28 116 8" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><path d="M60 16c-2-8 2-13 9-14 1 7-2 12-9 14zM60 16c-8 1-13-3-14-9 7-1 12 2 14 9z" fill="currentColor"/></symbol>
</defs></svg>

<div class="franja">{t('Propuesta para El Refugio Grill · Rama Lab','Proposal for El Refugio Grill · Rama Lab')}</div>

<header class="cabecera" id="cabecera">
  <a class="sello" href="#inicio" aria-label="El Refugio Grill"><b>El Refugio <i>Grill</i></b></a>
  <div class="lado">
    <div class="idioma" role="group" aria-label="Idioma / Language"><button type="button" data-set="es" aria-pressed="true">ES</button><button type="button" data-set="en" aria-pressed="false">EN</button></div>
    <a class="boton chico" href="#reservar">{t('Reservar','Book')}</a>
    <button class="abre-menu" type="button" aria-expanded="false" aria-controls="menu-pleno">{t('Menú','Menu')}<i aria-hidden="true"></i></button>
  </div>
</header>

<main>
<section class="hero" id="inicio">
  <div class="lado-foto"><img src="fotos/noche-pergola.jpg" width="1440" height="1085" alt="" data-alt-es="El salón abierto de El Refugio Grill de noche, con las guirnaldas de luces encendidas entre los árboles"></div>
  <div class="lado-video"><video autoplay muted loop playsinline preload="metadata" poster="hero-vertical.jpg" data-hero><source src="hero-vertical.mp4" type="video/mp4"></video></div>
  <div class="caja">
    {t('Bar &amp; Grill · Playa Grande','Bar &amp; Grill · Playa Grande',cls='etiqueta')}
    <h1>El Refugio <i>Grill</i></h1>
    <p data-lang="es">Parrilla, mar y pastas bajo los árboles, entre Punta Uva y&nbsp;Manzanillo.</p>
    <p data-lang="en">Grill, seafood and pasta under the trees, between Punta Uva and&nbsp;Manzanillo.</p>
    <a class="boton" href="#reservar">{t('Reservar mesa','Book a table')}</a>
  </div>
  <div class="nota" aria-hidden="true"><b>4,8</b>{t('en Google · 646 reseñas','on Google · 646 reviews')}</div>
</section>

<div class="hoy">
  <span data-lang="es"><b id="hoy-es">Abrimos de 12 a 9 p.&nbsp;m.</b> · miércoles cerrado · frente a la entrada de Playa&nbsp;Grande</span>
  <span data-lang="en"><b id="hoy-en">Open 12 to 9 pm</b> · closed on Wednesdays · across from the Playa Grande&nbsp;entrance</span>
</div>

<section class="mitad" id="lugar">
  <div class="foto"><img src="fotos/sendero.jpg" width="1440" height="1800" alt="" data-alt-es="El sendero de madera que entra al restaurante entre la selva" loading="lazy"></div>
  <div class="texto revela">
    {t('El lugar','The place',cls='etiqueta')}
    {t('Un refugio en la&nbsp;selva','A refuge in the&nbsp;jungle','h2')}
    <p data-lang="es">Un sendero de madera, árboles enormes y un salón abierto con guirnaldas de luces. Dentro del Refugio de Vida Silvestre Gandoca-Manzanillo, a pasos de la&nbsp;playa.</p>
    <p data-lang="en">A wooden path, huge trees and an open-air dining room under string lights. Inside the Gandoca-Manzanillo Wildlife Refuge, steps from the&nbsp;beach.</p>
    <ul class="lista">
      <li>{t('Al aire libre','Open air','b')}{t('Mesas bajo techo y en el jardín','Tables under the roof and in the garden','small')}</li>
      <li>{t('Frente a Playa Grande','Across from Playa Grande','b')}{t('Carretera Puerto Viejo–Manzanillo','Puerto Viejo–Manzanillo road','small')}</li>
      <li>{t('De 12 a 9 p. m.','12 to 9 pm','b')}{t('Todos los días menos el miércoles','Every day except Wednesday','small')}</li>
    </ul>
    <a class="boton linea" href="#llegar">{t('Cómo llegar','Find us')}</a>
  </div>
</section>

<section class="respiro aire">
  <div class="dentro revela">
    <svg class="hoja" aria-hidden="true"><use href="#hoja"/></svg>
    <blockquote data-lang="es">«Playa Grande, un lugar diferente. Todavía más monos que&nbsp;gente.»</blockquote>
    <blockquote data-lang="en">“Playa Grande, a different kind of place. Still more monkeys than&nbsp;people.”</blockquote>
    {t('El cartel de la entrada','The sign at the entrance','cite')}
  </div>
</section>

<section class="pizarra aire" id="pizarra">
  <div class="dentro">
    <div class="cabeza revela">
      {t('La pizarra','The board',cls='etiqueta')}
      {t('Lo que sale de la&nbsp;cocina','What comes out of the&nbsp;kitchen','h2')}
      <p data-lang="es">Una carta corta que cambia con el producto del día. Estos son platos de la&nbsp;casa.</p>
      <p data-lang="en">A short menu that changes with the day’s produce. These are house&nbsp;dishes.</p>
    </div>
  </div>
  <div class="platos">
{tarjetas}  </div>
  <div class="dentro">
    <div class="mas revela">
      <div>
        <h3>{t('Al mediodía','At lunchtime')}</h3>
        <p data-lang="es">Hamburguesas y sándwiches, además de la&nbsp;pizarra.</p>
        <p data-lang="en">Burgers and sandwiches, on top of the&nbsp;board.</p>
      </div>
      <div>
        <h3>{t('Del bar','From the bar')}</h3>
        <p data-lang="es">Vinos, cervezas, cócteles, naturales de fruta fresca y pipa&nbsp;fría.</p>
        <p data-lang="en">Wine, beer, cocktails, fresh fruit drinks and cold&nbsp;coconut.</p>
      </div>
      <div>
        <h3>{t('Precios de hoy','Today’s prices')}</h3>
        <p data-lang="es">Cambian con la pizarra: te los confirmamos por&nbsp;WhatsApp.</p>
        <p data-lang="en">They change with the board: we confirm them on&nbsp;WhatsApp.</p>
        <a class="boton linea chico" href="#" data-wa="pizarra">{t('Preguntar por la pizarra de hoy','Ask for today’s board')}</a>
      </div>
    </div>
  </div>
</section>

<section class="mitad invertida oscura" id="langosta">
  <div class="foto"><video muted loop playsinline preload="none" poster="langosta.jpg" data-auto><source src="langosta.mp4" type="video/mp4"></video></div>
  <div class="texto revela">
    {t('Solo por encargo','By request only',cls='etiqueta')}
    {t('Langosta a la&nbsp;parrilla','Grilled&nbsp;lobster','h2')}
    <p data-lang="es">La preparamos para ti si nos avisas con anticipación. Escríbenos antes de venir y te la&nbsp;guardamos.</p>
    <p data-lang="en">We prepare it for you if you let us know in advance. Message us before you come and we’ll set it&nbsp;aside.</p>
    <a class="boton" href="#" data-wa="langosta">{t('Encargar langosta','Request lobster')}</a>
  </div>
</section>

<section class="toma" id="playa">
  <video muted loop playsinline preload="none" poster="selva-sobre-arrecife-cenital-horizontal.jpg" data-auto><source src="selva-sobre-arrecife-cenital-horizontal.mp4" type="video/mp4"></video>
  <div class="caja">
    {t('Donde la selva toca el&nbsp;mar','Where the jungle meets the&nbsp;sea','h2')}
    <p data-lang="es">Playa primero, mesa&nbsp;después.</p>
    <p data-lang="en">Beach first, table&nbsp;after.</p>
    {t('Toma aérea de Rama Lab en el Caribe: así se vería tu costa','Rama Lab aerial footage in the Caribbean: how your coast could look','small')}
  </div>
  <div class="funde"></div>
</section>

<section class="datos aire">
  <div class="dentro revela">
    <div class="cifras">
      <div><b>4,8</b>{t('en Google','on Google')}</div>
      <div><b>646</b>{t('reseñas','reviews')}</div>
      <div><b>570</b>{t('de 5 estrellas','five-star reviews')}</div>
    </div>
    {t('Lo que más nombran quienes vinieron','What guests mention the most',cls='etiqueta')}
    <ul class="nombran">{chips}</ul>
    <p class="fuente" data-lang="es">Reseñas de Google, 30 de diciembre de 2026. El número es cuántas reseñas lo&nbsp;nombran.</p>
    <p class="fuente" data-lang="en">Google reviews, December 30, 2026. The number is how many reviews mention&nbsp;it.</p>
  </div>
</section>

<section class="mitad" id="noche">
  <div class="foto"><img src="fotos/vino.jpg" width="1440" height="1474" alt="" data-alt-es="Una mesa de noche con copas, una botella de vino y una vela" loading="lazy"></div>
  <div class="texto revela">
    {t('De noche','At night',cls='etiqueta')}
    {t('Cenas bajo las&nbsp;luces','Dinner under the&nbsp;lights','h2')}
    <p data-lang="es">Una linda cena con un buen vino en medio de la selva. Si vienes a celebrar algo, cuéntanos y te preparamos la&nbsp;mesa.</p>
    <p data-lang="en">A lovely dinner with good wine in the middle of the jungle. If you’re celebrating, tell us and we’ll set the table for&nbsp;you.</p>
    <a class="boton linea" href="#reservar">{t('Reservar para la cena','Book for dinner')}</a>
  </div>
</section>

<section class="galeria">
  <div class="tira revela">
    <img src="fotos/noche-jardin.jpg" width="1440" height="1081" alt="" data-alt-es="El jardín y el salón iluminados de noche" loading="lazy">
    <img src="fotos/fuego.jpg" width="1080" height="1080" alt="" data-alt-es="El cocinero flambeando en la cocina" loading="lazy">
    <img src="fotos/cartel-arbol.jpg" width="1080" height="1300" alt="" data-alt-es="El cartel de Playa Grande colgado de un árbol gigante" loading="lazy">
    <img src="fotos/dia-pergola.jpg" width="1440" height="1799" alt="" data-alt-es="El salón abierto de día, rodeado de árboles" loading="lazy">
    <img src="fotos/pipa.jpg" width="1440" height="1447" alt="" data-alt-es="Una pipa fría con el logo de El Refugio Grill en la playa" loading="lazy">
  </div>
</section>

<section class="visita aire" id="reservar">
  <div class="dentro">
    <div class="revela">
      {t('Reserva tu mesa','Book your table',cls='etiqueta')}
      {t('Pocas mesas, mejor&nbsp;avisar','Few tables, better to&nbsp;book','h2')}
      <p data-lang="es">Elige día, hora y cuántos vienen. Se abre WhatsApp con el mensaje ya escrito; solo queda&nbsp;enviarlo.</p>
      <p data-lang="en">Pick a day, a time and your party size. WhatsApp opens with the message already written; just hit&nbsp;send.</p>
      <form id="form-reserva">
        <div class="par">
          <label>{t('Día','Day')}<input type="date" id="dia" required></label>
          <label>{t('Hora','Time')}<select id="hora">{horas}</select></label>
        </div>
        <div class="par">
          <label>{t('Personas','Guests')}<select id="personas">{personas}</select></label>
          <label>{t('Tu nombre','Your name')}<input type="text" id="nombre" autocomplete="name" required></label>
        </div>
        <label class="casilla"><input type="checkbox" id="quiere-langosta"><span>{t('Quiero encargar langosta a la parrilla','I’d like to request grilled lobster')}</span></label>
        <p class="aviso" id="aviso-mie" hidden>{t('Los miércoles descansamos. Elige otro día.','We’re closed on Wednesdays. Please pick another day.')}</p>
        <button class="boton" type="submit">{t('Enviar reserva por WhatsApp','Send booking on WhatsApp')}</button>
      </form>
      <div class="otros">
        <a class="boton linea chico" href="tel:+50627599007">{t('Llamar al 2759 9007','Call +506 2759 9007')}</a>
        <a class="boton linea chico" href="tel:+50687483251">{t('Llamar al 8748 3251','Call +506 8748 3251')}</a>
      </div>
    </div>
    <div class="llegar revela" id="llegar">
      {t('Cómo llegar','Find us',cls='etiqueta')}
      <h3>{t('Frente a la entrada de Playa Grande','Across from the Playa Grande entrance')}</h3>
      <div class="mapa"><iframe title="Mapa de El Refugio Grill" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=El+Refugio+Grill+Playa+Grande+Puerto+Viejo+de+Talamanca&output=embed"></iframe></div>
      <div class="direccion">
        <b>Carretera Puerto Viejo–Manzanillo, Limón</b>
        {t('Entre Punta Uva y Manzanillo · con lugar para estacionar','Between Punta Uva and Manzanillo · parking available')}
      </div>
      <ul class="horario" id="horario">{horario}</ul>
      <div class="otros">
        <a class="boton linea chico" href="https://ul.waze.com/ul?ll=9.6345255%2C-82.6846363&navigate=yes" target="_blank" rel="noopener">{t('Abrir en Waze','Open in Waze')}</a>
        <a class="boton linea chico" href="https://www.google.com/maps/search/?api=1&query=El+Refugio+Grill+Playa+Grande+Puerto+Viejo" target="_blank" rel="noopener">{t('Abrir en Google Maps','Open in Google Maps')}</a>
      </div>
    </div>
  </div>
</section>
</main>

<footer>
  <a class="sello" href="#inicio"><b>El Refugio <i>Grill</i></b></a>
  <p>{t('Bar &amp; Grill · Playa Grande · Refugio de Vida Silvestre Gandoca-Manzanillo · Costa Rica','Bar &amp; Grill · Playa Grande · Gandoca-Manzanillo Wildlife Refuge · Costa Rica')}</p>
  <p><a href="https://www.instagram.com/elrefugiogrill/" target="_blank" rel="noopener">Instagram @elrefugiogrill</a></p>
  <p>{t('Esta página es una propuesta de Rama Lab, no la web oficial.','This page is a proposal by Rama Lab, not the official website.')}</p>
</footer>

<a class="wa-flota" href="#" data-wa="general" aria-label="WhatsApp"><svg aria-hidden="true"><use href="#wa"/></svg></a>

<div class="menu-pleno" id="menu-pleno" aria-hidden="true">
  <button class="cierra" type="button">{t('Cerrar','Close')}</button>
  <nav>
    <a href="#pizarra">{t('La pizarra','The board')}</a>
    <a href="#langosta">{t('Langosta','Lobster')}</a>
    <a href="#lugar">{t('El lugar','The place')}</a>
    <a href="#noche">{t('De noche','At night')}</a>
    <a href="#llegar">{t('Cómo llegar','Find us')}</a>
  </nav>
  <a class="boton" href="#reservar">{t('Reservar mesa','Book a table')}</a>
  <p class="dato">{t('De 12 a 9 p. m. · miércoles cerrado · Tel. 2759 9007','12 to 9 pm · closed on Wednesdays · Tel. +506 2759 9007')}</p>
</div>

<script>
{JS}
</script>
</body>
</html>
'''
open(os.path.join(AQUI,'..','index.html'),'w').write(doc)
print(len(doc))
