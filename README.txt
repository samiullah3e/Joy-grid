JOYGRID ARCADE
==============

This is a static HTML/CSS/JavaScript browser game guide directory built with Python. It has no package installation or server-side dependencies. Original cover illustrations live in assets/covers/ and are copied into site/ during the build.

Run it in VS Code
-----------------
1. Open this folder in VS Code.
2. Choose Terminal > New Terminal.
3. Build the pages: python build.py
4. Start a local server: python -m http.server 8000 --directory site
5. Open http://localhost:8000 in your browser.

Change the brand and site description in games.json. The build creates the homepage, category pages, game guide pages, sitemap.xml, and robots.txt in site/. The GitHub Pages workflow sets the correct site URL automatically during deployment.

Add a game
----------
Edit a game entry in games.json. Set a unique slug, title, category, description, controls, colors, and a cover image. To embed a game, use an embed URL that you own or are allowed to use. Current entries have no game embeds; their pages clearly show guide-only status and do not pretend the game is playable.

The site includes no analytics, advertising, paid APIs, or external font downloads.
