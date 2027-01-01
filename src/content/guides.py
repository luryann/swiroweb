"""Guides that help whether or not someone uses swiro."""
from kit import *
from content.menu import GUIDES

page("/guides/meet-file-types/", "Swim meet file types: .ev3, .hyv, .hy3 and .sd3 | swiro",
  "What .ev3, .hyv, .hy3 and .sd3 swim meet files are for, which one to send the host, which to import, and what to do when one won’t open.",
  "What all those swim meet files are for",
  "A host emails you a ZIP with four files in it and none of them opens. Here’s what each one is. If your club uses swiro, you drop the ZIP in and skip most of this.",
  raw(f'''<div class="wrap"><div class="head"><h2>The quick answer</h2><p>Events go out from the host to the clubs, entries come back, and results go out after the meet.</p></div>{table(
   ("File", "What’s in it", "Who sends it", "What you do with it"),
   (".ev3", "Events, sessions, start times, age groups and fees", "The host, before the meet", "Load it into your team software"),
   (".hyv", "The same events in an older format, with less about sessions", "The host, before the meet", "Load it if there’s no .ev3"),
   (".hy3", "Your swimmers and their entries, or results afterwards", "You, then the host", "Send it with your entries"),
   (".sd3", "Entries or results in a format many programs share", "You, then the host", "Send it, or import it for results"),
   (".zip", "Any of the above, packed together", "Either", "Most software takes it as it is"),
   (".pdf", "The meet letter, psych sheet or results to read", "The host", "Read it"))}</div>''', "white"),
  article(
   ("Event files: .ev3 and .hyv", f"""The event file is the meet before anyone has entered it. It’s plain text, with one line for each event and the parts separated by semicolons. This is a line from our sample meet.

<pre tabindex="0">1;1;F;1;I;G;11;12;200;A;0;;;N;7.5;;;;;;;1;1;1;08:30AM;Y;3;3;0;0</pre>

Read from the left, that’s event 1, a final, an individual event, girls, ages 11 to 12, 200, stroke A, which is freestyle. The entry fee is $7.50, and it’s in session 1, which starts at 8:30 in the morning. The Y near the end means yards.

If the host sends both an .ev3 and a .hyv, use the .ev3, since it has the session times. Compare them if you can. They’re exported separately, so when an event was added late one of the two might be out of date.

You can read either one in our {link("/tools/meet-file-viewer/", "meet file viewer")} without installing anything."""),
   ("Entry files: .hy3 and .sd3", f"""Once your coach has approved the entries, your team software makes a file for the host. It lists each swimmer with their name, birthday, ID number, and the events and seed times.

The .hy3 file holds more detail and is what most host software likes best. Each line ends with a check number worked out from the rest of the line, which is why you can’t fix a typo in one by hand. Change a letter and the software will refuse it.

The .sd3 file follows a standard for swapping swim data between different programs. It has fixed columns, so a name always starts at the same place on the line. If a host uses something unusual, this is the one most likely to work.

When you’re not sure, send both, and say which meet and team they’re for in the email.

{inapp("In swiro, both come in one download", f"After a coach approves the entries, press Download entry files. You get a ZIP with the .hy3, the .sd3, two printed reports and a log. If a swimmer is missing a birthday, swiro names them before it makes anything. " + link("/features/meet-entries/", "How meet entries work"), shot("meet-export", "A finished meet in swiro with 62 approved entries and a Download entry files button"))}"""),
   ("Results files", """After the meet the host sends results, as .hy3 or .sd3. Your software matches each swim to your swimmer, usually by ID number and then by name and birthday.

That second step is where swims go missing. If Katie is Katherine on her membership and Katie in your roster, and her ID isn’t in your system, the software may not connect them. Look at the unmatched list after every import. It takes two minutes, and it saves a parent asking in March why an October time isn’t there.

swiro imports .sd3 results, loose or in a .zip. If you’ve been sent only a .hy3, ask the host for an .sd3. Nearly all meet software can make one."""),
   ("If a file won’t open", """Double-clicking won’t work on any of these, because your computer doesn’t know which program they belong to. Import them from inside your team software.

If the import fails, the file may have been changed on the way. Some email systems strip attachments they don’t recognize, or add characters to text files. Ask the host to put it in a .zip and send it again.

Opening an .ev3 in a spreadsheet to have a look is fine. Saving it from there isn’t, because the spreadsheet will change the dates and drop leading zeros."""),
   ("Be careful where you send them", """Entry and results files contain children’s full names and birthdays. Send them to the address in the meet letter. Don’t post them on your website or in a group chat, and delete old copies from the shared laptop.

Event files don’t have any people in them, so those can go anywhere.""")),
  faq=[("What’s the difference between .ev3 and .hyv?", "Both describe the events in a meet. The .ev3 is newer and includes sessions and start times."),
   ("Can I convert .hy3 to .sd3?", "Your team software can export either one from the same entries. Converting between the files directly isn’t something we’d trust for a real meet."),
   ("Which file do I email to the meet host?", "The .hy3 if they don’t say, or the whole ZIP your software makes."),
   ("What is SDIF?", "It’s the standard the .sd3 format follows. The letters stand for Standard Data Interchange Format.")],
  kind="article", related=["/tools/meet-file-viewer/", "/guides/meet-entry-checklist/", "/features/meet-entries/", "/for/meet-entry/"], name="Meet file types", cta=False,
  see=("/features/meet-entries/", "See swiro handle these files"), close=("You shouldn’t need to know any of this", "The volunteer who understands meet files eventually leaves, and the next one starts from nothing. swiro reads what the host sends and makes what the host wants back, so entries don’t depend on one parent knowing the formats."))

