# Tech stack

Status: **approved** by Sidharth on 2026-12-30 (see D08 in [decisions](DECISIONS.md)).

## What the project needs
- A search form and a results page that work on a phone (F01–F10, N03).
- An admin area for stations and trains, closed to everyone else (F11).
- Route and risk rules that are easy to test (F04, F07, N05).
- One person can build, understand and explain it (D06).
- Room to add booking later (B01) without starting again.

## Options compared

| | A. Django | B. FastAPI + React | C. Next.js |
|---|---|---|---|
| Languages | Python, plus HTML and CSS | Python and JavaScript | JavaScript or TypeScript |
| Projects to run | One | Two: server and website | One |
| Admin area (F11) | Built in, with login and permissions | Build it yourself | Build it yourself |
| Database tools | Built in | Add a library | Add a library |
| Form checks on the server | Built in | Built in for data, not for pages | Add a library |
| Very interactive screens | Weakest: pages reload unless JavaScript is added | Strong | Strong |
| Mobile app later | Add an API first | API already exists | Can expose an API |
| Work before the first search page | Least | Most | Medium |

## Recommendation: A. Django
F11 needs an admin area with permissions, and Django includes one. The other options would have us build that before any route search exists. Our pages are a form and a list, so we don't need the extra interactivity of React.

The cost: if the app later needs live maps or instant updates, we would add JavaScript to some pages.

Choose B instead if learning React is a main goal. Choose C if you already know JavaScript better than Python.

## Approved stack

| Part | Choice | Why |
|---|---|---|
| Language | Python 3.13 | Clear syntax for the route and risk rules |
| Framework | Django 5.2 LTS | Long-term support version |
| Pages | Django templates and plain CSS | No separate website project |
| Database | SQLite | A single file with no server to set up; enough for 200 trains |
| Tests | Django's test runner | Already included |
| Lint | Ruff | One tool for style and common mistakes |
| Hosting | Decide later | Not needed until others try the app |

Move from SQLite to PostgreSQL if many people start writing data at once, for example if the app ever stores bookings.

## Effect of booking on this choice
None for B01, which only opens another site. In-app booking would add payments, traveller login and PostgreSQL, all of which Django can support. The hard part is permission from IRCTC, whichever stack we use (see D07).
