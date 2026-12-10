JOYGRID ARCADE
==============

This is a static HTML/CSS/JavaScript game directory built with Python. It has no package installation or server-side dependencies.

Run it in VS Code
-----------------
1. Open this folder in VS Code.
2. Choose Terminal > New Terminal.
3. Build the pages: python build.py
4. Start a local server: python -m http.server 8000 --directory site
5. Open http://localhost:8000 in your browser.

Change the brand and site description in games.json. Before publishing, replace https://example.com with your real HTTPS domain. The build creates the homepage, category pages, game detail pages, sitemap.xml, and robots.txt in site/.

Add a game
----------
Edit a game entry in games.json. Set a unique slug, title, category, description, controls, colors, and an embed URL that you own or are allowed to use. The current game entries do not have embed URLs, so their pages say Coming soon until an approved game embed is configured.

The site includes no analytics, advertising, paid APIs, or external font downloads.
