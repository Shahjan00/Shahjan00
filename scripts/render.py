#!/usr/bin/env python3
"""Render Shahjan's profile README assets in the same design system as
ZazaGdev's profile: cream paper, ink outlines, hard shadows, accent pills.
Reads profile.json (hand-kept facts) and data.json (fetched numbers).
Writes assets/*.svg and README.md.
"""
import json
import os
import re
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")

LIGHT = {
    "bg": "#fbf6ee", "ink": "#22201c", "muted": "#66615a",
    "dot": "#66615a", "grid0": "#e9e4d6", "grid1": "#ffd3cf",
    "grid2": "#ff9d8a", "grid3": "#ff5a36", "grid4": "#b3270e",
    "line": "#ff5a36", "area": "#ffd3cf",
}
DARK = {
    "bg": "#221f1c", "ink": "#f5efe3", "muted": "#a39a8b",
    "dot": "#f5efe3", "grid0": "#38332c", "grid1": "#5c3a33",
    "grid2": "#8a4436", "grid3": "#ff5a36", "grid4": "#ff8a6e",
    "line": "#ff5a36", "area": "#5c3a33",
}
ACCENTS = {
    "red": "#ff5a36", "pink": "#ffd3cf", "blue": "#cfe6ff",
    "yellow": "#ffe1b8", "purple": "#e7defc", "green": "#d9f2c2",
}
FONT = "Arial, Helvetica, sans-serif"


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def svg_open(w, h, theme, title):
    c = LIGHT if theme == "light" else DARK
    dot_op = "0.22" if theme == "light" else "0.14"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
        f"<title>{esc(title)}</title>"
        f"<defs><pattern id=\"dots\" width=\"22\" height=\"22\" "
        f"patternUnits=\"userSpaceOnUse\"><circle cx=\"11\" cy=\"11\" r=\"1.3\" "
        f"fill=\"{c['dot']}\" opacity=\"{dot_op}\"/></pattern></defs>"
        f"<rect x=\"1\" y=\"1\" width=\"{w - 2}\" height=\"{h - 2}\" rx=\"18\" "
        f"fill=\"{c['bg']}\" stroke=\"{c['ink']}\" stroke-width=\"2\"/>"
        f"<rect x=\"2\" y=\"2\" width=\"{w - 4}\" height=\"{h - 4}\" rx=\"17\" "
        f"fill=\"url(#dots)\"/>"
    )


def shadow_rect(x, y, w, h, r, fill, theme, stroke=True):
    c = LIGHT if theme == "light" else DARK
    s = (f"<rect x=\"{x + 3}\" y=\"{y + 3}\" width=\"{w}\" height=\"{h}\" "
         f"rx=\"{r}\" fill=\"{c['ink']}\"/>")
    st = (f" stroke=\"{c['ink']}\" stroke-width=\"2\"" if stroke else "")
    s += (f"<rect x=\"{x}\" y=\"{y}\" width=\"{w}\" height=\"{h}\" rx=\"{r}\" "
          f"fill=\"{fill}\"{st}/>")
    return s


def text(x, y, s, size, theme, weight=500, fill=None, anchor="start"):
    c = LIGHT if theme == "light" else DARK
    col = fill or c["ink"]
    return (f"<text x=\"{x}\" y=\"{y}\" font-family=\"{FONT}\" "
            f"font-weight=\"{weight}\" font-size=\"{size}\" fill=\"{col}\" "
            f"text-anchor=\"{anchor}\">{esc(s)}</text>")


def pill(x, y, w, h, fill, label, theme, size=15):
    c = LIGHT if theme == "light" else DARK
    out = shadow_rect(x, y, w, h, 9, fill, theme)
    out += text(x + w / 2, y + h / 2 + size * 0.36, label, size, theme,
                weight=600, anchor="middle")
    return out


def pill_w(label, size=15):
    return len(label) * (size * 0.56) + 30


def save(name, content):
    os.makedirs(ASSETS, exist_ok=True)
    with open(os.path.join(ASSETS, name), "w") as f:
        f.write(content)
    print("wrote", name)


# ---------------- hero ----------------

