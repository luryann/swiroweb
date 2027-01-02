"""One page for each part of swiro. Every claim here was checked against the app."""
from kit import *
from content.menu import CLUB, COACH, MEETS, MONEY

page("/features/workouts/", "Swim workout builder that reads coach shorthand | swiro",
  "Type a swim practice in your own shorthand and get yardage, time and effort zones as you write. Try the workout builder here, with your own sets.",
  "Write practice the way you already write it",
  "swiro reads rounds, send-offs, equipment, and lines like “odds fast evens easy.” If it can’t read something, it tells you which line.",
  sec("What you can type", f"""Most coaches have a shorthand that fits on a whiteboard, and swiro was built around it. Strokes can be long or short, so “breast,” “br” and “brst” all work. Send-offs can be written @1:30, on 1:30 or @90. Rest can be r:15, rest :20 or :20 rest.

Rounds go in curly brackets or under a line like “4 rounds:”. A set can name its own reps, so “1-4 kick” on the next line changes the first four without adding yardage. “5 min vertical kick” adds five minutes and no yards. Mark a set #Gold or #Silver and each group gets its own total. Words swiro doesn’t know stay with the set as a note, which is where “breathe every 5” belongs.

When a line can’t be read, or runs several sets together, swiro shows the line number and leaves the rest of the practice alone. “400 swim 200 kick 200 pull” could be 400 yards or 800, so it asks you to split it up. {link("/guides/workout-shorthand/", "The full list of what you can type")}""", tone="white"),
  sec("Keep a library and reuse it", """In the recording, six lines typed by a coach come out as 2,900 yards and about 45 minutes, and saving them puts the practice at the top of the library.

Save a practice as a template, tag it, and search for it by name, tag or something in the sets. Each row shows the distance, how long it takes and how the effort is spread, so you can find a 2,500-yard threshold day that fits in an hour without opening six of them.

When you schedule a template, that practice gets its own copy. Changing Tuesday’s version for a group that’s short a lane doesn’t touch the original or the version you gave Senior.""", clip("write"), tone="sky"),
  sec("See the whole week by group", """The schedule has a row for each group and a column for each day. Yardage adds up down the side, and a practice that has a time but no sets yet is outlined, with a warning at the top for anything in the next seven days.

Pool, time and group are on every card. If you move a practice, families see the new time and their calendars update.""", shot("training-week", "Weekly training schedule with rows for Bronze, Gold, Ripple and Senior and one practice marked as having no sets yet")),
  sec("Read it from across the deck", """Deck view puts the practice on a phone or tablet in large type with the send-off beside each set. Tap a set when it’s done and it dims, so you don’t lose your place when someone’s goggles break.

If you’d rather have paper at the lane ends, print the page. Swimmers and parents can see the practice too once it’s on the schedule.""", clip("ondeck"), flip=True),
  sec("Details worth knowing", more=facts(
   ("Courses", "Write for short course yards, short course meters or long course. Time estimates use the send-offs you give."),
   ("Seven effort zones", "REC, EN1 to EN3 and SP1 to SP3. You can type the code or a word like threshold, lactate or sprint."),
   ("Equipment", "Fins, paddles, snorkel, buoy, board, band, parachute, drag suit and tempo trainer are picked out of the line."),
   ("Test sets", "Run a saved workout as a test, put in each swimmer’s times, and compare them with the last time you ran it."),
   ("Private notes", "Practices on your club’s website show only the group, time and pool. Sets and notes stay inside the club."),
   ("Copying", "Duplicate a workout to make a harder or shorter version of it."))),
  faq=[("Do I have to learn a special format?", "No. Type a practice the way you’d write it on a whiteboard, then look at what swiro made of it. Most people fix one or two lines the first time."),
   ("What if swiro reads a set wrong?", "You see the result beside your typing, so you’d notice right away. You can also edit a set directly."),
   ("Can I paste in old workouts?", "Yes. Paste the text and check the total. Practices from a document usually come across with a few lines to tidy."),
   ("Can assistants use the library?", "Yes. Every coach on the staff shares it."),
   ("Is there a limit on how many workouts I save?", "No. Archive the ones you’ve stopped using so they don’t crowd the list.")],
  after=workout(SPRINT), related=["/tools/workout-calculator/", "/features/season-plans/", "/features/training-reports/", "/guides/training-zones/"],
  name="Workouts", close=("Type it once", "A practice you write in swiro goes on the schedule, out to the deck and into your yardage reports."))

page("/features/training-reports/", "Swim training reports: yardage and attendance | swiro",
  "Weekly yardage by group, attendance rates and effort zones for each swimmer, worked out from the practices you wrote and the roll you took.",
  "Yardage and attendance reports from work you’ve already done",
  "You write the practice and take roll. swiro puts the two together and tells you what each group and each swimmer actually did.",
  sec("Look at 4, 8, 12 or 26 weeks", """The report starts with attendance, yards planned and how many practices ran, then breaks the same numbers down by group. It also counts practices that never had sets written, because those make a group’s total look lower than it was.

Below that there’s a bar for every week in every group. A light week around a meet or a holiday shows up straight away, and so does a group that has crept up 3,000 yards without anyone deciding it should.""", shot("training-analytics", "Training analytics over eight weeks with 91% attendance, 349,000 yards planned and a table of five groups"), tone="white"),
  sec("What one swimmer really swam", """Planned yardage is the same for everyone in the group. What a swimmer did depends on which practices they came to, so swiro counts only the ones where they were marked present.

Open a swimmer and you can see their attendance, their yards by week and how the work split between easy, aerobic, threshold and speed. It’s useful at a parent meeting, and more useful before one, when you’re working out why a 200 flyer faded.

These are estimates. swiro knows the practice you wrote and who was there. It can’t know that someone got out for ten minutes, so the page calls the number an estimate.""", tone="sky"),
  sec("How the numbers are worked out", more=facts(
   ("Attendance rate", "Times present divided by times present or absent. Excused absences are left out, so a school concert doesn’t count against anyone."),
   ("Weeks", "Monday to Sunday."),
   ("Yards and meters", "Long course and short course meters are converted to yards so a summer can be compared with a winter."),
   ("Cancelled practices", "They stay on the calendar for families but aren’t counted in attendance or yardage."),
   ("Effort", "Any set you give a zone is counted in it. Sets without one are shown as having no zone instead of being guessed."),
   ("Who can see it", "Coaches and admins. Swimmers and parents see their own attendance."))),
  sec("Use it with the season plan", f"""If you’ve set a weekly target for a phase, the {link("/features/season-plans/", "season plan")} draws it over the same bars. That answers the question coaches usually ask in February, which is whether the base phase was really as big as they remember.

{link("/features/check-ins/", "Daily check-ins")} add the other half. Sleep and soreness next to a jump in yardage tells you more than either one alone."""),
  faq=[("Do I have to enter anything extra?", "No. If the practices have sets and you take roll, the reports fill in."),
   ("What if we only write workouts for some groups?", "Attendance still works for every group. Yardage covers the practices that have sets."),
   ("Can I change an old roll call?", "Yes. Open the practice, fix the mark and the numbers update."),
   ("Can I compare this season with last season?", "You can look back up to 26 weeks on this page. Progress reports compare times between two seasons.")],
  related=["/features/roll-call/", "/features/season-plans/", "/features/check-ins/", "/for/coaches/"], name="Training reports",
  close=("Stop adding up yardage by hand", "The reports come from the practices you write and the roll you take, so there’s nothing extra to fill in."))

page("/features/season-plans/", "Swim season planning by phase and weekly yards | swiro",
  "Split a swim season into base, build and taper phases, set weekly yardage for each group, and see planned yards against the target every week.",
  "Plan the season in phases, then see how close you got",
  "Give each group its phases and a weekly yardage target. As you write practices, swiro fills in the bars underneath.",
  sec("One chart for the whole season", """Pick a group and a season. The top of the page tells you which phase you’re in, what’s planned this week against the target, and when the next phase starts.

In the picture, Gold is in week two of a build phase with a 36,000-yard target and 9,000 yards written. That’s a coach who has three practices left to write. Dark bars are weeks that have happened and lighter ones are still to come.""", shot("season-plan", "Season plan for the Gold group with weekly yardage bars, target lines and phases named Base, Build and Taper"), tone="white"),
  sec("Work back from the meet that matters", f"""Most plans start at the end. Put your championship meet on the calendar, count back two or three weeks for the taper, and add phases before it until you reach September. Each group gets its own, so 9-10s can stay on a gentle build while Senior goes through a proper cycle.

The phases are yours to name. Some coaches use base, build, peak and taper. Others just want “before winter break” and “after winter break,” and that works too.

Practices for the whole team count toward every group’s week, so a Saturday that everyone swims isn’t missing from anyone’s total.""", tone="sky"),
  sec("Around the edges of a season", more=facts(
   ("Season dates", "Set the start and end once. Registration, service hours and fees can all use the same season."),
   ("Progress to the end", "The seasons page shows which week you’re in and how many days are left."),
   ("Goals", "Write what the season is for, such as twelve Far Western qualifiers, where the staff can see it."),
   ("Changing your mind", "Edit a phase’s dates or target at any time. The practices you’ve written don’t move."),
   ("Next season", "Add it early so families can register while this one is still running."),
   ("Past seasons", "They stay in the list, so you can look at last year’s plan when you write this year’s."))),
  sec("It doesn’t write the workouts", f"""swiro won’t generate sets for you. It tells you how much is planned and how that compares with what you said you wanted. Deciding what goes in Tuesday’s practice is the coaching, and we’ve left that alone.

What it does speed up is the writing. {link("/features/workouts/", "Workouts")} can be pulled from your library, adjusted and dropped onto the schedule, and the weekly total changes as you do it."""),
  faq=[("Can every group have a different plan?", "Yes. Each group has its own phases and targets."),
   ("Do I have to use yardage targets?", "No. You can set phases without them and still see the weekly bars."),
   ("Does it handle long course?", "Yes. Meters are converted so that bars from different courses can sit side by side."),
   ("Can parents see the plan?", "No. Families see the practice schedule. The plan is for coaches and admins.")],
  related=["/features/workouts/", "/features/training-reports/", "/guides/training-zones/", "/guides/lane-planning/"], name="Season plans",
  close=("Plan back from your big meet", "Set the phases and a weekly target, and swiro shows what you’ve really written against them."))