page("/guides/meet-entry-checklist/", "Swim meet entry checklist for clubs | swiro",
  "A swim meet entry checklist for club volunteers: what to do when the meet letter arrives, before the deadline, on meet day, and after results come in.",
  "A swim meet entry checklist",
  "Everything between the host’s email and the results, in order. Most of it is chasing answers and retyping them, and swiro takes over both.",
  article(
   ("When the meet letter arrives", f"""Read the whole letter once before you load anything. Hosts bury the important part on page three.

<ul><li>When entries are due, and in which time zone if the host is in another state</li><li>The {link("/guides/age-up-date/", "age-up date")}, which is often the first day of the meet and sometimes isn’t</li><li>How many events a swimmer can enter each day and in the whole meet</li><li>Qualifying times, and what happens to swimmers without one</li><li>Whether relays are due with the entries or at the meet</li><li>What the host charges for each event, for each swimmer and for each relay</li><li>How many timers your club has to bring</li><li>Whether there’s a cap. Popular meets fill up before the deadline.</li></ul>

Then load the event file and compare it with the letter. Check the number of events, the age groups and one or two fees."""),
   ("Two to three weeks before entries are due", """Open the meet to families with a deadline that’s earlier than the host’s. Four days earlier is comfortable and two is a minimum, because the last answers are always late and a coach has to look at everything.

Say what answering means. “Yes” should mean they’ll be billed even if they don’t show up, if that’s your club’s rule. It’s much easier to say so now.

Put the volunteer jobs up at the same time, while people are looking at the meet."""),
   ("When your own deadline passes", f"""<ol><li>List who hasn’t answered and contact them once more. Give them until tomorrow.</li><li>List who said yes and picked nothing. They think they’re entered.</li><li>Have a coach go through the events by swimmer.</li><li>Check anyone with no time. Decide whether to enter them without one or estimate it.</li><li>Look for twins, brothers and sisters, and two swimmers with the same name.</li><li>Count events for each swimmer against the limit.</li><li>Build relays if they’re due now.</li></ol>

{inapp("swiro keeps the first two lists for you", "The Commitments page counts who hasn’t answered and who said yes without picking an event, and copies those families’ emails. When a coach approves entries, it points out swimmers over the event limit or slower than the cut. " + link("/features/meet-entries/", "How meet entries work"), shot("meet-answers", "swiro’s Commitments page for January Invitational: 8 swimmers with no answer, 14 going, 1 going with no events"))}"""),
   ("Sending the file", """Make the file, then open the printed report that goes with it and read the whole thing. Look for a 50 free of 4:31, which is a 500 in the wrong event, and for an 8-year-old in the 13-14s.

Email the host the entry file and the report. Put your club’s name, the meet’s name and your phone number in the message. Ask them to confirm they’ve got it and that the number of swimmers matches.

If you don’t hear back in a day, ask again. An entry file in a spam folder is the same as no entry file."""),
   ("The week of the meet", """Compare the psych sheet with your report when it’s posted. This is the last good chance to fix something, and hosts are much kinder on Wednesday than on Saturday.

Send families the warm-up time, the address, where to park and who to text if they’re ill. Print two copies of your entries, one for the coach and one for whoever’s running the team area. Remind the timers."""),
   ("After the meet", """Import the results as soon as they arrive and look at what didn’t match. Check any time that looks too good. A 12-year-old who dropped nine seconds in a 100 probably swam somebody else’s lane.

Record scratches, because you may have to pay for them. Then bill the meet while everyone remembers going. Keep the host’s letter and a note of what went wrong somewhere that next year’s volunteer will find it.""")),
  faq=[("How far ahead should our club’s deadline be?", "Four days before the host’s, if you can. That leaves a day to chase people, a day for a coach and a day for surprises."),
   ("What is a psych sheet?", "A list of everyone entered in each event, in order of seed time. It comes out before the heat sheet, which adds heats and lanes."),
   ("What does NT mean?", "No time. The swimmer hasn’t got a recorded time in that event and will usually be seeded in a slower heat."),
   ("Who pays when a swimmer doesn’t show up?", "The host charges the club for the entry either way. Whether the club charges the family is up to your policy, so write it down.")],
  kind="article", related=["/features/meet-entries/", "/tools/meet-file-viewer/", "/guides/meet-file-types/", "/guides/age-up-date/"], name="Meet entry checklist", cta=False,
  see=("/features/meet-entries/", "See meet entries in swiro"), close=("Spend meet week on the swimmers", "With a form and a spreadsheet, somebody copies every answer by hand, and one wrong row means a swimmer isn’t entered. In swiro the parent’s own answer becomes the entry. A coach checks it, and the files for the host come out of the same list."))

