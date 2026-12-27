#!/usr/bin/env python3
"""Render assets/stats.svg from the public GitHub contribution graph.

Usage: python3 scripts/stats.py <login>

Reads https://github.com/users/<login>/contributions, the page behind the graph
on a GitHub profile. It needs no token and includes the anonymous private counts
the profile shows. The GraphQL API breaks these down only for repositories the
token can read, so its numbers disagree with the profile.

If GitHub changes the page, this exits with an error and the old card stays.
"""
import datetime as dt, html, json, re, sys, urllib.request

KINDS = [("Commits", "commits"), ("Pull requests", "pull requests"),
         ("Code review", "code review"), ("Issues", "issues")]
GREENS = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]


def fetch(login):
    req = urllib.request.Request(f"https://github.com/users/{login}/contributions",
                                 headers={"User-Agent": "profile-stats"})
    return urllib.request.urlopen(req, timeout=30).read().decode()


def parse(page):
    total = re.search(r"([\d,]+)\s+contributions?\s+in the last year", page)
    mix = re.search(r'data-percentages="([^"]+)"', page)
    days = {}
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", page):
        date, level = re.search(r'data-date="([\d-]+)"', tag), re.search(r'data-level="([0-4])"', tag)
        if date and level:
            days[dt.date.fromisoformat(date[1])] = int(level[1])
    if not total or not mix or not 360 <= len(days) <= 372:
        sys.exit(f"Unexpected contributions page: total={bool(total)} mix={bool(mix)} days={len(days)}")
    mix = json.loads(html.unescape(mix[1]))
    return {"total": int(total[1].replace(",", "")), "mix": {k: int(mix.get(k, 0)) for k, _ in KINDS}, "days": days}


def render(s):
    BG, FG, MUTED, ACC, LINE = "#0d1117", "#f0f6fc", "#8b949e", "#3ddc97", "#30363d"
    mono = 'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"'
    sans = 'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"'

    # One column per week, Sunday on top, like the graph on the profile.
    first = min(s["days"])
    sunday = first - dt.timedelta(days=(first.weekday() + 1) % 7)
    weeks = (max(s["days"]) - sunday).days // 7 + 1
    pitch, left, top = 780 / weeks, 60, 168
    size = pitch - 3
    cells, months, last_x = [], [], -100
    for day, level in sorted(s["days"].items()):
        week, row = divmod((day - sunday).days, 7)
        x, y = left + week * pitch, top + row * pitch
        cells.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" rx="2.5" fill="{GREENS[level]}"/>')
        if day.day == 1 and x - last_x > 45 and x < 800:
            months.append(f'<text x="{x:.1f}" y="{top - 12}" {mono} font-size="16" fill="{MUTED}">{day:%b}</text>')
            last_x = x

    base = top + 7 * pitch + 46
    mix = "".join(
        f'<text x="{x}" y="{base:.0f}" {mono} font-size="18" fill="{MUTED}">'
        f'<tspan {sans} font-size="26" font-weight="800" fill="{FG}">{s["mix"][k]}%</tspan> {label}</text>'
        for x, (k, label) in zip((60, 240, 492, 718), KINDS))
    alt = f"{s['total']:,} GitHub contributions in the last year: " + ", ".join(f"{s['mix'][k]}% {l}" for k, l in KINDS)
    h = round(base + 34)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" width="900" role="img" aria-label="{alt}.">
<rect x=".75" y=".75" width="898.5" height="{h - 1.5}" rx="18" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>
<text x="60" y="54" {mono} font-size="17" fill="{MUTED}"><tspan fill="{ACC}">~/juanpalopez</tspan> $ git log --since=1.year</text>
<text x="58" y="112" {mono} font-size="20" fill="{MUTED}"><tspan {sans} font-size="44" font-weight="800" fill="{FG}">{s['total']:,}</tspan> contributions in the last year</text>
{''.join(months)}
{''.join(cells)}
{mix}
</svg>
'''


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    stats = parse(fetch(sys.argv[1]))
    with open("assets/stats.svg", "w") as f:
        f.write(render(stats))
    print(f"wrote assets/stats.svg: total={stats['total']} mix={stats['mix']} days={len(stats['days'])}")
