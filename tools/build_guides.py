"""Build guide.html from the README.md beside it.

Covers protocols/*/, the folders listed in EXTRA, every board folder and the
folders listed in BUNDLES. A board or BUNDLES guide holds the README.md and
then the other pages in the folder.

Usage: python3 tools/build_guides.py          write the HTML files
       python3 tools/build_guides.py --check  fail if any is out of date

Only the Markdown used by the protocol pages is supported. A comment such
as <!-- frame: Start:1, Data:8, Stop:1 --> draws a frame in the HTML.
Simple Mermaid flowcharts and sequence diagrams are redrawn without scripts.
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

EXTRA = (
    "apps/blink",
    "board_communications/01_ethernet/01_peer_ethernet_peer/02_dynamic",
    "board_communications/01_ethernet/02_peer_serial_peer",
)

BOARD_PAGES = ("specifications", "pinout", "setup", "resources")

BUNDLES = {
    "boards/raspberry-pi/pi-5/software": ("operating-systems", "boot"),
    "boards/raspberry-pi/pi-5/hardware": ("accessories", "carrier-boards"),
}

STYLE = """:root{color-scheme:light dark;--line:#8886;--fill:#8881}
body{font:16px/1.6 system-ui,sans-serif;max-width:48rem;margin:2rem auto;
padding:0 1rem}
h2{margin-top:2.5rem;border-bottom:1px solid var(--line)}
pre{background:var(--fill);border:1px solid var(--line);border-radius:6px;
padding:.8rem;overflow-x:auto}
code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.92em}
table{border-collapse:collapse;margin:1rem 0}
th,td{border:1px solid var(--line);padding:.35rem .7rem;text-align:left;
vertical-align:top}
.row,.col{display:flex;gap:.6rem;align-items:center;justify-content:center;
flex-wrap:wrap;margin:.6rem 0}
.col{flex-direction:column}
.box{border:1px solid;border-radius:8px;padding:.4rem 1rem;text-align:center}
.frame{display:flex;flex-wrap:wrap}
.frame div{border:1px solid var(--line);background:#2f7de133;padding:.5rem;
text-align:center;flex:1 1 auto}
.frame small{display:block}
img{max-width:100%;height:auto}"""


def inline(text):
    """Convert inline Markdown to HTML."""
    codes = []

    def keep(match):
        codes.append(html.escape(match[1]))
        return f"\0{len(codes) - 1}\0"

    def link(match):
        url = match[2]
        if "board_communications" in url:
            url = url.replace("README.md", "guide.html")
        return f'<a href="{url}">{match[1]}</a>'

    text = re.sub(r"`([^`]+)`", keep, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)",
                  r'<img src="\2" alt="\1">', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"<i>\1</i>", text)
    return re.sub("\0(\\d+)\0",
                  lambda m: f"<code>{codes[int(m[1])]}</code>", text)


def table(rows):
    """Build a table from a header row followed by body rows."""
    head = "".join(f'<th scope="col">{inline(c)}</th>' for c in rows[0])
    body = "".join(
        "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>"
        for row in rows[1:])
    return f"<table><tr>{head}</tr>{body}</table>"


def frame(spec):
    """Draw a frame from 'Name:size, Name:size'."""
    fields = [item.strip().rsplit(":", 1) for item in spec.split(",")]
    label = ", ".join(f"{name} {size}" for name, size in fields)
    cells = "".join(
        f"<div><b>{html.escape(name)}</b><small>{html.escape(size)}"
        "</small></div>" for name, size in fields)
    return (f'<div class="frame" role="img" aria-label="Frame: '
            f'{html.escape(label)}">{cells}</div>')


def diagram(lines):
    """Redraw a simple Mermaid diagram as boxes or a table of steps."""
    if lines[0].startswith("sequenceDiagram"):
        names, steps = {}, [["Step", "From", "To", "Message"]]
        for line in lines[1:]:
            actor = re.match(r"\s*participant (\w+)(?: as (.+))?", line)
            message = re.match(r"\s*(\w+)-+>>?(\w+):\s*(.+)", line)
            if actor:
                names[actor[1]] = actor[2] or actor[1]
            elif message:
                sender = names.get(message[1], message[1])
                receiver = names.get(message[2], message[2])
                steps.append([str(len(steps)), sender, receiver, message[3]])
        return table(steps)

    labels, edges = {}, []
    node = r'(\w+)(?:\["?(.*?)"?\])?'
    for line in lines[1:]:
        match = re.match(
            rf"\s*{node}\s*(<-->|-->|---)(?:\|(.*?)\|)?\s*{node}\s*$", line)
        if not match:
            raise ValueError(f"unsupported diagram line: {line}")
        a, a_text, arrow, note, b, b_text = match.groups()
        for key, text in ((a, a_text), (b, b_text)):
            if text:
                labels[key] = text
        edges.append((a, arrow, note, b))

    def box(key):
        parts = labels.get(key, key).split("<br/>")
        return f'<div class="box">{"<br>".join(map(html.escape, parts))}</div>'

    def link(arrow, note, down):
        symbol = {"-->": "&rarr;", "<-->": "&harr;", "---": "&mdash;"}[arrow]
        if down and arrow == "-->":
            symbol = "&darr;"
        return f"<span>{symbol} {html.escape(note or '')}</span>"

    words = "; ".join(f"{labels.get(a, a)} to {labels.get(b, b)}"
                      for a, _, _, b in edges).replace("<br/>", " ")
    attributes = f'role="img" aria-label="{html.escape(words)}"'
    down = lines[0].split()[-1] in ("TB", "TD")
    if all(edges[i][3] == edges[i + 1][0] for i in range(len(edges) - 1)):
        parts = [box(edges[0][0])]
        for _, arrow, note, b in edges:
            parts += [link(arrow, note, down), box(b)]
        kind = "col" if down else "row"
        return f'<div class="{kind}" {attributes}>{"".join(parts)}</div>'
    rows = "".join(
        f'<div class="row">{box(a)}{link(arrow, note, False)}{box(b)}</div>'
        for a, arrow, note, b in edges)
    return f"<div {attributes}>{rows}</div>"


def convert(lines):
    """Convert a list of Markdown lines to HTML."""
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
        elif stripped.startswith("<!-- frame:"):
            out.append(frame(stripped[len("<!-- frame:"):-3].strip()))
            i += 1
        elif stripped.startswith("```"):
            indent = len(line) - len(line.lstrip())
            end = i + 1
            while lines[end].strip() != "```":
                end += 1
            body = [x[indent:] for x in lines[i + 1:end]]
            if stripped == "```mermaid":
                out.append(diagram(body))
            else:
                code = html.escape("\n".join(body))
                out.append(f"<pre><code>{code}</code></pre>")
            i = end + 1
        elif stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            title = inline(stripped[level:].strip())
            out.append(f"<h{level}>{title}</h{level}>")
            i += 1
        elif stripped.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = lines[i].strip("|").split("|")
                rows.append([c.strip() for c in cells])
                i += 1
            out.append(table(rows[:1] + rows[2:]))
        elif stripped.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
        elif re.match(r"\d\. ", line):
            end = i + 1
            while end < len(lines) and (
                    not lines[end] or lines[end].startswith("   ")):
                end += 1
            rest = convert([x[3:] for x in lines[i + 1:end]])
            out.append(f'<ol start="{line[0]}"><li>{inline(line[3:])}'
                       f"{rest}</li></ol>")
            i = end
        elif stripped.startswith(("<details>", "</details>")):
            out.append(stripped)
            i += 1
        else:
            out.append(f"<p>{inline(stripped)}</p>")
            i += 1
    return "\n".join(out)


def anchor(title):
    """Return the GitHub style anchor for a heading."""
    words = re.sub(r"<[^>]+>", "", title).lower()
    return re.sub(r"[^\w\- ]", "", html.unescape(words)).replace(" ", "-")


def bundle(body, pages):
    """Add heading anchors and point links between pages at them."""
    seen = {}

    def heading(match):
        key = anchor(match[2])
        count = seen.get(key, 0)
        seen[key] = count + 1
        key = f"{key}-{count}" if count else key
        return f'<h{match[1]} id="{key}">{match[2]}</h{match[1]}>'

    body = re.sub(r"<h([1-6])>(.*?)</h\1>", heading, body)
    for name, title in pages.items():
        body = body.replace(f"<code>{name}.md</code>", f"{name}.md")
        body = re.sub(rf'href="{name}\.md(#[^"]*)?"',
                      lambda m: f'href="{m[1] or "#" + title}"', body)
    return body


def demote(page):
    """Push each heading down a level, leaving code blocks alone."""
    lines, fenced = page.split("\n"), False
    for i, line in enumerate(lines):
        if line.strip().startswith("```"):
            fenced = not fenced
        elif not fenced and line.startswith("#"):
            lines[i] = "#" + line
    return "\n".join(lines)


def build(readme, names=()):
    """Return the HTML page for one README.md and any pages bundled in."""
    text = readme.read_text()
    title = text.split("\n", 1)[0].lstrip("# ")
    text = text.replace("`README.md` (this page)", "[README.md](README.md)")
    text = text.replace("| [guide.html](guide.html) |",
                        "| `guide.html` (this page) |")
    pages = {}
    for name in names:
        page = readme.with_name(f"{name}.md").read_text()
        pages[name] = anchor(page.split("\n", 1)[0].lstrip("# "))
        text += "\n" + demote(page)
    body = convert(text.split("\n"))
    if names:
        body = bundle(body, pages)
    suffix = "" if names else " from the basics"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}{suffix}</title>
<style>
{STYLE}
</style>
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""


def board_jobs():
    """Return each board README with its pages, template pages first."""
    jobs = []
    for readme in sorted(ROOT.glob("boards/*/*/README.md")):
        names = [p.stem for p in readme.parent.glob("*.md")
                 if p.name != "README.md"]
        last = len(BOARD_PAGES)
        names.sort(key=lambda n: (
            BOARD_PAGES.index(n) if n in BOARD_PAGES else last, n))
        jobs.append((readme, names))
    return jobs


def main():
    """Write or check every generated guide."""
    check = "--check" in sys.argv[1:]
    stale = []
    readmes = sorted(ROOT.glob("protocols/*/README.md"))
    readmes += [ROOT / folder / "README.md" for folder in EXTRA]
    jobs = [(readme, ()) for readme in readmes]
    jobs += [(ROOT / folder / "README.md", names)
             for folder, names in BUNDLES.items()]
    jobs += board_jobs()
    for readme, names in jobs:
        target = readme.with_name("guide.html")
        page = build(readme, names)
        if not check:
            target.write_text(page)
        elif not target.exists() or target.read_text() != page:
            stale.append(str(target.relative_to(ROOT)))
    if stale:
        sys.exit("out of date: " + ", ".join(stale))


if __name__ == "__main__":
    main()
