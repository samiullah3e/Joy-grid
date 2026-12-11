import json, os, html, shutil, datetime, re
from pathlib import Path

E = html.escape
data = json.load(open("games.json", encoding="utf-8"))
S, G = data["site"], data["games"]
ICON = data.get("category_icons", {})
OUT = "site"
TODAY = datetime.date.today().isoformat()
BASE = os.environ.get("SITE_BASE_URL", S["domain"]).rstrip("/")

os.makedirs(OUT + "/games", exist_ok=True)
os.makedirs(OUT + "/category", exist_ok=True)
shutil.copy("style.css", OUT)
shutil.copy("app.js", OUT)
if os.path.isdir("assets"):
    shutil.copytree("assets", os.path.join(OUT, "assets"), dirs_exist_ok=True)

CATS = {}
for g in G:
    CATS.setdefault(g["category"], []).append(g)
slug = lambda s: s.lower().replace(" ", "-")

LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false">'
        '<rect x="4" y="4" width="40" height="40" rx="13" fill="#c9f267"/>'
        '<path d="M12 12h10v10H12zM26 12h10v10H26zM12 26h10v10H12z" fill="#151710"/>'
        '<path d="M26 26h10v10H26z" fill="#ff744d"/></svg>')

CATEGORY_ES = {"Action": "Acción", "Puzzle": "Rompecabezas", "Racing": "Carreras", "Kids": "Infantil", "Sports": "Deportes"}


def head(title, desc, path, p, ld=None):
    desc = " ".join(desc.split())
    if len(desc) > 160:
        desc = desc[:159].rsplit(" ", 1)[0].rstrip(".,;:") + "…"
    url = BASE + "/" + path
    ldj = "".join('<script type="application/ld+json">' + json.dumps(x) + "</script>" for x in (ld or []))
    return (f'<!doctype html><html lang="{S["lang"]}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{E(title)}</title><meta name="description" content="{E(desc)}">'
            f'<meta name="robots" content="index,follow"><link rel="canonical" href="{url}">'
            f'<meta property="og:title" content="{E(title)}">'
            f'<meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website">'
            f'<meta property="og:url" content="{url}"><meta name="theme-color" content="#101410">'
            f'<meta name="twitter:card" content="summary"><meta name="twitter:title" content="{E(title)}">'
            f'<meta name="twitter:description" content="{E(desc)}">'
            f'<link rel="stylesheet" href="{p}style.css">{ldj}</head><body>')


def header(p, current="index.html"):
    nav = "".join(f'<a href="{p}category/{slug(c)}.html">{E(CATEGORY_ES.get(c, c))}</a>' for c in CATS)
    return (f'<header class="top"><a class="logo" href="{p}index.html" aria-label="Inicio de {E(S["name"])}">{LOGO}'
            f'<span class="brand-copy">JOYGRID<span class="brand-dot">.</span><small>ARCADE</small></span></a>'
            f'<label class="search-wrap"><span aria-hidden="true">&#x2315;</span><input id="q" type="search" placeholder="Buscar un juego" '
            f'aria-label="Buscar juegos" data-home="{p}index.html"></label>'
            f'<a class="lang-toggle" href="{p}en/{current}" data-route="{E(current)}" lang="en" aria-label="Cambiar idioma a inglés">English</a></header>'
            f'<nav class="chips" aria-label="Categorías">{nav}</nav><main>')


def footer(p):
    return (f'</main><footer><a class="footer-brand" href="{p}index.html">{E(S["name"])}</a>'
            f'<div><a href="{p}about.html">Acerca de</a><a href="{p}privacy.html">Privacidad</a></div>'
            f'<div class="social-icons" aria-label="Redes sociales">'
            f'<span class="social-icon social-tiktok" role="img" aria-label="TikTok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 3v11.1a4.3 4.3 0 1 1-3.4-4.2v3.4a1.1 1.1 0 1 0 .3.8V3h3.2c.2 2.3 1.4 3.8 3.8 4.2v3.2A8 8 0 0 1 15 8.7" fill="currentColor"/></svg></span>'
            f'<span class="social-icon social-facebook" role="img" aria-label="Facebook"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21v-8h2.7l.4-3.1h-3.1v-2c0-.9.3-1.5 1.6-1.5h1.7V3.6c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.1H7.3V13h2.8v8z" fill="currentColor"/></svg></span>'
            f'<span class="social-icon social-instagram" role="img" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.2" y="3.2" width="17.6" height="17.6" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.7" cy="6.7" r="1.2" fill="currentColor"/></svg></span>'
            f'<span class="social-icon social-youtube" role="img" aria-label="YouTube"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 7.1a2.5 2.5 0 0 0-1.8-1.8C17.6 4.9 12 4.9 12 4.9s-5.6 0-7.2.4A2.5 2.5 0 0 0 3 7.1a26 26 0 0 0-.4 4.9 26 26 0 0 0 .4 4.9 2.5 2.5 0 0 0 1.8 1.8c1.6.4 7.2.4 7.2.4s5.6 0 7.2-.4a2.5 2.5 0 0 0 1.8-1.8 26 26 0 0 0 .4-4.9 26 26 0 0 0-.4-4.9M10 15.2V8.8l5.5 3.2z" fill="currentColor"/></svg></span></div>'
            f'<p>&copy; {datetime.date.today().year} {E(S["name"])}. Hecho para tu próxima pausa.</p></footer>'
            f'<script src="{p}app.js" defer></script></body></html>')


