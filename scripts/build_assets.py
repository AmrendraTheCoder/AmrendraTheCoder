#!/usr/bin/env python3
"""Generate the README artwork (light + dark SVGs). Standard library only.

Edit the CONTENT section, then run:  python3 scripts/build_assets.py
"""
from html import escape
from pathlib import Path
from textwrap import wrap

OUT = Path(__file__).resolve().parent.parent / "assets"

# ---------------------------------------------------------------- CONTENT
NAME = "Amrendra Vikram Singh"
HEADLINE = "Building products that solve real problems."
SUBHEAD = "Full-stack developer. Uttar Pradesh, India."

# slug, category, title, description, accent, artwork
PROJECTS = [
    ("financeghost", "AI", "FinanceGhost",
     "Invoices, cashflow forecasting and tax optimization, with an AI advisor.", "green", "chart"),
    ("tengiblefi", "Web3", "TengibleFi",
     "Real-world asset tokenization, built with Go and Solidity.", "indigo", "layers"),
    ("jodein", "AI", "Jodein",
     "A WhatsApp bot for Indian colleges, with RAG and attendance alerts.", "teal", "chat"),
    ("medibox", "Web3", "MediBOX",
     "Secure health records and prescriptions on the blockchain.", "pink", "pulse"),
    ("event-management", "Web", "Event Management",
     "A full-stack platform for running events, in TypeScript.", "orange", "calendar"),
    ("lnmhacks", "Web", "LNMHacks",
     "The hackathon website, built in TypeScript.", "blue", "window"),
]
BUTTONS = [("email", "Email me", True), ("linkedin", "LinkedIn", False)]

# ----------------------------------------------------------------- TOKENS
FONT = ("-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text',"
        "'Segoe UI',Roboto,Helvetica,Arial,sans-serif")
THEMES = {
    "light": dict(
        surface="#f5f5f7", raised="#ffffff", text="#1d1d1f", muted="#6e6e73",
        line="#d2d2d7", action="#0071e3", glow="0.20",
        # accent = artwork, *_t = text-safe version of the same hue
        blue="#0071e3", blue_t="#0066cc", green="#34c759", green_t="#1a7f37",
        indigo="#5856d6", indigo_t="#5856d6", teal="#30b0c7", teal_t="#0b7285",
        pink="#ff2d55", pink_t="#c9184a", orange="#ff9500", orange_t="#a84f00"),
    "dark": dict(
        surface="#1d1d1f", raised="#2c2c2e", text="#f5f5f7", muted="#a1a1a6",
        line="#424245", action="#0071e3", glow="0.34",
        blue="#2997ff", blue_t="#2997ff", green="#30d158", green_t="#30d158",
        indigo="#7d7aff", indigo_t="#a3a1ff", teal="#40c8e0", teal_t="#40c8e0",
        pink="#ff375f", pink_t="#ff6482", orange="#ff9f0a", orange_t="#ff9f0a"),
}


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label, True)}" '
            f'font-family="{FONT}">{body}</svg>\n')


def hero(t):
    w, h = 840, 340
    return svg(w, h, f'''
<style>
.r{{animation:rise .9s cubic-bezier(.28,.11,.32,1) both}}
.d1{{animation-delay:.12s}}.d2{{animation-delay:.24s}}
@keyframes rise{{from{{opacity:0;transform:translateY(14px)}}}}
@media (prefers-reduced-motion:reduce){{.r{{animation:none}}}}
</style>
<defs>
<clipPath id="c"><rect width="{w}" height="{h}" rx="28"/></clipPath>
<filter id="b" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="55"/></filter>
</defs>
<g clip-path="url(#c)">
<rect width="{w}" height="{h}" fill="{t['surface']}"/>
<g filter="url(#b)" opacity="{t['glow']}">
<ellipse cx="190" cy="350" rx="190" ry="75" fill="{t['blue']}"/>
<ellipse cx="440" cy="375" rx="190" ry="80" fill="{t['indigo']}"/>
<ellipse cx="680" cy="350" rx="180" ry="75" fill="{t['pink']}"/>
</g></g>
<g text-anchor="middle" fill="{t['text']}">
<text class="r" x="420" y="146" font-size="62" font-weight="700" letter-spacing="-1.8">{escape(NAME)}</text>
<text class="r d1" x="420" y="196" font-size="27" font-weight="600" letter-spacing="-.4">{escape(HEADLINE)}</text>
<text class="r d2" x="420" y="234" font-size="20" fill="{t['muted']}">{escape(SUBHEAD)}</text>
</g>''', f"{NAME}. {HEADLINE} {SUBHEAD}")