def hero(theme, phone):
    c = LIGHT if theme == "light" else DARK
    if phone:
        w, h = 480, 320
        out = svg_open(w, h, theme, "Hi, I'm Shahjan. Final-year CSE student building agentic AI and RAG products, in public.")
        out += shadow_rect(24, 24, 64, 64, 14, ACCENTS["red"], theme)
        out += (f"<rect x=\"24\" y=\"24\" width=\"64\" height=\"64\" rx=\"14\" "
                f"fill=\"{c['bg']}\" stroke=\"{c['ink']}\" stroke-width=\"2.5\"/>")
        out += text(56, 72, "S", 44, theme, weight=700, anchor="middle")
        out += text(24, 138, "Hi, I'm Shahjan", 38, theme, weight=700)
        out += text(24, 168, "Final-year CSE student building", 16, theme,
                    fill=c["muted"])
        out += text(24, 190, "agentic AI and RAG products, in public.", 16,
                    theme, fill=c["muted"])
        pills = [("agentic AI", "blue"), ("RAG systems", "yellow"),
                 ("backend APIs", "purple"), ("voice AI", "pink")]
        x, y = 24, 212
        for label, tint in pills:
            pw = pill_w(label, 14)
            if x + pw > w - 24:
                x, y = 24, y + 42
            out += pill(x, y, pw, 30, ACCENTS[tint], label, theme, size=14)
            x += pw + 10
        out += "</svg>"
        return out
    w, h = 880, 244
    out = svg_open(w, h, theme, "Hi, I'm Shahjan. Final-year CSE student building agentic AI and RAG products, in public.")
    out += (f"<g transform=\"translate(40 42)\">"
            f"<rect x=\"4\" y=\"4\" width=\"84\" height=\"84\" rx=\"16\" "
            f"fill=\"{ACCENTS['red']}\"/>"
            f"<rect x=\"0\" y=\"0\" width=\"84\" height=\"84\" rx=\"16\" "
            f"fill=\"{c['bg']}\" stroke=\"{c['ink']}\" stroke-width=\"2.5\"/>"
            f"</g>")
    out += text(82, 106, "S", 58, theme, weight=700, anchor="middle")
    out += (f"<rect x=\"327.3\" y=\"52.1\" width=\"147.1\" height=\"69.6\" "
            f"rx=\"11.6\" fill=\"{ACCENTS['pink']}\"/>")
    out += text(172, 106, "Hi, I'm Shahjan", 58, theme, weight=700)
    out += text(172, 150, "Final-year CSE student building agentic AI and RAG products, in public.",
                19, theme, fill=c["muted"])
    pills = [("agentic AI", "blue"), ("RAG systems", "yellow"),
             ("backend APIs", "purple"), ("voice AI", "pink")]
    x = 172
    for label, tint in pills:
        pw = pill_w(label)
        out += pill(x, 170, pw, 32, ACCENTS[tint], label, theme)
        x += pw + 12
    sticker = "portfolio.shahjan.online"
    out += (f"<g transform=\"rotate(5 753 56)\">"
            f"<rect x=\"654\" y=\"38\" width=\"204\" height=\"44\" rx=\"10\" "
            f"fill=\"{c['ink']}\"/>"
            f"<rect x=\"650\" y=\"34\" width=\"204\" height=\"44\" rx=\"10\" "
            f"fill=\"{ACCENTS['red']}\" stroke=\"{c['ink']}\" "
            f"stroke-width=\"2\"/>"
            f"<text x=\"752\" y=\"62\" font-family=\"{FONT}\" "
            f"font-weight=\"700\" font-size=\"14\" fill=\"{c['ink']}\" "
            f"text-anchor=\"middle\">{esc(sticker)}</text>"
            f"</g>")
    out += "</svg>"
    return out


# ---------------- badges ----------------

def badge(label, handle, letter, tint, theme):
    c = LIGHT if theme == "light" else DARK
    word = f"{label}  {handle}" if handle else label
    w = int(len(word) * 8.4 + 62)
    h = 44
    fill = c["ink"]
    txt = c["bg"]
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)} {esc(handle)}">'
           f"<title>{esc(label)} {esc(handle)}</title>"
           f"<rect x=\"1\" y=\"1\" width=\"{w - 2}\" height=\"{h - 2}\" rx=\"10\" "
           f"fill=\"{fill}\"/>")
    out += (f"<rect x=\"8\" y=\"8\" width=\"28\" height=\"28\" rx=\"7\" "
            f"fill=\"{ACCENTS[tint]}\"/>")
    out += (f"<text x=\"22\" y=\"28\" font-family=\"{FONT}\" font-weight=\"700\" "
            f"font-size=\"14\" fill=\"#22201c\" text-anchor=\"middle\">"
            f"{esc(letter)}</text>")
    out += (f"<text x=\"46\" y=\"28\" font-family=\"{FONT}\" font-weight=\"700\" "
            f"font-size=\"15\" fill=\"{txt}\">{esc(label)}</text>")
    if handle:
        lx = 46 + len(label) * 8.4 + 8
        out += (f"<text x=\"{lx:.0f}\" y=\"28\" font-family=\"{FONT}\" "
                f"font-weight=\"500\" font-size=\"15\" fill=\"{txt}\" "
                f"opacity=\"0.75\">{esc(handle)}</text>")
    out += "</svg>"
    return out


