"""One page for each person in a club."""
from kit import *
from content.menu import FOR

page("/for/coaches/", "Swim coaching software for club coaches | swiro",
  "Write practices in shorthand, book lanes, take roll on a phone, track yardage by group and see who’s close to a cut. Built for swim club coaches.",
  "More time on deck, less time on the laptop",
  "Write practice once and it turns into a schedule, a deck sheet, a yardage report and a note of who was there.",
  sec("An ordinary Tuesday", more=steps(
   ("Over lunch", f"Pull a threshold practice out of your {link('/features/workouts/', 'library')}, cut it by 400 because you lose the pool at six, and put it on the schedule."),
   ("2:10", f"Another coach is stuck at work. Their request for {link('/features/coaching-staff/', 'cover')} is on your phone, and you’re free."),
   ("3:25", f"Open {link('/features/roll-call/', 'roll call')} and tap names as people walk in. Two are missing, and one of those is excused."),
   ("3:30", "Prop the phone against the kickboards in deck view, and tap each set as it finishes."),
   ("5:40", f"Water polo needs lanes 1 to 3 on Thursday. Drag Gold over on the {link('/features/lanes/', 'lane chart')} before you leave."),
   ("6:00", "Go home. The yardage and attendance have already been added up.")), tone="white"),
  raw(f'''<div class="wrap pair"><div><div class="txt"><h2 class="h3">Take roll as they walk in</h2><p>Tap a name for present. The marks are kept on the phone if the wifi drops, and sent when it’s back. {link("/features/roll-call/", "How roll call works")}</p></div>{clip("deck")}</div>
  <div><div class="txt"><h2 class="h3">Tap each set as it finishes</h2><p>The practice you wrote is in large type with the send-offs beside it. Finished sets dim, and the yards swum so far are at the top.</p></div>{clip("ondeck")}</div></div>''', ""),
  sec("Move a group by dragging it", f"""The whole afternoon is on one chart. You can see a clash before it’s a conversation on deck, and a block that has more swimmers than you’d want in a lane is marked. {link("/features/lanes/", "How lane booking works")}""", clip("lanes"), tone="sky"),
  sec("See who needs a word", f"""Swimmers can say how they slept and what hurts before they arrive. Two weeks of it on one page shows you whose week is going the wrong way. {link("/features/check-ins/", "More on check-ins")}""", shot("check-ins", "Coach view of check-ins with a grid of colored scores for three swimmers over two weeks"), tone=""),
  sec("At meets", f"""You approve entries by swimmer or event, change a seed time, or scratch someone with a reason. {link("/features/relays/", "Relays")} come from best times, and you can overrule every leg.

When results are imported, each swimmer’s times update and you can see who dropped the most and {link("/features/times/", "who’s closest to a cut")}. New team records go on the board with the date and the meet, so you can tell the swimmer on Monday.""", clip("results"), tone="white"),
  sec("What coaches can and can’t see", more=facts(
   ("Can see", "The roster, swimmers’ medical notes, practices, times, attendance, messages and meets."),
   ("Can’t see", "Invoices, payments and the club’s reports. Parents won’t be asking you about a bill you can look up."),
   ("Head coaches", "Can be made admins if they run the club as well as the pool."),
   ("Coaches with kids on the team", "Use the parent side for their own family with the same login."))),
  faq=[("How long does it take to learn?", "Typing a practice and taking roll need no training. Lanes and meets are worth a half hour the first time."),
   ("Can I keep my workouts if I leave the club?", "Workouts belong to the club, but you can copy the text or print them."),
   ("Will it tell me what to coach?", "No. It adds up what you wrote and shows who was there. It won’t write sets for you."),
   ("Can I run a pace clock from it?", "No. Deck view shows each send-off, but the timing is still done by the clock on the wall.")],
  related=["/features/workouts/", "/features/lanes/", "/features/roll-call/", "/tools/pace-calculator/"], name="Coaches",
  close=("Type in a practice you ran last week", f"The {link('/tools/workout-calculator/', 'workout calculator')} on this site reads it the same way swiro does."))