page("/guides/age-up-date/", "What is an age-up date in swimming? | swiro",
  "The age-up date decides which age group a swimmer enters at a swim meet. How it works, why it’s often the first day, and what a birthday changes.",
  "What an age-up date is, and why it matters in swimming",
  "It’s the day a meet uses to decide how old everyone is. Get it wrong and a swimmer is entered in events they can’t swim. swiro works it out for every swimmer at every meet.",
  article(
   ("The simple version", """Swim meets split swimmers by age, usually 8 and under, 9-10, 11-12, 13-14, 15-16 and 17-18, and sometimes a wider group like 15 and over. Somebody has to choose which day counts, because a meet can last four days and birthdays don’t wait.

That day is the age-up date. Your age on it is your age for every event in the meet.

At USA Swimming age group meets it’s the first day of the meet. If a meet runs Friday to Sunday and you turn 13 on the Saturday, you’re 12 until Monday as far as the results are concerned."""),
   ("An example", f"""{table(("Swimmer", "Birthday", "Meet starts", "Age for the meet"), ("Ana", "January 29, 2015", "January 30, 2027", "12, since yesterday"), ("Ben", "January 30, 2016", "January 30, 2027", "11, because the birthday is that day"), ("Cam", "January 31, 2016", "January 30, 2027", "10, for the whole weekend"))}

Ben and Cam were born a day apart and are in different age groups for the same meet."""),
   ("When it isn’t the first day", """It depends on who runs the meet.

<ul><li><strong>Summer leagues</strong> usually pick one date for the whole season. June 1 is common, but some use a date later in June.</li><li><strong>YMCA</strong> teams have used December 1, according to <a href="https://hytek.active.com/User_Guides_HTML/SwTM8/HTML/ageupathletes.htm" rel="noopener">Hy-Tek’s guide to aging up</a>.</li><li><strong>Masters</strong> meets in short course yards go by the last day of the meet.</li><li><strong>High school</strong> rules depend on the state and the league.</li></ul>

The meet letter or the league’s rules will say. If the host’s event file has a different date from the letter, ask the host which is right."""),
   ("What changes when a swimmer ages up", """The events can change, because a meet may offer longer distances to older groups. Check the event list for the new group.

The cuts get faster, so a swimmer can hold an A time on Friday and be short of it in the next age group.

If the club keeps records by age group, the swimmer starts going after the next group’s records."""),
   ("Choosing meets around a birthday", """If a swimmer is close to a cut in their current age group, look for a meet that starts before their birthday. If it goes by the first day, one that begins the day before gives them the whole weekend at the younger age.

Check the championship meet’s own date too. A swimmer who ages up before it will need the cut for the older group."""),
   ("Checking it in your software", f"""Whatever you use, look for the age-up date when you load a meet and compare it with the letter. If it’s wrong, families will be offered the wrong events, and you’ll find out when the host sends your entries back.

{inapp("swiro works out the ages for you", "It reads the age-up date from the host’s file and uses it to decide which events each parent can pick, who can swim on a relay, and the ages in the files you send back. If the letter has a different date, change it on the meet. " + link("/features/meet-entries/", "How meet entries work"))}""")),
  faq=[("What if a swimmer’s birthday is on the age-up date?", "They’re the new age for the whole meet."),
   ("Does a swimmer age up during a meet?", "No. They keep the age they had on the age-up date until the meet ends."),
   ("Which age counts for a team record?", "Clubs decide for themselves, so check how yours does it. swiro uses the swimmer’s age on the first day of the meet."),
   ("Does it apply to relays?", "Yes. Everyone on an 11-12 relay has to be 12 or under on the age-up date, and some meets let a younger swimmer swim up.")],
  kind="article", related=["/guides/meet-entry-checklist/", "/tools/meet-file-viewer/", "/for/parents/", "/features/times/"], name="Age-up dates", cta=False,
  see=("/features/meet-entries/", "See how swiro handles ages"), close=("Stop checking birthdays by hand", "One swimmer with a birthday that weekend is easy. Ninety swimmers and ten meets a season is how somebody ends up in the wrong age group. swiro checks each one against the meet’s own date before a parent can pick an event."))

page("/guides/workout-shorthand/", "How to write a swim workout in shorthand | swiro",
  "Swim workout shorthand explained: sets, send-offs, rest, rounds, zones and equipment, with examples you can paste into our free calculator.",
  "How to write a swim workout so anyone can read it",
  "A good shorthand fits on a whiteboard, and the next coach can run the practice from it. swiro reads this one as you type and does the adding up.",
  article(
   ("The pattern", """Write how many, how far, what stroke, when to leave, then anything else.

<pre tabindex="0">8x50 free @:50 EN2</pre>

That’s eight 50s of freestyle, leaving every 50 seconds, at threshold effort. Each part after the distance is optional. “400 choice” is a complete set."""),
   ("Strokes and activities", f"""{table(("Write", "For"), ("free, back, breast, fly", "The four strokes. Short forms like fr, bk, br work too."), ("IM", "Individual medley"), ("choice", "Swimmer picks"), ("kick, pull, drill", "What they’re doing. Add a stroke if it matters, as in “50 fly kick.”"), ("drill/swim", "Half and half, or as you explain it"))}"""),
   ("Send-offs and rest", """A send-off is the time between one start and the next. Write it after an @ or the word “on.” These all mean a minute thirty.

<pre tabindex="0">4x100 free @1:30
4x100 free on 1:30
4x100 free @90</pre>

Rest is time at the wall, whatever the swim took. Use it when the group has a wide range of speeds.

<pre tabindex="0">6x100 back rest :20
6x100 back r:20</pre>

A send-off keeps everyone together, which matters with five in a lane. Rest treats the slowest and fastest swimmer alike and makes the practice harder to finish on time."""),
   ("Rounds", """Put the repeated part in curly brackets on one line, or indent it under a heading.

<pre tabindex="0">3 x {4x100 free @1:20 EN2, 100 easy}

4 rounds:
  2x25 free @:40 SP3
  50 easy rest 1:00</pre>

The first is 1,500 and the second is 400. Writing rounds out properly stops the argument about whether the easy 100 is inside the round."""),
   ("Changing some of the reps", """Say which ones, on the same line or the next.

<pre tabindex="0">8x50 fly @:50, odds fast evens easy

8x100 free @1:30
1-4 pull
5-8 descend</pre>

Neither adds distance. They describe reps that are already there."""),
   ("Effort and equipment", f"""Add a zone code or a word. REC, EN1, EN2, EN3, SP1, SP2 and SP3 work, and so do easy, aerobic, threshold, VO2, race pace, lactate and sprint. {link("/guides/training-zones/", "What the zones mean")}

For equipment, write “with” or “w/” and the name: fins, paddles, snorkel, buoy, board, band, parachute, drag suit, tempo trainer.

<pre tabindex="0">10x100 pull w/ paddles and buoy @1:20 EN1</pre>"""),
   ("Sets by time", """Give minutes or seconds where the distance would go. The time counts toward the practice and no yards are added.

<pre tabindex="0">5 min vertical kick
4x:30 kick rest :30</pre>"""),
   ("Different sets for different groups", """Put # and the group’s name on the sets only that group swims. Everyone swims the sets with no name on them.

<pre tabindex="0">400 choice
10x100 free @1:15 #Gold
8x100 free @1:30 #Silver</pre>

Gold swims 1,400 and Silver swims 1,200. “Gold: 10x100 free @1:15” means the same thing."""),
   ("Sections", f"""Start a line with Warmup, Pre-set, Main, Kick, Pull, Drill or Cooldown. Totals are added up by section, and a coach picking up the sheet can see where they are.

<pre tabindex="0">Warmup:
400 choice
4x100 IM drill/swim @1:50 EN1
Main:
3 x {{4x100 free @1:20 EN2, 100 easy}}
8x50 fly @:50, odds fast evens easy
Cooldown: 200 easy</pre>

That’s 2,900 yards. Paste it into the calculator and check.

{inapp("What swiro does with it", "Type that into swiro and it’s saved to your library, ready to put on any group’s schedule. On deck it shows in large type with the send-offs beside each set, and it prints for the lane ends. " + link("/features/workouts/", "How workouts work"), shot("workout-sets", "The same kind of practice in swiro’s deck view, with sets and send-offs in large type"))}"""),
   ("Mistakes that cause trouble on deck", """<ul><li>A send-off with no colon. “@130” could be 1:30 or 130 seconds, which is 2:10.</li><li>“400 swim 200 kick 200 pull” on one line. It could be 400 yards or 800. Put each set on its own line.</li><li>“4x4x50.” swiro reads it as four rounds of 4x50, but a swimmer squinting at a whiteboard may not. Write the rounds out.</li><li>A rest and a send-off on the same set. Pick one.</li><li>Abbreviations only you know. “DPS” is fine if the assistant coach knows it’s distance per stroke.</li><li>No cooldown. People will take one anyway, and you’ll run over.</li></ul>""")),
  faq=[("What does @ mean in a swim workout?", "It’s the send-off. “@1:30” means the next swimmer repeat starts every minute and a half."),
   ("What does 3x{4x100} mean?", "Three rounds of four 100s, which is 1,200."),
   ("What’s the difference between interval and rest?", "An interval, or send-off, includes the swim. Rest starts when you touch the wall."),
   ("Can I use this format for free?", f"Yes. Use it on a whiteboard, or type it into our {link('/tools/workout-calculator/', 'workout calculator')}.")],
  kind="article", related=["/tools/workout-calculator/", "/features/workouts/", "/guides/training-zones/", "/tools/pace-calculator/"], name="Workout shorthand", cta=False,
  see=("/features/workouts/", "See the workout builder"), close=("A whiteboard forgets by the next morning", "The practice you wiped off on Tuesday is the one you’ll want again in February. In swiro it stays in your library with its yards and time worked out, an assistant can run it from a phone, and it counts toward the season without anyone typing it in again."))

