"""Home, pricing, switching, safety, the waitlist form, the website’s privacy policy and the not-found page."""
from kit import *

page("/", "Swim club management software for the whole club | swiro",
  "swiro is software for running a swim club: practices, roll call, meet entries, registration and dues in one place, for $179 a month per club.",
  "The software your swim club runs on",
  "Coaches write practices and take roll in swiro. Parents enter meets and pay dues from their phones. The board uses it for registration, bills and the roster. It costs $179 a month for the whole club.",
  raw(f'''<div class="wrap"><div class="head"><h2>One place for what your club does every week</h2><p>swiro takes over from TeamUnify, Commit, or the mix of spreadsheets, group texts and paper forms you have now. Everybody signs in to the same club and sees their own part of it.</p></div>{facts(
   ("Practice", f"Coaches {link('/features/workouts/', 'write workouts')}, {link('/features/lanes/', 'book lanes')} and {link('/features/roll-call/', 'take roll')}. Yardage and attendance reports come from that."),
   ("Meets", f"Load the host’s file, let parents answer, approve the {link('/features/meet-entries/', 'entries')} and send them back. Results update {link('/features/times/', 'best times')} and {link('/features/records/', 'records')}."),
   ("Money", f"Set {link('/features/billing/', 'dues by group')} with sibling discounts. Families pay by card, check or {link('/features/autopay/', 'autopay')}, and the treasurer gets {link('/features/finance-reports/', 'reports')}."),
   ("Families", f"{link('/features/registration/', 'Registration')}, forms, {link('/features/communication/', 'email and messages')}, a {link('/features/calendar/', 'calendar')} and {link('/features/volunteers/', 'volunteer shifts')}, on a parent’s phone."))}</div>''', "white"),
  raw(f'''<div class="wrap"><div class="head"><h2>Coaches write practice in it</h2><div class="txt"><p>This is swiro’s practice editor, working on this page. Change a set and the yardage, time and effort change with it.</p><p>In your club’s account you’d put this on Tuesday’s schedule for Gold, read it in large type on deck, and find the yards in your reports at the end of the week. {link("/features/workouts/", "How workouts work")}</p></div></div></div>{workout(TUESDAY)}''', "mint"),
  raw(f'''<div class="wrap"><div class="head"><h2>It turns the host’s file into a meet</h2><div class="txt"><p>When a host emails you a .hyv or .ev3, you drop it into swiro and the events, sessions and fees are filled in. Try that part here with our sample or your own file, which stays on your computer.</p><p>Then you publish the meet. Each parent sees only the events their kid is the right age for, which is what the slider shows. {link("/features/meet-entries/", "How meet entries work")}</p></div></div>{MEET}</div>''', "sky"),
  raw(f'''<div class="wrap pair">
  <div><div class="txt"><h2 class="h3">Parents answer from their phone</h2><p>This is a parent’s account. Chidi has four kids on the team, and one form covers who’s going to the January meet and which events they want. The coach sees it right away. {link("/for/parents/", "What parents get")}</p></div>{clip("parent")}</div>
  <div><div class="txt"><h2 class="h3">Coaches take roll on deck</h2><p>This is a coach’s account on the same club. Tap a name when a swimmer walks in. If the pool wifi drops out, the marks stay on the phone and send once it’s back. {link("/features/roll-call/", "How roll call works")}</p></div>{clip("deck")}</div></div>''', "white"),
  raw(f'''<div class="wrap"><div class="head"><h2>It makes the entry files the host needs</h2><div class="txt"><p>Once parents have answered, a coach approves the entries and swiro makes a ZIP with .sd3 and .hy3 files, two printable reports and a log. This set came out of the app, so you can check it in your own software.</p>
  <a class="btn" href="/assets/demo/sample-entries.zip" download>Download the entry files</a></div></div>{clip("meet")}</div>''', ""),
  raw(f'''<div class="wrap"><div class="head"><h2>It keeps track of who has which lane</h2><div class="txt"><p>Every group’s lanes for the afternoon are on one chart in swiro, and you move a group by dragging it. You can see that Bronze and Gold both want lane 7 before they’re both standing behind it. {link("/features/lanes/", "More on lanes")}</p></div></div>{clip("lanes")}</div>''', "mint"),
  raw(f'''<div class="wrap"><div class="head"><h2>It bills every family and shows you first</h2><div class="txt"><p>Set dues by group and say what siblings get off. Each month swiro works out what every family owes and shows the charges for each family line by line, and nothing is sent until you press the button. Parents pay by card or turn on autopay. {link("/features/billing/", "How billing works")}</p></div></div>{clip("bill")}</div>''', "white"),
  raw(f'''<div class="wrap"><div class="head"><h2>It gives your club a website</h2><div class="txt"><p>swiro has a website editor. Start from a template, click the words to change them, and publish when you like how it looks. Your practice times, meets and news are already in the app, so the site fills those in by itself. {link("/features/club-page/", "How the website editor works")}</p></div></div>{clip("site")}</div>''', "sky"),
  raw(f'''<div class="wrap"><div class="head"><h2>Free tools, if you only need one thing today</h2><p>These work without an account. Each one does a small piece of a job that swiro does for the whole club.</p></div>{facts(
   (link("/tools/swim-time-converter/"), "Turn a yards time into meters, or the other way, with the sum written out."),
   (link("/tools/relay-calculator/"), "Put in best times and get the fastest medley and free relay you can make."),
   (link("/tools/pace-calculator/"), "Work out 50 and 100 pace from a goal time, and a send-off to train it on."),
   (link("/tools/dues-calculator/"), "Find the monthly dues that cover your pool rent, coaches and fees."))}</div>''', ""),
  faq_title="Before you ask",
  faq=[("What kind of clubs is it for?", f"Year-round clubs with practice groups, coaches, meets and monthly dues. It works best for a club that trains most of the year."),
   ("What does it cost?", f"$179 a month for the club, however many swimmers, coaches or parents you have. The first 10 clubs pay $149 a month for two years. Card payments also carry a 3.5% + 30¢ fee, and bank payments 1.7%. The {link('/pricing/', 'pricing page')} has a calculator."),
   ("We’re on TeamUnify or Commit. How hard is it to move?", f"You export your families, swimmers, times and open invoices as spreadsheets and import them during setup. You see what will change before anything is saved, and no emails go to families until you send invitations. {link('/switching/', 'More on switching')}"),
   ("Do swimmers need their own login?", "No. A parent account is enough for everything. You or a parent can add a login for a swimmer, and swimmers under 13 need a parent’s consent on file first."),
   ("Is it in the app store?", f"Not yet. iPhone and Android apps are coming. For now it opens in the phone’s browser, and you can add it to the home screen so it opens like an app. {link('/features/phones/', 'Using swiro on a phone')}"),
   ("Who can see our kids’ information?", f"Parents see their own family, coaches see the team but not its finances, and swiro never puts swimmers on your club’s website. {link('/safety/', 'Safety and privacy')} goes through it role by role.")],
  after='<div class="wrap under">' + shot("today", "swiro’s Today page for an admin: families who haven’t answered a meet, entries to approve, overdue invoices, registrations to approve and today’s three practices").replace('loading="lazy"', 'fetchpriority="high"') + '</div>', name="Home",
  close=("Get your club on the list", "Tell us about your club, and we’ll write to you when we’re ready to set it up."))