page("/for/meet-entry/", "Swim meet entry software for the person doing it | swiro",
  "For the volunteer who does meet entries: read the host’s file, chase the last few answers, check seed times and send .hy3 and .sd3 files on time.",
  "For whoever does the entries at ten at night",
  "Someone in your club does this job, usually unpaid. swiro takes the retyping out of it and leaves you with the decisions.",
  sec("The week a meet is due", more=steps(
   ("The host’s email arrives", "Save the .hyv or .ev3 file and drop it on the meets page. Events, sessions, age groups and fees are read from it."),
   ("Check two dates", f"Look at the entry deadline and the {link('/guides/age-up-date/', 'age-up date')}. swiro fills in what the file says and you can change either."),
   ("Publish", "Families get the meet on their phones with only the events each swimmer can enter."),
   ("Three days before the deadline", "Open the list of people who haven’t answered and copy their emails in one click."),
   ("Lock it", "Answers stop changing and the picks become entries for a coach to approve."),
   ("Download", "You get the .hy3, the .sd3, two reports to read through and a log of what was sent.")), tone="white"),
  raw(f'''<div class="wrap"><div class="head"><h2>The first three steps, start to finish</h2><div class="txt"><p>The host’s file goes in, swiro suggests the deadlines, and the invitations go out to 28 swimmers.</p></div></div>{clip("hostfile")}</div>''', ""),
  sec("Try it on a real file", "Use the sample or one from your inbox. It’s read on your computer and isn’t uploaded.", more=MEET, tone="sky"),
  sec("Seed times you can explain", """Every seed on the report names the meet it came from. When a parent says their kid went a 29.1 in October, you can see whether that swim is in the system, and add it if the meet was never imported.

Times come from the same course as the meet. If the meet is long course and the swimmer has only ever raced in yards, they go in with no time unless you type one. A typed time is marked with an asterisk so you remember it was your call.""", tone=""),
  raw('''<div class="wrap beside"><div class="txt"><h2>Read this before you hit send</h2><p>The entries by swimmer report is the one to check with a coach. It takes five minutes and catches the twin who’s been entered as the other twin.</p><p>This sample came straight out of swiro for a made-up club. The ZIP has both entry files, so you can open them in your own meet software and look.</p><a class="btn" href="/assets/demo/sample-entries.zip" download>Download the sample ZIP</a></div>
  <a href="/assets/demo/entries-by-event.pdf"><img class="paper" src="/assets/demo/entries-by-event.webp" width="1100" height="1424" alt="First page of an entries by event report with seed times and the meet each came from. Opens the PDF" loading="lazy" decoding="async"></a></div>''', "white"),
  sec("When something’s off", more=facts(
   ("A swimmer has no birthday on file", "swiro names them and won’t make the file until it’s fixed, since the host’s software needs it."),
   ("The host sends a corrected file", "Compare the two with the meet file viewer and change the events that moved."),
   ("A family answers late", "You can still add or change an entry yourself until you finalize."),
   ("Someone’s over the event limit", "You’re warned before you download, with the swimmer’s name."),
   ("Mixed relays", "These aren’t in the files yet. swiro lists them so you can email the host."),
   ("Results come back", "Import the .sd3. Anyone it can’t match is listed for you to sort out.")), tone="sky"),
  faq=[("Do I still need meet management software?", "To send entries, no. To run a meet your club is hosting, yes. swiro prepares a visiting team’s entries and doesn’t run heats and lanes."),
   ("Which file should I send the host?", f"Send the whole ZIP or ask which one they want. {link('/guides/meet-file-types/', 'What each file type is for')}"),
   ("Can I hand the job to someone else?", "Yes. It’s all in the club’s account, so the next person sees past meets and how they were set up."),
   ("Can a parent volunteer do this without seeing bills?", "Yes, with a coach login. Coaches can run meets and can’t open the finance pages.")],
  related=["/guides/meet-entry-checklist/", "/tools/meet-file-viewer/", "/features/meet-entries/", "/guides/meet-file-types/"], app="Meet file viewer in swiro", name="Meet entry people",
  close=("Make entries a smaller job", "What parents answer becomes the entry list, and the host’s files come from that same list."))

