# Instructions for AI agents

## Project
A web app that helps travellers from Bangalore find another way to their destination when the direct train is full. It shows one-change routes with cost, time, risk and a backup plan.

## Read first
1. [Project context](AI_CONTEXT.md)
2. [Requirements](docs/REQUIREMENTS.md)
3. [Progress](docs/PROGRESS.md)
4. [Decisions](docs/DECISIONS.md)
5. [Tech stack](docs/TECH_STACK.md)
6. [Engineering practices](docs/BEST_PRACTICES.md)

## Before editing
- Restate the task and name the requirement IDs it covers.
- Flag missing or contradictory information and ask before guessing.
- Check the current task in `AI_CONTEXT.md`.

## While working
- Make small changes that match the current task.
- Follow the approved tech stack. Ask before adding a library or service.
- Don't build deferred features such as booking, traveller login or bus routes.
- Never invent train timings, fares or seat availability. Label sample data.
- Never describe a route as "safe".
- Validate input and permissions on the server.
- Never put passwords or keys in Git.

## Before finishing
- Test success, invalid input and denied access where relevant.
- Run the real lint, test and build commands once they're configured.
- Report what changed, what was tested and what wasn't.
- Update `docs/PROGRESS.md`, and record significant choices in `docs/DECISIONS.md`.

## Ask first
- Before changing requirements, scope or the tech stack.
- Before deleting files or data.
- Before committing or pushing.