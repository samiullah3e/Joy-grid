import json, os, html, shutil, datetime

E = html.escape
data = json.load(open("games.json", encoding="utf-8"))
S, G = data["site"], data["games"]
ICON = data.get("category_icons", {})
OUT = "site"
TODAY = datetime.date.today().isoformat()
BASE = S["domain"].rstrip("/")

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


def head(title, desc, path, p, ld=None):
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


def header(p):
    nav = "".join(f'<a href="{p}category/{slug(c)}.html">{E(c)}</a>' for c in CATS)
    return (f'<header class="top"><a class="logo" href="{p}index.html" aria-label="{E(S["name"])} home">{LOGO}'
            f'<span class="brand-copy">JOYGRID<span class="brand-dot">.</span><small>ARCADE</small></span></a>'
            f'<label class="search-wrap"><span aria-hidden="true">&#x2315;</span><input id="q" type="search" placeholder="Find a game" '
            f'aria-label="Search games" data-home="{p}index.html"></label></header>'
            f'<nav class="chips" aria-label="Categories">{nav}</nav><main>')


def footer(p):
    return (f'</main><footer><a class="footer-brand" href="{p}index.html">{E(S["name"])}</a>'
            f'<div><a href="{p}about.html">About</a><a href="{p}privacy.html">Privacy</a></div>'
            f'<p>&copy; {datetime.date.today().year} {E(S["name"])}. Made for your next break.</p></footer>'
            f'<script src="{p}app.js" defer></script></body></html>')


def tile(g, p, big=False):
    if g.get("image"):
        loading = "eager" if g.get("trending") else "lazy"
        th = f'<img src="{p}{E(g["image"])}" alt="" loading="{loading}" decoding="async" width="720" height="720">'
    else:
        th = f'<div class="ph" style="--a:{g["c1"]};--b:{g["c2"]}"><span>{g["emoji"]}</span></div>'
    return (f'<a class="tile{" big" if big else ""}" href="{p}games/{g["slug"]}.html" '
            f'data-title="{E(g["title"].lower())}" aria-label="Open {E(g["title"])} game page">{th}'
            f'<span class="tile-info"><small>{E(g["category"])} <span>OPEN PAGE&nbsp; &#8599;</span></small></span></a>')


def grid(games, p, first_big=False):
    return '<div class="grid">' + "".join(tile(g, p, first_big and i == 0) for i, g in enumerate(games)) + "</div>"


def write(path, content):
    with open(os.path.join(OUT, path), "w", encoding="utf-8") as f:
        f.write(content)


# ---------- home ----------
p = ""
trending = [g for g in G if g.get("trending")]
new = [g for g in G if g.get("new")]
title = f'{S["name"]} | Free Online Games'
site_ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": S["name"], "url": BASE + "/",
            "potentialAction": {"@type": "SearchAction", "target": BASE + "/index.html?q={search_term_string}",
                                "query-input": "required name=search_term_string"}}]
page = head(title, S["intro"], "", p, site_ld) + header(p)
page += (f'<div id="home"><section class="home-hero"><div class="hero-copy"><span class="eyebrow"><i></i> WELCOME TO JOYGRID</span>'
         f'<h1>{E(S["tagline"])}</h1><p class="lead">{E(S["intro"])}</p>'
         f'<a class="button button-primary" href="#all-games">Explore the game library <span aria-hidden="true">&#8600;</span></a>'
         f'<span class="hero-note">{len(G)} game pages <b>&#183;</b> {len(CATS)} categories <b>&#183;</b> Free to browse</span></div>'
         f'<div class="hero-art" aria-hidden="true"><div class="orbit orbit-one"></div><div class="orbit orbit-two"></div>'
         f'<span class="orbit-star star-one">&#10022;</span><span class="orbit-star star-two">&#10035;</span>'
         f'<div class="hero-token token-main"><img src="assets/games/{E(G[0]["slug"])}.webp" alt=""></div>'
         f'<div class="hero-token token-small"><img src="assets/games/{E(G[1]["slug"])}.webp" alt=""></div>'
         f'<div class="hero-token token-side"><img src="assets/games/{E(G[2]["slug"])}.webp" alt=""></div></div></section>')
