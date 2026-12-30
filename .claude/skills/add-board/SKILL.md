---
name: add-board
description: Add documentation for a new hardware board to EmbeddedHub, or import existing notes about one. Use when asked to add, document or import a board, such as a Raspberry Pi, ESP32, Arduino, BeagleBone or Jetson.
---

# Add a board

Follow the conventions in `CLAUDE.md`. Use `jetson/nano-4gb/` as the example.

1. **Identify the board:** platform, model and revision. Ask if unclear. A minor revision of a documented board goes in its existing folder.
2. **Gather sources:** the user's notes and the manufacturer's documentation. Do not fill in specifications from memory.
3. **Create `<platform>/<board>/`** in lowercase with hyphens, containing:
   - `README.md`: overview, table of pages, revision differences
   - `specifications.md`: processor, memory, connectors, power, peripherals
   - `pinout.md`: headers, pin tables, logic voltage, wiring warnings
   - `setup.md`: power, OS or toolchain, first run, networking, diagnostics
   - `resources.md`: official documentation and downloads
   - `projects/`: add only when there is content, such as a bring-up log
4. **Clean imported notes:** remove chat replies, citation labels, tracking parameters and shop listings. Report contradictions to the user instead of choosing silently. Leave the original files untouched.
5. **Images:** copy only those the user confirms they or a contributor made.
6. **Update the root `README.md`:** the structure tree, the board links and the platform table.
7. **Check links:** run this from the repository root.

```bash
python3 -I - <<'PY'
import re, pathlib
for f in pathlib.Path('.').rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', f.read_text()):
        if not link.startswith(('http', '#')) and not (f.parent / link.split('#')[0]).exists():
            print('broken:', f, link)
PY
```

8. **Report** what was added, what is unverified and which images were left out.
