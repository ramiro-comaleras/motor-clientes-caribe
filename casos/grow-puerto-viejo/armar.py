#!/usr/bin/env python3
"""Arma index.html de la demo de Grow desde su carta (datos abajo, copiados de su Canva el 30-dic-2026).
Uso: python3 casos/grow-puerto-viejo/armar.py
     (después: animar.py --acento "#f5821f", admin.py, chequeo.py)
Platos, descripciones y precios salen de radiografia/carta-canva.json y de las capturas.
El inglés y el español son los de su carta; solo se corrigieron erratas («Orgánic», «Henderick's»)."""
import html, os

AQUI = os.path.dirname(os.path.abspath(__file__))


def c(n):
    return "₡" + f"{n:,}".replace(",", ".")


def L(es, en=None):
    if en is None or en == es:
        return html.escape(es)
    return f'<span data-lang="es">{html.escape(es)}</span><span data-lang="en">{html.escape(en)}</span>'


VGF = ("Vegano y sin gluten", "Vegan & gluten free")
RG = lambda a, b: [("Regular", None, a), ("Grande", "Large", b)]
HI = lambda a, b: [("Caliente", "Hot", a), ("Frío", "Iced", b)]
CB = lambda a, b: ([("Copa", "Glass", a)] if a else []) + [("Botella", "Bottle", b)]