def tile(g, p, big=False):
    if g.get("image"):
        loading = "eager" if g.get("trending") else "lazy"
        th = f'<img src="{p}{E(g["image"])}" alt="" loading="{loading}" decoding="async" width="720" height="720">'
    else:
        th = f'<div class="ph" style="--a:{g["c1"]};--b:{g["c2"]}"><span>{g["emoji"]}</span></div>'
    return (f'<a class="tile{" big" if big else ""}" href="{p}games/{g["slug"]}.html" '
            f'data-title="{E(g["title"].lower())}" aria-label="Leer la guía de {E(g["title"])}">{th}'
            f'<span class="tile-info"><small>{E(CATEGORY_ES.get(g["category"], g["category"]))}</small>'
            f'<span class="tile-cta">Ver guía <span aria-hidden="true">&#8599;</span></span></span></a>')


def grid(games, p, first_big=False):
    return '<div class="grid">' + "".join(tile(g, p, first_big and i == 0) for i, g in enumerate(games)) + "</div>"


def write(path, content):
    with open(os.path.join(OUT, path), "w", encoding="utf-8") as f:
        f.write(content)


# ---------- home ----------
p = ""
trending = [g for g in G if g.get("trending")]
new = [g for g in G if g.get("new")]
title = f'{S["name"]} | Guías de juegos para navegador'
site_ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": S["name"], "url": BASE + "/",
            "potentialAction": {"@type": "SearchAction", "target": BASE + "/index.html?q={search_term_string}",
                                "query-input": "required name=search_term_string"}}]
page = head(title, "Explora guías originales de juegos de rompecabezas, carreras, acción, deportes y opciones para toda la familia. Aprende objetivos, controles y estrategias iniciales.", "", p, site_ld) + header(p, "index.html")
page += (f'<div id="home"><section class="home-hero"><div class="hero-copy"><span class="eyebrow"><i></i> BIENVENIDO A JOYGRID</span>'
         f'<h1>{E(S["tagline"])}</h1><p class="lead">{E(S["intro"])}</p>'
         f'<a class="button button-primary" href="#all-games">Explorar las guías <span aria-hidden="true">&#8600;</span></a>'
         f'<span class="hero-note">{len(G)} guías <b>&#183;</b> {len(CATS)} categorías <b>&#183;</b> Sin cuenta para explorar</span></div>'
         f'<div class="hero-art" aria-hidden="true"><div class="orbit orbit-one"></div><div class="orbit orbit-two"></div>'
         f'<span class="orbit-star star-one">&#10022;</span><span class="orbit-star star-two">&#10035;</span>'
         f'<div class="hero-token token-main"><img src="{E(G[0]["image"])}" alt=""></div>'
         f'<div class="hero-token token-small"><img src="{E(G[1]["image"])}" alt=""></div>'
         f'<div class="hero-token token-side"><img src="{E(G[2]["image"])}" alt=""></div></div></section>')
page += f'<section data-section="trending"><div class="section-heading"><div><span class="eyebrow">JUEGOS DESTACADOS</span><h2>Empieza por aquí</h2></div><span class="section-count">01 / DESTACADOS</span></div>{grid(trending, p, True)}</section>'
page += f'<section data-section="new"><div class="section-heading"><div><span class="eyebrow">MÁS PARA EXPLORAR</span><h2>Encuentra tu próximo juego</h2></div><span class="section-count">02 / EXPLORAR</span></div>{grid(new, p)}</section>'
page += f'<section data-section="all" id="all-games"><div class="section-heading"><div><span class="eyebrow">ELIGE TU ESTILO</span><h2>Explora todos los juegos</h2></div><span class="section-count">{len(G):02d} / GUÍAS</span></div>{grid(G, p)}</section>'
page += ('<section class="play-guide"><div><span class="eyebrow">GUÍA RÁPIDA</span><h2>Encuentra un juego y conoce cómo funciona.</h2></div>'
         '<ol><li><b>Elige una categoría</b><span>Explora acción, rompecabezas, carreras, deportes o juegos infantiles.</span></li>'
         '<li><b>Abre una guía</b><span>Lee el objetivo, los controles previstos y una estrategia para empezar.</span></li>'
         '<li><b>Comprueba el estado</b><span>Cada página indica si incluye un juego para jugar o solo una guía.</span></li></ol></section>')