page += f'<section data-section="trending"><div class="section-heading"><div><span class="eyebrow">FEATURED GAMES</span><h2>Pick a place to start</h2></div><span class="section-count">01 / FEATURED</span></div>{grid(trending, p, True)}</section>'
page += f'<section data-section="new"><div class="section-heading"><div><span class="eyebrow">MORE TO EXPLORE</span><h2>Find your next game</h2></div><span class="section-count">02 / EXPLORE</span></div>{grid(new, p)}</section>'
page += f'<section data-section="all" id="all-games"><div class="section-heading"><div><span class="eyebrow">PICK YOUR MOOD</span><h2>Browse all games</h2></div><span class="section-count">{len(G):02d} / GAMES</span></div>{grid(G, p)}</section>'
page += ('<section class="play-guide"><div><span class="eyebrow">A QUICK GUIDE</span><h2>Find a game. Learn the moves. Have a good break.</h2></div>'
         '<ol><li><b>Choose a category</b><span>Browse action, puzzles, racing, sports, or games for kids.</span></li>'
         '<li><b>Open a game page</b><span>Check the game description and controls before you start.</span></li>'
         '<li><b>Play when it is ready</b><span>Some games are still being added. Check back for new arrivals.</span></li></ol></section>')
page += (f'<section class="mood-guide"><div class="section-heading"><div><span class="eyebrow">BROWSE BY MOOD</span>'
         f'<h2>What sounds fun right now?</h2></div></div><div class="mood-grid">'
         f'<a href="category/puzzle.html"><b>Think it through</b><span>Match pieces, find words, and look for patterns.</span><small>PUZZLE GAMES &#8599;</small></a>'
         f'<a href="category/action.html"><b>Move fast</b><span>React to hazards and keep your route clear.</span><small>ACTION GAMES &#8599;</small></a>'
         f'<a href="category/racing.html"><b>Take the turn</b><span>Steer ahead and choose a clean line through corners.</span><small>RACING GAMES &#8599;</small></a>'
         f'</div></section>')
page += ('<section class="home-faq"><span class="eyebrow">HELP BEFORE YOU PLAY</span><h2>Quick answers</h2>'
         '<details><summary>Are all games ready to play?</summary><p>Not yet. A page marked Coming soon is being prepared. We will add its playable game when it is ready.</p></details>'
         '<details><summary>How can I find a game?</summary><p>Search by title in the top search box, or choose a category such as Action, Puzzle, Racing, Kids, or Sports.</p></details>'
         '<details><summary>Where do I find the controls?</summary><p>Open a game page and read its Controls and How to Play sections before starting.</p></details></section>')
page += '<p id="none" class="empty hide">No games found. Try another word.</p></div>'
write("index.html", page + footer(p))

# ---------- categories ----------
for c, games in CATS.items():
    p = "../"
    t = f'{c} Games | {S["name"]}'
    category_copy = {"Action": "Fast reactions, arcade challenges, and adventurous game pages.", "Puzzle": "Take a pause with matching, word, and brain-teaser game pages.", "Racing": "Explore racing and drifting games for your next quick break.", "Kids": "Find friendly memory and animal game pages for younger players.", "Sports": "Browse basketball and football game pages and learn the controls."}
    category_tip = {"Action": "Read the controls first, then focus on avoiding hazards before chasing a higher score.", "Puzzle": "Check the goal and scan the whole board before choosing your next move.", "Racing": "Look ahead on the track and steer early when a turn is coming.", "Kids": "Read the instructions together and make sure the game's controls feel comfortable.", "Sports": "Choose your target first, then use each attempt to adjust your aim and power."}
    d = f'{category_copy.get(c, f"Browse {c.lower()} games and discover your next quick break.")} Explore {len(games)} titles on {S["name"]}.'
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{c} Games", "url": f"{BASE}/category/{slug(c)}.html"}]
    page = head(t, d, f"category/{slug(c)}.html", p, ld) + header(p)
    page += (f'<div class="crumbs"><a href="{p}index.html">Home</a> / {E(c)}</div>'
             f'<h1>{E(c)} Games</h1><p class="lead">{E(d)}</p>{grid(games, p)}')
    page += (f'<aside class="category-tip"><span class="eyebrow">A TIP BEFORE YOU START</span>'
             f'<p>{category_tip.get(c, "Open a game page to check its objective and controls before you start.")}</p>'
             f'<a href="../index.html#all-games">Browse every game &#8599;</a></aside>')
    write(f"category/{slug(c)}.html", page + footer(p))

