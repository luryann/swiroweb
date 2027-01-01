"""Free tools. The sums are in assets/tools.js and are tested by src/test-tools.cjs."""
from kit import *
from content.menu import TOOLS

seg = lambda name, label, opts, on: f'<div class="seg" role="radiogroup" aria-label="{label}">' + "".join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v == on else ""}><span>{t}</span></label>' for v, t in opts) + "</div>"
COURSES = [("SCY", "Yards"), ("SCM", "Short course meters"), ("LCM", "Long course meters")]
field = lambda label, name, value, mode="text", extra="": f'<label class="f">{label}<input name="{name}" value="{value}" inputmode="{mode}" autocomplete="off" {extra}></label>'
pick = lambda label, name, opts, on: f'<label class="f">{label}<select name="{name}">' + "".join(f'<option value="{v}"{" selected" if v == on else ""}>{t}</option>' for v, t in opts) + "</select></label>"

EVENTS = [(f"{d} {s}", f"{d} {n}") for s, n, ds in [("free", "Free", (50, 100, 200)), ("dist", "Free", ()), ("back", "Back", (50, 100, 200)), ("breast", "Breast", (50, 100, 200)), ("fly", "Fly", (50, 100, 200)), ("im", "IM", (200, 400))] for d in ds]
EVENTS[3:3] = [("500 free", "500 yd or 400 m Free"), ("1000 free", "1000 yd or 800 m Free"), ("1650 free", "1650 yd or 1500 m Free")]

conv = f'''<div class="wrap under"><form class="tool" data-tool="convert">
 <div class="in">{pick("Event", "event", EVENTS, "100 free")}{field("Time", "time", "1:02.28", "text", 'aria-describedby="conv-msg"')}
 <fieldset><legend>Swum in</legend>{seg("from", "Course it was swum in", COURSES, "SCY")}</fieldset><p class="msg" id="conv-msg" role="status"></p></div>
 <div class="out" aria-live="polite"><div data-out></div><p class="sum" data-sum></p></div></form></div>'''

page("/tools/swim-time-converter/", "Swim time converter: yards to meters, LCM, SCM | swiro",
  "Convert swim times between short course yards, short course meters and long course. Shows the sum it used and explains why conversions are estimates.",
  "Swim time converter for yards and meters",
  "Type a time and see what it’s worth in the other two courses, with the sum written out so you can check it.",
  sec("How the conversion works", """This uses the factors that age group meets have used for seeding for years. Going from yards to short course meters multiplies the time by 1.11, because a 25-meter pool is that much longer. Going on to long course adds a little for each wall you no longer get to push off.

That extra time depends on the stroke. For every 50 it adds 0.8 seconds in freestyle and IM, 0.7 in fly, 0.6 in back and 1.0 in breast.

The distance events work differently because the races aren’t the same length. A 500 in yards becomes a 400 in meters, so the time is multiplied by 0.8925. The 1000 becomes the 800 with the same number. The 1650 becomes the 1500 with 1.02.""", tone="white"),
  raw(f'''<div class="wrap"><div class="head"><h2>Some common times</h2><p>All in freestyle, worked out with the same factors as the converter.</p></div><div data-common>{table(("Yards", "Short course meters", "Long course meters"), ("50 in 25.00", "27.75", "28.55"), ("50 in 30.00", "33.30", "34.10"), ("100 in 55.00", "1:01.05", "1:02.65"), ("100 in 1:05.00", "1:12.15", "1:13.75"), ("200 in 2:10.00", "2:24.30", "2:27.50"), ("500 in 5:30.00", "400 in 4:48.13", "400 in 4:54.53"))}</div></div>''', "sky"),
  sec("Why your real time will be different", """A conversion is an average swimmer’s answer. A swimmer with great underwaters gains more from every wall, so they slow down more than the table says when half the walls disappear. Someone with a long stroke and ordinary turns often beats their converted time.

Age matters too. The factors are the same for a 10-year-old and an 18-year-old, and a young swimmer who takes 26 strokes a length finds a 50-meter pool much longer than the number suggests.

Use a conversion to seed a swimmer who has never raced a course, or to guess how close they are to a cut. Don’t tell them it’s their best time.""", tone=""),
  sec("When a converted time counts", """That’s up to the meet. Some hosts take converted entries, some want the time in the course it was swum, and championship meets often require a real swim in a listed course. The meet letter will say. If it has a line like “non-conforming times,” it means times from the other course are seeded after everyone else’s, without converting.

When you’re sending entries, mark which course the time came from and let the host’s software sort it out.""", tone="white"),
  sec("In swiro, every swimmer’s times are already there", f"""Import a meet’s results and each swimmer’s best updates in the course they swam. Cut sheets show how many of your swimmers have each standard, so you only need a conversion for a course someone hasn’t raced. {link("/features/times/", "How times work")}""", shot("time-standards", "A cut sheet in swiro for ages 11 to 12, with how many swimmers have met each standard"), tone=""),
  faq=[("What is 1:00.00 in the 100 free in long course?", "A 1:00.00 in yards comes to 1:08.20 in long course meters with these factors. That’s 60 seconds times 1.11, plus 1.6."),
   ("What do SCY, SCM and LCM mean?", "Short course yards is a 25-yard pool. Short course meters is a 25-meter pool. Long course meters is a 50-meter pool, the size used at the Olympics."),
   ("Why does a 500 turn into a 400?", "They’re the matching events. 500 yards is 457 meters, which is the nearest thing to a 400-meter race."),
   ("How do you get a 400 short course meters time from a 500?", "We go by way of long course. The 500 is multiplied by 0.8925, and then the time for the extra walls is taken off."),
   ("Where do the factors come from?", 'They’re the USA Swimming age group factors, as written down in the <a href="https://rdrr.io/github/gpilgrim2670/SwimmeR/man/course_convert.html" rel="nofollow">SwimmeR project</a>, an open-source toolkit for swimming results.')],
  after=conv, app="Swim time converter", related=["/tools/pace-calculator/", "/tools/relay-calculator/", "/features/times/", "/guides/meet-entry-checklist/"], name="Swim time converter", cta=False,
  see=("/features/times/", "See times in swiro"), close=("Stop looking times up one by one", "If you’re converting times to fill in an entry, the real problem is that nobody has them in one place. swiro keeps every swimmer’s best in each course from the results you import, and puts the right one on the entry for you."))