page("/guides/training-zones/", "Swim training zones: EN1, EN2, EN3, SP1, SP2, SP3 | swiro",
  "What swim training zones REC, EN1 to EN3 and SP1 to SP3 mean, how hard each is, the rest it needs, and a sample set for every one.",
  "Swim training zones in plain words",
  "EN2, SP1 and the rest are a way for coaches to say how hard. Here’s what each is for. Mark your sets with them in swiro and you can see how hard the season has really been.",
  raw(f'''<div class="wrap"><div class="head"><h2>All seven on one page</h2><p>The sets are for a senior swimmer. Cut the distance and give more rest to younger ones.</p></div>{table(
   ("Zone", "What it’s for", "Effort", "Rest", "Swimming in the set", "A sample set"),
   ("REC", "Warm-up, warm-down and drills", "Very light", "As much as you like", "Any", "400 choice easy"),
   ("EN1", "Aerobic base", "Light", "10 to 30 seconds", "15 to 60 minutes", "8x300 free rest :15"),
   ("EN2", "Threshold", "Somewhat hard", "10 to 30 seconds", "15 to 60 minutes", "15x100 free rest :15"),
   ("EN3", "Aerobic power", "Hard", "30 to 60 seconds", "8 to 30 minutes", "6x200 free rest :45"),
   ("SP1", "Lactate tolerance", "Very hard", "1 to 2 times the swim", "3 to 12 minutes", "10x50 free rest :45"),
   ("SP2", "Lactate production", "Extremely hard", "2 to 8 times the swim", "2 to 6 minutes", "6x50 fly rest 2:30"),
   ("SP3", "Top speed", "Flat out", "8 times the swim or more", "1 to 2 minutes", "8x15 free rest 1:15"))}<p class="table-note">Efforts, rest and set lengths are from USA Swimming’s 2007 <a href="https://www.gomotionapp.com/snsasos/UserFiles/Image/QuickUpload/foundations-of-coaching-resources_022211.pdf" rel="noopener">Foundations of Coaching resources</a>. The sample sets are ours.</p></div>''', "white"),
  article(
   ("What the letters stand for", """REC is recovery, EN is endurance and SP is sprint. Higher numbers mean harder.

This is USA Swimming’s older seven-zone system. <a href="https://www.swimmingworldmagazine.com/news/swimming-world-presents-a-coachs-guide-to-energy-systems/" rel="noopener">Swimming World reported in 2021</a> that it had since been cut to five, but plenty of coaches and software, swiro included, still use seven. Names vary between coaches too, so ask what yours means by threshold.

Two swimmers doing the same set on the same send-off can be in different zones."""),
   ("The endurance zones", """EN1 builds and keeps the aerobic base, with long repeats and short rest.

EN2 is threshold. It sits around the fastest pace a swimmer can keep up for about half an hour.

EN3 is a little faster than that, with shorter repeats and more rest."""),
   ("The sprint zones", """SP1 repeats are 50s to 200s with at least as much rest as swimming. USA Swimming’s example is twelve 100s on 2:30 at close to the speed of the back half of a best 200.

SP2 is 50s and 100s at close to full speed, with much longer rest. Their example is six 50s on 5:00.

SP3 is 10 to 25 yards at top speed. The rest is long so that each one can be as fast as the first."""),
   ("How much of each", """That depends on the group and the time of year. As one example, the same USA Swimming document has a 28-week plan for a senior group. REC and EN1 together stay at 67 percent or more of the yardage, threshold work climbs from about 15 to 25 percent, and the sprint zones are about 7 or 8 percent for most of the season. It says the plan is an example for one team and isn’t a recommendation for everybody."""),
   ("Finding a swimmer’s threshold pace", f"""The usual test is a T30, which is how far a swimmer can go in 30 minutes at an even, hard pace. Some coaches time a 3,000 instead. The average per 100 is an estimate of threshold pace.

A swimmer who covers 2,250 yards has averaged 1:20. With 15 seconds of rest, 100s at that pace go on 1:35. Expect to adjust it, since short repeats can be held a bit faster than the pace from a long swim.

The {link("/tools/pace-calculator/", "pace calculator")} turns a time into a send-off."""),
   ("Keeping track", f"""Mark each set with a zone as you write it, and you can look back at what the group really did. You can do that in a notebook if you add it up every week.

{inapp("swiro adds it up", "Every set you mark with a zone counts toward it. The reports show yards for each group by week, and how one swimmer’s work split between easy, aerobic, threshold and speed, counting only the practices they came to. " + link("/features/training-reports/", "How training reports work"), shot("training-analytics", "Training analytics in swiro over eight weeks, with attendance, yards planned and weekly bars for each group"))}""")),
  faq=[("What is EN2 in swimming?", "Threshold work, at around the fastest pace a swimmer can keep up for half an hour, done as repeats with short rest."),
   ("What does SP1 mean?", "Lactate tolerance work. It’s very hard 50s to 200s with at least as much rest as swimming."),
   ("Are these the same as heart rate zones?", "They’re related. USA Swimming’s chart gives heart rates for the endurance zones, such as 70 to 85 percent of maximum for EN2. In the sprint zones it goes by speed."),
   ("Should 10 and unders train in zones?", "That’s up to the coach. Many 10 and under practices only need easy, medium and fast.")],
  kind="article", related=["/tools/pace-calculator/", "/guides/workout-shorthand/", "/features/training-reports/", "/features/season-plans/"], name="Training zones", cta=False,
  see=("/features/training-reports/", "See training reports in swiro"), close=("Find out before the taper", "Few coaches have time to add up a season of zones by hand, so most go on memory. swiro already has the practices you wrote and the roll you took. It shows how much of each zone a group and each swimmer really did, while there’s still time to change the plan."))