# ---------------- github stats card ----------------

def stats_card(data, theme, phone):
    c = LIGHT if theme == "light" else DARK
    total12 = data["total12m"]
    streak = data["current_streak"]
    longest = data["longest_streak"]
    total_all = data["total_all"]
    repos = data["public_repos"]
    followers = data["followers"]
    alt = (f"On GitHub: {total12} contributions in the last year, a "
           f"{streak}-day current streak, since 1 Jan 2025, longest streak "
           f"{longest} days, {total_all} contributions since 2025, {repos} "
           f"public repos, {followers} followers.")
    if phone:
        w, h = 480, 190
        out = svg_open(w, h, theme, alt)
        out += text(24, 44, "On GitHub", 24, theme, weight=700)
        lines = [
            f"{total12} contributions in the last year,",
            f"a {streak}-day current streak, longest {longest} days,",
            f"{total_all} since 2025, {repos} public repos,",
            f"{followers} followers.",
        ]
        y = 78
        for ln in lines:
            out += text(24, y, ln, 16, theme, fill=c["muted"])
            y += 26
        out += "</svg>"
        return out
    w, h = 880, 150
    out = svg_open(w, h, theme, alt)
    out += text(40, 48, "On GitHub", 24, theme, weight=700)
    out += text(40, 84,
                f"{total12} contributions in the last year, a {streak}-day current streak, since 1 Jan 2025,",
                17, theme, fill=c["muted"])
    out += text(40, 112,
                f"longest streak {longest} days, {total_all} contributions since 2025, {repos} public repos, {followers} followers.",
                17, theme, fill=c["muted"])
    out += "</svg>"
    return out


# ---------------- contribution graph ----------------

