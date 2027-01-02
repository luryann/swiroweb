"""The newsroom. Posts go under the "posts" line, newest first. Then run  python3 src/site.py"""
# post("first-day-of-season", "What we changed for the first day of the season", "2027-01-15",
#   "One or two sentences, 90 to 160 characters. They show under the title, on the newsroom page and in search results.",
#   """First paragraph. Leave a blank line between paragraphs.
#
# ## A heading
#
# Links look like <a href="/pricing/">this</a>.""")
from kit import *

POSTS = []
AUTHOR = ("Ryan Lu", "Founder")


def post(slug, title, date, desc, text):
    POSTS.append((f"/newsroom/{slug}/", title, date, desc, text))


# ---------- posts ----------
post("why-i-started-building-swiro", "Why I started building swiro", "2027-01-01",
  "I swam for nine years, I run timing at meets for my old team, and I wanted to put my coding to use. This is how that turned into swim club software.",
  f"""I’d like to tell you there was one big moment that lit a lightbulb in my head, but unfortunately there wasn’t. I knew how to code and wanted to build something cool with it, and swimming is the thing I know best outside of a computer.

I swam for nine years. For most team-related business, the emails went to my parents and I found out on deck from my coaches. I was still annoyed by the ancient software we had, and coaches and parents have complained to me about theirs too.

I don’t swim anymore, but I do run the timing system at meets for my old team. I don’t have a dramatic story from that either. Mostly it’s thinking on the spot followed by sheer panic for 5 minutes, and some days it’s a two-person job with just me doing it. That’s true of a lot of jobs at a swim club. Entries, dues and volunteer shifts all land on somebody who also has a day of their own to get through.

## Why “swiro”?

swiro wasn’t always the name. In the beginning, it was actually called “aquify”. Then I checked the USPTO and realized the name was already in use for various pool &amp; swimming related businesses, and scrapped it. After exploring hundreds of potential names, I eventually landed on “swiro” (pronounced SWEE-roh). I ultimately settled on it due to its meaning and history. It’s derived from the Japanese word suiro, which translates to approximately “waterway” or “water channel”. It felt right to me that a swim club management application would be named after something water-related. So swiro it was.

## It got bigger than I planned for

The first running build of swiro ran sometime in March 2026. It looked really ugly, and nothing really worked. When I first started, it looked relatively simple. I can tell you what a club needs in one sentence, which is a list of swimmers, contact information for families, a way into meets and a way to pay. Then you actually start building it and quickly realize every what-if scenario had its own separate what-if. There were layers to it.

What happens to the bill when a swimmer changes groups on the 14th? Which age group is a kid in if their birthday is on the second day of the meet? If a phone loses signal on deck halfway through roll call, where do the marks go? I knew some of these from swimming. Others I only found by building the wrong thing first, scratching my head, then realizing my mistake.

## My laptop did not enjoy it

My favorite bug had nothing to do with swimming. In programming, you have tests for your code to make sure it does what it’s intended to do. In this case, a test failed, and when a test fails it prints what it expected and what it got instead. This one tried to print a button from a web page. The button was connected to the page, and the page was connected to everything else, so it kept printing. It got to 190 GB of memory on a laptop that has 16. I very quickly found out that my MacBook was running out of memory and fixed it swiftly. I thought I fixed it, whew!

Then it happened again. Now there’s a small piece of code whose only job is to stop a test before it eats my MacBook again.

## Where it is now

It works, it’s new, and there’s plenty it doesn’t do yet. I’m going to use this page to write about what I’m building and what I get wrong, starting with {link("/newsroom/making-a-meet-in-under-a-minute/", "meet files")}. We’re currently in the Release Candidate stage, and we aim to launch sometime this year, in 2027.

If you do one of those jobs at your club, I’d like to hear what drives you crazy about it. Write to <a href="mailto:{MAIL}">{MAIL}</a>. I’ll respond, I promise.""")

