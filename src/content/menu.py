"""The top menu, the footer and the old addresses."""
COACH = ["/features/workouts/", "/features/training-reports/", "/features/season-plans/", "/features/lanes/", "/features/roll-call/", "/features/coaching-staff/", "/features/check-ins/"]
MEETS = ["/features/meet-entries/", "/features/relays/", "/features/times/", "/features/records/"]
MONEY = ["/features/billing/", "/features/autopay/", "/features/finance-reports/"]
CLUB = ["/features/registration/", "/features/members/", "/features/communication/", "/features/calendar/", "/features/volunteers/", "/features/events/", "/features/club-page/", "/features/phones/"]
FOR = ["/for/coaches/", "/for/meet-entry/", "/for/treasurers/", "/for/boards/", "/for/parents/", "/for/swimmers/"]
TOOLS = ["/tools/swim-time-converter/", "/tools/pace-calculator/", "/tools/workout-calculator/", "/tools/meet-file-viewer/", "/tools/relay-calculator/", "/tools/dues-calculator/"]
GUIDES = ["/guides/meet-file-types/", "/guides/meet-entry-checklist/", "/guides/age-up-date/", "/guides/workout-shorthand/", "/guides/training-zones/", "/guides/lane-planning/",
          "/guides/setting-dues/", "/guides/volunteer-hours/", "/guides/switching-software/"]
COMPARE = ["/compare/commit-swimming/", "/compare/teamunify/", "/compare/sportsengine-motion/", "/compare/swimtopia/", "/compare/spreadsheets/"]

MENU = [
    ("Features", "/features/", [("Practice", COACH), ("Meets and times", MEETS), ("Money", MONEY), ("Club and families", CLUB)]),
    ("Who it’s for", "/for/", [("", FOR)]),
    ("Free tools", "/tools/", [("", TOOLS)]),
    ("Guides", "/guides/", [("", GUIDES)]),
    ("Compare", "/compare/", [("", COMPARE)]),
    ("Pricing", "/pricing/", []),
    ("Newsroom", "/newsroom/", []),
]
FOOT = [("Practice", COACH), ("Meets and money", MEETS + MONEY), ("Club and families", CLUB), ("Who it’s for", FOR), ("Free tools", TOOLS), ("Guides", GUIDES),
        ("Compare", COMPARE), ("swiro", ["/pricing/", "/switching/", "/safety/", "/newsroom/", "/privacy/", "/waitlist/"])]

# Addresses the earlier site used.
MOVED = {"/coaches.html": "/for/coaches/", "/meets.html": "/features/meet-entries/", "/billing.html": "/features/billing/", "/families.html": "/for/parents/",
         "/pricing.html": "/pricing/", "/switch.html": "/switching/", "/safety.html": "/safety/", "/registration.html": "/features/registration/",
         "/communication.html": "/features/communication/", "/volunteers.html": "/features/volunteers/", "/website.html": "/features/club-page/",
         "/performance.html": "/features/times/", "/season.html": "/features/season-plans/", "/people.html": "/for/", "/faq.html": "/pricing/",
         "/waitlist.html": "/waitlist/", "/walkthrough/": "/waitlist/", "/blog/": "/newsroom/", "/index.html": "/", "/src/*": "/", "/README.md": "/"}