cost = '''<form class="cost" data-cost>
    <div class="ctl-row"><label for="f">Families in the club<b data-o="families"></b></label><input id="f" type="range" name="families" min="10" max="400" step="5" value="80"></div>
    <div class="ctl-row"><label for="b">Average monthly bill per family<b data-o="bill"></b></label><input id="b" type="range" name="bill" min="50" max="500" step="5" value="180"></div>
    <div class="ctl-row"><label for="c">Families who pay by card<b data-o="card"></b></label><input id="c" type="range" name="card" min="0" max="100" step="5" value="75"></div>
    <div class="seg" role="radiogroup" aria-label="Plan"><label><input type="radio" name="plan" value="149" checked><span>First 10 clubs</span></label><label><input type="radio" name="plan" value="179"><span>Standard</span></label></div>
    <table><tbody><tr><th scope="row">swiro</th><td data-o="plan"></td></tr><tr><th scope="row">Card fees</th><td data-o="fee"></td></tr><tr class="sum-row"><th scope="row">Each month</th><td data-o="sum"></td></tr></tbody></table>
    <p class="note" aria-live="polite">That’s <span data-o="each"></span> per family.</p></form>'''

page("/pricing/", "Swim team software pricing: $179 a month | swiro",
  "One plan at $179 a month for the whole club, with every feature and unlimited logins. Work out your monthly cost with card fees included.",
  "$179 a month for the whole club",
  "That covers every swimmer, parent and coach, and every part of swiro. The first 10 clubs pay $149 a month for two years.",
  raw(f'''<div class="wrap price"><div class="txt"><h2>What you’d pay, with card fees counted</h2><p>Card fees can easily cost more than the software, so they’re part of the sum here. Put in your own numbers. The card fee is 3.5% + 30¢ per payment. Payments from a bank account are 1.7%, and checks and cash have no fee.</p></div>{cost}</div>''', "sky"),
  raw(f'''<div class="wrap"><h2>What’s included</h2>{facts(
   ("Coaching", f"{link('/features/workouts/')}, {link('/features/season-plans/', 'season plans')}, {link('/features/lanes/', 'lanes')}, {link('/features/roll-call/', 'roll call')}, and {link('/features/coaching-staff/', 'coach cover and hours')}"),
   ("Meets", f"Host files, parent answers and {link('/features/meet-entries/', 'entries')}, {link('/features/relays/', 'relays')}, results import, {link('/features/records/', 'records')} and time standards"),
   ("Billing", f"{link('/features/billing/', 'Dues')}, sibling discounts, meet fees, late fees, {link('/features/autopay/', 'autopay')}, refunds, credit and {link('/features/finance-reports/', 'reports')}"),
   ("Members", f"{link('/features/registration/', 'Registration')}, agreements, documents, groups and {link('/features/members/', 'households')}"),
   ("Communication", f"Announcements, email to the club or a group, {link('/features/communication/', 'messages')} and {link('/features/calendar/', 'calendar links')}"),
   ("Volunteers and events", f"{link('/features/volunteers/', 'Shifts, service hours and buyouts')}, {link('/features/events/', 'RSVPs and event fees')}"),
   ("Parent and swimmer logins", "As many as you need, and the same goes for coaches and admins"),
   ("Club website", f"As many as 30 pages you {link('/features/club-page/', 'edit by clicking on them')}, with your groups, meets and news"))}</div>''', "white"),
  raw(f'''<div class="wrap"><div class="head"><h2>Three clubs, worked out</h2><p>Each one bills $180 a month per family, and three families in four pay by card. These use the $179 price.</p></div>{table(
   ("Club", "swiro", "Card fees", "Total a month", "Per family"),
   ("40 families", "$179", "$198", "$377", "$9.43"), ("80 families", "$179", "$396", "$575", "$7.19"), ("200 families", "$179", "$990", "$1,169", "$5.85"))}
   <p class="after">A family who pays by check costs you nothing in fees, so a club that takes half its dues by check would cut the middle column by a third.</p></div>''', ""),
  faq_title="Questions about cost",
  faq=[("Does the price go up as we grow?", "No. It’s the same for 40 swimmers and 400."),
   ("Who pays the card fee?", "The club. It’s taken from each card payment before the money reaches your bank account."),
   ("Is it cheaper if families pay from a bank account?", "Yes. Bank payments cost the club 1.7% with no fixed fee. On a $180 bill that’s $3.06, and a card is $6.60."),
   ("Is there a cheaper plan with fewer features?", "No. There’s one plan and it has everything in it."),
   ("Do you charge per coach or per login?", "No. Add every coach, board member, parent and swimmer you want."),
   ("How do we get the $149 price?", "It goes to the first 10 clubs that sign up. Ask when you join the waitlist and we’ll tell you whether any are left."),
   ("How does that compare with other swim team software?", f"We went through the published prices of the main ones and wrote down what we found on the {link('/compare/', 'comparison pages')}.")],
  related=["/compare/", "/switching/", "/tools/dues-calculator/"], name="Pricing",
  close=("Want the $149 price?", "It goes to the first 10 clubs that sign up, and you can ask about it when you join the waitlist."))