page("/for/treasurers/", "Swim club treasurer software: dues and reports | swiro",
  "For swim club treasurers: bill every family in one run, see who’s late, take cards and checks, and hand the next treasurer a clean set of books.",
  "A treasurer’s job that fits in one evening a month",
  "Check the run, press the button, and look at who’s late. The rest happens without you.",
  sec("Billing night", more=steps(
   ("Preview the month", "Every family’s charges are listed before anything is sent. Look at the total, then open two or three families you know are complicated."),
   ("Fix what’s odd", "A swimmer in the wrong group is nearly always the reason. Move them and preview again."),
   ("Send", "Invoices go out together. Families on autopay are charged on the day they chose."),
   ("Record the checks", "Put in the amount and check number. swiro asks before it takes the same one twice.")), tone="white"),
  raw(f'<div class="wrap"><div class="head"><h2>Thirteen invoices in thirteen seconds</h2><div class="txt"><p>The recording is one whole run for the sample club, with a stop to open one family and look at how their sibling discounts worked out.</p></div></div>{clip("bill")}</div>', "sky"),
  sec("Who owes what, without the awkwardness", f"""The aging report groups balances by how late they are. You can answer the board’s question from it in one sentence. Each late family has a Remind button that opens an email to them with the overdue invoices already listed, which beats bringing it up in the parking lot. {link("/features/finance-reports/", "All the reports")}""", shot("aging", "Aging report listing each family’s open balance by how many days late it is"), tone=""),
  sec("What it costs to take cards", f"""Each card payment costs the club 3.5% + 30¢. On a $180 bill that’s $6.60. If 60 families pay by card every month, it comes to $396, which is more than the $179 for swiro itself. We’d rather you put both in the budget.

You can lower it. A payment from a bank account is 1.7%, so the same bill costs $3.06. Encourage checks for big one-time bills like registration, or build the fee into dues. The {link("/tools/dues-calculator/", "dues calculator")} does that sum, and the {link("/pricing/", "pricing page")} lets you try your own numbers.""", tone="white"),
  sec("Handing over to the next treasurer", """Club treasurers are volunteers and they change often. What goes wrong is usually the handover, because the fee rules lived in one person’s spreadsheet. In swiro the rules are in the settings, the history is on each family’s page, and there’s a log of who changed what. The new treasurer gets a login and yours is switched off.""", tone="sky"),
  sec("Controls a careful board will like", more=facts(
   ("A second code", "Refunds and account credit need a code from the admin’s authenticator app."),
   ("Nothing edited in secret", "Changes to invoices and payments are logged with the person and the time."),
   ("Coaches are kept out", "Only admins can open the finance pages."),
   ("Nightly check", "swiro compares invoices, payments and credit every night and flags anything that doesn’t agree."))),
  faq=[("Does it replace QuickBooks?", "No. It replaces the spreadsheet you use to work out what families owe. Export the results to QuickBooks as CSV files."),
   ("Where does the money go?", "To the club’s own bank account, through Stripe."),
   ("Can we waive fees for a family?", "Yes. Add a credit or write the invoice off, with a note only staff can see."),
   ("Can two people have access?", "Yes, and they should. Add as many admins as you need."),
   ("Can we start mid-season?", f"Yes. Import the open invoices, so nobody’s balance is lost. {link('/switching/', 'How switching works')}")],
  related=["/features/billing/", "/features/finance-reports/", "/guides/setting-dues/", "/tools/dues-calculator/"], name="Treasurers",
  close=("Take the fee rules out of the spreadsheet", "Put in dues and sibling discounts once, then check every family’s charges before they go out."))

