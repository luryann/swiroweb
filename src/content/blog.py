"""The blog. Posts go under the "posts" line, newest first. Then run  python3 src/site.py"""
# post("first-day-of-season", "What we changed for the first day of the season", "2027-01-15",
#   "One or two sentences, 90 to 160 characters. They show under the title, on the blog page and in search results.",
#   """First paragraph. Leave a blank line between paragraphs.
#
# ## A heading
#
# Links look like <a href="/pricing/">this</a>.""")
from kit import *

POSTS = []


def post(slug, title, date, desc, text):
    POSTS.append((f"/blog/{slug}/", title, date, desc, text))


# ---------- posts ----------


# ---------- the pages ----------
def day(date):
    d = datetime.date.fromisoformat(date)
    return f'<time datetime="{date}">{d:%B} {d.day}, {d.year}</time>'


for path, title, date, desc, text in POSTS:
    body = re.sub(r"(?m)^## (.+)$", r"<h2>\1</h2>", text)
    page(path, title + " | swiro", desc, title, desc,
      raw(f'<div class="wrap"><div class="prose"><section><p>{day(date)}</p>{paras(body)}</section></div></div>', "white"),
      kind="article", cta=False, published=date)

page("/blog/", "The swiro blog for swim clubs and coaches | swiro",
  "Posts from the people who make swiro, software for running a swim club, for the coaches, treasurers and parents who keep a club going.",
  "Blog", "",
  raw('<div class="wrap">' + ('<ul class="next big">' + "".join(f'<li><a href="{p}"><b>{t}</b><span>{day(d)}</span><span>{s}</span></a></li>' for p, t, d, s, _ in POSTS) + "</ul>"
      if POSTS else '<p class="lede">No posts yet.</p>') + "</div>", "white"),
  cta=False, hidden=not POSTS)
