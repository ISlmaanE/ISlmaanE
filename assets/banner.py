"""Draws the profile banner: python3 assets/banner.py

A globe of tool names turning in 3D. GitHub runs no scripts, so every position is worked out here and kept as CSS keyframes.
"""
from math import atan2, cos, degrees, pi, sin
from pathlib import Path

# Name and latitude row; each row is spread evenly around the globe.
ROWS = [
    (58, ["Linux", "Docker", "Git"]),
    (24, ["Django", "Kotlin", "PostgreSQL", "Vite", "SwiftUI"]),
    (-8, ["Python", "Tailwind", "YOLOv8", "Svelte", "Playwright"]),
    (-38, ["JavaScript", "PostGIS", "C++", "pytest"]),
    (-68, ["Arduino", "Sentry"]),
]
THEMES = {
    "light": dict(card="#f7f7f5", edge="#d9dde3", text="#111318", muted="#5d6470", accent="#1d4ed8"),
    "dark": dict(card="#111318", edge="#30343c", text="#f4f5f7", muted="#9ca3af", accent="#86a5ff"),
}
W, H, CX, CY, R = 860, 400, 618, 200, 162
TILT, TURN, STEPS, MERIDIANS = 0.36, 48, 36, 6


def project(lon, lat, r=R):
    x, y, z = cos(lat) * sin(lon), sin(lat), cos(lat) * cos(lon)
    return r * x, -r * (y * cos(TILT) - z * sin(TILT)), y * sin(TILT) + z * cos(TILT)


def frames(name, make, steps):
    return f"@keyframes {name}{{" + "".join(f"{i * 100 / steps:.4g}%{{{make(i / steps)}}}" for i in range(steps + 1)) + "}"


def banner(c):
    css, tags, lines = [], [], []
    n = 0
    for row, (lat, names) in enumerate(ROWS):
        for i, name in enumerate(names):
            start = 2 * pi * i / len(names) + row * 0.7

            def place(t):
                x, y, z = project(start + 2 * pi * t, lat * pi / 180)
                near = (z + 1) / 2
                return f"transform:translate({x:.1f}px,{y:.1f}px) scale({0.62 + 0.5 * near:.3f});opacity:{0.13 + 0.87 * near ** 1.7:.2f}"

            css.append(frames(f"t{n}", place, STEPS) + f"#t{n}{{animation:t{n} {TURN}s linear infinite;{place(0)}}}")
            tags.append(f'<text id="t{n}"{" class=\"a\"" if i % 3 == 0 else ""}>{name}</text>')
            n += 1

    # A meridian is a circle seen at an angle: an ellipse, turned and squeezed.
    def meridian(t):
        a = pi / MERIDIANS * t
        nx, ny, nz = cos(a), -sin(a) * sin(TILT), -sin(a) * cos(TILT)
        return a, nx, ny, nz

    for i in range(MERIDIANS):
        def squeeze(t):
            _, nx, ny, nz = meridian(i + t)
            # Kept on one side, so that the turn never flips by half a circle between two frames.
            return f"transform:rotate({degrees(atan2(ny, nx)):.2f}deg) scale({nz:.4f},1)"
        css.append(frames(f"m{i}", squeeze, 6) + f"#m{i}{{animation:m{i} {TURN / MERIDIANS / 2:g}s linear infinite;{squeeze(0)}}}")
        lines.append(f'<circle id="m{i}" r="{R}"/>')
    for lat in (-60, -30, 0, 30, 60):
        a = lat * pi / 180
        lines.append(f'<ellipse cy="{-R * sin(a) * cos(TILT):.1f}" rx="{R * cos(a):.1f}" ry="{R * cos(a) * sin(TILT):.1f}"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Slmaan Albeady, software engineer in Amman, Jordan">
<style>
text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}
.g text{{font-size:19px;font-weight:600;text-anchor:middle;dominant-baseline:middle;fill:{c['text']}}}
.g .a{{fill:{c['accent']}}}
.l *{{fill:none;stroke:{c['accent']};stroke-opacity:.2;vector-effect:non-scaling-stroke}}
{chr(10).join(css)}
@media (prefers-reduced-motion:reduce){{.g *{{animation-play-state:paused!important}}}}
</style>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="{c['card']}" stroke="{c['edge']}"/>
<text x="48" y="158" font-size="21" font-weight="500" fill="{c['accent']}">Software engineer</text>
<text x="45" y="218" font-size="58" font-weight="700" letter-spacing="-2" fill="{c['text']}">Slmaan</text>
<text x="45" y="278" font-size="58" font-weight="700" letter-spacing="-2" fill="{c['text']}">Albeady</text>
<g class="g" transform="translate({CX} {CY})">
<g class="l"><circle r="{R}"/>{''.join(lines)}</g>
{''.join(tags)}
</g>
</svg>
"""


for theme, colors in THEMES.items():
    Path(__file__).with_name(f"banner-{theme}.svg").write_text(banner(colors))