page("/for/boards/", "Swim club management software for boards | swiro",
  "What a swim club board should ask before changing software: cost, privacy for minors, who controls the money, and how you’d get your data back out.",
  "For the board that has to say yes",
  "You’re choosing something the club will live with for years. These are the questions we’d ask in your place, with our answers.",
  sec("What will it cost in a year?", f"""$179 a month is $2,148 a year. The first 10 clubs pay $149 a month for two years, which is $1,788 a year. Every feature and login is included.

Card fees come on top, at 3.5% + 30¢ a payment. For 80 families paying $180 a month with three in four using a card, that’s about $4,752 a year. Any system that takes cards has a fee like this, so ask the others for theirs and add it in. {link("/pricing/", "Try your own numbers")}""", tone="white"),
  sec("Who can see the children’s information?", f"""Parents see their own family. Coaches see swimmers and not money. swiro never puts a swimmer on your club’s website. A conversation with a swimmer can always be read by their parents, and a login for anyone under 13 needs a parent’s consent first.

Give {link("/safety/", "the safety page")} to your safe sport coordinator. It’s written by role so they can check it against your policies.""", tone=""),
  sec("What if the person who runs it leaves?", """This is how clubs usually get into trouble. In swiro several people can be admins, the rules for dues and volunteering are in the settings where anyone can read them, and the log shows what was done before you joined. Make two people admins on the first day.""", tone="sky"),
  sec("Who controls the money?", """Payments go to the club’s own bank account. Refunds and credits need a second sign-in code. Coaches can’t open the finance pages, and every change to an invoice or payment is logged with a name. None of that replaces having two people look at the bank statement.""", tone="white"),
  sec("What if we don’t like it?", """You can take your data with you. Members, invoices and payments export as spreadsheets at any time, and a club that leaves gets a full copy.

We’d suggest asking every company on your list to show you the export button."""),
  sec("What should worry us about swiro?", f"""It’s new. There isn’t a page of reviews to read, and we’re not going to pretend there is. There’s no app in the stores, no text messaging and no live link to QuickBooks.

What you get for that is a low price fixed for two years, everything in one plan, and the people who build it answering your questions. Whether that’s a good trade depends on your club, and {link("/compare/", "our comparisons")} try to help you work it out.""", tone="sky"),
  sec("A vote in three meetings", more=steps(
   ("First meeting", "Agree what’s wrong with what you have. Write down the three things a new system has to fix."),
   ("Between meetings", "Have the head coach, treasurer and meet entry person each look at the same two products."),
   ("Second meeting", "Compare yearly cost with card fees, and pick one. Set a date between seasons."),
   ("Third meeting", "Look at the import’s numbers next to the old system’s before you switch families over.")), tone="white"),
  faq=[("Is there anything else to pay?", "Card fees are the only other cost. Everything in swiro is part of the monthly price."),
   ("How long does a switch take?", f"Plan on three to four weeks with both systems running, mostly so families have time to sign in. {link('/guides/switching-software/', 'A week-by-week plan')}"),
   ("Does swiro sell our data?", "No, and there are no ads in it.")],
  related=["/safety/", "/pricing/", "/compare/", "/compare/spreadsheets/", "/guides/switching-software/"], name="Board members",
  close=("Put it on the agenda", "Joining the waitlist doesn’t commit the club to anything."))