def contrib_grid(days, theme, phone, title):
    """days: dict 'YYYY-MM-DD' -> level 0..4. Returns svg string."""
    c = LIGHT if theme == "light" else DARK
    cell = 7 if phone else 12
    gap = 2 if phone else 3
    step = cell + gap
    dates = sorted(days)
    first = date.fromisoformat(dates[0])
    # start on the Sunday on/before the first date
    start = first - timedelta(days=(first.weekday() + 1) % 7)
    last = date.fromisoformat(dates[-1])
    weeks = ((last - start).days // 7) + 1
    ml, mt = 8, 26
    gw = weeks * step - gap
    gh = 7 * step - gap
    w = ml + gw + 8
    h = mt + gh + 30
    out = svg_open(w, h, theme, title)
    # month labels
    seen = {}
    for i in range(weeks):
        d = start + timedelta(days=i * 7)
        key = (d.year, d.month)
        if key not in seen:
            seen[key] = i
            out += text(ml + i * step, 18, d.strftime("%b"), 11, theme,
                        fill=c["muted"])
    colors = [c["grid0"], c["grid1"], c["grid2"], c["grid3"], c["grid4"]]
    for i in range(weeks):
        for dow in range(7):
            d = start + timedelta(days=i * 7 + dow)
            lvl = days.get(d.isoformat(), 0) if d <= last else 0
            if d > last:
                continue
            x = ml + i * step
            y = mt + dow * step
            out += (f"<rect x=\"{x}\" y=\"{y}\" width=\"{cell}\" "
                    f"height=\"{cell}\" rx=\"2\" fill=\"{colors[lvl]}\"/>")
    # legend
    lx = w - 8 - (5 * (cell + 3)) - 70
    ly = h - 18
    out += text(lx, ly + 9, "Less", 11, theme, fill=c["muted"])
    for i, col in enumerate(colors):
        out += (f"<rect x=\"{lx + 34 + i * (cell + 3)}\" y=\"{ly}\" "
                f"width=\"{cell}\" height=\"{cell}\" rx=\"2\" fill=\"{col}\"/>")
    out += text(lx + 34 + 5 * (cell + 3) + 6, ly + 9, "More", 11, theme,
                fill=c["muted"])
    out += "</svg>"
    return out


def graph_range(days, start_d, end_d, theme, phone, title):
    sub = {k: v for k, v in days.items()
           if start_d <= k <= end_d}
    if not sub:
        sub = {start_d: 0, end_d: 0}
    return contrib_grid(sub, theme, phone, title)


# ---------------- 30 day line ----------------

def line_30d(series, total30, theme, phone):
    """series: list of (date, count) oldest -> newest."""
    c = LIGHT if theme == "light" else DARK
    alt = f"{total30} contributions in the last 30 days"
    if phone:
        w, h = 480, 150
        ml, mr, mt, mb = 34, 12, 34, 26
    else:
        w, h = 880, 170
        ml, mr, mt, mb = 44, 16, 40, 30
    pw, ph = w - ml - mr, h - mt - mb
    vmax = max(v for _, v in series) or 1
    vmax = max(vmax, 10)
    out = svg_open(w, h, theme, alt)
    out += text(ml, 26, alt, 17, theme, weight=700)
    # gridlines
    for gv in (0, 10, 20, 30, 40):
        if gv > vmax:
            continue
        y = mt + ph - (gv / vmax) * ph
        out += (f"<line x1=\"{ml}\" y1=\"{y:.1f}\" x2=\"{w - mr}\" "
                f"y2=\"{y:.1f}\" stroke=\"{c['muted']}\" stroke-width=\"1\" "
                f"opacity=\"0.3\"/>")
        out += text(ml - 6, y + 4, str(gv), 10, theme, fill=c["muted"],
                    anchor="end")
    n = len(series)
    pts = []
    for i, (d, v) in enumerate(series):
        x = ml + (i / (n - 1)) * pw
        y = mt + ph - (v / vmax) * ph
        pts.append((x, y))
    area = (f"M {pts[0][0]:.1f} {mt + ph:.1f} " +
            " ".join(f"L {x:.1f} {y:.1f}" for x, y in pts) +
            f" L {pts[-1][0]:.1f} {mt + ph:.1f} Z")
    out += f"<path d=\"{area}\" fill=\"{c['area']}\" opacity=\"0.45\"/>"
    line = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    out += (f"<path d=\"{line}\" fill=\"none\" stroke=\"{c['line']}\" "
            f"stroke-width=\"3\" stroke-linejoin=\"round\" "
            f"stroke-linecap=\"round\"/>")
    for x, y in pts:
        out += (f"<circle cx=\"{x:.1f}\" cy=\"{y:.1f}\" r=\"3.5\" "
                f"fill=\"{c['bg']}\" stroke=\"{c['line']}\" stroke-width=\"2\"/>")
    out += text(ml, h - 8, series[0][0].strftime("%d %b"), 11, theme,
                fill=c["muted"])
    out += text(w - mr, h - 8, series[-1][0].strftime("%d %b"), 11, theme,
                fill=c["muted"], anchor="end")
    out += "</svg>"
    return out


# ---------------- whoami ----------------

def whoami(profile, theme, phone):
    c = LIGHT if theme == "light" else DARK
    lines = profile["whoami_lines"]
    alt = " ".join(lines)
    if phone:
        w, h = 480, 290
        out = svg_open(w, h, theme, alt)
        out += text(24, 46, "whoami: shahjan", 22, theme, weight=700)
        y = 80
        for ln in lines[1:]:
            # wrap long lines at ~52 chars
            while len(ln) > 52:
                cut = ln[:52].rfind(" ")
                out += text(24, y, ln[:cut], 15, theme, fill=c["muted"])
                ln = ln[cut + 1:]
                y += 24
            out += text(24, y, ln, 15, theme, fill=c["muted"])
            y += 24
        out += "</svg>"
        return out
    w, h = 880, 220
    out = svg_open(w, h, theme, alt)
    out += text(40, 50, "whoami: shahjan", 22, theme, weight=700)
    y = 86
    for ln in lines[1:]:
        out += text(40, y, ln, 17, theme, fill=c["muted"])
        y += 28
    out += "</svg>"
    return out


# ---------------- section label ----------------

def label(text_s, theme, phone):
    w = 480 if phone else 880
    h = 64
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(text_s)}">'
           f"<title>{esc(text_s)}</title>")
    out += text(8, 44, text_s, 34, theme, weight=700)
    tw = len(text_s) * 19
    out += (f"<rect x=\"10\" y=\"54\" width=\"{tw}\" height=\"6\" rx=\"3\" "
            f"fill=\"{ACCENTS['red']}\"/>")
    out += "</svg>"
    return out


