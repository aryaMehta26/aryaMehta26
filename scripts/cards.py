"""Draws crash.svg and bowl.svg, the two cards visitors can play with, from data/play.json."""
import json
from datetime import datetime, timezone
from draw import *

STATE = HERE.parent / "data" / "play.json"
load = lambda: json.loads(STATE.read_text())

def fit(s, x, y, size, room, **kw):
    """Text that shrinks to fit, because a GitHub username can be 39 characters long."""
    return text(s, x, y, min(size, size * room / width(s, size, kw.get("font", "sans"))), **kw)

def button(label, x, y, w, color):
    return (f'<g class="btn"><rect x="{x}" y="{y}" width="{w}" height="64" rx="14" fill="{color}"/>'
            + text(label, x + w / 2, y + 42, 28, "disp", INK, "middle") + "</g>")

BTN = ".btn{animation:btn 2.6s ease-in-out infinite}@keyframes btn{0%,70%,100%{transform:none}80%{transform:translateY(4px)}}"

def crash(s):
    k, last = s["kills"], s["last_kill"]
    b = text("Kill my database", 43, 66, 40, "disp") + text("A real StrataDB gets SIGKILLed mid-write, then has to recover.", 43, 102, 21, "sans", MUTED)
    b += button("Kill it", 43, 136, 200, CRIM)
    if last:
        b += text(f"{k:,}", 43, 282, 54, "disp") + text("kill by visitors" if k == 1 else "kills by visitors", 43, 314, 21, "sans", MUTED)
        b += text(f"{s['lost']:,}", 300, 282, 54, "disp", CRIM if s["lost"] else MINT) + text("acknowledged writes lost", 300, 314, 21, "sans", MUTED)
        b += fit(f"@{last['by']} killed it after {last['acked']:,} writes.", 275, 162, 22, 520)
        b += text(f"{last['acked'] - last['lost']:,} came back in {last['recovery_ms']:.0f} ms.", 275, 193, 22)
    else:
        b += text("Nobody has killed it yet. Go first.", 275, 175, 22) + text("1,000", 43, 282, 54, "disp") + text("kills in CI so far, zero acknowledged writes lost", 43, 314, 21, "sans", MUTED)
    # the server, its light, and the cat sitting next to the plug
    b += '<rect x="830" y="90" width="150" height="206" rx="12" fill="#20202a" stroke="#3a3a46" stroke-width="2"/>'
    for i in range(4):
        y = 108 + i * 46
        b += f'<rect x="846" y="{y}" width="118" height="34" rx="6" fill="#15151b"/><circle class="led" cx="862" cy="{y+17}" r="5" fill="{MINT}"/><path d="M880 {y+17}h68" stroke="#3a3a46" stroke-width="4" stroke-linecap="round"/>'
    b += f'<path d="M760 298H1170" stroke="#4a4744" stroke-width="2"/><path d="M980 270C1000 270 1002 288 1022 284" stroke="{PAPER}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    css = SIT_CSS + BTN + ".led{animation:led 7s infinite}@keyframes led{0%,60%{fill:#8ef5c0}62%,78%{fill:#ff4b5c}80%,100%{fill:#8ef5c0}}"
    title = f"Kill my database. Visitors have killed StrataDB {k:,} times and {s['lost']:,} acknowledged writes were lost." if last else "Kill my database. Nobody has killed it yet. In CI it was killed 1,000 times with zero acknowledged writes lost."
    svg("crash.svg", 1200, 340, title, css, b + orange_cat(1080, 298, 1.2))

def bowl(s, now=None):
    now = now or datetime.now(timezone.utc)
    full = bool(s["fed_at"]) and (now - datetime.fromisoformat(s["fed_at"])).total_seconds() < 86400
    b = text("Feed the cat", 43, 66, 40, "disp")
    b += text("She has eaten in the last 24 hours. She will deny it." if full else "The bowl is empty and she is looking at you.", 43, 102, 21, "sans", MUTED)
    b += button("Feed her", 43, 136, 200, AMBER)
    m = s["meals"]
    b += text(f"{m:,}", 43, 282, 54, "disp") + text("meal so far" if m == 1 else "meals so far", 43, 314, 21, "sans", MUTED)
    if s["fed_by"]:
        b += text("Last fed by", 300, 160, 21, "sans", MUTED)
        for i, who in enumerate(s["fed_by"][:5]): b += fit("@" + who, 300, 192 + i * 29, 23, 380)
    else: b += text("Nobody has fed her yet.", 300, 175, 22)
    b += '<path d="M760 298H1170" stroke="#4a4744" stroke-width="2"/>'
    if full: b += f'<path d="M800 262C806 232 884 232 890 262Z" fill="{STRIPE}"/><g fill="{AMBER}"><circle cx="822" cy="252" r="8"/><circle cx="845" cy="244" r="9"/><circle cx="868" cy="252" r="8"/></g>'
    b += f'<path d="M784 260H906L892 292Q891 297 884 297H806Q799 297 798 292Z" fill="{CRIM}"/><ellipse cx="845" cy="260" rx="61" ry="7" fill="{"#a8323e" if not full else CRIM}"/>'
    who = ", ".join("@" + w for w in s["fed_by"][:5])
    svg("bowl.svg", 1200, 340, f"Feed the cat. {m:,} meals so far." + (f" Last fed by {who}." if who else " Nobody has fed her yet."), SIT_CSS + BTN, b + orange_cat(1010, 298, 1.45))

def draw_cards():
    s = load(); crash(s); bowl(s)

if __name__ == "__main__": draw_cards()
