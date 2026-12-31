"""Draws the work, education and contact cards: python3 assets/cards.py. Contact icons: simple-icons (CC0)."""
from base64 import b64encode
from pathlib import Path

ICONS = {
    "whatsapp": "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z",
    "telegram": "M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z",
    "x": "M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z",
    "linkedin": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
}
NAMES = {"whatsapp": "WhatsApp", "telegram": "Telegram", "x": "X", "linkedin": "LinkedIn"}
THEMES = {
    "light": dict(card="#f7f7f5", edge="#d9dde3", text="#111318", whatsapp="#128c4b", telegram="#1c8ac4", x="#111318", linkedin="#0a66c2"),
    "dark": dict(card="#111318", edge="#30343c", text="#f4f5f7", whatsapp="#25d366", telegram="#37b0ea", x="#f4f5f7", linkedin="#5aa2ee"),
}
W, H = 160, 52

for theme, c in THEMES.items():
    for key, name in NAMES.items():
        Path(__file__).with_name(f"{key}-{theme}.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{name}">
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{c['card']}" stroke="{c['edge']}"/>
<path transform="translate(18 16) scale(.8333)" fill="{c[key]}" d="{ICONS[key]}"/>
<text x="50" y="31.5" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="16" font-weight="600" fill="{c['text']}">{name}</text>
</svg>
""")

LOGOS = Path(__file__).with_name("logos")
nuqayah = (LOGOS / "nuqayah.svg").read_text().split(">", 1)[1].rsplit("</svg>", 1)[0].strip()
ttu = b64encode((LOGOS / "ttu.jpg").read_bytes()).decode()
FONT = 'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"'
WIDE, TALL = 416, 96


def place(c, logo, title, role, years):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDE} {TALL}" width="{WIDE}" height="{TALL}" role="img" aria-label="{title}, {role}, {years}">
<rect x=".5" y=".5" width="{WIDE - 1}" height="{TALL - 1}" rx="14" fill="{c['card']}" stroke="{c['edge']}"/>
{logo}
<g {FONT}>
<text x="96" y="35" font-size="17" font-weight="600" fill="{c['text']}">{title}</text>
<text x="96" y="57" font-size="14" fill="{c['text']}">{role}</text>
<text x="96" y="77" font-size="13" fill="{c['muted']}">{years}</text>
</g>
</svg>
"""


for theme, c in THEMES.items():
    c["muted"] = {"light": "#5d6470", "dark": "#9ca3af"}[theme]
    mark = f'<svg x="20" y="22" width="60" height="52" viewBox="0 0 391 341" fill="{c["text"]}">{nuqayah}</svg>'
    seal = f'<rect x="18" y="16" width="64" height="64" rx="12" fill="#fff"/><image x="23" y="21" width="54" height="54" href="data:image/jpeg;base64,{ttu}"/>'
    Path(__file__).with_name(f"work-{theme}.svg").write_text(place(c, mark, "Nuqayah", "Software Engineer", "2024 – present"))
    Path(__file__).with_name(f"education-{theme}.svg").write_text(place(c, seal, "Tafila Technical University", "B.Sc. in Intelligent Systems Engineering", "2020 – 2025"))