page("/guides/lane-planning/", "How to plan swim practice lanes and groups | swiro",
  "How many swimmers fit in a lane, how to share a pool between practice groups, and what to do when you lose lanes, with a worked example.",
  "How to share six lanes between four groups",
  "Here’s how to work out who fits where. swiro puts the answer on a chart you can move around, and points out the clashes.",
  raw(f'''<div class="wrap"><div class="head"><h2>How many swimmers in a lane</h2><p>For a 25-yard pool with swimmers circling. These are our starting points and there’s no official number, so go by your coaches. Your pool or insurer may set a limit.</p></div>{table(
   ("Group", "In a lane", "Why"),
   ("Learning, 8 and under", "3 to 4", "They stop, hang on the rope and need to hear you"),
   ("9 to 12", "5 to 6", "They can circle and leave five seconds apart"),
   ("13 and up", "6", "Bigger bodies, flip turns at speed"),
   ("Top group, long sets", "4 to 5", "They’ll lap each other on anything over 200"),
   ("Sprint or starts", "2 to 4", "Most of the time is rest, and the blocks are the limit"))}</div>''', "white"),
  article(
   ("Work it out from the send-off", """Swimmers leaving five seconds apart need room for the last one to go before the first comes back. With six in a lane, the last leaves 25 seconds after the first. On a 50 that takes 35 seconds, the leader is at the wall 10 seconds after the sixth has pushed off. It works, and there’s no slack.

Ten seconds apart gives more room and fits three or four on the same set."""),
   ("A worked example", f"""Say you have six lanes from 3:30 to 7:00. Bronze has 22 swimmers, Silver 20, Gold 16 and Senior 14.

{table(("Time", "Lanes 1 and 2", "Lanes 3 and 4", "Lanes 5 and 6"), ("3:30 to 4:30", "Bronze", "Bronze", "Gold"), ("4:30 to 5:30", "Silver", "Silver", "Gold"), ("5:30 to 7:00", "Senior", "Senior", "Senior"))}

Bronze gets four lanes for an hour, which is under six to a lane. Silver gets the same, at five to a lane. Senior has the whole pool for an hour and a half with fewer than three in each, which is lovely for them.

Gold pays for it, with eight to a lane for two hours. The fix is to start Gold an hour later. From 4:30 they have two lanes, which is enough for kick and drill. At 5:30 they take three and Senior keeps three, so both groups have about five to a lane for the main set."""),
   ("Who goes in which lane", """An outside lane puts beginners next to a wall, with a coach standing over them. Use the shallow end for them if your pool has one.

Keep a lane rope between groups doing different sets, so a group on 200s isn’t sharing a lane with one on 25s."""),
   ("When you lose lanes", """It will happen. Decide in advance who gives way, and write it down so it isn’t an argument at 3:25.

<ul><li>Turn one group’s first half hour into dryland.</li><li>Have half the group swim while the other half kicks or works on starts, and swap.</li><li>Combine two groups for warm-up, which needs less space than a main set.</li></ul>

Tell parents the same day if times change, and say when it goes back to normal."""),
   ("What a lane really costs", """Divide the rent by lane hours, then by swimmers. If a lane is $18 an hour and holds five, that’s $3.60 per swimmer for each hour. A group swimming eight hours a week uses about $125 of pool a month for each swimmer before you’ve paid a coach.

Do that sum for each group and compare it with the dues. You may find that one group’s dues are covering part of another’s pool time. That can be a fair choice, and the board should know about it."""),
   ("Drawing it", f"""Put time and lanes together on one page, whether that’s graph paper or a spreadsheet. A list of groups and times won’t show you that two of them want lane 4 at 5:15.

{inapp("swiro draws it from your schedule", "Each group is a block on the chart, and you drag it to change its lanes or its time. swiro won’t save two bookings on the same lane, marks any block with more swimmers than you wanted in a lane, and shows practices that have no lanes yet. " + link("/features/lanes/", "How lane booking works"), shot("lanes-week", "A week of lane bookings in swiro, with a block for each group and dashed outlines for practices that still need lanes"))}""")),
  faq=[("How many swimmers can share a lane?", "We’d start with five or six experienced swimmers in a 25-yard lane, or three or four beginners, and adjust from there."),
   ("How far apart should swimmers leave?", "Five seconds is common. Use ten when there’s room or when they’re learning."),
   ("How do we fit a new group in?", "Look for the half hour where one group is warming down and another is warming up. They can often share."),
   ("Is it better to rent more lanes or more time?", "Price both. Ask the pool which hours it has trouble filling, since those may cost less.")],
  kind="article", related=["/features/lanes/", "/guides/setting-dues/", "/features/season-plans/", "/guides/workout-shorthand/"], name="Planning lanes", cta=False,
  see=("/features/lanes/", "See lane booking in swiro"), close=("Find the clash on Sunday night", "A lane plan on paper is out of date as soon as the pool takes two lanes back. In swiro you drag the group somewhere else, see straight away whether it fits, and the coaches are looking at the same chart. That beats sorting it out with thirty kids standing behind the blocks."))

