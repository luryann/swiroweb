"""Comparisons. Every fact about another product is from its own public pages or a named source, read December 2026.
Recheck them before changing the date in CHECKED."""
from kit import *
from content.menu import COMPARE

CHECKED = "December 2026"
src = lambda *ls: raw('<div class="wrap split"><h2 class="small">Where this came from</h2><div class="txt"><p>' + f"We read these pages in {CHECKED}. Prices and features change, so check with the company before you decide. If something here is out of date, <a href=\"mailto:{MAIL}\">tell us</a> and we’ll fix it.</p><ul class=\"plain\">" + "".join(f'<li><a href="{u}" rel="nofollow">{t}</a></li>' for t, u in ls) + "</ul></div></div>", "")

page("/compare/commit-swimming/", "swiro vs Commit Swimming: price and features | swiro",
  "swiro and Commit Swimming compared for swim clubs: what each one costs, what Commit does that swiro doesn’t, and where swiro fits better.",
  "swiro and Commit Swimming, side by side",
  "Commit is the closest thing to swiro. It’s good, it’s been around longer, and it does several things we don’t. Here’s how to tell which one suits your club.",
  sec("The short version", """Look at Commit first if you want phone alerts, a full website built inside your team software, deposits that post themselves to QuickBooks or Xero, or a pace clock on a pool television. swiro has none of those today.

Look at swiro if you want every feature in one plan with no limit on staff logins, lanes booked on a timetable, sibling discounts that work themselves out, and a host’s .hyv or .ev3 file turned into a meet.""", tone="white"),
  raw(f'''<div class="wrap"><div class="head"><h2>Price</h2><p>Commit has four plans and includes a number of staff logins with each. Ours is one plan. The figures below are monthly prices from each company’s own page.</p></div>{table(
   ("Plan", "Price a month", "Staff logins included"),
   ("Commit Coach", "$39", "2"), ("Commit Workouts", "$69", "6"), ("Commit Team Basic", "$129", "12"), ("Commit Team Premium", "$249", "20"), ("swiro", "$179 ($149 for the first 10 clubs)", "No limit"))}
   <div class="txt after"><p>Extra staff logins on Commit are $12 a month each, and paying for a year costs ten months. Neither company charges per swimmer.</p>
   <p>If you only want to write workouts, Commit’s Coach plan is much cheaper than swiro and we’d tell you to buy it. Team Basic is cheaper too, and covers billing and registration. The website builder, records and top times come with Team Premium. Compared with that plan, swiro is $70 a month less, or $840 over a year of monthly payments.</p></div></div>''', "sky"),
  raw(f'''<div class="wrap"><h2>What each one does</h2>{table(
   ("", "swiro", "Commit Swimming"),
   ("Workouts in coach shorthand", "Yes", "Yes, and different send-offs for subgroups in one workout"),
   ("Season plans by phase", "Yes, with weekly yardage targets", "Yes, with weekly volume for each zone"),
   ("Pace clock on a pool screen", "No", "Yes"),
   ("Lane booking on a timetable", "Yes", "We didn’t find it on their site"),
   ("Swimmer sleep and soreness check-ins", "Yes", "We didn’t find it on their site"),
   ("Entry files for the host", "Yes, .hy3 and .sd3 with two reports", "Yes"),
   ("Results import", ".sd3", "Several file types, including .hy3"),
   ("Heat and lane lists for families", "No", "Yes"),
   ("Relay builder", "Yes, up to 400 yards or meters", "Yes"),
   ("Team records and top times", "Yes", "Yes, on Team Premium"),
   ("Sibling discounts", "Automatic, by position in the family", "By coupon code or credit"),
   ("QuickBooks", "CSV files you import", "Live connection, and Xero too"),
   ("Volunteer hours and buyouts", "Yes", "Yes, counted in credits"),
   ("Fundraising pages", "No", "Yes"),
   ("Club website", "One public page", "A full site builder on your own domain"),
   ("Phone app", "In the browser now, apps with alerts coming", "Apps for iPhone and Android with alerts"),
   ("Free trial", "No, we do a walkthrough", "10 days, with no card needed"))}</div>''', "white"),
  sec("Where Commit is ahead", """Their phone app is the big one. Ours are on the way and will have push notifications, but theirs are in the stores now. If you cancel practice at four o’clock, a Commit club can send an alert to every phone. swiro sends an email. For a club with outdoor water and summer lightning, that may settle it.

Commit also has customers who’ll talk to you, years of reviews, and staff who have moved clubs off other systems many times. Ask them for a reference in your LSC. We can’t give you one yet."""),
  sec("Where we think swiro is better", f"""Pool space. Most clubs rent lanes and share them between groups, and the plan lives on a whiteboard. In swiro {link("/features/lanes/", "the lanes are a chart")} you can drag groups around on, with a warning when a lane gets crowded.

Family billing. Discounts for second and third swimmers are a setting, so {link("/features/billing/", "every family’s total")} is worked out the same way each month without anybody handing out codes.

Getting a meet in. You can {link("/tools/meet-file-viewer/", "try our meet file reader")} right now with the host’s file, before you’ve spoken to us.

Logins. Give one to every assistant, board member and volunteer coordinator without counting.""", tone="sky"),
  sec("How to choose", """Ask both companies to do the same three things while you watch. Load the host’s file for your next meet. Bill a family with three swimmers in three groups, one of whom joined on the 12th. Cancel a practice and show you what a parent sees.""", tone="white"),
  src(("Commit Swimming pricing", "https://www.commitswimming.com/pricing"), ("Commit Swimming billing features", "https://www.commitswimming.com/features/club-billing"), ("Commit Swimming meet features", "https://www.commitswimming.com/features/meet-entries-results")),
  faq=[("Can we move from Commit to swiro?", f"Yes. Export your members and times as spreadsheets and import them. {link('/switching/', 'How switching works')}"),
   ("Is swiro cheaper than Commit?", "It’s cheaper than Team Premium at $249 and dearer than the other three plans. What you need from the plan decides it."),
   ("Is swiro connected with Commit Swimming?", "No. They’re separate companies, and this page is our own reading of what they publish.")],
  related=["/compare/teamunify/", "/compare/swimtopia/", "/pricing/", "/features/lanes/"], name="swiro and Commit Swimming",
  close=("Ask us the awkward questions", "If you’ve already had a Commit demo, tell us what you liked and we’ll say whether we have it."))

