"""Draws the career path, the small project cards and the article covers, with the same isometric kit as projects.py."""
from projects import *
from projects import defs

VIOLET = "#a48bff"

def wrap(s, size, room, font="sans"):
    out = [""]
    for w in s.split():
        t = (out[-1] + " " + w).strip()
        if width(t, size, font) <= room: out[-1] = t
        else: out.append(w)
    return out

def page(name, w, h, gap, title, css, body):
    css += "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    (ASSETS / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h + gap}" role="img"><title>{title}</title><style>{css}</style>{body}</svg>\n')

class Scene(Panel):
    def go(s, inner, dx, dy, phase, a=4, b=92):
        """Travels (dx, dy) in a straight line, fading at both ends; phase (0 to 1) spaces out copies and places the still frame."""
        s.n += 1; k = f"g{s.n}"; f = max(0, min(1, (phase * 100 - a) / (b - a)))
        s.css += f".{k}{{animation:{k} {s.T}s {-phase*s.T:.2f}s infinite linear}}@keyframes {k}{{0%{{opacity:0;transform:none}}{a}%{{opacity:1;transform:none}}{b}%{{opacity:1;transform:translate({dx:.1f}px,{dy:.1f}px)}}{min(b+4,99)}%,100%{{opacity:0;transform:translate({dx:.1f}px,{dy:.1f}px)}}}}"
        return f'<g class="{k}" transform="translate({dx*f:.1f} {dy*f:.1f})" opacity="{1 if a/100 <= phase <= b/100 else 0}">{inner}</g>'
    def bob(s, inner, dy, dur, delay=0):
        s.n += 1; k = f"b{s.n}"
        s.css += f".{k}{{animation:{k} {dur}s {-delay:.2f}s infinite alternate cubic-bezier(.37,0,.63,1)}}@keyframes {k}{{to{{transform:translateY({dy}px)}}}}"
        return f'<g class="{k}">{inner}</g>'
    def pop(s, inner, a, b=93, dy=-26):
        return s.anim(inner, [(0, 0, dy, 0), (a, 0, dy, 0), (a + 7, 0, 0, 1), (b, 0, 0, 1), (b + 4, 0, 0, 0), (100, 0, 0, 0)])

ball = lambda x, y, r, c: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.3:.1f}" fill="#fff" fill-opacity=".7"/>'
line = lambda g, a, b, c, o=.6, w=2, dash="": '<path d="M%.1f %.1fL%.1f %.1f" stroke="%s" stroke-opacity="%s" stroke-width="%s" stroke-linecap="round" %s/>' % (*g.p(*a), *g.p(*b), c, o, w, f'stroke-dasharray="{dash}"' if dash else "")

def house(g, x, y, c, s=1, lit=""):
    w, h = 1.3 * s, 1 * s; r = .85 * s
    A, B, C, D = (x, y, h), (x + w, y, h), (x + w, y + w, h), (x, y + w, h); t0, t1 = (x + w / 2, y, h + r), (x + w / 2, y + w, h + r)
    win = [(x + w * .3, y + w, h * .3), (x + w * .7, y + w, h * .3), (x + w * .7, y + w, h * .8), (x + w * .3, y + w, h * .8)]
    return g.solid(x, y, 0, w, w, h, mix(c, INK, .25)) + g.poly([D, C, t1], f'fill="{mix(c, INK, .42)}"') + g.poly([A, D, t1, t0], f'fill="{mix(c, "#ffffff", .32)}"') + g.poly([B, C, t1, t0], f'fill="{mix(c, INK, .1)}"') + g.poly(win, f'fill="{INK}" fill-opacity=".6"') + (lit % g.poly(win, f'fill="{SUN}"') if lit else "")

# ---------------------------------------------------------------- small scenes, one per project

def dataplatform(p, g, c):
    m = g.d(7.4, 0); cube = lambda col: g.solid(-4, -.35, 0, .7, .7, .7, col)
    b = g.poly([(-4.2, -.6, 0), (4.4, -.6, 0), (4.4, .6, 0), (-4.2, .6, 0)], 'fill="#fff" fill-opacity=".07"') + g.grid(-4, -3, 8, 6)
    raw = "".join(p.go(cube("#77737f"), m[0] * .5, m[1] * .5, i / 4, 4, 46) for i in range(4))
    n = g.d(3.7, 0); ok = "".join(p.go(f'<g transform="translate({n[0]:.1f} {n[1]:.1f})">{cube(c)}</g>', m[0] * .5, m[1] * .5, (i / 4 + .5) % 1, 4, 46) for i in range(4))
    return b + raw + g.glass(-.6, -1.4, 0, 1.2, 2.8, 2.3, c) + ok