page("/features/lanes/", "Swim lane scheduling for clubs sharing a pool | swiro",
  "Book lanes by dragging groups on a timetable, see clashes and crowded lanes before practice, and fill a whole week from each group’s usual times.",
  "Work out who swims in which lane without a whiteboard",
  "The day is a timetable with lanes across it. Drag a group to move it, drag an edge to give it more time, and press Undo if you didn’t mean to.",
  raw(f'<div class="wrap">{clip("lanes")}</div>', "sky"),
  sec("See the clash before they’re behind the blocks", """Every group is a block on the chart, as wide as the lanes it has and as tall as its practice. When two groups want the same water, you can see it. swiro won’t let you save a booking on top of another one.

Each block also knows how many swimmers are in the group. Set how many you’re happy to put in a lane and any block over that is marked, so 31 kids in three lanes gets noticed on Sunday night while you can still do something about it.

Practices that don’t have lanes yet show up as dashed outlines where they’d fit. Click one to accept it, or book them all at once.""", tone="white"),
  sec("The week at a glance", """Switch to the week and each day is a column. This is the view to have open when the pool tells you a water polo tournament needs lanes 1 to 4 on Thursday.

A group that swims the same lanes every week only needs booking once. If you change one day, swiro asks whether you mean just that day or that day and every one after it. Weeks that have already happened stay as they were.""", shot("lanes-week", "Week view of lane bookings at Ridgeview Community Pool with groups in different colours from Monday to Sunday")),
  sec("Fill a schedule from usual times", f"""Tell swiro that Bronze swims Monday, Wednesday and Friday from four to five. Do that for each group, press Fill schedule, and it adds the practices for the dates you choose and books lanes for the ones that need them. You see the list before it does anything, and the recording shows three weeks it filled.

It only ever adds. A practice you’ve already moved or cancelled won’t come back in its old slot.

If you’re starting from nothing, our {link("/guides/lane-planning/", "guide to planning lanes")} goes through how many swimmers fit and how to split a pool between groups.""", clip("fill"), tone="sky"),
  sec("Pools have their own rules", more=facts(
   ("Lane numbers", "If your rented lanes are 3 to 8, number them that way and the chart matches the pool."),
   ("Opening hours", "Put in the pool’s hours and swiro warns you about a practice outside them."),
   ("Rental cost", "Add what a lane costs for an hour to see what a day of booking comes to."),
   ("More than one pool", "Each has its own lanes, hours and course."),
   ("Other bookings", "Block lanes for lessons, a rental or a repair so nobody plans over them."),
   ("Deck sheet", "Print the day’s lanes and tape it to the wall for anyone without a phone."))),
  faq=[("Can I copy one day to another?", "Yes. Copy a day’s group bookings to another date and adjust from there."),
   ("Who can change lanes?", "Coaches and admins. Parents and swimmers see their practice time and pool."),
   ("Does this talk to the pool’s own booking system?", "No. You enter the lanes the pool has given you."),
   ("Does moving a block move the practice?", "Yes, when you change its time. Families see the new time, and their linked calendars update.")],
  related=["/guides/lane-planning/", "/features/coaching-staff/", "/features/workouts/", "/features/calendar/"], name="Lane booking",
  close=("See the whole pool at once", "Every group, lane and hour is on one chart, and you move a group by dragging it."))

page("/features/roll-call/", "Swim practice attendance app that works offline | swiro",
  "Take swim practice attendance on a phone with one tap per swimmer. Marks are kept when the pool has no signal and sent when it comes back.",
  "Take roll while they’re walking in",
  "Open today’s practice, tap a name, and it’s saved. There’s no form to submit at the end.",
  sec("One tap for each swimmer", """Roll call opens on today and shows the practices you might be standing at. Pick one and the group is listed, with the swimmers still to mark counted at the top.

Tap once for present. Absent and excused are there too, and if everyone left on the list is missing, one button marks the rest. You can change any of them afterwards.""", clip("deck"), tone="white"),
  sec("Pool wifi is bad and it doesn’t matter", """Marks are written to the phone first and sent after. If the signal drops while you’re standing under the bleachers, keep tapping. swiro tells you how many marks are waiting and sends them when it can, even if you’ve locked the phone in between and come back to the page.

Two coaches can mark the same group at once. If one of them has an old copy of the list, it won’t undo what the other just did.

If you’re signed out before everything has gone, the waiting marks are kept on that phone and sent when you sign in again. They’re stored without names.""", tone="sky"),
  sec("Where the marks go", more=facts(
   (link("/features/training-reports/", "Training reports"), "Attendance by group and the yardage each swimmer was actually there for."),
   ("The swimmer’s page", "Their attendance for the season, next to their times."),
   ("Parents", "They see attendance for their own kids."),
   ("Cancelled practices", "These drop out of the count by themselves."))),
  sec("Substitutes don’t need setting up", f"""Any coach in the club can open any practice’s list, so a last-minute sub doesn’t need to be added to the group first. Combined with {link("/features/coaching-staff/", "cover requests")} that means a coach can be given Bronze at two o’clock and be marking names at four.""", tone="white"),
  faq=[("Do I need to install anything?", "No. It runs in the phone’s browser. Add it to your home screen and it opens like an app."),
   ("Can I take roll for yesterday?", "Yes. Change the date and mark it."),
   ("What about a swimmer who’s visiting another group?", "Mark them on the practice they came to."),
   ("What does excused do?", "It records that they were away with a reason, and leaves that day out of their attendance rate."),
   ("Does it notify parents when a swimmer is absent?", "No. Parents can see attendance, but swiro doesn’t send a message for each absence.")],
  related=["/features/training-reports/", "/features/phones/", "/features/coaching-staff/", "/for/coaches/"], name="Roll call",
  close=("Take roll while they’re getting in", "Tap a name as each swimmer walks in. If the pool wifi drops, the marks wait on the phone and send later."))

page("/features/coaching-staff/", "Coach scheduling, cover and hours for swim clubs | swiro",
  "Put coaches on practices, see which ones nobody is covering, find cover when someone’s away, and keep a record of the hours each coach worked.",
  "Know which practice has no coach while there’s still time",
  "Put coaches on practices, let them ask for cover when they’re away, and keep their hours in the same place.",
  sec("Practices with nobody on them stand out", """The list runs day by day with the coaches on each practice. Anything without one is marked, and you can filter to only those. The same goes for a practice where the assigned coach has booked time off, or is meant to be at two pools at once.

Give a coach a group for the season and they’re on all its practices. Change one day without touching the rest.""", shot("coach-shifts", "Coaching page listing practices for the week, with several marked as having no coach"), tone="white"),
  sec("Asking for cover", """A coach who can’t make Thursday opens the shift and asks for cover, with a note if they want to add one. An admin sees the request and picks someone, and swiro shows what stands against each choice, like being at another pool until 4:30.

Once someone is chosen the schedule changes for everyone. Nobody has to remember a conversation from the parking lot.""", clip("cover"), tone="sky"),
  sec("Hours and time off", more=facts(
   ("Hours worked", "Coaches log the time they worked each day with a note, and an admin approves it."),
   ("Weekly hours", "Say when each coach is normally available, and swiro points out shifts that fall outside it."),
   ("Time off", "Coaches put in the dates they’re away. Shifts in that window are marked as needing someone."),
   ("In their calendar", "Each coach can get a private link that puts their shifts in Apple, Google or Outlook calendar."))),
  sec("What it doesn’t do", f"""swiro doesn’t run payroll or work out tax. It gives you a record of hours that you can use when you pay people through whatever you use now.

Coaches can’t see the club’s finances. If a coach is also a parent in the club, they get their own family’s bills in the parent side, and the two stay separate. {link("/safety/", "Who can see what")}"""),
  faq=[("Is there an extra charge for each coach?", "No. Every coach gets a login as part of the $179."),
   ("Can a coach swap a shift without an admin?", "They can ask for cover. An admin chooses who takes it."),
   ("Can coaches see each other’s hours?", "No. Each coach sees their own, and admins see everyone’s."),
   ("Does it work for lifeguards and volunteers?", f"It’s built for coaches. Meet volunteers have {link('/features/volunteers/', 'their own page')}.")],
  related=["/features/lanes/", "/features/roll-call/", "/for/coaches/", "/features/volunteers/"], name="Coach shifts and cover",
  close=("Know who’s covering Thursday", "Coaches, cover and hours sit on the same schedule as the practices."))