page("/compare/teamunify/", "Looking for a TeamUnify alternative? | swiro",
  "TeamUnify is now SportsEngine Motion. What that means for a swim club deciding whether to stay, which questions to ask, and how moving to swiro works.",
  "If your club is still on TeamUnify",
  "TeamUnify’s own web address now shows SportsEngine Motion, a product for swim clubs and other class-based businesses. Here’s how to decide whether to stay.",
  sec("What happened to TeamUnify", f"""A lot of swim clubs grew up on TeamUnify. SportsEngine owned it, and its site now leads to SportsEngine Motion, which was previously called GoMotion. SportsEngine has since become part of PlayMetrics.

Motion’s site says it’s a fit for gymnastics, dance and cheer businesses as well as swim clubs and swim schools. That’s a wider audience than TeamUnify had. It doesn’t mean swimming is neglected, and it’s fair to ask them what’s planned for meets and times in the next year.""", tone="white"),
  sec("Reasons to stay", """If your club’s website, member list, billing and times are all in there and working, staying is the least effort. Your parents know where things are. Your meet person knows which button to avoid.

Changing software costs a volunteer several weekends. If your list of complaints is short, a phone call to their support is cheaper than a move.""", tone=""),
  sec("Reasons clubs look around", """These are the things to check in your own club before you decide, since they’re the jobs a swim club does most.""", more=facts(
   ("How long an entry file takes", "Time it. From the host’s email to a file you’d send, for your last meet."),
   ("How dues are worked out", "See whether the sibling discounts are automatic or whether your treasurer fixes them by hand."),
   ("What parents complain about", "Ask five of them. It’ll be the same two things."),
   ("What you pay in total", "Add the yearly cost of fees on payments to any subscription. Use last year’s figures."),
   ("Who knows how it works", "If it’s one person, that’s a problem whichever software you use.")), tone="sky"),
  sec("How swiro differs", f"""swiro is only for swim clubs. {link("/features/meet-entries/", "Meet entries")} start from the host’s .hyv or .ev3 file. {link("/features/lanes/", "Lanes")} are booked on a chart. {link("/features/workouts/", "Workouts")} are typed in shorthand and added up as you go. The price is $179 a month however large the club is.

There are things you’d give up. swiro has one public page and no website builder, so a club with a big TeamUnify site would need somewhere else for it. It has no app in the stores and doesn’t send texts. It’s also new, and has no long list of clubs to call.""", tone="white"),
  sec("Moving from TeamUnify", more=steps(
   ("Export your members", "You need families, parents, emails, swimmers, birthdays and groups. One wide spreadsheet is fine."),
   ("Export times and open invoices", "If you can get results as .sd3 files, those work too."),
   ("Import into swiro and check", "Compare the number of swimmers, and the total owed, with the old system on the same day."),
   ("Invite families", "Give them two weeks to sign in and save a card."),
   ("Turn off the old billing last", "Cancel after the final month’s payments have come in, and check the notice period first.")), tone=""),
  src(("SportsEngine Motion", "https://www.sportsengine.com/motion/"), ("SportsEngine Motion pricing", "https://www.sportsengine.com/motion/pricing")),
  faq=[("Is TeamUnify shutting down?", "We don’t know of any announcement that existing clubs will be cut off. Ask SportsEngine directly about your own account."),
   ("Will our TeamUnify export work?", "swiro reads spreadsheets by matching columns, so the layout doesn’t matter much. We’d like to see your file before promising anything, because we haven’t moved many clubs yet."),
   ("Can we keep our website?", "Not inside swiro. You’d need another host for it. Some clubs find that one public page is enough."),
   ("Is swiro connected with TeamUnify or SportsEngine?", "No.")],
  related=["/compare/sportsengine-motion/", "/switching/", "/guides/switching-software/", "/compare/commit-swimming/"], name="swiro and TeamUnify",
  close=("Show us your export", "Send the column headings from your member list, without any names, and we’ll tell you how well it would import."))

