# EmbeddedHub

A repository for learning embedded boards, and through them protocols and apps.

## Layout

- `boards/<platform>/<board>/`: one folder per board. No number prefixes.
- `protocols/<name>.md`: protocols that at least two documented boards have.
- `apps/<name>/`: apps that run on at least two documented boards, with one code folder per platform.
- A protocol only one board has goes in that board's `protocols/`; a single-board app or note goes in its `projects/`.
- When a second board gains a board-specific protocol or app, move it to the top level and update links.
- Cover minor revisions inside the board's folder. Split only when the hardware needs its own setup.
- Start from `templates/`. Create a folder only when there is content for it.

## Content

- Prefer official manufacturer documentation, and say when something is unverified.
- Add only images made by the contributors. Link to vendor documentation instead of copying it.
- Remove chat replies, citation labels, tracking parameters and shop listings from imported notes.
- Check that relative links resolve.
- Draw diagrams in Markdown with Mermaid by default. If Mermaid cannot show something well, explain it in text or a table instead.
