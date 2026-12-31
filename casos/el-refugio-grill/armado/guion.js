(function(){
  var d=document.documentElement; d.classList.add('js');
  /* TEL: hay dos teléfonos publicados (2759 9007 y 8748 3251) y no se sabe cuál atiende WhatsApp. Vacío = WhatsApp abre con el mensaje escrito y la persona elige el contacto. Al entregar va su número. */
  var TEL='', CLAVE='refugio-idioma';
  function lang(){return d.lang==='en'?'en':'es'}
  function medir(t){try{if(window.fbq)fbq('track','Contact',{origen:t});if(window.gtag)gtag('event','whatsapp',{origen:t})}catch(e){}}
  function abrir(txt,t){medir(t);window.open('https://wa.me/'+TEL+'?text='+encodeURIComponent(txt),'_blank','noopener')}
  var MSG={
    general:{es:'¡Hola El Refugio Grill! Vi su página y quiero hacerles una consulta.',en:'Hi El Refugio Grill! I saw your page and I have a question.'},
    pizarra:{es:'¡Hola El Refugio Grill! Vi su página. ¿Qué hay hoy en la pizarra y a qué precios?',en:'Hi El Refugio Grill! I saw your page. What’s on the board today, and the prices?'},
    langosta:{es:'¡Hola El Refugio Grill! Vi su página y quiero encargar langosta a la parrilla. Somos ___ personas, para el día ___.',en:'Hi El Refugio Grill! I saw your page and I’d like to request grilled lobster. We are ___ people, for ___.'}
  };
  document.querySelectorAll('[data-wa]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var k=a.getAttribute('data-wa');abrir(MSG[k][lang()],k)})});

  function alts(){document.querySelectorAll('img[data-alt-es]').forEach(function(i){i.alt=i.getAttribute('data-alt-es')})}
  function poner(l){d.lang=l;document.querySelectorAll('.idioma button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.set===l?'true':'false')});try{localStorage.setItem(CLAVE,l)}catch(e){}}
  document.querySelectorAll('.idioma button').forEach(function(b){b.addEventListener('click',function(){poner(b.dataset.set)})});
  alts();

  /* hoy, con la hora de Costa Rica (UTC-6) */
  var cr=new Date(Date.now()-6*36e5), dia=cr.getUTCDay();
  var li=document.querySelector('#horario li[data-dia="'+dia+'"]'); if(li)li.classList.add('es-hoy');
  if(dia===3){document.getElementById('hoy-es').textContent='Hoy miércoles descansamos';document.getElementById('hoy-en').textContent='Closed today (Wednesday)'}
  else{document.getElementById('hoy-es').innerHTML='Hoy abrimos de 12 a 9 p.&nbsp;m.';document.getElementById('hoy-en').textContent='Open today 12 to 9 pm'}

  var fd=document.getElementById('dia'), av=document.getElementById('aviso-mie');
  function iso(x){return x.toISOString().slice(0,10)}
  var manana=new Date(cr.getTime()+864e5); if(manana.getUTCDay()===3)manana=new Date(manana.getTime()+864e5);
  fd.min=iso(cr); fd.value=iso(manana);
  function esMie(){var v=fd.value;return v&&new Date(v+'T12:00:00Z').getUTCDay()===3}
  fd.addEventListener('change',function(){av.hidden=!esMie()});
  document.getElementById('form-reserva').addEventListener('submit',function(e){e.preventDefault();
    if(esMie()){av.hidden=false;return}
    var p=fd.value.split('-'),f=p[2]+'/'+p[1]+'/'+p[0],h=document.getElementById('hora').value,n=document.getElementById('personas').value,nom=document.getElementById('nombre').value.trim(),l=document.getElementById('quiere-langosta').checked;
    abrir(lang()==='es'
      ?'¡Hola El Refugio Grill! Vi su página y quiero reservar una mesa para '+n+' el '+f+' a las '+h+', a nombre de '+nom+'.'+(l?' Además quiero encargar langosta a la parrilla.':'')
      :'Hi El Refugio Grill! I saw your page and I’d like to book a table for '+n+' on '+f+' at '+h+', under the name '+nom+'.'+(l?' I’d also like to request grilled lobster.':''),'reserva')});

  var g=null;try{g=localStorage.getItem(CLAVE)}catch(e){}
  if(g){poner(g)}else if((navigator.language||'').toLowerCase().indexOf('es')!==0){poner('en')}

  var cab=document.getElementById('cabecera');
  function tope(){cab.classList.toggle('fija',window.scrollY>40);d.classList.toggle('bajo',window.scrollY>window.innerHeight*.6)}
  window.addEventListener('scroll',tope,{passive:true});window.addEventListener('resize',tope);tope();

  var bm=document.querySelector('.abre-menu'),mp=document.getElementById('menu-pleno');
  function menu(a){d.classList.toggle('menu-abierto',a);bm.setAttribute('aria-expanded',a);mp.setAttribute('aria-hidden',!a)}
  bm.addEventListener('click',function(){menu(true)});
  mp.addEventListener('click',function(e){if(e.target.closest('a,.cierra'))menu(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')menu(false)});

  var rm=window.matchMedia('(prefers-reduced-motion: reduce)').matches, IO='IntersectionObserver' in window;
  if(rm){document.querySelectorAll('video[data-hero]').forEach(function(v){v.removeAttribute('autoplay');v.pause()})}
  var vids=[].slice.call(document.querySelectorAll('video[data-auto]'));
  if(!rm&&IO){var ov=new IntersectionObserver(function(en){en.forEach(function(x){var v=x.target;if(getComputedStyle(v).display==='none')return;if(x.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){})}else{v.pause()}})},{rootMargin:'200px 0px'});vids.forEach(function(v){ov.observe(v)})}
  var rev=[].slice.call(document.querySelectorAll('.revela'));
  if(rm||!IO){rev.forEach(function(e){e.classList.add('visto')})}
  else{var or=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('visto');or.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.04});rev.forEach(function(e){or.observe(e)})}
})();