# ---------------- project card ----------------

def app_card(app, theme, phone):
    c = LIGHT if theme == "light" else DARK
    w = 480 if phone else 430
    h = 196
    alt = (f"{app['name']}: {app['line']} {app['status']}, "
           f"{app['fact']}.")
    out = svg_open(w, h, theme, alt)
    tint = ACCENTS[app["tint"]]
    out += shadow_rect(20, 20, 56, 56, 12, tint, theme)
    out += text(48, 58, app["letter"], 28, theme, weight=700,
                anchor="middle")
    out += text(90, 42, app["name"], 22, theme, weight=700)
    out += text(90, 66, app["status"], 14, theme, fill=c["muted"])
    out += text(20, 106, app["line"], 15, theme)
    x = 20
    for chip, ctint in app["chips"]:
        cw = pill_w(chip, 13)
        out += pill(x, 122, cw, 24, ACCENTS[ctint], chip, theme, size=13)
        x += cw + 8
    out += text(20, 176, app["fact"], 13, theme, fill=c["muted"])
    out += "</svg>"
    return out


# ---------------- README ----------------

def picture(base, alt, width="100%"):
    return (
        f"<picture>"
        f"<source media=\"(prefers-color-scheme: dark) and (max-width: 600px)\" srcset=\"assets/{base}-phone-dark.svg\">"
        f"<source media=\"(max-width: 600px)\" srcset=\"assets/{base}-phone-light.svg\">"
        f"<source media=\"(prefers-color-scheme: dark)\" srcset=\"assets/{base}-dark.svg\">"
        f"<img src=\"assets/{base}-light.svg\" width=\"{width}\" alt=\"{esc(alt)}\">"
        f"</picture>"
    )


def badge_picture(base, alt):
    return (
        f"<picture>"
        f"<source media=\"(prefers-color-scheme: dark)\" srcset=\"assets/{base}-dark.svg\">"
        f"<img src=\"assets/{base}-light.svg\" height=\"44\" alt=\"{esc(alt)}\">"
        f"</picture>"
    )


def build_readme(profile, data):
    total12 = data["total12m"]
    total6 = data["total6m"]
    total30 = data["total30d"]
    y2026 = data["by_year"].get("2026", 0)
    y2025 = data["by_year"].get("2025", 0)
    stats_alt = (f"On GitHub: {total12} contributions in the last year, a "
                 f"{data['current_streak']}-day current streak, since 1 Jan 2025, "
                 f"longest streak {data['longest_streak']} days, "
                 f"{data['total_all']} contributions since 2025, "
                 f"{data['public_repos']} public repos, {data['followers']} followers.")
    hero_alt = ("Hi, I'm Shahjan. Final-year CSE student building agentic AI "
                "and RAG products, in public.")
    lines = []
    lines.append(f"<a href=\"{profile['links']['site']['url']}\">{picture('hero', hero_alt)}</a>")
    lines.append("")
    lines.append("<p align=\"center\">")
    for b in profile["badges"]:
        lines.append(
            f"<a href=\"{b['url']}\">{badge_picture('badge-' + b['id'], b['label'] + ' ' + b['handle'])}</a>")
    lines.append("</p>")
    lines.append("")
    lines.append(picture("github", stats_alt))
    lines.append("")
    lines.append(picture("graph-6m", f"{total6} contributions in the last 6 months"))
    lines.append("")
    lines.append(f"<details><summary>Last 12 months: {total12} contributions</summary>")
    lines.append("")
    lines.append(picture("graph-12m", f"{total12} contributions in the last 12 months"))
    lines.append("")
    lines.append("</details>")
    lines.append("")
    for yr in ("2026", "2025"):
        total = data["by_year"].get(yr, 0)
        word = "contribution" if total == 1 else "contributions"
        lines.append(f"<details><summary>{yr}: {total} {word}</summary>")
        lines.append("")
        lines.append(picture(f"graph-{yr}", f"{total} {word} in {yr}"))
        lines.append("")
        lines.append("</details>")
        lines.append("")
    lines.append(picture("line-30d", f"{total30} contributions in the last 30 days"))
    lines.append("")
    lines.append(picture("whoami", " ".join(profile["whoami_lines"])))
    lines.append("")
    lines.append(picture("label-ship", "What I ship"))
    lines.append("")
    lines.append("<p align=\"center\">")
    for app in profile["apps"]:
        lines.append(
            f"<a href=\"{app['url']}\">{picture('app-' + app['id'], app['name'] + ': ' + app['line'], '49%')}</a>")
    lines.append("</p>")
    lines.append("")
    more = " · ".join(
        f"<a href=\"{m['url']}\">{m['name']}</a>" for m in profile["more"])
    lines.append(f"<p align=\"center\"><sub>more ships: {more}</sub></p>")
    lines.append("")
    lines.append(
        f"<p align=\"center\"><sub>Drawn in the Shahjan design system · numbers redrawn every night by a GitHub Action · "
        f"<a href=\"{profile['links']['site']['url']}\">portfolio.shahjan.online</a></sub></p>")
    lines.append("")
    return "\n".join(lines)