page += (f'<section class="mood-guide"><div class="section-heading"><div><span class="eyebrow">EXPLORA SEGÚN TU ÁNIMO</span>'
         f'<h2>¿Qué te apetece jugar?</h2></div></div><div class="mood-grid">'
         f'<a href="category/puzzle.html"><b>Piensa y resuelve</b><span>Une piezas, encuentra palabras y descubre patrones.</span><small>ROMPECABEZAS &#8599;</small></a>'
         f'<a href="category/action.html"><b>Reacciona rápido</b><span>Esquiva obstáculos y busca una ruta segura.</span><small>ACCIÓN &#8599;</small></a>'
         f'<a href="category/racing.html"><b>Toma la curva</b><span>Mira hacia adelante y calcula bien cada giro.</span><small>CARRERAS &#8599;</small></a>'
         f'</div></section>')
page += ('<section class="home-faq"><span class="eyebrow">ANTES DE EMPEZAR</span><h2>Respuestas rápidas</h2>'
         '<details><summary>¿Todos los juegos se pueden jugar aquí?</summary><p>No. Cada página indica su estado. Algunas son guías informativas y no incluyen una versión jugable.</p></details>'
         '<details><summary>¿Cómo encuentro un juego?</summary><p>Busca por título en la parte superior o elige una categoría como Acción, Rompecabezas, Carreras, Infantil o Deportes.</p></details>'
         '<details><summary>¿Dónde consulto los controles?</summary><p>Abre una guía para ver los controles previstos y consejos. Solo funcionarán cuando la página incluya un juego jugable.</p></details></section>')
page += '<p id="none" class="empty hide">No encontramos juegos con ese nombre. Prueba otra búsqueda.</p></div>'
write("index.html", page + footer(p))

# ---------- categories ----------
for c, games in CATS.items():
    p = "../"
    t = f'Juegos de {CATEGORY_ES.get(c, c)} | {S["name"]}'
    category_copy = {"Action": "Compara juegos de reacci\u00f3n r\u00e1pida: salta entre obst\u00e1culos o gu\u00eda una nave por el espacio. Cada gu\u00eda explica el objetivo y la decisi\u00f3n clave.", "Puzzle": "Elige entre colocar bloques, combinar frutas o buscar palabras. Estas gu\u00edas explican las reglas y ofrecen una estrategia inicial para cada rompecabezas.", "Racing": "Explora carreras y derrapes en las curvas. Aprende por qu\u00e9 anticipar la pista, escoger un carril y calcular cada giro puede cambiar una partida.", "Kids": "Descubre gu\u00edas de parejas de animales y cartas de memoria. Cada p\u00e1gina explica el objetivo con instrucciones sencillas para leer en familia.", "Sports": "Compara una gu\u00eda de penaltis con otra de tiros de baloncesto. Ambas explican c\u00f3mo apuntar y ajustar el siguiente intento."}
    category_tip = {"Action": "Lee los controles previstos y conc\u00e9ntrate primero en esquivar los obst\u00e1culos.", "Puzzle": "Revisa el objetivo y todo el tablero antes de elegir tu siguiente movimiento.", "Racing": "Mira hacia adelante en la pista y gira con anticipaci\u00f3n.", "Kids": "Lee las instrucciones en familia y comprueba que los controles previstos sean c\u00f3modos.", "Sports": "Elige d\u00f3nde apuntar y usa cada resultado para ajustar la fuerza del siguiente intento."}
    d = f'{category_copy[c]} Consulta {len(games)} gu\u00edas en {S["name"]}.'
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": f"Juegos de {CATEGORY_ES.get(c, c)}", "url": f"{BASE}/category/{slug(c)}.html"}]
    page = head(t, d, f"category/{slug(c)}.html", p, ld) + header(p, f"category/{slug(c)}.html")
    page += (f'<div class="crumbs"><a href="{p}index.html">Inicio</a> / {E(CATEGORY_ES.get(c, c))}</div>'
             f'<h1>Juegos de {E(CATEGORY_ES.get(c, c))}</h1><p class="lead">{E(d)}</p>'
             f'<section class="category-intro"><div><span class="eyebrow">ELIGE TU ESTILO</span>'
             f'<h2>Qu\u00e9 encontrar\u00e1s en {E(CATEGORY_ES.get(c, c).lower())}</h2><p>{E(category_copy[c])}</p>'
             f'<p class="availability">{len(games)} gu\u00edas &#183; Consulta el estado en cada p\u00e1gina</p></div>'
             f'<div class="category-art" aria-hidden="true">{E(games[0]["emoji"])}</div></section>{grid(games, p)}')
    page += (f'<aside class="category-tip"><span class="eyebrow">UN CONSEJO ANTES DE EMPEZAR</span>'
             f'<p>{category_tip[c]}</p>'
             f'<a href="../index.html#all-games">Ver todas las gu\u00edas &#8599;</a></aside>')
    write(f"category/{slug(c)}.html", page + footer(p))

