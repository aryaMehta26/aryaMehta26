"""Draws the five featured-project panels: isometric 3D geometry worked out here, animated with CSS only."""
import json, math
from draw import *

OUT, INOUT = "cubic-bezier(.23,1,.32,1)", "cubic-bezier(.77,0,.175,1)"
W, H, TX = 1200, 740, 944  # panel size, left edge of the tile column

def mix(a, b, t):
    a, b = (tuple(int(c[i:i+2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#%02x%02x%02x" % tuple(round(p + (q - p) * t) for p, q in zip(a, b))

def defs(c):
    return f'''<defs><radialGradient id="glow" cx=".42" cy=".58" r=".55"><stop stop-color="{c}" stop-opacity=".17"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>
<linearGradient id="gt" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".22"/><stop offset=".5" stop-color="{c}" stop-opacity=".12"/><stop offset="1" stop-color="{c}" stop-opacity=".2"/></linearGradient>
<linearGradient id="gl" x2="0" y2="1"><stop stop-color="{c}" stop-opacity=".3"/><stop offset="1" stop-color="{c}" stop-opacity=".07"/></linearGradient>
<linearGradient id="gr" x2="0" y2="1"><stop stop-color="{c}" stop-opacity=".18"/><stop offset="1" stop-color="{c}" stop-opacity=".04"/></linearGradient>
<linearGradient id="tile" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".15"/><stop offset=".45" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="{c}" stop-opacity=".12"/></linearGradient>
<linearGradient id="rim" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".6"/><stop offset=".4" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="{c}" stop-opacity=".55"/></linearGradient>
<linearGradient id="glint"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<pattern id="sq" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#fff" stroke-opacity=".05"/></pattern>'''

class Iso:
    """x runs down to the right, y runs down to the left, z is up."""
    def __init__(s, cx, cy, u): s.cx, s.cy, s.u = cx, cy, u
    def p(s, x, y, z=0): return s.cx + (x - y) * .866 * s.u, s.cy + (x + y) * .5 * s.u - z * s.u
    def d(s, dx, dy, dz=0): return (dx - dy) * .866 * s.u, (dx + dy) * .5 * s.u - dz * s.u
    def poly(s, pts, attr): return '<path d="M' + "L".join("%.1f %.1f" % s.p(*q) for q in pts) + f'Z" {attr}/>'
    def faces(s, x, y, z, w, d, h):
        X, Y, Z = x + w, y + d, z + h
        return {"top": [(x,y,Z),(X,y,Z),(X,Y,Z),(x,Y,Z)], "left": [(x,Y,z),(X,Y,z),(X,Y,Z),(x,Y,Z)], "right": [(X,y,z),(X,Y,z),(X,Y,Z),(X,y,Z)],
                "floor": [(x,y,z),(X,y,z),(X,Y,z),(x,Y,z)], "bl": [(x,y,z),(x,Y,z),(x,Y,Z),(x,y,Z)], "br": [(x,y,z),(X,y,z),(X,y,Z),(x,y,Z)]}
    def solid(s, x, y, z, w, d, h, c):
        f = s.faces(x, y, z, w, d, h)
        return s.poly(f["top"], f'fill="{mix(c, "#ffffff", .3)}"') + s.poly(f["left"], f'fill="{mix(c, INK, .22)}"') + s.poly(f["right"], f'fill="{mix(c, INK, .48)}"')
    def glass(s, x, y, z, w, d, h, c, inside=""):
        """Back faces, then whatever is inside, then the front faces, so contents really sit in the glass."""
        f = s.faces(x, y, z, w, d, h); e = f'stroke="{c}" stroke-linejoin="round"'
        X, Y, Z = x + w, y + d, z + h
        lit = '<path d="M%.1f %.1fL%.1f %.1fL%.1f %.1f" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="1.8" stroke-linejoin="round"/>' % (*s.p(x, Y, Z), *s.p(X, Y, Z), *s.p(X, y, Z))
        return (s.poly(f["floor"], f'fill="{c}" fill-opacity=".10" {e} stroke-opacity=".3"') + s.poly(f["bl"], f'fill="{c}" fill-opacity=".05" {e} stroke-opacity=".22"') + s.poly(f["br"], f'fill="{c}" fill-opacity=".05" {e} stroke-opacity=".22"')
                + inside + s.poly(f["left"], f'fill="url(#gl)" {e} stroke-opacity=".6"') + s.poly(f["right"], f'fill="url(#gr)" {e} stroke-opacity=".6"') + s.poly(f["top"], f'fill="url(#gt)" {e} stroke-opacity=".7"') + lit)
    def grid(s, x, y, w, d, n=1):
        a = "".join("M%.1f %.1fL%.1f %.1f" % (*s.p(x + i, y), *s.p(x + i, y + d)) for i in range(0, w + 1, n)) + "".join("M%.1f %.1fL%.1f %.1f" % (*s.p(x, y + i), *s.p(x + w, y + i)) for i in range(0, d + 1, n))
        return f'<path d="{a}" stroke="#fff" stroke-opacity=".09" fill="none"/>'

class Panel:
    def __init__(s, name, tagline, accent, T): s.name, s.tag, s.c, s.T, s.css, s.b, s.n = name, tagline, accent, T, "", "", 0
    def anim(s, inner, frames, base="", ease=OUT):
        """frames: [(percent, dx, dy, opacity)], all on the panel's one clock so every part stays in step."""
        s.n += 1; k = f"a{s.n}"
        s.css += f".{k}{{animation:{k} {s.T}s infinite {ease}}}@keyframes {k}{{" + "".join(f"{p:.2f}%{{opacity:{o};transform:translate({x:.1f}px,{y:.1f}px)}}" for p, x, y, o in frames) + "}"
        return f'<g class="{k}"{" " + base if base else ""}>{inner}</g>'
    def show(s, inner, a, b, last=False):
        """Visible between a% and b%."""
        f = [(0, 0, 0, 0), (a, 0, 0, 0), (a + 2, 0, 0, 1), (b - 1.5, 0, 0, 1), (b, 0, 0, 0), (100, 0, 0, 0)]
        if a <= 0: f = [(0, 0, 0, 1)] + f[3:5] + [(99, 0, 0, 0), (100, 0, 0, 1)]
        return s.anim(inner, f, "" if last else 'opacity="0"')
    def status(s, items):
        for i, (label, a, b, c) in enumerate(items):
            s.b += s.show(f'<circle cx="56" cy="{H-51}" r="7" fill="{c}"/>' + text(label, 76, H - 42, 26, "sans", PAPER), a, b, i == len(items) - 1)
    def write(s, file, tiles, title):
        c = s.c; bg = defs(c)
        t = ""
        for i, (v, l1, l2) in enumerate(tiles):
            y = 40 + i * 226; k = min(1, 166 / width(v, 56, "disp"))
            bg += f'<clipPath id="c{i}"><rect x="{TX}" y="{y}" width="208" height="208" rx="22"/></clipPath>'
            t += (f'<rect x="{TX}" y="{y}" width="208" height="208" rx="22" fill="url(#tile)" stroke="url(#rim)" stroke-width="1.6"/>'
                  + text(v, TX + 20, y + 106, 56 * k, "disp", PAPER) + text(l1, TX + 20, y + 146, 23, "sans", "#c9c4ba") + text(l2, TX + 20, y + 175, 23, "sans", "#c9c4ba")
                  + f'<g clip-path="url(#c{i})"><path class="gn" style="animation-delay:{i*.14:.2f}s" transform="translate(-400 0)" d="M{TX} {y}h70l-60 208h-70Z" fill="url(#glint)"/></g>')
        s.css += f".gn{{animation:gn {s.T}s infinite {INOUT}}}@keyframes gn{{0%,62%{{transform:translate(-100px,0)}}76%,100%{{transform:translate(330px,0)}}}}"
        body = (bg + f'</defs><rect width="{W}" height="{H}" rx="18" fill="url(#sq)"/><rect width="{W}" height="{H}" rx="18" fill="url(#glow)"/><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="url(#rim)" stroke-width="1.5" stroke-opacity=".7"/>'
                + s.b + text(s.name, 48, 98, 66, "disp") + text(s.tag, 48, 138, 26, "sans", "#c9c4ba") + t)
        svg(file, W, H, title, s.css, body)

def stratadb():
    p = Panel("StrataDB", "A key-value storage engine in Go", SUN, 13); g = Iso(600, 0, 42)
    def level(cy): return Iso(600, cy, 42)
    top, wal, sst = level(208), level(352), level(496)
    cells = [(x, y) for y in (.7, 2.9) for x in (.6, 1.95, 3.3, 4.65)]
    lift = 352 - 208
    # sorted files on disk
    p.b += sst.glass(0, 0, 0, 6, 4.6, .55, ICE, "".join(sst.solid(.5 + i * .9, .6, .06, .55, 3.4, .22, mix(ICE, INK, .45)) for i in range(6)))
    log = "".join(p.anim(wal.solid(x, y, .1, .8, .8, .55, SUN), [(0, 0, -60, 0), (3 + i * 4, 0, -60, 0), (6 + i * 4, 0, 0, 1), (94, 0, 0, 1), (97, 0, 0, 0), (100, 0, 0, 0)]) for i, (x, y) in enumerate(cells))
    p.b += wal.glass(0, 0, 0, 6, 4.6, .75, SUN, log)
    mem = "".join(p.anim(top.solid(x, y, .1, .8, .8, .55, SUN), [(0, 0, -60, 0), (4 + i * 4, 0, -60, 0), (7 + i * 4, 0, 0, 1), (43, 0, 0, 1), (44.5, 0, 0, 0), (56 + i * 1.3, 0, lift, 0), (57 + i * 1.3, 0, lift, 1), (65 + i * 1.3, 0, 0, 1), (94, 0, 0, 1), (97, 0, 0, 0), (100, 0, 0, 0)]) for i, (x, y) in enumerate(cells))
    p.b += p.anim(top.glass(0, 0, 0, 6, 4.6, .75, SUN), [(0, 0, 0, 1), (43, 0, 0, 1), (44.5, 0, 0, .12), (54, 0, 0, .12), (58, 0, 0, 1), (100, 0, 0, 1)]) + mem
    p.b += p.show(top.glass(0, 0, 0, 6, 4.6, .75, CRIM), 42.5, 49)
    for lv, a, b in ((top, "Memtable", "in RAM, lost in a crash"), (wal, "Write-ahead log", "on disk, written first"), (sst, "Sorted files", "on disk or in S3")):
        x, y = lv.p(0, 4.6, .4)
        p.b += text(a, 48, y - 4, 27) + text(b, 48, y + 26, 21, "sans", "#b3aea4") + f'<path d="M{48 + max(width(a, 27), width(b, 21)) + 16:.0f} {y:.0f}H{x-10:.0f}" stroke="#fff" stroke-opacity=".28" stroke-dasharray="2 6" stroke-linecap="round"/>'
    p.status([("Writing", 0, 42, SUN), ("SIGKILL: memory is gone", 43, 55, CRIM), ("Replaying the log", 56, 74, SUN), ("Every acknowledged write is back", 75, 98, MINT)])
    p.write("stratadb.svg", [("1,000", "forced kills", "in CI"), ("0", "acknowledged", "writes lost"), ("31.8x", "durable writes", "with 80 writers")],
            "StrataDB. Writes go to the log and to memory. The process is killed, memory is lost, and the log replays every write. 1,000 forced kills in CI, 0 acknowledged writes lost, 31.8x durable write throughput with 80 writers.")

def cloudgate():
    p = Panel("CloudGate", "A multi-tenant API gateway in Go", MINT, 6); g = Iso(330, 250, 44); G, E = 6, 11.6
    lanes = (.4, 2.8, 5.2); p.b += g.grid(-1, -1, 15, 9)
    before = after = ""
    def run(y, c, off, ok):
        """One request: tenant to gate, then on to its upstream, or bounced with a 429."""
        nonlocal before, after
        q = lambda t: (t + off) % 100
        cube = g.solid(1.3, y + .35, 0, .62, .62, .62, c); m = g.d(G - 2.1, 0); n = g.d(E - 1.5, 0)
        def cyc(inner, fr):
            p.n += 1; k = f"r{p.n}"
            p.css += f".{k}{{animation:{k} {p.T}s {-off*p.T/100:.2f}s infinite linear}}@keyframes {k}{{" + "".join(f"{a:.1f}%{{opacity:{o};transform:translate({x:.1f}px,{yy:.1f}px)}}" for a, x, yy, o in fr) + "}"
            return p, k
        at = lambda t: (m[0] * t, m[1] * t)
        # still frame: spread the requests along the lane
        f = off / 100
        if ok:
            _, k = cyc("", [(0, 0, 0, 0), (4, *at(.08), 1), (44, *at(1), 1), (45, *at(1), 0), (100, *at(1), 0)])
            before += f'<g class="{k}" transform="translate({m[0]*min(1,f/.44):.1f} {m[1]*min(1,f/.44):.1f})" opacity="{1 if .04 < f < .44 else 0}">{cube}</g>'
            _, k = cyc("", [(0, *m, 0), (45, *m, 0), (46, *m, 1), (92, n[0]*.97, n[1]*.97, 1), (96, *n, 0), (100, *n, 0)])
            u = max(0, min(1, (f - .46) / .46)); after += f'<g class="{k}" transform="translate({m[0]+(n[0]-m[0])*u:.1f} {m[1]+(n[1]-m[1])*u:.1f})" opacity="{1 if .46 < f < .92 else 0}">{cube}</g>'
        else:
            _, k = cyc("", [(0, 0, 0, 0), (4, *at(.08), 1), (44, *at(1), 1), (54, m[0] - 34, m[1] - 78, 1), (66, m[0] - 74, m[1] - 40, 0), (100, 0, 0, 0)])
            before += f'<g class="{k}" transform="translate({m[0]*min(1,f/.44):.1f} {m[1]*min(1,f/.44):.1f})" opacity="{1 if .04 < f < .44 else 0}">{cube}</g>'
    for y in lanes: p.b += g.poly([(1, y + .2, 0), (E, y + .2, 0), (E, y + 1.1, 0), (1, y + 1.1, 0)], 'fill="#fff" fill-opacity=".045"')
    p.b += "".join(g.glass(-.6, y, 0, 1.4, 1.3, 1, CRIM if i == 1 else MINT, g.solid(-.3, y + .3, 0, .8, .7, .55, CRIM if i == 1 else mix(MINT, INK, .2))) for i, y in enumerate(lanes))
    for o in (8, 33, 58, 83): run(lanes[0], MINT, o, True)
    for i, o in enumerate(range(3, 100, 12)): run(lanes[1], CRIM, o, i % 4 == 1)
    for o in (20, 45, 70, 95): run(lanes[2], MINT, o, True)
    p.b += before + g.glass(G - .25, -.5, 0, .6, 7.7, 2.5, MINT) + after
    p.b += "".join(g.glass(E, y - .1, 0, 1.6, 1.5, 1.5, MINT, g.solid(E + .35, y + .25, 0, .85, .8, .8, mix(MINT, INK, .3))) for y in lanes)
    x, y = g.p(G, -.5, 2.5); p.b += text("Gate", x + 4, y - 46, 27, "sans", PAPER, "middle") + text("limits, breakers, caps", x + 4, y - 18, 21, "sans", "#b3aea4", "middle")
    x, y = g.p(-.6, lanes[2] + 1.3); p.b += text("Tenants", 48, 560, 27) + text("the red one is flooding", 48, 590, 21, "sans", "#b3aea4")
    p.b += text("Upstreams", 474, 668, 27, "sans", PAPER, "end") + text("never see the flood", 474, 697, 21, "sans", "#b3aea4", "end")
    x, y = g.p(G - 1.4, lanes[1], 2.9)
    for i in range(2): p.b += p.anim(f'<rect x="{x-82:.0f}" y="{y-29:.0f}" width="72" height="40" rx="10" fill="{INK}" fill-opacity=".85" stroke="{CRIM}"/>' + text("429", x - 46, y, 26, "mono", CRIM, "middle"), [(0, 0, 0, 0), (i * 50 + 4, 0, 14, 0), (i * 50 + 12, 0, 0, 1), (i * 50 + 32, 0, -6, 1), (i * 50 + 42, 0, -14, 0), (100, 0, -14, 0)], "" if i else 'opacity="0"')
    p.write("cloudgate.svg", [("11,240", "requests", "a second"), ("47.1 ms", "p99 latency", "at that load"), ("1", "replica, on", "an M2 Pro")],
            "CloudGate. Requests from three tenants reach a gate. The flooding tenant gets 429s while the others reach their upstreams. 11,240 requests a second at 47.1 ms p99 on one replica.")

def passpilot():
    p = Panel("PassPilot", "An AI agent that tunes LLVM passes", ICE, 12)
    names = ["loop-rotate", "licm", "indvars", "sroa", "instcombine"]
    for i, nm in enumerate(names):
        g = Iso(210, 470 - i * 62, 40); a = 3 + i * 7; c = mix(ICE, "#8f7bff", i / 4)
        x, y = g.p(4, 0, .4)
        core = "".join(g.solid(.5 + j * .85, .55, .05, .5, 2.9, .3, mix(c, INK, .3)) for j in range(4))
        lab = f'<path d="M{x+8:.0f} {y:.0f}h34" stroke="{c}" stroke-opacity=".7"/>' + text(nm, x + 54, y + 8, 25, "mono", PAPER)
        p.b += p.anim(g.glass(0, 0, 0, 4, 4, .7, c, core) + lab, [(0, 0, -70, 0), (a, 0, -70, 0), (a + 7, 0, 0, 1), (94, 0, 0, 1), (97, 0, 0, 0), (100, 0, 0, 0)])
    g = Iso(712, 262, 38); L = 6.1
    for i, (nm, sec, c, end) in enumerate((("clang -O3", "0.240 s", "#a7a39a", 78), ("agent", "0.229 s", ICE, 48 + 30 * .229 / .240))):
        y = i * 1.9; m = g.d(L - .9, 0)
        cube = g.solid(.1, y + .15, .05, .7, .7, .5, c)
        p.b += g.glass(0, y, 0, L, 1, .6, c, p.anim(cube, [(0, 0, 0, 1), (48, 0, 0, 1), (end, *m, 1), (95, *m, 1), (96, *m, 0), (97, 0, 0, 0), (100, 0, 0, 1)], f'transform="translate({m[0]:.1f} {m[1]:.1f})"', "linear"))
        x0, y0 = g.p(L, y + 1, 0) if i else g.p(L, y, .6)
        if i: p.b += text(nm, x0 - 12, y0 + 40, 25, "sans", PAPER, "end") + p.show(text(sec, x0 - 12, y0 + 70, 25, "mono", c, "end"), end, 96, True)
        else: p.b += text(nm, 700, 200, 25) + p.show(text(sec, 700, 232, 25, "mono", c), end, 96, True)
    p.status([("The agent picks five passes", 0, 46, ICE), ("Racing -O3 on quicksort", 47, 77, ICE), ("4% faster than -O3", 78, 98, MINT)])
    p.write("passpilot.svg", [("1.23x", "faster than", "-O3 on crc32"), ("1.12x", "faster than", "-O3 on sieve"), ("1.04x", "faster than -O3", "on quicksort")],
            "PassPilot. An agent stacks five LLVM passes, then races clang -O3 on quicksort: 0.229 s against 0.240 s. Its best results beat -O3 by 1.23x on crc32, 1.12x on sieve and 1.04x on quicksort.")

def gridsite():
    p = Panel("GridSite", "Where to charge electric trucks", AMBER, 14); cells = json.loads((HERE.parent / "data" / "gridsite.json").read_text())
    g = Iso(400, 232, 18.4); nx, ny = 30, 22
    col = {"A": AMBER, "B": "#d9705a", "C": "#7a4a78", "D": "#453a63"}
    p.b += g.glass(-.6, -.6, -.7, nx + 1, ny + 1, .6, AMBER) + g.grid(0, 0, nx, ny, 2); mx = nx + ny
    for i in range(14):
        a = i * 1.4
        p.css += f".w{i}{{transform-box:fill-box;transform-origin:50% 100%;animation:w{i} {p.T}s infinite {OUT}}}@keyframes w{i}{{0%,{a:.1f}%{{transform:scaleY(.12);opacity:.25}}{a+9:.1f}%,93%{{transform:none;opacity:1}}98%,100%{{transform:scaleY(.12);opacity:.25}}}}"
    names = {"Oakland": (-122.22, 37.77), "San Jose": (-121.89, 37.33), "Stockton": (-121.29, 37.96)}
    for x, y, s, t in cells:
        h = .3 + max(0, s - 20) / 74 * 5.4
        p.b += f'<g class="w{min(13, int((x + y) / mx * 14))}">{g.solid(x + .1, y + .1, 0, .8, .8, h, col[t])}</g>'
    for nm, (lo, la) in names.items():
        x, y = g.p((lo + 122.55) / .05, (38.17 - la) / .05, 5.8); w = width(nm, 23) + 26
        p.b += f'<path d="M{x:.0f} {y:.0f}V{y-34:.0f}" stroke="#fff" stroke-opacity=".7" stroke-width="1.5"/><rect x="{x-w/2:.0f}" y="{y-68:.0f}" width="{w:.0f}" height="36" rx="10" fill="{INK}" fill-opacity=".8" stroke="url(#rim)"/>' + text(nm, x, y - 42, 23, "sans", PAPER, "middle")
    x = 48
    for t, l in (("A", "best"), ("B", "good"), ("C", "fair"), ("D", "poor")):
        p.b += f'<rect x="{x}" y="{H-62}" width="20" height="20" rx="4" fill="{col[t]}"/>' + text(l, x + 30, H - 44, 24); x += 58 + width(l, 24)
    p.write("gridsite.svg", [("1,390+", "industrial sites", "scored"), ("7 days", "between data", "refreshes"), ("Live", "map you can", "open and search")],
            "GridSite. A 3D map of the Bay Area and Stockton. Each column is the best truck-charging site in that square, taller and brighter when it scores higher.")

def fraud():
    import random; rnd = random.Random(7)
    p = Panel("Fraud Intelligence", "Money laundering, found in a graph", CRIM, 11); g = Iso(480, 300, 40)
    p.b += g.glass(-.5, -.5, -.5, 9, 9, .4, CRIM) + g.grid(0, 0, 8, 8)
    ring = [(4 + 2.3 * math.cos(a), 4 + 2.3 * math.sin(a)) for a in (math.tau * i / 6 + .3 for i in range(6))]
    nodes = []
    for _ in range(4000):
        q = (rnd.uniform(.2, 7.8), rnd.uniform(.2, 7.8))
        if all(math.dist(q, o) > .95 for o in nodes + ring): nodes.append(q)
    allp = nodes + ring; edges = {tuple(sorted((i, j))) for i, a in enumerate(allp) for j in sorted(range(len(allp)), key=lambda j: math.dist(a, allp[j]))[1:3]}
    p.b += '<path d="' + "".join("M%.1f %.1fL%.1f %.1f" % (*g.p(*allp[i]), *g.p(*allp[j])) for i, j in edges) + '" stroke="#fff" stroke-opacity=".2" fill="none"/>'
    ball = lambda x, y, r, c: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.32:.1f}" fill="#fff" fill-opacity=".65"/>'
    p.b += "".join(ball(*g.p(*q), 7, "#77737f") for q in sorted(nodes, key=sum))
    up = 3.1 * g.u; P = [g.p(*q) for q in ring]
    stems = "".join(f'<path d="M{x:.1f} {y:.1f}V{y-up:.1f}" stroke="{CRIM}" stroke-opacity=".5" stroke-dasharray="2 6" stroke-linecap="round"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="11" ry="6" fill="{CRIM}" fill-opacity=".35"/>' for x, y in P)
    p.b += p.show(stems, 27, 93, True)
    hexa = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in P) + "Z"
    body = f'<path d="{hexa}" fill="url(#gt)" stroke="{CRIM}" stroke-width="3" stroke-linejoin="round"/>' + "".join(ball(x, y, 13, CRIM) for x, y in P)
    # money goes round the ring: one coin, six hops
    fr = [(0, 0, 0, 0), (34, 0, 0, 0)] + [(36 + i * 4.4, P[i % 6][0] - P[0][0], P[i % 6][1] - P[0][1], 1) for i in range(13)] + [(91, 0, 0, 0), (100, 0, 0, 0)]
    coin = p.anim(f'<circle cx="{P[0][0]:.1f}" cy="{P[0][1]:.1f}" r="9" fill="{SUN}" stroke="{INK}" stroke-width="2"/>', fr, ease=INOUT)
    p.b += p.anim(body + coin, [(0, 0, 0, .0), (6, 0, 0, 0), (14, 0, 0, 1), (22, 0, 0, 1), (34, 0, -up, 1), (91, 0, -up, 1), (97, 0, 0, 0), (100, 0, 0, 0)], f'transform="translate(0 {-up:.0f})"', INOUT)
    p.status([("Every account looks normal alone", 0, 13, "#77737f"), ("Six of them pay each other in a loop", 14, 33, CRIM), ("The ring stands out in the graph", 34, 97, CRIM)])
    p.write("fraud.svg", [("31.9M", "synthetic bank", "transactions"), ("0.30", "PR-AUC without", "the graph"), ("0.46", "PR-AUC with", "graph features")],
            "Fraud Intelligence. A laundering ring of six accounts lifts out of a transaction graph. 31.9M synthetic transactions. Graph features raise PR-AUC from 0.30 to 0.46.")

def recovery():
    """A squat, seen side-on, with the joint angle measured as it happens. The two reps share one clock with the angle chart."""
    p = Panel("Recovery Monitor", "Checks rehab exercises from video", MINT, 8); g = Iso(560, 392, 42)
    hold = [(0, 0), (14, 0), (26, 1), (32, 1), (44, 0), (52, 0), (64, 1), (70, 1), (82, 0), (100, 0)]  # 0 standing, 1 bottom of the squat
    def turn(inner, up, down):
        p.n += 1; k = f"t{p.n}"
        p.css += f".{k}{{animation:{k} {p.T}s infinite {INOUT}}}@keyframes {k}{{" + "".join(f"{t}%{{transform:rotate({up + (down - up) * v}deg)}}" for t, v in hold) + "}"
        return f'<g class="{k}" transform="rotate({down})">{inner}</g>'
    def body(c, w, op):
        bone = lambda l: f'<path d="M0 0V{-l}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
        j = lambda r=9: f'<circle r="{r}" fill="{PAPER}" stroke="{c}" stroke-width="4"/>'
        arm = f'<g transform="translate(0 -104)">' + turn(bone(52) + f'<g transform="translate(0 -52)">' + turn(bone(48) + '<g transform="translate(0 -48)">' + j(6) + "</g>", -4, -6) + j(7) + "</g>", 172, 58) + j() + "</g>"
        torso = f'<g transform="translate(0 -92)">' + turn(bone(112) + f'<circle cy="-146" r="23" fill="{c}"/>' + arm, 10, 98) + j() + "</g>"
        thigh = f'<g transform="translate(0 -88)">' + turn(bone(92) + torso, -10, -88) + j(11) + "</g>"
        return f'<g opacity="{op}"><path d="M-10 0H34" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' + turn(bone(88) + thigh, 4, 26) + j() + "</g>"
    x, y = g.p(3.5, 2.5)
    people = f'<g transform="translate({x-4:.0f} {y-12:.0f}) scale(.72)">{body(mix(MINT, INK, .55), 13, .8)}</g><g transform="translate({x-22:.0f} {y:.0f}) scale(.72)">{body(MINT, 15, 1)}</g>'
    p.b += g.glass(-.3, -.3, -.35, 7.6, 5.6, .3, MINT) + g.grid(0, 0, 7, 5) + g.glass(0, 0, 0, 7, 5, 6.2, MINT, people).replace('fill="url(#gt)"', 'fill="none"')
    # angle chart, drawn from the same timings
    X, Y, w, h = 48, 236, 236, 150
    pt = lambda t, v: (X + 20 + (w - 40) * t / 100, Y + 40 + v * 84)
    d = "M%.1f %.1f" % pt(0, 0)
    for (t0, v0), (t1, v1) in zip(hold, hold[1:]):
        (a, b), (c, e) = pt(t0, v0), pt(t1, v1); d += f"C{(a+c)/2:.1f} {b:.1f} {(a+c)/2:.1f} {e:.1f} {c:.1f} {e:.1f}"
    p.b += f'<rect x="{X}" y="{Y}" width="{w}" height="{h}" rx="18" fill="url(#tile)" stroke="url(#rim)" stroke-width="1.5"/><path d="{d}" stroke="{MINT}" stroke-width="3.5" fill="none" stroke-linecap="round"/>' + text("Knee angle", X, Y - 18, 27)
    p.css += f".ph{{animation:ph {p.T}s infinite linear}}@keyframes ph{{from{{transform:translateX(0)}}to{{transform:translateX({w-40}px)}}}}"
    p.b += f'<path class="ph" d="M{X+20} {Y+18}V{Y+h-14}" stroke="{PAPER}" stroke-width="2" stroke-opacity=".8"/>'
    p.b += text("Reps", X, Y + h + 58, 27)
    for i, (a, b) in enumerate(((0, 43), (44, 81), (82, 99))): p.b += p.show(text(str(i), X, Y + h + 118, 56, "disp", MINT), a, b, i == 2)
    p.status([("The video never leaves this box", 0, 99, MINT)])
    p.write("recovery.svg", [("99.2%", "of exercises", "recognized"), ("5.3", "degrees average", "knee error"), ("6", "AI models, all", "on the device")],
            "Recovery Monitor. A figure squats inside a glass box while a chart tracks the knee angle and reps are counted. 99.2% of exercises recognized, 5.3 degrees average knee-angle error, 6 AI models running on the device.")

if __name__ == "__main__":
    for f in (stratadb, cloudgate, passpilot, gridsite, fraud, recovery): f()
