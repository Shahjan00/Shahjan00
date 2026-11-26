#!/usr/bin/env python3
"""Fetch Shahjan's live GitHub numbers (public endpoints, no token) into
data.json, then re-render all profile assets + README.md.
Run nightly from .github/workflows/redraw.yml.
"""
import json
import os
import re
import urllib.request
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USER = "Shahjan00"

MONTHS = {m: i + 1 for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July",
     "August", "September", "October", "November", "December"])}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-redraw"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def parse_levels(html):
    days = {}
    for m in re.finditer(r'data-date="([0-9-]+)".*?data-level="([0-9])"', html):
        days[m.group(1)] = int(m.group(2))
    return days


def parse_counts(html, default_year):
    per_day = {}
    for m in re.finditer(
            r'(\d+) contributions? on ([A-Z][a-z]+) (\d+)(?:, (\d{4}))?',
            html):
        yr = int(m.group(4)) if m.group(4) else default_year
        per_day[date(yr, MONTHS[m.group(2)], int(m.group(3))).isoformat()] = \
            int(m.group(1))
    return per_day


def streaks(days):
    ds = sorted(days)
    if not ds:
        return 0, 0
    longest = cur = 0
    prev = None
    for d in ds:
        if days[d] > 0:
            if prev and (date.fromisoformat(d) -
                         date.fromisoformat(prev)).days == 1:
                cur += 1
            else:
                cur = 1
            longest = max(longest, cur)
        else:
            cur = 0
        prev = d
    today = date.today()
    cur = 0
    d = today
    while days.get(d.isoformat(), 0) > 0:
        cur += 1
        d -= timedelta(days=1)
    if cur == 0:
        d = today - timedelta(days=1)
        while days.get(d.isoformat(), 0) > 0:
            cur += 1
            d -= timedelta(days=1)
    return cur, longest


def main():
    user = json.loads(get(f"https://api.github.com/users/{USER}"))
    repos = json.loads(get(
        f"https://api.github.com/users/{USER}/repos?per_page=100"))
    today = date.today()
    levels, counts = {}, {}
    for yr in (today.year - 1, today.year):
        html = get(f"https://github.com/users/{USER}/contributions"
                   f"?from={yr}-01-01&to={yr}-12-31")
        levels.update(parse_levels(html))
        counts.update(parse_counts(html, yr))
    d12 = today - timedelta(days=364)
    d6 = today - timedelta(days=182)
    d30 = today - timedelta(days=30)
    total12 = sum(v for k, v in counts.items() if k >= str(d12))
    total6 = sum(v for k, v in counts.items() if k >= str(d6))
    total30 = sum(v for k, v in counts.items() if k >= str(d30))
    by_year = {}
    for k, v in counts.items():
        by_year[k[:4]] = by_year.get(k[:4], 0) + v
    cur, longest = streaks(levels)
    series = {str(today - timedelta(days=i)):
              counts.get(str(today - timedelta(days=i)), 0)
              for i in range(29, -1, -1)}
    data = {
        "as_of": str(today),
        "total12m": total12,
        "total6m": total6,
        "total30d": total30,
        "total_all": sum(counts.values()),
        "by_year": by_year,
        "current_streak": cur,
        "longest_streak": longest,
        "public_repos": user.get("public_repos", 0),
        "followers": user.get("followers", 0),
        "levels": levels,
        "counts30": series,
    }
    with open(os.path.join(ROOT, "data.json"), "w") as f:
        json.dump(data, f, indent=2)
    print("data.json:", {k: data[k] for k in
                         ("total12m", "total6m", "total30d", "total_all",
                          "current_streak", "longest_streak", "public_repos",
                          "followers")})
    import render
    render.main()


if __name__ == "__main__":
    main()
