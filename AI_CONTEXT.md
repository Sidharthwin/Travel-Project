# Project context
- Users and problem: Travellers who find the direct train full don't know another way to reach their destination, or fear getting stuck if they change trains.
- First release: Enter a destination, date and budget from Bangalore, then compare one-change train routes with their cost, travel time, risk label and backup plan.
- Approved technologies: Python, Django, Django templates with plain CSS, and SQLite (see [tech stack](docs/TECH_STACK.md) and [decisions](docs/DECISIONS.md)).
- Current task: The F01 search page is built (see [architecture](docs/ARCHITECTURE.md)). Next, design route finding (F03, F04) and the train data it needs.
- Out of scope: Booking and payments, traveller login, live seat and delay data, bus and cab legs, more than one train change, a separate mobile app.
- Timetable source: Trains at a Glance 2026, entered by hand, starting with Rameswaram (D09 in [decisions](docs/DECISIONS.md)).
- Open question: Where can we get fares and seat status that we're allowed to use?

Read [progress](docs/PROGRESS.md) and [requirements](docs/REQUIREMENTS.md). Before editing, restate the task and flag missing information. Refresh this brief when priorities change.
