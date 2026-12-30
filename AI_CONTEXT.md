# Project context
- Users and problem: Travellers who find the direct train full don't know another way to reach their destination, or fear getting stuck if they change trains.
- First release: Enter a destination, date and budget from Bangalore, then compare one-change train routes with their cost, travel time, risk label and backup plan.
- Approved technologies: Python, Django, Django templates with plain CSS, and SQLite (see [tech stack](docs/TECH_STACK.md) and [decisions](docs/DECISIONS.md)).
- Current task: The F01 search page is built (see [architecture](docs/ARCHITECTURE.md)). Next, agree a train data source before starting route finding (F03, F04).
- Out of scope: Booking and payments, traveller login, live seat and delay data, bus and cab legs, more than one train change, a separate mobile app.
- Open question: Which source of train timetable and seat data are we allowed to use?

Read [progress](docs/PROGRESS.md) and [requirements](docs/REQUIREMENTS.md). Before editing, restate the task and flag missing information. Refresh this brief when priorities change.
