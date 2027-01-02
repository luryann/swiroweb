# swiro marketing site

Plain HTML, CSS and JS, 64 pages.

- **Words:** `src/content/`, one file per part of the site; the menu, footer and old addresses are in `menu.py`. Then run `python3 src/site.py` (needs Node). Don't edit the HTML, it is overwritten.
- **The build stops** on a dead link, a missing picture or alt text, a title or description that is too long, short or repeated, or a page fewer than two others link to.
- **It also writes** `sitemap.xml`, `robots.txt`, `llms.txt`, `_redirects` and the structured data. `src/dates.json` remembers when each page last changed; commit it.
- **New page or heading:** run `node src/share-images.cjs`, then `site.py` again, for the picture shown when a link is shared.
- **Preview:** `python3 -m http.server 4400`, then http://localhost:4400
- **Calculators:** `assets/tools.js`, tested by `node src/test-tools.cjs`.
- **Demos:** `src/build-demo.sh` compiles the app's parsers to `assets/demo/swiro.wasm`. Run it, then `site.py`, after those parsers change.
- **Pictures and recordings:** the real app with a made-up club. Wide pictures need a `-1200.webp` copy. Recordings are 60 frames a second; the `-s` files are closer cuts for phones. Phone pictures and recordings are both 780 by 1600 (a 390 by 800 screen), so phones side by side match. A new phone picture or recording whose top or bottom edge isn't white needs its two colours in `EDGES` (`src/kit.py`), so the frame matches.
- **The sample website:** the pictures of the website editor show a second made-up club, Marlin Cove Aquatics. Its address in `phone-site-search` was changed from the test computer’s to app.swiro.app.
- **Hosting:** GitHub Pages, from the `main` branch of `luryann/swiroweb`. `CNAME` holds the domain. `.nojekyll` must stay. `SITE` in `src/kit.py` is the address search engines are given (swiro.app). `_headers` and `_redirects` only work on Cloudflare Pages.
- **Newsroom:** posts go in `src/content/newsroom.py`, which has an example at the top. The old `/blog/` address forwards to it.
- **Privacy:** `/privacy/` says the site sets no cookies, saves nothing and has no analytics. Change it before adding anything that does.
- The waitlist form opens an email to waitlist@swiro.app, which the visitor has to send.

A phone shows part of each wide picture, because a whole desktop screen can't be read that small. `python3 src/crops.py` cuts them; add a box there for a new picture.
