"""Shared drawing helpers: outlined text, the cat, SVG wrapper. Standard library only."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
ASSETS = HERE.parent / "assets"
GLYPHS = json.loads((HERE / "glyphs.json").read_text())
INK, PAPER, MUTED = "#0a0a0c", "#ece8df", "#9a958c"
AMBER, CRIM, MINT, SUN, ICE = "#ffb23e", "#ff4b5c", "#8ef5c0", "#f4d35e", "#7cd3ff"

def width(s, size, font="sans"):
    f = GLYPHS[font]
    return sum(f["g"][c][0] for c in s) * size / f["u"]

def text(s, x, y, size, font="sans", fill=PAPER, anchor="start", cls=""):
    f = GLYPHS[font]; k = size / f["u"]
    x -= {"start": 0, "middle": .5, "end": 1}[anchor] * width(s, size, font)
    out, adv = [], 0
    for c in s:
        a, d = f["g"][c]
        if d: out.append(f'<path transform="translate({adv})" d="{d}"/>')
        adv += a
    c = f' class="{cls}"' if cls else ""
    return f'<g{c}><g fill="{fill}" transform="translate({x:.1f} {y}) scale({k:.4f} -{k:.4f})">{"".join(out)}</g></g>'

def svg(name, w, h, title, css, body):
    css += "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    (ASSETS / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{title}</title>'
        f'<style>{css}</style><rect width="{w}" height="{h}" rx="18" fill="{INK}"/>{body}</svg>\n')

SIT_CSS = (".tail{transform-box:fill-box;transform-origin:0% 100%;animation:tail 3.2s ease-in-out infinite alternate}"
           "@keyframes tail{from{transform:rotate(-7deg)}to{transform:rotate(12deg)}}"
           ".eye{transform-box:fill-box;transform-origin:50% 50%;animation:blink 5.3s infinite}"
           "@keyframes blink{0%,94%,100%{transform:scaleY(1)}96.5%{transform:scaleY(.08)}}")

SIT_CSS += (".head{transform-box:fill-box;transform-origin:50% 100%;animation:head 6s ease-in-out infinite}@keyframes head{0%,55%,100%{transform:none}65%,85%{transform:rotate(-7deg)}}"
            ".gem{transform-box:fill-box;transform-origin:50% 0;animation:gem 2.4s ease-in-out infinite alternate}@keyframes gem{from{transform:rotate(-14deg)}to{transform:rotate(14deg)}}")
FUR, STRIPE, CREAM = "#f39a3d", "#c86f1d", "#ffe9cc"

def kitten(x,y,k):
    F,St,C='#d9dbe6','#a9adc0','#ffffff'
    return (f'<g transform="translate({x} {y}) scale({k})"><path class="tail" d="M24 -8C52 -4 60 -26 48 -42" stroke="{F}" stroke-width="17" stroke-linecap="round" fill="none"/>'
    f'<path d="M-31 0C-36 -26 -24 -46 0 -46S36 -26 31 0Z" fill="{F}"/><ellipse cy="-16" rx="16" ry="15" fill="{C}"/><ellipse cx="-13" cy="-3" rx="12" ry="7" fill="{C}"/><ellipse cx="13" cy="-3" rx="12" ry="7" fill="{C}"/>'
    f'<g class="head"><path d="M-46 -90L-45 -132L-14 -114ZM46 -90L45 -132L14 -114Z" fill="{F}" stroke="{F}" stroke-width="8" stroke-linejoin="round"/><path d="M-39 -102L-39 -122L-22 -111ZM39 -102L39 -122L22 -111Z" fill="#ffb3c1"/>'
    f'<ellipse cy="-78" rx="53" ry="43" fill="{F}"/><path d="M0 -119v12M-12 -117l2 9M12 -117l-2 9" stroke="{St}" stroke-width="5" stroke-linecap="round"/><ellipse cy="-59" rx="23" ry="17" fill="{C}"/>'
    f'<g class="eye"><circle cx="-24" cy="-77" r="13.500" fill="#1b2440"/><circle cx="24" cy="-77" r="13.500" fill="#1b2440"/><path d="M-34 -72a11 11 0 0 0 20 0ZM14 -72a11 11 0 0 0 20 0Z" fill="{ICE}" opacity=".8"/><circle cx="-20" cy="-82" r="5" fill="#fff"/><circle cx="28" cy="-82" r="5" fill="#fff"/><circle cx="-28" cy="-73" r="2.200" fill="#fff"/><circle cx="20" cy="-73" r="2.200" fill="#fff"/></g>'
    f'<ellipse cx="-39" cy="-60" rx="8" ry="5" fill="#ff8fa3" opacity=".55"/><ellipse cx="39" cy="-60" rx="8" ry="5" fill="#ff8fa3" opacity=".55"/><path d="M-4 -66h8l-4 5Z" fill="#ff8fa3"/><path d="M0 -61c-2 5 -8 5 -9 1M0 -61c2 5 8 5 9 1" stroke="{INK}" stroke-width="2" stroke-linecap="round" fill="none"/></g>'
    f'<path d="M-20 -41C-8 -34 8 -34 20 -41" stroke="{CRIM}" stroke-width="6" stroke-linecap="round" fill="none"/><circle class="gem" cy="-32" r="6" fill="{SUN}"/></g>')

def orange_cat(x, y, k=1, paw=""):
    """Front-facing orange cat, tail to the left. (x, y) is the middle of its base; about 120 units tall."""
    s = f'stroke="{STRIPE}" stroke-width="4" stroke-linecap="round" fill="none"'
    return (f'<g transform="translate({x} {y}) scale({k})">'
        f'<g transform="scale(-1 1)"><path class="tail" d="M26 -8C64 -6 74 -30 62 -56" stroke="{FUR}" stroke-width="12" stroke-linecap="round" fill="none"/></g>'
        f'<path d="M-34 0C-40 -34 -24 -62 0 -62S40 -34 34 0Z" fill="{FUR}"/><path d="M-15 0C-19 -26 -12 -44 0 -44S19 -26 15 0Z" fill="{CREAM}"/>'
        f'<path d="M-32 -24l10 2M-31 -13l10 1M32 -24l-10 2M31 -13l-10 1" {s}/><g class="head">'
        f'<path d="M-32 -78L-30 -118L-8 -102ZM32 -78L30 -118L8 -102Z" fill="{FUR}" stroke="{FUR}" stroke-width="5" stroke-linejoin="round"/>'
        f'<path d="M-26 -92L-26 -109L-14 -100ZM26 -92L26 -109L14 -100Z" fill="{CREAM}"/>'
        f'<ellipse cy="-76" rx="37" ry="31" fill="{FUR}"/><path d="M0 -106v11M-10 -104l2 9M10 -104l-2 9" {s}/>'
        f'<ellipse cx="-7" cy="-63" rx="10" ry="8" fill="{CREAM}"/><ellipse cx="7" cy="-63" rx="10" ry="8" fill="{CREAM}"/>'
        f'<g class="eye"><ellipse cx="-15" cy="-79" rx="6" ry="7.5" fill="{INK}"/><ellipse cx="15" cy="-79" rx="6" ry="7.5" fill="{INK}"/><circle cx="-13" cy="-82" r="2.2" fill="#fff"/><circle cx="17" cy="-82" r="2.2" fill="#fff"/></g>'
        # one raised brow and a lopsided smirk: she knows what she is doing
        f'<path d="M-23 -90l12 3M9 -91q7 -5 13 -1" stroke="{STRIPE}" stroke-width="3" stroke-linecap="round" fill="none"/>'
        f'<path d="M-4 -69h8l-4 5Z" fill="{CRIM}"/><path d="M-6 -60q7 4 15 -4" stroke="{INK}" stroke-width="2" stroke-linecap="round" fill="none"/>'
        f'<path d="M-22 -65l-24 -4M-22 -61l-23 4M22 -65l24 -4M22 -61l23 4" stroke="{PAPER}" stroke-width="1.6" stroke-linecap="round" opacity=".8"/></g>'
        f'<ellipse cx="-12" cy="-2" rx="12" ry="7" fill="{FUR}"/>' + (paw or f'<ellipse cx="12" cy="-2" rx="12" ry="7" fill="{FUR}"/>') + '</g>')

WALK_CSS = "".join(f".l{i}{{transform-box:fill-box;transform-origin:50% 0;animation:leg .5s {-.25*i}s ease-in-out infinite alternate}}" for i in (0, 1)) + \
    "@keyframes leg{from{transform:rotate(-24deg)}to{transform:rotate(24deg)}}.wt{transform-box:fill-box;transform-origin:100% 100%;animation:wt .9s ease-in-out infinite alternate}@keyframes wt{from{transform:rotate(-8deg)}to{transform:rotate(10deg)}}"

def walking_cat():
    """Orange cat from the side, walking right; origin is the ground under its middle, about 46 wide and 36 tall."""
    leg = lambda x, i, c: f'<path class="l{i}" d="M{x} -13V-2" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
    return (f'<path class="wt" d="M-17 -20C-30 -22 -30 -34 -25 -40" stroke="{FUR}" stroke-width="5" stroke-linecap="round" fill="none"/>'
        + leg(-11, 1, STRIPE) + leg(13, 0, STRIPE) + f'<rect x="-20" y="-26" width="40" height="16" rx="8" fill="{FUR}"/>'
        f'<path d="M-9 -26v6M-2 -26v6M5 -26v6" stroke="{STRIPE}" stroke-width="2.6" stroke-linecap="round"/>' + leg(-15, 0, FUR) + leg(9, 1, FUR)
        + f'<path d="M13 -34l1 -9 7 5ZM24 -38l6 -5 1 9Z" fill="{FUR}" stroke="{FUR}" stroke-width="2" stroke-linejoin="round"/><ellipse cx="22" cy="-29" rx="10.5" ry="9.5" fill="{FUR}"/>'
        f'<ellipse cx="29" cy="-26" rx="4.5" ry="3.5" fill="{CREAM}"/><circle cx="24" cy="-31" r="2" fill="{INK}"/><circle cx="32.5" cy="-27.5" r="1.5" fill="{CRIM}"/>')

def sleeping_cat():
    """Orange cat curled up; origin is the ground under its middle, about 48 wide and 24 tall."""
    return (f'<g class="nap"><path d="M-24 0C-28 -26 16 -30 22 -8Q23 0 14 0Z" fill="{FUR}"/><path d="M-10 -20l2 7M-2 -22l1 7M6 -20l0 6" stroke="{STRIPE}" stroke-width="2.6" stroke-linecap="round"/></g>'
        f'<path d="M7 -15l1 -8 7 5ZM19 -18l6 -5 1 9Z" fill="{FUR}" stroke="{FUR}" stroke-width="2" stroke-linejoin="round"/><ellipse cx="17" cy="-9" rx="10.5" ry="9" fill="{FUR}"/>'
        f'<path d="M11 -9q2.500 2.500 5 0M19 -9q2.500 2.500 5 0" stroke="{INK}" stroke-width="1.6" stroke-linecap="round" fill="none"/><circle cx="17.500" cy="-5" r="1.4" fill="{CRIM}"/>'
        f'<path d="M-22 -4C-16 3 0 2 8 -2" stroke="{STRIPE}" stroke-width="5" stroke-linecap="round" fill="none"/>')