pace = f'''<div class="wrap under"><form class="tool" data-tool="pace">
 <div class="in">{field("Goal time", "time", "5:30.00")}{pick("Race", "distance", [(str(d), str(d)) for d in (100, 200, 400, 500, 800, 1000, 1500, 1650)], "500")}
 {pick("Training repeats of", "rep", [("50", "50"), ("100", "100"), ("200", "200")], "100")}{field("Rest wanted, in seconds", "rest", "15", "numeric")}<p class="msg" role="status"></p></div>
 <div class="out" aria-live="polite"><div data-out></div><p class="sum" data-sum></p></div></form></div>'''
page("/tools/pace-calculator/", "Swim pace calculator with splits and send-offs | swiro",
  "Turn a goal time into pace per 50 and 100, even splits for the race, and a send-off for training repeats with the rest you want. Free, for any distance.",
  "Swim pace and send-off calculator",
  "Put in a goal time to get the pace, the splits, and a send-off that gives the rest you asked for.",
  sec("Reading the answer", """The pace is the average for each 100 and each 50 if you swam perfectly evenly. The splits are what the clock should say as you turn at each mark.

The send-off is the pace for one repeat plus the rest you chose, rounded up to the next five seconds so it’s easy to read on a wall clock. Because of the rounding you may get a second or two more rest than you asked for.""", tone="white"),
  sec("Nobody swims dead even", """The first 50 comes from a dive, so it’s quicker than the rest by a second or two without trying harder. Most good 200s have a fast first 50, two steady ones and an honest last one. In a 500 or a 1650, aim to hold the same number from the second 50 until the last hundred.

If you want a race plan, take the even pace, subtract about 1.5 seconds from the first 50, and spread what you saved over the others. For breaststrokers the dive and pullout are worth a bit more.""", tone="sky"),
  raw(f'''<div class="wrap"><div class="head"><h2>Goal times and what they take</h2><p>Average pace for some goals swimmers talk about.</p></div>{table(("Goal", "For each 100", "For each 50"), ("200 in 2:00", "1:00.00", "30.00"), ("500 in 6:00", "1:12.00", "36.00"), ("500 in 5:00", "1:00.00", "30.00"), ("1000 in 11:00", "1:06.00", "33.00"), ("1650 in 20:00", "1:12.73", "36.36"), ("1650 in 17:00", "1:01.82", "30.91"))}</div>''', ""),
  sec("Using it to write a set", f"""Say a swimmer wants 5:30 in the 500. That’s 1:06 a hundred. A set of 10 x 100 at that pace with 15 seconds’ rest goes on 1:25. If they can hold 1:06 on the last three, the goal is realistic. If they start at 1:04 and finish at 1:10, they’ve learned more from that than from making the set.

Type it into the {link("/tools/workout-calculator/", "workout calculator")} as “10x100 free @1:25” and it will tell you the set takes a bit over 14 minutes.""", tone="white"),
  sec("Swimmers can keep their goals in swiro", f"""A swimmer sets a goal time for an event, and after each meet swiro shows how much is left. Their next cut is at the top of the page. Coaches and parents see the same thing. {link("/for/swimmers/", "What swimmers see")}""", shot("phone-times", "A swimmer’s times in swiro on a phone, 1.06 seconds from the next time standard"), tone="sky", flip=True),
  faq=[("What send-off should I use for threshold work?", f"Usually one that gives about 10 to 20 seconds’ rest on 100s at a pace the swimmer can hold for the whole set. Our {link('/guides/training-zones/', 'guide to zones')} goes into it."),
   ("Does it work in meters?", "Yes. Pace doesn’t care about the course as long as the goal and the distance match."),
   ("Why is the send-off rounded up?", "Pool clocks are read in fives. Rounding down would take away rest you asked for."),
   ("How do I work out a 1650 split?", "Choose 1650 and your goal. The table lists the time at each 50 or 100.")],
  after=pace, app="Swim pace calculator", related=["/tools/swim-time-converter/", "/tools/workout-calculator/", "/guides/training-zones/", "/for/swimmers/"], name="Pace and send-off calculator", cta=False,
  see=("/for/swimmers/", "See what swimmers get in swiro"), close=("A goal on paper gets lost in a swim bag", "In swiro the goal sits next to the swimmer’s best time, and the gap updates after every meet. The swimmer, the coach and the parent are all looking at the same number."))