page("/switching/", "Switch swim team software without losing data | swiro",
  "Move families, swimmers, best times and open invoices into swiro from spreadsheets, and check every count before anything is saved or emailed.",
  "Moving your club to swiro",
  "You bring spreadsheets from whatever you use now. swiro shows what it’s about to add, asks about anything it isn’t sure of, and waits for you to say go.",
  sec("How the move goes", more=steps(
   ("Export from your current system", "Save your families, swimmers, best times and open invoices as CSV or TSV files. You can add up to eight at once. Tell us what you use first and we’ll help you find the right exports."),
   ("Match the columns", "Tell swiro which column is the birthday, which is the group and so on. Parents and swimmers can be in the same file."),
   ("Answer its questions", "When two rows might be the same family, swiro asks you. It doesn’t guess."),
   ("Check the counts and the money", "Compare the number of swimmers and the total owed with your old system, then import."),
   ("Invite your families", "Importing doesn’t email or charge anyone. Parents hear from you when you send the invitations."))),
  raw(f'''<div class="wrap"><div class="head"><h2>Three spreadsheets, start to finish</h2><div class="txt"><p>Eighteen swimmers, 90 best times and $1,195 in unpaid invoices go into a sample club. One parent is in there under two family names and two addresses, so swiro asks whether it’s the same family before it lets you import.</p></div></div>{clip("import")}</div>''', "white"),
  raw(f'''<div class="wrap"><div class="head"><h2>What each file needs</h2><p>Extra columns are fine. You leave them unmatched and swiro skips them.</p></div>{table(
   ("What you’re bringing", "What has to be on each row", "What happens to it"),
   ("Families and parents", "A family ID, a parent’s email or the family name", "Makes a household with its contacts"),
   ("Swimmers", "Name and date of birth", "Joins the household and, if you give one, the practice group"),
   ("Groups", "Group name or code", "Made once, with active swimmers placed in it"),
   ("Best times", "Swimmer, event, course and time", "Becomes the swimmer’s best for that event"),
   ("Unpaid invoices", "The family and the amount still due", "Becomes an invoice the family can pay"),
   ("Payment history", "The family and the amount", "Kept for reference and left out of balances"),
   ("Old meet results", "An .sd3 file from the meet", "Read straight into each swimmer’s times"))}</div>''', ""),
  sec("When two rows look like one family", """Every club’s spreadsheet has a few of these. Two parents with different last names share an address. A cousin is listed under a grandparent’s email. Somebody typed the same family in twice, two seasons apart.

If a row has a family ID from your old system, swiro goes by that. Without one it compares emails, phone numbers, street addresses, parents and children. When they agree, the rows become one household. When some agree and others don’t, you get a question with both families’ details side by side, and the import waits for your answer.

A swimmer row with a problem, like a birthday that can’t be right, is listed with its row number so you can fix the spreadsheet and load it again. Loading the same file twice doesn’t make a second copy of anyone.""", tone="white"),
  sec("Run both for a couple of weeks", f"""Keep your old system open while families set up their accounts. Take roll in swiro first, because nobody outside the coaching staff has to do anything for that to work. Then post the next meet, and do your first billing run at the start of a month.

Parents will need to save a card again. Card numbers can’t be exported from one company to another by spreadsheet, so leave autopay running in the old system until the last month you bill there. Our {link("/guides/switching-software/", "guide to changing systems")} has a week-by-week plan you can use whichever software you pick.""", tone="sky"),
  faq_title="What people worry about",
  faq=[("Do open balances come across?", "Yes. Unpaid invoices are imported with what’s still owed and when it was due."),
   ("What about old payments?", "They’re kept with the family for reference. They don’t count toward balances or reports in swiro."),
   ("Do we keep our times?", "Yes. You can import best times from a spreadsheet, or results from .sd3 files."),
   ("Will families have to save their cards again?", "Yes. Each parent adds a card when they first pay or turn on autopay."),
   ("When’s a good time to switch?", "The gap between seasons is easiest, because there are no open meets and dues start fresh."),
   ("What happens to the files we upload?", "They’re deleted when the import finishes, and after seven days at the latest if it never does. Columns with things like card or ID numbers are blanked before the file is stored."),
   ("Can we get our data out again later?", "Yes. Rosters, invoices and payments export as spreadsheets, and a club that leaves gets a full copy.")],
  related=["/guides/switching-software/", "/compare/", "/pricing/"], name="Switching to swiro",
  close=("Tell us what you’d be moving from", "Join the waitlist and say which system you’re on and roughly how many families you have."))