post("making-a-meet-in-under-a-minute", "Getting a new meet down to under a minute", "2027-01-01",
  "What’s inside the file a meet host sends, why I stopped making people fill in a form, and two things I had wrong about it along the way.",
  f"""Usually, when a host sends out a meet, there’s a file with it that ends in .ev3 or .hyv. They look mysterious and they’re plain text. This is one line from a sample I made.

<pre tabindex="0">1;1;F;1;I;G;11;12;200;A;0;;;N;7.5;;;;;;;1;1;1;08:30AM;Y;3;3;0;0</pre>

To decode that in simple English, that’s event 1, girls 11 to 12, 200 free, $7.50, in the session that starts at 8:30. My sample has 60 lines like that. Everything a club needs to know about the events has already been typed once, by the host, so nobody should have to type it again.

## The form was the slow part

Reading the file was fine early on. However, the trouble was the page around it, which still asked for everything a meet could possibly have. In December I went back and asked myself, “What does the file not know?”

It turns out it’s a short list. Who’s invited, when families have to answer, where the entries go and when, and how many events each swimmer gets.

So now you drop the file in and get those few things written as sentences, with a guess already in each one. You fix the guesses that are wrong and publish.

{clip("hostfile")}

That recording is nine seconds, with a made-up club. It was also made by someone who knew what was coming. If you read everything properly it’s still under a minute.

## Yards or meters

As much as I’d like to say my code is flawless, I had this one wrong from May until the end of November. There’s a code near the top of an .ev3 file that looks like it tells you the course, and that’s what I used. It doesn’t. It says the same thing whatever pool the meet is in. The real answer is on every event’s own line, in the 26th spot. In the line above it’s the Y near the end.

A wrong course is a nasty mistake because nothing looks broken. You get a perfectly normal meet with the wrong seed times.

## Who’s hosting

The file doesn’t say who the host is. For a while, the code I wrote had been filling in the club’s own name, which seemed helpful but was sorely wrong for every away meet. Looking back, even an empty box would have been better because people notice an empty box. Now it suggests whoever hosted the last time you swam at that pool, and if it has no idea it leaves the box blank and makes you fill it in.

## What I still don’t trust

Hosts often send both kinds of file for one meet, and the two are supposed to match. However, swiro still compares them and if there’s a difference, they are displayed because I don’t want to quietly pick one over the other. If yours don’t match, ask the host.

If you’re curious what’s in your own host’s file, the {link("/tools/meet-file-viewer/", "meet file viewer")} opens it in your browser. You don’t need an account and everything is processed on your own device. I never see it, and I’m not interested in it regardless.""")

post("coaches-messaging-swimmers", "The messaging rule I got wrong", "2027-01-01",
  "When I swam, coaches told us things on deck and emailed our parents. Building messages meant learning the rules for writing to kids, and I missed two cases.",
  f"""When I was swimming, coaches told us things on deck and everything else went to my parents by email. Nobody needed an app for that, and it was dead simple. Until you skip a practice, and the email goes to spam, and now you’re getting yelled at by your coach for not listening.

With swiro, it’s different, because now, a coach can write to a kid directly. This, however, comes with restrictions. USA Swimming registered clubs follow a policy called MAAPP, the Minor Athlete Abuse Prevention Policy. When a coach writes to one swimmer under 18, a parent or another adult in the family has to be copied in it. Messages go out between 5 a.m. and 10 p.m., unless it’s an emergency or the team is traveling to compete. A parent can also ask in writing for no messages at all.

I’m only a software developer who used to swim, so please don’t take the policy from me. It’s on <a href="https://www.usaswimming.org/maapp">USA Swimming’s site</a>, and your safe sport coordinator will know it better than I do.

## The easy part

I didn’t want a “copy the parent” button, because that’s too simple; sooner or later someone will forget to press it. So, instead, private messages between a coach and a swimmer don’t exist in swiro. A conversation is about a swimmer, and the parents and staff can all read it.

Hours were simple too. If a coach presses Enter at 10:40 at night, to a swimmer under 18 with a login, swiro will stop it and keep what they typed. They can say it’s an emergency or that they’re traveling, and then it goes, with the reason saved.

## The two cases I missed

Before staff can write to a swimmer with a login, swiro runs a check that makes sure a parent can read it. My first version was happy if the family had an email address on file. However, I quickly realized an address somebody on staff typed in doesn’t prove a parent can open the conversation. It might be old, or have a typo. Now it only counts if a parent has their own working login.

The other one took me longer to see. A parent can switch messages off for their child, and I’d treated that as the kid not being there, so the hours didn’t apply. But if the parent switches it back on, the kid can read everything written in the meantime, including whatever came in at midnight. So the hours apply either way now.

Both were fixed on January 1, the day I’m writing this. Neither one would ever have shown up as an error. The messages would have gone through and looked fine.

## What it can’t help with

swiro can’t see your Instagram group chat. If half the team is in one with a coach, none of this applies there, and that’s a conversation for your club to have.

It also doesn’t know that a coach might be a swimmer’s aunt. The real policy has exceptions for cases like that and swiro has none. I’d rather it be too strict here.

If you work with MAAPP and I’ve got something wrong, please tell me at <a href="mailto:{MAIL}">{MAIL}</a>.""")

