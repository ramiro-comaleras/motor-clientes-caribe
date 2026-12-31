#!/usr/bin/env python3
"""Arma casos/sacra-palomino/index.html. Los datos salen del catálogo «Experiencias expansivas»
(PDF de SACRA en Google Drive) y del cronograma del 28 dic 2026 al 3 ene 2027 (carrusel de Instagram).
Uso: python3 casos/sacra-palomino/armado/armar.py   (después: animar.py y admin.py)"""
import html, json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
CASO = os.path.dirname(AQUI)
def b(es, en, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-lang="es">{es}</{tag}><{tag}{c} data-lang="en">{en}</{tag}>'

DIAS = [("lun","Lunes","Monday",1),("mar","Martes","Tuesday",2),("mie","Miércoles","Wednesday",3),("jue","Jueves","Thursday",4),("vie","Viernes","Friday",5),("sab","Sábado","Saturday",6),("dom","Domingo","Sunday",0)]
CATS = {"yoga":("Yoga","Yoga"),"ritual":("Ritual","Ritual"),"taller":("Taller","Workshop"),"union":("Encuentro","Gathering"),"medita":("Meditación · entrada libre","Meditation · free entry")}
# (día, hora 24 h, categoría, nombre es, nombre en, con quién)
S = [
 ("lun",7,"medita","Meditación","Meditation",""),("mie",7,"medita","Meditación","Meditation",""),("vie",7,"medita","Meditación","Meditation",""),
 ("lun",8,"yoga","Hatha yoga","Hatha yoga",""),("mie",17,"yoga","Hatha yoga","Hatha yoga",""),("dom",15,"yoga","Hatha yoga","Hatha yoga",""),
 ("lun",10,"yoga","Yoga para la espalda","Yoga for the back",""),
 ("lun",17,"yoga","Yin yoga","Yin yoga",""),("vie",17,"yoga","Yin yoga","Yin yoga",""),
 ("mar",8,"yoga","Hatha flow","Hatha flow",""),("mie",8,"yoga","Hatha flow","Hatha flow",""),("jue",8,"yoga","Hatha flow","Hatha flow",""),
 ("mie",17,"yoga","Vinyasa yoga","Vinyasa yoga",""),("vie",10,"yoga","Vinyasa yoga","Vinyasa yoga",""),
 ("jue",17,"yoga","Yoga para la cadera","Yoga for the hips",""),
 ("vie",8,"yoga","Hatha vinyasa","Hatha vinyasa",""),
 ("mar",17,"yoga","Yoga restaurativo","Restorative yoga",""),("jue",10,"yoga","Yoga restaurativo","Restorative yoga",""),
 ("sab",8,"yoga","Power yoga","Power yoga",""),("sab",10,"yoga","Yoga dance","Yoga dance",""),("sab",17,"yoga","Yoga facial","Face yoga",""),
 ("jue",15,"yoga","Acroyoga","Acroyoga",""),
 ("mie",10,"yoga","Yoga en el río","Yoga in the river","Lina"),("dom",10,"yoga","Yoga en el río","Yoga in the river","Lina"),
 ("lun",19,"ritual","Sound healing","Sound healing","Alma"),("mar",19,"ritual","Ritual de cacao","Cacao ritual","Vane"),
 ("mie",19,"ritual","Noche de kirtan · especial de Año Nuevo","Kirtan night · New Year special","Pauli &amp; Sofi"),
 ("vie",19,"ritual","Sound healing","Sound healing","Alma"),("sab",19,"ritual","Oráculo de Año Nuevo","New Year oracle","Valkiria"),
 ("dom",19,"ritual","Astros, tarot &amp; cacao","Stars, tarot &amp; cacao","Naya"),
 ("mar",10,"taller","Yoga &amp; breathwork","Yoga &amp; breathwork","Eva"),("mar",13,"taller","Breathwork &amp; DMT activation","Breathwork &amp; DMT activation","Alejandro"),
 ("mie",15,"taller","Contact dance","Contact dance","Valkiria"),("sab",15,"taller","Vision board · el arte de la manifestación","Vision board · the art of manifesting","Sophia"),
 ("mie",10,"union","Círculo de tejido","Weaving circle","Espiral de Tejido"),("jue",15,"union","Jam de acroyoga &amp; masaje thai","Acroyoga &amp; Thai massage jam","David Adan"),
 ("vie",15,"union","Spa en el río","River spa","Lina"),("dom",15,"union","Técnicas de meditación &amp; canalización","Meditation &amp; channeling techniques","David Adan"),
]
def hora(h): return f"{h-12 if h>12 else h} {'pm' if h>=12 else 'am'}"

# (clave, foto, nombre es/en, lema es/en, texto es/en, incluye es/en, precio, unidad es/en, grupos, duración es/en)
X = [
 ("yoga-rio","yoga-rio.jpg","Yoga en el río","Yoga in the river","Una práctica dentro del agua","A practice inside the water",
  "Danza con el río y deja que su fluir disuelva tus tensiones. En el camino te contamos la relación de las comunidades indígenas con este territorio. No necesitas experiencia en yoga ni ser un nadador avanzado.",
  "Dance with the river and let its flow dissolve your tension. On the way we share how the indigenous communities relate to this land. No yoga experience or strong swimming needed.","","", "COP$80","por persona","per person","COP$25","2 a 3 h","2 to 3 h"),
 ("yoga-shala","","Yoga en la shala","Yoga in the shala","Una práctica para recordar lo que somos","A practice to remember what we are",
  "Dinos tu estilo favorito y personalizamos tu clase, en SACRA o en otro espacio. Siempre con meditación, pranayamas, sonido relajante y aromaterapia. Para todos los cuerpos y niveles, en español o en inglés.",
  "Tell us your favorite style and we tailor your class, at SACRA or somewhere else. Always with meditation, pranayama, soothing sound and aromatherapy. For every body and level, in Spanish or English.","","","COP$70","por persona","per person","COP$20","1 a 2 h","1 to 2 h"),
 ("sound","","Sound healing","Sound healing","Amplifica tu vibración y eleva tu frecuencia","Amplify your vibration, raise your frequency",
  "Relajación profunda con instrumentos sonoros y sus frecuencias. Acostados, con los ojos cerrados, para aquietar la mente y descansar el cuerpo. Solo ven con disposición para recibir.",
  "Deep relaxation through sound instruments and their frequencies. Lying down, eyes closed, to quiet the mind and rest the body. Just come ready to receive.","","","COP$125","por persona","per person","COP$40","1 a 2 h","1 to 2 h"),
 ("spa","","Spa playero","Beach spa","Autocuidado natural entre el río y el mar","Natural self-care between river and sea",
  "Nos encontramos en la playa para nutrir la piel por dentro y por fuera, con café orgánico de la Sierra para exfoliar. Te llevas recetas y rituales para repetir en casa.",
  "We meet on the beach to nourish the skin inside and out, with organic coffee from the Sierra as a scrub. You take home recipes and rituals to repeat.",
  "Mascarilla de café, jugo, trufa de cacao y automasaje de drenaje linfático","Coffee mask, juice, cacao truffle and lymphatic self-massage","COP$100","por persona","per person","COP$30","1 h 30 a 3 h","1.5 to 3 h"),
 ("cacao","cacao.jpg","Ceremonia de cacao","Cacao ceremony","La medicina del corazón","Medicine for the heart",
  "Un encuentro alrededor del cacao ceremonial, bebida ancestral. Con su preparación, la intención y la respiración creamos un espacio para aquietar la mente y escuchar el cuerpo.",
  "A gathering around ceremonial cacao, an ancestral drink. Through its preparation, intention and breath we open a space to quiet the mind and listen to the body.","","","COP$150","por persona","per person","COP$50","1 h 30 a 3 h","1.5 to 3 h"),
 ("perfume","perfume.jpg","El perfume de tu esencia","The scent of your essence","Crea tu perfume con aceites esenciales","Create your perfume with essential oils",
  "Un acercamiento al mundo de las plantas a través de sus aromas. Intencionas tu perfume como un pequeño ritual: un recordatorio en la piel de lo que quieres cultivar.",
  "A way into the world of plants through their scents. You set an intention for your perfume as a small ritual: a reminder on your skin of what you want to grow.",
  "Materiales, y te llevas tu perfume a casa","Materials, and you take your perfume home","COP$80","por persona","per person","COP$40","1 a 2 h","1 to 2 h"),
 ("salsa","salsa.jpg","Salsa y sol","Salsa &amp; sun","Déjate llevar por el ritmo","Let the rhythm carry you",
  "Una clase para divertirte descubriendo el movimiento de tu cuerpo. Bailamos salsa casino, un estilo grupal tradicional de Cuba. Si no sabes qué es el guaguancó o el chachachá, ven y descúbrelo.",
  "A class to have fun discovering how your body moves. We dance salsa casino, a traditional Cuban group style. If guaguancó or cha-cha-chá are new to you, come find out.",
  "Shot de licor artesanal local","A shot of local craft liquor","COP$300","por grupo","per group","","1 a 2 h","1 to 2 h"),
 ("picnic","picnic.jpg","Picnic en la naturaleza","Picnic in nature","Sabores del territorio","Flavors of the land",
  "Un picnic consciente y saludable para acompañar tus eventos: frutas frescas del territorio, snacks, salsas, café, té y agua, para disfrutar sin afanes.",
  "A mindful, healthy picnic for your events: fresh local fruit, snacks, dips, coffee, tea and water, to enjoy unhurried.","","","COP$30","por persona","per person","COP$20","1 a 2 h","1 to 2 h"),
 ("tarot","tarot.jpg","Lectura de tarot","Tarot reading","Un encuentro con tu intuición","A meeting with your intuition",
  "Un encuentro íntimo a través del tarot, un lenguaje simbólico para explorar preguntas, reconocer emociones y dar claridad a tus inquietudes.",
  "An intimate session through tarot, a symbolic language to explore questions, recognize emotions and bring clarity.","","","COP$100","por persona","per person","","1 a 2 h","1 to 2 h"),
 ("astro","astrologia.jpg","Astrología","Astrology","La energía de las estrellas te acompaña","The energy of the stars walks with you",
  "Lectura de tu carta natal.","A reading of your birth chart.",
  "Un libro astrológico personalizado con todos los detalles de la lectura","A personalized astrology book with every detail of your reading","COP$150","por persona","per person","","1 a 2 h","1 to 2 h"),
 ("sahumerio","sahumerio.jpg","Crea tu sahumerio","Make your own smudge","La magia en el humo de las plantas","The magic in plant smoke",
  "Conoce la medicina del humo, una práctica ancestral para armonizar los espacios. Aprendes a crear sahumerios según tus intenciones y a seguir usándolos en tu vida diaria.",
  "Meet the medicine of smoke, an ancestral practice to harmonize spaces. You learn to make smudge bundles for your intentions and keep using them every day.",
  "Materiales, y te llevas tu creación","Materials, and you take your creation home","COP$80","por persona","per person","COP$20","1 a 2 h","1 to 2 h"),
 ("union","ritual-union.jpg","Ritual de unión","Union ritual","Bendición de vínculo: la fortuna de encontrarnos","A blessing of the bond",
  "Una ceremonia íntima y simbólica, creada contigo, para celebrar la unión, renovar las intenciones del vínculo y bendecir el camino que comienza o continúa. Mínimo 2 personas.",
  "An intimate, symbolic ceremony, created with you, to celebrate a union, renew its intentions and bless the path that begins or continues. Minimum 2 people.","","","COP$250","por persona","per person","COP$30","1 a 3 h","1 to 3 h"),
 ("ancestral","","Encuentros ancestrales","Ancestral encounters","Espacios con nuestros hermanos mayores","Time with our elder brothers",
  "Escucha las historias de origen junto a comunidades indígenas originarias como los Kogui, Arhuacos, Wiwas, Kankuamos y Wayúu, y conoce prácticas como el pagamento, la siembra y el tejido. Opción de pasar la noche y sumar más días.",
  "Listen to the stories of origin with native communities such as the Kogui, Arhuaco, Wiwa, Kankuamo and Wayúu, and learn practices like the pagamento, planting and weaving. You can stay overnight and add more days.","","","COP$250","por persona","per person","*","más de 8 h","8+ h"),
 ("secretos","lugares-secretos.jpg","Lugares secretos","Secret places","Los paraísos que no aparecen en el mapa","The paradises that are not on the map",
  "Cascadas, pozos, vistas a la nieve, caminatas, espacios artísticos, artesanías, restaurantes y museos. Dinos qué tienes en mente y te llevamos al mejor lugar. Transporte, alimentación y viáticos van por cuenta de quien pide el recorrido.",
  "Waterfalls, pools, snow-peak views, hikes, art spaces, crafts, restaurants and museums. Tell us what you have in mind and we take you to the best spot. Transport, food and expenses are covered by whoever books the tour.","","","COP$100","por persona, por recorrido","per person, per tour","*","más de 3 h","3+ h"),
 ("foto","fotografia.jpg","Acompañamiento fotográfico","Photo companion","Somos los ojos que te ven disfrutando el paisaje","We are the eyes that see you enjoying the landscape",
  "Fotos y videos de tus días en la Sierra, o de la idea o proyecto que quieras desarrollar. Transporte, alimentación y viáticos van por cuenta de quien lo pide.",
  "Photos and videos of your days in the Sierra, or of the idea or project you want to develop. Transport, food and expenses are covered by whoever books.","","","","precio personalizado","custom price","","mínimo 3 h","3 h minimum"),
]
TONOS = ["menta","rosa","manteca"]

def horario():
    o = ['<div class="dias" role="tablist" aria-label="Día">']
    for k,es,en,_ in DIAS:
        o.append(f'<button type="button" role="tab" data-dia="{k}" aria-selected="false">{b(es[:3],en[:3])}</button>')
    o.append('</div>')
    for k,es,en,n in DIAS:
        filas = sorted([s for s in S if s[0]==k], key=lambda s:(s[1], s[3]))
        o.append(f'<div class="dia" data-dia="{k}" data-n="{n}"><h3>{b(es,en)}</h3><ul>')
        for _,h,cat,nes,nen,con in filas:
            ces,cen = CATS[cat]
            quien = f' <i>{b("con","with")} {con}</i>' if con else ""
            o.append(f'<li class="c-{cat}"><time>{hora(h)}</time><div><b>{b(nes,nen)}</b><small>{b(ces,cen)}{quien}</small></div>'
                     f'<a href="#" class="pide" data-clase-es="{nes}" data-clase-en="{nen}" data-dia-es="{es.lower()}" data-dia-en="{en}" data-hora="{hora(h)}">{b("Reservar","Book")}</a></li>')
        o.append('</ul></div>')
    return "\n".join(o)

def experiencias():
    o=[]
    for i,(k,foto,nes,nen,les,len_,tes,ten,ies,ien,precio,ues,uen,grupo,des,den) in enumerate(X):
        img = f'<figure><img src="fotos/{foto}" alt="" loading="lazy"></figure>' if foto else f'<figure class="sin-foto {TONOS[i%3]}"><span aria-hidden="true">{"✺" if i%2 else "❂"}</span></figure>'
        inc = f'<p class="incluye"><b>{b("Incluye:","Includes:")}</b> {b(ies,ien)}</p>' if ies else ""
        pr = f'<strong>{precio}</strong> <span>{b(ues,uen)}</span>' if precio else f'<strong class="texto">{b(ues.capitalize(),uen.capitalize())}</strong>'
        gr = ""
        if grupo=="*": gr = f'<li>{b("Precios para grupos disponibles","Group prices available")}</li>'
        elif grupo: gr = f'<li>{b("Grupos de 30 a 40:","Groups of 30 to 40:")} {grupo} {b("por persona","per person")}</li>'
        o.append(f'''<article class="tarjeta">{img}<div class="cuerpo"><h3>{b(nes,nen)}</h3><p class="lema">{b(les,len_)}</p><p>{b(tes,ten)}</p>{inc}
<ul class="datos"><li>{b("Duración:","Duration:")} {b(des,den)}</li>{gr}</ul>
<div class="pie"><div class="precio">{pr}</div><a href="#" class="boton fantasma exp" data-exp-es="{nes}" data-exp-en="{nen}">{b("Reservar","Book")}</a></div></div></article>''')
    return "\n".join(o)

plantilla = open(os.path.join(AQUI,"plantilla.html"),encoding="utf-8").read()
out = plantilla.replace("{{HORARIO}}",horario()).replace("{{EXPERIENCIAS}}",experiencias()).replace("{{N_EXP}}",str(len(X))).replace("{{N_SEM}}",str(len(S)))
open(os.path.join(CASO,"index.html"),"w",encoding="utf-8").write(out)
print(json.dumps({"ok":True,"experiencias":len(X),"sesiones":len(S),"bytes":len(out)}))