page("/safety/", "Swimmer privacy and data safety for clubs | swiro",
  "Who can see what in swiro, how accounts for swimmers under 13 work, and what happens when a family asks for its data or wants it deleted.",
  "Who can see your swimmers’ information",
  "Most of the people in a swim club are kids. Your safe sport coordinator and your board will ask who can see what, so here’s the answer for each role.",
  sec("By role", more=facts(
   ("Parents", "See their own household: swimmers, bills, documents and messages. They can’t open another family’s. Club news and team records are shared with everyone."),
   ("Swimmers", "See their own schedule, times and goals. They can change their bio and, if you allow it, pick their own events."),
   ("Coaches", "See the roster, practices, meets and attendance. They can’t see the club’s finances."),
   ("Admins", "Run the club. Sensitive steps, like refunds or approving a deletion, ask for a second sign-in code."),
   ("Anyone on the web", "Sees your club’s website once you publish it. swiro never adds swimmers or their times to it."),
   ("swiro staff", "Can open a club to help with a problem. It’s time-limited, and what they change is written in your club’s log.")), tone="white"),
  sec("Kids and their data", more=facts(
   ("Under 13", "A swimmer under 13 can’t have a login until a parent of that household gives consent. If the parent takes it back, the login stops working."),
   ("No ads", "Club and swimmer information isn’t sold or used for advertising."),
   ("A copy of everything", "A parent can ask for a copy of what the club holds on their family."),
   ("Deleting a family", "A parent can ask for their data to be deleted. An admin reviews it first. Financial records are kept without the family’s details, because accounting needs them."),
   ("Card numbers", "Parents pay on Stripe’s page. swiro never stores a card number."),
   ("A record of changes", "Admins can look up who changed what, and when."))),
  sec("Messages between coaches and swimmers", f"""A conversation in swiro is about a swimmer, and it’s shared. The swimmer’s parents and the club’s staff can read all of it, and the page says so at the top. A coach who needs to tell a 14-year-old to skip paddles can do it there, and the parent sees the same words at the same time.

That makes it easier to follow rules on electronic communication with minors, which usually ask for a parent to be included. Your club’s own policy still decides what coaches should and shouldn’t send. {link("/features/communication/", "How messages work")}""", tone="sky"),
  sec("How the data is protected", """Everything between your phone and swiro is encrypted. Admins use a second code from an authenticator app for sensitive work, and an admin session that sits idle for 15 minutes is signed out.

Each club’s records are kept apart in the database itself, so one club’s screen can’t be made to show another club’s swimmers. Backups are encrypted and kept for about 30 days. The log of who changed what is kept for seven years unless your club asks for something different.

Documents that families upload, like medical forms, open only for the people allowed to see them, and the club’s log records when staff open one."""),
  faq=[("Do swimmers have to have accounts?", "No. Registration, meets, bills and forms all work from a parent’s account."),
   ("Can we see which parent gave consent for a child’s login?", "Yes. The swimmer’s page shows who gave it and when."),
   ("What can people see on the club’s website?", f"What you put on its pages. Practice times, coaches, meets and news show only if you add a section for them, and only news and events you’ve marked public. {link('/features/club-page/', 'See a sample website')}"),
   ("Who takes the card payments?", "Stripe does. Parents type card details on Stripe’s own page."),
   ("What happens to our data if we leave?", "You get a full copy, and then the club’s records are deleted from swiro.")],
  related=["/features/communication/", "/for/boards/", "/features/registration/"], cta=False, name="Safety and privacy",
  close=("Ask us anything about privacy", f"If your board or LSC has a list of questions, send it to <a href='mailto:{MAIL}'>{MAIL}</a>."))

