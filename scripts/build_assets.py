"""Generate the profile's SVG assets (maze banner + project cards) in dark and light themes.

Run from the repo root:  python scripts/build_assets.py
Everything is plain SVG with SMIL animation, so it survives GitHub's image proxy
(no scripts, no external fonts, no network requests).
"""

from __future__ import annotations

import random
import textwrap
from collections import deque
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace"

THEMES = {
    "dark": {
        "bg": "#0b0f14",
        "bar": "#11161d",
        "border": "#243040",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "accent": "#38e8a0",
        "path": "#7aa2f7",
        "chip_bg": "#0f2a20",
        "flood": "80% 62%",
        "rock": "#2a3949",
        "wall": "#dbe7f3",
        "route": "#ffb86b",
        "goal": "#ff7ab2",
    },
    "light": {
        "bg": "#ffffff",
        "bar": "#f6f8fa",
        "border": "#d0d7de",
        "text": "#1f2328",
        "muted": "#57606a",
        "accent": "#0a7f50",
        "path": "#3a5ccc",
        "chip_bg": "#e6f6ee",
        "flood": "75% 48%",
        "rock": "#d5dce4",
        "wall": "#24292f",
        "route": "#c25a00",
        "goal": "#d6337c",
    },
}


def x(s: str) -> str:
    return escape(s, quote=True)


# ---------------------------------------------------------------- hero

HERO_SESSION = [
    ("whoami", "ashvathram b · cse @ sastra '27 · ml models + the systems around them"),
    ("focus", "vision for solar faults · rl for legged robots · rag on postgres"),
    ("status", "open to swe & ml internships"),
]

FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
}
COLS, ROWS = 80, 17
Cell = tuple[int, int]


def search(walls: set[Cell], start: Cell, goal: Cell) -> tuple[dict[Cell, int], list[Cell]]:
    """Breadth-first search. Returns each reached cell's distance, and the shortest route."""
    dist, came, queue = {start: 0}, {}, deque([start])
    while queue:
        c = queue.popleft()
        if c == goal:
            break
        for dx, dy in ((1, 0), (0, 1), (0, -1), (-1, 0)):
            n = (c[0] + dx, c[1] + dy)
            if 0 <= n[0] < COLS and 0 <= n[1] < ROWS and n not in walls and n not in dist:
                dist[n], came[n] = dist[c] + 1, c
                queue.append(n)
    assert goal in dist, "the maze has no route"
    path = [goal]
    while path[-1] != start:
        path.append(came[path[-1]])
    return dist, path[::-1]


