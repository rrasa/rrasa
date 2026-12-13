"""Render a public GitHub contribution calendar as an animated racing line."""
import datetime as dt
from collections import Counter
from html import escape
import json
import os
from pathlib import Path
import urllib.request

QUERY = """
query($login: String!, $start: DateTime!, $end: DateTime!, $after: String) {
  user(login: $login) {
    repositories(first:100, after:$after, ownerAffiliations:[OWNER], privacy:PUBLIC) {
      pageInfo { endCursor hasNextPage }
      nodes { stargazerCount primaryLanguage { name } }
    }
    contributionsCollection(from: $start, to: $end) {
      totalPullRequestContributions
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def calendar():
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    start = (now - dt.timedelta(days=364)).replace(hour=0, minute=0, second=0)
    variables = dict(login="rrasa", start=start.isoformat(), end=now.isoformat())
    return fetch(variables, start.date(), now.date())


def query(variables):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps(dict(query=QUERY, variables=variables)).encode(),
        headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                 "Content-Type": "application/json", "User-Agent": "rrasa-profile"})
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError([e["message"] for e in result["errors"]])
    return result["data"]["user"]


def fetch(variables, start, end):
    user = query(variables)
    collection = user["contributionsCollection"]
    repos = user["repositories"]
    nodes = list(repos["nodes"])
    while repos["pageInfo"]["hasNextPage"]:
        variables["after"] = repos["pageInfo"]["endCursor"]
        repos = query(variables)["repositories"]
        nodes.extend(repos["nodes"])
    weeks = collection["contributionCalendar"]["weeks"]
    days = {dt.date.fromisoformat(d["date"]): d["contributionCount"]
            for week in weeks for d in week["contributionDays"]}
    return [days[start + dt.timedelta(days=i)] for i in range(365)], end, nodes, collection["totalPullRequestContributions"]


def render(counts, end):
    assert len(counts) == 365 and all(isinstance(n, int) and n >= 0 for n in counts)
    start = end - dt.timedelta(days=364)
    offset = (start.weekday() + 1) % 7
    weeks = [[] for _ in range(53)]
    colors = ["#1e3247", "#205963", "#238c86", "#38c5a4", "#83ffce"]
    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="506" viewBox="0 0 1080 506" font-family="Arial, sans-serif">
<title>Contribution race · rrasa</title>
<style>
@media (prefers-reduced-motion: reduce) { .car {display:none} }
</style>
<defs>
<linearGradient id="night" x2="1" y2="1"><stop stop-color="#13263b"/><stop offset="1" stop-color="#080f1e"/></linearGradient>
<linearGradient id="trail"><stop stop-color="#ff4b36" stop-opacity="0"/><stop offset="1" stop-color="#ffbd72"/></linearGradient>
<pattern id="flag" width="10" height="10" patternUnits="userSpaceOnUse">
<rect width="10" height="10" fill="#162233"/><path fill="#fff" d="M0 0h5v5H0zM5 5h5v5H5z"/></pattern></defs>
<rect width="1080" height="506" rx="18" fill="url(#night)"/>
<path fill="#ff5d50" d="M36 28h13L39 49H26zM55 28h13L58 49H45zM74 28h13L77 49H64z"/>
<path d="M32 104H1048" stroke="#2a4056"/>''']
    def label(x, y, value, size=16, ink="#b5c9dd", weight=500):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{ink}" font-weight="{weight}">{value}</text>')
    label(100, 49, "Contribution Race", 30, "white", 700)
    label(32, 81, f"{start:%d %b %Y}  –  {end:%d %b %Y}  ·  UTC", 17)
    for x, value, name in [(497, sum(counts), "Contributions"), (704, sum(n > 0 for n in counts), "Active days"), (897, max(counts), "Best day")]:
        label(x, 53, f"{value:,}", 34, "#65f5cf", 700)
        label(x, 81, name, 18)
    for j, day in [(1, "M"), (3, "W"), (5, "F")]:
        label(18, 171 + j * 18, day, 14)
    for i, n in enumerate(counts):
        w, row = divmod(offset + i, 7)
        weeks[w].append((n, row))
        x, y = 72 + 18*w, 166 + 18*row
        day = start + dt.timedelta(days=i)
        if day.day == 1 and w < 52:
            label(x-6, 137, day.strftime("%b"))
        level = sum(n >= threshold for threshold in (1, 3, 6, 10))
        parts.append(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="3" fill="{colors[level]}"><title>{day} · {n}</title></rect>')
    peak = counts.index(max(counts))
    peak_date = start + dt.timedelta(days=peak)
    if counts[peak]:
        col, row = divmod(offset + peak, 7)
        parts.append(f'<rect x="{63+18*col}" y="{157+18*row}" width="18" height="18" rx="4" fill="none" stroke="#ffcf62" stroke-width="2.5"/>')
    # Ties go to the earliest day. Empty weeks follow the center lane.
    ys = [166 + 18*(max(week, key=lambda d: d[0])[1] if any(n for n, _ in week) else 3)
          for week in weeks]
    route = f"M72 {ys[0]}"
    for w in range(1, 53):
        mid = 63 + w*18
        route += f" C{mid} {ys[w-1]} {mid} {ys[w]} {mid+9} {ys[w]}"
    route += (f" Q1042 {ys[-1]} 1042 {ys[-1]+26} V306 Q1042 333 1015 333"
              f" H65 Q38 333 38 306 V{ys[0]+26} Q38 {ys[0]} 72 {ys[0]} Z")
    parts.append(f'''<g fill="none" stroke-linejoin="round">
<path d="{route}" stroke="#06111f" stroke-width="9" opacity=".65"/>
<path d="{route}" stroke="#ff5746" stroke-width="6" opacity=".32"/>
<path d="{route}" stroke="#ff9169" stroke-width="2.5"/>
<path d="M136 346H944" stroke="#60788d" stroke-dasharray="13 12" opacity=".55"/>
</g>
<rect x="86" y="321" width="15" height="25" fill="url(#flag)"/>
<g class="car">
<animateMotion dur="23s" repeatCount="indefinite" rotate="auto" path="{route}"/>
<path fill="url(#trail)" d="M-85 -2L-19 -6V6L-85 2Z" opacity=".8"/>
<path d="M-62 -9H-27M-50 9H-25" stroke="#ff665a" stroke-width="1.8"/>
<g stroke="#050b17" stroke-width="1.5" stroke-linejoin="round">
<path fill="#101b2b" stroke="#a7b8ce" d="M-16 -13h10v7h-10zM-16 6h10v7h-10zM7 -12h8v6H7zM7 6h8v6H7z"/>
<path stroke="#d4dbea" d="M10 -8V8M-11 -8V8"/>
<path fill="#ff3e36" d="M-19 -4L-5 -8H3L8 -4 21 -2V2L8 4 3 8H-5L-19 4Z"/>
<path fill="#ff5549" d="M-21 -11h5v22h-5zM17 -11h5v22h-5l2 -8v-6z"/>
<ellipse rx="5" ry="3.5" fill="#101b2b"/><circle r="2.4" fill="white" stroke="none"/>
</g></g>''')
    streak = longest = 0
    for count in counts:
        streak = streak + 1 if count else 0
        longest = max(longest, streak)
    stats = [
        ("PEAK DATE", peak_date.strftime("%d %b %Y") if counts[peak] else "—", "#ffcf62"),
        ("LONGEST STREAK", f"{longest} active days", "#65f5cf"),
        ("LAST 7 DAYS", f"{sum(counts[-7:]):,} contributions", "#91caff"),
    ]
    for index, (name, value, color) in enumerate(stats):
        x = 32 + 343 * index
        parts.append(f'<rect x="{x}" y="410" width="329" height="77" rx="10" fill="#15283c" stroke="#294259"/>')
        label(x+17, 436, name, 15, color, 700)
        label(x+17, 470, value, 24, "white", 700)
    label(32, 385, "Weekly peak", 17, "#ff9169", 700)
    label(152, 385, "·  Empty weeks stay in the middle lane", 16)
    label(647, 385, "Daily contributions", 16)
    for i, name in enumerate(("0", "1", "3", "6", "10+")):
        x = 806 + 49*i
        parts.append(f'<rect x="{x}" y="372" width="14" height="14" rx="3" fill="{colors[i]}"/>')
        label(x+18, 385, name, 15)
    return "\n".join(parts) + "\n</svg>\n"


def analytics(counts, end, repos, prs):
    languages = Counter(r["primaryLanguage"]["name"] for r in repos if r["primaryLanguage"])
    top = sorted(languages.items(), key=lambda pair: (-pair[1], pair[0]))[:4]
    peak = counts.index(max(counts))
    day = end - dt.timedelta(days=364 - peak)
    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 346" width="1080" height="346" font-family="Arial, sans-serif">
<title>GitHub analytics for rrasa</title>
<rect width="1080" height="346" rx="18" fill="#0c1628"/>
<path d="M32 118H1048 M620 145V319" stroke="#2b4159" stroke-width="2"/>''']

    def text(x, y, s, size=18, color="#b5c9dd", weight=500):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(s))}</text>')

    stats = [(len(repos), "Public repos"), (sum(r["stargazerCount"] for r in repos), "Stars received"),
             (prs, "PRs · 365 days"), (sum(counts[-30:]), "Contributions · 30 days"),
             (day.strftime("%d %b") if any(counts) else "—", "Peak day · 365 days")]
    for x, (value, name) in zip([32, 215, 408, 594, 864], stats):
        text(x, 60, value, 36, "#65f5cf", 700)
        text(x, 92, name)
    text(32, 159, "Daily contributions", 23, "white", 700)
    text(423, 159, "Last 30 days · UTC", 17)
    recent = counts[-30:]
    for i, n in enumerate(recent):
        h = max(4, round(99 * n / max(1, max(recent))))
        x = 34 + 18*i
        color = "#ff9169" if n and n == max(recent) else "#65f5cf" if n else "#33485f"
        parts.append(f'<rect x="{x}" y="{278-h}" width="13" height="{h}" rx="3" fill="{color}"/>')
    text(32, 311, (end-dt.timedelta(days=29)).strftime("%d %b"))
    text(228, 311, f"Peak · {max(recent)}", 18, "#ff9169")
    text(476, 311, end.strftime("%d %b %Y"))
    text(650, 159, "Top languages", 23, "white", 700)
    text(903, 159, "by repo count", 17)
    for i, (name, number) in enumerate(top):
        y = 198 + i*37
        text(650, y, name[:16], 18, "white")
        width = round(156 * number / top[0][1])
        parts.append(f'<rect x="838" y="{y-12}" width="156" height="11" rx="5" fill="#20364e"/>')
        parts.append(f'<rect x="838" y="{y-12}" width="{width}" height="11" rx="5" fill="#65f5cf"/>')
        text(1010, y, number)
    return "\n".join(parts) + "\n</svg>\n"


if __name__ == "__main__":
    data = calendar()
    Path("assets/race.svg").write_text(render(*data[:2]), encoding="utf-8")
    Path("assets/analytics.svg").write_text(analytics(*data), encoding="utf-8")
