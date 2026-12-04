# Assembles the front-page HTML from data.py + scenes.py + worldmap.py,
# embeds the WOFF2 fonts as data URIs, and writes build/page.html.
# Run: python3 src/build.py  (from the repo root)

import base64
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import data
from scenes import scene_svg
from worldmap import map_svg

INK = "#141210"
PAPER = "#F4EFE4"
CRIMSON = "#B8231E"
COBALT = "#1B4D7A"
GOLD = "#C69128"
EMERALD = "#1E6B45"

BADGE_FILL = {
    "OFFICIAL": COBALT,
    "CONFIRMED": EMERALD,
    "REPORTED": GOLD,
    "CLAIM": CRIMSON,
}
BADGE_TEXT = {"REPORTED": INK}


def _font_uri(name):
    for base in (os.path.join(ROOT, "..", "build-assets"),
                 os.path.join(ROOT, "build-assets")):
        p = os.path.join(base, name)
        if os.path.exists(p):
            with open(p, "rb") as f:
                return base64.b64encode(f.read()).decode("ascii")
    raise FileNotFoundError(name)


def _badge(badge):
    fill = BADGE_FILL[badge]
    color = BADGE_TEXT.get(badge, "#F4EFE4")
    return (f'<span style="background:{fill};color:{color};'
            f'font-family:Oswald,sans-serif;font-weight:600;font-size:7.5px;'
            f'letter-spacing:1px;padding:1px 5px;border-radius:2px;">{badge}</span>')


def _lead(p):
    return f"""
    <div class="lead">
      <div class="lead-scene">{scene_svg(p['scene'])}</div>
      <div class="lead-kicker">{p['n']}. {p['kicker']}</div>
      <div class="lead-head">{p['headline']}</div>
      <div class="lead-body">{p['body']}</div>
      <div class="lead-src">{p['source']} &nbsp;{_badge(p['badge'])}</div>
    </div>"""


def _small(p):
    return f"""
    <div class="small">
      <div class="small-scene">{scene_svg(p['scene'])}</div>
      <div class="small-kicker">{p['n']}. {p['kicker']}</div>
      <div class="small-head">{p['headline']}</div>
      <div class="small-body">{p['body']}</div>
      <div class="small-src">{p['source']} &nbsp;{_badge(p['badge'])}</div>
    </div>"""