page("/tools/workout-calculator/", "Swim workout calculator: total yardage and time | swiro",
  "Paste or type a swim practice and get total yards or meters, how long it takes and how hard it is. Reads rounds, send-offs and coach shorthand.",
  "Swim workout yardage calculator",
  "Type or paste a practice. You get the total, how long it’ll take and the split between easy and hard, while you’re still typing.",
  sec("What it’s good for", """Checking a practice fits before you’re on deck with forty swimmers and eleven minutes left. Finding out that the “easy” recovery day was 5,200 yards. Settling whether 3 rounds of 4 x 100 plus a 100 is 1,300 or 1,500. It’s 1,500.

It reads the way coaches write. If a line doesn’t make sense, it says which one and counts everything else.""", tone="white"),
  sec("Things to try", more=table(("Type this", "And it counts"),
   ("8x50 free @:45", "400 yards, 6 minutes"), ("3 x {4x100 free @1:20 EN2, 100 easy}", "1,500, in three rounds"), ("400 IM", "400"), ("6x75 kick/drill/swim on 1:20", "450, 8 minutes"), ("10x100 pull w/ paddles and buoy @1:30", "1,000, with the equipment listed"), ("8x50 fly @:50, odds fast evens easy", "400, split into two efforts"), ("5 min vertical kick", "5 minutes, no yards"), ("10x100 free @1:15 #Gold", "1,000 for Gold only"), ("4x25 back rest :15", "100, with rest counted and swimming estimated")), tone="sky"),
  sec("How the time is estimated", f"""A set with a send-off is easy. Eight 50s on :45 take six minutes. A set with only a rest time, or nothing at all, needs a guess at how fast people swim, so those are estimates. Add a few minutes for explaining things, and more if you coach 8 and unders.

Everything happens in your browser. What you type isn’t sent to us. For the full list of words it knows, see the {link("/guides/workout-shorthand/", "shorthand guide")}.""", tone=""),
  sec("This is the practice editor from swiro", f"""On this page it only does the sums. In swiro you save the practice, put it on a group’s schedule, and read it on deck. Families see the time and place, and the yards go into your reports. {link("/features/workouts/", "How workouts work")}""", shot("training-week", "A week of practices in swiro, with a row for each group and the yards for each day"), tone="white"),
  faq=[("Can I save my workouts here?", f"No. This page forgets them when you close it. {link('/features/workouts/', 'swiro itself')} has a library, a schedule and a large-type view for the deck."),
   ("Does it work in meters?", "Yes. Choose SCM or LCM above the result."),
   ("Can I print it?", "Use your browser’s print command. In swiro there’s a printed version made for lane ends."),
   ("It got my set wrong. What should I do?", "Try splitting the line in two, or put the rounds in curly brackets. If it still doesn’t work, email us the line. That’s how the list grows.")],
  after=workout(DISTANCE), app="Swim workout calculator", related=["/guides/workout-shorthand/", "/features/workouts/", "/tools/pace-calculator/", "/guides/training-zones/"], name="Workout calculator", cta=False,
  see=("/features/workouts/", "See the full workout builder"), close=("This page forgets your practice when you close it", "swiro keeps it. Your practices stay in a library the whole staff can use, go on the schedule families see, and add up into yardage for the group. You write it once, the same way you just did."))

