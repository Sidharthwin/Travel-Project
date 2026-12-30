# Decision log

## D01 — Solve the "direct train is full" problem
- Date and owner: 2026-12-23, Sidharth Mishra
- Status: accepted
- Context: When a direct train is full, travellers may not know another way to get there. I wanted to visit Rameshwaram and went to Chikmagalur instead.
- Alternatives: Direct-train search only; general trip planner
- Choice and reason: Help any traveller, on holiday or a regular trip, find another way. I checked IRCTC and Goibibo for direct trains and was afraid of missing a connection.
- Consequences: A clear problem to solve, but so far the evidence is only my own experience.
- Revisit when: Other travellers say they solve this easily, or an existing app already does it well.

## D02 — Keep the first version small
- Date and owner: 2026-12-23, Sidharth Mishra
- Status: proposed
- Context: Covering every route and transport type is hard to finish.
- Alternatives: All cities; several changes; bus and cab legs
- Choice and reason: Start from Bangalore, with a few destinations and one train change.
- Consequences: Easier to build and test, but it misses many journeys.
- Revisit when: The test routes give correct results.

## D03 — No ticket booking
- Date and owner: 2026-12-23, Sidharth Mishra
- Status: proposed
- Context: The problem is finding a route.
- Alternatives: Book tickets inside the app
- Choice and reason: Show the route and let the traveller book elsewhere.
- Consequences: Much less to build, but the traveller has to switch apps.
- Revisit when: Real users find switching a serious obstacle.

## D04 — Show risk and a backup plan
- Date and owner: 2026-12-23, Sidharth Mishra
- Status: proposed
- Context: I was afraid of getting stuck, losing money and time, getting lost or coming to harm.
- Alternatives: Rank only by price or travel time
- Choice and reason: Label the risk of each change, explain why, and show what to do if the second train is missed.
- Consequences: Addresses the fear, but the risk rules need testing and can't guarantee safety.
- Revisit when: Traveller feedback or delay data shows the labels are wrong.

## D05 — Use sample data if live data isn't available
- Date and owner: 2026-12-23, Sidharth Mishra
- Status: proposed
- Context: No source for live seat availability has been found yet.
- Alternatives: Wait for live data before building
- Choice and reason: Label sample data clearly and ask travellers to check seats before booking.
- Consequences: Building can start, but results are less useful for real travel.
- Revisit when: A data source we're allowed to use is found.

## D06 — Build as a learning project first
- Date and owner: 2026-12-23, Sidharth Mishra
- Status: proposed
- Context: Wrong information could leave a traveller stranded.
- Alternatives: Aim for real users from the start
- Choice and reason: Build a portfolio project and test it before anyone depends on it.
- Consequences: Lower risk, but fewer real users at first.
- Revisit when: Route results match official timetables and real running times.

## D08 — Use Django for the whole app
- Date and owner: 2026-12-30, Sidharth Mishra
- Status: accepted
- Context: The app needs a search form, a results page and an admin area, built by one person.
- Alternatives: FastAPI with React; Next.js (compared in [tech stack](TECH_STACK.md))
- Choice and reason: Python, Django, Django templates with plain CSS, and SQLite. It is one project, and form checks and an admin area are included.
- Consequences: Less to build before the first search page, but pages reload on each search.
- Revisit when: The app needs live maps, instant updates or a mobile app.