page("/guides/setting-dues/", "How to set swim team dues and sibling discounts | swiro",
  "How to work out swim club dues from your budget, split them between groups, choose sibling discounts, and explain an increase to parents.",
  "How to set dues your club can live on",
  "Start from what the club spends, allow for what won’t be collected, and share it between groups. Then let swiro work out each family’s bill, sibling discounts included.",
  article(
   ("Write the budget first", """List a year of spending. Coaches, with payroll costs. Pool rent. Insurance and membership. Software and card fees. Equipment. Meet costs the club pays itself. Something for reserves.

Then list what comes in besides dues, like registration, hosting a meet, sponsors and fundraising. Use last year’s real numbers and be pessimistic about fundraising. What’s left is what dues have to raise."""),
   ("Work out an average", f"""Here’s a club with 90 swimmers that spends $141,000 and brings in $12,000 from elsewhere. Dues need to raise $129,000. Over ten months that’s $12,900 a month, or $143 a swimmer.

It isn’t enough. A quarter of the swimmers are second children with 15 percent off, which loses nearly 4 percent. Card fees take about 2.4 percent. Another 3 percent never gets paid. Put those back and the average has to be about $158.

Our {link("/tools/dues-calculator/", "dues calculator")} does this with your numbers."""),
   ("Share it between groups", f"""One way to start is with water. Multiply each group’s hours a week by the lanes it uses.

{table(("Group", "Swimmers", "Hours a week", "Lanes", "Lane hours", "Share"), ("Bronze", "30", "3", "5", "15", "17%"), ("Silver", "28", "5", "5", "25", "28%"), ("Gold", "18", "8", "3", "24", "27%"), ("Senior", "14", "12", "2", "24", "27%"))}

On that basis a Senior swimmer would pay over $275 a month and a Bronze one about $80. You may want to bring the two ends closer, since Bronze is where new families start and Senior families often pay for more travel. If the board does that, write down why."""),
   ("Sibling discounts", f"""Decide three things. How much off, for which swimmers, and off what.

There’s no standard. Programs that publish theirs give anything from 10 to 30 percent, often rising with each child, or a flat amount such as $5 a month.

Taking it off the cheaper swimmer’s dues means the highest fee in the family is paid in full. Many costs, such as meet entries, are charged for each swimmer, so check before you discount those.

Before you vote, add up what it costs the club. In a club where a quarter of swimmers are siblings, each 10 percent of discount costs about 2.5 percent of dues.

{inapp("Setting this up in swiro", "Enter dues for each group and a discount for the second and third swimmer. The same page shows what a sample family would pay, so the board can see it before voting. When you bill, swiro works out every family’s total and lets you check it first. " + link("/features/billing/", "How billing works"), shot("fee-list", "Fee schedules in swiro with dues for five groups, 10% off a second swimmer and 20% off a third"))}"""),
   ("The rules people forget", """<ul><li><b>Joining mid-month.</b> Charge by the day, charge half after the 15th, or start next month. Any of these is fine if it’s written down.</li><li><b>Leaving.</b> Ask for notice, such as 30 days by email, and say whether the month is refunded.</li><li><b>Injury.</b> Decide whether you’ll hold a place at reduced dues, and whether you need a doctor’s note.</li><li><b>Breaks.</b> If you swim eleven months and bill ten, say so, because August looks free and isn’t.</li><li><b>Late payment.</b> Set a grace period, and choose between a flat fee and a percentage.</li><li><b>Hardship.</b> Decide who a family can speak to in confidence and how many places you can support.</li></ul>"""),
   ("Explaining an increase", """Tell people early, give the reason as a number, and say what stays the same. “Pool rent went up $9,000 this year. Dues go up $8 a month in September. Practice hours aren’t changing.”

A small rise each year is easier to budget for than a large one after four years of nothing. Put a review on the calendar each spring, before registration opens.""")),
  faq=[("How much do swim clubs usually charge?", "It varies too much to give a useful number, because pool rent and hours vary so much. Compare your cost for each hour of practice with clubs nearby."),
   ("Should we bill monthly or by the season?", "Monthly spreads the cost for families and brings in money steadily. By the season means fewer invoices to send and chase."),
   ("Should fundraising lower dues?", "Use it for extras like equipment or financial aid. If the budget depends on it, a bad year becomes an emergency."),
   ("Can we charge families who pay by card more?", "The rules differ by state and card company. Building the cost into dues avoids the question.")],
  kind="article", related=["/tools/dues-calculator/", "/features/billing/", "/for/treasurers/", "/guides/volunteer-hours/"], name="Setting dues", cta=False,
  see=("/features/billing/", "See billing in swiro"), close=("Setting the fee is the easy half", "After the vote, somebody has to bill every family the right amount every month, remember who joined on the 12th, and ask the late ones for money. In swiro that’s one page to check and one button. A treasurer who gives up two evenings a month to invoices can have them back."))

