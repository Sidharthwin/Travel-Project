# Requirements

## Problem
Travellers who find the direct train full may not know another safe way to reach their destination.

**Observed (my own trip)**
- I wanted to go to Rameshwaram, couldn't find tickets and went to Chikmagalur instead.
- I checked direct trains on IRCTC and Goibibo.
- I didn't know which trains to combine and feared missing the second one.
- Other transport was expensive, and I had limited time.

**Assumptions to test**
- Many travellers, holiday or regular, have the same problem.
- They would change trains if they understood the risk and had a backup.
- Existing apps don't handle this well.
- How often it happens is not yet known.

## Functional requirements

### F01 — Search for a trip
- As a traveller, I want to enter a destination and date so that I can find ways to get there from Bangalore.
- Given the search page, when I submit a valid destination and date, then I see matching routes.
- Failure case: a missing destination or past date shows a field error and runs no search.

### F02 — Set limits
- As a traveller, I want to set a budget and maximum travel time so that routes suit me.
- Given the search form, when I enter limits, then the search uses them.
- Failure case: a zero or negative value shows a field error.

### F03 — See direct trains
- As a traveller, I want to see direct trains so that I know whether I need to change.
- Given a direct train exists, when I search, then I see its timing, fare and seat status if available.
- Failure case: unknown seat status shows "Check on IRCTC".

### F04 — Find one-change routes
- As a traveller, I want one-change routes so that I have another way to get there.
- Given two connecting trains, when I search, then the route is shown with its changing station.
- Failure case: a second train leaving before the first arrives is never offered.

### F05 — Filter routes
- As a traveller, I want to filter by budget and time so that I only see usable routes.
- Given search results, when I apply limits, then only routes within them remain.
- Failure case: if none match, a message suggests raising a limit or changing the date.

### F06 — See cost and time
- As a traveller, I want each route's totals so that I can compare.
- Given a route, when it is shown, then it lists total fare, duration and waiting time.
- Failure case: a missing fare shows "not available", not zero.

### F07 — See connection risk
- As a traveller, I want a risk label with reasons so that I can decide whether to change.
- Given a change with a gap under 1 hour or falling between 11 pm and 5 am, when it is shown, then it is labelled high risk with the reason. Others are labelled lower risk, never "safe".
- Failure case: missing timing shows "risk unknown".

### F08 — See a backup plan
- As a traveller, I want to know my options if I miss the second train so that I'm not stuck.
- Given a one-change route, when I open it, then I see later trains from the changing station and their fares.
- Failure case: if there are none, the route says so clearly.

### F09 — Sort routes
- As a traveller, I want to sort by risk, time or cost so that my priority comes first.
- Given several routes, when I choose a sort order, then the list reorders.
- Failure case: routes with unknown values appear last.

### F10 — Know how current data is
- As a traveller, I want the last-checked date so that I know how far to trust a route.
- Given any result, when it is shown, then it has a checked date and a sample-data label if relevant.
- Failure case: with no date, it shows "not verified".

### F11 — Manage train data
- As an admin, I want to add and change stations and trains so that routes can be updated without code.
- Given I am signed in as admin, when I save valid data, then searches use it.
- Failure case: missing fields are rejected, and anyone who isn't an admin is refused.

## Non-functional requirements

### N01 — Performance
- Target: 95% of searches finish within 5 seconds.
- Workload: up to 200 trains and 10 users at once.
- Measure: run a load test.

### N02 — Usability
- Target: 4 of 5 first-time users find a route in under 1 minute.
- Workload: one search each, on a phone.
- Measure: watch and time them.

### N03 — Mobile support
- Target: no sideways scrolling, and all buttons and fields work.
- Workload: screens 360 px wide and larger.
- Measure: test the search and results pages on a phone.

### N04 — Accuracy
- Target: all sample timings match the official timetable on the checked date.
- Workload: every train in the sample data.
- Measure: compare each entry with the timetable.

### N05 — Honesty
- Target: no route is called "safe", and an unknown seat is never shown as available.
- Workload: all results, including those with missing data.
- Measure: automated tests and a check of the wording.

### N06 — Reliability
- Target: missing data, no route and errors each show a clear message without crashing.
- Workload: every failure case from F01 to F11.
- Measure: automated tests.

### N07 — Privacy
- Target: no traveller accounts, and searches aren't linked to a person.
- Workload: all searches.
- Measure: check what the app stores and logs.

### N08 — Maintainability
- Target: an admin can add a route without changing code.
- Workload: one new station and train.
- Measure: add them, then search for the route.

### N09 — Data use
- Target: every data source permits our use.
- Workload: all train data.
- Measure: record each source and its terms.

## Access
- Anyone can search and view routes.
- Only an admin can add, change or delete data.
- Test: try each change while signed out and as a non-admin.

## Scope
**Required for v1:** F01–F11, starting from Bangalore, a few destinations and one train change.

**Deferred**
- Booking and payments: the first problem is finding a route.
- Traveller login: no v1 feature needs it.
- Live seat and delay data: no source found yet.
- Bus and cab legs, and boarding from another station: needs more data.
- More than one change: harder to build and riskier to travel.
- Seat alerts, station information, journey sharing and similar destinations: add after the core works.