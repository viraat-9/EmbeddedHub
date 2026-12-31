# EmbeddedHub

A repository for learning embedded boards, and through them protocols and apps.

## Layout

- `boards/<platform>/<board>/`: one folder per board. No number prefixes.
- `protocols/<name>/`: protocols that at least two documented boards have.
- `apps/<name>/`: apps that run on at least two documented boards, with one code folder per platform.
- A protocol only one board has goes in that board's `protocols/`; a single-board app or note goes in its `projects/`.
- When a second board gains a board-specific protocol or app, move it to the top level and update links.
- Cover minor revisions inside the board's folder. Split only when the hardware needs its own setup.
- When a board's pages pile up, group them in `software/` (systems, boot) and `hardware/` (accessories, carrier boards) topic folders. Keep the template pages at the top of the board folder.
- Start from `templates/`. Create a folder only when there is content for it.

## Content

- Prefer official manufacturer documentation, and say when something is unverified.
- Add only images made by the contributors. Link to vendor documentation instead of copying it.
- Keep image files in an `assets/` folder beside the page that shows them.
- When a change alters how the repository is organised or written, update `.claude/skills/`, `templates/`, this file and `CONTRIBUTING.md` in the same commit.
- Remove chat replies, citation labels, tracking parameters and shop listings from imported notes.
- Check that relative links resolve.
- Keep the root `README.md` current when boards, protocols, apps or folders change, and add new abbreviations to its table.
- Draw diagrams in Markdown with Mermaid by default. If Mermaid cannot show something well, draw it as an SVG image (it shows in Markdown) or in an HTML page, or explain it in text or a table.
- Explain protocols from the basics (frames included) for complete beginners, with Raspberry Pi for examples and small exercises at the end. Include the hardware needed, drivers and software, and links to the specification publisher. Keep a full Markdown copy and a full HTML copy, as in `protocols/ethernet/`.

## Topic folders

A topic with more than one file gets its own folder:

```text
<topic>/
├── README.md    entry point, with a "Files in this folder" table
├── guide.html   the same content for a browser
└── examples/    code the README refers to
```

- Every file is linked from the `README.md`, and `guide.html` links back to it.
- In `protocols/`, in board folders, and in the folders listed in `EXTRA` or `BUNDLES` in `tools/build_guides.py`, `guide.html` is generated: edit `README.md`, then run `python3 tools/build_guides.py`. Elsewhere, change both together.

## Standards

- Markdown: one `#` title, no skipped heading levels, a language on every code fence, relative links.
- HTML: valid HTML5 with `lang`, `charset`, `viewport`, `<title>` and `<main>`, `<th scope>` on table headers, a text label on every drawing, no external assets.
- Python: PEP 8, with a docstring saying what the script does and how to run it.
- Arduino: the Arduino style used in `apps/blink/`.
