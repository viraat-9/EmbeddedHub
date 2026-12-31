# EmbeddedHub

A repository for learning embedded boards, and through them protocols and apps.

## Layout

- `boards/<platform>/<board>/`: one folder per board. No number prefixes.
- `protocols/<name>.md`, or `protocols/<name>/` with a `README.md`: protocols that at least two documented boards have.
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
- Draw diagrams in Markdown with Mermaid by default. If Mermaid cannot show something well, draw it in an HTML page, or explain it in text or a table.
- Explain protocols from the basics (frames included) for complete beginners, with Raspberry Pi for examples and small exercises at the end. Keep a full Markdown copy and a full HTML copy, as in `protocols/ethernet/`.