page("/tools/meet-file-viewer/", "Open .ev3 and .hyv swim meet files online | swiro",
  "Open a swim meet event file (.ev3, .hyv or the .zip it came in) in your browser. See events, sessions, age groups and fees. Nothing is uploaded.",
  "Open a swim meet file in your browser",
  "Drop in a .hyv, an .ev3 or the .zip the host sent, and read the events without installing meet software.",
  sec("What you’ll see", """The meet’s name, pool and dates, then every event with its number, distance, stroke and fee, grouped by session with start times. Move the age slider to show only what one swimmer can enter.

The file is read by your own browser. It isn’t sent to us, and closing the page is all it takes to get rid of it.""", tone="white"),
  sec("If the file won’t open", more=facts(
   ("It ends in .hy3 or .sd3", f"Those hold entries or results, which list people. This page reads event files. {link('/guides/meet-file-types/', 'Which file is which')}"),
   ("It’s a PDF", "That’s the meet letter. Ask the host for the “events file” or “entry file.”"),
   ("It’s a .zip", "Drop it in as it is. You don’t need to unpack it."),
   ("It opens in a word processor as gibberish", "That’s normal. These files are meant for software."),
   ("You have two files", "Drop both in together. They’re usually the same meet in two formats."),
   ("It says it isn’t a meet file", "The file may have been damaged by an email system. Ask for it again inside a .zip.")), tone=""),
  sec("What to check before you publish a meet", f"""Look at the age-up date, which decides how old every swimmer is for the whole meet. Look at the age groups, since hosts sometimes add one after the meet letter goes out. Compare the fees in the file with the ones in the letter. The {link("/guides/meet-entry-checklist/", "entry checklist")} has the rest.""", tone="sky"),
  sec("What swiro does with the same file", f"""Here you can read it. In swiro the file becomes a meet, parents answer on their phones, and you see who hasn’t. After a coach approves the entries, you download the files to send back. {link("/features/meet-entries/", "How meet entries work")}""", shot("meet-answers", "swiro’s Commitments page for a meet, with 8 swimmers who haven’t answered and 14 going"), tone="white"),
  faq=[("What program opens an .ev3 file?", "Team management software reads it, and this page does too. You don’t need to buy anything to see what’s in one."),
   ("Is it safe to use this with my club’s files?", "Yes. An event file has no swimmers in it, and the file doesn’t leave your computer."),
   ("Can I make entries here?", f"No. This is for reading the file. {link('/features/meet-entries/', 'swiro')} turns it into a meet that families can answer."),
   ("Does it work on a phone?", "Yes, if your phone lets you save the attachment and choose it.")],
  after=f'<div class="wrap under">{MEET}</div>', app="Swim meet file viewer", hero_class="sky", related=["/guides/meet-file-types/", "/guides/meet-entry-checklist/", "/features/meet-entries/", "/for/meet-entry/"], name="Meet file viewer", cta=False,
  see=("/features/meet-entries/", "See meet entries in swiro"), close=("Reading the file is the easy part", "Next you’d have to ask every family, chase the quiet ones, check ages and seed times, and make a file the host can load. swiro does that from the same file you just opened."))