page("/compare/sportsengine-motion/", "swiro vs SportsEngine Motion: what you’d pay | swiro",
  "SportsEngine Motion has no monthly fee and takes 1% of payments. swiro is $179 a month. See which costs a swim club less at different sizes.",
  "swiro and SportsEngine Motion: which costs less?",
  "Motion takes a share of each payment and swiro charges by the month, so the answer depends on how much your club bills.",
  sec("How each one charges", """Motion’s pricing page lists a $295 fee to start and no monthly subscription. After that it takes a 1% technology fee on each transaction, on top of card processing at 2.9% + 30¢.

swiro is $179 a month, or $149 for the first 10 clubs, with the same card fee of 2.9% + 30¢ and nothing else on top. The card fee is equal, so the comparison comes down to 1% of what you bill against $179.""", tone="white"),
  raw(f'''<div class="wrap"><div class="head"><h2>The sums</h2><p>Card processing is left out because it’s the same for both. Motion’s $295 to start is left out too, since you only pay it once.</p></div>{table(
   ("Club bills a month", "Motion, 1%", "swiro", "Cheaper"),
   ("$5,000", "$50", "$179", "Motion by $129"), ("$10,000", "$100", "$179", "Motion by $79"), ("$17,900", "$179", "$179", "The same"), ("$30,000", "$300", "$179", "swiro by $121"), ("$60,000", "$600", "$179", "swiro by $421"))}
   <p class="after">A club with 100 families paying $180 a month is right on the line. Below that Motion costs less, and above it swiro does. At our $149 price the line is $14,900 a month.</p></div>''', "sky"),
  sec("What the price doesn’t tell you", """Motion is made for several kinds of business. Its pages talk about class enrollment, makeup credits and private lessons, and it lists dance studios and gyms before swim clubs. If you also run a swim school with lessons that fill and empty every month, that’s in its favor.

swiro is made for a competitive club. It knows what a send-off is, which events an 11-year-old can swim, and that a family with three swimmers expects to pay less for the third. It doesn’t sell lessons by the class.""", tone="white"),
  raw(f'''<div class="wrap"><h2>What you’d get</h2>{table(
   ("", "swiro", "SportsEngine Motion"),
   ("Made for", "Competitive swim clubs", "Class-based businesses, swim clubs and swim schools"),
   ("Website", "One public page", "An integrated website"),
   ("Phone app", "In the browser now, iPhone and Android apps coming", "Store app"),
   ("Text messages", "No", "Yes, according to customers on its site"),
   ("Class enrollment and makeup credits", "No", "Yes"),
   ("Workouts in shorthand with yardage", "Yes", "Ask them to show you"),
   ("Lanes on a timetable", "Yes", "Ask them to show you"),
   ("Reading .hyv and .ev3 meet files", "Yes", "Ask them to show you"),
   ("Cost as the club grows", "Stays the same", "Rises with what you bill"))}</div>''', ""),
  sec("Two things to read in the terms", """Motion’s pricing page asks for 30 days’ notice to cancel, and says it may switch off a club that hasn’t used its electronic payments after 90 days. If most of your families pay by check, ask what that means for you.""", tone="sky"),
  src(("SportsEngine Motion pricing", "https://www.sportsengine.com/motion/pricing"), ("SportsEngine Motion overview", "https://www.sportsengine.com/motion/")),
  faq=[("Is Motion really free?", "There’s no monthly fee on its pricing page. You pay $295 to start and 1% of each transaction, as well as card processing."),
   ("Which is better for a small club?", "On price alone, Motion, if you bill less than about $17,900 a month. Look at the meet entry and workout tools before you decide on price alone."),
   ("We run lessons and a team. What should we use?", "If lessons are most of your income, Motion is likely the better fit. swiro is built around the team."),
   ("Is swiro connected with SportsEngine?", "No.")],
  related=["/compare/teamunify/", "/pricing/", "/tools/dues-calculator/", "/compare/commit-swimming/"], name="swiro and SportsEngine Motion",
  close=("Bring last year’s billing total", "We’ll work out the cost of each with you, and tell you if Motion is cheaper."))

