"""Building blocks for pages. Content lives in src/content/, one file per part of the site."""
import datetime, html, json, pathlib, re, struct, subprocess

OUT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://swiro.app"
MAIL = "waitlist@swiro.app"
PAGES = {}   # address -> page


def page(path, title, desc, h1, lede, *body, faq=(), faq_title="Questions", related=(), kind="", cta=True, close=None,
         after="", app=None, name=None, hero_class="mint", see=None, hidden=False, published=None, author=None):
    """Adds a page. `name` is its short name in menus and breadcrumbs. `hidden` keeps it out of search."""
    shown = after + "".join(inner for _, inner in body)
    PAGES[path] = dict(path=path, title=title, desc=desc, h1=h1, lede=lede, body=list(body), faq=list(faq), faq_title=faq_title,
                       related=list(related), kind=kind, cta=cta, close=close, after=after, video=list(dict.fromkeys(re.findall(r'data-poster="/assets/video/([a-z]+)\.webp"', shown))), app=app,
                       name=name or h1, hero_class=hero_class, see=see, hidden=hidden, published=published, author=author)


def plain(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s))).strip()


def webp_size(name):
    b = (OUT / f"assets/img/{name}.webp").read_bytes()
    if b[12:16] == b"VP8 ":
        w, h = struct.unpack("<HH", b[26:30]); return w & 0x3FFF, h & 0x3FFF
    if b[12:16] == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    n = int.from_bytes(b[21:25], "little"); return (n & 0x3FFF) + 1, ((n >> 14) & 0x3FFF) + 1


# The app's own colour at the top and bottom edge of a phone screen, carried on into the frame around it.
EDGES = {"deck": ("#eff4f0", "#e6eee9"), "ondeck": ("#eff4f0", "#eff4f0"), "checkin": ("#eef3ef", "#fdffff"), "goal": ("#eef3ef", "#fdffff"),
         "phone-schedule": ("#ecf4ef", "#fdffff"), "phone-swimmer": ("#ecf4ef", "#fdffff"), "phone-times": ("#ecf4ef", "#fdffff"),
         "visit": ("#f7f9f9", "#f7f9f9"), "phone-site-sponsors": ("#ef7b45", "#f7f9f9"), "phone-site-documents": ("#ef7b45", "#071518"), "phone-site-contact": ("#ef7b45", "#f7f9f9")}


def handset(name, screen, below=""):
    """A phone around a picture or recording. Everything in it scales with its width."""
    top, end = EDGES.get(name, ("#fbfdfd", "#fdffff"))
    kind = "clip" if below else "still"
    return f'<div class="{kind} phone"><div class="frame" style="--top:{top};--end:{end}">{screen}</div>{below}</div>'


def shot(name, alt):
    w, h = webp_size(name)
    if h > w:
        return handset(name, f'<img class="shot-phone" src="/assets/img/{name}.webp" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">')
    small = f' srcset="/assets/img/{name}-1200.webp 1200w, /assets/img/{name}.webp {w}w" sizes="(max-width:1360px) 92vw, 1232px"'
    wide = f'<img class="shot" src="/assets/img/{name}.webp"{small} width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">'
    if not (OUT / f"assets/img/{name}-s.webp").exists():
        return wide
    sw, sh = webp_size(f"{name}-s")  # the part of it a phone shows, cut by crops.py
    return f'<picture><source media="(max-width:700px)" srcset="/assets/img/{name}-s.webp" width="{sw}" height="{sh}">{wide}</picture>'


