"""Next free date for a long video. Usage: next_date.py --weeks 2 [--start 2027-02-14] [--today JJJJ-MM-TT] <date of every lang / lang-neu video ...>
Earliest Sunday that is at least <weeks> weeks away from every planned long video (gaps are filled), not before --start and at least 3 days ahead (upload happens 2 days before)."""
import sys, datetime as D
a = sys.argv[1:]; o = {}
while "--" in " ".join(a):
    i = next(k for k, x in enumerate(a) if x.startswith("--")); o[a[i][2:]] = a[i + 1]; del a[i:i + 2]
P = D.date.fromisoformat; weeks = int(o.get("weeks", 2)); assert weeks in (1, 2, 3, 4)
taken = [P(x) for x in a]
d = max(P(o.get("start", "2027-02-14")), P(o["today"]) + D.timedelta(3) if "today" in o else D.date.today() + D.timedelta(3))
d += D.timedelta((6 - d.weekday()) % 7)
while any(abs((d - t).days) < 7 * weeks for t in taken):
    d += D.timedelta(7)
off = 2 if D.date(d.year, 3, 31) - D.timedelta((D.date(d.year, 3, 31).weekday() + 1) % 7) <= d < D.date(d.year, 10, 31) - D.timedelta((D.date(d.year, 10, 31).weekday() + 1) % 7) else 1
print(d.isoformat(), f"publish_at={d.isoformat()}T17:00:00+0{off}:00")