page("/compare/swimtopia/", "swiro vs SwimTopia for year-round swim clubs | swiro",
  "SwimTopia is popular with summer swim teams and charges by the athlete. See when it’s the better buy and when a year-round club would want swiro.",
  "swiro and SwimTopia: summer team or year-round club?",
  "They’re built for different seasons. If you swim from May to July, SwimTopia is probably the right choice and a lot cheaper.",
  sec("Start with your season", """SwimTopia is well known among summer league and recreational teams. Its help center describes an annual subscription with a fee for each athlete, and the billing year for summer teams runs from July to June.

swiro is for clubs that practice most of the year, bill families every month and enter meets run by other clubs. If your season is nine weeks long, you’d be paying us for ten months when nobody’s in the water.""", tone="white"),
  raw(f'''<div class="wrap"><div class="head"><h2>Price</h2><p>The software directory Capterra lists SwimTopia from $150 a year, plus $1.50 or $3 for each athlete depending on the plan. We’ve used the $3 figure. Other sites give different numbers, so get a quote.</p></div>{table(
   ("Team", "SwimTopia, a year", "swiro, a year"), ("60 swimmers", "$330", "$2,148"), ("120 swimmers", "$510", "$2,148"), ("250 swimmers", "$900", "$2,148"))}
   <p class="after">On these numbers SwimTopia costs less at every size. The reason to pay more for swiro is what it does between September and May.</p></div>''', "sky"),
  sec("When SwimTopia makes more sense", more=facts(
   ("You’re a summer team", "The pricing and the yearly cycle fit."),
   ("You host dual meets", "Running meets between neighborhood teams is a large part of what it’s known for. swiro prepares entries and doesn’t run the meet."),
   ("You charge once", "One registration fee a year doesn’t need monthly billing."),
   ("You want to try it first", "It offers a 14-day trial. We do a walkthrough.")), tone="white"),
  sec("When swiro makes more sense", more=facts(
   ("Families pay every month", f"Dues by group, sibling discounts, {link('/features/autopay/', 'autopay')} and late fees."),
   ("You share a pool", f"Groups need {link('/features/lanes/', 'lanes')} at set times, and the plan changes most weeks."),
   ("Coaches write training", f"{link('/features/workouts/', 'Workouts')}, zones, {link('/features/season-plans/', 'season plans')} and yardage for each swimmer."),
   ("You travel to meets", "The host sends a .hyv or .ev3, and wants a .hy3 or .sd3 back."),
   ("Swimmers chase cuts", f"{link('/features/times/', 'Time standards')}, goals and how far there is to go.")), tone=""),
  sec("Clubs that do both", """Some year-round clubs run a summer league team as well. You can keep SwimTopia for the summer team and use swiro for the club. It means two logins for some families in June and July, and it’s often still simpler than forcing one system to do both jobs.""", tone="sky"),
  src(("SwimTopia help center on billing", "https://help.swimtopia.com/hc/en-us/articles/4414700335259"), ("SwimTopia on Capterra", "https://www.capterra.com/p/148278/SwimTopia/pricing/")),
  faq=[("Is swiro good for summer leagues?", "It would work, but you’d pay more and use less of it. We’d point you to something priced for a summer season."),
   ("Can we move from SwimTopia?", f"Yes, if you can export families and swimmers as a spreadsheet. {link('/switching/', 'How switching works')}"),
   ("Does swiro run dual meets?", "No. It handles your team’s entries and results."),
   ("Is swiro connected with SwimTopia?", "No.")],
  related=["/compare/commit-swimming/", "/pricing/", "/features/", "/tools/relay-calculator/"], name="swiro and SwimTopia",
  close=("Not sure which kind of club you are?", "Tell us your season and how you bill, and we’ll say so if SwimTopia is the better buy."))