page("/features/check-ins/", "Swimmer wellness check-ins: sleep and soreness | swiro",
  "Swimmers report sleep, soreness, energy, stress and mood in under a minute. Coaches see the last two weeks and who’s worth a word before practice.",
  "Find out who slept four hours before you set the main set",
  "Swimmers answer six quick questions on their phone. You see the last two weeks for the group and who might need a word.",
  sec("Less than a minute to fill in", """Hours of sleep, how well they slept, energy, soreness, stress and mood. Each one is a tap on a scale from one to five, with room for a note like “left shoulder.”

A swimmer can do it from their own login, or a parent can do it for a younger one. If they’ve already checked in today they can change it.""", clip("checkin"), flip=True, tone="white"),
  sec("Two weeks on one screen", """Each swimmer is a row, each day is a square, and the color runs from red to blue. One red day is a bad night. A row that goes from blue to pale to red over a week is a conversation.

At the top, swiro lists anyone whose latest check-in was low or who wrote something you should read before they get in.""", shot("check-ins", "Coach view of check-ins with a grid of colored scores for three swimmers over two weeks"), tone="sky"),
  sec("Getting swimmers to actually do it", """Check-ins work when somebody reads them. If a swimmer writes that their shoulder hurts and the coach asks about it that afternoon, they’ll fill it in tomorrow. If nobody mentions it for two weeks, they’ll stop.

Start with your oldest group and ask them to do it on the way to the pool. Keep it to the days they train. We’d hold off on using the scores to decide who swims a relay, because the answers get less honest the moment there’s something riding on them."""),
  sec("Who can read them", more=facts(
   ("Staff", "Coaches and admins see check-ins for the club."),
   ("Parents", "See their own children’s, including what was written."),
   ("Other swimmers", "Can’t see anyone else’s."),
   ("Deleted with the family", "If a family asks for its data to be deleted, check-ins go too.")), tone="white"),
  faq=[("Is this medical advice?", "No. It’s a swimmer telling their coach how they feel. Injuries and anything worrying should go to a parent and a doctor or athletic trainer."),
   ("Does it connect to a watch?", "No. Swimmers type in their own hours of sleep."),
   ("Can we make it required?", "swiro doesn’t enforce it. The coach’s page does show how many swimmers haven’t checked in for a while."),
   ("Can we change the questions?", "No, the six questions are fixed, so that one month can be compared with another.")],
  related=["/features/training-reports/", "/for/swimmers/", "/safety/", "/features/season-plans/"], name="Daily check-ins",
  close=("Hear about the sore shoulder early", "A swimmer answers a few questions on a phone, and the coach sees the answers on their own page."))

page("/features/meet-entries/", "Swim meet entry software for .hy3, .sd3 and .ev3 | swiro",
  "Read the host’s .ev3 or .hyv file, collect answers from parents, approve entries and download .sd3 and .hy3 files with two printed reports.",
  "Meet entries, from the host’s file to the host’s inbox",
  "swiro reads the event file the host sends you, asks your families who’s going, and makes the entry files to send back.",
  raw(f'<div class="wrap"><div class="head"><h2>Start with the file you were sent</h2><p>Try it with a real one. swiro takes .hyv and .ev3 files, loose or zipped, and reads the sessions, age groups and fees. This demo reads the file on your computer and doesn’t upload it.</p></div>{MEET}</div>', "sky"),
  sec("Publishing takes a minute", """Drop the host’s file on the meets page and the events, sessions, start times, age groups and fees are filled in. swiro suggests the deadlines from how much notice you’ve given in the past, and remembers who hosted last time you swam at that pool.

If the host sent both a .hyv and an .ev3, swiro compares them and tells you where they disagree. That happens more often than you’d hope, usually after an age group was added late.

You can limit a meet to certain groups. Families outside those groups won’t see it at all, so a travel meet doesn’t lead to fifty questions from Bronze parents.""", clip("hostfile"), tone="white"),
  sec("Families answer on their phones", """A parent says who’s going and picks from the events that swimmer is allowed to enter, by age on the host’s date and by gender. They can come for one session of a three-day meet and say so.

You can let swimmers pick their own events too. Either way a coach can change anything before the lock. The meet page shows who hasn’t answered, with a button that copies those families’ emails.""", clip("parent")),
  sec("Approve, finalize and download", """Entries wait for a coach, who can look at them by swimmer or by event. Approve them, or scratch one with a reason. swiro warns you about things like a swimmer who’s over the meet’s event limit, or one whose time is slower than the meet’s cut.

Once you finalize, the download has the .sd3 and .hy3 files, entries by event, entries by swimmer, and a log. If a swimmer is missing a birthday or something else the file needs, swiro names them before it makes anything.""", clip("meet"), tone="sky"),
  raw('''<div class="wrap beside"><div class="txt"><h2>This is the report that came out of it</h2><p>Every seed time says which meet it came from, so a parent asking about a 29.59 gets an answer. An asterisk means someone typed the time in.</p><a class="btn" href="/assets/demo/sample-entries.zip" download>Download all five files</a></div>
  <a href="/assets/demo/entries-by-event.pdf"><img class="paper" src="/assets/demo/entries-by-event.webp" width="1100" height="1424" alt="First page of the entries by event report for New Year Time Trial. Opens the PDF" loading="lazy" decoding="async"></a></div>''', "white"),
  sec("Who has answered, in one list", """The commitments page is the one to open the night before the deadline. It counts who’s going, who isn’t, who hasn’t said, and who said yes but never picked an event. That last group is the one that gets forgotten.""", shot("meet-answers", "Commitments page for January Invitational showing 8 swimmers who haven’t answered, 14 going and 7 not going")),
  sec("Import the results on Sunday night", f"""Give swiro the host’s .sd3 file. It matches swims by USA Swimming ID, then by name and birthday, and lists any it couldn’t match. Prelims and finals are kept as separate swims. Best times update, and so does the {link("/features/records/", "record board")}. In the recording that includes Yusuf Haddad’s 100 breast.""", clip("results"), tone="sky"),
  sec("Details meet entry people ask about", more=facts(
   ("Age-up date", f"Ages use the date in the host’s file, which isn’t always the first day of the meet. You can change it. {link('/guides/age-up-date/', 'What the age-up date does')}"),
   ("Seed times", "They come from the swimmer’s best in the same course. A time you type in stays put."),
   ("Relays", f"Girls’ and boys’ relays go in the host’s files with everything else. Mixed relays have to be added by hand for now. {link('/features/relays/', 'More on relays')}"),
   ("Meet fees", "Event fees and the swimmer surcharge go on the family’s invoice once entries are approved."),
   ("Timers and officials", f"Post the jobs on the meet. Families {link('/features/volunteers/', 'sign up for a shift')}, and the last spot can’t be taken twice."),
   ("Files for families", "Attach the meet letter or a parking map, and add a note that shows at the top of the meet."))),
  faq=[("Which files does swiro read?", f"Event files ending in .hyv or .ev3, or a .zip with either inside, and .sd3 for results. {link('/guides/meet-file-types/', 'What each file type is for')}"),
   ("Will the host be able to open our files?", "The .hy3 and .sd3 files follow the layouts meet management software reads. Send both and the host can use whichever they prefer."),
   ("Can we add a meet without a file?", "Yes. Add the events by hand on the meet’s Events tab."),
   ("What if an entry changes after we’ve sent the file?", "Make the change, download again and send the new files. The log in the ZIP is dated, so the host can tell them apart."),
   ("Can you import .hy3 results?", "No. Results come from .sd3 files. Hosts can nearly always send one if you ask.")],
  related=["/guides/meet-entry-checklist/", "/tools/meet-file-viewer/", "/features/relays/", "/for/meet-entry/"], name="Meet entries",
  close=("Start from the host’s file", "swiro takes it from there to the .hy3 and .sd3 files you send back."))