page("/waitlist/", "Join the swiro waitlist for your swim club",
  "Put your swim club on the swiro waitlist. Tell us what you use now and what you’d like to fix, and we’ll write to you when we’re ready to set you up.",
  "Join the waitlist",
  "Tell us about your club and we’ll write to you when we’re ready to set it up.",
  raw(f'''<div class="wrap ask-grid"><div class="txt"><h2>What helps us to know</h2>
   <ul class="plain"><li>Roughly how many swimmers and families you have</li><li>What annoys you about the system you have</li><li>When your next season starts</li></ul><p>You can also write to <a href="mailto:{MAIL}">{MAIL}</a>.</p></div>
  <form class="ask" data-to="{MAIL}" action="mailto:{MAIL}" method="post" enctype="text/plain">
    <label>Your name<input name="name" autocomplete="name" required></label>
    <label>Club<input name="club" autocomplete="organization" required></label>
    <label>What do you use now?<select name="system"><option value="">Choose one</option><option>TeamUnify or SportsEngine Motion</option><option>Commit Swimming</option><option>SwimTopia</option><option>Spreadsheets and email</option><option>Something else</option></select></label>
    <label>Anything we should know?<textarea name="note" rows="3"></textarea></label>
    <button class="btn" type="submit">Write the email</button>
    <p class="form-msg" role="status">This opens your email app with the message filled in. You’re on the list once you send it.</p>
  </form></div>''', "dark on-dark"),
  raw(f'''<div class="wrap"><h2>While you wait</h2>{facts(
   (link("/tools/workout-calculator/", "Type in a practice"), "The workout box on this site runs the same code as the app."),
   (link("/tools/meet-file-viewer/", "Open a meet file"), "See every event and age group in a host’s file without installing anything."),
   (link("/pricing/", "Work out your cost"), "The calculator counts card fees as well as the subscription."),
   (link("/switching/", "Plan your move"), "See which spreadsheets to export from the system you have."))}</div>''', "white"),
  faq=[("Does joining commit us to anything?", "No. It costs nothing, and you can ask to come off the list whenever you like."),
   ("What do you do with our details?", f"We use them to write to you about swiro. {link('/privacy/', 'Privacy and cookies')} has the rest.")],
  cta=False, name="Join the waitlist")

