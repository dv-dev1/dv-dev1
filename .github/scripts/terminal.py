"""Gera .github/assets/terminal.svg: terminal animado (SVG + SMIL, sem JS).

Edite LINES e rode: python3 .github/scripts/terminal.py
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape

LINES = [
    ("cat impact.log", "cost per query: US$ 6.00 → 0.04 (-99.3%)"),
    ("cat focus.txt", "agent harnesses · MCP + tool use · cost per query"),
    ("cat stack.txt", "Python  FastAPI  LangGraph  Pinecone  Next.js  AWS"),
    ("./ship --to production", "✓ deployed. survived the demo."),
]

WIDTH, FONT_SIZE, CHAR_W = 880, 14, 0.602  # CHAR_W: largura do glifo mono / font-size
X0, BAR, TOP, LH = 28, 42, 30, 25
BG, LINE, MUTED, TEXT, BRIGHT, ACC = "#0a0c10", "#1f242c", "#7d8590", "#c9d1d9", "#f0f6fc", "#a5b4fc"
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace"
SPINNER = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"


def _w(chars):
    return chars * FONT_SIZE * CHAR_W


def build_svg(lines, seed=7):
    for cmd, out in lines:
        for text in (cmd, out):
            if _w(len("$ " + text)) > WIDTH - 56:
                raise ValueError(f"linha larga demais para {WIDTH}px: {text!r}")
    rnd = random.Random(seed)
    height = BAR + TOP + 2 * len(lines) * LH + 24
    y_of = lambda row: BAR + TOP + row * LH

    # linha do tempo unica: cada evento = (tempo, valor); dur de tudo = T
    t = 0.6
    clips, prompts, spin, cursor = [], [(0, 0.6)], [], [(0.0, -20, y_of(0))]
    for i, (cmd, out) in enumerate(lines):
        row = 2 * i
        cursor.append((t, X0 + _w(2), y_of(row)))
        steps = []
        for k in range(1, len(cmd) + 1):
            t += rnd.uniform(0.035, 0.09) + (0.15 if cmd[k - 1] == " " else 0)
            steps.append((t, _w(k)))
            cursor.append((t, X0 + _w(2 + k), y_of(row)))
        steps[-1] = (steps[-1][0], WIDTH)  # nada a direita: clip passa da borda
        clips.append((cmd, X0 + _w(2), y_of(row), steps, BRIGHT))
        t += 0.35
        if i == len(lines) - 1:  # spinner antes do output do ultimo comando
            cursor.append((t, -20, y_of(row + 1)))
            spin = [(t + f * 0.08, SPINNER[f % len(SPINNER)]) for f in range(15)]
            t += 15 * 0.08
        clips.append((out, X0, y_of(row + 1), [(t, WIDTH)], ACC if i == len(lines) - 1 else TEXT))
        cursor.append((t, X0 + _w(2), y_of(row + 2)))
        prompts.append((row + 2, t))  # proximo $ junto com o cursor
        t += 0.45
    fade_start = t + 2.5
    T = fade_start + 0.9
    dur = f'dur="{T:.2f}s" repeatCount="indefinite"'

    def kt(times):
        return ";".join(f"{x / T:.5f}" for x in times)

    def discrete(attr, events, start, extra=""):
        times = [0.0] + [e[0] for e in events]
        vals = [start] + [e[1] for e in events]
        return (f'<animate {extra}attributeName="{attr}" calcMode="discrete" {dur} '
                f'values="{";".join(str(v) for v in vals)}" keyTimes="{kt(times)}"/>')

    defs, body = [], []
    for n, (text, x, y, steps, color) in enumerate(clips):
        anim = discrete("width", [(s, f"{w:.1f}") for s, w in steps], 0)
        defs.append(f'<clipPath id="c{n}"><rect x="{x:.2f}" y="{y - FONT_SIZE}" width="0" height="{FONT_SIZE + 8}">{anim}</rect></clipPath>')
        body.append(f'<text x="{x:.2f}" y="{y}" fill="{color}" clip-path="url(#c{n})" xml:space="preserve" textLength="{_w(len(text)):.2f}" lengthAdjust="spacing">{escape(text)}</text>')
    for row, at in prompts:
        body.append(f'<text x="{X0}" y="{y_of(row)}" fill="{ACC}" opacity="0">{discrete("opacity", [(at, 1)], 0)}$</text>')
    for f, (at, ch) in enumerate(spin):
        end = spin[f + 1][0] if f + 1 < len(spin) else at + 0.08
        body.append(f'<text x="{X0}" y="{y_of(2 * len(lines) - 1)}" fill="{ACC}" opacity="0">'
                    f'{discrete("opacity", [(at, 1), (end, 0)], 0)}{ch}<tspan fill="{MUTED}"> deploying…</tspan></text>')
    xs = discrete("x", [(c[0], f"{c[1]:.2f}") for c in cursor[1:]], f"{cursor[0][1]:.2f}", 'id="cursor-x" ')
    ys = discrete("y", [(c[0], c[2] - FONT_SIZE + 1) for c in cursor[1:]], cursor[0][2] - FONT_SIZE + 1)
    body.append(f'<rect x="{cursor[0][1]:.2f}" y="{cursor[0][2] - FONT_SIZE + 1}" width="8" height="{FONT_SIZE + 3}" fill="{ACC}">'
                f'{xs}{ys}<animate id="cursor-blink" attributeName="opacity" values="1;0" keyTimes="0;0.5" '
                f'calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>')
    fade = (f'<animate attributeName="opacity" {dur} values="1;1;0;0" '
            f'keyTimes="0;{fade_start / T:.5f};{(fade_start + 0.6) / T:.5f};1"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-label="Terminal animado">
<defs>{"".join(defs)}
<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="0.8" fill="#fff" fill-opacity="0.05"/></pattern>
</defs>
<rect width="{WIDTH}" height="{height}" rx="14" fill="{BG}"/>
<rect width="{WIDTH}" height="{height}" rx="14" fill="url(#dots)"/>
{"".join(f'<circle cx="{24 + i * 16}" cy="22" r="5" fill="#2a303a"/>' for i in range(3))}
<text x="{WIDTH / 2}" y="26" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{MUTED}">~/dv-dev1</text>
<line x1="0" y1="{BAR}" x2="{WIDTH}" y2="{BAR}" stroke="{LINE}"/>
<g font-family="{MONO}" font-size="{FONT_SIZE}">{fade}
{chr(10).join(body)}
</g>
<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="14" fill="none" stroke="#fff" stroke-opacity="0.08"/>
</svg>
'''


def main():
    out = Path(__file__).resolve().parent.parent / "assets" / "terminal.svg"
    out.write_text(build_svg(LINES), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