page("/compare/spreadsheets/", "Running a swim club on spreadsheets | swiro",
  "Plenty of swim clubs run on spreadsheets, group texts and email. When that’s fine, when it starts costing you money, and how to fix it cheaply.",
  "When spreadsheets are fine, and when they stop being fine",
  "A club of 25 swimmers with one careful volunteer can run on a spreadsheet for years. We’d rather tell you that than sell you something.",
  sec("When to leave it alone", """If you have one practice group, one fee, and a treasurer who likes spreadsheets, you’re probably fine. swiro would cost you over $7 per swimmer each month at that size, and most of it would sit unused.

Put the sheet somewhere shared, lock the formulas, and make sure a second person can open it. That gets you most of what software would.""", tone="white"),
  sec("Signs it has stopped working", more=facts(
   ("Somebody was billed wrong twice", "Once is a typo. Twice means the rules are too complicated for the sheet."),
   ("The roster has versions", "If coaches ask “is this the latest one,” it usually isn’t."),
   ("Meet entries take an evening", "Typing names and times into an entry file by hand is where mistakes reach the host."),
   ("Only one person understands it", "They’ll leave. Everyone does when their kid graduates."),
   ("Medical forms are in an inbox", "A coach needs to know about an allergy at the pool, and the email is on someone else’s laptop."),
   ("You don’t know who owes you", "If it takes more than ten minutes to find out, some of that money isn’t coming back.")), tone="sky"),
  raw(f'''<div class="wrap"><div class="head"><h2>What the time is worth</h2><p>These are our guesses for a club of about 80 families. Change them to your own before you show a board.</p></div>{table(
   ("Job", "By spreadsheet, a month", "In swiro, a month"),
   ("Work out and send dues", "5 hours", "30 minutes"), ("Chase late payments", "3 hours", "1 hour"), ("One meet’s entries", "4 hours", "1 hour"), ("Roster changes and questions", "2 hours", "30 minutes"), ("Total", "14 hours", "3 hours"))}
   <p class="after">At $179, that would be about $16 for every hour saved. Whether it’s worth it depends on how easy it is to find volunteers.</p></div>''', "white"),
  sec("Things you can fix for free", f"""Some of this doesn’t need software at all. Our {link("/tools/dues-calculator/", "dues calculator")} works out what to charge. The {link("/tools/meet-file-viewer/", "meet file viewer")} opens a host’s file so you can read it. The {link("/guides/volunteer-hours/", "guide to volunteer hours")} has a policy you can adapt, and the {link("/guides/meet-entry-checklist/", "entry checklist")} works with any system, including paper."""),
  sec("If you do move, your spreadsheet is a good start", f"""swiro imports CSV files, which any spreadsheet can save. You match your columns to ours, so you don’t need to rearrange anything. It points out the rows with a missing birthday and the two families who might be one. {link("/switching/", "How importing works")}""", tone="sky"),
  faq=[("What size of club should think about software?", "There’s no line, but the trouble usually starts at about 50 swimmers or three practice groups, whichever comes first."),
   ("Is there something cheaper than swiro?", f"Yes. {link('/compare/sportsengine-motion/', 'SportsEngine Motion')} has no monthly fee, and {link('/compare/swimtopia/', 'SwimTopia')} is priced for summer teams."),
   ("Can we use swiro for billing only?", "Yes, though the price is the same. Clubs that only want invoices may do better with a general invoicing tool."),
   ("Can we still export to a spreadsheet?", "Yes. Members, invoices, payments and most reports download as CSV files.")],
  related=["/tools/dues-calculator/", "/switching/", "/pricing/", "/guides/volunteer-hours/"], name="swiro and spreadsheets",
  close=("Bring the spreadsheet", "We’ll import it while you watch and you can see whether it’s worth changing."))