page("/for/parents/", "Swim team app for parents: meets, dues, calendar | swiro",
  "What swim parents get: one login for every kid, meet sign-up in a minute, bills and autopay, a calendar that updates, and volunteer shifts.",
  "The part your parents will use",
  "Parents get one login for all their kids. It opens with whatever needs doing, like a bill, a meet to answer or a form that’s missing a page.",
  raw(f'''<div class="wrap pair"><div><div class="txt"><h2 class="h3">Home starts with what’s waiting</h2><p>Each item has a button that deals with it. When the list is empty, the parent is done.</p></div>{shot("phone-home", "Parent home page on a phone, listing an overdue bill, a meet to answer and a form to fix")}</div>
  <div><div class="txt"><h2 class="h3">Meets take a minute</h2><p>Say who’s going and tick the events. Parents can change their mind until the deadline you set.</p></div>{clip("parent")}</div></div>''', "white"),
  sec("Practices and meets in the calendar they already use", f"""Each family gets a private link for Apple, Google or Outlook. When you move or cancel a practice, their calendar updates itself. {link("/features/calendar/", "How the calendar works")}""", shot("family-calendar", "Family calendar month view with practices, meets and deadlines"), tone="sky"),
  sec("Bills that explain themselves", f"""Each invoice lists which swimmer and what for. A parent can pay one with a card, save a card for {link("/features/autopay/", "autopay")}, or keep writing checks. They can see and print everything they’ve paid.""", shot("phone-bills", "Parent billing page on a phone showing $420.00 owed, with Pay buttons for each invoice"), tone="", flip=True),
  raw(f'''<div class="wrap pair"><div><div class="txt"><h2 class="h3">Forms are signed on the phone</h2><p>Parents check their details, read the code of conduct and type their name. The club can see who’s finished. {link("/features/registration/", "How registration works")}</p></div>{clip("sign")}</div>
  <div><div class="txt"><h2 class="h3">So are volunteer shifts</h2><p>This family owes 16 hours and has 2 to go. Chidi takes a morning of lane timing, and the page says that covers it. {link("/features/volunteers/", "How volunteer hours work")}</p></div>{clip("shift")}</div></div>''', "white"),
  sec("What else families can do", more=facts(
   ("Sign up for volunteer shifts", f"They pick a shift, get a reminder the day before, and see their hours against what the club asks for. {link('/features/volunteers/')}"),
   ("Register and sign forms", f"Registration, waivers and medical forms are done on the phone. {link('/features/registration/')}"),
   ("Message a coach", "Messages stay in swiro, so nobody has to hand out a phone number."),
   ("Choose their emails", "Each parent decides which updates arrive by email. Everything is still in the app."),
   ("Follow times", "Best times, time standards and team records are there for parents and swimmers."),
   ("Share the account", "Both parents can have their own login to the same family.")), tone=""),
  sec("New to swimming?", f"""Half of a new parent’s questions are about words. What’s an LSC, why is the 11-year-old in the 9-10 event, and what’s a BB time? These help, and you can send them to families whether or not your club uses swiro.""", more=facts(
   (link("/guides/age-up-date/"), "Why a birthday during the season can change which events a swimmer enters."),
   (link("/tools/swim-time-converter/"), "What a yards time might be in a long course pool."),
   (link("/guides/volunteer-hours/"), "Why the club needs you to time a lane, and what it involves."),
   (link("/guides/training-zones/"), "What the coach means by threshold.")), tone="sky"),
  faq=[("Do my kids need an account?", "No. You can do everything from yours. An older swimmer might like their own to see times and check the schedule."),
   ("Does it cost parents anything?", "No. The club pays for swiro."),
   ("Do I need to install an app?", f"No. It opens in your browser, and iPhone and Android apps are coming. Until then you can {link('/features/phones/', 'add it to your home screen')}."),
   ("Can other families see my details?", "No. They see club news and team records, and nothing about your family."),
   ("My club uses something else. Can I use swiro?", "swiro is set up by the club. If you’d like yours to look at it, send this page to a board member.")],
  related=["/features/phones/", "/safety/", "/for/swimmers/", "/features/calendar/"], name="Parents",
  close=("Want this for your team?", "Your club has to set swiro up. Send this page to a coach or a board member."))