page("/guides/volunteer-hours/", "Swim team volunteer hours: a policy that works | swiro",
  "How many volunteer hours to ask of swim families, what to charge for missed ones, which meet jobs to count, and a sample policy you can copy.",
  "Volunteer hours that families will accept",
  "A swim meet needs dozens of people who aren’t paid. Here’s how to ask for the right amount. swiro fills the shifts and counts the hours, so the policy doesn’t end up on one person’s clipboard.",
  article(
   ("Count what you need", """Start with the jobs. For one session of a meet you host in an eight-lane pool, with two timers in each lane, you need 16 timers plus a few spares. Add a head timer, two at the computer, a clerk of course, two or three marshals, someone on hospitality and someone to run sheets around. That’s about 26 people for four hours, or 104 hours a session.

A two-day meet with two sessions a day comes to 416 hours. If you host two of those a year and have 80 families, each needs to give a little over ten hours. Meets you travel to ask for timers too, so add those."""),
   ("Set a number", """Go slightly above what you need, since some families won’t do it all. In the example above, 12 leaves some room.

Published club policies vary a lot. The ones we found in December 2026 ask for anywhere from 5 to 50 hours a season, and some ask more of families in the higher groups.

Decide whether it’s the same for each family or goes up with the number of swimmers. New families could owe half in their first season while they learn how things work."""),
   ("Decide what counts", f"""Here’s one way to do it.

{table(("Job", "Count it as"), ("Timing, marshaling, clerk", "The length of the shift"), ("Officials", "All their hours, including training"), ("Board members", "Usually the full requirement"), ("Setting up and packing away", "The real time, with an hour as a minimum"), ("Bringing food", "Pick a fixed credit, such as one hour, or don’t count it"), ("Meets you travel to", "The same as at home"))}"""),
   ("Charging for missed hours", """A buyout gives families who can’t volunteer another way to help, and it gives everyone else a reason to sign up. The policies we found mostly charge $20 to $50 for each hour not worked, and the lowest was $12. If it’s too low, families may choose to pay and you’ll be short of timers.

Bill it once, at the end of the season, from a list everyone can see during the year. Nobody should learn in April that they owe $300."""),
   ("Be kind about it", """Some parents work weekends, look after someone, or are on their own with a baby. Have a quiet way to ask for an exception, and one person who decides.

Offer jobs that aren’t at a meet, such as entering data, running the swap table, or collecting medals from the engraver."""),
   ("Getting people to sign up", """<ul><li>Post jobs when entries open, while people are thinking about the meet.</li><li>Say what the job is. “Lane timer: press a button when they touch. We’ll show you.” It helps people who’ve never done it.</li><li>Split long days into shifts of two to three hours.</li><li>Ask a person by name.</li><li>Remind them the day before.</li><li>Thank them, in public, by name.</li></ul>"""),
   ("A policy you can copy", """<blockquote><p>Each family gives 12 hours of volunteer time between September 1 and July 31. Families in their first season give 6. Hours can be worked by any adult in the family or a friend.</p><p>Shifts are posted with each meet. Hours are credited after the shift, and you can see your total at any time. If you can’t make a shift, please cancel at least 48 hours before so someone else can take it.</p><p>Hours not worked by July 31 are billed at $25 each. If this is difficult for your family, speak to the volunteer coordinator in confidence.</p></blockquote>"""),
   ("Keeping count", f"""A sign-up sheet and a spreadsheet will do for a small club. The trouble starts when the two disagree.

{inapp("swiro counts them from the shifts", "Families sign up on their phones and get a reminder the day before. Mark a shift as worked and the hours go to that family, who can see their own total. At the end of the season you can bill the hours that are missing. " + link("/features/volunteers/", "How volunteer hours work"), shot("volunteer-hours", "Family hours in swiro: hours worked, hours signed up for and hours still to do for each family"))}""")),
  faq=[("How many volunteer hours should a swim team require?", "Work it out from the meets you host. Policies we found range from 5 to 50 hours a family for a season."),
   ("Is a volunteer buyout legal?", "Ask your club’s lawyer or accountant, especially if you’re a nonprofit. We can’t tell you that."),
   ("What does a timer do at a swim meet?", "Starts a stopwatch at the signal, and stops it and presses a button when the swimmer touches. Someone shows you before the meet starts."),
   ("Can teenagers volunteer?", "Often, for jobs like running sheets or helping younger swimmers. Check the host’s and your LSC’s rules on age.")],
  kind="article", related=["/features/volunteers/", "/guides/setting-dues/", "/guides/meet-entry-checklist/", "/for/parents/"], name="Volunteer hours policy", cta=False,
  see=("/features/volunteers/", "See volunteer sign-up in swiro"), close=("A policy only works if someone keeps count", "Most arguments about volunteer hours start with a sheet that two people remember differently. In swiro the hours come from the shift itself and every family can see their own total all season, so the bill at the end isn’t a surprise."))