TEAM = [("Ada", "30.1", "34.9", "39.8", "33.0"), ("Ben", "28.4", "33.2", "36.1", "31.5"), ("Cleo", "27.9", "31.0", "38.4", "30.2"), ("Dev", "29.0", "35.5", "35.0", "32.8"), ("Eve", "28.8", "32.4", "40.2", "29.9")]
relay = '<div class="wrap under"><form class="tool one" data-tool="relay"><div class="scroll"><table class="grid edit"><thead><tr><th scope="col">Name</th><th scope="col">Free</th><th scope="col">Back</th><th scope="col">Breast</th><th scope="col">Fly</th></tr></thead><tbody>' + "".join(
  f'<tr><td><input aria-label="Swimmer {i+1} name" name="n{i}" value="{r[0]}" autocomplete="off"></td>' + "".join(f'<td><input aria-label="Swimmer {i+1} {s}" name="{s}{i}" value="{v}" inputmode="text" autocomplete="off"></td>' for s, v in zip(("free", "back", "breast", "fly"), r[1:])) + "</tr>"
  for i, r in enumerate(TEAM + [("", "", "", "", "")] * 3)) + '</tbody></table></div><p class="msg" role="status"></p><div class="relays" data-out aria-live="polite"></div></form></div>'
page("/tools/relay-calculator/", "Swim relay calculator: fastest medley order | swiro",
  "Enter best times for up to eight swimmers and get the fastest medley relay and freestyle relay, with the order, the total and who narrowly misses out.",
  "Find your fastest medley relay",
  "Put in best times for up to eight swimmers. You get the quickest medley and free relay and how much slower the next option is.",
  sec("Why it’s not always the fastest in each stroke", """Say one swimmer is your best in back, fly and free. They can only swim one leg, so the question is where the team loses least by using somebody else. With four strokes and eight swimmers there are 1,680 possible lineups, which is a lot to do in your head on deck.

This tries every one. In the sample, Cleo has the quickest freestyle on the team and swims backstroke, because nobody else is close in back and two others can cover the free.""", tone="white"),
  sec("What the total leaves out", """These are flat-start times added together. In a real relay, legs two, three and four leave as the last swimmer touches, which is usually worth between three and seven tenths each. So a good relay beats this number by a second or more.

It also can’t tell you who swims well at the end of a long session, who’s nervous on the anchor leg, or whose goggles always come off.""", tone="sky"),
  sec("Choosing the order of a free relay", """A medley order is fixed at back, breast, fly, free. In a free relay you choose. Many coaches put their second-fastest swimmer first, because the lead-off has a flat start and that leg can count as an official time, and the fastest last. Put a swimmer who races better from behind third.

The total is the same whichever order you use. What changes is the water each of them swims in.""", tone=""),
  sec("The relay builder in swiro", f"""You don’t type any times there, because swiro has them. It fills the A, B and C relays for a meet, checks ages on the meet’s date, and puts the boys’ and girls’ relays you enter into the host’s files. {link("/features/relays/", "How the relay builder works")}""", shot("relay-builder", "Relay builder in swiro with an A relay at 4:48.49 and a B relay at 5:30.11"), tone="white"),
  faq=[("What distance should the times be?", "The same as the relay leg. Use 50s for a 200 relay and 100s for a 400 relay."),
   ("What if someone has no time in a stroke?", "Leave it blank. They won’t be put on that leg."),
   ("Can I build a B relay?", f"Take the A swimmers out and read the answer again. {link('/features/relays/', 'swiro’s relay builder')} does A, B and C together and checks ages."),
   ("Is this saved?", "No. Nothing you type leaves the page.")],
  after=relay, app="Swim relay calculator", related=["/features/relays/", "/tools/swim-time-converter/", "/features/meet-entries/", "/features/times/"], name="Relay calculator", cta=False,
  see=("/features/relays/", "See the relay builder in swiro"), close=("Typing in eight swimmers is fine once", "A championship has a page of relays and a roster of sixty. swiro already knows everyone’s times and ages, so it suggests the A, B and C for each event, and when someone’s ill on Friday you swap one name instead of starting over."))

dues = f'''<div class="wrap under"><form class="tool" data-tool="dues"><div class="in two">
 {field("Swimmers", "swimmers", "90", "numeric")}{field("Months you bill", "months", "10", "numeric")}
 {field("Coaches, a year ($)", "coaches", "78000", "numeric")}{field("Pool rent, a year ($)", "pool", "54000", "numeric")}
 {field("Insurance, software and the rest ($)", "other", "9000", "numeric")}{field("Other income, a year ($)", "income", "12000", "numeric")}
 {field("Swimmers who are second or later in a family (%)", "sib", "25", "numeric")}{field("Discount they get (%)", "disc", "15", "numeric")}
 {field("Dues you expect not to collect (%)", "late", "3", "numeric")}{field("Paid by card (%)", "card", "75", "numeric")}<p class="msg" role="status"></p></div>
 <div class="out" aria-live="polite"><div data-out></div></div></form></div>'''