# ---------- game pages ----------
for g in G:
    p = "../"
    c = g["category"]
    t = f'{g["title"]}: C\u00f3mo jugar y consejos | {S["name"]}'
    summary = g["description"].split(".", 1)[0].strip().rstrip(".,;:") + "."
    if len(summary) > 102:
        summary = summary[:99].rsplit(" ", 1)[0].rstrip(".,;:") + "…"
    d = f'{summary} Objetivo, controles y un consejo inicial para esta gu\u00eda de {CATEGORY_ES.get(c, c).lower()}.'
    if g.get("embed"):
        inner = (f'<iframe src="{E(g["embed"])}" title="{E(g["title"])}" allow="fullscreen; autoplay; gamepad" '
                 f'allowfullscreen loading="lazy"></iframe>')
    else:
        art = E(g.get("image", ""))
        inner = (f'<div class="soon" style="--game-image:url(../{art})">'
                 f'<div class="soon-copy"><b>Solo gu\u00eda</b>'
                 f'<p>Esta p\u00e1gina no incluye una versi\u00f3n jugable.</p></div></div>')
    related = [x for x in G if x["category"] == c and x["slug"] != g["slug"]]
    related += [x for x in G if x["category"] != c and x["slug"] != g["slug"]]
    game_ld = ({"@context": "https://schema.org", "@type": "VideoGame", "name": g["title"], "description": g["description"],
                "genre": c, "url": f'{BASE}/games/{g["slug"]}.html', "applicationCategory": "Game",
                "operatingSystem": "Any", "playMode": "SinglePlayer",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}} if g.get("embed") else
               {"@context": "https://schema.org", "@type": "WebPage", "name": g["title"],
                "description": g["description"], "url": f'{BASE}/games/{g["slug"]}.html'})
    ld = [game_ld,
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": CATEGORY_ES.get(c, c), "item": f"{BASE}/category/{slug(c)}.html"},
            {"@type": "ListItem", "position": 3, "name": g["title"]}]},
    ]
    page = head(t, d, f'games/{g["slug"]}.html', p, ld) + header(p, f'games/{g["slug"]}.html')
    fullscreen_button = '<button class="fs" type="button" aria-label="Ver el juego en pantalla completa">&#x26F6; Pantalla completa</button>' if g.get("embed") else ''
    page += (f'<div class="crumbs"><a href="{p}index.html">Inicio</a> / <a href="{p}category/{slug(c)}.html">{E(CATEGORY_ES.get(c, c))}</a> / {E(g["title"])}</div>'
             f'<h1>{E(g["title"])}</h1>'
             f'<div class="player" id="player">{inner}{fullscreen_button}</div>'
             f'<p class="availability">{("Juego disponible aqu\u00ed" if g.get("embed") else "Solo gu\u00eda &#183; Esta p\u00e1gina no tiene un juego jugable")}</p>'
             f'<section class="game-brief" aria-label="Gu\u00eda del juego">'
             f'<div><span class="eyebrow">EL OBJETIVO</span><p>{E(g["objective"])}</p></div>'
             f'<div><span class="eyebrow">CONTROLES PREVISTOS</span><p>{E(g["controls"])}</p></div>'
             f'<div><span class="eyebrow">CONSEJO INICIAL</span><p>{E(g["tip"])}</p></div></section>'
             f'<div class="info"><section><span class="eyebrow">GU\u00cdA DEL JUEGO</span><h2>C\u00f3mo funciona {E(g["title"])}</h2><p>{E(g["description"])}</p>'
             f'<h2 style="margin-top:20px">C\u00f3mo jugar</h2><p>{E(g["howto"])}</p>'
             f'<h2 style="margin-top:20px">?Qu\u00e9 lo hace desafiante?</h2><p>{E(g.get("challenge", "El reto principal es avanzar sin perder de vista tu siguiente movimiento. Observa el tablero antes de decidir."))}</p>'
             f'<h2 style="margin-top:20px">\u00bfSe puede jugar aqu\u00ed?</h2><p>{("S\u00ed. El juego est\u00e1 disponible en el reproductor de arriba." if g.get("embed") else "Esta p\u00e1gina es una gu\u00eda informativa; no contiene una versi\u00f3n jugable. Los controles describen el concepto y no funcionan en la vista previa.")}</p>'
             f'<a class="tag" href="{p}category/{slug(c)}.html">Juegos de {E(CATEGORY_ES.get(c, c))}</a></section>'
             f'<section><h2>M\u00e1s juegos</h2>{grid(related[:4], p)}</section></div>'
             f'<h2>Tambi\u00e9n te puede interesar</h2>{grid(related[4:10] or related[:6], p)}')
    write(f'games/{g["slug"]}.html', page + footer(p))