page("/features/relays/", "Swim relay builder that finds the fastest four | swiro",
  "Build medley and free relays from best times, try different orders, pin a swimmer to a leg, and send relay lineups with your meet entries.",
  "Relays worked out from everyone’s best times",
  "Pick a meet and an event. swiro lines up the fastest A relay it can find, then B and C from whoever’s left, and you take it from there.",
  sec("Change one leg and watch the total", """In the recording, Relay A starts at 4:48.49. Leaving Niamh out moves Nneka to freestyle, and the total goes to 4:51.15. Putting Ava on backstroke by hand takes it to 5:03.08, and swiro says how far that is from the fastest four.

Pin a swimmer to a leg when you’ve promised them the anchor, or leave someone out when they’re saving themselves for the 500. swiro rebuilds around what you’ve fixed. Swimmers who aren’t on a relay are listed underneath, so nobody is forgotten by accident.""", clip("relays"), tone="white"),
  sec("Ages and eligibility", """Relays use age on the meet’s age-up date, the same as individual events. An 11-12 relay only offers swimmers who are 11 or 12 that day, and it will say when there are only enough for two of the three you asked for.

You can build medley or free, for girls, boys or mixed, at 100, 200 or 400. There’s an allowance for flying starts that you can turn up or down, since legs two to four are usually a few tenths quicker than a flat start.""", tone="sky"),
  sec("From the lineup to the host", """Save a lineup and enter it. Girls’ and boys’ relays go in the same .sd3 and .hy3 files as your individual entries, with the seed time you were looking at. A lineup with an empty leg counts as a draft and isn’t sent.

Mixed relays and alternates aren’t written to the files yet. swiro tells you which relays it left out so you can send those to the host by email."""),
  sec("Things coaches ask for", more=facts(
   ("All the relays at a meet", "Work on every relay event from one page, without opening each one."),
   ("A limit for each swimmer", "Say how many relays one person can be on and the suggestions respect it."),
   ("No time in a stroke", "A swimmer without a breast time can’t be suggested for breast. You can type an estimate."),
   ("Alternates", "Name them on the lineup so the coach at the meet knows who’s next."))),
  faq=[("How does swiro choose the medley order?", "It tries the combinations of available swimmers and strokes and keeps the one with the lowest total, which isn’t always the fastest swimmer in each stroke."),
   ("Can I use it without a meet?", f"You need a meet in swiro for the age date. For a quick answer, use the free {link('/tools/relay-calculator/', 'relay calculator')}."),
   ("Do relay legs count as best times?", "No. Relay legs you build are estimates and don’t touch anyone’s times."),
   ("Can I change the relay at the meet?", "Yes. Save a new lineup for your records and give the host their relay card as usual.")],
  related=["/tools/relay-calculator/", "/features/meet-entries/", "/features/times/", "/features/records/"], name="Relay builder",
  close=("Settle an argument about the A relay", "swiro fills in relays from the times it already has, and the total changes as you swap swimmers."))

page("/features/times/", "Best times, time standards and progress reports | swiro",
  "Track swimmers’ best times, import time standards, see how far each swimmer is from a cut, and find out who improved most between two seasons.",
  "Every swimmer’s best times, and how close they are to the next cut",
  "Times come in from meet results and stay up to date. Swimmers see what they need to drop, and you see who’s nearly there.",
  sec("The whole team on one sheet", """Best times are a grid with swimmers down the side and events across the top. Filter it by group, course, or girls and boys. At the top it says which meet the latest bests came from, and the biggest drops are marked.

Click any time to see the swims behind it, with the date and meet.""", clip("besttimes"), tone="white"),
  sec("Cut sheets that tell you who has them", """Import a set of standards from a spreadsheet or the .st2 file your LSC publishes, or type them in. swiro lays them out the way you’d see them printed, with girls on one side and boys on the other, and adds how many of your swimmers have each one.

Under every cut there’s a small bar. Three of four 11-12 girls with a BB time in the 100 free is easy to see, and so is an event where nobody is close.""", shot("time-standards", "Cut sheet for ages 11 to 12 with girls’ and boys’ standards and how many swimmers have met each one"), tone="sky"),
  sec("What a swimmer sees", """Their closest cut is at the top, with the gap in seconds. In the picture a 29.59 is 1.06 seconds from an Age Group A time, with a scale that shows the ones already passed.

They can set a goal time for an event and see the distance to it after every meet. Coaches can set goals with them, and parents see the same page.""", shot("phone-times", "Swimmer’s times on a phone showing a best 50 free of 29.59, 1.06 seconds from the next time standard"), flip=True, tone="white"),
  sec("Who improved, measured the same way for everyone", """The progress report compares two stretches of time, such as early and late in a season, and works out each swimmer’s average change in the events they swam in both. It’s sorted by percentage, so a 9-year-old’s 50 and a senior’s 500 can be on the same list.

Coaches use it for awards, and for noticing the swimmer who got better in five events without ever winning one.""", shot("progress-report", "Progress report listing swimmers by average improvement, led by 4.5% faster"), tone=""),
  sec("Gaps in the team", """Team coverage counts who has a time in each event by age group. If only one of two 17-18s has ever swum a 100 breast, you’ll find out now instead of the week before a championship. Under the grid is a list of which swimmers still need which events.""", shot("event-coverage", "Team coverage grid showing how many swimmers in each age group have a time in each event"), tone="sky"),
  sec("Top times", """A ranked list for each event, by age group and course, for this season or all time. Everyone in the club can see it, so it’s also the page that settles arguments in the team van.""", shot("top-times-list", "Top times lists for the 50, 100 and 200 free with swimmers ranked by time"), tone="white"),
  faq=[("Do times from other teams’ meets count?", "Yes. Import the meet’s .sd3 results, or add a swim by hand with its date and meet."),
   ("Does swiro convert between yards and meters?", f"Best times are kept separately for each course, and entries use the matching one. Our free {link('/tools/swim-time-converter/', 'time converter')} is there when you need an estimate."),
   ("Do you pull times from USA Swimming?", "No. Official times come from the results files you import."),
   ("Who sees the top times list?", "Everyone signed in to the club. It isn’t shown on your club’s website."),
   ("Can I bring in times from our old system?", f"Yes, from a spreadsheet. {link('/switching/', 'How importing works')}")],
  related=["/features/records/", "/tools/swim-time-converter/", "/for/swimmers/", "/features/meet-entries/"], name="Times and standards",
  close=("Keep every time in one place", "Import the .sd3 after a meet and each swimmer’s best times are up to date."))

page("/features/records/", "Team record board that updates from meet results | swiro",
  "Keep swim team records by age group, course and gender. New records are found when you import results, and locked ones wait for approval.",
  "A record board that notices when a record falls",
  "Import a meet’s results and swiro checks every swim against your records. You find out on Sunday night, before the parent does.",
  raw(f'<div class="wrap">{clip("results")}</div>', "sky"),
  sec("How records are kept", """There’s a board for each course, for girls and boys, and for each age group from 8 and under up to 17-18 and open. Age is the swimmer’s age on the first day of the meet where they swam it.

Each record shows the swimmer, the time, the date and the meet. Open one and you get the history, so you can see that the 13-14 100 fly has been broken four times since 2019 and by whom.""", tone="white"),
  sec("Lock the old ones", """Some records deserve a second look. Lock one and a faster swim goes into a queue where an admin approves or rejects it. Until then the board keeps the old name.

If a result turns out to be wrong, because the timing system missed a touch or the wrong swimmer was in the lane, take it out and swiro works out who should hold the record from the remaining swims."""),
  sec("Starting with a board you already have", """Most clubs have records from before any software, on a painted sign or in someone’s spreadsheet. Type those in with the swimmer’s name and year, including people who left the club decades ago. swiro treats them like any other record and a new swim has to beat them.

After that, import past .sd3 files if you have them. It checks each one and fills in whatever it finds.""", tone="sky"),
  sec("Where swimmers see it", """The board is on the swimmer’s and parent’s phone too. It marks the ones they hold and says how far they are from the next, like “1.02 seconds to go” in the 50 free. A 13-year-old who knows the exact number tends to mention it at practice.""", shot("phone-records", "Record board on a phone saying Emeka holds 7 team records and is 1.02 seconds from the next"), tone="white"),
  sec("The small print", more=facts(
   ("Relays", "The board covers individual events. Relay records aren’t tracked yet."),
   ("Conversions", "A yards swim never counts for a meters record."),
   ("Who can edit", "Only admins can add, lock, approve or remove a record. Everyone can look."),
   ("Outside the club", "Records are for people signed in to your club. They aren’t on its website."))),
  faq=[("Do I have to check every meet by hand?", "No. Importing the results updates the board, and the bottom of the page says how many records came from the last meet."),
   ("What happens if two swimmers tie?", "The first swimmer to set it stays on the board. An admin can add a note or an entry by hand."),
   ("Can we have a record for 10 and unders?", "The age groups are 8 and under, 9-10, 11-12, 13-14, 15-16, 17-18 and open."),
   ("Can we print the board?", "Yes, from the browser’s print command.")],
  related=["/features/times/", "/features/meet-entries/", "/for/swimmers/", "/features/relays/"], name="Team records",
  close=("Keep the record board up to date", "When an imported result beats a team record, swiro tells you."))