page("/tools/dues-calculator/", "Swim team dues calculator: set monthly fees | swiro",
  "Work out the monthly dues your swim club needs to cover coaches, pool rent and fees, after sibling discounts, card fees and families who don’t pay.",
  "How much should your club charge?",
  "Put in what the club spends and who’s in it. The answer allows for sibling discounts, card fees and the bills that never get paid.",
  sec("Where the number comes from", """Start with what the club spends in a year and take away what comes in from elsewhere, like meets you host or fundraising. What’s left has to come from dues.

Dividing that by swimmers and months gives a number that’s too low, and it’s the mistake most clubs make. Some families pay a discounted rate. Cards cost 2.9% + 30¢ a payment. A few bills are never paid. The calculator raises the monthly fee until the money that actually arrives covers the budget.""", tone="white"),
  sec("One number isn’t a fee sheet", f"""The result is an average. A senior who swims nine times a week in four lanes should pay more than an 8-year-old who swims twice. A common way is to count hours of water for each group and charge in proportion, then check that the total still comes to the same amount.

If Senior uses 40% of your lane hours, Senior’s dues should bring in somewhere near 40% of the money. Lots of clubs deliberately charge the youngest groups a little more than their share, or a little less to get families started. Either is fine if the board decided it. Our {link("/guides/setting-dues/", "guide to setting dues")} works through an example.""", tone="sky"),
  sec("Keep something back", """A club with no savings is one broken heater away from trouble. Put a line in the budget for reserves until you have two or three months of costs in the bank. In the calculator, add it to “insurance, software and the rest.”""", tone=""),
  sec("Once you have a number, swiro bills it", f"""Enter the dues for each group and the sibling discounts once. Each month swiro works out what every family owes, shows you, and sends the invoices when you say so. Parents pay by card or autopay, and you can record checks. {link("/features/billing/", "How billing works")}""", shot("fee-list", "Fee schedules in swiro with dues for five groups and sibling discounts"), tone="white"),
  faq=[("Should the club or the family pay the card fee?", "Most clubs build it into dues, which is what this calculator does. Rules about adding a surcharge differ by state and by card company, so check before you add one to a bill."),
   ("What’s a normal sibling discount?", "There’s no rule. Ten or 15 percent off for the second swimmer, and a little more for the third, is a sensible place to start."),
   ("Does this include meet fees?", "No. Most clubs pass those on to the families who go."),
   ("What should I put for dues not collected?", "Look at last year. Add up what was written off and divide by what you billed. If you don’t know, try 3.")],
  after=dues, app="Swim club dues calculator", related=["/guides/setting-dues/", "/features/billing/", "/for/treasurers/", "/pricing/"], name="Dues calculator", cta=False,
  see=("/features/billing/", "See billing in swiro"), close=("The right fee only helps if it gets collected", "This calculator takes off money for bills that are never paid. swiro is there to make that number smaller, with autopay, a page that shows who’s late, and invoices that explain themselves so fewer parents write back to ask."))

page("/tools/", "Free swimming calculators and meet tools | swiro",
  "Free tools for swim coaches, parents and club volunteers: convert times, work out pace, add up a workout, open meet files, pick relays and set dues.",
  "Free tools for swim coaches and club volunteers",
  "Small pieces of what swiro does for a whole club. There’s nothing to sign up for, and what you type stays in your browser.",
  raw(f'<div class="wrap"><ul class="next big">' + "".join(f'<li><a href="{p}"><b>{PAGES[p]["name"]}</b><span>{PAGES[p]["lede"]}</span></a></li>' for p in TOOLS) + '</ul></div>', "white"),
  sec("Why these are free", """They’re a way to see some of swiro before you talk to us. The workout calculator and the meet file viewer are parts of swiro that happen to be useful without the rest of it, and they run the same code as the app. The other four are sums that swim people do on the back of a heat sheet.

Link to them from your club’s site if they’d help your families.""", tone="sky"),
  faq=[("Do you keep what I type?", "No. The sums are done in your browser, and the meet file is read there too."),
   ("Do they work at the pool?", "Yes, on a phone with a connection. Once a page has loaded, the calculator on it keeps working if the signal drops."),
   ("Can you add one?", f'Tell us what you work out by hand. Write to <a href="mailto:{MAIL}">{MAIL}</a>.')],
  related=["/guides/", "/features/workouts/", "/features/meet-entries/"], name="Free tools", cta=False)