# Artwork is drawn in the lower part of a 420 x 280 tile and may bleed off it.
def art_chart(t, a):
    line = "M28 246C70 240 88 214 126 218S182 238 218 206S276 186 306 192S360 160 392 154"
    return (f'<path d="{line}V280H28Z" fill="{a}" opacity=".14"/>'
            f'<path d="{line}" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle cx="392" cy="154" r="7" fill="{a}" stroke="{t["surface"]}" stroke-width="3"/>')


def art_layers(t, a):
    return "".join(
        f'<path d="M210 {y}L306 {y+34}L210 {y+68}L114 {y+34}Z" fill="{a}" opacity="{o}" '
        f'stroke="{t["surface"]}" stroke-width="3" stroke-linejoin="round"/>'
        for y, o in ((192, .3), (172, .6), (152, 1)))


def art_chat(t, a):
    dots = "".join(f'<circle cx="{x}" cy="235" r="5" fill="#fff"/>' for x in (314, 332, 350))
    return (f'<rect x="28" y="160" width="220" height="50" rx="25" fill="{t["raised"]}"/>'
            f'<rect x="50" y="175" width="150" height="7" rx="3.5" fill="{t["line"]}"/>'
            f'<rect x="50" y="189" width="98" height="7" rx="3.5" fill="{t["line"]}"/>'
            f'<rect x="272" y="212" width="120" height="46" rx="23" fill="{a}"/>{dots}')


def art_pulse(t, a):
    return (f'<path d="M28 212H138L156 184L182 250L212 158L236 226L250 212H392" fill="none" '
            f'stroke="{a}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')


def art_calendar(t, a):
    on = {(1, 0), (4, 0), (2, 1), (3, 1), (6, 1), (0, 2), (5, 2)}
    return "".join(
        f'<rect x="{28+c*53}" y="{158+r*38}" width="46" height="31" rx="9" '
        f'fill="{a if (c, r) in on else t["raised"]}"/>'
        for r in range(3) for c in range(7))


def art_window(t, a):
    dots = "".join(f'<circle cx="{x}" cy="172" r="4.5" fill="{t["line"]}"/>' for x in (88, 103, 118))
    return (f'<rect x="68" y="154" width="284" height="150" rx="16" fill="{t["raised"]}"/>{dots}'
            f'<rect x="92" y="200" width="150" height="14" rx="7" fill="{a}"/>'
            f'<rect x="92" y="225" width="214" height="8" rx="4" fill="{t["line"]}"/>'
            f'<rect x="92" y="242" width="172" height="8" rx="4" fill="{t["line"]}"/>')


ART = dict(chart=art_chart, layers=art_layers, chat=art_chat,
           pulse=art_pulse, calendar=art_calendar, window=art_window)


def tile(t, category, title, desc, accent, art):
    lines = "".join(f'<text x="28" y="{104+i*21}" font-size="15.5" fill="{t["muted"]}">{escape(s)}</text>'
                    for i, s in enumerate(wrap(desc, 46)))
    return svg(420, 280, f'''
<defs><clipPath id="c"><rect width="420" height="280" rx="24"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="420" height="280" fill="{t['surface']}"/>{ART[art](t, t[accent])}</g>
<text x="28" y="42" font-size="14" font-weight="600" fill="{t[accent + '_t']}">{escape(category)}</text>
<text x="28" y="75" font-size="28" font-weight="700" letter-spacing="-.6" fill="{t['text']}">{escape(title)}</text>
{lines}''', f"{title}. {desc}")


def button(t, label, primary):
    fill, ink = (t["action"], "#ffffff") if primary else (t["surface"], t["blue_t"])
    return svg(150, 44, f'<rect width="150" height="44" rx="22" fill="{fill}"/>'
               f'<text x="75" y="28" text-anchor="middle" font-size="16" font-weight="500" '
               f'fill="{ink}">{escape(label)}</text>', label)


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        files = {"hero": hero(t)}
        files |= {f"project-{slug}": tile(t, *rest) for slug, *rest in PROJECTS}
        files |= {f"button-{slug}": button(t, *rest) for slug, *rest in BUTTONS}
        for stem, content in files.items():
            (OUT / f"{stem}-{name}.svg").write_text(content, encoding="utf-8")
    print(f"Wrote {len(files) * len(THEMES)} files to {OUT}")


if __name__ == "__main__":
    main()