# ---------- static pages ----------
def static(name, h, body, desc=None):
    p = ""
    page = head(f'{h} | {S["name"]}', desc or f'{h} | {S["name"]}', f"{name}.html", p) + header(p, f"{name}.html")
    page += f'<div class="page"><h1>{h}</h1>{body}</div>'
    write(f"{name}.html", page + footer(p))

static("about", "Acerca de JoyGrid Arcade", f'<p>{E(S["name"])} organiza gu\u00edas de juegos para navegador por categor\u00edas. Cada gu\u00eda explica el concepto, el objetivo, los controles previstos y una estrategia inicial.</p><p>La disponibilidad se indica en cada p\u00e1gina. &ldquo;Solo gu\u00eda&rdquo; significa que la p\u00e1gina no incluye una versi\u00f3n jugable; los controles describen el concepto y no funcionan en la vista previa.</p><p>Busca un t\u00edtulo o explora las categor\u00edas Acci\u00f3n, Rompecabezas, Carreras, Infantil y Deportes. El sitio est\u00e1 pensado para ofrecer instrucciones claras en computadoras y m\u00f3viles.</p>', f'Acerca de {S["name"]}: explora gu\u00edas originales, conoce objetivos y controles previstos y comprueba si un juego est\u00e1 disponible aqu\u00ed.')
static("privacy", "Privacidad", f'<p>{E(S["name"])} es un directorio est\u00e1tico de gu\u00edas de juegos. La b\u00fasqueda funciona en tu navegador y el sitio no te pide crear una cuenta.</p><p>Si una p\u00e1gina incluye un juego de otro proveedor, ese proveedor puede procesar datos seg\u00fan su propia pol\u00edtica de privacidad. No controlamos servicios externos. Este sitio no incluye anal\u00edticas ni anuncios.</p>', f'Lee c\u00f3mo {S["name"]} gestiona la b\u00fasqueda, los juegos externos y tu privacidad.')


