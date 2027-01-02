#!/usr/bin/env python3
"""Writes every page of swiroFrontend/, the sitemap and the host's settings.   python3 src/site.py
Words are in src/content/. """
import datetime, hashlib, html, importlib, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit import CLIPS, MAIL, OUT, PAGES, SITE, plain

for part in ("core", "features", "people", "compare", "calculators", "guides", "newsroom"):
    importlib.import_module(f"content.{part}")
from content.menu import FOOT, MENU, MOVED

def named(x):
    """Fills in the page names that link() left open."""
    if isinstance(x, str): return re.sub(r"\{\{(/[^}]*)\}\}", lambda m: PAGES[m[1]]["name"], x)
    return type(x)(map(named, x)) if isinstance(x, (list, tuple)) else x


for p in PAGES.values():
    p.update({k: named(p[k]) for k in ("lede", "body", "faq", "close", "after")})

HUBS = {"features": "/features/", "for": "/for/", "compare": "/compare/", "tools": "/tools/", "guides": "/guides/", "newsroom": "/newsroom/"}
asset = lambda f: f"/assets/{f}?v=" + hashlib.sha256((OUT / "assets" / f).read_bytes()).hexdigest()[:10]
name = lambda p: html.escape(PAGES[p]["name"], quote=False)


def crumbs(p):
    """Home, then the part of the site, then the page."""
    parts = p["path"].strip("/").split("/")
    trail = ["/"] + ([HUBS[parts[0]]] if len(parts) > 1 else []) + [p["path"]]
    return [] if p["path"] == "/" else trail


def menu(here):
    out = []
    for label, top, links in MENU:
        if not links:
            out.append(f'<a href="{top}"{" aria-current=page" if top == here else ""}>{label}</a>')
            continue
        inside = here == top or here in [l for _, ls in links for l in ls]
        cols = "".join(f'<div>{f"<p>{h}</p>" if h else ""}<ul>' + "".join(
            f'<li><a href="{l}"{" aria-current=page" if l == here else ""}>{name(l)}</a></li>' for l in ls) + "</ul></div>" for h, ls in links)
        out.append(f'<details class="drop-menu{" here" if inside else ""}"><summary>{label}</summary><div class="panel"><div class="cols">{cols}</div><a class="all" href="{top}">{name(top)}</a></div></details>')
    return "".join(out)