page("/privacy/", "Privacy and cookie policy for swiro.app | swiro",
  "The swiro.app website sets no cookies, has no analytics or ads, and doesn’t collect or sell anything about you. This page covers the website only.",
  "Privacy and cookies on this website",
  "swiro.app doesn’t set cookies, track you, or collect or sell anything about you. Last updated December 31, 2026.",
  article(
   ("What this covers", f"""This policy is for the website at swiro.app, which is the one you’re reading. The swiro app that clubs sign in to is separate and has its own privacy policy. {link("/safety/", "Safety and privacy")} describes how the app treats swimmers’ information."""),
   ("What we collect", """We don’t collect anything from you when you read this website. It has no accounts, analytics, ads or tracking pixels. We have nothing to sell or share, and we don’t sell or share personal information."""),
   ("Cookies", """This website doesn’t set any cookies, and it doesn’t save anything in your browser’s storage. That’s why there’s no cookie banner. Your browser may keep its own copy of our pages and pictures so they load faster, and you can clear that in its settings."""),
   ("GitHub, which hosts the site", """The website is served by GitHub Pages. <a href="https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection" rel="noopener">GitHub says</a> it logs and stores the IP address of each visitor for security. We don’t see those logs. <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub’s privacy statement</a> explains what it does with them."""),
   ("Calculators and demos", """The calculators, the workout box and the meet file reader run in your browser. What you type and the files you open stay on your computer and aren’t sent to us."""),
   ("If you email us", f"""The waitlist form doesn’t send anything by itself. It opens a message in your own email app, and we get it only if you send it. Then we have your email address and whatever you wrote, the same as with any email.

We use that to reply and to write to you about swiro. We don’t sell it or use it for anyone else’s advertising. To come off the waitlist or have your emails deleted, write to <a href="mailto:{MAIL}">{MAIL}</a>."""),
   ("Links to other websites", """Some pages link to other companies’ websites. Those have their own policies, and may use cookies."""),
   ("Changes and questions", f"""If this policy changes, we’ll update this page and the date at the top. Questions can go to <a href="mailto:{MAIL}">{MAIL}</a>.""")),
  cta=False, name="Privacy and cookies")

page("/404.html", "Page not found | swiro", "", "There’s no page in this lane", f'The address may be mistyped, or the page has moved. If a link on our site sent you here, <a href="mailto:{MAIL}">tell us</a> and we’ll fix it.',
  raw(f'''<div class="wrap"><h2>You may have been looking for</h2>{facts((link("/features/"), "What swiro does for practices, meets, billing and families"), (link("/pricing/"), "$179 a month for the whole club"), (link("/tools/"), "Time converter, workout calculator, meet file viewer and more"), (link("/guides/"), "Meet files, dues, training zones and lanes"))}</div>''', "white"),
  after='<div class="wrap under"><p class="lost" aria-hidden="true">404</p></div>', see=("/", "Go to the home page"), name="Not found")