# ---------- English mirror and language switch ----------
EN_CATEGORY = {"Action": "Action", "Puzzle": "Puzzle", "Racing": "Racing", "Kids": "Kids", "Sports": "Sports"}
EN_CATEGORY_COPY = {
 "Action": "Compare quick-reaction games: jump past hazards or guide a ship through space. Each guide explains the goal and the key decision.",
 "Puzzle": "Choose between placing blocks, matching fruit, or searching a letter grid. These guides explain the rules and offer a useful first strategy.",
 "Racing": "Explore racing and corner-by-corner drifting. Learn how looking ahead, choosing a lane, and timing a turn can change a run.",
 "Kids": "Browse animal-matching and memory-card guides. Each page explains the goal with simple instructions to read together.",
 "Sports": "Compare a penalty-shot guide with a basketball-shooting guide. Both explain how to aim and adjust your next attempt."
}
EN_CATEGORY_TIP = {
 "Action": "Read the intended controls and focus on avoiding hazards before chasing a high score.",
 "Puzzle": "Check the goal and scan the whole board before choosing your next move.",
 "Racing": "Look ahead on the track and steer early when a turn is coming.",
 "Kids": "Read the instructions together and check that the intended controls feel comfortable.",
 "Sports": "Choose a target, then use each result to adjust the power of your next attempt."
}
ES_TO_EN = {
 "Inicio de JoyGrid Arcade": "JoyGrid Arcade home", "Buscar un juego": "Search for a game", "Buscar juegos": "Search games", "Categor\u00edas": "Categories",
 "Acerca de": "About", "Privacidad": "Privacy", "Hecho para tu pr\u00f3xima pausa.": "Made for your next break.",
 "Leer la gu\u00eda de ": "Read the guide for ", "Ver gu\u00eda": "Read guide", "BIENVENIDO A JOYGRID": "WELCOME TO JOYGRID",
 "Explorar las gu\u00edas": "Explore the guides", " gu\u00edas <b>&#183;</b> ": " game guides <b>&#183;</b> ", " categor\u00edas <b>&#183;</b> ": " categories <b>&#183;</b> ", "Sin cuenta para explorar": "No account needed to browse",
 "JUEGOS DESTACADOS": "FEATURED GAMES", "Empieza por aqu\u00ed": "Pick a place to start", "DESTACADOS": "FEATURED",
 "M\u00c1S PARA EXPLORAR": "MORE TO EXPLORE", "Encuentra tu pr\u00f3ximo juego": "Find your next game", "EXPLORA SEG\u00daN TU \u00c1NIMO": "BROWSE BY MOOD",
 "ELIGE TU ESTILO": "PICK A PLAY STYLE", "Explora todos los juegos": "Browse all games", "GU\u00cdAS": "GUIDES",
 "GU\u00cdA R\u00c1PIDA": "A QUICK GUIDE", "Encuentra un juego y conoce c\u00f3mo funciona.": "Find a game and learn how it works.",
 "Elige una categor\u00eda": "Choose a category", "Explora acci\u00f3n, rompecabezas, carreras, deportes o juegos infantiles.": "Browse action, puzzle, racing, sports, or kids' games.",
 "Abre una gu\u00eda": "Open a guide", "Lee el objetivo, los controles previstos y una estrategia para empezar.": "Read the goal, intended controls, and a strategy to get started.",
 "Comprueba el estado": "Check play status", "Cada p\u00e1gina indica si incluye un juego para jugar o solo una gu\u00eda.": "Each page says whether it has a playable game or is a guide only.",
 "?Qu\u00e9 te apetece jugar?": "What sounds fun right now?", "Piensa y resuelve": "Think it through", "Une piezas, encuentra palabras y descubre patrones.": "Match pieces, find words, and spot patterns.",
 "Reacciona r\u00e1pido": "Move fast", "Esquiva obst\u00e1culos y busca una ruta segura.": "Dodge hazards and keep your route clear.", "Toma la curva": "Take the turn", "Mira hacia adelante y calcula bien cada giro.": "Look ahead and choose a clean line through each corner.",
 "ROMPECABEZAS": "PUZZLE GAMES", "ACCI\u00d3N": "ACTION GAMES", "CARRERAS": "RACING GAMES", "ANTES DE EMPEZAR": "HELP BEFORE YOU PLAY", "Respuestas r\u00e1pidas": "Quick answers",
 "\u00bfTodos los juegos se pueden jugar aqu\u00ed?": "Are all games playable here?", "No. Cada p\u00e1gina indica su estado. Algunas son gu\u00edas informativas y no incluyen una versi\u00f3n jugable.": "No. Each page shows its status. Some are informational guides and do not include a playable version.",
 "?C\u00f3mo encuentro un juego?": "How can I find a game?", "Busca por t\u00edtulo en la parte superior o elige una categor\u00eda como Acci\u00f3n, Rompecabezas, Carreras, Infantil o Deportes.": "Search by title above, or choose a category such as Action, Puzzle, Racing, Kids, or Sports.",
 "\u00bfD\u00f3nde consulto los controles?": "Where can I find the controls?", "Abre una gu\u00eda para ver los controles previstos y consejos. Solo funcionar\u00e1n cuando la p\u00e1gina incluya un juego jugable.": "Open a guide to see the intended controls and tips. They only work when a playable game is available on the page.",
 "No encontramos juegos con ese nombre. Prueba otra b\u00fasqueda.": "No games found with that name. Try another search.",
 "Qu\u00e9 encontrar\u00e1s en ": "What to expect from ", " gu\u00edas &#183; Consulta el estado en cada p\u00e1gina": " guides &#183; Check each page for play status",
 "UN CONSEJO ANTES DE EMPEZAR": "A TIP BEFORE YOU START", "Ver todas las gu\u00edas": "Browse every guide", "C\u00f3mo jugar y consejos": "How to Play & Tips",
 "Solo gu\u00eda": "Guide only", "Esta p\u00e1gina no incluye una versi\u00f3n jugable.": "This page does not include a playable version.",
 "Juego disponible aqu\u00ed": "Game available here", "Solo gu\u00eda &#183; Esta p\u00e1gina no tiene un juego jugable": "Guide only &#183; No playable game on this page",
 "Gu\u00eda del juego": "Game guide", "EL OBJETIVO": "THE GOAL", "CONTROLES PREVISTOS": "PLANNED CONTROLS", "CONSEJO INICIAL": "BEGINNER STRATEGY",
 "GU?A DEL JUEGO": "GAME GUIDE", "C\u00f3mo funciona ": "How ", "C\u00f3mo jugar": "How to play", "&#191;Qu\u00e9 lo hace desafiante?": "What makes it challenging?",
 "&#191;Se puede jugar aqu\u00ed?": "Is this game playable here?", "S\u00ed. El juego est\u00e1 disponible en el reproductor de arriba.": "Yes. The game loads in the player above.",
 "Esta p\u00e1gina es una gu\u00eda informativa; no contiene una versi\u00f3n jugable. Los controles describen el concepto y no funcionan en la vista previa.": "This is an informational guide, not a playable game. The controls describe the concept and do not control the preview.",
 "Tambi\u00e9n te puede interesar": "You may also like", "M\u00e1s juegos": "More games", "Juegos de ": "", "Acerca de JoyGrid Arcade": "About JoyGrid Arcade", "Privacidad": "Privacy",
 "&ldquo;Solo gu\u00eda&rdquo;": "&ldquo;Guide only&rdquo;", "La disponibilidad se indica en cada p\u00e1gina.": "Play availability is shown on each page.",
 "Busca un t\u00edtulo o explora las categor\u00edas Acci\u00f3n, Rompecabezas, Carreras, Infantil y Deportes.": "Search for a title or browse the Action, Puzzle, Racing, Kids, and Sports collections.",
 "El sitio est\u00e1 pensado para ofrecer instrucciones claras en computadoras y m\u00f3viles.": "The site is designed for clear instructions and quick browsing on desktop and mobile.",
 "organiza gu\u00edas de juegos para navegador por categor\u00edas.": "organizes browser game guides by category.", "Cada gu\u00eda explica el concepto, el objetivo, los controles previstos y una estrategia inicial.": "Each guide explains the concept, goal, intended controls, and a beginner strategy.",
 "significa que la p\u00e1gina no incluye una versi\u00f3n jugable; los controles describen el concepto y no funcionan en la vista previa.": "means the page does not include a playable game; the controls describe the concept and do not work in the preview.",
 "explora gu\u00edas originales, conoce objetivos y controles previstos y comprueba si un juego est\u00e1 disponible aqu\u00ed.": "browse original guides, learn goals and intended controls, and check whether a game is available here.",
 "es un directorio est\u00e1tico de gu\u00edas de juegos.": "is a static directory of game guides.", "La b\u00fasqueda funciona en tu navegador y el sitio no te pide crear una cuenta.": "Search runs in your browser, and the site does not ask you to create an account.",
 "Si una p\u00e1gina incluye un juego de otro proveedor, ese proveedor puede procesar datos seg\u00fan su propia pol\u00edtica de privacidad.": "When a page includes a game from another provider, that provider may process data under its own privacy policy.",
 "No controlamos servicios externos. Este sitio no incluye anal\u00edticas ni anuncios.": "We do not control external services. This site does not include analytics or ads.",
 "Lee c\u00f3mo ": "Learn how ", " gestiona la b\u00fasqueda, los juegos externos y tu privacidad.": " handles search, external games, and your privacy.",
 "Encuentra un juego para tu pr\u00f3xima pausa.": "Find a browser game for your next break.",
 "Explora gu\u00edas originales de juegos de rompecabezas, carreras, acci\u00f3n, deportes y opciones para toda la familia. Conoce el objetivo, los controles previstos y una estrategia para empezar.": "Explore original browser game guides for puzzle, racing, action, sports, and family-friendly titles. Learn each goal, intended controls, and a useful beginner strategy."
}
for c, en in EN_CATEGORY.items(): ES_TO_EN[CATEGORY_ES[c]] = en
ES_TO_EN["02 / EXPLORAR"] = "02 / EXPLORE"
ES_TO_EN["GU\u00cdA DEL JUEGO"] = "GAME GUIDE"
ES_TO_EN["Inicio"] = "Home"
ES_TO_EN["Redes sociales"] = "Social media"
ES_TO_EN["JoyGrid Arcade | Gu\u00edas de juegos para navegador"] = "JoyGrid Arcade | Browser Game Guides"
for c, en in EN_CATEGORY.items():
    ES_TO_EN[f"Juegos de {CATEGORY_ES[c]}"] = f"{en} Games"
    ES_TO_EN[CATEGORY_ES[c].lower()] = en.lower()