def main():
    with open(os.path.join(ROOT, "profile.json")) as f:
        profile = json.load(f)
    with open(os.path.join(ROOT, "data.json")) as f:
        data = json.load(f)

    days = {k: v for k, v in data["levels"].items()}
    today = date.fromisoformat(data["as_of"])
    d6 = (today - timedelta(days=182)).isoformat()
    d12 = (today - timedelta(days=364)).isoformat()

    for theme in ("light", "dark"):
        save(f"hero-{theme}.svg", hero(theme, False))
        save(f"hero-phone-{theme}.svg", hero(theme, True))
        save(f"github-{theme}.svg", stats_card(data, theme, False))
        save(f"github-phone-{theme}.svg", stats_card(data, theme, True))
        save(f"graph-6m-{theme}.svg",
             graph_range(days, d6, today.isoformat(), theme, False,
                         f"{data['total6m']} contributions in the last 6 months"))
        save(f"graph-6m-phone-{theme}.svg",
             graph_range(days, d6, today.isoformat(), theme, True,
                         f"{data['total6m']} contributions in the last 6 months"))
        save(f"graph-12m-{theme}.svg",
             graph_range(days, d12, today.isoformat(), theme, False,
                         f"{data['total12m']} contributions in the last 12 months"))
        save(f"graph-12m-phone-{theme}.svg",
             graph_range(days, d12, today.isoformat(), theme, True,
                         f"{data['total12m']} contributions in the last 12 months"))
        for yr in ("2026", "2025"):
            total = data["by_year"].get(yr, 0)
            word = "contribution" if total == 1 else "contributions"
            save(f"graph-{yr}-{theme}.svg",
                 graph_range(days, f"{yr}-01-01", f"{yr}-12-31", theme, False,
                             f"{total} {word} in {yr}"))
            save(f"graph-{yr}-phone-{theme}.svg",
                 graph_range(days, f"{yr}-01-01", f"{yr}-12-31", theme, True,
                             f"{total} {word} in {yr}"))
        series = [(date.fromisoformat(d), v)
                  for d, v in sorted(data["counts30"].items())]
        save(f"line-30d-{theme}.svg",
             line_30d(series, data["total30d"], theme, False))
        save(f"line-30d-phone-{theme}.svg",
             line_30d(series, data["total30d"], theme, True))
        save(f"whoami-{theme}.svg", whoami(profile, theme, False))
        save(f"whoami-phone-{theme}.svg", whoami(profile, theme, True))
        save(f"label-ship-{theme}.svg", label("What I ship", theme, False))
        save(f"label-ship-phone-{theme}.svg",
             label("What I ship", theme, True))
        for app in profile["apps"]:
            save(f"app-{app['id']}-{theme}.svg",
                 app_card(app, theme, False))
            save(f"app-{app['id']}-phone-{theme}.svg",
                 app_card(app, theme, True))
        for b in profile["badges"]:
            save(f"badge-{b['id']}-{theme}.svg",
                 badge(b["label"], b["handle"], b["letter"], b["tint"], theme))

    readme = build_readme(profile, data)
    with open(os.path.join(ROOT, "README.md"), "w") as f:
        f.write(readme)
    print("wrote README.md")


if __name__ == "__main__":
    main()
