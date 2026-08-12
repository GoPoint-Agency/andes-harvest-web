#!/usr/bin/env python3
"""Generador estático del sitio andesharvest.com (migración desde Wix).

Uso:  python3 build.py
Genera todas las páginas HTML dentro de public/ a partir de los datos
en data/ (contenido extraído del sitio Wix original).
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(ROOT, "public")
DATA = os.path.join(ROOT, "data")

IMGMAP = json.load(open(os.path.join(DATA, "img_mapping.json")))


def I(frag):
    """Ruta local de una imagen a partir de un fragmento del media-id de Wix."""
    for k, v in IMGMAP.items():
        if frag in k:
            return "/assets/img/" + v
    raise KeyError(frag)


def src2local(src):
    """Convierte una URL de wixstatic a la ruta local del asset."""
    import re
    m = re.search(r"media/([A-Za-z0-9_]+~mv2\.[a-z]+)", src)
    if not m:
        raise ValueError(src)
    return "/assets/img/" + IMGMAP[m.group(1)]


# ---------------------------------------------------------------- URLs
U = {
    "home": "/", "company": "/copia-de-compañia-1/", "products": "/copia-de-productos/",
    "dist": "/copia-de-distribución-local/", "contact": "/contact-us/",
    "home_es": "/copia-de-home-2-0/", "company_es": "/copia-de-company-2-0/",
    "products_es": "/copia-de-products-2-0/", "dist_es": "/copia-de-distribution-2-0/",
    "contact_es": "/copia-de-contact-us-2-0/",
    # Registro de clientes. Ruta nueva y corta, pedida asi por Ricardo
    # (12-08-2026): "este formulario debe vivir en andesharvest.com/register".
    "register": "/register/", "register_es": "/registro/",
}

# El formulario manda los datos al sistema interno; el sitio es estatico y no
# los puede guardar solo.
API_REGISTRO = "https://cms.andesharvest.com/api/registro-cliente"

NAV = {
    "en": [("Home", U["home"], "home"), ("Company", U["company"], "company"),
           ("Products", U["products"], "products"), ("Distribution", U["dist"], "dist"),
           ("Contact us", U["contact"], "contact")],
    "es": [("Inicio", U["home_es"], "home"), ("Compañia", U["company_es"], "company"),
           ("Productos", U["products_es"], "products"), ("Distribución", U["dist_es"], "dist"),
           ("Contáctanos", U["contact_es"], "contact")],
}

FLAG_CL = "87d621986273"
FLAG_BO = "ae019ffe685f"
FLAG_AR = "d5f38d764358"
ENVELOPE = "951c02207c33"
LOGO = "55d16e581104"
CHECK = "74d60612a38b"


# ---------------------------------------------------------------- partials
def header(lang, active, en_url=None, es_url=None):
    en_url = en_url or U["home"]
    es_url = es_url or U["home_es"]
    en_cls = ' class="active"' if lang == "en" else ""
    es_cls = ' class="active"' if lang == "es" else ""
    items = []
    for label, url, key in NAV[lang]:
        cls = []
        if key == active:
            cls.append("active")
        if key in ("company", "dist"):
            cls.append("boxed")
        c = f' class="{" ".join(cls)}"' if cls else ""
        items.append(f'      <a href="{url}"{c}>{label}</a>')
    home_url = U["home"] if lang == "en" else U["home_es"]
    return f'''<header class="site-header">
  <div class="lang-bar"><a href="{en_url}"{en_cls}>ENGLISH</a><span class="sep">I</span><a href="{es_url}"{es_cls}>ESPAÑOL</a></div>
  <div class="header-row">
    <a class="logo" href="{home_url}"><img src="{I(LOGO)}" alt="Andes Harvest"></a>
    <nav class="main-nav">
{chr(10).join(items)}
    </nav>
  </div>
</header>'''


ADDR_EN = [
    ("Av. Del Valle 577 of 204, Huechuraba, Santiago, Chile<br>Phone: 56 2 2754 4100&nbsp;&nbsp;&nbsp;&nbsp;Fax: 56 2 2754 4199", FLAG_CL),
    ("C/Claveles 522 - Bo. Sirari - UV 58 Mz 42 Santa Cruz de la Sierra. Bolivia. Phone: +591 75020618", FLAG_BO),
    ("Av. Entre Ríos 736, 4400 Salta, Ciudad de Salta,<br>Salta, Argentina&nbsp;&nbsp;Phone: 54 9 387 766 6440", FLAG_AR),
]
ADDR_ES = [
    ("Av. Del Valle 577 of 204, Huechuraba, Santiago, Chile<br>Teléfono: 56 2 2754 4100&nbsp;&nbsp;&nbsp;&nbsp;Fax: 56 2 2754 4199", FLAG_CL),
    ("C/Claveles 522 - Bo. Sirari - UV 58 Mz 42 Santa Cruz de la Sierra. Bolivia. Teléfono: +591 75020618", FLAG_BO),
    ("Av. Entre Ríos 736, 4400 Salta, Ciudad de Salta,<br>Salta, Argentina&nbsp;&nbsp;Teléfono: 54 9 387 766 6440", FLAG_AR),
]


def footer(lang):
    if lang == "en":
        heads = ("Locations", "Company", "Contact")
        links = [("Home", U["home"]), ("Company", U["company"]), ("Products", U["products"]),
                 ("Local Distribution", U["dist"]), ("Contact us", U["contact"])]
        addrs = ADDR_EN
    else:
        heads = ("Locaciones", "Compañia", "Contacto")
        links = [("Inicio", U["home_es"]), ("Compañia", U["company_es"]), ("Productos", U["products_es"]),
                 ("Distribución Local", U["dist_es"]), ("Contáctanos", U["contact_es"])]
        addrs = ADDR_ES
    locs = "\n".join(
        f'      <div class="loc"><img src="{I(fl)}" alt=""><p>{txt}</p></div>' for txt, fl in addrs)
    lnks = "\n".join(f'      <a href="{u}">{t}</a>' for t, u in links)
    return f'''<footer class="site-footer">
  <div class="container footer-cols">
    <div class="f-locations">
      <h4>{heads[0]}</h4>
{locs}
    </div>
    <div class="f-links">
      <h4>{heads[1]}</h4>
{lnks}
    </div>
    <div class="f-contact">
      <h4>{heads[2]}</h4>
      <div class="mail"><img src="{I(ENVELOPE)}" alt=""><a href="mailto:sales@andesharvest.com">sales@andesharvest.com</a></div>
    </div>
  </div>
</footer>
<div class="page-tail"></div>'''


def contact_block(title, *, gray_title=False, gray_bg=False, btn="Send email",
                  success="¡Gracias! Mensaje enviado.", msg_ph="Message", form=True):
    tcls = "contact-title light" if gray_title else "contact-title"
    scls = "contact-section gray" if gray_bg else "contact-section"
    form_html = f'''
    <form class="contact-form" action="#" method="post">
      <input type="text" name="name" placeholder="Name *" required>
      <input type="email" name="email" placeholder="Email *" required>
      <input type="text" name="subject" placeholder="Subject">
      <textarea name="message" placeholder="{msg_ph}"></textarea>
      <div class="send-row"><span class="form-note">{success}</span><button type="submit">{btn}</button></div>
    </form>''' if form else ""
    return f'''<section class="{scls}">
  <div class="container">
    <h2 class="{tcls}">{title}</h2>{form_html}
  </div>
</section>'''


def page(title, body, lang="en", desc=""):
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="/assets/fonts/fonts.css">
<link rel="stylesheet" href="/assets/css/style.css">
</head>
<body>
<div class="page">
{body}
</div>
<script src="/assets/js/form.js"></script>
</body>
</html>'''


def write(path, html):
    """path relativo tipo '/' o '/contact-us/'."""
    d = os.path.join(PUB, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(html)
    print("✓", path)


# ---------------------------------------------------------------- HOME
def build_home(lang):
    en = lang == "en"
    hero_h1 = ("Growers, processors and exporters of different seeds, grains, fruits, nuts and pulses"
               if en else
               "Agricultores, procesadores y exportadores de diferentes semillas, granos, frutas, nueces y legumbres")
    contact_btn = "Contact us" if en else "Contáctanos"
    cards = [
        {"imgs": [(I("4b65beb02c9e"), 215)],
         "title": "Seeds, Grains<br>and Pulses" if en else "Semillas, granos y legumbres",
         "body": "Sesame seed / Chia seed /Alubia Beans/ Dark Red Kidney Beans/ Green Mung Beans/Black Beans/Light Red Kidney Beans/Cranberry Beans/Chickpeas/Popping Corn.",
         "link": "Read More &gt;" if en else "Leer más &gt;"},
        {"imgs": [(I("7c2ff45b6e17"), 137), (I("06f62081c40d"), 137)],
         "title": "Fruits<br>&amp; Nuts" if en else "Frutos<br>Secos",
         "body": ("Inshell Wallnuts: Varieties Serr and Chandler/ Shelled Wallnuts: Hand Cracked/Machine Cracked. Almond Kernels."
                  if en else "Nuez con Cáscara, Nuez (mitades, cuartos y cuartillos) , Almendras."),
         "link": "Read more &gt;" if en else "Leer más &gt;"},
        {"imgs": [(I("931631d3977e"), 183)],
         "title": "Oils<br>&amp; Flours" if en else "Aceites<br>&amp; Harinas",
         "body": ("Toasted sesame seed oil/Sesame seed oil /<br>Chia seed flour/Sesame seed flour/"
                  if en else "Aceite de Sésamo Tostado, Aceite de Chía, Harina de Garbanzo, Harina de Linaza, Harina de Chia."),
         "link": "Read More &gt;" if en else "Leer más &gt;"},
    ]
    products_url = U["products"] if en else U["products_es"]
    cards_html = ""
    for c in cards:
        imgs = "".join(f'<img src="{s}" style="width:{w}px;height:{w if w!=215 else 183}px">' for s, w in c["imgs"])
        cards_html += f'''
      <div class="card">
        <div class="card-imgs">{imgs}</div>
        <h3>{c["title"]}</h3>
        <p>{c["body"]}</p>
        <a class="read-more" href="{products_url}">{c["link"]}</a>
      </div>'''

    dist_p = ("Andes Harvest has a distribution operation for the Chilean market. Taking advantage not only of the strong connection to its own farms and different well-known suppliers all around the world but also to its knowledge to maintain the highest possible quality standard is that this operation has been implemented successfully."
              if en else
              "Andes Harvest tiene una operación de distribución para el mercado chileno. Aprovechando no solo la fuerte conexión que la empresa mantiene con sus campos y los proveedores ya conocidos en todo el mundo, sino también con su conocimiento del negocio y de los estándares de calidad, es que esta operación se ha implementado con éxito.")
    dist_p2 = ("The following products are currently among the goods which could be bought from us:"
               if en else "Los siguientes productos se pueden encontrar:")
    dist_items = (["Seeds &amp; Grains", "Beans", "Oils", "Flour", "Fruits and Nuts"] if en
                  else ["Semillas &amp; Granos", "Frijoles", "Aceites", "Harinas", "Frutos secos"])
    dist_url = U["dist"] if en else U["dist_es"]

    why = [
        (I("8342951f2191"), "Supply" if en else "Abastecimiento",
         ("Growers, processors and exporters:<br>70.000 has (173.000 acres)<br>Wide variety of grains and seeds<br>3 farming areas:<br>Chile, Bolivia and Argentina"
          if en else
          "Growers, processors and exporters:<br>70.000 has (173.000 acres)<br>Amplia gama de productos<br>3 zonas de cultivo:<br>Chile, Bolivia and Argentina")),
        (I("ec949d072590"), "Quality" if en else "Calidad",
         "Certificates:<br>HACCP / ISO 22.000 / Organic USDA / Organic EU / Kosher /GMP / NOVEL FOODS / BRC"),
        (I("02245b8018d8"), "Worldwide" if en else "A todo el mundo",
         ("We ship the product<br>to the five continents." if en else "Exportamos nuestros productos<br>a los 5 continentes.")),
    ]
    why_html = "".join(f'''
      <div class="col"><img src="{s}" alt=""><h3>{t}</h3><p>{b}</p></div>''' for s, t, b in why)
    company_url = U["company"] if en else U["company_es"]

    contact = contact_block(
        "Do you want to know more about our service and products? Contact us") if en else contact_block(
        "¿Quieres saber más de nuestros productos y servicios? Contáctanos", form=False)

    body = f'''{header(lang, "home", U["home"], U["home_es"])}
<section class="hero">
  <img class="hero-bg" src="{I("82649fcbe34c")}" alt="">
  <div class="container hero-inner">
    <h1{"" if en else ' class="es"'}>{hero_h1}</h1>
    <a class="btn-olive" href="{U["contact"]}">{contact_btn}</a>
  </div>
</section>
<section class="export">
  <div class="container">
    <h2 class="section-title">{"Products for Export" if en else "Productos para exportación"}</h2>
    <div class="cards-3">{cards_html}
    </div>
    <a class="btn-cta" href="{products_url}">{"Read more about our products" if en else "Leer más sobre productos"}</a>
  </div>
</section>
<section class="band-mint">
  <div class="container">
    <h2 class="section-title">{"Local Distribution" if en else "Distribución Local"}</h2>
    <img class="icon" src="{I("4579174cb072")}" alt="">
    <p>{dist_p}</p>
    <p>{dist_p2}</p>
    <ul>
{"".join(f"      <li>{it}</li>{chr(10)}" for it in dist_items)}    </ul>
    <a class="btn-cta" href="{dist_url}">{"Read more local distribution" if en else "Leer más sobre distribución local"}</a>
  </div>
</section>
<section class="band-why">
  <div class="container">
    <h2 class="section-title">{"Why Choose Andes Harvest?" if en else "¿Por qué elegir Andes Harvest?"}</h2>
    <div class="cols">{why_html}
    </div>
    <a class="btn-cta" href="{company_url}">{"Read more about company" if en else "Leer más sobre nosotros"}</a>
  </div>
</section>
{contact}
{footer(lang)}'''
    title = "Home 2.0 | andesharvest" if en else "Inicio 2.0 | andesharvest"
    write(U["home"] if en else U["home_es"],
          page(title, body, lang, "Growers, processors and exporters of seeds, grains, fruits, nuts and pulses"))


# ---------------------------------------------------------------- COMPANY
CO_EN_PARAS = [
    "Andes Harvest is involved in every stage of the process from the farm until the goods are delivered to the customers. With an active operation in Argentina, Bolivia and Chile, Andes Harvest is able to provide a wide range of agricultural items ranging from seeds, grains, pulses, fruits, nuts and oils.",
    "For the grain, seeds and pulses operation, Andes Harvest has a solid experience growing them. Our farming division has been growing products for over 50 years in two main growing areas, Santa Cruz in Bolivia and Salta in Argentina. All together there is a surface of 70,000 ha sowed every year. For the fruits and nuts division, Andes Harvest carries out a partnership agreement with few-large growing partners to assure direct supply from the farm and the best possible quality to the market. In addition, Andes Harvest supplies all these agricultural items and other food ingredients to the Chilean industry as a local distributor.",
    "Andes harvest’s carries on a strict agricultural program with two objectives: supply stability and raw-material’s quality. Supply stability is very important to honor our commitments. Through this, Andes Harvest keeps delivering its contracts even though there are unfavorable climatic or agricultural conditions in either of these countries. Raw material quality is the base to provide a good and safe final product.",
    "Our work from the farms is framed under our Integrated Quality Management system, where we control pre and post-harvest activities, where we also are validating the preparation, processing and the packing of the product under a HACCP (Hazard Analysis Critical Control Points) program in accordance with the current GMP’s (Good Manufacturing Practices), BRC or FSSC22.000 depending on the processing site keeping full traceability of the product and under sanitary conditions to assure a comprehensive product definitions (clean, consistent and safe).",
    "The company has a strong commitment to Innovation, with the capabilities to deliver its products all over the world and meeting the highest quality standards required by the Food Industry.",
    "&nbsp;Andes Harvest's vertical-integrated strategy not only helps to control the quality throughout the entire process, but also provides a strong supply position with competitive pricing to its customers.",
]
CO_ES_PARAS = [
    "Andes Harvest participa en todas las etapas del proceso desde el campo hasta que la mercadería se entrega a sus clientes. Con operaciones activas en Argentina, Bolivia y Chile, Andes Harvest puede suministrar una amplia gama de productos agrícolas que van desde semillas, granos, legumbres, frutas, frutos secos y aceites.",
    "Para la operación de granos, semillas y legumbres, Andes Harvest tiene una sólida experiencia en su cultivo. Nuestra división agrícola ha estado en el rubro por más por más de 50 años con cultivos en dos principales zonas, Santa Cruz en Bolivia y Salta en Argentina. En total hay una superficie disponible que se cultiva año a año alrededor de 70.000ha. Para la división de frutos secos, Andes Harvest tiene acuerdos con grandes socios productores para así asegurar el suministro directo desde campo y la mejor calidad al mercado. Además, Andes Harvest mantiene una operación de distribución de diferentes productos alimenticios para el mercado chileno.",
    "Andes Harvest lleva a cabo un estricto programa agrícola con dos objetivos: El primero es la <strong>estabilidad en el suministro</strong> y el segundo la obtención de una buena <strong>calidad del producto</strong> que posteriormente se transforma en la materia prima de nuestro proceso agroindustrial.",
    "La estabilidad de suministro es muy importante para honrar nuestros compromisos. Andes Harvest, con sus tres zonas de cultivo es capaz de cumplir contratos a pesar de que se den condiciones agrícolas desfavorables. Por otra parte, la calidad de la materia prima es la base para proporcionar un producto final seguro y de excelencia.",
    "Nuestro trabajo en campo se enmarca dentro de nuestro sistema de <strong>Gestión Integral de Calidad</strong> donde coordinamos y controlamos, las actividades previas y posteriores a la cosecha. En este mismo sistema, también validamos la preparación, el proceso y embalaje del producto a través de un programa de control bajo norma HACCP (Hazard Analysis Critical Control Points) en concordancia con GMP (Good Manufacturing Practices), BRC o FSSC22.000 dependiendo de la planta de proceso, manteniendo registros que aseguran <strong>trazabilidad</strong> completa del producto, así también como las condiciones sanitarias para que globalmente se asegure productos de calidad integral (limpios, consistentes y seguros).",
    "La compañía tiene un fuerte compromiso con la <strong>innovación</strong> , con capacidad para ofrecer sus productos a todo el mundo, cumplimiento de los más altos estándares de calidad requeridos por la industria alimentaria.",
    "Andes Harvest está <strong>integrada verticalmente</strong> proporcionando no sólo alternativas competitivas a sus usuarios, sino también que controla el proceso desde la siembra hasta la entrega del producto final a nuestros clientes.",
]


def build_company(lang):
    en = lang == "en"
    cols = [
        (I("8342951f2191"), "Supply" if en else "Suministro",
         (["Vertical Integrated Company: Growers, Processors and Exporters", "50 years of experience",
           "&nbsp;70.000 has (173.000 acres)", "Farming areas: Argentina, Bolivia and Chile"] if en else
          ["Compañía Vertical Integrada: Productores, Procesadores y exportadores", "50 años de experiencia",
           "70.000 has (173.000 acres)", "3 áreas de cultivo: Argentina, Bolivia and Chile"])),
        (I("ec949d072590"), "Quality" if en else "Calidad",
         (["Integrated quality management system", "HACCP, FSSC 22.000, BRC, and Kosher certified.",
           "Novel Foods approved", "Full Traceability"] if en else
          ["Sistema de gestión de calidad integrado", "HACCP, FSSC 22.000, BRC, and Kosher certified.",
           "Novel Foods Aprobados", "Full Trazabilidad"])),
        (I("02245b8018d8"), "Worldwide" if en else "En todo el mundo",
         (["We ship the product to the five continents"] if en else
          ["Enviamos el producto a los cinco continentes"])),
    ]
    cols_html = ""
    for icon, t, items in cols:
        lis = "".join(f'<li><img src="{I(CHECK)}" alt=""><span>{x}</span></li>' for x in items)
        cols_html += f'''
      <div class="col"><img class="badge" src="{icon}" alt=""><h3>{t}</h3><ul>{lis}</ul></div>'''
    paras = CO_EN_PARAS if en else CO_ES_PARAS
    paras_html = "\n".join(f"    <p>{p}</p>" for p in paras)
    contact = contact_block(
        "Do you want to know more about our products and services? Contact us",
        gray_title=True, gray_bg=True, btn="Send") if en else ""
    body = f'''{header(lang, "company", U["company"], U["company_es"])}
<section class="photo-hero" style="height:356px">
  <img src="{I("b82c0dd65ba5")}" alt="">
  <div class="caption">{"Company" if en else "Compañia"}</div>
</section>
<section class="company-icons">
  <div class="container">
    <div class="cols">{cols_html}
    </div>
    <a class="btn-outline" href="#company-text">{"Read more +" if en else "Leer más +"}</a>
  </div>
</section>
<section class="company-text" id="company-text">
  <div class="container">
    <h2>{"Company" if en else "Compañía"}</h2>
{paras_html}
  </div>
</section>
{contact}
{footer(lang)}'''
    title = "Company 2.0 | andesharvest" if en else "Compañia 2.0 | andesharvest"
    write(U["company"] if en else U["company_es"], page(title, body, lang))


# ---------------------------------------------------------------- PRODUCTS (listado)
def build_products(lang):
    en = lang == "en"
    data = json.load(open(os.path.join(DATA, "listing_parsed.json")))
    key = "copia-de-productos" if en else "copia-de-products-2-0"
    d = data[key]
    # ordenar por filas visuales (las y de una misma fila varían unos pocos px)
    cards = sorted(d["cards"], key=lambda c: c["y"])
    row_id, last_y = 0, None
    for c in cards:
        if last_y is not None and c["y"] - last_y > 60:
            row_id += 1
        c["_row"], last_y = row_id, c["y"]
    cards = sorted(cards, key=lambda c: (c["_row"], c["x"]))
    left = [c for c in cards if c["x"] < 760]
    right = [c for c in cards if c["x"] >= 760]
    secs = {s["text"]: s for s in d["sections"]}
    sec_names = list(secs.keys())  # [seeds, fruits, oils]

    def card_html(c):
        href = c["href"].rstrip("/") + "/"
        img = src2local(c["img"])
        return f'''        <div class="pcard"><img src="{img}" alt="{c["name"]}"><h4>{c["name"]}</h4><a href="{href}">{c["link_text"].replace(">", "&gt;")}</a></div>'''

    left_html = "\n".join(card_html(c) for c in left)
    fruits = [c for c in right if c["y"] < 900]
    oils = [c for c in right if c["y"] >= 900]
    fruits_html = "\n".join(card_html(c) for c in fruits)
    oils_html = "\n".join(card_html(c) for c in oils)

    hero_t = "Products<br>for Export" if en else "Productos<br>para Exportación"
    hero_s = ("We provide healthy and highly<br>nutritious products to the world" if en
              else "Proveemos al mundo productos<br>saludables y altamente nutritivos")
    contact = contact_block(
        "Do you want to know more about our service and products? Contact us") if en else contact_block(
        "¿Quieres saber más de nuestros productos y servicios? Contáctanos", form=False)
    body = f'''{header(lang, "products", U["products"], U["products_es"])}
<section class="products-hero">
  <img class="hero-bg" src="{I("9e3ec9d941b9")}" alt="">
  <div class="container hero-inner">
    <h1>{hero_t}</h1>
    <p>{hero_s}</p>
  </div>
</section>
<section class="products-grid-zone">
  <div class="container products-layout">
    <div class="main-grid">
      <h2 class="pg-title">{sec_names[0]}</h2>
      <div class="grid-cards g4">
{left_html}
      </div>
    </div>
    <div class="side">
      <h2 class="pg-title">{sec_names[1]}</h2>
      <div class="grid-cards g2">
{fruits_html}
      </div>
      <h2 class="pg-title">{sec_names[2]}</h2>
      <div class="grid-cards g2">
{oils_html}
      </div>
    </div>
  </div>
</section>
{contact}
{footer(lang)}'''
    title = "Products 2.0 | andesharvest" if en else "Productos 2.0 | andesharvest"
    write(U["products"] if en else U["products_es"], page(title, body, lang))


# ---------------------------------------------------------------- DISTRIBUTION
DIST_COLS_EN = [
    ("Seeds &amp; Grains", ["thumb-seeds-pair.png"],
     ["Sesame seed", "Unhulled sesame seed", "Linseed", "Chia seed", "Quinoa", "Blue Poppy Seed",
      "Sunflower Seed", "Pumpkin seed", "Millet", "Popcorn", "Black Sesame Seed"]),
    ("Beans", ["thumb-beans.png"],
     ["Black Beans", "Alubia Beans (White Beans)", "Chickpeas"]),
    ("Fruits and Nuts", ["thumb-walnuts.png", "thumb-almonds.png"],
     ["Inshell Walnuts", "Walnut and Almonds Kernels", "Peanuts", "Pistacho", "Cashew nuts"]),
    ("Oils", ["thumb-oil.png"],
     ["Toasted sesame seed Oil", "Chia seed oil"]),
    ("Flour", ["thumb-flour.png"],
     ["Chickpea flour", "Linseed flour", "Chia flour"]),
]
DIST_COLS_ES = [
    ("Semillas y Granos", ["thumb-seeds-pair.png"],
     ["Sésamo integral", "Sésamo pelado", "Linaza", "Chía", "Quinua", "Amapola", "Maravilla",
      "Calabaza", "Mijo", "Maíz Curagua"]),
    ("Porotos", ["thumb-beans.png"],
     ["Porotos negros", "Porotos blancos - Alubia", "Garbanzos"]),
    ("Frutos secos", ["thumb-walnuts.png", "thumb-almonds.png"],
     ["Nuez con cáscara", "Nuez (mitades, cuartos y cuartillos)", "Almendras"]),
    ("Aceites", ["thumb-oil.png"],
     ["Aceite de SésamoTostado", "Aceite de Chía"]),
    ("Harina", ["thumb-flour.png"],
     ["Harina de Garbanzo", "Harina de Linaza", "Harina de Chía"]),
]


def build_dist(lang):
    en = lang == "en"
    lead = ("Andes Harvest has a distribution operation for the Chilean market. Taking advantage not only of the strong connection to its own farms and different well-known suppliers all around the world but also to its knowledge to maintain the highest possible quality standard is that this operation has been implemented successfully."
            if en else
            "Andes Harvest tiene una operación de distribución para el mercado chileno. Aprovechando no solo la fuerte conexión que la empresa mantiene con sus campos y los proveedores ya conocidos en todo el mundo, sino también con su conocimiento del negocio y de los estándares de calidad, es que esta operación se ha implementado con éxito.")
    intro = ("The following products are currently among the goods which could be bought from us:" if en
             else "Los siguientes productos se pueden encontrar:")
    cols = DIST_COLS_EN if en else DIST_COLS_ES
    cols_html = ""
    for title, thumbs, items in cols:
        th = "".join(f'<img src="/assets/img/{t}" alt="">' for t in thumbs)
        lis = "".join(f'<li><img src="{I(CHECK)}" alt=""><span>{x}</span></li>' for x in items)
        cols_html += f'''
      <div class="dist-col">
        <div class="thumbs">{th}</div>
        <h3>{title}</h3>
        <ul>{lis}</ul>
      </div>'''
    contact = contact_block(
        "Do you want to know more about our service and products? Contact us") if en else ""
    body = f'''{header(lang, "dist", U["dist"], U["dist_es"])}
<section class="dist-hero">
  <div class="container">
    <div class="row">
      <div>
        <h1>{"Local Distribution" if en else "Distribución local"}</h1>
        <p class="lead">{lead}</p>
      </div>
      <img class="icon" src="{I("4579174cb072")}" alt="">
    </div>
    <p class="dist-intro">{intro}</p>
    <div class="dist-cols">{cols_html}
    </div>
  </div>
</section>
{contact}
{footer(lang)}'''
    title = "Distribution 2.0 | andesharvest" if en else "Distribución 2.0 | andesharvest"
    write(U["dist"] if en else U["dist_es"], page(title, body, lang))


# ---------------------------------------------------------------- CONTACT
def build_contact(lang):
    en = lang == "en"
    # La página de contacto ES del sitio original usa el nav EN y el hero EN;
    # solo cambian el footer y el idioma activo del selector.
    contact = contact_block(
        "¿Do you want to know more about our service and products? Contact us",
        gray_title=True, btn="Send", success="¡Bien! Mensaje recibido", msg_ph="message",
        form=en)
    body = f'''{header("en", "contact", U["contact"], U["contact_es"]) if en else header_contact_es()}
<section class="photo-hero" style="height:275px">
  <img src="{I("fb1c7d23d84a")}" alt="">
  <div class="caption spaced">CONTACT US</div>
</section>
{contact}
{footer(lang)}'''
    title = "Contact us 2.0 | andesharvest" if en else "Contacto 2.0 | andesharvest"
    write(U["contact"] if en else U["contact_es"], page(title, body, lang))


def header_contact_es():
    """La página Contacto ES original muestra el nav en inglés con ESPAÑOL sin activar."""
    h = header("en", "contact", U["contact"], U["contact_es"])
    return h.replace('<a href="/contact-us/" class="active">Contact us</a>',
                     f'<a href="{U["contact_es"]}" class="active">Contact us</a>')


# ---------------------------------------------------------------- PRODUCT DETAIL
def build_product_pages():
    path = os.path.join(DATA, "products.json")
    if not os.path.exists(path):
        print("… data/products.json no existe aún — se omiten fichas de producto")
        return
    products = json.load(open(path))
    for p in products:
        build_product(p)


def build_product(p):
    lang = p["lang"]
    en = lang == "en"
    back_txt = "&lt; Back to Products" if en else "&lt; Volver a productos"
    back_url = (U["products"] if en else U["products_es"])
    secs_html = ""
    for s in p["sections"]:
        if s.get("heading"):
            secs_html += f'    <h6>{s["heading"]}</h6>\n'
        pcls = ' class="green"' if s.get("green") else ""
        for para in s.get("paras", []):
            secs_html += f'    <p{pcls}>{para}</p>\n'
        if s.get("imgs"):
            ims = "".join(f'<img src="{i["src"]}" style="max-width:{i["w"]}px">' for i in s["imgs"])
            secs_html += f'    <div class="imgrow">{ims}</div>\n'
    links_html = ""
    for l in p.get("links", []):
        cls = "green-link" if l.get("green") else "u-link"
        links_html += f'    <a class="{cls}" href="{l["href"]}">{l["text"]}</a><br>\n'
    table_html = ""
    if p.get("table"):
        rows = ""
        for comp, bullets in p["table"]["rows"]:
            lis = "".join(f"<li>{b}</li>" for b in bullets)
            rows += f'      <tr><td class="comp">{comp}</td><td><ul>{lis}</ul></td></tr>\n'
        table_html = f'''
  <div class="benefits">
    <h5>{p["table"]["title"]}</h5>
    <table>
      <tr><th style="width:150px">{"COMPONENT" if en else "COMPONENTE"}</th><th>{"BENEFITS" if en else "BENEFICIOS"}</th></tr>
{rows}    </table>
  </div>'''
    banner_html = ""
    if p.get("banner"):
        cap = f'<div class="cap">{p["banner_cap"]}</div>' if p.get("banner_cap") else ""
        banner_html = f'''
  <div class="product-banner"><img src="{p["banner"]}" alt="{p.get("banner_cap") or p["name"]}">{cap}</div>'''
    side_btn = "\n    ".join(
        f'<a class="btn-side{"" if b.get("active") else " secondary"}" href="{b["href"]}">{b["text"]}</a>'
        for b in p.get("side_btns", []))
    body = f'''<div class="product-page">
  <aside class="product-side">
    <a class="back" href="{back_url}">{back_txt}</a>
    <h1>{p["side_title"]}</h1>
    {side_btn}
  </aside>
  <main class="product-main">{banner_html}
  <div class="product-body">
{secs_html}{links_html}{table_html}
  </div>
  </main>
</div>
{footer(lang)}'''
    write("/" + p["slug"] + "/", page(p["title"], body, lang))



# ---------------------------------------------------------------- REGISTER
# Campos: (name, etiqueta EN, etiqueta ES, pista EN, pista ES, obligatorio)
REG_CAMPOS = [
    ("empresa", "Company name", "Nombre de la empresa",
     "As you would like it to appear on our documents.",
     "Como quieres que aparezca en nuestros documentos.", True),
    ("razon_social", "Registered legal name", "Razón social",
     "The full name on your incorporation documents, if different from above.",
     "El nombre completo de la escritura, si es distinto del anterior.", False),
    ("vat_tax_id", "Tax ID / VAT number", "Identificación fiscal",
     "VAT, EIN, TRN, RFC, ABN, RUT — whichever applies in your country.",
     "VAT, EIN, TRN, RFC, ABN, RUT — el que corresponda en tu país.", False),
    ("direccion", "Registered address", "Dirección", "Street and number.", "Calle y número.", False),
]
REG_COLS = [
    ("ciudad", "City", "Ciudad"),
    ("codigo_postal", "Postal code", "Código postal"),
    ("pais", "Country", "País"),
]
REG_CONTACTO = [
    ("contacto", "Your name", "Tu nombre", "text"),
    ("email", "Your email", "Tu correo", "email"),
    ("telefono", "Phone", "Teléfono", "text"),
]


def build_register(lang):
    en = lang == "en"

    def campo(name, lbl, hint, tipo="text", req=False):
        estrella = ' <span class="req">*</span>' if req else ""
        pista = f'<span class="hint">{hint}</span>' if hint else ""
        return (f'      <label><span class="lbl">{lbl}{estrella}</span>'
                f'<input type="{tipo}" name="{name}"{" required" if req else ""}>{pista}</label>')

    filas = [campo(n, (le if en else ls), (he if en else hs), "text", req)
             for n, le, ls, he, hs, req in REG_CAMPOS]

    cols = "\n".join(f'        <label><span class="lbl">{le if en else ls}</span>'
                      f'<input type="text" name="{n}"></label>' for n, le, ls in REG_COLS)
    filas.append(f'      <div class="cols">\n{cols}\n      </div>')

    filas += [campo(n, (le if en else ls), "", tipo) for n, le, ls, tipo in REG_CONTACTO]

    notas_lbl = "Anything we should know" if en else "Algo que debamos saber"
    notas_hint = ("Optional. For example, if invoices go to a different company."
                  if en else "Opcional. Por ejemplo, si las facturas van a otra empresa.")
    filas.append(f'      <label><span class="lbl">{notas_lbl}</span>'
                 f'<textarea name="notas"></textarea><span class="hint">{notas_hint}</span></label>')

    captcha_lbl = ("To confirm you are not a robot" if en
                   else "Para confirmar que no eres un robot")
    intro = ("Are you already working with us, or would you like to? Send us your company "
             "details and we will keep our records up to date. We use them only to issue "
             "your invoices and shipping documents."
             if en else
             "¿Ya trabajas con nosotros o te gustaría hacerlo? Envíanos los datos de tu "
             "empresa y mantendremos nuestros registros al día. Los usamos solo para emitir "
             "tus facturas y documentos de embarque.")
    gracias_t = "Thank you — we have your details." if en else "Gracias, recibimos tus datos."
    gracias_p = ("Our team will review them and update our records. You do not need to do "
                 "anything else." if en else
                 "Nuestro equipo los va a revisar y actualizar nuestros registros. No tienes "
                 "que hacer nada más.")
    titulo = "Customer registration" if en else "Registro de clientes"

    body = f'''{header(lang, None, U["register"], U["register_es"])}
<section class="contact-section">
  <div class="container">
    <h2 class="contact-title">{titulo}</h2>
    <p class="contact-title light" style="font-size:17px;margin-bottom:28px">{intro}</p>

    <div class="register-done">
      <h3 class="contact-title" style="font-size:22px">{gracias_t}</h3>
      <p class="contact-title light" style="font-size:16px">{gracias_p}</p>
    </div>

    <form class="register-form" data-api="{API_REGISTRO}" data-lang="{lang}" novalidate>
      <p class="aviso"></p>
{chr(10).join(filas)}
      <label class="hp"><span>Do not fill this in</span><input type="text" name="website" tabindex="-1" autocomplete="off"></label>
      <div class="captcha">
        <span class="lbl">{captcha_lbl}: <span class="captcha-pregunta">…</span></span>
        <input type="text" name="captcha_respuesta" inputmode="numeric" autocomplete="off" required>
        <input type="hidden" name="captcha_token">
      </div>
      <div class="send-row"><button type="submit">{"Send" if en else "Enviar"}</button></div>
    </form>
  </div>
</section>
{footer(lang)}
<script src="/assets/js/register.js"></script>'''

    title = ("Customer registration | andesharvest" if en
             else "Registro de clientes | andesharvest")
    desc = ("Send us your company details so we can keep our records up to date."
            if en else "Envíanos los datos de tu empresa para mantener nuestros registros al día.")
    write(U["register"] if en else U["register_es"], page(title, body, lang, desc))


# ---------------------------------------------------------------- main
if __name__ == "__main__":
    for lang in ("en", "es"):
        build_home(lang)
        build_company(lang)
        build_products(lang)
        build_dist(lang)
        build_contact(lang)
        build_register(lang)
    build_product_pages()
    print("Listo.")
