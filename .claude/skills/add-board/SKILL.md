---
name: add-board
description: Add documentation for a new hardware board to EmbeddedHub from the board template, or import existing notes about one. Use when asked to add, document or import a board, such as a Raspberry Pi, ESP32, Arduino, BeagleBone or Jetson.
---

# Add a board

Follow `CLAUDE.md` for layout and content rules.

1. **Identify the board:** platform, model and revision. Ask if unclear. A minor revision of a documented board goes in its existing folder.
2. **Gather sources:** the user's notes and the manufacturer's documentation. Do not fill in specifications from memory.
3. **Copy the template:** `templates/board/` to `boards/<platform>/<board>/`, in lowercase with hyphens. Fill every placeholder, and delete sections and folders that do not apply. Keep the "Files in this folder" table listing every page. After editing any board page, run `python3 tools/build_guides.py` to write its `guide.html`, and never edit that file by hand.
   If the board needs more pages than the template has, group them in `software/` (systems, boot) and `hardware/` (accessories, carrier boards). Give each folder a `README.md` with a "Files in this folder" table, add the folder and its pages to `BUNDLES` in `tools/build_guides.py`, run `python3 tools/build_guides.py` and link both folders from the board README. `boards/raspberry-pi/pi-5/` is the example.
4. **Sort protocols:** for each one the board has:
   - `protocols/<name>/` exists: add the board to its table and link it.
   - Another board has it too: create the shared folder `protocols/<name>/` from `templates/protocol/` and link both boards. Follow the CLAUDE.md topic-folder rules: explain it from the basics with a frame and exercises, the hardware needed, drivers and software, and specification links you have checked, put code in `examples/`, list every file in the README, and add a row to `protocols/README.md`.
   - Only this board has it: keep it in the board's `protocols/`.
   - After editing anything in `protocols/`, run `python3 tools/build_guides.py` to regenerate `guide.html`. Never edit a protocol `guide.html` by hand.
5. **Sort apps the same way,** using `apps/`, `templates/app.md` and the board's `projects/`. A shared app needs a "Files in this folder" table, and its folder added to `EXTRA` in `tools/build_guides.py`.
6. **Clean imported notes,** report contradictions to the user, and leave the originals untouched.
7. **Images:** copy only those the user confirms they or a contributor made. Put them in an `assets/` folder beside the page that shows them, such as `boards/<platform>/<board>/assets/ports.svg`.
8. **Update the root `README.md`:** the structure tree, board links and platform table.
9. **Check links and leftover placeholders** from the repository root:

```bash
python3 -I - <<'PY'
import re, pathlib
for f in pathlib.Path('.').rglob('*.md'):
    if f.parts[0] in ('templates', '.claude'):
        continue
    text = re.sub(r'```.*?```', '', f.read_text(), flags=re.S)
    for link in re.findall(r'\]\(([^)]+)\)', text):
        if not link.startswith(('http', '#')) and not (f.parent / link.split('#')[0]).exists():
            print('broken:', f, link)
    for line in text.splitlines():
        if re.search(r'<[A-Z][^>]*>', line):
            print('placeholder:', f, line.strip())
PY
```

10. **Keep this skill current:** if the work changed a layout or writing convention, update this file, `templates/`, `CLAUDE.md` and `CONTRIBUTING.md` with it.
11. **Report** what was added, what is unverified and which images were left out.