page("/features/billing/", "Swim club billing: dues, sibling discounts, fees | swiro",
  "Set monthly dues by group and discounts for siblings, check every family’s charges before sending, and collect by card, check or autopay.",
  "Club billing that knows who has a sister on the team",
  "Set dues for each group and a discount for the second and third swimmer. swiro works out what each family owes and shows you before it bills anyone.",
  sec("Open any family to see how their total was made", """In this recording the Okafors are billed for three swimmers in three groups, so there are three sets of dues and two different discounts. If anyone joins or leaves while you’re looking, swiro asks you to check again before it bills.

A family can’t be charged twice for the same swimmer and month. If you run September again because someone was added late, only the new swimmer is billed.""", clip("bill"), tone="white"),
  sec("Your fees, your names for them", """Dues are set by group. Registration is charged once for the season. Anything else your club charges, like a building fund or a team suit, can be a fee of its own with its own name, for one group or everybody.

Sibling discounts go by position. The swimmer with the highest dues pays in full, then the second gets the second-swimmer discount and so on. You can see what that means for a sample family next to the settings, which saves explaining it to the board.""", shot("fee-list", "Fee schedules page listing monthly dues for five groups, a registration fee and sibling discounts"), tone="sky"),
  sec("Parents see what they owe and pay it", f"""They can pay by card on their phone or save a card for {link("/features/autopay/", "autopay")}. Every invoice lists what it’s for, by swimmer. If someone hands you a check at practice, record it and the invoice is settled. swiro asks before it lets you record the same check twice.""", shot("phone-bills", "Parent billing page on a phone showing $420.00 owed, with Pay buttons for each invoice"), flip=True, tone=""),
  sec("The Monday morning page", f"""Billing opens on what’s overdue, what’s due in the next two weeks, and the payments that came in. Each late family has a Remind button and a Record payment button beside it, so most of the work can be done without leaving the page. {link("/features/finance-reports/", "Reports for the board and the accountant")} are a click away.""", shot("billing-overview", "Billing overview with $828 overdue, $3,342 not yet due and a list of families who are behind"), tone="white"),
  sec("How the awkward cases work", more=facts(
   ("A swimmer joins mid-month", "Charge the full fee, half of it, only the days left, or nothing. You choose for each fee."),
   ("A family pays too much", "The extra becomes credit and comes off their next invoice."),
   ("A card is declined", "Autopay tries a card up to three times, three days apart, and emails the family each time."),
   ("Someone pays late", "swiro can add one late fee per invoice after the number of days you allow."),
   ("You need to give money back", "Refund it to the card, or turn it into credit for the next bill."),
   ("A family doesn’t volunteer", f"Charge the {link('/features/volunteers/', 'buyout you set for missed hours')}, and it goes out as an invoice."),
   ("You want to forgive a bill", "Write it off or add a one-time credit, with a note for your own records."),
   ("Meet fees", "Entry fees and surcharges come from the approved entries, so you don’t type them in again.")), tone="sky"),
  faq=[("What do card payments cost?", "3.5% + 30¢ for each card payment and 1.7% for each bank payment, taken out before the money reaches the club. Checks and cash you record yourself have no fee."),
   ("How does the money reach us?", "You connect the club’s bank account once, and card payments are passed on to it through Stripe."),
   ("Can it bill by itself every month?", "Yes, if you turn that on. Plenty of treasurers keep pressing the button because they like to look first."),
   ("Can we take bank transfers?", "Yes. Once Stripe approves your club for them, families can pay an invoice from a US bank account. It costs the club less than a card and takes a few business days to clear. You can also record a transfer, check or cash payment by hand."),
   ("Does it store card numbers?", "No. Parents type them on Stripe’s page.")],
  related=["/features/autopay/", "/features/finance-reports/", "/tools/dues-calculator/", "/guides/setting-dues/"], name="Dues and invoices",
  close=("Check the month, then send it", "swiro works out what every family owes and waits for you to press the button."))

page("/features/autopay/", "Autopay for swim team dues | swiro",
  "Let families save a card and pay swim dues automatically on the day they choose. See how declined cards, refunds and account credit are handled.",
  "Autopay for club dues, and what happens when a card fails",
  "Parents save a card once and choose when it’s charged. You stop chasing the families who meant to pay.",
  sec("The parent sets it up", """It takes a parent about a minute. They add a card on Stripe’s page and choose whether to pay on the due date, three days before or seven days before.

Autopay covers invoices due from that day on. It won’t suddenly charge a parent for an old bill they’ve been arguing with you about. They can turn it off whenever they want, and only a parent can turn it on. Staff can’t add a card on someone’s behalf.""", shot("phone-autopay", "Autopay setup on a phone with a choice of paying on the due date, 3 days before or 7 days before"), tone="white", flip=True),
  sec("When a card is declined", more=steps(
   ("The family gets an email", "It says the payment didn’t go through and links to the page where they can change the card or pay another way."),
   ("swiro tries again three days later", "Lots of declines are a daily limit or a bank being careful, and the second try works."),
   ("After the third try it stops", "The invoice stays open and shows as unpaid in your billing list, so you can talk to the family."),
   ("A new card starts over", "When the parent saves a different card, the count goes back to zero.")), tone="sky"),
  sec("Each invoice is charged once", """Payment systems sometimes go quiet halfway through a charge. When that happens swiro looks up whether the first attempt went through before doing anything else, so a family isn’t charged twice because a server was slow.

If a parent pays by hand on the day autopay was going to run, autopay sees the invoice is settled and leaves it."""),
  sec("Refunds and credit", """An admin can send money back to the card it came from, in part or in full, or turn it into credit that comes off the next invoice. When a parent overpays, the extra becomes credit by itself, and you can return that to the card too.

If a parent disputes a charge with their bank, it shows on the invoice. You decide whether to bill it again or write it off.""", tone="white"),
  sec("For the treasurer", more=facts(
   ("Who’s signed up", "A list of families with autopay on, and when each one is charged."),
   ("The fee", "The same 3.5% + 30¢ as any card payment. Autopay doesn’t cost extra."),
   ("Very small balances", "Nothing under 50 cents is charged, because card companies won’t take it."),
   ("Expired cards", "Parents can replace a card at any time. You’ll never be asked for the number."))),
  faq=[("Can we require autopay?", "swiro doesn’t force it. Some clubs put it in their registration agreement and then check the list."),
   ("Will parents get a receipt?", "The invoice shows the payment, the date and how it was paid, and they can print or save it."),
   ("Can two parents each pay half?", "Both parents can see and pay the family’s invoices, and an invoice can take more than one payment. Autopay uses one card per family."),
   ("Do saved cards move over from our old system?", "No. Each parent saves their card again.")],
  related=["/features/billing/", "/features/finance-reports/", "/for/treasurers/", "/for/parents/"], name="Autopay",
  close=("Spend fewer evenings chasing payments", "A parent saves a card once and swiro pays each invoice from it."))

page("/features/finance-reports/", "Swim club financial reports for treasurers | swiro",
  "See who owes what and how late it is, monthly revenue by fee, deposits matched to your bank, and QuickBooks files for your accountant.",
  "The numbers your board asks for, ready before the meeting",
  "Who’s behind, what came in, and where each deposit came from, without rebuilding a spreadsheet every month.",
  sec("Know who’s behind before the board meeting", """The aging report sorts open balances by how late they are, family by family. Current, up to 30 days, 31 to 60, and so on. You can talk about “four families over 60 days” without reading out names.

Click a family to see their statement with every invoice, payment and credit in order.""", shot("aging", "Aging report listing each family’s open balance by how many days late it is"), tone="white"),
  sec("Money in, by what it was for", """Revenue is split into dues, registration, meet fees, events and whatever other fees you’ve named. That makes it easy to see whether meet fees covered what you paid hosts, or how much of September was really registration.

Refunds and write-offs are shown as what they are. A $200 payment with $50 refunded doesn’t pretend to be $150 of dues.""", tone="sky"),
  sec("Deposits that match the bank", """Card payments reach your bank in batches, which is why treasurers spend evenings with a calculator. The deposits report lists the payments by day and how they were paid, so you can tick them off against the statement.

Each night swiro also checks its own books, comparing invoices, payments and credits, and flags anything that doesn’t add up."""),
  sec("QuickBooks", """swiro exports invoices and payments as CSV files that you or your bookkeeper can import into QuickBooks. It’s a file you download. There isn’t a live connection that posts each deposit by itself.""", tone="white"),
  sec("Also in reports", more=facts(
   ("Outstanding invoices", "Every open invoice with its due date, ready to sort."),
   ("Meet fees billed", "What was charged for each meet, leaving out drafts and voided invoices."),
   ("Family statements", "Print or save one when a parent asks for their year."),
   ("Ledger", "Every charge, payment, refund and credit in date order."),
   ("Exports", "Any report downloads as a spreadsheet, and the club’s log notes who downloaded it."),
   ("Who can see it", "Admins. Coaches don’t have access to finance pages."))),
  faq=[("Can we give our accountant a login?", "Yes, as an admin. You can also send them the exports and skip the login."),
   ("Does swiro do our taxes or file a 990?", "No. It gives your accountant clean records to work from."),
   ("Can we see last year?", "Yes. Choose the dates you want."),
   ("How are old payments from our previous system shown?", "They’re kept on the family’s page for reference and left out of reports, so your totals start clean.")],
  related=["/features/billing/", "/for/treasurers/", "/for/boards/", "/guides/setting-dues/"], name="Finance reports",
  close=("Have the treasurer’s report ready", "Who owes what and what came in are already counted, and they download as CSV files."))