page("/guides/switching-software/", "How to switch swim team software: a 4-week plan | swiro",
  "A four-week plan for changing swim club software without losing times, double billing families or upsetting parents, whichever product you choose.",
  "How to change swim club software without a bad month",
  "Most of the work is checking, and two people can do it. Here’s a plan for four weeks, and what swiro does to make the checking shorter.",
  article(
   ("Pick the right month", """Between seasons is best. Dues start fresh, there are no open meets, and families expect to fill something in anyway. For a year-round club that’s usually late August.

Avoid the month before a championship and the first two weeks of September, when nobody has an hour spare. If you have to move in the middle of a season, do it at the start of a billing month."""),
   ("Before you start", """<ul><li>Read your current contract. Find the notice period, and whether you lose access on the day you cancel or at the end of the month.</li><li>Check who owns the account. If it’s someone who left in 2022, fix that first.</li><li>If your web address goes through the old company, find out how to move it.</li><li>Pick two people to run the move, one who knows the money and one who knows meets.</li><li>Tell coaches now. Tell parents later, once it works.</li></ul>"""),
   ("Week one: get everything out", """Export more than you think you need. Members with parents, emails, phones and birthdays. Groups. Best times, and results files if you can get them. Open invoices. Payments for the last two years. Volunteer hours. Signed forms, which often have to be downloaded one at a time.

Save the originals in a folder that two people can reach and don’t edit them. Write down three numbers from the old system on the same day. How many active swimmers, how many families, and the total owed."""),
   ("Week two: bring it in and compare", f"""Import the members first and check the count. Then times, and look up five swimmers you know well. Then open invoices, and compare the total owed to the dollar.

If the numbers don’t agree, find out why before you go on. It’s nearly always swimmers who left and were never archived, or a family that’s in there twice.

Set up groups, fees and discounts. Run a pretend billing month and compare ten families with what they really paid. Include the complicated ones.

{inapp("If you’re moving to swiro", "You match your spreadsheet’s columns to ours, and swiro shows what it’s about to add before it saves anything. When two rows might be the same family, it asks. Nobody gets an email or a bill from the import, so you can check it as long as you need to. " + link("/switching/", "How moving to swiro works"))}"""),
   ("Week three: coaches and a few parents", """Have coaches take roll in the new system for a week. It’s easy, it happens every day, and it shows you who’s missing.

Invite five families. Choose one with three swimmers, one with separated parents, one who never reads email and one who’ll complain. Watch them sign in if you can. Whatever confuses them will confuse everybody, and you can put the answer in the email to the rest."""),
   ("Week four: everyone", """Send one email. Say what’s changing, the one thing they need to do, by when, and who to ask. Leave out the reasons you changed. They can hear those at the parent meeting.

Chase the stragglers by group, and get coaches to mention it at pickup. Expect about a third of families to need a second message.

Do your first real billing run in the new system, and turn off automatic billing in the old one the same day. Two systems charging the same card is the worst thing that can go wrong, so have a second person check that it’s off."""),
   ("What doesn’t move", """Saved cards don’t, so parents add them again. Messages and emails usually stay behind. Logins are new. Calendar links in people’s phones point at the old system and have to be replaced, and if you forget to say so, families will follow a schedule that stopped updating.

Keep the old account for a month after the last bill, if you can afford to. Someone will ask for something."""),
   ("An email you can adapt", """<blockquote><p>We’re moving to a new system for practices, meets and bills on September 1. You’ll get an invitation from it today.</p><p>Please sign in by August 25, check your details and save a card if you pay that way. It takes about five minutes.</p><p>After September 1, use the new calendar link. The old one will stop updating. August’s bill will still come from the old system.</p><p>If you get stuck, reply to this email and one of us will help.</p></blockquote>""")),
  faq=[("How long does it take to switch swim team software?", "Three to four weeks from export to the first bill, at a few hours a week for two people."),
   ("Will we lose swimmers’ times?", "You shouldn’t. Export best times and, if possible, the results files, and check five swimmers after the import."),
   ("Should we run both systems at once?", "For two to four weeks, yes, but bill from only one of them."),
   ("What do we tell parents who object?", "Show them the one thing that gets easier for them. For most it’s paying a bill or answering for a meet from their phone.")],
  kind="article", related=["/switching/", "/compare/", "/for/boards/", "/guides/setting-dues/"], name="Switching software", cta=False,
  see=("/switching/", "See how moving to swiro works"), close=("Don’t stay just because moving looks hard", "Clubs put up with software they dislike because they’re afraid of losing times or double billing someone. swiro shows you every swimmer and every dollar before it saves the import, and asks when it isn’t sure. You can look at your whole club in it before one parent hears about it."))

page("/guides/", "Guides for swim clubs: meets, dues, training | swiro",
  "Plain guides to running a swim club: meet files and entries, age-up dates, writing workouts, training zones, lanes, dues and volunteer hours.",
  "Guides for the people who run swim clubs",
  "For the coach, treasurer or parent who has just been handed the job. Each one explains how to do it, then shows how swiro does it.",
  raw(f'<div class="wrap"><ul class="next big">' + "".join(f'<li><a href="{p}"><b>{PAGES[p]["name"]}</b><span>{PAGES[p]["lede"]}</span></a></li>' for p in GUIDES) + '</ul></div>', "white"),
  faq=[("Can we copy these for our club?", "Copy the checklists, tables and sample policies and change them to suit you. If you put a guide on your website, please link back to it."),
   ("Is there one you’d like us to write?", f'Write to <a href="mailto:{MAIL}">{MAIL}</a> and tell us what you had to work out the hard way.')],
  faq_title="Using the guides", related=["/tools/", "/features/", "/compare/"], name="Guides", cta=False)
