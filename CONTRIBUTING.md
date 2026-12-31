# Contributing

## Adding a board

Copy [templates/board/](templates/board/) to `boards/<platform>/<board>/` and fill it in, then run `python3 tools/build_guides.py` to write its `guide.html`. With Claude Code, run `/add-board`.

## Protocols and apps

Put them in `protocols/` or `apps/` when at least two boards have them; otherwise keep them in the board's folder. Start from [templates/protocol/README.md](templates/protocol/README.md) or [templates/app.md](templates/app.md).

## Content rules

- Prefer official manufacturer documentation and link to it.
- Say when something is unverified or untested.
- Add only images you made, and keep them in an `assets/` folder beside the page that shows them.
- Never commit passwords, Wi-Fi credentials or tokens.
- Check that relative links resolve before committing.