page("/features/registration/", "Swim team registration, waivers and forms online | swiro",
  "Families register on a phone, sign agreements and upload forms. Staff approve swimmers into a group and see what’s still missing for each one.",
  "Registration that tells you what’s missing",
  "Families register and sign on their phones. You approve each swimmer into a group, and the list shows who still owes you a form.",
  sec("Approve swimmers into the right group", """Parents don’t choose the group, because they’ll choose the one their friend is in. They send the registration and it lands in your queue with the swimmer’s age, the family and whether the waiver is signed. Pick a group and approve.

The swimmer joins the group once the family has finished the steps you ask for, or right away if you say so. Dues start from the group they’re in, so nobody has to tell the treasurer.""", clip("place"), tone="white"),
  sec("Decide what families have to do", """Make a list for your club. It can include confirming contact details, medical information, a code of conduct and any agreement you write yourself. Parents go through it a step at a time and sign by typing their name.

Change the words of an agreement and everyone is asked to sign the new version. The old signed copies are kept.

You can also hold the rest of the portal until the steps are done. It sounds strict, and it’s the only thing that reliably gets the last ten forms in.""", clip("sign"), flip=True),
  sec("Documents with an expiry date", """Ask for a medical release, a concussion form or a membership card, for each swimmer or each family. Parents take a photo and upload it. An admin approves it or sends it back with a reason, and “the second page is missing” shows up on their phone next to the upload button.

Set how long each one lasts. When a form runs out, the family is asked for a new one.""", shot("document-review", "Document review page with files waiting for approval and how many swimmers have handed in each form"), tone="sky"),
  sec("The parent’s side", """Each swimmer is listed with what’s done and what isn’t. A parent with three kids doesn’t have to remember which one still needs proof of age.""", shot("phone-documents", "Documents page on a parent’s phone listing forms to upload for one swimmer, one marked as needing a new copy"), flip=True, tone="white"),
  sec("New families", more=facts(
   ("Sign-up link", "Share one link, or send invitation codes to people you’ve already spoken to."),
   ("Nobody gets in unseen", "New accounts wait for an admin. A stranger with the link can ask, and that’s all."),
   ("Season registration", "Returning families register again each season. Most of their details are already there to confirm."),
   ("Registration fees", "Charge once a season. It goes out with your other invoices."),
   ("Brothers and sisters", "One account covers them all."),
   ("Under 13", "A child’s own login needs a parent’s consent, which swiro records with the date."))),
  faq=[("Does swiro register swimmers with USA Swimming?", "No. Families still do that through your club’s usual process. You can ask for the membership card as a document so it’s all in one place."),
   ("Are typed signatures enough for our waiver?", "That’s a question for your club’s lawyer or insurer. swiro records who agreed, to which version, and when."),
   ("Can we ask for different forms from different groups?", "Document types are set per swimmer or per family, and each can be required or optional."),
   ("Can I register a family who won’t use a computer?", "Yes. An admin can add the household and swimmers and confirm the registration.")],
  related=["/features/members/", "/safety/", "/for/parents/", "/features/billing/"], name="Registration and forms",
  close=("Put the paper packet away", "Families fill in their details, sign the agreements and send their forms from a phone."))

page("/features/members/", "Swim club member management by household | swiro",
  "Keep families, swimmers, contacts and groups together. See a household’s swimmers, balance, forms and messages on one page, and import from CSV.",
  "One page for each family, with everybody in it",
  "Swimmers belong to a household, and so do the bills, forms and messages. When a parent calls, you open one page.",
  raw(f'<div class="wrap">{shot("households-list", "Members page listing households with their swimmers, email, phone number and status")}</div>', "sky"),
  sec("Built around families", """Swim clubs bill families and coach swimmers, and a lot of software only really understands one of those. In swiro, the household has the address, the parents, the balance and the emergency contacts. Each swimmer in it has their own group, times, attendance and medical notes.

Both parents can have their own login to the same family. Parents who live apart can each be linked, and a grandparent who does pickup can be listed as a contact without a login.""", tone="white"),
  sec("Groups that do some of the work", """Moving a swimmer from Bronze to Silver changes their practices, their calendar, which coach sees them and what dues they pay. You do it in one place.

A swimmer can be in more than one group, like a main group and a dryland one. swiro keeps one of them as the main group so reports don’t count anyone twice.""", ),
  sec("Find anyone fast", """Press Command-K or Control-K and type part of a name. You can go to a swimmer, a family, a meet or a page without using the menu. The member list searches by family, child, email or phone number, and can save the views you use often, such as Silver swimmers with no membership ID.""", clip("find"), tone="sky"),
  sec("What’s on a swimmer’s page", more=facts(
   ("Times and goals", "Bests by course, with the meet each came from."),
   ("Attendance", "This season’s practices, present and missed."),
   ("Medical notes", "Allergies and conditions, at the top of the page where a coach will see them."),
   ("Registration and forms", "What’s approved and what’s still missing."),
   ("USA Swimming ID", "Used to match results from meet files."),
   ("Login", "Whether the swimmer has their own, and who gave consent if they’re under 13.")), tone="white"),
  sec("When someone leaves", """Archive a swimmer and they come off the roster, out of their group and off the next bill. Their times and records stay, because a team record shouldn’t disappear when somebody goes to college. If they come back, bring them out of the archive.

swiro won’t let you delete a family with an unpaid invoice until you’ve dealt with the money."""),
  faq=[("Can we import our member list?", f"Yes, from a CSV or TSV file, with parents and swimmers together if that’s how you have it. {link('/switching/', 'How importing works')}"),
   ("Can we export it?", "Yes. Swimmers and groups, registrations and balances all download as spreadsheets."),
   ("Is there a limit on members?", "No, and the price doesn’t change with the number of swimmers."),
   ("Who can edit a family’s details?", "Admins can edit anything. Parents can update their own contact details and their swimmers’ medical notes.")],
  related=["/features/registration/", "/switching/", "/features/communication/", "/safety/"], name="Members and households",
  close=("Keep one roster", "Coaches, the treasurer and the registrar all look at the same list, so nobody has to ask which version is the latest."))

page("/features/communication/", "Swim team email, announcements and messages | swiro",
  "Email one group, one meet or the whole club, post announcements families see on their phones, and keep coach messages visible to parents.",
  "Tell the right families, and only them",
  "Email the parents of one group or one meet, post news to everyone, and answer questions in a conversation a parent can read.",
  sec("Email the people it’s about", """Write to the whole club, a practice group, everyone going to a meet, people who’ve said yes to an event, or families you pick. The list is worked out when you press send, so a swimmer who joined Gold this morning is included and one who left isn’t.

You can see how many addresses each email reached. If an address bounces, swiro stops using it and tells you, which is how you find out that a parent changed jobs.""", clip("email"), tone="white"),
  sec("Announcements stay put", """An email gets buried. An announcement sits in the app where a parent can find it again on Thursday when they’ve forgotten what time the holiday practice starts.

Post one to everyone or to a group. Mark it public and it’s also on your club’s website. If you need to correct it, swiro makes a new version and keeps the old one, so there’s no argument about what it said.""", shot("announcements", "Announcements page with a draft and several published posts, one also shown on the public website"), tone="sky"),
  sec("Messages with the family in the room", """A conversation is always about a swimmer. The swimmer, their parents and your staff can read it, and the page says so at the top. Photos can be attached.

Staff share one inbox with a filter for conversations that need a reply, so a question sent to a coach who’s away doesn’t sit there for a week.""", shot("phone-messages", "Conversation about a swimmer’s sore shoulder on a phone, with a note that staff and family can read it"), tone="white", flip=True),
  sec("What families control", """Each parent decides which updates arrive by email. Everything is still in the app whichever they choose. Newsletters carry an unsubscribe link, and a parent who uses it still gets the emails they need, like a bill or a cancelled practice."""),
  sec("Good to know", more=facts(
   ("Reply address", "Replies to a club email go to the address your club sets."),
   ("Who sent it", "Email comes from your club’s name."),
   ("Copy a list", "On a meet, copy the emails of families who haven’t answered."),
   ("Bell", "Each person has a list of what’s new since they last looked, like an approved form or a new message."),
   ("Attachments", "Put files on the meet or event they belong to, so families can find them later."),
   ("Text messages", "swiro doesn’t send texts.")), tone="sky"),
  faq=[("Can parents message other parents?", "No. Conversations are between a family and the club’s staff."),
   ("Can coaches message a swimmer privately?", "No. The swimmer’s parents can always read the conversation. That’s on purpose."),
   ("Are there push notifications?", "Not today. Families get email and the list inside swiro. Push notifications are coming with the mobile apps, and we don’t have a date yet."),
   ("Is there a limit on emails?", "There’s a daily limit to protect delivery, which is well above what a club normally sends. New clubs start with a lower one.")],
  related=["/features/calendar/", "/safety/", "/features/events/", "/for/parents/"], name="Email, news and messages",
  close=("Write to the right families", "Pick a group and swiro works out who’s in it, so there’s no address list to keep."))

page("/features/calendar/", "Swim team calendar that syncs to Google and Apple | swiro",
  "Practices, meets, deadlines and club events in one calendar, with a private link that keeps each family’s Google, Apple or Outlook up to date.",
  "Practice moved, and every family’s calendar already knows",
  "Practices, meets, deadlines and club events in one place, and a private link that puts them in the calendar each family already uses.",
  sec("In the calendar on their phone", """Each family gets its own link for Apple, Google or Outlook. It only has what applies to them, so a family with swimmers in Ripple and Senior sees both groups and nothing else.

When you move or cancel a practice, the entry changes instead of a second one appearing. Calendar apps check for updates on their own schedule, and Google can take several hours, so for a cancellation this afternoon send an email as well.""", shot("family-calendar", "Family calendar month view with practices, meets and deadlines"), tone="white"),
  sec("The staff calendar", """Coaches and admins see everything by day, week, month or as a list. Filter it to one group. Each practice links straight to its roll call and workout.

You can also hide the changes and look at the regular week, which is handy in January when nobody remembers what normal was. Print it or download it as a spreadsheet for the pool office.""", shot("club-calendar", "Staff calendar for a week listing practices for each group with links to roll call"), tone="sky"),
  sec("On a parent’s phone", """Tap one swimmer’s name to see only their week. Icons tell practices, meets and club events apart. Cancelled practices stay on the calendar with a line through them, so a parent can tell that it was called off and wasn’t just forgotten.""", shot("phone-calendar", "Calendar on a parent’s phone with buttons to show one swimmer at a time"), flip=True),
  sec("How it treats changes", more=facts(
   ("Moved practices", "Show the new time and what it was before."),
   ("Cancelled practices", "Stay visible and drop out of attendance and yardage."),
   ("Deadlines", "The last day to answer for a meet is on the calendar with the meet."),
   ("Time zones", "Practice times are your club’s local time, so they don’t shift for a parent who’s traveling."),
   ("Lost links", "A parent can turn off a link and make a new one if they’ve shared it by mistake."),
   ("Coaches", "Get a link with their own shifts on it.")), tone="white"),
  faq=[("Do we have to enter practices one at a time?", f"No. Set each group’s usual week and {link('/features/lanes/', 'fill the schedule')} for the dates you want."),
   ("Can families add their own things?", "Not in swiro. Because it feeds their own calendar, they see swimming next to everything else."),
   ("Is the calendar public?", f"No. You can choose to show practice times and the meets you’ve published on your {link('/features/club-page/', 'club’s website')}."),
   ("Will it work with a shared family calendar?", "Yes. Add the link to whichever calendar the family shares.")],
  related=["/features/communication/", "/features/lanes/", "/features/events/", "/for/parents/"], name="Calendar",
  close=("Put practice in every parent’s calendar", "Families add one link, and when you move a practice it moves for them too."))

