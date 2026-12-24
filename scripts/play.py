"""Records one visitor action and redraws its card.
Usage: play.py kill RESULT.json REPLY.md | play.py feed REPLY.md. The visitor's login comes from the PLAYER variable."""
import json, os, re, sys
from datetime import datetime, timezone
from cards import STATE, draw_cards, load

who = os.environ["PLAYER"]
if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", who): sys.exit("unexpected login")
now = datetime.now(timezone.utc).isoformat(timespec="seconds")
s = load(); action = sys.argv[1]
if action == "kill":
    r = json.load(open(sys.argv[2]))
    s["kills"] += 1; s["writes"] += r["acked"]; s["lost"] += r["lost"]
    s["last_kill"] = {"by": who, "at": now, **r}
    reply = f"StrataDB had acknowledged {r['acked']:,} writes when it was killed with SIGKILL. It reopened in {r['recovery_ms']:.1f} ms.\n\n"
    reply += ("Every acknowledged write was still there." if not r["lost"] else f"**{r['lost']:,} acknowledged writes were lost. That is a bug, and you found it.**")
    reply += f"\n\nThat was visitor kill number {s['kills']:,}. The code that ran is in [crash/main.go](../blob/main/crash/main.go)."
elif action == "feed":
    s["meals"] += 1; s["fed_at"] = now
    s["fed_by"] = [who] + [w for w in s["fed_by"] if w != who][:4]
    reply = f"She ate it. That was meal number {s['meals']:,}, and your name is next to the bowl."
else: sys.exit("unknown action")
STATE.write_text(json.dumps(s, indent=2) + "\n")
open(sys.argv[-1], "w").write(reply + "\n")
draw_cards()