def hero(t: dict) -> str:
    """The maze from my portfolio, playing itself: every route shown is a real search."""
    w, h, top, p, total, flood_s = 860, 322, 36, 10.75, 19.0, 3.0
    letters = {
        (11 + i * 6 + cx, 5 + cy)
        for i, ch in enumerate("ASHVATHRAM")
        for cy, row in enumerate(FONT[ch])
        for cx, bit in enumerate(row)
        if bit == "1"
    }
    rand = random.Random(4)
    rocks = {
        (cx, cy)
        for cy in range(ROWS)
        for cx in range(COLS)
        if not (8 < cx < 72 and 3 < cy < 13) and abs(cy - 8) > 1 and rand.random() < 0.09
    }
    start, goal = (3, 8), (76, 8)
    walls = letters | rocks

    def at(c: Cell) -> str:
        return f"{(c[0] + 0.5) * p:.4g} {top + (c[1] + 0.5) * p:.4g}"

    def squares(cells) -> str:
        return "".join(f"M{c[0] * p + 1:.4g} {top + c[1] * p + 1:.4g}h8.8v8.8h-8.8z" for c in sorted(cells))

    def line(path: list[Cell]) -> str:
        return "M" + "L".join(at(c) for c in path)

    def timeline(attr: str, keys: list, mode: str = "linear", tag: str = "animate", extra: str = "") -> str:
        """One looping attribute. Discrete timelines hold each value until the next."""
        if keys[0][0] > 0:
            keys = [(0, keys[0][1]), *keys]
        if mode == "linear" and keys[-1][0] < total:
            keys = [*keys, (total, keys[-1][1])]
        times = ";".join(f"{s / total:.4f}".rstrip("0").rstrip(".") for s, _ in keys)
        values = ";".join(str(v) for _, v in keys)
        return (
            f'<{tag} attributeName="{attr}"{extra} dur="{total:g}s" repeatCount="indefinite" '
            f'calcMode="{mode}" keyTimes="{times}" values="{values}"/>'
        )

    def moving(keys: list, body: str) -> str:
        return f'<g>{timeline("transform", keys, "discrete", "animateTransform", " type=" + chr(34) + "translate" + chr(34))}{body}</g>'

    # 1. The first search floods the maze.
    dist, first = search(walls, start, goal)
    far = max(dist.values())
    waves: dict[int, list[Cell]] = {}
    for c, d in dist.items():
        waves.setdefault(d, []).append(c)

    def hue(d: int) -> str:
        return f"hsl({212 - 58 * d / far:.0f} {t['flood']})"

    flood = still_flood = ""
    for d, cells in sorted(waves.items()):
        s = 0.05 + d / far * flood_s
        shape = f'<path d="{squares(cells)}" fill="{hue(d)}"'
        flood += f'{shape} opacity="0">{timeline("opacity", [(s, 0), (s + 0.07, 1), (s + 1, 0.26)])}</path>'
        still_flood += shape + "/>"

    routes, steps = [(0, line(first))], [(0, 0), (flood_s + 0.9, len(first) - 1)]
    pin, hand, blocks = [(0, at(goal))], [(0, at((20, 3)))], []
    now = flood_s + 1.5

    def draw_wall(col: int, rows) -> None:
        nonlocal now
        for cy in rows:
            c = (col, cy)
            if c not in walls:
                walls.add(c)
                blocks.append((now, c))
            hand.append((now, at(c)))
            path = search(walls, start, goal)[1]
            routes.append((now, line(path)))
            steps.append((now, len(path) - 1))
            now += 0.26

    # 2. A wall below the name sends the route over the top. A second one above sends it back, squeezing past the first.
    draw_wall(29, range(12, ROWS))
    now += 0.7
    draw_wall(53, range(4, -1, -1))
    now += 0.7
    # 3. The goal is dragged away, with the route following it.
    hand.append((now, at(goal)))
    now += 0.5
    here = goal
    for stop in ((76, 2), (62, 2)):
        while here != stop:
            here = tuple(a + (b > a) - (b < a) for a, b in zip(here, stop))
            if here not in walls:
                goal = here
                path = search(walls, start, goal)[1]
                pin.append((now, at(goal)))
                hand.append((now, at(goal)))
                routes.append((now, line(path)))
                steps.append((now, len(path) - 1))
            now += 0.08
    assert now < total - 1.6, now

    def dot(color: str) -> str:
        return (
            f'<circle r="5" fill="{color}"/><circle r="5" fill="none" stroke="{color}" stroke-width="1.5">'
            '<animate attributeName="r" values="5;14" dur="2s" repeatCount="indefinite"/>'
            '<animate attributeName="opacity" values="1;0" dur="2s" repeatCount="indefinite"/></circle>'
        )

    def label(n: int, body: str = "", attrs: str = "") -> str:
        return f'<text x="{w - 22}" y="23" text-anchor="end" font-size="12" fill="{t["route"]}"{attrs}>route: {n} steps{body}</text>'

    counter = "".join(
        label(n, timeline("opacity", [(s, int(v == n)) for s, v in steps], "discrete"), ' opacity="0"')
        for n in sorted({v for _, v in steps if v})
    )
    fade = timeline("opacity", [(0, 1), (total - 0.7, 1), (total - 0.1, 0), (total, 0)])
    stroke = f'fill="none" stroke="{t["route"]}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"'
    new_walls = "".join(
        f'<path d="{squares([c])}" fill="{t["wall"]}" opacity="0">{timeline("opacity", [(0, 0), (s, 1)], "discrete")}</path>'
        for s, c in blocks
    )
    pointer = f'<path d="M0 0V15.5L4 12L6.6 17.6L9.4 16.4L6.9 10.9H12Z" fill="{t["text"]}" stroke="{t["bg"]}" stroke-width="1.2"/>'
    dots = "".join(
        f'<circle cx="{22 + k * 20}" cy="18" r="6" fill="{c}"/>'
        for k, c in enumerate(("#ff5f57", "#febc2e", "#28c840"))
    )
    foot = top + ROWS * p
    facts = "".join(
        f'<text x="24" y="{foot + 32 + i * 26:.4g}"><tspan fill="{t["accent"]}">❯</tspan> <tspan fill="{t["path"]}">{k}</tspan>'
        f'<tspan x="104" fill="{t["accent"] if k == "status" else t["text"]}">{x(v)}</tspan></text>'
        for i, (k, v) in enumerate(HERO_SESSION)
    )
    alt = " / ".join(f"{k}: {v}" for k, v in HERO_SESSION)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">Ashvathram B</title>
