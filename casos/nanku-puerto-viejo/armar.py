#!/usr/bin/env python3
"""Arma index.html de la demo de Nanku desde la carta (datos abajo, copiados de su Canva el 30-dic-2026).
Uso: python3 casos/nanku-puerto-viejo/armar.py   (después: animar.py, admin.py, chequeo.py)
Los precios y platos salen de radiografia/carta-canva.json y de las capturas. El inglés es traducción nuestra."""
import html, os

AQUI = os.path.dirname(os.path.abspath(__file__))


def c(n):
    return "₡" + f"{n:,}".replace(",", ".")


def L(es, en=None):
    if en is None or en == es:
        return html.escape(es)
    return f'<span data-lang="es">{html.escape(es)}</span><span data-lang="en">{html.escape(en)}</span>'


# (nombre es, nombre en, descripción es, descripción en, precio | [(variante es, variante en, precio)])
CARTA = [
 ("desayunos", "Desayunos", "Breakfast", "Desde las 7 am", "From 7 am", [
  ("Gallo pinto", None, "El desayuno típico costarricense: gallo pinto con dos huevos y plátano maduro. Extras: queso Turrialba, aguacate, carne mechada, bacon, pollo en salsa caribeña o natilla.", "The classic Costa Rican breakfast: gallo pinto with two eggs and sweet plantain. Extras: Turrialba cheese, avocado, shredded beef, bacon, chicken in Caribbean sauce or sour cream.", 3000),
  ("Tostadas francesas", "French toast", "Dos tostadas francesas de pan casero, con mermelada o miel y frutas de temporada.", "Two slices of French toast on house-baked bread, with jam or honey and seasonal fruit.", 3500),
  ("Pancakes", None, "Con Nutella y frutas de temporada.", "With Nutella and seasonal fruit.", 3500),
  ("Omelette", None, "De jamón y queso, con frutas de temporada.", "Ham and cheese, with seasonal fruit.", 3000),
  ("Caribe sándwich", "Caribe sandwich", "Queso, lechuga, tomate y la proteína que elijas, con salsa de la casa.", "Cheese, lettuce, tomato and your choice of protein, with house sauce.", [("Jamón", "Ham", 4000), ("Pollo", "Chicken", 4600), ("Carne mechada", "Shredded beef", 5000)]),
  ("Bagel de salmón o atún", "Salmon or tuna bagel", "Bagel casero con atún o salmón fresco, verdes de estación, queso de cabra y cebolla morada. Opcional: huevo extra.", "House-made bagel with fresh tuna or salmon, seasonal greens, goat cheese and red onion. Optional: extra egg.", 5800),
  ("Tostadas", "Toast", "Un par de tostadas con mantequilla y mermelada, con frutas de temporada.", "Two slices of toast with butter and jam, with seasonal fruit.", 2500),
  ("Extras", None, "", "", [("Turrialba", "Turrialba cheese", 600), ("Aguacate", "Avocado", 700), ("Bacon", None, 700), ("Nutella", None, 700), ("Mozzarella", None, 1000), ("Carne en salsa", "Beef in sauce", 1500)]),
 ]),
 ("almuerzos", "Almuerzos", "Lunch", "Desde el mediodía", "From noon", [
  ("Casado", None, "Arroz, frijoles, ensalada del día, plátano maduro o patacones y la proteína del día.", "Rice, beans, salad of the day, sweet plantain or patacones and the protein of the day.", 3300),
  ("Rice and beans", None, "El plato típico del Caribe sur costarricense, con patacones, ensalada y proteína.", "The signature dish of Costa Rica's southern Caribbean, with patacones, salad and protein.", [("Pollo", "Chicken", 5000), ("Carne mechada", "Shredded beef", 5500), ("Pescado", "Fish", 6000), ("Pargo", "Snapper", None)]),
  ("Nanku sándwich", "Nanku sandwich", "Cebolla caramelizada, queso mozzarella, brotes verdes y la proteína que elijas, con salsa de la casa.", "Caramelized onion, mozzarella, baby greens and your choice of protein, with house sauce.", [("Pollo", "Chicken", 4600), ("Carne mechada", "Shredded beef", 5000)]),
  ("Ensalada mediterránea", "Mediterranean salad", "Camarones dorados sobre brotes verdes, con tomate cherry, queso feta y fresa, aderezada con vinagreta.", "Seared shrimp on baby greens, with cherry tomato, feta and strawberry, dressed with vinaigrette.", 7500),
  ("Hamburguesa de la casa", "House burger", "Pan artesanal, torta de res de 175 g, queso, cebolla caramelizada, brotes verdes y pepinillos. Con papas fritas.", "Artisan bun, 175 g beef patty, cheese, caramelized onion, baby greens and pickles. Served with fries.", 7500),
 ]),
 ("entrantes", "Para picar", "To share", "Entrantes", "Starters", [
  ("Canasta de patacones", "Patacones basket", "Patacones rellenos de guacamole con atún y camarón.", "Patacones filled with guacamole, tuna and shrimp.", 5000),
  ("Nachos ticos", None, "Tortillas tostadas con frijoles molidos, natilla, pico de gallo, cheddar y carne mechada.", "Tortilla chips with refried beans, sour cream, pico de gallo, cheddar and shredded beef.", 5000),
  ("Nachos vegetarianos", "Vegetarian nachos", "Tortillas tostadas con frijoles molidos, natilla, pico de gallo y cheddar.", "Tortilla chips with refried beans, sour cream, pico de gallo and cheddar.", 4500),
  ("Guacamole", None, "Una porción de guacamole con tortillas.", "A serving of guacamole with tortilla chips.", 4500),
  ("Papas con cheddar", "Cheddar fries", "Papas fritas cubiertas de queso cheddar. Bacon extra por ₡1.000.", "Fries covered in cheddar. Add bacon for ₡1.000.", 3500),
  ("Tabla de mar", "Seafood board", "Camarones, calamar y dedos de pescado, con patacones.", "Shrimp, calamari and fish fingers, with patacones.", 5500),
 ]),
 ("panes", "Entre panes y tacos", "Sandwiches & tacos", "Todos los sándwiches se sirven con papas", "All sandwiches come with fries", [
  ("Sándwich de lomito", "Tenderloin sandwich", "Lomito gratinado con mozzarella, tocineta, cebolla caramelizada y verdes.", "Tenderloin with melted mozzarella, bacon, caramelized onion and greens.", 8000),
  ("Sándwich pollo miel", "Honey chicken sandwich", "Pechuga a la parrilla con hongos salteados al gorgonzola y mostaza miel.", "Grilled chicken breast with gorgonzola sautéed mushrooms and honey mustard.", 7500),
  ("Bagel tico", None, "Carne mechada o bacon, con mozzarella, aguacate y huevos.", "Shredded beef or bacon, with mozzarella, avocado and eggs.", 6000),
  ("Tacos de pollo", "Chicken tacos", "Pollo caramelizado, cebolla y gorgonzola, gratinados con mozzarella.", "Caramelized chicken, onion and gorgonzola, topped with melted mozzarella.", 6500),
  ("Tacos de carne mechada", "Shredded beef tacos", "Carne mechada salteada con vegetales, gratinados con mozzarella.", "Shredded beef sautéed with vegetables, topped with melted mozzarella.", 6500),
  ("Tacos de vegetales", "Veggie tacos", "Vegetales salteados con hongos, pico de gallo y queso.", "Sautéed vegetables with mushrooms, pico de gallo and cheese.", 6000),
 ]),
 ("bowls", "Bowls", None, "", "", [
  ("Poke bowl", None, "Arroz de sushi con fruta de temporada, aguacate, cebollino, cebolla morada, zanahoria y atún o salmón, a elección.", "Sushi rice with seasonal fruit, avocado, chives, red onion, carrot and your choice of tuna or salmon.", 8500),
  ("Teriyaki bowl", None, "Pollo salteado en salsa teriyaki sobre una cama de arroz y vegetales.", "Chicken sautéed in teriyaki sauce on a bed of rice and vegetables.", 7500),
  ("Capricho bowl", None, "Fajitas de pollo sobre una base verde, con parmesano, aguacate, tomate cherry, manzana y almendras, y aderezo de la casa.", "Chicken strips on greens, with parmesan, avocado, cherry tomato, apple and almonds, and house dressing.", 7500),
  ("Mediterranean bowl", None, "Camarones dorados sobre brotes verdes, con tomate cherry, queso feta y fresa, aderezado con vinagreta.", "Seared shrimp on baby greens, with cherry tomato, feta and strawberry, dressed with vinaigrette.", 7500),
 ]),
 ("especiales", "Especiales", "Specials", "Del mar y de la parrilla", "From the sea and the grill", [
  ("Pargo entero", "Whole snapper", "Pargo entero en salsa caribeña, con patacones y ensalada. De 250 g o de 450 g.", "Whole snapper in Caribbean sauce, with patacones and salad. 250 g or 450 g.", None),
  ("Ceviche", None, "De salmón, de atún o mixto, en leche de tigre, con patacones.", "Salmon, tuna or mixed, in leche de tigre, with patacones.", 8500),
  ("Arroz con camarones", "Shrimp rice", "Arroz con camarones al coco, con papas fritas o patacones y ensalada.", "Coconut shrimp rice, with fries or patacones and salad.", 6500),
  ("Salmón agridulce", "Sweet and sour salmon", "200 g de salmón en salsa de maracuyá, sobre puré de papa y vegetales.", "200 g of salmon in passion fruit sauce, over mashed potato and vegetables.", 10000),
  ("Fajitas de pescado", "Fish fajitas", "Con puré de papa o papas fritas.", "With mashed potato or fries.", 8500),
  ("Lomito", "Tenderloin", "200 g de lomito con la salsa que elijas (hongos, gorgonzola o chimichurri), con puré de papa o papas fritas y vegetales salteados.", "200 g of tenderloin with your choice of sauce (mushroom, gorgonzola or chimichurri), with mashed potato or fries and sautéed vegetables.", 10000),
  ("Churrasco", None, "300 g de churrasco con chimichurri argentino, con puré de papa o papas fritas.", "300 g of churrasco with Argentine chimichurri, with mashed potato or fries.", 9000),
  ("BBQ ribs", None, "350 g de costillas de cerdo en salsa barbacoa, con puré de papa o papas fritas.", "350 g of pork ribs in barbecue sauce, with mashed potato or fries.", 9000),
  ("Fajitas de pollo", "Chicken fajitas", "Con puré de papa o papas fritas. Una gran opción para los más peques.", "With mashed potato or fries. A great choice for the little ones.", 6500),
  ("Mar y tierra", "Surf and turf", "Lomito con camarones al ajillo, con puré de papa y vegetales.", "Tenderloin with garlic shrimp, with mashed potato and vegetables.", 13500),
  ("Pastas", "Pasta", "Spaghetti en salsa blanca o roja, con la proteína que elijas y queso parmesano.", "Spaghetti in white or red sauce, with your choice of protein and parmesan.", [("Pollo", "Chicken", 7000), ("Camarón", "Shrimp", 9000), ("Salmón", "Salmon", 10000)]),
  ("Tabla caribeña", "Caribbean board", "Dedos de pescado, camarones y pulpo, con patacones, pico de gallo, frijoles molidos y guacamole.", "Fish fingers, shrimp and octopus, with patacones, pico de gallo, refried beans and guacamole.", 20000),
  ("Tabla mar y tierra", "Surf and turf board", "Camarones, pargo y churrasco, con patacones, pico de gallo, frijoles molidos y guacamole.", "Shrimp, snapper and churrasco, with patacones, pico de gallo, refried beans and guacamole.", 25000),
 ]),
 ("sushi", "Sushi", None, "Solo los lunes, de 5 a 9 pm", "Mondays only, 5 to 9 pm", [
  ("Nanku roll", None, "Salmón, atún, surimi y queso Philadelphia.", "Salmon, tuna, surimi and Philadelphia cheese.", 8000),
  ("Irish roll", None, "Salmón tempura, surimi, queso Philadelphia y aguacate.", "Tempura salmon, surimi, Philadelphia cheese and avocado.", 8000),
  ("Futurama roll", None, "Pescado empanizado, dip de cangrejo, aguacate, pepino y queso Philadelphia.", "Breaded fish, crab dip, avocado, cucumber and Philadelphia cheese.", 8000),
  ("Buenos Aires roll", None, "Salmón, camarón, atún, queso Philadelphia y mango, con cobertura de aguacate.", "Salmon, shrimp, tuna, Philadelphia cheese and mango, topped with avocado.", 8000),
  ("Gyosas", "Gyoza", "Seis unidades.", "Six pieces.", [("Cerdo", "Pork", 3000), ("Camarón", "Shrimp", 3000), ("Veggie", None, 3000)]),
 ]),
 ("cafe", "Café y jugos", "Coffee & juices", "Sin alcohol · leche de almendras o de avena, + ₡300", "Alcohol-free · almond or oat milk, + ₡300", [
  ("Café", "Coffee", "", "", [("Espresso", None, 1000), ("Americano", None, 1200), ("Latte", None, 1500), ("Cappuccino", None, 1800), ("Mokaccino", None, 2000)]),
  ("Café frío", "Iced coffee", "El Coffebon es café con Nutella.", "The Coffebon is coffee with Nutella.", [("Café frío", "Iced coffee", 1500), ("Con leche", "With milk", 1800), ("Frappuccino", None, 2500), ("Coffebon", None, 2500)]),
  ("Smoothies", None, "Sandía, piña, papaya, mango, maracuyá, banana o fresa.", "Watermelon, pineapple, papaya, mango, passion fruit, banana or strawberry.", [("En agua, 1 fruta", "Water base, 1 fruit", 1600), ("En agua, 2 frutas", "Water base, 2 fruits", 2000), ("En leche, 1 fruta", "Milk base, 1 fruit", 2200), ("En leche, 2 frutas", "Milk base, 2 fruits", 2500)]),
  ("Limonadas", "Lemonades", "", "", [("Tradicional", "Classic", 2000), ("Menta y jengibre", "Mint and ginger", 2200), ("Maracuyá", "Passion fruit", 2200)]),
  ("Pastelería y postres", "Pastry & desserts", "", "", [("Brownie con helado", "Brownie with ice cream", 3500), ("Pie de limón", "Lime pie", 3500), ("Pie de maracuyá", "Passion fruit pie", 3500)]),
 ]),
 ("cocteles", "Cocteles", "Cocktails", "", "", [
  ("Chamán Pasión", None, "Ron Malibu, crema de coco, jugo de naranja y maracuyá.", "Malibu rum, coconut cream, orange juice and passion fruit.", 5000),
  ("Coco loco", None, "", "", 4500),
  ("Piña colada", None, "Ron, crema de coco y piña.", "Rum, coconut cream and pineapple.", 4500),
  ("Mojito", None, "Ron, soda, hierbabuena, limón y jarabe de azúcar.", "Rum, soda, mint, lime and sugar syrup.", 4500),
  ("Daiquiri", None, "Ron, sirope de azúcar y limón, de fresa o de maracuyá.", "Rum, sugar syrup and lime; strawberry or passion fruit.", 4500),
  ("Margarita", None, "Tequila, Cointreau, triple sec y jugo de limón.", "Tequila, Cointreau, triple sec and lime juice.", 4500),
  ("Caipirinha", None, "Cachaça, jugo de limón y azúcar.", "Cachaça, lime juice and sugar.", 4500),
  ("Aperol spritz", None, "Aperol, prosecco y cáscara de naranja.", "Aperol, prosecco and orange peel.", 4500),
  ("Negroni", None, "Ginebra, vermouth rosso, Campari y cáscara de naranja.", "Gin, vermouth rosso, Campari and orange peel.", 4500),
  ("Tom Collins", None, "Ginebra, soda, jugo de limón y jarabe de azúcar.", "Gin, soda, lemon juice and sugar syrup.", 4500),
  ("Moscow mule", None, "Ginger beer, vodka y limón.", "Ginger beer, vodka and lime.", 5000),
  ("Coffee martini", None, "Vodka, Kahlúa y café espresso.", "Vodka, Kahlúa and espresso.", 5000),
  ("Sangría", "Sangria", "Vino tinto o blanco con trozos de frutas.", "Red or white wine with pieces of fruit.", 4500),
  ("Mimosa", None, "Prosecco con jugo de naranja.", "Prosecco with orange juice.", 4500),
  ("Gin tónic", "Gin & tonic", "Ginebra con agua tónica.", "Gin with tonic water.", [("Tradicional", "Classic", 4000), ("De sabores", "Flavoured", 4500)]),
  ("Campeones del mundo", None, "Fernet Branca con Coca-Cola.", "Fernet Branca with Coca-Cola.", 5500),
  ("Guaro sour", None, "Cacique, limón, azúcar y granadina.", "Cacique, lime, sugar and grenadine.", 4000),
  ("Cuba libre", None, "Ron con Coca-Cola y jugo de limón.", "Rum with Coca-Cola and lime juice.", 4000),
  ("Screwdriver", None, "Vodka y jugo de naranja.", "Vodka and orange juice.", 4000),
  ("Tequila sunrise", None, "Tequila, granadina y jugo de naranja.", "Tequila, grenadine and orange juice.", 4000),
  ("Chiliguaro", None, "El shot auténtico costarricense.", "The authentic Costa Rican shot.", 1500),
 ]),
]

ASK = L("te lo confirmamos por WhatsApp", "we'll confirm it on WhatsApp")


def precio(p):
    return f'<b class="pr">{c(p)}</b>' if p else f'<b class="pr ask">{ASK}</b>'


def plato(it):
    es, en, des, den, p = it
    h = '<li class="plato">'
    if isinstance(p, list):
        h += f'<div class="pl-cab"><h4>{L(es, en)}</h4></div>'
        if des:
            h += f'<p>{L(des, den)}</p>'
        h += '<ul class="var">' + "".join(f'<li><span>{L(a, b)}</span>{precio(v)}</li>' for a, b, v in p) + '</ul>'
    else:
        h += f'<div class="pl-cab"><h4>{L(es, en)}</h4><i></i>{precio(p)}</div>'
        if des:
            h += f'<p>{L(des, den)}</p>'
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