# sección: (id, título es, título en, nota es, nota en, renglones)
# renglón: (nombre, etiqueta (es, en) | None, descripción es, descripción en, precio | [(variante es, variante en, precio)] | 0 = sin precio propio)
CARTA = [
 ("entradas", "Entradas", "Starters", "Para compartir", "To share", [
  ("Holy Guacamole", VGF, "Aguacate machacado con pico de gallo, servido con chips de maíz orgánico.", "Mashed avocado with pico de gallo, served with organic corn chips.", RG(3900, 5900)),
  ("Vegan Nachos", ("Para compartir", "Perfect for sharing"), "Chips de maíz orgánico, guacamole, frijoles molidos, pico de gallo, carne vegana y queso vegano de marañón.", "Organic corn chips topped with guacamole, refried beans, pico de gallo, vegan meat & house-made cashew cream cheese.", RG(6500, 8500)),
  ("Carrot Lox Bruschetta", ("La favorita de los clientes", "Customer's favorite"), "Pan artesanal local, con zanahorias marinadas caseras, salsa ahumada y umami, queso crema con eneldo, alcaparras y cebolla morada, con aderezo de mostaza y maple.", "Artisanal local bread topped with house-made marinated carrots, smoky umami sauce, dill, capers & red onion cream cheese, maple-mustard drizzle.", [("Regular, 3 piezas", "Regular, 3 pcs", 4900), ("Grande, 6 piezas", "Large, 6 pcs", 8500), ("Vegana, 3 piezas", "Vegan, 3 pcs", 5400), ("Vegana, 6 piezas", "Vegan, 6 pcs", 9500)]),
  ("Crispy Mushroom Nuggets", VGF, "Champiñones ostra crujientes cubiertos con harina de garbanzos y chips de maíz orgánico, servidos con la salsa que elijas.", "Crispy oyster mushrooms coated in chickpea flour and organic corn chips, served with your choice of sauce.", RG(6900, 13000)),
  ("Hummus Mezze", None, "Hummus de garbanzos con tahini, ajo, jugo de limón, paprika ahumada y aceite de oliva. Servido con pan de pita y salsa mediterránea.", "Chickpea hummus with tahini, garlic, lemon juice, smoked paprika and olive oil. Served with pita bread and Mediterranean sauce.", RG(3900, 6000)),
  ("Extras para el Hummus Mezze", None, "Suma los tres o arma tu combinación.", "Add all three or choose your own combination.", [("Los tres", "All three", 3000), ("Aceitunas", "Olives", 1500), ("3 falafels", None, 1000), ("Palitos de verduras crudas", "Veggie sticks", 1000)]),
 ]),
 ("principales", "Principales", "Mains", "", "", [
  ("Burrata Cheese Salad", ("Mozzarella de búfala sin lactosa", "Lactose-free mozzarella di bufala"), "Con tomates secos, tomate cherry, pesto de albahaca y reducción balsámica, sobre una cama de rúcula y albahaca fresca, con pan artesanal.", "Served with sun-dried & cherry tomatoes, house basil pesto & balsamic glaze, over a bed of fresh arugula-basil & toasted artisanal bread.", 9000),
  ("Patty Party", VGF, "Patty de yuca majada, rellena de carne vegana, cubierta con ensalada de repollo, aguacate y nuestra salsa caribeña de coco, con una guarnición de frijoles y plátano maduro.", "Mashed yucca patty, filled with vegan minced meat, topped with cabbage slaw, avocado and our coconut Caribbean sauce, with a side of house beans & sweet plantain.", 6500),
  ("Oyster Mushroom Tacos", VGF, "Tortillas de maíz rellenas con nuestros hongos ostra crujientes, con aguacate, pico de gallo de piña, ensalada de repollo y cebollas encurtidas, servidas con la salsa que elijas.", "Corn tortillas filled with our crispy oyster mushrooms, topped with avocado, pineapple pico de gallo, cabbage slaw and pickled onions, with your choice of sauce.", 8500),
  ("Falafel Salad", None, "Hummus casero, falafels de la casa, ensalada de tomate y pepino, lechugas mixtas, cebolla morada y aceitunas kalamata, con queso feta y vinagreta de limón y ajo. Opción vegana: aguacate en lugar de queso feta.", "Homemade hummus, house falafels, tomato and cucumber salad, mixed greens, red onions and kalamata olives, topped with feta cheese and lemon-garlic vinaigrette. Vegan option: avocado instead of feta cheese.", 8000),
  ("Burrito Falafel", None, "Wrap de harina integral, 4 falafels, hummus, zanahoria, remolacha, ensalada de quinoa, ensalada de repollo, verdes mixtos y cebollas encurtidas, con salsa de pepino y menta.", "Wholemeal flour wrap, 4 house falafels, homemade hummus, carrots, beetroot, quinoa salad, cabbage slaw, mixed greens and pickled onions, with cucumber-mint sauce.", 7500),
  ("Burrito Latino", None, "Wrap de harina integral, relleno de queso ahumado, carne vegana, pico de gallo, maíz dulce, aguacate, arroz con cúrcuma, frijoles, cebollas encurtidas, lechugas mixtas, natilla, tomatillo verde y salsa. Opción vegana, + ₡1.000: crema de marañón y salsa de la casa en lugar del queso y la natilla.", "Wholemeal flour wrap, filled with smoked cheese, vegan meat, pico de gallo, sweet corn, avocado, turmeric rice, beans, pickled onions, mixed greens, sour cream, green tomatillo and chunky salsa. Vegan option, + ₡1.000: cashew cream and house sauce instead of cheese and sour cream.", 7500),
  ("Bowl Latino", None, "Arroz con cúrcuma, carne vegana, frijoles, pico de gallo, maíz dulce, aguacate, cebollas encurtidas, verdes mixtos y queso ahumado. Con natilla, salsa verde y salsa roja aparte. Opción vegana, + ₡1.000: crema de marañón de la casa en lugar del queso ahumado.", "Turmeric rice, vegan meat, beans, pico de gallo, sweet corn, avocado, pickled onions, mixed greens and smoked cheese. Side of sour cream, green and red salsa. Vegan option, + ₡1.000: house cashew cream instead of smoked cheese.", 7000),
 ]),
 ("salsas", "Nuestras salsas", "Our sauces", "Veganas y sin gluten · salsa adicional ₡600", "Vegan & gluten free · extra sauce ₡600", [
  ("Asian", None, "Mantequilla de maní, salsa de soya, aceite de sésamo, jengibre, limón y agave.", "Peanut butter, soy sauce, sesame oil, ginger, lemon, agave.", 0),
  ("Creamy Italian", None, "Marañón, orégano, perejil, albahaca, limón, aceite de oliva extra virgen y sal del Himalaya.", "Cashews, oregano, parsley, basil, lemon, extra virgin olive oil, Himalayan salt.", 0),
  ("Maple Mustard", None, "Sirope de maple, mostaza, eneldo fresco, aceite de oliva extra virgen, sal del Himalaya y pimienta negra.", "Maple syrup, mustard, fresh dill, extra virgin olive oil, Himalayan salt, black pepper.", 0),
  ("Jalapeño Mayo", None, "Jalapeño, tofu, culantro, limón, aceite de oliva extra virgen y sal del Himalaya.", "Jalapeños, tofu, cilantro, lemon, extra virgin olive oil, Himalayan salt.", 0),
  ("Chipotle Mayo", None, "Chile chipotle, tofu, pimentón ahumado, ajo, aceite de oliva extra virgen y sal del Himalaya.", "Chipotle chili, tofu, smoked paprika, garlic, extra virgin olive oil, Himalayan salt.", 0),
  ("Hot · Chilli Panameño", None, "Chile panameño, zanahoria, ajo, cebolla, vinagre de manzana, aceite de coco y sal del Himalaya.", "Scotch bonnet peppers, carrots, garlic, onions, apple cider vinegar, coconut oil, Himalayan salt.", 0),
  ("Green Salsa", None, "Tomatillos verdes, jalapeños, cebolla, ajo y sal marina.", "Green tomatillos, jalapeño, onion, garlic, sea salt.", 0),
  ("Red Salsa", None, "Corazones de tomate cocidos a fuego lento con pimiento dulce, cebolla, ajo, aceite de oliva, pimentón ahumado y sal marina. Se sirve fría.", "Slow-cooked tomato hearts with sweet pepper, onions, garlic, olive oil, smoked paprika and sea salt. Served cold.", 0),
 ]),
 ("smoothies", "Smoothies", None, "Con superalimentos orgánicos · proteína + ₡800", "With organic plant-based superfoods · protein + ₡800", [
  ("Mucuna Matata", ("Brain boost", "Brain boost"), "Piña, banano, dátiles, mucuna y cacao para foco y claridad, con nibs de cacao. Proteína vegetal de chocolate o de mantequilla de maní, + ₡800.", "Pineapple, banana, dates, mucuna and cacao, topped with cacao nibs. Add plant-powered chocolate or peanut butter protein, + ₡800.", 4400),
  ("Berry Bliss", ("Radiance boost", "Radiance boost"), "Fresa, mora, dátiles y banano con el superalimento Mangosteen-Hibiscus, rico en vitamina C y antioxidantes, con semillas de chía. Proteína Vanilla Chai, + ₡800.", "Strawberry, blackberry, dates and banana with Mangosteen-Hibiscus superfood, rich in vitamin C & antioxidants, topped with chia seeds. Add Vanilla Chai protein, + ₡800.", 4400),
  ("N&D", ("Vitality boost", "Vitality boost"), "Piña, apio, banano y limón con el superalimento Liver Vitality, para apoyar el sistema digestivo. Con semillas de chía.", "Pineapple, celery, banana and lemon blended with Liver Vitality superfood to support the digestive system. Topped with chia seeds.", 4400),
  ("Coco Morphpo", ("Refresca y calma", "Refreshing & calming"), "Limonada de crema de coco con flores de clitoria, endulzada con agave orgánico y cubierta con pétalos de caléndula.", "Coconut cream lemonade blended with butterfly pea flowers, naturally sweetened with organic agave and topped with calendula petals.", 4000),
 ]),
 ("lattes", "Superfood lattes", None, "Calientes o fríos · leche vegana casera + ₡1.000", "Hot or iced · homemade vegan milk + ₡1.000", [
  ("Adaptogenic Cacao", None, "Cacao orgánico local de Talamanca, mezcla adaptógena de 7 hongos, agave y leche.", "Local organic Talamanca cacao, 7-mushroom adaptogenic blend, agave, milk.", HI(4200, 4600)),
  ("Pink Panther", ("Comfort", "Comfort"), "Rosa, pitahaya, cardamomo, jengibre, pétalos de caléndula, agave y leche.", "Rose, dragonfruit, cardamom, ginger, calendula petals, agave, milk.", HI(4200, 4600)),
  ("The Golden One", ("Despierto y enfocado", "Awake & focused"), "Raíz de cúrcuma, raíz de jengibre, cordyceps, mucuna, maca, canela, cardamomo, vainilla, clavo y pimienta negra, aciano, agave y leche.", "Turmeric root, ginger root, cordyceps, mucuna, maca, cinnamon bark, cardamom pod, vanilla bean, clove and black pepper, cornflowers, agave, milk.", HI(4200, 4600)),
  ("Morphpo Chai", None, "Butterfly pea, proteína Vanilla Chai, pétalos de rosa, agave orgánico y leche.", "Butterfly pea, Vanilla Chai protein blend, rose petals, organic agave, milk.", HI(4200, 4600)),
  ("Green Vitality", None, "Té verde matcha y leche, con pétalos de rosa y agave al gusto.", "Green tea matcha, milk with rose petals and agave to taste.", HI(4400, 4800)),
 ]),
 ("bebidas", "Café y naturales", "Coffee & natural drinks", "Leche vegana casera (marañón, coco y avena) + ₡1.000", "House vegan milk (cashew, coconut & oat) + ₡1.000", [
  ("Flor de Jamaica y jengibre", "Hibiscus & ginger", "", "", 2500),
  ("Maracuyá y canela", "Passionfruit & cinnamon", "", "", 2500),
  ("Limonada con clitoria", "Lemonade & butterfly pea", "", "", 2500),
  ("Agua de pipa", "Coconut water", "", "", 1800),
  ("Agua con gas", "Sparkling water", "", "", 2000),
  ("Espresso", None, "", "", 1800),
  ("Espresso doble", "Double espresso", "", "", [("Normal", None, 2200), ("Frío", "Iced", 2500)]),
  ("Americano", None, "", "", [("Normal", None, 2200), ("Frío", "Iced", 2500)]),
  ("Americano con leche", "Americano with milk", "", "", [("Normal", None, 2600), ("Frío", "Iced", 3000)]),
  ("Macchiato o cortado", "Macchiato / cortado", "", "", [("Normal", None, 2200), ("Frío", "Iced", 2500)]),
  ("Cappuccino", None, "", "", 2800),
  ("Latte", None, "", "", [("Normal", None, 3000), ("Frío", "Iced", 3500)]),
  ("Mocha", None, "Con cacao local orgánico.", "With local organic cacao.", [("Normal", None, 3500), ("Frío", "Iced", 3800)]),
  ("Tés e infusiones", "Teas & infusions", "Té orgánico.", "Organic tea.", 2800),
  ("Affogato", None, "", "", 3000),
  ("Frappuccino", None, "", "", 4500),
 ]),
 ("mocktails", "Mocktails", None, "Sin alcohol · con elixires botánicos de Anima Mundi", "Alcohol-free · with Anima Mundi botanical elixirs", [
  ("Euphoria", None, "Elixir de hierbas Euphoria, jarabe de flor de Jamaica, piña, agua tónica y romero.", "Euphoria herbal elixir, hibiscus flower syrup, pineapple, tonic water, rosemary.", 5200),
  ("Pura Vida", None, "Tónico Relax, sirope de estragón, cerveza de jengibre, infusión de butterfly pea, agua tónica y jugo de limón.", "Relax tonic, tarragon syrup, ginger beer, butterfly pea infusion, tonic water, lemon juice.", 5200),
  ("Green Life", None, "Infusión de moringa, hojas de menta fresca, limón, romero y cerveza de jengibre.", "Moringa infusion, fresh mint leaves, lemon, rosemary, ginger beer.", 5200),
  ("Happiness", None, "Elixir de hierbas Happiness, fresas, jengibre, moras, clitoria, flor de Jamaica, limón y cerveza de jengibre.", "Happiness herbal elixir, strawberries, ginger, blackberries, butterfly pea, hibiscus, lemon, ginger beer.", 5200),
  ("Passion", None, "Elixir Curam, sirope de maracuyá, cúrcuma, jugo de limón, infusión de flor de Jamaica, agua tónica y agave.", "Curam elixir, passionfruit syrup, turmeric, lemon juice, hibiscus infusion, tonic water, agave.", 5200),
 ]),
 ("cocteles", "Cocteles", "Cocktails", "Clásicos ₡5.000 · de la casa ₡5.500 · de autor ₡7.000", "Classics ₡5.000 · house ₡5.500 · signature ₡7.000", [
  ("Clásicos", "Classics", "Gin & tonic, caipiriña, mojito, Campari soda, mimosa, Aperol spritz, negroni, Moscow mule, old fashioned y whisky sour vegano.", "Gin & tonic, caipirinha, mojito, Campari soda, mimosa, Aperol spritz, negroni, Moscow mule, old fashioned and vegan whisky sour.", 5000),
  ("Love My Life", ("De la casa", "House"), "Ron blanco, Aperol y jugo de limón, con rodaja de naranja y tomillo.", "White rum, Aperol, lemon juice, garnished with an orange slice and thyme.", 5500),
  ("Brisa del Mar", ("De la casa", "House"), "Ron oscuro, triple sec, jugo de limón e infusión de butterfly pea, con limón y romero.", "Dark rum, triple sec, lemon juice, butterfly pea infusion, garnished with lemon and rosemary.", 5500),
  ("O.G Margarita", ("De la casa", "House"), "Tequila Jarana Reposado, triple sec, jugo de limón y jengibre, endulzado con agave, con uchuvas y borde de sal rosa del Himalaya.", "Tequila Jarana Reposado, triple sec, lemon juice, ginger, sweetened with agave, garnished with uchuva berries and a Himalayan pink salt rim.", 5500),
  ("Espresso Martini", ("De la casa", "House"), "Vodka Absolut, Bailey's cremoso y espresso.", "Absolut vodka, creamy Bailey's & espresso.", 5500),
  ("Lunar Tonic", ("De la casa", "House"), "Ginebra Bombay, agua tónica, infusión de clitoria, rodaja de naranja y pétalos de rosa.", "Bombay gin, tonic water, butterfly pea infusion, orange slice, rose petals.", 5500),
  ("Kinkajú / Ti Punch", ("De la casa", "House"), "Ron agrícola de Martinica, maracuyá, agave y limón.", "Rum Martinique, passionfruit, agave, lime.", 5500),
  ("Piña Colada", ("De autor", "Signature"), "Ron blanco y oscuro, piña, limón, hojas de menta, crema de coco y sorbete de coco.", "Dark & white rum, pineapple, lemon, mint leaves, coco cream, coconut sorbet.", 7000),
  ("Rosabe", ("De autor", "Signature"), "Vodka Grey Goose, pétalos de rosa, crema de rosa, flor de Jamaica, jugo de limón y cerveza de jengibre Fever-Tree.", "Grey Goose vodka, rose petals, rose cream, hibiscus flower, lemon juice, Fever-Tree ginger beer.", 7000),
  ("Solar Tonic", ("De autor", "Signature"), "Ginebra Hendrick's, fresa y agua tónica, adornado con fresas.", "Hendrick's gin, strawberry, tonic water, garnished with strawberries.", 7000),
  ("Enamorada", ("De autor", "Signature"), "Vodka Grey Goose, moras, jugo de limón, agua tónica y amargo de Angostura, con pepino y tomillo.", "Grey Goose vodka, blackberries, lemon juice, tonic water, Angostura bitters, garnished with cucumber and thyme.", 7000),
  ("Mezcalita", ("De autor", "Signature"), "Mezcal Jurame, triple sec, jugo de limón y agave, con sal de paprika ahumada y albahaca.", "Jurame mezcal, triple sec, lemon juice, agave, smoked paprika salt & basil.", 7000),
 ]),
 ("cervezas", "Cervezas y vinos", "Beer & wine", "Vinos por copa o por botella", "Wine by the glass or by the bottle", [
  ("Artesanal de barril", "Craft on tap", "Cervecería El Viaje, Costa Rica: Rosa Brutal IPA 7 %, con pitahaya orgánica y flor de Jamaica, o La Lemana Lager 5 %.", "Cervecería El Viaje, Costa Rica: Rosa Brutal IPA 7%, with organic dragon fruit & hibiscus, or La Lemana Lager 5%.", 4000),
  ("Back to the Roots · ginger beer", None, "Sin alcohol y sin gluten.", "Non-alcoholic & gluten free.", 3500),
  ("Ginger Elixir's · ginger beer 6 %", None, "Sin gluten.", "Gluten free.", 4000),
  ("Cerveza nacional", "National beer", "Pilsen, Imperial, Imperial Silver o Imperial Light.", "Pilsen, Imperial, Imperial Silver or Imperial Light.", 2000),
  ("Sauvignon Blanc", ("Blanco", "White"), "Indómita Varietal, Chile.", "Indómita Varietal, Chile.", CB(4000, 19000)),
  ("Chardonnay orgánico", "Organic Chardonnay", "Las Niñas, Chile.", "Las Niñas, Chile.", CB(4400, 21000)),
  ("Pinot Grigio orgánico", "Organic Pinot Grigio", "Bidgi, Valle del Loira, Francia.", "Bidgi, Loire Valley, France.", CB(4800, 23000)),
  ("Viognier orgánico", "Organic Viognier", "Louis Fabre, Pays d'Oc, Francia.", "Louis Fabre, Pays d'Oc, France.", CB(None, 31000)),
  ("Rosé · Maison Le Parc", None, "Robert Vic, Francia.", "Robert Vic, France.", CB(4000, 19000)),
  ("Rosé orgánico · Domaine Fredavelle", "Organic rosé · Domaine Fredavelle", "AOC Côtes de Provence, Francia.", "AOC Côtes de Provence, France.", CB(None, 24000)),
  ("Merlot", ("Tinto", "Red"), "Osadía, Chile.", "Osadía, Chile.", CB(4000, 19000)),
  ("Cabernet Sauvignon orgánico", "Organic Cabernet Sauvignon", "Las Niñas, Chile.", "Las Niñas, Chile.", CB(4400, 21000)),
  ("Pinot Noir", None, "Beaumas, Francia.", "Beaumas, France.", CB(4800, 23000)),
  ("Syrah orgánico", "Organic Syrah", "Las Niñas, Chile.", "Las Niñas, Chile.", CB(5000, 24000)),
  ("Vacqueyras orgánico", "Organic Vacqueyras", "AOC, Domaine La Monardière, Francia.", "AOC, Domaine La Monardière, France.", CB(None, 32000)),
 ]),
]