# ---------- game pages ----------
for g in G:
    p = "../"
    c = g["category"]
    t = f'{g["title"]} Game Page | {S["name"]}'
    d = g["description"][:155]
    if g.get("embed"):
        inner = (f'<iframe src="{E(g["embed"])}" title="{E(g["title"])}" allow="fullscreen; autoplay; gamepad" '
                 f'allowfullscreen loading="lazy"></iframe>')
    else:
        art = E(g.get("image", ""))
        inner = (f'<div class="soon" style="--game-image:url(../{art})">'
                 f'<div class="soon-copy"><b>Coming soon</b>'
                 f'<p>This game is being prepared. Check back for updates.</p></div></div>')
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
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": c, "item": f"{BASE}/category/{slug(c)}.html"},
            {"@type": "ListItem", "position": 3, "name": g["title"]}]},
    ]
    page = head(t, d, f'games/{g["slug"]}.html', p, ld) + header(p)
    fullscreen_button = '<button class="fs" type="button" aria-label="View game fullscreen">&#x26F6; Fullscreen</button>' if g.get("embed") else ''
    page += (f'<div class="crumbs"><a href="{p}index.html">Home</a> / <a href="{p}category/{slug(c)}.html">{E(c)}</a> / {E(g["title"])}</div>'
             f'<h1>{E(g["title"])}</h1>'
             f'<div class="player" id="player">{inner}{fullscreen_button}</div>'
             f'<section class="game-brief" aria-label="Game guide">'
             f'<div><span class="eyebrow">THE GOAL</span><p>{E(g["objective"])}</p></div>'
             f'<div><span class="eyebrow">CONTROLS</span><p>{E(g["controls"])}</p></div>'
             f'<div><span class="eyebrow">FIRST-MOVE TIP</span><p>{E(g["tip"])}</p></div></section>'
             f'<div class="info"><section><h2>About {E(g["title"])}</h2><p>{E(g["description"])}</p>'
             f'<h2 style="margin-top:20px">How to play</h2><p>{E(g["howto"])}</p>'
             f'<a class="tag" href="{p}category/{slug(c)}.html">{E(c)} games</a></section>'
             f'<section><h2>More games</h2>{grid(related[:4], p)}</section></div>'
             f'<h2>You may also like</h2>{grid(related[4:10] or related[:6], p)}')
    write(f'games/{g["slug"]}.html', page + footer(p))

# ---------- static pages ----------
def static(name, h, body, desc=None):
    p = ""
    page = head(f'{h} | {S["name"]}', desc or f'{h} | {S["name"]}', f"{name}.html", p) + header(p)
    page += f'<div class="page"><h1>{h}</h1>{body}</div>'
    write(f"{name}.html", page + footer(p))

static("about", "About JoyGrid Arcade", f'<p>{E(S["name"])} is a growing collection of casual browser game pages. Browse by category, search for a title, and check each page for its description and controls.</p><p>We are building the library one game at a time. A page marked Coming soon is not playable yet; it will be updated when its game is ready.</p>', f'Learn about {S["name"]}, a growing browser game directory with category guides, game instructions, controls, and beginner tips.')
static("privacy", "Privacy", f'<p>{E(S["name"])} is a static game directory. Search runs in your browser, and this site does not ask you to create an account.</p><p>When a game is provided by an outside host, that host may process data under its own privacy policy. We do not control third-party game embeds. No analytics or advertising scripts are included in this starter.</p>', f'Read how {S["name"]} handles search, third-party game embeds, and visitor privacy.')

# ---------- sitemap & robots ----------
urls = ["", "about.html", "privacy.html"] + [f"category/{slug(c)}.html" for c in CATS] + [f'games/{g["slug"]}.html' for g in G]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f"<url><loc>{BASE}/{u}</loc><lastmod>{TODAY}</lastmod></url>\n"
write("sitemap.xml", sm + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

# Remove thumbnail-studio assets left by the earlier project preview.
for name in ("studio.css", "studio.js"):
    stale = os.path.join(OUT, name)
    if os.path.exists(stale):
        os.remove(stale)

print("built", len(urls), "pages")