page("/features/volunteers/", "Swim meet volunteer sign-up and hours tracking | swiro",
  "Post timer and official shifts for a meet, let families sign up on a phone, track service hours by family and bill the buyout for missed ones.",
  "Get enough timers without begging in the lobby",
  "Post the jobs, let families pick shifts on their phones, and keep count of the hours each one owes.",
  sec("Post jobs on a meet", """Add lane timers, a clerk of course, stroke and turn judges or the hospitality table, with a time and how many people you need. swiro shows how many spots are filled and which shift is next to run short.

Two parents tapping the last spot at the same moment won’t both get it. Some jobs need a certified official, and you can mark those so only certified volunteers take them.""", shot("volunteer-shifts", "Volunteers page with 9 spots still to fill for two meets and a shift waiting to be confirmed as worked"), tone="white"),
  sec("Hours that count themselves", """Set how many hours each family owes for the season. When someone works a shift, mark it and the hours are credited. You can also credit work done elsewhere, like the parent who rebuilt the lane line reel over a weekend.

Families see their own number, and admins see everyone’s with the ones furthest behind first.""", shot("volunteer-hours", "Family hours page showing hours worked and still to do for each family, with total buyouts if the season ended today"), tone="sky"),
  sec("What a parent sees", """Hours earned, hours signed up for, and what’s left. The shifts that still need someone are right below. They get a reminder the day before, and can cancel up to the cutoff you set. After that they have to ask.""", clip("shift"), flip=True, tone="white"),
  sec("Billing the families who didn’t", f"""Set a price for each missing hour. At the end of the season, or earlier if a family leaves, bill the difference and it goes out as a normal invoice. swiro keeps track of which ones have been billed so nobody gets two.

Whether to have a buyout at all is a question for your board. Our {link("/guides/volunteer-hours/", "guide to volunteer hours")} covers how to pick a number and what to do about families who can’t make it work."""),
  sec("Settings you’ll want", more=facts(
   ("Club default", "One number of hours for everybody, changed for a season or a single family when you need to."),
   ("Cancellation cutoff", "How close to the shift a parent can still back out."),
   ("Buyout rate", "Dollars for each hour not worked. Leave it at zero if you don’t charge."),
   ("Jobs away from meets", "Post shifts for a fundraiser, a swim-a-thon or a clean-up day too.")), tone="sky"),
  faq=[("Can grandparents volunteer?", "Yes. Any adult can work a family’s shift. Put their name on it."),
   ("Can coaches manage volunteers?", "Yes. Coaches can post jobs, check people in and credit hours. Only admins set the requirement and bill buyouts."),
   ("What if someone doesn’t show up?", "Mark it. The hours aren’t credited, and the shift stays in their history."),
   ("Can people sign up without an account?", "No. Sign-ups come from a family’s account, which is how the hours reach the right place."),
   ("Can we copy last year’s jobs?", "Save a set of jobs as a template and use it for the next meet.")],
  related=["/guides/volunteer-hours/", "/features/events/", "/features/billing/", "/for/parents/"], name="Volunteer hours",
  close=("Fill the timing chairs", "Families pick their own shifts and swiro counts the hours."))

page("/features/events/", "Swim club event RSVPs, fees and waiting lists | swiro",
  "Run banquets, clinics, photo day and parent meetings with RSVPs, a limit on places, a waiting list, and fees that go on the family’s bill.",
  "Know how many pizzas to order",
  "Put the banquet, the clinic or photo day on the calendar, collect replies, and add any fee to the family’s bill.",
  raw(f'<div class="wrap">{shot("club-events", "Club events page with an orientation open, showing who is going, maybe and not going")}</div>', "sky"),
  sec("Replies you can count on", """Invite the club or certain groups. Families say going, maybe or not going and how many people they’re bringing. You see the list with their notes, like “bringing a vegetarian lasagna,” and can download it for the door.

Set a limit and the list stops there. Later replies join a waiting list, and you choose who gets a place when one opens up.""", tone="white"),
  sec("From a parent’s phone", """The event says what it costs before they answer. In the recording, going to the social adds $15 to the account for each person. They can change their reply, and if they drop out before paying, the charge goes away.""", clip("rsvp"), flip=True),
  sec("Events that cost money", f"""Charge for each person who comes, or one amount for the family. The fee goes out as an invoice the family pays like any other, so a clinic doesn’t need its own payment form and somebody’s personal account.

If a family that has paid adds a cousin, only the cousin is billed. If you cancel the event, unpaid invoices are cancelled and you’re shown who has already paid so you can refund them.""", tone="sky"),
  sec("What clubs use it for", more=facts(
   ("Banquet and awards night", "Headcount, plus-ones and a fee per person."),
   ("Clinics and camps", "A limit on places, a waiting list and payment."),
   ("Photo day", "A time and place, with the order form attached."),
   ("Parent meetings", "Free, for everyone, and on your website if you want new families to come."),
   ("Team travel", "Ask who needs the bus and attach the itinerary."),
   ("Tryouts", "Make it public so families outside the club can see when it is.")), tone="white"),
  faq=[("Can people outside the club RSVP?", "No. They can see events you’ve made public, but replies come from families with an account."),
   ("Can I make a fee event as a coach?", "Coaches can make free events. An admin has to create one with a fee, because it sends invoices."),
   ("Does it go on the family’s calendar?", "Yes, along with practices and meets."),
   ("Can it repeat every week?", "Events are added one at a time. Regular practices have their own schedule.")],
  related=["/features/calendar/", "/features/billing/", "/features/volunteers/", "/features/club-page/"], name="Club events",
  close=("Retire the banquet spreadsheet", "Replies, guests and fees are all on the event’s page."))