def precio(p):
    return f'<b class="pr">{c(p)}</b>'


def plato(it):
    nom, tag, des, den, p = it
    en = None
    # el segundo campo puede ser etiqueta (tupla) o nombre en inglés (texto)
    if isinstance(tag, str):
        en, tag = tag, None
    titulo = L(nom, en)
    et = f'<em class="tag">{L(*tag)}</em>' if tag else ""
    h = '<li class="plato">'
    if isinstance(p, list):
        h += f'<div class="pl-cab"><h4>{titulo}</h4></div>{et}'
        if des:
            h += f'<p>{L(des, den)}</p>'
        h += '<ul class="var">' + "".join(f'<li><span>{L(a, b)}</span>{precio(v)}</li>' for a, b, v in p) + '</ul>'
    elif p:
        h += f'<div class="pl-cab"><h4>{titulo}</h4><i></i>{precio(p)}</div>{et}'
        if des:
            h += f'<p>{L(des, den)}</p>'
    else:
        h += f'<div class="pl-cab"><h4>{titulo}</h4></div>{et}<p>{L(des, den)}</p>'
    return h + '</li>'


def carta():
    tabs = "".join(
        f'<button type="button" role="tab" id="tab-{i}" aria-controls="p-{i}" aria-selected="{"true" if n == 0 else "false"}">{L(es, en)}</button>'
        for n, (i, es, en, _, _, _) in enumerate(CARTA))
    paneles = ""
    for n, (i, es, en, nes, nen, items) in enumerate(CARTA):
        nota = f'<p class="p-nota">{L(nes, nen)}</p>' if nes else ""
        paneles += (f'<section class="panel{" activo" if n == 0 else ""}" id="p-{i}" role="tabpanel" aria-labelledby="tab-{i}">'
                    f'<header><h3>{L(es, en)}</h3>{nota}</header><ul class="platos">' + "".join(plato(x) for x in items) + '</ul></section>')
    return tabs, paneles


def main():
    t = open(os.path.join(AQUI, "plantilla.html"), encoding="utf-8").read()
    tabs, paneles = carta()
    n = sum(len(s[5]) for s in CARTA)
    t = t.replace("<!--TABS-->", tabs).replace("<!--PANELES-->", paneles)
    open(os.path.join(AQUI, "index.html"), "w", encoding="utf-8").write(t)
    print("index.html listo ·", len(CARTA), "secciones ·", n, "renglones de carta")


if __name__ == "__main__":
    main()