def catalog(p, g, c):
    def table(x, y, z): return g.glass(x, y, z, 2.2, 2.2, .5, c, "".join(g.solid(x + .3 + i * .6, y + .3, z + .05, .4, 1.6, .2, mix(c, INK, .35)) for i in range(3)))
    kids = [(-3.6, 1.6), (-.6, 1.6), (2.4, 1.6)]; src = (.5, -2.2, 1.8); b = ""
    for i, (x, y) in enumerate(kids):
        e = (x + 1.1, y + 1.1, .5); q0, q1 = g.p(*src), g.p(*e)
        b += line(g, src, e, c, .5, 2, "2 6") + table(x, y, 0) + p.go(ball(*q0, 6, PAPER), q1[0] - q0[0], q1[1] - q0[1], .3 + i * .12, 10, 60)
    return b + p.bob(table(-.6, -3.3, 1.8), -7, 2.6)

def layover(p, g, c):
    pts = [(-3, 2.6), (-3, .4), (0, .4), (0, -1.6), (2.6, -1.6)]
    b = g.glass(-4, -3, -.4, 8, 6.6, .4, c) + "".join(g.solid(x, y, 0, w, d, h, mix(c, INK, .55)) for x, y, w, d, h in ((-3.6, -2.5, 2.6, 1.8, .8), (1, .2, 2.4, 1.4, .6), (-2, 1.6, 2.6, 1.2, .5)))
    b += '<path d="M' + "L".join("%.1f %.1f" % g.p(*q) for q in pts) + f'" fill="none" stroke="{PAPER}" stroke-width="3" stroke-dasharray="1 8" stroke-linecap="round"/>'
    o = g.p(*pts[0]); b += p.anim(ball(*o, 8, PAPER), [(0, 0, 0, 0), (4, 0, 0, 1)] + [(4 + i * 18, g.p(*q)[0] - o[0], g.p(*q)[1] - o[1], 1) for i, q in enumerate(pts) if i] + [(92, g.p(*pts[-1])[0] - o[0], g.p(*pts[-1])[1] - o[1], 1), (97, 0, 0, 0), (100, 0, 0, 0)], ease=INOUT)
    x, y = g.p(*pts[-1]); return b + p.bob(f'<path d="M{x:.0f} {y-4:.0f}C{x-34:.0f} {y-44:.0f} {x-24:.0f} {y-80:.0f} {x:.0f} {y-80:.0f}S{x+34:.0f} {y-44:.0f} {x:.0f} {y-4:.0f}Z" fill="{CRIM}"/><circle cx="{x:.0f}" cy="{y-52:.0f}" r="10" fill="{PAPER}"/>', -9, 1.3)

def pacific(p, g, c):
    good, bad = g.solid(-4.6, .9, 0, .7, .7, .7, c), g.solid(-4.6, -1.2, 0, .7, .7, .7, CRIM); m = g.d(8.4, 0); s = g.d(4.4, 0)
    b = g.grid(-5, -2, 10, 4)
    b += p.go(bad, *s, .4, 4, 62) + p.go(good, *m, .3, 4, 92)
    return b + "".join(g.glass(-3 + i * 1.35, -1.8, 0, .16, 3.8, 2.4, CRIM if i == 2 else c) for i in range(5))

