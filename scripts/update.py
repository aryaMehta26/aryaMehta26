"""Redraws the profile art from live GitHub data. Needs GITHUB_TOKEN, or a saved response as argv[1]."""
import json, math, os, random, sys, urllib.request
from collections import Counter
from datetime import date, datetime, timezone
from cards import draw_cards
from draw import *

LOGIN = "aryaMehta26"
QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""

def fetch():
    if len(sys.argv) > 1: return json.load(open(sys.argv[1]))
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
                                 {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"]})
    r = json.load(urllib.request.urlopen(req, timeout=30))
    if r.get("errors"): sys.exit(str(r["errors"]))
    return r

user = fetch()["data"]["user"]
cal = user["contributionsCollection"]["contributionCalendar"]
weeks = [w["contributionDays"] for w in cal["weeks"]][-53:]
days = [d for w in cal["weeks"] for d in w["contributionDays"]]
total, active = cal["totalContributions"], sum(d["contributionCount"] > 0 for d in days)
best = run = 0
for d in days:
    run = run + 1 if d["contributionCount"] else 0
    best = max(best, run)

week = sum(d["contributionCount"] for d in days[-7:])
MOOD = os.environ.get("MOOD") or ("asleep" if week < 5 else "running" if week >= 30 else "walking")

def sun_altitude(t, lat=37.34, lon=-121.89):
    """Height of the sun over San Jose in degrees, good to about one degree."""
    n = t.timetuple().tm_yday + t.hour / 24 + t.minute / 1440
    g = 2 * math.pi * (n - 1) / 365.25
    decl = .006918 - .399912*math.cos(g) + .070257*math.sin(g) - .006758*math.cos(2*g) + .000907*math.sin(2*g)
    eot = 229.18 * (.000075 + .001868*math.cos(g) - .032077*math.sin(g) - .014615*math.cos(2*g) - .040849*math.sin(2*g))
    hour = math.radians((t.hour * 60 + t.minute + eot + 4 * lon) / 4 - 180); la = math.radians(lat)
    return math.degrees(math.asin(math.sin(la)*math.sin(decl) + math.cos(la)*math.cos(decl)*math.cos(hour))), math.sin(hour)

def sky_now():
    alt, side = sun_altitude(datetime.now(timezone.utc))
    return "night" if alt < -6 else "day" if alt > 8 else "sunrise" if side < 0 else "sunset"
SKY = os.environ.get("SKY") or sky_now()
SKIES = {"night": (INK, INK), "sunrise": ("#2b3a67", "#a85f7c"), "day": ("#1b5690", "#3f82b5"), "sunset": ("#2a1f4a", "#a8456a")}

def city():
    rnd = random.Random(26); W, H, G = 1200, 430, 365
    X0, P = 43, 21; n = [sum(d["contributionCount"] for d in w) for w in weeks]
    rows = [math.ceil(c / 4) for c in n]; step = min(5, 225 / max(max(rows), 1))
    hgt = [r * step + 7 if r else 0 for r in rows]
    note = PAPER if SKY != "night" else MUTED
    css, b = WALK_CSS, (f'<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="{SKIES[SKY][0]}"/><stop offset="1" stop-color="{SKIES[SKY][1]}"/></linearGradient></defs>'
                        f'<path d="M18 0H1182A18 18 0 0 1 1200 18V{G}H0V18A18 18 0 0 1 18 0Z" fill="url(#sky)"/>')
    for i in range(3 if SKY == "night" else 0):
        css += f".s{i}{{animation:tw {3+i}s ease-in-out infinite alternate}}"
        b += f'<path class="s{i}" d="' + "".join(f"M{rnd.randint(20,1180)} {rnd.randint(16,190)}h0" for _ in range(22)) + f'" stroke="{PAPER}" stroke-width="2" stroke-linecap="round" opacity=".5"/>'
    css += "@keyframes tw{from{opacity:.15}to{opacity:.6}}"
    if SKY == "night": b += f'<circle cx="1110" cy="68" r="27" fill="{PAPER}"/><circle cx="1099" cy="61" r="25" fill="{INK}"/>'
    elif SKY == "day": b += f'<circle cx="1110" cy="68" r="40" fill="{SUN}" opacity=".25"/><circle cx="1110" cy="68" r="28" fill="{SUN}"/>'
    else: b += f'<circle cx="{150 if SKY == "sunrise" else 1050}" cy="{G}" r="58" fill="{AMBER}"/><path d="M0 {G}H1200V412A18 18 0 0 1 1182 430H18A18 18 0 0 1 0 412Z" fill="{INK}"/>'
    if SKY == "day":
        css += ".cl{animation:cl 40s ease-in-out infinite alternate}@keyframes cl{from{transform:none}to{transform:translateX(70px)}}"
        b += '<g class="cl" fill="#fff" opacity=".28"><path d="M700 74h92a17 17 0 0 0-8-32a27 27 0 0 0-50-6a21 21 0 0 0-34 38Z"/><path d="M330 172h70a13 13 0 0 0-6-25a20 20 0 0 0-38-4a16 16 0 0 0-26 29Z"/></g>'
    b += text(f"{total:,} contributions in the past year", 43, 56, 34, "disp") + text("one lit window = one contribution, one building = one week", 43, 88, 19, "sans", note)
    for i, (c, h) in enumerate(zip(n, hgt)):
        x = X0 + i * P
        if h: b += f'<rect x="{x}" y="{G-h:.1f}" width="19" height="{h:.1f}" rx="2" fill="#20202a"/>'
    pts = "".join(f"M{X0+i*P+3.5+4*(j%4):.1f} {G-4-(j//4)*step:.1f}h0" for i, c in enumerate(n) for j in range(c))
    b += f'<path d="{pts}" stroke="{SUN}" stroke-width="2.7" stroke-linecap="square"/><path d="M30 {G}H1170" stroke="#4a4744" stroke-width="2"/>'
    seen = None
    for i, w in enumerate(weeks):
        m = w[0]["date"][:7]
        if seen and m != seen and i < 52: b += text(date.fromisoformat(w[0]["date"]).strftime("%b"), X0 + i * P, 397, 19, "sans", MUTED)
        seen = m
    top = n.index(max(n)); tx = X0 + top * P + 9
    side = -1 if top > 26 else 1
    b += text(f"best week: {n[top]}", tx + side * 20, G - hgt[top] + 14, 20, "sans", PAPER, "end" if side < 0 else "start")
    N = len(n); roof = [max(hgt[max(0, i-1):i+2]) for i in range(N)]; xy = [(X0 + i * P + 9, G - roof[i]) for i in range(N)]
    says = {"asleep": "quiet week, so she is asleep", "walking": "normal week, so she is out for a walk", "running": "big week, so she is running"}[MOOD]
    b += text(says.capitalize(), 1170, 419, 17, "sans", MUTED, "end") + text(f"San Jose sky: {SKY}", 30, 419, 17, "sans", MUTED)
    if MOOD == "asleep":
        css += ".z{animation:z 3.6s linear infinite}.z1{animation-delay:-1.2s}.z2{animation-delay:-2.4s}@keyframes z{0%{opacity:0;transform:translate(0,0)}25%{opacity:.9}100%{opacity:0;transform:translate(16px,-44px)}}.nap{transform-box:fill-box;transform-origin:50% 100%;animation:nap 2.8s ease-in-out infinite alternate}@keyframes nap{to{transform:scale(1.03,1.07)}}"
        cat = f'<g transform="translate({xy[top][0]} {G - hgt[top]:.0f})">{sleeping_cat()}' + "".join(text("z", 24 + i * 7, -26 - i * 10, 17 + i * 3, "disp", PAPER, cls=f"z z{i}") for i in range(3)) + "</g>"
        does = "sleeps on the tallest building"
    else:
        # she follows the roofline and leaps between buildings
        kf = f"0%{{opacity:0;transform:translate({xy[0][0]}px,{xy[0][1]:.0f}px)}}2%{{opacity:1}}"
        for i, (x, y) in enumerate(xy):
            t = 2 + 95 * i / (N - 1); kf += f"{t:.2f}%{{opacity:1;transform:translate({x}px,{y:.0f}px)}}"
            if i < N - 1 and abs(xy[i+1][1] - y) > 12: kf += f"{t+47/(N-1):.2f}%{{transform:translate({x+P/2}px,{min(y, xy[i+1][1])-16:.0f}px)}}"
        kf += f"100%{{opacity:0;transform:translate({xy[-1][0]}px,{xy[-1][1]:.0f}px)}}"
        fast = MOOD == "running"
        css += f".walk{{transform:translate({xy[top][0]}px,{xy[top][1]:.0f}px);animation:walk {11 if fast else 30}s linear infinite}}@keyframes walk{{{kf}}}"
        if fast: css = css.replace(".5s ", ".2s ").replace("-0.25s", "-0.1s")
        cat = f'<g class="walk">{walking_cat()}</g>'; does = ("runs" if fast else "walks") + " along the rooftops"
    svg("city.svg", W, H, f"{total} contributions in the past year drawn as a city, one building per week, under a San Jose {SKY} sky. The cat {does}. Best week: {n[top]}.", css, b + cat)

def cup(x, y, c, cls=""):
    k = f' class="{cls}"' if cls else ""
    return (f'<g transform="translate({x} {y})"><g{k}><path d="M-24 -84C-52 -86 -48 -46 -18 -48M24 -84C52 -86 48 -46 18 -48" stroke="{c}" stroke-width="6" fill="none"/>'
            f'<path d="M-28 -96H28C28 -58 20 -36 5 -32V-16H20V0H-20V-16H-5V-32C-20 -36 -28 -58 -28 -96Z" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M-17 -86C-17 -66 -13 -54 -7 -48" stroke="#fff" stroke-opacity=".55" stroke-width="5" stroke-linecap="round" fill="none"/></g></g>')

def shelf():
    Y = 222; busiest = max(d["contributionCount"] for d in days)
    items = [(110, f"{total:,}", "contributions", SUN), (300, str(user["repositories"]["totalCount"]), "public repos", MINT), (480, f"{busiest}", "in one day", ICE),
             (660, f"{best} days", "longest streak", AMBER), (1056, "1,000", "crash tests passed", CRIM)]
    b = f'<rect x="30" y="{Y}" width="1088" height="12" rx="4" fill="#6b4a2e"/><path d="M150 {Y+12}v14M980 {Y+12}v14" stroke="#4a3320" stroke-width="10" stroke-linecap="round"/>'
    for x, v, l, c in items:
        b += cup(x, Y, c, "fall" if v == "1,000" else "") + text(v, x, 296, 40, "disp", PAPER, "middle") + text(l, x, 328, 21, "sans", MUTED, "middle")
    paw = f'<path class="paw" d="M2 -24C24 -32 44 -31 58 -26" stroke="{FUR}" stroke-width="13" stroke-linecap="round" fill="none"/>'
    css = SIT_CSS + (".paw{animation:paw 8s ease-in-out infinite}@keyframes paw{0%,28%{transform:translate(-16px,16px)}33%{transform:none}37%{transform:translate(-14px,4px)}42%{transform:translate(8px,0)}46%,48%{transform:translate(26px,2px)}56%,100%{transform:translate(-16px,16px)}}"
        ".fall{animation:fall 8s infinite}@keyframes fall{0%,32%{transform:none}34%,41%{transform:translateX(9px);animation-timing-function:ease-in}47%{transform:translate(50px,0) rotate(18deg);animation-timing-function:cubic-bezier(.5,0,.9,.6)}58%{opacity:1;transform:translate(104px,230px) rotate(170deg)}58.1%{opacity:0;transform:translate(96px,230px) rotate(170deg)}72%{opacity:0;transform:translateY(-190px);animation-timing-function:ease-in}72.1%{opacity:1;transform:translateY(-190px);animation-timing-function:ease-in}80%{transform:none}83%{transform:translateY(-14px)}86%,100%{opacity:1;transform:none}}")
    svg("shelf.svg", 1200, 360, f"Trophy shelf: {total} contributions this year, {items[1][1]} public repos, {busiest} contributions in one day, longest streak {best} days, 1,000 crash tests passed. The cat pushes the last trophy off and it comes back.",
        css, b + orange_cat(930, Y, 1.25, paw))

def yarn():
    size = Counter()
    for r in user["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            if e["node"]["name"] not in ("Jupyter Notebook", "HTML", "CSS"): size[e["node"]["name"]] += e["size"]
    tot = sum(size.values()); W, H, G = 1200, 330, 262
    fixed = {"Python": "#3987e5", "TypeScript": "#d95926", "JavaScript": "#199e70", "Go": "#c98500"}
    css, b, x = WALK_CSS, text("Code in my public repos, by size", 43, 54, 30, "disp"), 60
    for i, (lang, c) in enumerate(fixed.items()):
        p = size[lang] / tot; r = 104 * math.sqrt(p); cx = x + max(r, 78); x = cx + max(r, 78) + 44; y = G - r
        css += f".y{i}{{transform-box:fill-box;transform-origin:50% 50%;animation:y {7+i}s ease-in-out infinite alternate}}"
        arcs = "".join(f'<ellipse rx="{r*.96:.1f}" ry="{r*f:.1f}" transform="rotate({a})"/>' for a, f in ((20, .3), (20, .62), (100, .35), (100, .68), (150, .5)))
        b += (f'<path d="M{cx:.0f} {G}q30 4 {r*.8+34:.0f} -2" stroke="{c}" stroke-width="3" stroke-linecap="round" fill="none"/><g transform="translate({cx:.1f} {y:.1f})"><g class="y{i}"><circle r="{r:.1f}" fill="{c}"/>'
              f'<g fill="none" stroke="{INK}" stroke-opacity=".35" stroke-width="2.2">{arcs}</g></g></g>') + text(f"{lang} {p:.0%}", cx, 300, 22, "sans", PAPER, "middle")
    css += "@keyframes y{from{transform:rotate(-14deg)}to{transform:rotate(26deg)}}.pat{animation:pat 2.4s ease-in-out infinite}@keyframes pat{0%,60%,100%{transform:none}75%{transform:translate(-12px,0)}}"
    b += f'<path d="M30 {G+3}H1170" stroke="#4a4744" stroke-width="2"/><g transform="translate(1030 {G+2}) scale(-2.6 2.6)"><g class="pat">{walking_cat()}</g></g>'
    svg("yarn.svg", W, H, "Languages by code size in public repos: " + ", ".join(f"{l} {size[l]/tot:.0%}" for l in fixed), css.replace(".5s ", "1.4s "), b)

city(); shelf(); yarn(); draw_cards()
print(f"total {total}, active days {active}, longest streak {best}, last 7 days {week}, cat {MOOD}, sky {SKY}")