def build_english_mirror():
    english_root = os.path.join(OUT, "en")
    shutil.copytree(OUT, english_root, dirs_exist_ok=True, ignore=shutil.ignore_patterns("en", "sitemap.xml", "robots.txt"))
    root_path = Path(OUT)
    en_path = Path(english_root)
    for g in G:
        for key in ("description", "objective", "controls", "howto", "tip", "challenge"):
            ES_TO_EN[g[key]] = g[key + "_en"]
    for c, copy in EN_CATEGORY_COPY.items():
        ES_TO_EN[f"Consulta {len(CATS[c])} gu\u00edas en {S['name']}."] = f"Browse {len(CATS[c])} guides on {S['name']}."
        ES_TO_EN[f"Qu\u00e9 encontrar\u00e1s en {CATEGORY_ES[c].lower()}"] = f"What to expect from {EN_CATEGORY[c].lower()} games"
        category_page = (root_path / "category" / f"{slug(c)}.html").read_text(encoding="utf-8")
        es_copy = html.unescape(re.search(r"<h2>.*?</h2><p>(.*?)</p>", category_page).group(1))
        ES_TO_EN[es_copy] = copy
        tip_html = re.search(r'<aside class="category-tip".*?<p>(.*?)</p>', category_page).group(1)
        ES_TO_EN[html.unescape(tip_html)] = EN_CATEGORY_TIP[c]
    for page in en_path.rglob("*.html"):
        rel = page.relative_to(en_path).as_posix()
        text = page.read_text(encoding="utf-8")
        for source, target in sorted(ES_TO_EN.items(), key=lambda item: len(item[0]), reverse=True):
            text = text.replace(source, target)
        text = text.replace('<html lang="es">', '<html lang="en">')
        text = text.replace(BASE + "/", BASE + "/en/")
        depth = rel.count("/") + 1
        back = "../" * depth
        text = re.sub(r'<a class="lang-toggle" href="[^"]+" data-route="([^"]+)" lang="en" aria-label="Cambiar idioma a [^"]+">English</a>',
                      lambda match: f'<a class="lang-toggle" href="{back}{match.group(1)}" data-route="{match.group(1)}" lang="es" aria-label="Cambiar idioma a espa\u00f1ol">Espa\u00f1ol</a>', text)
        if rel == "index.html":
            english_desc = S["intro_en"]
        elif rel.startswith("category/"):
            c = next(c for c in CATS if rel == f"category/{slug(c)}.html")
            english_desc = EN_CATEGORY_COPY[c] + f" Browse {len(CATS[c])} guides on {S['name']}."
        elif rel.startswith("games/"):
            g = next(g for g in G if rel == f"games/{g['slug']}.html")
            summary = g["description_en"].split(".", 1)[0].strip().rstrip(".,;:") + "."
            if len(summary) > 102:
                summary = summary[:99].rsplit(" ", 1)[0].rstrip(".,;:") + "..."
            english_desc = f"{summary} Goal, controls, and a beginner tip for this {EN_CATEGORY[g['category']].lower()} game guide."
        elif rel == "about.html":
            english_desc = f"About {S['name']}: browse original game guides, learn goals and intended controls, and check whether a title is playable here."
        else:
            english_desc = f"Read how {S['name']} handles search, external games, and visitor privacy."
        english_desc = " ".join(english_desc.split())
        if len(english_desc) > 160: english_desc = english_desc[:159].rsplit(" ", 1)[0].rstrip(".,;:") + "..."
        for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            text = re.sub(r'(<meta '+re.escape(attr)+r' content=")[^"]*(")', lambda m: m.group(1)+E(english_desc)+m.group(2), text)
        page.write_text(text, encoding="utf-8")
    for g in G:
        cover = en_path / g["image"]
        if cover.exists():
            svg = cover.read_text(encoding="utf-8")
            svg = re.sub(r'(<text x="360" y="466"[^>]*>).*?(</text>)', lambda m: m.group(1)+E(g["title"].upper())+m.group(2), svg, count=1)
            cover.write_text(svg, encoding="utf-8")

build_english_mirror()

# ---------- sitemap & robots ----------
urls = ["", "about.html", "privacy.html"] + [f"category/{slug(c)}.html" for c in CATS] + [f'games/{g["slug"]}.html' for g in G]
urls += ["en/" + u for u in urls]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f"<url><loc>{BASE}/{u}</loc><lastmod>{TODAY}</lastmod></url>\n"
write("sitemap.xml", sm + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

print("built", len(urls), "pages")