CLIPS = {  # size, seconds, what happens
    "lanes": (2400, 1400, 7, "Dragging a group to another lane", "A coach drags Gold down a lane and half an hour later, then moves Bronze earlier."),
    "meet": (2400, 1400, 13, "Approving meet entries and downloading the files", "An admin approves the last four entries, finalizes the meet and downloads the entry files."),
    "site": (2400, 1400, 18, "Editing and publishing a club website", "An admin types a new headline, changes the lettering, adds a News section that fills itself in, and publishes the site."),
    "visit": (780, 1600, 10, "Scrolling a club website on a phone", "A visitor scrolls down a swim club’s home page on a phone as numbers, dates, a quote and the groups move into place."),
    "bill": (2400, 1400, 13, "Checking and sending a month of club dues", "An admin previews a billing run, opens one family’s charges and issues 13 invoices."),
    "parent": (780, 1600, 11, "Answering a meet from a phone", "A parent says which kids are going to a meet and ticks their events."),
    "deck": (780, 1600, 7, "Taking roll on deck", "A coach marks four swimmers present or absent on a phone."),
    "write": (2400, 1400, 14, "Writing a practice in shorthand", "A coach types six lines of a practice, sees the yardage and effort, and saves it to the library."),
    "ondeck": (780, 1600, 7, "Following a practice on deck", "A coach taps five sets on a phone as they finish, up to 2,600 yards."),
    "fill": (2400, 1400, 13, "Filling a schedule from usual practice times", "An admin adds practices for five groups at once and looks at the lanes booked for the weeks ahead."),
    "cover": (2400, 1400, 9, "Finding cover for a coach", "An admin sees that one coach is at another practice and gives the shift to someone who is free."),
    "checkin": (780, 1600, 10, "Filling in a daily check-in", "A swimmer answers questions about sleep, soreness and mood on a phone and writes a note about a sore shoulder."),
    "hostfile": (2400, 1400, 9, "Publishing a meet from the host’s file", "An admin adds the host’s .ev3 file, looks over the deadlines and limits, and invites 28 swimmers."),
    "results": (2400, 1400, 11, "Importing meet results", "An admin imports an .sd3 file, then opens a team record that fell at the meet."),
    "relays": (2400, 1400, 6, "Changing a relay", "A coach leaves one swimmer out of a medley relay, moves another to backstroke and watches the total change."),
    "besttimes": (2400, 1400, 4, "Opening a best time", "A coach opens one swimmer’s 50 free to see the swims behind it and the next time standard."),
    "place": (2400, 1400, 7, "Approving registrations", "An admin approves two swimmers and puts one of them in Gold."),
    "sign": (780, 1600, 7, "Signing a code of conduct", "A parent confirms their contact details and signs the club’s code of conduct on a phone."),
    "find": (2400, 1400, 6, "Finding a swimmer", "An admin types part of a name in the search box and opens the swimmer’s page."),
    "email": (2400, 1400, 14, "Writing to one group", "An admin writes an email to the Gold families and sees who will get it."),
    "rsvp": (780, 1600, 5, "Answering an event", "A parent adds two guests and says the family is going to the winter social."),
    "shift": (780, 1600, 7, "Taking a volunteer shift", "A parent signs up to time a lane and finishes the family’s hours."),
    "goal": (780, 1600, 8, "Setting a goal time", "A swimmer sets a goal of 1:14.00 in the 100 backstroke on a phone."),
    "import": (2400, 1400, 18, "Importing a club from spreadsheets", "An admin adds three spreadsheets, answers a question about a possible duplicate and imports 18 swimmers.")}


def clip(name):
    w, h, _, _, says = CLIPS[name]
    phone = h > w
    small = "" if phone else f'<source src="/assets/video/{name}-s.mp4" type="video/mp4" media="(max-width:700px)">'
    data = "" if phone else f' data-small="/assets/video/{name}-s.webp"'
    video = f'''<video muted loop playsinline preload="none" width="{w}" height="{h}" data-poster="/assets/video/{name}.webp"{data} aria-label="Recording: {says}">{small}<source src="/assets/video/{name}.mp4" type="video/mp4"></video>'''
    ctl = '<div class="ctl"><button type="button" aria-label="Play recording"></button><span class="bar" aria-hidden="true"><i></i></span></div>'
    return handset(name, video, ctl) if phone else f'<div class="clip wide"><div class="frame">{video}</div>{ctl}</div>'


