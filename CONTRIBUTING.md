# Contributing

## Adding a board

Copy [templates/board/](templates/board/) to `boards/<platform>/<board>/` and fill it in. With Claude Code, run `/add-board`.

## Protocols and apps

Put them in `protocols/` or `apps/` when at least two boards have them; otherwise keep them in the board's folder. Start from [templates/protocol.md](templates/protocol.md) or [templates/app.md](templates/app.md).

## Content rules

- Prefer official manufacturer documentation and link to it.
- Say when something is unverified or untested.
- Add only images you made.
- Never commit passwords, Wi-Fi credentials or tokens.
- Check that relative links resolve before committing.