<desc id="d">A maze built from the letters of my name. A search finds a route, and it changes as walls are drawn and the goal is moved. {x(alt)}</desc>
<style>.st{{display:none}}@media (prefers-reduced-motion:reduce){{.mv{{display:none}}.st{{display:inline}}}}</style>
<defs><clipPath id="k"><rect width="{w}" height="{h}" rx="12"/></clipPath></defs>
<g clip-path="url(#k)" font-family="{MONO}"><rect width="{w}" height="{h}" fill="{t["bg"]}"/>
<path d="{squares(rocks)}" fill="{t["rock"]}"/>
<g class="mv"><g>{fade}{flood}</g></g><g class="st" opacity="0.26">{still_flood}</g>
<path d="{squares(letters)}" fill="{t["accent"]}"/>
<g class="mv"><g>{fade}{new_walls}<path d="{line(first)}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" opacity="0" {stroke}>{timeline("d", routes, "discrete")}{timeline("stroke-dashoffset", [(flood_s, 1), (flood_s + 0.9, 0)])}{timeline("opacity", [(0, 0), (flood_s + 0.02, 1)], "discrete")}</path>
<g transform="translate({at(start)})">{dot(t["path"])}</g>{moving(pin, dot(t["goal"]))}<g opacity="0">{timeline("opacity", [(flood_s + 0.9, 0), (flood_s + 1.1, 1), (now + 0.3, 1), (now + 0.7, 0)])}{moving(hand, pointer)}</g></g></g>
<g class="st"><path d="{line(first)}" {stroke}/><g transform="translate({at(start)})"><circle r="5" fill="{t["path"]}"/></g><g transform="translate({at((76, 8))})"><circle r="5" fill="{t["goal"]}"/></g></g>
<rect width="{w}" height="{top}" fill="{t["bar"]}"/><path d="M0 {top}H{w}M0 {foot:.4g}H{w}" stroke="{t["border"]}"/>
{dots}
<text x="{w / 2}" y="23" text-anchor="middle" font-size="12" fill="{t["muted"]}">ashvathram@github: ~/maze</text>
<g class="mv">{counter}</g><g class="st">{label(len(first) - 1)}</g>
<g font-size="15" xml:space="preserve">{facts}</g></g>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="none" stroke="{t["border"]}"/>
</svg>
"""


# ---------------------------------------------------------------- cards

CARDS = [
    {
        "slug": "fadnet",
        "tag": "computer vision",
        "title": "FADNet",
        "desc": "Finds hot-spot and diode faults in thermal images of solar panels. YOLOv11m with CoordAttention, SE blocks and WIoU-v3 loss, served as a web app.",
        "metric": "91.51% mAP@0.5 · beats HOTSPOT-YOLO",
        "stack": ["PyTorch", "YOLOv11", "FastAPI", "React", "Docker"],
    },
    {
        "slug": "pathfinder",
        "tag": "algorithms · web app",
        "title": "PathFinder",
        "desc": "Draw a map and watch pathfinding algorithms explore it, or race two side by side. Lessons and a benchmark run in the browser.",
        "metric": "18 algorithms, from A* to Q-learning",
        "stack": ["React", "TypeScript", "Vite", "Flask"],
    },
    {
        "slug": "warmroute",
        "tag": "aws · social good",
        "title": "WarmRoute",
        "desc": "Live space counts for every warming center and shelter on one map, so nobody walks across town to a full door. Staff update in two taps.",
        "metric": "ask in plain words → Bedrock picks real sites",
        "stack": ["Lambda", "DynamoDB", "Bedrock", "SAM", "Leaflet"],
    },
    {
        "slug": "grantha-pg-ocr",
        "tag": "postgres · hackathon",
        "title": "Grantha PG-OCR",
        "desc": "OCR, translation and semantic search for palm-leaf manuscripts, where PostgreSQL is the whole app: no web server, just SQL.",
        "metric": "5th nationally · GDG Stack Unknown",
        "stack": ["PostgreSQL", "PL/Python", "pgvector", "Kraken", "Gemini"],
    },
    {
        "slug": "hybrid-rag",
        "tag": "retrieval · full-stack",
        "title": "Hybrid-Search RAG",
        "desc": "Ask questions about your PDFs and get answers built only from retrieved passages, each cited with a clickable [n] marker.",
        "metric": "recall@1 0.66 → 0.76 on large chunks",
        "stack": ["FastAPI", "pgvector", "Ollama", "React", "TypeScript"],
    },
    {
        "slug": "portfolio",
        "tag": "interactive · demos",
        "title": "My portfolio",
        "desc": "Solve a maze made of my name, train an agent to balance a pole, and tune a search engine, all in your browser.",
        "metric": "every demo is playable, no framework",
        "stack": ["JavaScript", "Canvas", "HTML", "CSS"],
    },
]


def card(c: dict, t: dict) -> str:
    w, h, pad = 440, 252, 24
    lines = textwrap.wrap(c["desc"], 50)
    assert len(lines) <= 3, (c["slug"], lines)
    assert len(c["metric"]) <= 46, c["slug"]
    desc = "".join(
        f'<text x="{pad}" y="{104 + i * 20}" font-size="13" fill="{t["muted"]}">{x(l)}</text>' for i, l in enumerate(lines)
    )
    stack = "  ·  ".join(c["stack"])
    assert len(stack) <= 60, c["slug"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{x(c["title"])}</title>
<desc id="d">{x(c["desc"])} {x(c["metric"])}. Built with {x(", ".join(c["stack"]))}.</desc>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>
<g font-family="{MONO}">
<text x="{pad}" y="38" font-size="13" fill="{t["path"]}">~/{x(c["slug"])}</text>
<text x="{w - pad}" y="38" font-size="11" fill="{t["muted"]}" text-anchor="end" letter-spacing="1">{x(c["tag"].upper())}</text>
<text x="{pad}" y="74" font-size="22" font-weight="700" fill="{t["text"]}">{x(c["title"])}</text>
{desc}
<rect x="{pad}" y="{104 + len(lines) * 20 - 2}" width="{w - 2 * pad}" height="26" rx="6" fill="{t["chip_bg"]}"/>
<text x="{pad + 10}" y="{104 + len(lines) * 20 + 15}" font-size="12.5" font-weight="600" fill="{t["accent"]}">▸ {x(c["metric"])}</text>
<line x1="{pad}" y1="{h - 44}" x2="{w - pad}" y2="{h - 44}" stroke="{t["border"]}"/>
<text x="{pad}" y="{h - 20}" font-size="11.5" fill="{t["muted"]}">{x(stack)}</text>
</g>
</svg>
"""


def main() -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / "cards").mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"hero-{name}.svg").write_text(hero(t), encoding="utf-8")
        for c in CARDS:
            (OUT / "cards" / f"{c['slug']}-{name}.svg").write_text(card(c, t), encoding="utf-8")
    print("wrote", sorted(str(p.relative_to(ROOT)) for p in OUT.rglob("*.svg")))


if __name__ == "__main__":
    main()
