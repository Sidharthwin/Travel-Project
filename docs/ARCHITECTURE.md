# Architecture

Status: the search page for F01 is built. Route finding (F03, F04) is not, so a valid search can't show routes yet. Other parts will be added as we reach them.

## Scope
**Covered here:** the search page, its checks and its messages (F01), on a phone (N03), with clear failures (N06) and no traveller accounts (N07).

**Not covered yet**
- Budget and time limits (F02).
- Finding and showing routes (F03–F10). This document only reserves the place where they appear.
- The admin area (F11) and the database design.

## Approach
Django builds each page on the server and sends finished HTML, styled with plain CSS (see D08 in [decisions](DECISIONS.md)).

| Option | Benefit | Cost |
|---|---|---|
| **Django pages (chosen)** | One project, with form checks and an admin area included | The page reloads on each search |
| Separate React app | Smoother screens | A second project, an API and a hand-built admin area |

## How a search works

```text
Browser: traveller picks a destination and date
   |
   |  GET /search/?destination=<station code>&date=YYYY-MM-DD
   v
Django page code: check the form
   |
   |-- not valid --> same form with field errors; no search runs
   |
   |-- valid ------> route search (separate file, F03 and F04)
                        |
                        v
                     results area: routes, "no route found" or "search failed"
```

## Pages

| Address | Shows |
|---|---|
| `/` | The search form, with no errors |
| `/search/` | The form, still filled in, with the results or a message below |

```text
Find another way from Bangalore
Destination  [ Choose a station  v ]
Travel date  [ dd/mm/yyyy          ]
[ Search ]
-----------------------------------
Results, or a message
```

The destination and date are in the web address, so refresh, back and sharing a link all work. An old link whose date has passed shows the past-date error.

## Parts

| Part | Job | Must not do |
|---|---|---|
| Form | Define the two fields and check them | Search for routes |
| Page code (view) | Read the form, call the route search, choose the message | Contain route or risk rules |
| Templates | Display the form, results and messages | Make decisions about routes |
| CSS | Lay out one column that fits 360 px and wider | |
| Small script | Show "Searching…" and disable the button after a search starts | Be needed for the search to work |
| Route search | Take a destination and date, return routes | Know about pages or HTML |

All of these are in the `trips` folder: `forms.py`, `views.py`, `templates/trips/search.html`, `static/trips/search.css`, `static/trips/search.js` and `route_search.py`. The station list is `Station` in `models.py`. If a page fails for any other reason, `templates/500.html` in the project folder is shown.

## Checks
The server makes every check, even if the browser has already made it.

| Problem | Message beside the field |
|---|---|
| No destination | Choose a destination. |
| Destination not in our data | Choose a destination from the list. |
| Destination is Bangalore | Choose a destination other than Bangalore. |
| No date | Enter a travel date. |
| Not a real date | Enter a valid date. |
| Date in the past | Choose today or a later date. |

- The destination list contains only stations in our data, and leaves out Bangalore.
- "Today" means today in India (`Asia/Kolkata`), wherever the server is.
- After an error, the form keeps what the traveller entered. The exceptions are a station that isn't in the list and a date that isn't real, because the browser can't display them.

## Messages

| State | What the traveller sees |
|---|---|
| Searching | "Searching…" and a disabled button |
| Results | The routes (designed with F03 and F04) |
| No route | "No route found. Try another date." |
| Search failed | "Something went wrong with the search." and a "Try again" button that repeats the same search |
| No stations in our data | "No destinations are available yet." and no Search button |

Until F03 and F04 are built, a valid search says "Route search isn't available yet." It must not say "No route found", because no search has run.

## Accessibility and privacy
- Every field has a visible label, and each error is linked to its field for screen readers.
- Errors use words, not colour alone.
- Searches aren't saved. Web addresses can appear in server logs, so logging must be set up not to link a search to a person (N07).

## Tests for F01
- A valid destination and date starts one search with those values.
- Each problem in the checks table shows its message, keeps the input and runs no search.
- Today is accepted and yesterday is rejected, including just after midnight in India.
- No route, a failed search and an empty station list each show their message.
- The search works with JavaScript turned off.
- At 360 px wide there is no sideways scrolling, and every field and button works.
- Denied access: not needed, because anyone can search.

## Still open
- Where can we get fares and seat status? The timetable source and first destination are settled (see D09 in [decisions](DECISIONS.md)).