def schema(p):
    url = SITE + p["path"]
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "swiro", "url": SITE + "/", "logo": SITE + "/assets/icon-512.png", "email": MAIL}
    g = [org, {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "swiro", "publisher": {"@id": SITE + "/#org"}}]
    web = {"@type": "WebPage", "@id": url, "url": url, "name": p["title"], "description": p["desc"], "isPartOf": {"@id": SITE + "/#site"},
           "inLanguage": "en-US", "dateModified": p["date"]}
    if p["path"] in ("/", "/pricing/"):
        g.append({"@type": "SoftwareApplication", "@id": SITE + "/#app", "name": "swiro", "url": SITE + "/", "applicationCategory": "BusinessApplication",
                  "operatingSystem": "Web", "description": PAGES["/"]["desc"], "publisher": {"@id": SITE + "/#org"},
                  "offers": {"@type": "Offer", "price": "179.00", "priceCurrency": "USD", "url": SITE + "/pricing/",
                             "priceSpecification": {"@type": "UnitPriceSpecification", "price": "179.00", "priceCurrency": "USD", "unitCode": "MON"}}})
    if p["kind"] == "article":
        g.append({"@type": "Article", "headline": plain(p["h1"]), "description": p["desc"], "mainEntityOfPage": {"@id": url}, "dateModified": p["date"],
                  "datePublished": p["first"], "image": SITE + p["og"], "author": {"@type": "Person", "name": p["author"][0], "jobTitle": p["author"][1], "worksFor": {"@id": SITE + "/#org"}} if p["author"] else {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}})
    if p["app"]:
        g.append({"@type": "WebApplication", "name": p["app"], "url": url, "description": p["desc"], "applicationCategory": "SportsApplication",
                  "operatingSystem": "Any", "browserRequirements": "Requires JavaScript", "isAccessibleForFree": True,
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": SITE + "/#org"}})
    for v in p["video"]:
        _, _, secs, title, says = CLIPS[v]
        g.append({"@type": "VideoObject", "name": title, "description": says, "thumbnailUrl": f"{SITE}/assets/video/{v}.webp",
                  "contentUrl": f"{SITE}/assets/video/{v}.mp4", "uploadDate": "2026-12-31T00:00:00-08:00", "duration": f"PT{secs}S"})
    trail = crumbs(p)
    if trail:
        web["breadcrumb"] = {"@id": url + "#crumbs"}
        g.append({"@type": "BreadcrumbList", "@id": url + "#crumbs", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": "Home" if t == "/" else plain(PAGES[t]["name"]), "item": SITE + t} for i, t in enumerate(trail)]})
    if p["faq"]:
        g.append({"@type": "FAQPage", "@id": url + "#questions", "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in p["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": g + [web]}, ensure_ascii=False).replace("<", "\\u003c")


def main_html(p):
    trail = crumbs(p)
    nav = "" if not trail else '<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>' + "".join(
        f'<li><a href="{t}">{"Home" if t == "/" else name(t)}</a></li>' for t in trail[:-1]) + f'<li aria-current="page">{name(p["path"])}</li></ol></nav>'
    ask = f'<a class="btn" href="{p["see"][0]}">{p["see"][1]}</a>' if p["see"] else "" if not p["cta"] else '<a class="btn" href="/waitlist/">Join the waitlist</a>'
    lede = f'<p class="lede">{p["lede"]}</p>' if p["lede"] else ""
    out = [f'<section class="{p["hero_class"]}">{nav}<div class="wrap open"><h1>{p["h1"]}</h1><div class="side">{lede}{ask}</div></div>{p["after"]}</section>']
    tones, i = ["white", "", "sky", "white", "", "white"], 0
    last = None
    for tone, inner in p["body"]:
        if tone is None:
            tone = tones[i % len(tones)]
            if tone == last: i += 1; tone = tones[i % len(tones)]
            i += 1
        out.append(f'<section class="band {tone}">{inner}</section>'); last = tone
    if p["faq"]:
        t = "" if last == "white" else "white"; last = t
        d = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"])
        out.append(f'<section class="band {t}"><div class="wrap qa"><h2>{p["faq_title"]}</h2><div>{d}</div></div></section>')
    if p["related"]:
        t = "" if last == "white" else "white"
        r = "".join(f'<li><a href="{l}"><b>{name(l)}</b><span>{PAGES[l]["desc"]}</span></a></li>' for l in p["related"])
        out.append(f'<section class="band slim {t}"><div class="wrap"><h2 class="small">Read next</h2><ul class="next">{r}</ul></div></section>')
    if p["close"]:
        h, t = p["close"]
        out.append(f'<section class="band dark on-dark"><div class="wrap head last"><h2>{h}</h2><div class="txt"><p class="lede">{t}</p><a class="btn" href="/waitlist/">Join the waitlist</a></div></div></section>')
    return "\n".join(out)


def document(p, body):
    url, t, d = SITE + p["path"], html.escape(p["title"]), html.escape(p["desc"])
    lost = p["path"] == "/404.html"
    extra = f'<script src="{asset("tools.js")}" defer></script>' if p["app"] else ""
    foot = "".join(f'<details open><summary>{h}</summary><ul>' + "".join(f'<li><a href="{l}">{name(l)}</a></li>' for l in ls) + "</ul></details>" for h, ls in FOOT)
    index = '<meta name="robots" content="noindex">' if lost or p["hidden"] else f'<link rel="canonical" href="{url}">\n<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">'
    return f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
{index}
<meta property="og:type" content="{"article" if p["kind"] == "article" else "website"}">
<meta property="og:site_name" content="swiro">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{SITE}{p["og"]}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(plain(p["h1"]))}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#74d2be">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="{asset("styles.css")}">
<script type="application/ld+json">{schema(p)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="{p["hero_class"]}"><div class="wrap top">
  <a class="brand" href="/" aria-label="swiro home"><img src="/assets/logo-black.svg" alt="swiro" width="148" height="32"></a>
  <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav id="nav" aria-label="Main">{menu(p["path"])}<a class="btn" href="/waitlist/">Join the waitlist</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot on-dark"><div class="foot-mark" aria-hidden="true"></div><div class="wrap">
  <div class="foot-cols">{foot}</div>
  <div class="foot-end"><a href="mailto:{MAIL}">{MAIL}</a>
  <small>The club, families and swimmers in the pictures and recordings are made up. Other product names belong to their owners, and swiro isn’t connected with them.</small></div>
</div></footer>
<script src="{asset("main.js")}" defer></script>{extra}
</body>
</html>
'''


def relative(path, doc):
    """Links without a leading slash, so the site also works in a subfolder such as github.io/swiroweb/."""
    if path == "/404.html": return doc  # shown at any address, so it can't be relative
    up = "../" * path.strip("/").count("/") + ("../" if path != "/" else "") or "./"
    doc = re.sub(r'((?:href|src|srcset|data-poster|data-small)=")/(?!/)', lambda m: m[1] + up, doc)
    return re.sub(r'(w, )/(assets/)', lambda m: m[1] + up + m[2], doc)


def check(written):
    """Stops the build when a page would be weak in search or has a dead link."""
    bad, seen, into = [], {}, {k: set() for k in PAGES}
    for path, doc in written.items():
        p = PAGES[path]; say = lambda m: bad.append(f"{path}: {m}")
        if path == "/404.html": continue
        if not 25 <= len(p["title"]) <= 62: say(f'title is {len(p["title"])} characters')
        if not 90 <= len(p["desc"]) <= 160: say(f'description is {len(p["desc"])} characters')
        for k in ("title", "desc", "h1"):
            if (k, p[k]) in seen: say(f"same {k} as {seen[k, p[k]]}")
            seen[k, p[k]] = path
        if doc.count("<h1") != 1: say("needs exactly one h1")
        main = doc.split('<main id="main">')[1].split("</main>")[0]
        for u in re.findall(r'(?:href|src|poster)="([^"]+)"', doc) + re.findall(r'(/assets/[\w./-]+) \d+w', doc):
            if re.match(r"https?:|mailto:", u): continue
            a, _, frag = u.partition("#"); a = a.split("?")[0]
            if a.endswith("/"):
                if a not in PAGES: say(f"dead link {u}"); continue
                if f'"{a}' in main and a != path: into[a].add(path)
            elif a and not (OUT / a.lstrip("/")).exists(): say(f"missing file {u}")
            if frag and f'id="{frag}"' not in written.get(a or path, ""): say(f"no such place {u}")
        for m in re.findall(r"<img[^>]*>", doc):
            if not re.search(r'alt="[^"]{3,}"', m): say(f"picture without words: {m[:80]}")
        json.loads(re.search(r'ld\+json">(.*?)</script>', doc).group(1))
    for k, v in into.items():
        if len(v) < 2 and k not in ("/", "/404.html", "/privacy/") and not k.startswith("/newsroom/"): bad.append(f"{k}: only {len(v)} pages link to it from their text")
    return bad


def main():
    today = datetime.date.today().isoformat()
    log = OUT / "src/dates.json"
    dates = json.loads(log.read_text()) if log.exists() else {}
    written = {}
    for path, p in PAGES.items():
        slug = path.strip("/").replace("/", "-").replace(".html", "") or "home"
        p["og"] = f"/assets/og/{slug}.png"
        if not (OUT / p["og"].lstrip("/")).exists(): p["og"] = "/assets/link-preview.png"
        p["date"] = p["first"] = today
        body = main_html(p)
        mark = hashlib.sha256((p["title"] + p["desc"] + body).encode()).hexdigest()[:16]
        old = dates.get(path)
        if old: p["first"] = old["first"]
        if old and old["mark"] == mark: p["date"] = old["date"]
        if p["published"]: p["first"] = p["published"]
        dates[path] = {"mark": mark, "date": p["date"], "first": p["first"]}
        written[path] = document(p, body)
    bad = check(written)
    if bad:
        print("\n".join(bad)); sys.exit(f"{len(bad)} problems, nothing written")
    for path, doc in written.items():
        f = OUT / (path.strip("/") if path.endswith(".html") else path.strip("/") + "/index.html").lstrip("/")
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(relative(path, doc), encoding="utf-8")
    for a in ("/walkthrough/", "/blog/"):  # GitHub Pages ignores _redirects, and this address has been public
        f = OUT / a.strip("/") / "index.html"; f.parent.mkdir(exist_ok=True)
        f.write_text(f'<!doctype html><html lang="en-US"><meta charset="utf-8"><title>Moved | swiro</title><link rel="canonical" href="{SITE}{MOVED[a]}"><meta http-equiv="refresh" content="0; url=..{MOVED[a]}"><p>This page is now at <a href="..{MOVED[a]}">{SITE}{MOVED[a]}</a>.</p></html>\n', encoding="utf-8")
    (OUT / "CNAME").write_text(SITE.split("//")[1] + "\n")  # tells GitHub Pages the domain
    log.write_text(json.dumps({k: dates[k] for k in PAGES}, indent=1) + "\n")
    real = [p for k, p in PAGES.items() if k != "/404.html" and not p["hidden"]]
    shots = lambda p: "".join(f"<image:image><image:loc>{SITE}{s}</image:loc></image:image>" for s in dict.fromkeys(re.findall(r'<img class="shot[^>]*src="([^"]+)"', written[p["path"]])))
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' +
        "".join(f'<url><loc>{SITE}{p["path"]}</loc><lastmod>{p["date"]}</lastmod>{shots(p)}</url>\n' for p in real) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /src/content/\n\nSitemap: {SITE}/sitemap.xml\n")
    (OUT / "llms.txt").write_text("# swiro\n\n> " + PAGES["/"]["desc"] + "\n\n" + "\n".join(f'- [{plain(p["name"])}]({SITE}{p["path"]}): {p["desc"]}' for p in real) + "\n")
    (OUT / "_redirects").write_text("".join(f"{a} {b} 301\n" for a, b in MOVED.items()))
    words = sorted((len(plain(re.sub(r"<script.*?</script>", "", main_html(p), flags=re.S)).split()), p["path"]) for p in real)
    print(len(real), "pages,", sum(w for w, _ in words), "words. Shortest:", words[:4])


if __name__ == "__main__":
    main()