post("things-id-want-to-know", "What I’d want to know before trusting swiro", "2027-01-01",
  "I’m asking clubs to put kids’ names and parents’ money into something I built. Here are the questions I’d ask, and my answers.",
  f"""If someone I’d never heard of asked my old team to put every swimmer’s birthday into their software, I’d have questions. But now that’s me, so here are the answers I’d want.

## Can you look at our club?

Yes. If something breaks, I may need to open your club’s admin dashboard to fix it. I have to type a reason in my audit log first, and for safety, it automatically terminates by itself after an hour. For transparency, your club’s own log shows that it was opened, why, and anything that was changed.

## What does it really cost?

It’s $179 a month, and then there are card fees, which people tend to forget. They’re 3.5% plus 30 cents for a card and 1.7% from a bank account. For a club with 80 families paying $180 a month, mostly by card, that’s about $396 in fees. It’s more than the software. I’d want to hear that before signing up, so it’s on the {link("/pricing/", "pricing page")} right next to the price. I dislike surprises hidden in fine print as much as any other person; I’d much rather be upfront and honest about it instead.

## What’s missing right now?

There are no text messages. QuickBooks stuff gets imported from a file you download. Phone apps are coming, and I won’t give a date because I don’t have one I believe yet.

When I wrote the pages {link("/compare/", "comparing swiro with other software")}, some rows came out with a no or missing on our side. Yes, it hurts to see, but they’re still there because I genuinely believe in transparency and trust.

## Who else uses it?

It’s new, so there are no quotes from happy clubs on this site. We haven’t released it yet (as of 01/2027). I could have made some up, since plenty of websites look like they did. However, as I emphasized earlier on transparency and trust, I’ll put real ones up when there are real ones.

## What if we leave?

You will get a full copy of your data, and then it’s deleted. I think leaving should be easy. I believe that if the only reason you stay is because your times and information are stuck here, then I haven’t built anything good.

## What if you get something wrong?

I will, and I already have. The {link("/newsroom/coaches-messaging-swimmers/", "messaging post")} is about a safety rule I got wrong twice. I’d like to keep writing those up here, because it’s the only way you’d know how I handle it.

If there’s a question I’ve skipped, ask me at <a href="mailto:{MAIL}">{MAIL}</a>.""")


# ---------- the pages ----------
def day(date):
    d = datetime.date.fromisoformat(date)
    return f'<time datetime="{date}">{d:%B} {d.day}, {d.year}</time>'


for path, title, date, desc, text in POSTS:
    first, *rest = re.split(r"(?m)^## (.+)$", text)
    body = f"<section><p>By {AUTHOR[0]}, {AUTHOR[1]}<br>{day(date)}</p>{paras(first)}</section>" + "".join(f"<section><h2>{h}</h2>{paras(t)}</section>" for h, t in zip(rest[::2], rest[1::2]))
    page(path, title + " | swiro", desc, title, desc,
      raw(f'<div class="wrap"><div class="prose" style="max-width:800px">{body}</div></div>', "white news"),
      kind="article", cta=False, published=date, author=AUTHOR)

page("/newsroom/", "Newsroom: news and stories for swim clubs | swiro",
  "News and articles from swiro, software for running a swim club, for the coaches, treasurers and parents who keep a club going.",
  "Newsroom", "",
  raw('<div class="wrap">' + ('<ul class="next big">' + "".join(f'<li><a href="{p}"><b>{t}</b><span>{day(d)}</span><span>{s}</span></a></li>' for p, t, d, s, _ in POSTS) + "</ul>"
      if POSTS else '<p class="lede">Nothing here yet.</p>') + "</div>", "white news"),
  cta=False, hidden=not POSTS)