def release(p, g, c):
    b = g.glass(-4, -3.1, -.4, 8, 6.2, .4, c)
    for i in range(12):
        x, y = -3.6 + (i % 4) * 1.9, -2.7 + (i // 4) * 1.95
        b += g.solid(x, y, 0, 1.4, 1.4, .5, "#34343f") + p.pop(g.solid(x, y, 0, 1.4, 1.4, .9, mix(c, MINT, i / 11)), 3 + i * 6, dy=0)
    return b

def rag(p, g, c):
    g = Iso(g.cx - 14, g.cy + 24, g.u); b = ""; out = g.d(2.6, 0)
    for i in range(6):
        z = i * .75; pg = g.solid(-2.6, -2, z, 3.6, 4, .16, mix("#8d8997", INK, .35)) + "".join(g.poly([(-2.2, -1.5 + j * .75, z + .17), (.4 - (j % 2) * .8, -1.5 + j * .75, z + .17), (.4 - (j % 2) * .8, -1.25 + j * .75, z + .17), (-2.2, -1.25 + j * .75, z + .17)], 'fill="#fff" fill-opacity=".35"') for j in range(4))
        if i == 3:
            hit = g.solid(-2.6, -2, z, 3.6, 4, .2, c) + "".join(g.poly([(-2.2, -1.5 + j * .75, z + .21), (.4, -1.5 + j * .75, z + .21), (.4, -1.2 + j * .75, z + .21), (-2.2, -1.2 + j * .75, z + .21)], f'fill="{INK}" fill-opacity=".55"') for j in range(4))
            pg = p.anim(hit, [(0, 0, 0, 1), (20, 0, 0, 1), (40, *out, 1), (80, *out, 1), (96, 0, 0, 1), (100, 0, 0, 1)], f'transform="translate({out[0]:.1f} {out[1]:.1f})"', INOUT)
        b += pg
    return b

def twinmind(p, g, c):
    b = g.glass(-4.4, -1, -.4, 8.8, 2, .4, c)
    for i, h in enumerate((1, 2.2, 1.5, 3, 2, 3.3, 1.4, 2.4, 1.1)):
        k = f"v{i}"; p.css += f".{k}{{transform-box:fill-box;transform-origin:50% 100%;animation:v {.7 + (i * 7 % 5) * .14:.2f}s {-i*.23:.2f}s infinite alternate ease-in-out}}"
        b += f'<g class="{k}">{g.solid(-4 + i * .92, -.4, 0, .6, .8, h, mix(c, VIOLET, i / 8))}</g>'
    p.css += "@keyframes v{from{transform:scaleY(.35)}to{transform:scaleY(1)}}"
    for i in range(3):
        x, y = g.cx - 40 + i * 36, g.cy - 122 + i * 24
        b += p.pop(f'<rect x="{x}" y="{y}" width="92" height="32" rx="9" fill="#23232c" stroke="{c}" stroke-width="1.5"/><path d="M{x+14} {y+12}h54M{x+14} {y+21}h36" stroke="{PAPER}" stroke-width="3.5" stroke-linecap="round" stroke-opacity=".85"/>', 8 + i * 14, dy=12)
    return b

def email(p, g, c):
    b = g.glass(-3.4, -3, -.5, 6.8, 6, .5, c) + g.solid(-2.9, -2.5, 0, 5.8, 5, .14, "#e6e1d6")
    for i, L in enumerate((2.2, 4.6, 4.2, 4.8, 3)):
        y = -2 + i * .85; b += p.pop(g.solid(-2.4, y, .15, L, .32, .1, c if i == 0 else "#5a5666"), 6 + i * 11, dy=0)
    x, y = g.p(1.6, 1.6, .2); return b + p.pop(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="21" fill="{MINT}"/><path d="M{x-9:.0f} {y+1:.0f}l6 7 12-14" stroke="{INK}" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>', 66)

def trustguard(p, g, c):
    b = g.glass(-3.8, -3.2, -.4, 7.6, 6.4, .4, c); bad = {3, 6, 13, 17}
    for i in range(20):
        x, y = -3.4 + (i % 5) * 1.42, -2.8 + (i // 5) * 1.5
        if i in bad: b += p.anim(g.solid(x, y, 0, 1.05, 1.05, .7, CRIM), [(0, 0, 0, 1), (18 + i * 2, 0, 0, 1), (24 + i * 2, 0, -46, 1), (34 + i * 2, 0, -84, 0), (92, 0, 0, 0), (97, 0, 0, 1), (100, 0, 0, 1)])
        else: b += g.solid(x, y, 0, 1.05, 1.05, .7, c)
    return b

def wattwise(p, g, c):
    b = g.grid(-4, -4, 8, 8, 2); hub = g.p(0, 0, 1.2); sites = [(-3.4, -3.4, 2.4), (2, -3.4, 1.6), (-3.4, 2, 1.8), (2, 2, 1.4)]; dots = ""
    for i, (x, y, h) in enumerate(sites):
        if i == 3: b += g.glass(-.9, -.9, 0, 1.8, 1.8, 1.2, c, g.solid(-.45, -.45, 0, .9, .9, .7, PAPER))
        q = g.p(x + .7, y + .7, h + .2); b += line(g, (x + .7, y + .7, 0), (0, 0, 0), c, .5, 2, "2 7") + g.solid(x, y, 0, 1.4, 1.4, h, mix(c, INK, .3)) + "".join(g.poly([(x + .25 + j * .55, y + 1.4, z), (x + .55 + j * .55, y + 1.4, z), (x + .55 + j * .55, y + 1.4, z + .3), (x + .25 + j * .55, y + 1.4, z + .3)], f'fill="{SUN}" fill-opacity=".9"') for j in range(2) for z in (.3, .85))
        dots += p.go(ball(*q, 6, PAPER), hub[0] - q[0], hub[1] - q[1], .25 + i * .06, 6, 50)
    return b + dots

def netflix(p, g, c):
    b = g.glass(-4.2, -1.3, -.4, 8.6, 2.6, .4, c)
    for i, h in enumerate((1.1, 1.7, 3.9, 1.4, .9)):
        x = -3.8 + i * 1.65; hit = i == 2; k = f"n{i}"
        p.css += f".{k}{{transform-box:fill-box;transform-origin:50% 100%;animation:{k} {p.T}s infinite {OUT}}}@keyframes {k}{{0%,{6+i*3}%{{transform:scaleY(.3)}}{30+i*3}%,90%{{transform:none}}100%{{transform:scaleY(.3)}}}}"
        b += f'<g class="{k}">{g.solid(x, -.65, 0, 1.2, 1.3, h, CRIM if hit else "#55515e")}</g>'
    x, y = g.p(.1, 0, 5.1); return b + p.pop(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="{PAPER}"/><path d="M{x-6:.0f} {y-10:.0f}l17 10-17 10Z" fill="{CRIM}"/>', 40)

def hopes(p, g, c):
    b = g.glass(-4, -3.6, -.4, 8, 7.4, .4, c)
    for i, (x, y) in enumerate(((-3.2, -2.9), (-.5, -2.9), (2.1, -2.9), (-3.2, .2), (-.5, .2), (2.1, .2))):
        b += house(g, x, y, c, 1.15, p.show("%s", 6 + i * 9, 94, True))
    return b

def hyrzilla(p, g, c):
    b = g.glass(-4, -1.6, -.4, 8, 3.2, .4, c)
    for i, x in enumerate((-3, 0, 3)):
        X, Y = g.p(x, 0, 0); hit = i == 1; col = c if hit else "#6b6775"
        who = f'<path d="M{X-19:.0f} {Y:.0f}C{X-19:.0f} {Y-46:.0f} {X+19:.0f} {Y-46:.0f} {X+19:.0f} {Y:.0f}A19 8 0 0 1 {X-19:.0f} {Y:.0f}Z" fill="{col}"/>' + ball(X, Y - 54, 16, col)
        b += f'<ellipse cx="{X:.0f}" cy="{Y+3:.0f}" rx="24" ry="11" fill="{INK}" fill-opacity=".5"/>' + (p.anim(who, [(0, 0, 0, 1), (20, 0, 0, 1), (36, 0, -34, 1), (86, 0, -34, 1), (97, 0, 0, 1), (100, 0, 0, 1)], 'transform="translate(0 -34)"', INOUT) if hit else who)
    return b

def portfolio(p, g, c):
    g = Iso(g.cx - 12, g.cy + 42, g.u)
    b = g.glass(-3.6, -.35, 0, 7.2, .5, 5, c); f = lambda x, z, W, h, col, o=1: g.poly([(x, .16, z), (x + W, .16, z), (x + W, .16, z + h), (x, .16, z + h)], f'fill="{col}" fill-opacity="{o}"')
    b += f(-3.6, 4.4, 7.2, .6, "#fff", .16) + "".join('<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s"/>' % (*g.p(-3.2 + i * .5, .16, 4.7), k) for i, k in enumerate((CRIM, SUN, MINT)))
    for i, (x, z, W, h, col) in enumerate(((-3.1, 3.2, 3.6, .7, PAPER), (-3.1, 2.6, 2.6, .3, "#8d8997"), (-3.1, .5, 1.9, 1.6, c), (-.9, .5, 1.9, 1.6, VIOLET), (1.3, .5, 1.9, 1.6, CRIM))): b += p.pop(f(x, z, W, h, col), 5 + i * 9, dy=-14)
    return b

CARDS = [  # file, name, what it does, built with, colour, scene, unit, loop seconds
    ("layover", "LayoverOS", "Agents that help stranded travelers, with memory that survives a restart. Team hackathon project.", "LangGraph, MongoDB", ICE, layover, 21, 9),
    ("pacific", "Pacific Security Gateway", "Screens questions before they reach a company LLM, even harmless ones that add up to a leak.", "Python, Ollama", MINT, pacific, 21, 6),
    ("dataplatform", "Data Platform", "Batch ETL on Kubernetes with data-quality rules, metrics and runbooks.", "Airflow, Spark", ICE, dataplatform, 23, 6),
    ("catalog", "Metadata Catalog", "Collects dataset metadata, lineage and quality checks automatically.", "dbt, Great Expectations", VIOLET, catalog, 22, 6),
    ("release", "AI Release Pipelines", "A 12-step agent pipeline that scores whether a release is ready to ship.", "Next.js, TypeScript", VIOLET, release, 21, 8),
    ("rag", "Enterprise RAG", "Finds the right page in your documents, then answers from it.", "FastAPI, pgvector, React", AMBER, rag, 25, 7),
    ("twinmind", "TwinMind", "Listens to a meeting and keeps three suggestions on screen.", "JavaScript, Whisper", ICE, twinmind, 22, 7),
    ("email", "Email Drafting Agent", "Drafts replies for you to edit and send.", "React, TypeScript", AMBER, email, 23, 7),
    ("trustguard", "TrustGuard AI", "Finds fake reviews and ranks products by the trusted ones.", "PySpark, MLlib", SUN, trustguard, 22, 8),
    ("wattwise", "WattWise-FL", "Forecasts building energy use without pooling the raw data. Built with a teammate.", "Python, LightGBM", MINT, wattwise, 20, 6),
    ("netflix", "Netflix Popularity", "Predicts whether a show will be popular before it airs.", "scikit-learn", CRIM, netflix, 22, 7),
    ("sjhopes", "SJ Hopes", "Shelter map and case management for San Jose. Team hackathon project.", "Spring Boot, Next.js", SUN, hopes, 21, 9),
    ("hyrzilla", "Hyrzilla", "Website for a recruiting and job-search service.", "React, Vite", MINT, hyrzilla, 24, 6),
    ("portfolio", "Portfolio", "The source of arya-mehta.vercel.app.", "Next.js, TypeScript", VIOLET, portfolio, 23, 8),
]

def card(file, name, what, tech, c, scene, unit, T):
    W, H = 600, 300; p = Scene(name, "", c, T); g = Iso(452, 176, unit); art = scene(p, g, c)
    k = min(1, 380 / width(name, 34, "disp"))
    b = defs(c).replace('cx=".42" cy=".58" r=".55"', 'cx=".76" cy=".6" r=".5"') + f'</defs><rect width="{W}" height="{H}" rx="18" fill="{INK}"/><rect width="{W}" height="{H}" rx="18" fill="url(#sq)"/><rect width="{W}" height="{H}" rx="18" fill="url(#glow)"/>{art}<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="url(#rim)" stroke-width="1.5" stroke-opacity=".7"/>'
    b += text(name, 28, 56, 34 * k, "disp") + "".join(text(l, 28, 98 + i * 29, 21, "sans", "#cfcabf") for i, l in enumerate(wrap(what, 21, 258))) + text(tech, 28, 270, 19, "sans", c)
    page(f"card-{file}.svg", W, H, 12, f"{name}. {what} Built with {tech}.", p.css, b)

# ---------------------------------------------------------------- the path so far

def path():
    W, H = 1200, 400; p = Scene("", "", SUN, 14); u = 33; b = ""
    stops = [("2022", "Dupat Infotronicx", ["Data pipelines,", "1M+ records a day"], ICE), ("2024", "MeteoControl", ["Backend engineer,", "AWS and Airflow"], MINT), ("2025", "San Jose State", ["M.S. in Applied", "Data Science"], VIOLET), ("2026", "Building in Go", ["StrataDB and", "CloudGate"], SUN), ("Next", "Your team", ["Backend, data", "or applied AI"], CRIM)]
    at = [(132 + i * 234, 176 - i * 12) for i in range(5)]
    for (x0, y0), (x1, y1) in zip(at, at[1:]): b += f'<path d="M{x0+84} {y0-6}Q{(x0+x1)/2} {y0-64} {x1-84} {y1+4}" stroke="#fff" stroke-opacity=".3" stroke-width="2.5" stroke-dasharray="1 9" stroke-linecap="round" fill="none"/>'
    for i, ((yr, nm, ls, c), (x, y)) in enumerate(zip(stops, at)):
        g = Iso(x, y, u); box = g.glass(-1.35, -1.35, -.45, 2.7, 2.7, .45, c)
        if i == 0: box += "".join(g.solid(-1.05 + j * .72, -1.05, 0, .5, .5, .5 + j * .25, c) for j in range(3))
        if i == 1: box += "".join(g.solid(-1.05, -1.05, j * .42, 1.1, .9, .34, c) for j in range(3))
        if i == 2: box += "".join(g.solid(-1.05 + (j % 2) * .15, -1.05, j * .27, 1.3, .95, .24, mix(c, PAPER, .35 * (j % 2))) for j in range(4))
        if i == 3: box += "".join(g.glass(-1.1, -1.1, j * .55, 1.2, 1.2, .3, c, g.solid(-.9, -.9, j * .55, .7, .7, .2, c)) for j in range(3))
        if i == 4: box = p.bob(f'<ellipse cx="{x}" cy="{y}" rx="104" ry="58" fill="{c}" fill-opacity=".16"/>', -3, 1.2) + box
        ty = y + 90
        b += box + text(yr, x, ty, 30, "disp", c, "middle") + text(nm, x, ty + 34, 25, "sans", PAPER, "middle") + "".join(text(l, x, ty + 62 + j * 26, 20, "sans", "#b9b4aa", "middle") for j, l in enumerate(ls))
    # the cat goes stop to stop and stays at the end
    kf = []; foot = [(x + 8, y + 22) for x, y in at]
    for i, (x, y) in enumerate(foot):
        t = 3 + i * 17; kf += [(t, x, y), (t + 10, x, y)] if i < 4 else [(t, x, y), (95, x, y)]
        if i < 4: kf.append((t + 13.5, (x + foot[i+1][0]) / 2, y - 84))
    css = p.css + ".cat{transform:translate(%dpx,%dpx);animation:cat 14s infinite %s}@keyframes cat{" % (*foot[4], "cubic-bezier(.45,.05,.55,.95)") + f"0%{{opacity:0;transform:translate({foot[0][0]}px,{foot[0][1]}px)}}" + "".join(f"{t}%{{opacity:1;transform:translate({x:.0f}px,{y:.0f}px)}}" for t, x, y in kf) + f"99%,100%{{opacity:0;transform:translate({foot[4][0]}px,{foot[4][1]}px)}}}}" + WALK_CSS
    page("path.svg", W, H, 0, "Where I have been: 2022, data pipelines at Dupat Infotronicx. 2024, backend engineer at MeteoControl. 2025, M.S. in Applied Data Science at San Jose State. 2026, building StrataDB and CloudGate in Go. Next: a backend, data or applied AI role.", css,
         defs(SUN).replace('stop-opacity=".17"', 'stop-opacity=".08"') + f'</defs><rect width="{W}" height="{H}" rx="18" fill="{INK}"/><rect width="{W}" height="{H}" rx="18" fill="url(#sq)"/><rect width="{W}" height="{H}" rx="18" fill="url(#glow)"/><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="url(#rim)" stroke-width="1.5" stroke-opacity=".7"/>{b}<g class="cat"><g transform="scale(1.55)">{walking_cat()}</g></g>')

# ---------------------------------------------------------------- article covers

def cover(file, w, h, gap, bg, bg2, c, T, lines, size, sub, scene, title):
    """A solid-colour cover: big headline, slow drifting light, one 3D idea from the article."""
    p = Scene("", "", c, T); art = scene(p, c)
    p.css += ".l1{animation:l1 16s infinite alternate ease-in-out}.l2{animation:l1 21s infinite alternate-reverse ease-in-out}@keyframes l1{from{transform:translate(-60px,-20px)}to{transform:translate(90px,50px)}}"
    b = defs(c) + f'<linearGradient id="bg" x2="1" y2="1"><stop stop-color="{bg}"/><stop offset="1" stop-color="{bg2}"/></linearGradient><radialGradient id="lt"><stop stop-color="{c}" stop-opacity=".42"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient><clipPath id="cl"><rect width="{w}" height="{h}" rx="18"/></clipPath></defs>'
    b += f'<g clip-path="url(#cl)"><rect width="{w}" height="{h}" fill="url(#bg)"/><circle class="l1" cx="{w*.8:.0f}" cy="{h*.75:.0f}" r="{h*.75:.0f}" fill="url(#lt)"/><circle class="l2" cx="{w*.12:.0f}" cy="{h*1.05:.0f}" r="{h*.6:.0f}" fill="url(#lt)" opacity=".6"/><rect width="{w}" height="{h}" fill="url(#sq)"/>{art}</g>'
    lead = size * 1.12; m = 48 if w > 700 else 30; y0 = 48 + size if w > 700 else 28 + size
    for i, l in enumerate(lines): b += text(l, m, y0 + i * lead, size, "disp", "#fff")
    b += text(sub, m, h - (44 if w > 700 else 26), 25 if w > 700 else 20, "sans", "#fff") + f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="1.5"/>'
    page(file, w, h, gap, title, p.css, b)

def gates(p, c):
    """Applied, online assessment, two interviews: the cube clears three gates and stops at the fourth."""
    g = Iso(690, 150, 37); xs = (1.2, 4.2, 7.2, 10.2); m = [g.d(x - 1.6, 0) for x in xs]; cube = g.solid(-.6, .55, 0, .9, .9, .9, SUN)
    b = g.poly([(-1.4, .2, 0), (12.2, .2, 0), (12.2, 1.8, 0), (-1.4, 1.8, 0)], 'fill="#fff" fill-opacity=".12"')
    e = g.d(xs[3] - .75, 0); go = p.anim(cube, [(0, 0, 0, 0), (4, 0, 0, 1)] + [(10 + i * 16, *m[i], 1) for i in range(3)] + [(26 + i * 16 - 5, *m[i], 1) for i in range(0)] + [(62, *e, 1), (65, e[0] - 16, e[1] - 9, 1), (68, *e, 1), (90, *e, 1), (96, *e, 0), (100, 0, 0, 0)], f'transform="translate({e[0]:.1f} {e[1]:.1f})"', "cubic-bezier(.45,.05,.55,.95)")
    # each gate has a far post behind the cube and a near post in front of it, with a beam on top
    far = near = ""
    for i, x in enumerate(xs):
        col = CRIM if i == 3 else "#ffffff"; far += g.solid(x, -.3, 0, .4, .4, 2.6, mix(col, "#2a4fc4", .15)); near += g.solid(x, 1.9, 0, .4, .4, 2.6, mix(col, "#2a4fc4", .15)) + g.solid(x, -.3, 2.6, .4, 2.6, .35, col)
        X, Y = g.p(x + .4, 2.3, 0); near += text(("Applied", "Assessment", "Round 1", "Round 2")[i], X - 26, Y + 30, 21, "sans", "#fff", "end")
    door = g.poly([(xs[3], .1, 0), (xs[3], 1.9, 0), (xs[3], 1.9, 2.6), (xs[3], .1, 2.6)], f'fill="{CRIM}" fill-opacity=".55" stroke="{CRIM}"')
    return b + far + door + go + near

def monorepo(p, c):
    g = Iso(420, 240, 26); b = ""; inside = "".join(g.solid(-1.9 + (i % 4), -1.9 + (i // 4 % 4), i // 16 * 1, .82, .82, .82, mix(c, "#ffffff", (i * 7 % 5) / 9)) for i in range(32))
    b += g.glass(-2.1, -2.1, -.1, 4.3, 4.3, 3.6, "#ffffff", inside); q = g.p(0, 0, 3.2)
    for i, (x, y) in enumerate(((566, 90), (598, 200), (500, 24), (584, 316), (548, 30), (190, 236))):
        k = Iso(x, y, 20); b += p.go(k.solid(-.5, -.5, 0, 1, 1, 1, (SUN, MINT, "#ffffff")[i % 3]), q[0] - x, q[1] - y, (i * .17 + .1) % 1, 4, 80)
    return b

def headers(p, c):
    g = Iso(420, 244, 25); pg = g.solid(-1.5, -1.5, 0, 3, 3, .3, "#ffffff") + "".join(g.solid(-1.1, -1.05 + i * .75, .3, 2.2 - i * .4, .35, .08, mix(c, INK, .3)) for i in range(3))
    b = g.glass(-2.4, -2.4, -.2, 4.8, 4.8, 2.6, "#ffffff", pg)
    for i, (x, y, dx, dy) in enumerate(((584, 136, -66, 40), (590, 316, -78, -40), (236, 300, 74, -36))):
        r = p.anim(Iso(x, y, 19).solid(-.5, -.5, 0, 1, 1, 1, CRIM), [(0, 0, 0, 0), (4 + i * 14, 0, 0, 0), (8 + i * 14, 0, 0, 1), (24 + i * 14, dx, dy, 1), (34 + i * 14, dx * .2, dy * .2 - 26, 1), (42 + i * 14, 0, -30, 0), (100, 0, 0, 0)], f'transform="translate({dx*.7:.0f} {dy*.7:.0f})"', "linear"); b += r
    return b

def crystal(p, c):
    g = Iso(424, 236, 21); X, Y = 424, 196
    b = g.solid(-2.3, -2.3, -1.2, 4.6, 4.6, .7, mix(c, INK, .45)) + f'<circle cx="{X}" cy="{Y}" r="102" fill="#fff" fill-opacity=".10"/>'
    for i, h in enumerate((1.1, 2, 4.2, 1.5)):
        k = f"n{i}"; p.css += f".{k}{{transform-box:fill-box;transform-origin:50% 100%;animation:{k} {p.T}s infinite {OUT}}}@keyframes {k}{{0%,{6+i*4}%{{transform:scaleY(.3)}}{34+i*4}%,90%{{transform:none}}100%{{transform:scaleY(.3)}}}}"
        b += f'<g class="{k}">{g.solid(-2.5 + i * 1.3, -.5, .2, .9, .9, h, SUN if i == 2 else "#ffffff")}</g>'
    return b + f'<circle cx="{X}" cy="{Y}" r="102" fill="url(#gt)" stroke="#fff" stroke-opacity=".75" stroke-width="2"/><path d="M{X-74} {Y-34}A82 82 0 0 1 {X-24} {Y-80}" stroke="#fff" stroke-width="8" stroke-opacity=".75" stroke-linecap="round" fill="none"/>'

def shelter(p, c):
    g = Iso(404, 236, 26); b = g.glass(-4.4, -3.4, -.4, 8.8, 7, .4, "#ffffff")
    for i, (x, y) in enumerate(((-3.6, -2.8), (-.7, -2.8), (2.2, -2.8), (-3.6, .6), (-.7, .6), (2.2, .6))): b += house(g, x, y, "#ffffff" if i % 2 else c, 1.25, p.show("%s", 5 + i * 9, 94, True))
    return b

def covers():
    cover("post-google.svg", 1200, 500, 14, "#1c3fae", "#0c1c5c", "#5f8bff", 11, ["I applied to", "Google. Here's", "everything that", "happened."], 62, "The assessment, both interviews and the rejection. June 2026", gates,
          "Article: I applied to Google SWE Intern for Summer 2026. Here is everything that happened.")
    s = dict(w=600, h=360, gap=12)
    cover("post-monorepo.svg", *s.values(), "#0e6b57", "#06302a", "#3fd6ae", 7, ["How Google manages", "terabytes of code"], 35, "June 2025", monorepo, "Article: How Google manages and deploys terabytes of code with thousands of engineers.")
    cover("post-headers.svg", *s.values(), "#7b1f3f", "#360b20", "#ff6f91", 8, ["The frontend security", "trick most devs miss"], 35, "July 2025", headers, "Article: Most developers miss this simple frontend security trick: secure headers.")
    cover("post-netflix.svg", *s.values(), "#53309e", "#22104f", "#a98bff", 8, ["A crystal ball for", "Netflix shows"], 35, "June 2025", crystal, "Article: Decoding the next big hit. How I built a crystal ball for Netflix content before it airs.")
    cover("post-sjhopes.svg", *s.values(), "#a3541a", "#4a2008", "#ffab5e", 9, ["Building SJ Hopes", "at SJ Hacks 2025"], 35, "April 2025", shelter, "Article: Building SJ Hopes at SJ Hacks 2025, a platform to connect shelter, support and opportunity.")

# ---------------------------------------------------------------- the button nobody should press

def danger():
    """A small red button, transparent around it so it sits on either GitHub theme."""
    W, H = 460, 124; x, w = 14, 432
    stripes = "".join(f'<path d="M{i} 14h18l-24 84h-18z"/>' for i in range(-10, W + 40, 36))
    sign = '<path d="M74 31L99 75H49Z" fill="#ffd21f" stroke="#ffd21f" stroke-width="8" stroke-linejoin="round"/><path d="M74 42v16" stroke="#1a0508" stroke-width="6" stroke-linecap="round"/><circle cx="74" cy="69" r="3.6" fill="#1a0508"/>'
    css = (".cap{animation:cap 2.8s cubic-bezier(.45,0,.55,1) infinite}@keyframes cap{0%,62%,100%{transform:none}72%,78%{transform:translateY(9px)}}"
           ".sign{transform-origin:74px 56px;animation:sign 2.8s ease-in-out infinite}@keyframes sign{0%,20%,52%,100%{transform:none}25%,35%,45%{transform:rotate(-9deg)}30%,40%,50%{transform:rotate(9deg)}}"
           ".halo{animation:halo 1.4s ease-in-out infinite alternate}@keyframes halo{from{opacity:.25}to{opacity:.8}}"
           "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    (ASSETS / "danger.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img"><title>Don\'t click here. It opens my portfolio.</title><style>{css}</style>'
        f'<defs><linearGradient id="r" x2="0" y2="1"><stop stop-color="#ff5a5f"/><stop offset=".5" stop-color="#e5141f"/><stop offset="1" stop-color="#b80712"/></linearGradient><clipPath id="c"><rect x="{x}" y="14" width="{w}" height="84" rx="20"/></clipPath></defs>'
        f'<rect class="halo" x="6" y="6" width="{W-12}" height="{H-12}" rx="28" fill="none" stroke="#ff2b36" stroke-width="5" opacity=".6"/>'
        f'<rect x="{x}" y="26" width="{w}" height="84" rx="20" fill="#5e0209"/>'
        f'<g class="cap"><g clip-path="url(#c)"><rect x="{x}" y="14" width="{w}" height="84" fill="#ffd21f"/><g fill="#1a0508">{stripes}</g></g>'
        f'<rect x="{x+9}" y="23" width="{w-18}" height="66" rx="13" fill="url(#r)"/><rect x="{x+20}" y="27" width="{w-40}" height="3" rx="1.5" fill="#fff" fill-opacity=".45"/>'
        f'<g class="sign" transform-origin="74 56">{sign}</g>{text("Don\'t click here", 118, 68, 35, "disp", "#ffffff")}</g></svg>\n')

if __name__ == "__main__":
    path(); covers(); danger()
    for c in CARDS: card(*c)