page("/for/swimmers/", "Swimmer app for times, cuts and goals | swiro",
  "What swimmers see in swiro: best times, how far they are from the next cut, goals, team records, practice schedule and a daily check-in.",
  "Your times, your next cut and how long until the meet",
  "Swimmers can have their own login. It opens with the next meet, the events they’re in and the time to beat in each one.",
  raw(f'''<div class="wrap trio"><div><div class="txt"><h2 class="h3">The next meet</h2><p>Days to go, warm-up time, events and best times. Below it is what happened at the last one.</p></div>{shot("phone-swimmer", "Swimmer home page on a phone with a meet in 9 days and the times to beat in three events")}</div>
  <div><div class="txt"><h2 class="h3">The next cut</h2><p>How many seconds to go, and which standards are already done.</p></div>{shot("phone-times", "Swimmer’s times on a phone showing a best 50 free of 29.59, 1.06 seconds from the next time standard")}</div>
  <div><div class="txt"><h2 class="h3">The week</h2><p>Practices with the yardage, meets and club events. Tap a practice to see the sets.</p></div>{shot("phone-schedule", "Swimmer’s schedule on a phone with two practices, a team meeting and their yardage")}</div></div>''', "sky"),
  sec("Goals you can measure", """Pick an event and a time. After every meet swiro shows how much of the gap is gone. You can set goals yourself or with a coach, and a parent can see them too.

A good goal is usually a cut that’s two or three percent away. In a 1:10 hundred that’s about a second and a half to two seconds, which is a lot of work and can be done in a season.""", clip("goal"), tone="white"),
  sec("Team records, and how close you are", f"""The {link("/features/records/", "record board")} marks the ones you hold and tells you the distance to the nearest one you don’t. It’s by age group, so a birthday can hand you a whole new set to go after.""", shot("phone-records", "Record board on a phone saying Emeka holds 7 team records and is 1.02 seconds from the next"), flip=True, tone=""),
  sec("Tell your coach how you feel", f"""Six quick questions before practice about sleep, energy and soreness. Your coach and your parents can read the answers. If your shoulder’s been sore for a week, this is an easier way to bring it up than in front of the whole lane. {link("/features/check-ins/", "How check-ins work")}""", clip("checkin"), tone="sky"),
  sec("What swimmers can change", more=facts(
   ("Their bio", "Up to 400 characters about themselves, for the club to see."),
   ("Goals and check-ins", "Their own."),
   ("Events at a meet", "If the club allows it, they can pick after a parent says they’re going."),
   ("Nothing about money or forms", "Those belong to the parent’s account.")), tone="white"),
  faq=[("How do I get a login?", "Ask a parent or your club’s admin. They send you an email and you choose your own password."),
   ("I’m under 13. Can I have one?", "Yes, once a parent gives consent. They can take it back at any time."),
   ("Can my coach message me privately?", "No. Your parents can read any conversation you have with staff."),
   ("Can other swimmers see my times?", "People in your club can see top times and records, like they would on a results sheet. They can’t see your goals or check-ins."),
   ("Why is a time missing?", "It probably came from a meet that hasn’t been imported yet. Tell your coach which one.")],
  related=["/tools/swim-time-converter/", "/tools/pace-calculator/", "/features/times/", "/features/check-ins/"], name="Swimmers",
  close=("Swimmer reading this?", "Your club has to set swiro up. Show this page to your coach and ask them to join the waitlist."))

rows = lambda ps: "".join(f'<li><a href="{p}"><b>{PAGES[p]["name"]}</b><span>{PAGES[p]["lede"]}</span></a></li>' for p in ps)
page("/for/", "Swim club software for each person in your club | swiro",
  "What swiro does for coaches, treasurers, meet entry volunteers, board members, parents and swimmers, with a page written for each of them.",
  "Who in your club will be using it",
  "A swim club runs on six or seven people who each know one part of it. Send each of them the page about their job.",
  raw(f'<div class="wrap index"><div class="txt"><h2>People who run the club</h2><p>They’ll use it most days, so ask them what needs fixing first.</p></div><ul class="next">{rows(FOR[:4])}</ul></div>', "white"),
  raw(f'<div class="wrap index"><div class="txt"><h2>Families</h2><p>They’ll use it on a phone, for a minute at a time, and they’ll tell you if it’s annoying.</p></div><ul class="next">{rows(FOR[4:])}</ul></div>', "sky"),
  raw(f'''<div class="wrap trio"><div><div class="txt"><h2 class="h3">A coach on deck</h2><p>Each set is tapped as it finishes, and the yards add up at the top.</p></div>{clip("ondeck")}</div>
  <div><div class="txt"><h2 class="h3">A parent at home</h2><p>Chidi answers a meet for four kids on one form and picks their events.</p></div>{clip("parent")}</div>
  <div><div class="txt"><h2 class="h3">A swimmer on the way in</h2><p>Six questions about sleep and soreness, with a note the coach will read.</p></div>{clip("checkin")}</div></div>''', "white"),
  faq=[("Can one person have more than one role?", "Yes. A coach who’s also a parent uses one login and switches between the two sides."),
   ("Who should be an admin?", "At least two people, often the head coach or club president and the treasurer. Admins can see and change everything.")],
  related=["/features/", "/pricing/", "/safety/"], name="Who it’s for",
  close=("Ask two or three of them", "The people who’ll use it every week know what’s wrong with what you have now."))