def paras(text):
    text = re.sub(r"<pre.*?</pre>", lambda m: m[0].replace("\n\n", "\n&#10;"), text, flags=re.S)  # a blank line inside an example isn't a new paragraph
    return "".join(t if t.lstrip().startswith("<") and not re.match(r"<(a|b|em|code)\b", t.lstrip()) else f"<p>{t}</p>"
                   for t in (x.strip() for x in text.strip().split("\n\n")) if t)


def sec(title, text="", pic="", flip=False, tone=None, more=""):
    """One section. Phone pictures sit beside the words, wide ones under them. Blank lines split paragraphs."""
    body = paras(text)
    if pic and ("phone" in pic[:40]):
        inner = f'<div class="wrap beside{" flip" if flip else ""}"><div class="txt"><h2>{title}</h2>{body}</div>{pic}</div>'
    elif pic:
        inner = f'<div class="wrap"><div class="head"><h2>{title}</h2><div class="txt">{body}</div></div>{pic}{more}</div>'
    elif more and body:
        inner = f'<div class="wrap"><div class="head"><h2>{title}</h2><div class="txt">{body}</div></div>{more}</div>'
    elif more:
        inner = f'<div class="wrap"><h2>{title}</h2>{more}</div>'
    else:
        inner = f'<div class="wrap split"><h2>{title}</h2><div class="txt">{body}</div></div>'
    return (tone, inner)


def facts(*rows):
    return '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows) + "</dl>"