page("/compare/", "Compare swim club software and prices | swiro",
  "How swiro compares with Commit Swimming, TeamUnify, SportsEngine Motion, SwimTopia and spreadsheets, with prices and when to choose each one.",
  "Swim club software compared, including when to pick someone else",
  "We read what the other companies publish and wrote down what it costs, what it does and who it suits. Sometimes the answer isn’t swiro.",
  raw(f'''<div class="wrap"><div class="head"><h2>At a glance</h2><p>Prices are from each company’s own page, except SwimTopia’s, which is from Capterra. We checked them in {CHECKED}.</p></div>{table(
   ("Product", "What it costs", "Best for", "Look elsewhere if"),
   (link("/pricing/", "swiro"), "$179 a month for everything", "Year-round clubs with several groups, shared lanes and monthly dues", "You need texts, a full website or a store app today"),
   (link("/compare/commit-swimming/", "Commit Swimming"), "$39 to $249 a month by plan", "Coaches who want a phone app, a website builder and live bookkeeping", "You have a lot of staff, or need lane booking"),
   (link("/compare/sportsengine-motion/", "SportsEngine Motion"), "$295 once, then 1% of payments", "Swim schools, and clubs billing under about $17,900 a month", "You bill a lot, or want tools made only for swimming"),
   (link("/compare/teamunify/", "TeamUnify"), "Now SportsEngine Motion", "Clubs already on it and happy", "You’re starting fresh"),
   (link("/compare/swimtopia/", "SwimTopia"), "From $150 a year plus a fee per athlete", "Summer and recreational teams", "You bill monthly and train all year"),
   (link("/compare/spreadsheets/", "Spreadsheets"), "Free, apart from your evenings", "Small clubs with one group and one fee", "Only one person understands it"))}</div>''', "white"),
  sec("How to compare them yourself", """Feature lists all look alike, including ours. What separates these products is how they handle your club’s odd cases, so bring some.

Use the same five for each company. A family with three swimmers in different groups. A swimmer who joined in the middle of the month. Your next host’s event file. A practice that moves at four o’clock. A parent who wants last year’s payments for their taxes. Ask to see each one done, on a phone where a parent would use a phone.

Then ask what it costs for a year, with card fees, at your size. Get that in writing.""", tone="sky"),
  sec("Questions worth asking any of them", more=facts(
   ("What does it cost to leave?", "Ask for the notice period and watch someone export your members, invoices and times."),
   ("Who can read messages to my swimmers?", "You want the answer to include parents."),
   ("What happens when a card fails?", "How many tries, how far apart, and who gets told."),
   ("Do you charge per swimmer, per login or per payment?", "Any of these can be fine. You need to know which."),
   ("Who will answer when we’re stuck?", "And on which days, since meets are at weekends."),
   ("Can I speak to a club like ours?", "A club your size, in a shared pool. We can’t offer that yet and the others can."))),
  faq=[("Why does swiro recommend competitors?", "A club that picks the wrong software is unhappy for a year and tells every other club about it. We’d rather you chose well."),
   ("How often do you update this?", f"These pages were last checked in {CHECKED}. The date is on each one.")],
  related=["/guides/switching-software/", "/pricing/", "/for/boards/"], name="Compare swim club software",
  close=("Tell us who else you’re looking at", "We’ll show you the parts where we differ and skip what’s the same."))
