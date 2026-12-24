"""Generate the profile's SVG assets (hero terminal + project cards) in dark and light themes.

Run from the repo root:  python scripts/build_assets.py
Everything is plain SVG with SMIL animation, so it survives GitHub's image proxy
(no scripts, no external fonts, no network requests).
"""

from __future__ import annotations

import textwrap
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
    },
}


def x(s: str) -> str:
    return escape(s, quote=True)


# ---------------------------------------------------------------- hero

HERO_SESSION = [
    ("whoami", "ashvathram b · cse @ sastra '27 · ml models + the systems around them"),
    ("cat focus.txt", "vision for solar faults · rl for legged robots · rag on postgres"),
    ("echo $STATUS", "open to swe & ml internships"),
]


def hero(t: dict) -> str:
    w, h = 860, 244
    left, char_ms, fs = 28, 0.055, 15
    parts: list[str] = []
    time = 0.6
    y = 74
    for i, (cmd, out) in enumerate(HERO_SESSION):
        last = i == len(HERO_SESSION) - 1
        spans = []
        for ch in cmd:
            time += char_ms
            spans.append(
                f'<tspan fill-opacity="0">{x(ch)}<set attributeName="fill-opacity" to="1" begin="{time:.2f}s" fill="freeze"/></tspan>'
            )
        parts.append(
            f'<text x="{left}" y="{y}"><tspan fill="{t["accent"]}">❯ </tspan>'
            f'<tspan fill="{t["path"]}">~ </tspan><tspan fill="{t["text"]}">{"".join(spans)}</tspan></text>'
        )
        time += 0.35
        y += 24
        cursor = ""
        if last:
            cursor = (
                f'<tspan fill="{t["accent"]}"> █<animate attributeName="fill-opacity" values="1;1;0;0" '
                f'keyTimes="0;0.5;0.5;1" dur="1.1s" begin="{time:.2f}s" repeatCount="indefinite"/></tspan>'
            )
        color = t["accent"] if last else t["muted"]
        parts.append(
            f'<text x="{left}" y="{y}" fill="{color}" opacity="0">{x(out)}{cursor}'
            f'<set attributeName="opacity" to="1" begin="{time:.2f}s" fill="freeze"/></text>'
        )
        time += 0.5
        y += 36

    dots = "".join(
        f'<circle cx="{22 + k * 20}" cy="18" r="6" fill="{c}"/>'
        for k, c in enumerate(("#ff5f57", "#febc2e", "#28c840"))
    )
    alt = " / ".join(f"$ {c} -> {o}" for c, o in HERO_SESSION)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">Ashvathram B</title>
<desc id="d">A terminal session: {x(alt)}</desc>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>
<path d="M0.5 36 V12.5 A12 12 0 0 1 12.5 0.5 H{w - 12.5} A12 12 0 0 1 {w - 0.5} 12.5 V36 Z" fill="{t["bar"]}"/>
<line x1="0.5" y1="36" x2="{w - 0.5}" y2="36" stroke="{t["border"]}"/>
{dots}
<text x="{w / 2}" y="23" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["muted"]}">ashvathram@github: ~</text>
<g font-family="{MONO}" font-size="{fs}" xml:space="preserve">
{chr(10).join(parts)}
</g>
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