def table(head, *rows, cls=""):
    h = "".join(f'<th scope="col">{c}</th>' for c in head)
    if len(head) > 3:  # a phone shows each row as a card, so its cells carry their column's name
        h = h.replace("<th ", '<th role="columnheader" ')
        b = "".join(f'<tr role="row"><th scope="row" role="rowheader">{r[0]}</th>' + "".join(
            f'<td role="cell" data-label="{html.escape(plain(k), quote=True)}"><span>{c}</span></td>' for k, c in zip(head[1:], r[1:])) + "</tr>" for r in rows)
        return f'<div class="scroll"><table class="grid cards {cls}" role="table" aria-label="{plain(head[0]) or "Comparison"}"><thead role="rowgroup"><tr role="row">{h}</tr></thead><tbody role="rowgroup">{b}</tbody></table></div>'
    b = "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="scroll" tabindex="0" role="region" aria-label="Table: {plain(head[0]) or "comparison"}"><table class="grid fits {cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def steps(*rows):
    return '<ol class="steps">' + "".join(f"<li><div><h3>{a}</h3><p>{b}</p></div></li>" for a, b in rows) + "</ol>"


def article(*parts):
    """Long reading: (heading, text) pairs in one measured column with a contents list."""
    ids = [re.sub(r"[^a-z0-9]+", "-", plain(h).lower()).strip("-") for h, _ in parts]
    toc = "".join(f'<li><a href="#{i}">{h}</a></li>' for i, (h, _) in zip(ids, parts))
    body = "".join(f'<section id="{i}"><h2>{h}</h2>{paras(t)}</section>' for i, (h, t) in zip(ids, parts))
    return ("white", f'<div class="wrap read"><nav class="toc" aria-label="On this page"><p>On this page</p><ol>{toc}</ol></nav><div class="prose">{body}</div></div>')


def inapp(title, text, pic=""):
    """Inside a guide: how swiro does the thing the section is about."""
    pic = re.sub(r'sizes="[^"]*"', 'sizes="(max-width:940px) 92vw, 800px"', pic)
    return f'<aside class="inapp"><h3>{title}</h3><p>{text}</p>{pic}</aside>'


def raw(inner, tone=None):
    return (tone, inner)


def link(path, text=None):
    return f'<a href="{path}">{text or "{{" + path + "}}"}</a>'  # the name is filled in once every page is known


# ---------- the live demos ----------
def first_result(text):
    """What the workout box shows before its engine loads: the engine's own answer, worked out now."""
    node = r"""
const fs=require('fs');const d=process.argv[1];require(d+'/wasm_exec.js');
(async()=>{const g=new Go();const {instance}=await WebAssembly.instantiate(fs.readFileSync(d+'/swiro.wasm'),g.importObject);g.run(instance);
process.stdout.write(swiroWorkout(fs.readFileSync(0,'utf8'),'SCY'),()=>process.exit(0))})()"""
    r = subprocess.run(["node", "-e", node, str(OUT / "assets/demo")], input=text, capture_output=True, text=True, check=True)
    json.loads(r.stdout)
    return r.stdout.replace("<", "\\u003c")


TUESDAY = """Warmup:
400 choice
4x100 IM drill/swim @1:50 EN1
Main:
3 x {4x100 free @1:20 EN2, 100 easy}
8x50 fly @:50, odds fast evens easy
Cooldown: 200 easy"""
SPRINT = """Warmup:
300 choice
6x50 kick w/ fins @1:00
Main:
4 rounds:
  2x25 free @:40 SP3
  50 easy rest 1:00
  100 free @2:30 SP1
Cooldown: 200 easy"""
LITTLE = """Warmup: 100 choice
Kick:
4x25 kick w/ board rest :20
Main:
6x25 free @:45 EN1
4x25 back rest :15 EN1
Cooldown: 50 easy"""
DISTANCE = """Warmup:
600 choice
8x50 drill/swim @:55 EN1
Main:
3x500 free @6:30 EN2
10x100 pull w/ paddles and buoy @1:20 EN1
6x50 free @:45 SP1
Cooldown: 300 easy"""


def workout(start, name="practice"):
    fills = "".join(f'<button type="button" class="chip" data-fill="{html.escape(t, quote=True)}">{n}</button>'
                    for n, t in [("Threshold Tuesday", TUESDAY), ("Sprint day", SPRINT), ("8 and unders", LITTLE), ("Clear it", "")])
    course = "".join(f'<label><input type="radio" name="course" value="{c}"{" checked" if c == "SCY" else ""}><span>{c}</span></label>' for c in ("SCY", "SCM", "LCM"))
    return f'''<div class="wrap" data-workout>
  <div class="demo">
    <div class="write"><label class="cap" for="{name}">Type a practice</label>
      <textarea id="{name}" spellcheck="false" autocapitalize="off" autocomplete="off" rows="10">{html.escape(start)}</textarea>
      <div class="fills">{fills}</div></div>
    <div class="result"><div class="sum"><p aria-live="polite"><span data-total></span><span data-meta></span></p>
        <div class="seg" role="radiogroup" aria-label="Course">{course}</div></div>
      <ul class="errors" aria-live="polite"></ul>
      <div class="sets" tabindex="0" role="region" aria-label="The practice as swimmers see it"></div></div>
    <div class="strip" aria-hidden="true"></div>
  </div>
  <div class="demo-foot"><div class="zone-key"></div></div>
  <script type="application/json">{first_result(start)}</script>
</div>'''


MEET = '''<div class="meet" data-meet>
  <div class="left">
    <label class="drop"><input type="file" multiple accept=".hyv,.ev3,.zip"><b>Drop a meet file here</b><span>or choose a .hyv, .ev3 or .zip</span></label>
    <button type="button" class="chip" data-sample>Use our sample meet</button>
    <p class="meet-msg" role="status"></p>
    <div class="who"><label for="age">Swimmer’s age on meet day</label>
      <div class="row"><output for="age">11</output><input id="age" type="range" name="age" min="5" max="18" value="11"></div>
      <div class="seg" role="radiogroup" aria-label="Girl or boy"><label><input type="radio" name="sex" value="F" checked><span>Girl</span></label><label><input type="radio" name="sex" value="M"><span>Boy</span></label></div></div>
  </div>
  <div class="right"><div class="meet-view" hidden><h3 class="meet-name"></h3><p class="meet-info"></p><p class="tally" aria-live="polite"></p><div class="events"></div></div></div>
</div>'''