def build_html():
    playfair = _font_uri("playfair.woff2")
    oswald = _font_uri("oswald.woff2")
    franklin = _font_uri("franklin.woff2")

    panels = data.PANELS
    leads = [p for p in panels if p.get("lead")]
    smalls = [p for p in panels if not p.get("lead")]

    regions = Counter(p["region"] for p in panels)
    for _n, _t, _s, r, _f in data.ALSO:
        regions[r] += 1
    fields = {p["field"] for p in panels} | {f for *_r, f in
                                            [a[3:] for a in data.ALSO]}
    n_stories = len(panels) + len(data.ALSO)
    n_regions = len(regions)
    n_fields = len(fields)

    region_chips = " &nbsp;\u00b7&nbsp; ".join(
        f"{r.upper()} {regions[r]}" for r in data.REGIONS_ORDER if regions[r])
    timeline = " &nbsp;\u00b7&nbsp; ".join(
        f"<b>{t}</b> {e}" for t, e in data.TIMELINE)

    stats = "".join(
        f'<div class="stat"><div class="stat-num">{num}</div>'
        f'<div class="stat-label">{label}</div></div>'
        for num, label in data.STATS)

    also_cols = [[], [], []]
    for i, (n, text, src, _r, _f) in enumerate(data.ALSO):
        also_cols[i % 3].append(
            f'<div class="also-item"><b>{n}.</b> {text} '
            f'<span class="also-src">({src})</span></div>')
    also_html = "".join(
        f'<div class="also-col">{"".join(c)}</div>' for c in also_cols)

    left_out = "".join(
        f'<div class="left-item"><b>{t}</b> \u2014 {d}</div>'
        for t, d in data.LEFT_OUT)

    css = f"""
    @font-face {{ font-family:'Playfair Display'; font-weight:700 900;
      src:url(data:font/woff2;base64,{playfair}) format('woff2'); }}
    @font-face {{ font-family:'Oswald'; font-weight:500 700;
      src:url(data:font/woff2;base64,{oswald}) format('woff2'); }}
    @font-face {{ font-family:'Libre Franklin'; font-weight:400 800;
      src:url(data:font/woff2;base64,{franklin}) format('woff2'); }}
    * {{ margin:0; padding:0; box-sizing:border-box; }}
    body {{ background:{PAPER}; color:{INK};
      font-family:'Libre Franklin', sans-serif; }}
    .page {{ width:1024px; height:1024px; padding:8px 14px 6px;
      background:{PAPER}; overflow:hidden; }}
    .topstrip {{ display:flex; justify-content:space-between; align-items:baseline;
      border-bottom:2.5px solid {INK}; padding-bottom:3px; }}
    .topstrip .left {{ font-family:Oswald,sans-serif; font-weight:700;
      font-size:12px; letter-spacing:2.5px; }}
    .topstrip .right {{ font-family:Oswald,sans-serif; font-weight:600;
      font-size:10.5px; letter-spacing:1px; }}
    .masthead {{ text-align:center; padding:5px 0 3px; }}
    .masthead h1 {{ font-family:'Playfair Display',serif; font-weight:900;
      font-size:46px; line-height:1.02; letter-spacing:1px; }}
    .masthead .sub {{ font-style:italic; font-weight:600; font-size:13px;
      color:{CRIMSON}; margin-top:2px; }}
    .stats {{ display:flex; border-top:1.5px solid {INK};
      border-bottom:1.5px solid {INK}; padding:3px 0; }}
    .stat {{ flex:1; text-align:center; border-left:1px solid #C9BFA9; }}
    .stat:first-child {{ border-left:none; }}
    .stat-num {{ font-family:Oswald,sans-serif; font-weight:700; font-size:20px;
      line-height:1.05; }}
    .stat-label {{ font-family:Oswald,sans-serif; font-weight:500; font-size:7.5px;
      letter-spacing:1px; color:#5A5348; }}
    .regionstrip, .timeline {{ font-family:Oswald,sans-serif; font-weight:600;
      font-size:9px; letter-spacing:0.6px; padding:3px 0 0; white-space:nowrap; }}
    .regionstrip b {{ color:{CRIMSON}; }}
    .timeline {{ border-bottom:1.5px solid {INK}; padding-bottom:4px; }}
    .timeline b {{ color:{COBALT}; }}
    .leads {{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:10px;
      margin-top:5px; }}
    .lead {{ border:1.5px solid {INK}; background:#FBF8F0; padding:5px 7px 4px; }}
    .lead-scene {{ height:56px; overflow:hidden; }}
    .lead-scene svg {{ width:100%; height:100%; }}
    .lead-kicker {{ font-family:Oswald,sans-serif; font-weight:600; font-size:9px;
      letter-spacing:1px; color:{CRIMSON}; margin-top:4px; }}
    .lead-head {{ font-family:Oswald,sans-serif; font-weight:700; font-size:15.5px;
      line-height:1.05; margin-top:1px; }}
    .lead-body {{ font-size:9.5px; line-height:1.3; margin-top:3px; }}
    .lead-src {{ font-family:Oswald,sans-serif; font-weight:500; font-size:8.5px;
      letter-spacing:0.5px; color:#5A5348; margin-top:4px; }}
    .smalls {{ display:grid; grid-template-columns:repeat(5,1fr); gap:8px;
      margin-top:6px; }}
    .small {{ border:1px solid {INK}; background:#FBF8F0; padding:4px 5px; }}
    .small-scene {{ height:28px; overflow:hidden; }}
    .small-scene svg {{ width:100%; height:100%; }}
    .small-kicker {{ font-family:Oswald,sans-serif; font-weight:600; font-size:7.5px;
      letter-spacing:0.8px; color:{CRIMSON}; margin-top:3px; }}
    .small-head {{ font-family:Oswald,sans-serif; font-weight:700; font-size:11px;
      line-height:1.1; margin-top:1px; min-height:20px; }}
    .small-body {{ font-size:8px; line-height:1.25; margin-top:2px; }}
    .small-src {{ font-family:Oswald,sans-serif; font-weight:500; font-size:7.5px;
      letter-spacing:0.4px; color:#5A5348; margin-top:3px; }}
    .maphead {{ font-family:Oswald,sans-serif; font-weight:700; font-size:11px;
      letter-spacing:1.5px; margin-top:4px; }}
    .maphead span {{ color:{CRIMSON}; }}
    .map {{ height:140px; overflow:hidden; border:1.5px solid {INK}; margin-top:3px; }}
    .map svg {{ width:100%; height:100%; }}
    .alsohead {{ font-family:Oswald,sans-serif; font-weight:700; font-size:11px;
      letter-spacing:1.5px; margin-top:4px; }}
    .alsohead span {{ color:{CRIMSON}; }}
    .also {{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:0 14px;
      margin-top:2px; }}
    .also-item {{ font-size:8.5px; line-height:1.12; padding:1px 0; }}
    .also-src {{ color:#5A5348; font-size:8px; }}
    .datecheck {{ border:1.5px solid {CRIMSON}; margin-top:4px; padding:4px 8px 3px; }}
    .datecheck h2 {{ font-family:Oswald,sans-serif; font-weight:700; font-size:10.5px;
      letter-spacing:1.5px; color:{CRIMSON}; }}
    .datecheck h2 span {{ color:{INK}; font-weight:500; letter-spacing:0.5px;
      font-size:9px; }}
    .left-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:0 16px; }}
    .left-item {{ font-size:8.5px; line-height:1.2; }}
    .footer {{ border-top:2px solid {INK}; margin-top:4px; padding-top:3px;
      font-size:7.5px; line-height:1.4; }}
    .footer .legend {{ font-family:Oswald,sans-serif; font-weight:600;
      font-size:8.5px; letter-spacing:0.5px; }}
    .footer .sources {{ color:#5A5348; }}
    """

    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>{css}</style></head>
