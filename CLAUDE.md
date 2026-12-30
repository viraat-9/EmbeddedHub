# EmbeddedHub

A reference repository for embedded boards. Markdown only.

## Layout

- One top-level folder per platform, one folder per board: `jetson/nano-4gb/`. No number prefixes.
- Cover minor revisions inside the board's folder. Split only when the hardware needs its own setup.
- Each board has `README.md`, `specifications.md`, `pinout.md`, `setup.md`, `resources.md` and `projects/`.
- Notes about one particular physical board go in `projects/`, not the reference pages.
- Create a platform or board folder only when there is content for it.

## Content

- Prefer official manufacturer documentation, and say when something is unverified.
- Add only images made by the contributors. Link to vendor documentation instead of copying it.
- Remove chat replies, citation labels, tracking parameters and shop listings from imported notes.
- Check that relative links resolve.
