# Engineering practices

## Naming and modules
- Use clear names such as `find_one_change_routes`, `label_change_risk` and `get_backup_options`.
- Use `snake_case` for functions and variables(With Spaces), and `PascalCase` for classes such as `Station`(WithOut Spaces) and `TrainLeg`.
- Keep route search and risk rules in their own files, separate from pages and database code.

## Input, permissions and secrets
- Check on the server that both stations exist and differ, the date isn't in the past, and budget and time are positive.
- Travellers don't log in. Only an admin can add or change stations and train data.
- Keep passwords, secret keys and API keys in a `.env` file that is listed in `.gitignore`.

## Interface states
- **Loading:** show that the search is running.
- **Empty:** say no route was found, and suggest changing the date, budget or time limit.
- **Error:** explain what went wrong in plain words and keep what the user typed.
- **Retry:** offer a "Try again" button when a search fails.
- **Missing data:** say "not available" instead of guessing a time, price or seat count.

## Testing
| Requirement | Success | Invalid input | Denied access |
|---|---|---|---|
| Search | Valid trip returns routes | Same start and destination | Not needed |
| Filters | Only routes within limits appear | Negative budget | Not needed |
| Risk label | 45-minute gap is high risk | Departure before arrival is rejected | Not needed |
| Backup plan | Shows next options and cost | No later option is clearly stated | Not needed |
| Train data | Admin can add a train | Missing arrival time | Non-admin is blocked |

Also test changes that cross midnight, and both ends of the 11 pm to 5 am risk window.

## Before committing
- Review the staged changes.
- Make sure you can explain any AI-generated code.
- Check that no secrets are included.

## Verification
Set up the project first (see [README](../README.md)), then run:

| Check | Command |
|---|---|
| Tests | `python manage.py test` |
| Lint | `ruff check .` |
| Django settings | `python manage.py check` |
| Missing migrations | `python manage.py makemigrations --check` |

There is no build step. After changing a page, also look at it in a browser at 360 px wide.

For documents, check that links work, scope matches and nothing contradicts.