page("/features/club-page/", "Swim team website builder for clubs | swiro",
  "Build your swim club’s website by clicking on the page. Groups, practice times, meets and news fill in from swiro, and it’s part of the $179 plan.",
  "Edit your club’s website by clicking on it",
  "swiro comes with a website editor. You click a headline to rewrite it, swap the photos and add pages, and your practice times, meets and news come from the club you already run in swiro.",
  raw(f'<div class="wrap">{shot("club-page", "Home page of a website for the made-up club Marlin Cove Aquatics, with a pool photo, the headline Good strokes first, Fast ones follow, and a menu of pages")}</div>', "sky"),
  sec("Type on the page, then publish", """The editor shows your website as visitors see it. Click the headline and type, or click a photo to choose another one. Drag a section by its handle to move it, and use the bar above it to copy, hide or remove it. You can check the page at the width of a laptop, a tablet or a phone without leaving the editor.

Your work saves itself as a draft, and visitors keep seeing the old version until you press Publish. swiro keeps the last 20 versions you published, so you can bring one back if somebody deletes the coaches page in March.""", clip("site"), tone="white"),
  sec("Start from a template in your own colors", """There are four, and each one is a whole site. Before you choose, you see it drawn with your club’s name, colors, groups and photos. Changing to another one later replaces your pages, but your logo, colors, groups, coaches and documents stay.

Then set your two team colors, pick one of six sets of typefaces and decide how round the corners are. swiro works out the lighter and darker shades, so words stay readable on a school’s bright yellow. Visitors can switch between light and dark unless you choose one for them.""", shot("site-templates", "Choosing a template in the website editor, with the same club’s home page drawn in four different designs")),
  sec("Build each page out of sections", """A site can have up to 30 pages, and a page can sit under another one in the menu. Each page is a stack of sections. There are 23 kinds, and every one has two to four layouts.""", shot("site-sections", "The Add a section window in the website editor, with small drawings of openings, numbers, cards, packages, photos, sponsors, groups, coaches and news"), tone="sky", more=facts(
   ("Words", "Openings with a large photo, numbers, steps, quotes, and questions with a search box once the list is long."),
   ("Pictures", "Photo grids with captions, sponsors’ logos, and videos from YouTube or Vimeo."),
   ("Filled in by swiro", "Groups, practices, meets and events, and news, along with the coaches and pools you list."),
   ("Getting in touch", "A contact form, steps for joining, and a button to sign up."))),
  sec("Practice times, meets and news fill themselves in", """Most club websites are out of date because updating one is a separate job that belongs to nobody. Here, the times beside each group come from your practice schedule. Publish a meet and it’s on the calendar page, and it comes off when it’s over. Mark an announcement or an event as public and it’s there too.

You write the parts that only you know, like the monthly price, what’s included and who coaches the group. A parent can type their child’s age to see which groups fit.""", shot("site-groups", "Groups page of the sample website, listing each group’s ages, coach, price, practice days and pool"), tone="white"),
  sec("Sections move as people scroll", """A photo can drift, a number can count up, and a quote can arrive one word at a time. Choose one movement for the whole site, give a section its own, or turn it all off. Somebody whose phone is set to reduce motion gets a page that stays still.

This recording is the same home page on a phone. You don’t design a second version for small screens, because every layout already folds to fit one.""", clip("visit"), tone=""),
  raw(f'''<div class="wrap trio"><div><div class="txt"><h2 class="h3">Thank your sponsors</h2><p>Put up their logos with links, and list your sponsor packages with a price and what each one includes.</p></div>{shot("phone-site-sponsors", "Sponsors page on a phone with Bronze, Silver and Gold packages and their prices")}</div>
  <div><div class="txt"><h2 class="h3">Post the bylaws and policies</h2><p>Upload PDFs of up to 15 MB each, and group them under headings like Policies or The board.</p></div>{shot("phone-site-documents", "Documents page on a phone with a code of conduct, a travel policy and bylaws under two headings")}</div>
  <div><div class="txt"><h2 class="h3">Hear from new families</h2><p>You choose what the form asks. Answers go to your club’s email address, and swiro doesn’t keep a copy.</p></div>{shot("phone-site-contact", "Contact page on a phone with boxes for a name, email, phone number and message")}</div></div>''', "sky"),
  sec("Every page gets its own search listing", """swiro writes a title and description for each page from the words on it, and you can type your own. It shows you how the result will look, and lets you pick the picture that appears when someone shares the link. Search engines also get a list of your pages, your questions and answers, and the dates of your meets.

The web address is made from your club’s name. If the club changes its name, the address changes with it and the old one still leads to your site.""", shot("phone-site-search", "Settings for the Groups page in the website editor on a phone, showing how the page will look in search results"), tone="white", flip=True),
  sec("What the editor doesn’t do", more=facts(
   ("Free placement", "Sections stack down the page, so you can’t drag a picture to any spot you like. That’s how a page stays tidy on every phone."),
   ("Your own domain", "The website lives at a swiro address. If your club owns a domain, the company you bought it from can usually forward it there."),
   ("A shop", "It can’t sell anything or take a sponsor’s payment. You can link to the store you use for suits and shirts."),
   ("Copying your old site", "There’s no import from another website. You can paste the words in, and they keep their bold type, lists and links."))),
  faq=[("Does it cost extra?", "No. It’s part of the $179."),
   ("Does it show our swimmers?", "swiro never puts swimmers, their times or their families on the website. Anyone can see a name you type or a photo you upload, so ask the family first."),
   ("Who can change it?", "Admins. Coaches can open the editor and look, but they can’t change anything."),
   ("Can we take it down?", "Yes. Nothing is public until you publish it, and you can take it down later without losing your pages."),
   ("What happens when someone presses Join the team?", f"They send a short request with their name and email, and can’t see anything inside the club until you approve it. Then {link('/features/registration/', 'registration')} picks up from what they’ve already typed."),
   ("Will Google find it?", "Google can read every page you publish, unless you ask it to leave one out. Nobody can promise where you’ll come in the results. It helps to put the address on your social pages and ask your LSC to link to it."),
   ("Can we keep the website we have?", "Yes. You don’t have to publish one in swiro, and your old site can link to swiro for joining and signing in.")],
  related=["/features/registration/", "/features/events/", "/compare/commit-swimming/", "/safety/"], name="Club website",
  close=("Give new families somewhere to look", "Your groups, prices, meets and coaches are on a site in your team’s colors, and swiro keeps the dates right."))

page("/features/phones/", "Swim team software on your phone | swiro",
  "swiro runs in the browser on iPhone, Android, tablets and laptops. Add it to your home screen and it opens like an app. Store apps are on the way.",
  "Works on the phone that’s already in your hand",
  "Open swiro in the browser, add it to your home screen, and it opens full screen from its own icon. iPhone and Android apps are on the way.",
  raw(f'''<div class="wrap trio"><div><div class="txt"><h2 class="h3">Parents start with what’s waiting</h2><p>An overdue bill, a meet to answer, a form to fix. When the list is empty, they’re done.</p></div>{shot("phone-home", "Parent home page on a phone, listing an overdue bill, a meet to answer and a form to fix")}</div>
  <div><div class="txt"><h2 class="h3">Swimmers start with the next meet</h2><p>How many days away it is, their events and the times to beat.</p></div>{shot("phone-swimmer", "Swimmer home page on a phone with a meet in 9 days and the times to beat in three events")}</div>
  <div><div class="txt"><h2 class="h3">Coaches start with practice</h2><p>The set in large type, and roll call a tap away.</p></div>{clip("ondeck")}</div></div>''', "sky"),
  sec("Put it on the home screen", more=steps(
   ("On an iPhone or iPad", "Open swiro in Safari, tap the Share button, then Add to Home Screen."),
   ("On Android", "Open it in Chrome. It usually offers to install itself. If it doesn’t, open the menu and choose Add to Home screen or Install app."),
   ("On a laptop", "Chrome and Edge show an install icon in the address bar. You can also just use it in a tab.")), tone="white"),
  sec("Mobile apps with push notifications are coming", """We’re working on apps for iPhone and Android, and they’ll have push notifications. We don’t have a date yet, and one may be out before the other. The browser version is staying, so a parent can still answer for a meet from a library computer.

Today swiro doesn’t send push notifications, so alerts come by email and in the list inside swiro."""),
  sec("On a bad connection", f"""{link("/features/roll-call/", "Roll call")} keeps working when the signal goes and sends the marks later. Everything else needs a connection, and tells you when it hasn’t got one. swiro doesn’t keep copies of family details or bills on the phone for offline use, because phones get lost.""", tone="sky"),
  sec("Made for the pool", more=facts(
   ("Large buttons", "You can hit them with wet hands."),
   ("Light and dark", "It follows your phone’s setting, which helps at 5:30 in the morning."),
   ("Tablets", "The lane chart and schedule use the whole screen."),
   ("Sign-in", "Your browser or password manager can remember it.")), tone="white"),
  faq=[("Is it as fast as an app?", "For the things you do on deck, you won’t notice a difference. Most of the page is kept on the phone after the first visit."),
   ("Does it use a lot of data?", "No. Once it has loaded, pages are mostly text."),
   ("What phones does it work on?", "Any iPhone or Android phone with an up-to-date browser."),
   ("Will there be an app in the stores?", "Yes, iPhone and Android apps are coming. We don’t have a date yet, so choose swiro for what it does in the browser today.")],
  related=["/for/parents/", "/for/swimmers/", "/features/roll-call/", "/compare/commit-swimming/"], name="Using swiro on a phone",
  close=("Let parents do it from the bleachers", "Parents, swimmers and coaches can all use swiro in a phone’s browser, and iPhone and Android apps are coming."))


def group(title, text, pages, tone):
    rows = "".join(f'<li><a href="{p}"><b>{PAGES[p]["name"]}</b><span>{PAGES[p]["lede"]}</span></a></li>' for p in pages)
    return raw(f'<div class="wrap index"><div class="txt"><h2>{title}</h2><p>{text}</p></div><ul class="next">{rows}</ul></div>', tone)


page("/features/", "Swim club software features, explained in full | swiro",
  "Everything swiro does for a swim club: workouts, lanes, roll call, meet entries, relays, records, dues, autopay, forms, volunteers and your website.",
  "Everything swiro does, by the job you’re doing",
  "Each page goes through one part of the app with real screens, how the odd cases work, and what it doesn’t do.",
  group("Practice", "For whoever is on deck. Write it, give it lanes, take roll, and look back at what the group really swam.", COACH, "white"),
  group("Meets and times", "From the host’s file to the record board, for the person who does entries on their laptop at ten at night.", MEETS, ""),
  group("Money", "For the treasurer, and for the board that asks the treasurer questions.", MONEY, "sky"),
  group("Club and families", "Who’s in the club, what they’ve signed, what they know about, and who’s timing lane 4.", CLUB, "white"),
  faq=[("Is any of this an add-on?", "No. Every part is in the one plan, at $179 a month for the club."),
   ("Do we have to use all of it?", "No. Plenty of it can sit there unused. Clubs usually start with the roster and roll call, then meets, then billing."),
   ("What doesn’t swiro do?", f"It doesn’t send texts, run a fundraising page or connect live to QuickBooks. It isn’t in the app stores yet and doesn’t send push notifications, though mobile apps with both are on the way. The {link('/compare/', 'comparison pages')} say who does.")],
  after=f'<div class="wrap under">{clip("find")}</div>', related=["/pricing/", "/for/", "/compare/"], name="All features",
  close=("All of it comes in one plan", "$179 a month covers every feature here and a login for everyone in the club."))
