# World map: decodes the public-domain Natural Earth land TopoJSON
# (world-atlas land-110m) into one SVG path, equirectangular projection,
# and places numbered pins by latitude/longitude.
# The TopoJSON is a public dataset (CDN), not entry code; only this decoder
# and the projection math below are written here.

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
LAND_PATH = os.path.join(HERE, "..", "..", "build-assets", "land-110m.json")
ALT_PATH = os.path.join(HERE, "..", "build-assets", "land-110m.json")


def _load_land():
    for p in (LAND_PATH, ALT_PATH):
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                return json.load(f)
    raise FileNotFoundError("land-110m.json not found next to the repo")


def _decode_arcs(topo):
    """TopoJSON arcs are delta-encoded; returns a list of absolute polylines."""
    transform = topo["transform"]
    sx, sy = transform["scale"]
    tx, ty = transform["translate"]
    out = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x += dx
            y += dy
            pts.append((x * sx + tx, y * sy + ty))
        out.append(pts)
    return out


def _rings(topo, arcs):
    """Expand the 'land' geometry into a list of rings.

    Handles both Polygon (arcs = list of rings) and MultiPolygon
    (arcs = list of polygons, each a list of rings).
    """
    geom = topo["objects"]["land"]
    geoms = geom["geometries"] if geom["type"] == "GeometryCollection" else [geom]
    polys = []
    for g in geoms:
        if g["type"] == "MultiPolygon":
            polys.extend(g["arcs"])
        elif g["type"] == "Polygon":
            polys.append(g["arcs"])
    rings = []
    for poly in polys:
        for ring_idx in poly:
            ring = []
            for ai in ring_idx:
                pts = arcs[ai] if ai >= 0 else list(reversed(arcs[~ai]))
                if ring and ring[-1] == pts[0]:
                    pts = pts[1:]
                ring.extend(pts)
            if ring:
                rings.append(ring)
    return rings


def land_path(width=1000, height=500):
    """SVG path data for all land, equirectangular: lon -180..180, lat 90..-90."""
    topo = _load_land()
    arcs = _decode_arcs(topo)
    rings = _rings(topo, arcs)
    parts = []
    for ring in rings:
        cmds = []
        for i, (lon, lat) in enumerate(ring):
            x = (lon + 180.0) / 360.0 * width
            y = (90.0 - lat) / 180.0 * height
            cmds.append(("M" if i == 0 else "L") + f"{x:.1f},{y:.1f}")
        cmds.append("Z")
        parts.append(" ".join(cmds))
    return " ".join(parts)


def pin_xy(lat, lon, width=1000, height=500):
    """Equirectangular pin position for a lat/lon in the same viewBox."""
    x = (lon + 180.0) / 360.0 * width
    y = (90.0 - lat) / 180.0 * height
    return x, y


# Pins whose true positions collide at this scale get a display offset
# (dx, dy in viewBox units) plus a thin leader line back to the true spot.
OFFSETS = {
    7: (-40, -4),    # Paris vs Brussels (9)
    10: (-38, 16),   # Washington vs New York (12)
    11: (26, 6),     # Rafah vs Kyiv (2)
    5: (24, -6),     # Kathmandu vs New Delhi (6)
    3: (-24, 14),    # Clipper vs Mauritania (8)
}


def map_svg(panels, width=1000, height=500):
    """Full world map with numbered pins for the 13 illustrated panels."""
    path = land_path(width, height)
    pins = []
    for p in panels:
        x, y = pin_xy(p["lat"], p["lon"], width, height)
        dx, dy = OFFSETS.get(p["n"], (0, 0))
        px, py = x + dx, y + dy
        leader = ""
        if dx or dy:
            leader = (
                f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{px:.0f}" y2="{py:.0f}" '
                f'stroke="#B8231E" stroke-width="1.5"/>'
                f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.5" fill="#B8231E"/>'
            )
        pins.append(
            leader
            + f'<g><circle cx="{px:.0f}" cy="{py:.0f}" r="13" fill="#B8231E" '
            f'stroke="#F4EFE4" stroke-width="2"/>'
            f'<text x="{px:.0f}" y="{py + 4:.0f}" text-anchor="middle" '
            f'font-family="Oswald, sans-serif" font-size="13" font-weight="600" '
            f'fill="#F4EFE4">{p["n"]}</text></g>'
        )
    h25, h50, h75 = height * 0.25, height * 0.5, height * 0.75
    return (
        f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">'
        f'<rect width="{width}" height="{height}" fill="#DCE8EF"/>'
        '<g stroke="#F4EFE4" stroke-width="1.2">'
        f'<line x1="0" y1="{h25:.0f}" x2="{width}" y2="{h25:.0f}" stroke-dasharray="3 5"/>'
        f'<line x1="0" y1="{h50:.0f}" x2="{width}" y2="{h50:.0f}" stroke-dasharray="3 5"/>'
        f'<line x1="0" y1="{h75:.0f}" x2="{width}" y2="{h75:.0f}" stroke-dasharray="3 5"/>'
        "</g>"
        f'<path d="{path}" fill="#1E6B45" stroke="#F4EFE4" stroke-width="0.8"/>'
        + "".join(pins)
        + "</svg>"
    )