<body><div class="page">
  <div class="topstrip">
    <div class="left">THE WORLD ON ONE PAGE</div>
    <div class="right">{n_stories} STORIES &nbsp;\u00b7&nbsp; {n_regions} REGIONS
      &nbsp;\u00b7&nbsp; {n_fields} FIELDS &nbsp;\u00b7&nbsp; ALL FROM {data.DATE_LINE}</div>
  </div>
  <div class="masthead">
    <h1>{data.DATE_LINE}</h1>
    <div class="sub">{data.SUBHEAD}</div>
  </div>
  <div class="stats">{stats}</div>
  <div class="regionstrip">{region_chips}</div>
  <div class="timeline">THE DAY IN UTC &nbsp;\u2014&nbsp; {timeline}</div>
  <div class="leads">{''.join(_lead(p) for p in leads)}</div>
  <div class="smalls">{''.join(_small(p) for p in smalls)}</div>
  <div class="maphead">WHERE IT HAPPENED <span>\u2014 13 NUMBERED STORIES ON THE MAP</span></div>
  <div class="map">{map_svg(panels, 1000, 140)}</div>
  <div class="alsohead">ALSO ON THURSDAY <span>\u2014 {len(data.ALSO)} MORE STORIES</span></div>
  <div class="also">{also_html}</div>
  <div class="datecheck">
    <h2>DATE CHECK \u2014 WE LEFT THESE OUT ON PURPOSE
      <span>&nbsp; They happened on other days, or are not yet proven.</span></h2>
    <div class="left-grid">{left_out}</div>
  </div>
  <div class="footer">
    <div class="legend">HOW SURE: &nbsp;
      <span style="background:{COBALT};color:#F4EFE4;padding:0 4px;">OFFICIAL</span> the authority\u2019s own words &nbsp;
      <span style="background:{EMERALD};color:#F4EFE4;padding:0 4px;">CONFIRMED</span> 2+ outlets &nbsp;
      <span style="background:{GOLD};padding:0 4px;">REPORTED</span> one outlet / preliminary &nbsp;
      <span style="background:{CRIMSON};color:#F4EFE4;padding:0 4px;">CLAIM</span> one side, unverified
      &nbsp;&nbsp;|&nbsp;&nbsp; Scenes are drawn illustrations, not photographs. Times UTC.</div>
    <div class="sources">{data.SOURCES_LINE}</div>
  </div>
</div></body></html>"""

    outdir = os.path.join(ROOT, "build")
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "page.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {out} ({len(html)} bytes)")
    print(f"stories={n_stories} regions={n_regions} fields={n_fields} "
          f"panels={len(panels)} also={len(data.ALSO)} scenes={len(panels)}")


if __name__ == "__main__":
    build_html()
