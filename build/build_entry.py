# -*- coding: utf-8 -*-
"""Broadsheet renderer: Friday 27 November 2026 world news, 1024x1024 PNG.

Renders the HTML at device_scale_factor=2 (2048x2048 supersampled) with
antialiased text + geometricPrecision, then downsamples to 1024x1024 with
LANCZOS (kills DirectWrite S->8 bitmap-hinting corruption per playbook).
Exports audit crops (2x masthead/KPI + kicker rows + 300px thumb).
"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from stories import (REGIONS, REGION_COLOR, TIERS, LEADS, CARDS, BRIEFS,
                     KPI, UTC_ITEMS, SUBDECK, DATE_CHECK_LEFT,
                     DATE_CHECK_NOTYET, FOOTER_NOTE, region_tally, field_count)

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "out").resolve()
OUT.mkdir(parents=True, exist_ok=True)

INK = "#16130E"
PAPER = "#F7F2E7"
CARD = "#FFFDF8"
HAIR = "#D8CFC0"
RED = "#B91C1C"
NAVY = "#12315E"

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def badge(tier):
    t = TIERS[tier]
    label = "REPORTED (R)" if tier == "REPORTED" else tier
    return (f'<span class="badge" style="background:{t["bg"]};color:{t["fg"]};'
            f'border:0.8px solid {t["border"]}">{label}</span>')

def numdot(n, color, size=13, fs=7.5):
    return (f'<span class="numdot" style="background:{color};width:{size}px;'
            f'height:{size}px;font-size:{fs}px">{n}</span>')

# ---------------------------------------------------------------- SVG illos
def svg_frame(inner, w, h, sky=True):
    # flat two-band day scene (newspaper-vector look; compresses tiny)
    sky_rect = ('<rect x="0" y="0" width="100%" height="55%" fill="#D8E6EE"/>'
                '<rect x="0" y="55%" width="100%" height="45%" fill="#EAE0C8"/>') if sky else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'preserveAspectRatio="none" style="width:100%;height:100%;display:block">'
            f'{sky_rect}{inner}</svg>')

def illo(kind, w, h):
    """Daylight editorial scene, full-bleed. 300x100-ish coordinate space."""
    W, H = 300, 100
    if kind == "ship":
        inner = (
            '<path d="M0,64 L300,64" stroke="#7FA8C9" stroke-width="2"/>'
            '<path d="M70,64 L84,42 L216,42 L230,64 Z" fill="#0E2A47"/>'
            '<rect x="104" y="30" width="92" height="12" fill="#F2F7FB"/>'
            '<rect x="106" y="31" width="12" height="10" fill="#1D4ED8"/>'
            '<rect x="121" y="31" width="12" height="10" fill="#B91C1C"/>'
            '<rect x="136" y="31" width="12" height="10" fill="#047857"/>'
            '<rect x="151" y="31" width="12" height="10" fill="#B45309"/>'
            '<rect x="166" y="31" width="12" height="10" fill="#7C3AED"/>'
            '<rect x="126" y="18" width="16" height="12" fill="#DDE7EF"/>'
            '<path d="M150,6 L150,18" stroke="#55606B" stroke-width="2"/>'
            # strike flash
            '<circle cx="228" cy="26" r="5" fill="#F59E0B"/>'
            '<path d="M222,20 L234,32 M234,20 L222,32 M228,15 L228,37 M217,26 L239,26" '
            'stroke="#F59E0B" stroke-width="2.4"/>'
            '<path d="M40,20 q14,-8 28,0 q14,8 28,0" stroke="#8FA8BC" stroke-width="2" fill="none"/>'
            '<path d="M40,28 q14,-8 28,0 q14,8 28,0" stroke="#A9BFCE" stroke-width="1.6" fill="none"/>'
        )
    elif kind == "chart_up":
        inner = (
            '<rect x="26" y="18" width="248" height="70" fill="#FFFFFF" stroke="#CBD5E1"/>'
            '<path d="M40,80 L80,72 L120,74 L160,60 L200,48 L248,28" fill="none" stroke="#16A34A" stroke-width="3"/>'
            '<path d="M40,80 L80,72 L120,74 L160,60 L200,48 L248,28 L248,84 L40,84 Z" fill="#16A34A" opacity="0.14"/>'
            '<rect x="52" y="62" width="14" height="18" fill="#16A34A"/>'
            '<rect x="92" y="54" width="14" height="26" fill="#16A34A"/>'
            '<rect x="132" y="50" width="14" height="30" fill="#16A34A"/>'
            '<rect x="172" y="42" width="14" height="38" fill="#16A34A"/>'
            '<rect x="212" y="32" width="14" height="48" fill="#16A34A"/>'
            '<path d="M236,22 L248,34 M248,34 L244,26 M248,34 L240,34" stroke="#16A34A" stroke-width="3"/>'
            '<rect x="30" y="86" width="240" height="4" fill="#CBD5E1"/>'
        )
    elif kind == "chamber":
        seats = ""
        import math
        cx, cy = 150, 92
        for i in range(120):
            ang = math.pi * (0.06 + 0.88 * i / 119.0)
            r1, r2 = 52, 64
            col = "#1D4ED8" if i < 65 else "#B45309"
            x1, y1 = cx + r1 * math.cos(ang), cy - r1 * math.sin(ang) * 0.9
            seats += (f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="3.1" fill="{col}"/>')
        inner = (
            '<rect x="0" y="0" width="300" height="60" fill="#EAF0F5"/>'
            f'{seats}'
            '<rect x="118" y="82" width="64" height="9" fill="#334155"/>'
            '<text x="150" y="90" font-family="Arial" font-size="9" font-weight="bold" '
            'fill="#FFFFFF" text-anchor="middle">65 of 130</text>'
        )
    elif kind == "drones":
        ds = ""
        for (x, y, r) in [(40, 26, 5), (78, 14, 4), (118, 30, 5), (158, 18, 4),
                          (196, 34, 5), (232, 16, 4), (262, 30, 4)]:
            ds += (f'<g><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.42}" fill="#334155"/>'
                   f'<path d="M{x-6},{y} L{x+6},{y}" stroke="#334155" stroke-width="1.6"/>'
                   f'<circle cx="{x-5}" cy="{y}" r="1.4" fill="#64748B"/>'
                   f'<circle cx="{x+5}" cy="{y}" r="1.4" fill="#64748B"/></g>')
        inner = (
            '<rect x="0" y="62" width="300" height="38" fill="#D9E4EC"/>'
            '<rect x="10" y="52" width="70" height="14" fill="#64748B"/>'
            '<rect x="10" y="44" width="6" height="22" fill="#475569"/>'
            '<rect x="30" y="40" width="6" height="26" fill="#475569"/>'
            '<rect x="50" y="44" width="6" height="22" fill="#475569"/>'
            '<path d="M96,66 L150,66 L150,58 L206,58 L206,66 L286,66" stroke="#475569" stroke-width="2.4" fill="none"/>'
            '<path d="M120,66 L120,50 L136,50 L136,66" stroke="#475569" stroke-width="2" fill="none"/>'
            '<rect x="220" y="50" width="42" height="16" fill="#64748B"/>'
            '<path d="M220,58 L206,58" stroke="#475569" stroke-width="2"/>'
            '<path d="M0,84 L300,84" stroke="#B91C1C" stroke-width="2" stroke-dasharray="8 5"/>'
            f'{ds}'
        )
    elif kind == "padlock":
        inner = (
            '<rect x="0" y="60" width="300" height="40" fill="#DCE4EA"/>'
            '<rect x="24" y="26" width="96" height="60" rx="4" fill="#12315E"/>'
            '<rect x="30" y="33" width="84" height="7" fill="#3E5F8F"/>'
            '<rect x="30" y="44" width="84" height="7" fill="#3E5F8F"/>'
            '<rect x="30" y="55" width="84" height="7" fill="#3E5F8F"/>'
            '<rect x="30" y="66" width="84" height="7" fill="#3E5F8F"/>'
            '<rect x="30" y="77" width="52" height="5" fill="#3E5F8F"/>'
            '<g><rect x="168" y="34" width="60" height="46" rx="6" fill="#FDE68A"/>'
            '<path d="M180,34 L180,26 a18,14 0 0 1 36,0 L216,34" fill="none" stroke="#92400E" stroke-width="6"/>'
            '<circle cx="198" cy="54" r="6" fill="#92400E"/>'
            '<rect x="196" y="54" width="4" height="12" fill="#92400E"/></g>'
        )
    elif kind == "parliament":
        inner = (
            '<rect x="0" y="58" width="300" height="42" fill="#E3E9DC"/>'
            '<path d="M60,84 L60,44 L150,30 L240,44 L240,84 Z" fill="#F4F1E4" stroke="#8C8267" stroke-width="1.6"/>'
            '<path d="M126,30 L150,14 L174,30" fill="#B45309"/>'
            '<rect x="84" y="52" width="132" height="32" fill="#FFFFFF" stroke="#8C8267" stroke-width="1.4"/>'
            '<rect x="92" y="58" width="26" height="20" fill="#9DB6CC"/>'
            '<rect x="124" y="58" width="26" height="20" fill="#9DB6CC"/>'
            '<rect x="156" y="58" width="26" height="20" fill="#9DB6CC"/>'
            '<rect x="188" y="58" width="20" height="20" fill="#9DB6CC"/>'
            '<rect x="30" y="88" width="240" height="5" fill="#64748B"/>'
            '<text x="292" y="84" font-family="Arial" font-size="12" font-weight="bold" '
            'fill="#12315E" text-anchor="end">317&#8211;260</text>'
        )
    elif kind == "gavel":
        inner = (
            '<rect x="0" y="58" width="300" height="42" fill="#EDE4D3"/>'
            '<rect x="120" y="62" width="120" height="12" rx="3" fill="#7C5A2E"/>'
            '<g transform="rotate(-38 160 52)">'
            '<rect x="146" y="20" width="28" height="52" rx="5" fill="#8A6534"/>'
            '<rect x="138" y="16" width="44" height="12" rx="4" fill="#6E4F27"/>'
            '<rect x="138" y="64" width="44" height="12" rx="4" fill="#6E4F27"/></g>'
            '<circle cx="214" cy="40" r="7" fill="none" stroke="#8A6534" stroke-width="2.4"/>'
            '<path d="M219,45 L228,54" stroke="#8A6534" stroke-width="3"/>'
            '<text x="36" y="40" font-family="Arial" font-size="15" font-weight="bold" '
            'fill="#12315E">123</text>'
            '<text x="36" y="52" font-family="Arial" font-size="7.5" fill="#57534E">DEATHS</text>'
        )
    elif kind == "seats":
        import math
        dots = ""
        cols = ["#7C3AED"] * 33 + ["#C4B5FD"] * 47
        for i, c in enumerate(cols):
            row, col = i // 20, i % 20
            x, y = 40 + col * 12, 22 + row * 12
            dots += f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>'
        inner = (
            '<rect x="0" y="58" width="300" height="42" fill="#E9E3F2"/>'
            f'{dots}'
            '<path d="M212,30 L262,30 L262,20 L272,32 L262,44 L262,34 L212,34 Z" fill="#B91C1C"/>'
            '<text x="212" y="52" font-family="Arial" font-size="12" font-weight="bold" fill="#B91C1C">543 &#8594; 850</text>'
            '<rect x="0" y="86" width="300" height="3" fill="#CBD5E1"/>'
        )
    elif kind == "clinic":
        inner = (
            '<rect x="0" y="56" width="300" height="44" fill="#E2E7DE"/>'
            '<rect x="40" y="30" width="130" height="52" fill="#F8F7F1" stroke="#8C8267" stroke-width="1.6"/>'
            '<rect x="40" y="30" width="130" height="14" fill="#B91C1C"/>'
            '<path d="M70,44 L78,44 L78,52 L86,52 L86,60 L78,60 L78,68 L70,68 L70,60 L62,60 L62,52 L70,52 Z" fill="#B91C1C"/>'
            '<rect x="126" y="52" width="34" height="30" fill="#D9D2C2"/>'
            '<rect x="196" y="40" width="70" height="42" fill="#F1EFE6" stroke="#8C8267" stroke-width="1.4"/>'
            '<circle cx="214" cy="56" r="7" fill="#12315E"/><rect x="212" y="56" width="4" height="11" fill="#12315E"/>'
            '<circle cx="246" cy="56" r="7" fill="#12315E"/><rect x="244" y="56" width="4" height="11" fill="#12315E"/>'
        )
    elif kind == "skater":
        inner = (
            '<rect x="0" y="64" width="300" height="36" fill="#DCEAF2"/>'
            '<ellipse cx="150" cy="88" rx="140" ry="8" fill="#BFD9E6"/>'
            '<g transform="translate(140,0)">'
            '<circle cx="0" cy="22" r="7" fill="#12315E"/>'
            '<path d="M-4,29 C-14,44 -8,52 2,58 C10,62 16,66 12,74" fill="none" stroke="#12315E" stroke-width="4"/>'
            '<path d="M0,58 L-22,66" stroke="#12315E" stroke-width="3.4"/>'
            '<path d="M12,74 L20,84 L30,80" stroke="#12315E" stroke-width="2.6" fill="none"/>'
            '<path d="M2,36 L-16,50" stroke="#12315E" stroke-width="3.4"/>'
            '<path d="M-28,78 L36,78" stroke="#7FA8C9" stroke-width="2.4"/>'
            '</g>'
            '<text x="36" y="34" font-family="Arial" font-size="17" font-weight="bold" fill="#B91C1C">114.81</text>'
            '<text x="36" y="45" font-family="Arial" font-size="7.5" fill="#57534E">WORLD RECORD SP</text>'
        )
    elif kind == "chart_down":
        inner = (
            '<rect x="26" y="14" width="248" height="74" fill="#FFFFFF" stroke="#CBD5E1"/>'
            '<path d="M40,30 L90,36 L140,52 L190,58 L240,74" fill="none" stroke="#B91C1C" stroke-width="3"/>'
            '<path d="M240,74 L232,66 M240,74 L232,74" stroke="#B91C1C" stroke-width="3"/>'
            '<path d="M40,30 L90,36 L140,52 L190,58 L240,74 L240,84 L40,84 Z" fill="#B91C1C" opacity="0.10"/>'
            '<path d="M36,86 L264,86" stroke="#CBD5E1" stroke-width="3"/>'
            '<text x="36" y="28" font-family="Arial" font-size="14" font-weight="bold" '
            'fill="#B91C1C">&#8722;0.2%</text>'
            '<rect x="0" y="92" width="300" height="8" fill="#E3E9DC"/>'
        )
    else:
        inner = ""
    return svg_frame(inner, W, H)

# ---------------------------------------------------------------- world map
LANDMASSES = [
    [(-168,65),(-161,70),(-141,70),(-126,71),(-110,73),(-96,70),(-83,66),(-79,61),
     (-90,57),(-82,53),(-76,61),(-64,60),(-55,52),(-61,46),(-67,45),(-70,42),
     (-75,37),(-81,31),(-80,25),(-82,25),(-83,29),(-89,30),(-97,26),(-96,20),
     (-90,21),(-87,21),(-88,16),(-84,11),(-78,8),(-80,8),(-86,11),(-93,14),
     (-105,19),(-106,24),(-110,23),(-112,28),(-114,31),(-110,24),(-114,31),(-117,32),
     (-122,37),(-124,43),(-124,49),(-132,55),(-145,60),(-154,58),(-162,55),(-166,60)],
    [(-85,22),(-78,22),(-74,20),(-79,20)],
    [(-52,60),(-43,60),(-32,68),(-18,75),(-20,82),(-45,83),(-62,79),(-58,72),(-52,66)],
    [(-78,9),(-72,12),(-62,10),(-50,1),(-35,-6),(-38,-14),(-41,-22),(-48,-27),
     (-53,-34),(-62,-40),(-66,-48),(-68,-55),(-74,-52),(-73,-42),(-71,-30),(-71,-18),
     (-77,-12),(-81,-5),(-79,2)],
    [(-9,37),(-9,43),(-2,43),(-4,48),(2,51),(8,54),(9,57),(11,55),(12,56),(10,58),
     (5,61),(14,68),(28,71),(42,67),(60,69),(60,55),(47,46),(38,45),(30,46),(28,41),
     (24,38),(22,37),(19,40),(16,38),(12,42),(14,45),(10,44),(5,43),(2,41),(-5,36)],
    [(-6,50),(1,51),(1,53),(-2,58),(-6,57),(-5,52)],
    [(-10,52),(-6,52),(-6,55),(-10,54)],
    [(-17,15),(-16,22),(-12,28),(-6,36),(10,37),(11,33),(25,32),(32,31),(35,26),
     (43,12),(51,12),(49,5),(41,-2),(40,-11),(35,-20),(33,-26),(27,-33),(18,-35),
     (15,-26),(12,-16),(12,-6),(9,4),(2,6),(-8,4),(-14,9)],
    [(44,-25),(47,-25),(50,-15),(48,-12),(44,-18)],
    [(27,41),(36,37),(35,31),(33,29),(39,21),(43,13),(52,15),(59,22),(56,26),(50,29),
     (56,27),(62,25),(68,24),(73,19),(77,8),(80,13),(88,22),(92,21),(97,16),(100,13),
     (104,2),(103,7),(109,13),(107,21),(114,22),(121,25),(122,31),(119,35),(122,38),
     (124,40),(126,35),(129,35),(129,40),(134,43),(141,53),(140,59),(155,61),(162,59),
     (170,66),(178,67),(165,70),(135,72),(105,76),(82,73),(68,70),(60,69),(60,55),
     (47,46),(41,42),(36,41)],
    [(130,31),(132,33),(136,34),(140,35.5),(141,38),(141,41),(139,40),(137,37),(133,35),(130,33)],
    [(140,42),(145,43),(144,45),(141,45)],
    [(95,5),(100,2),(105,-5),(103,-6),(98,1)],
    [(105.5,-6.2),(114.5,-8.3),(114.5,-6.8),(106,-5.6)],
    [(109,2),(117,6),(118,2),(116,-3),(110,-3)],
    [(120,18),(123,14),(126,8),(123,6),(121,12)],
    [(114,-22),(122,-17),(131,-12),(136,-12),(142,-11),(146,-18),(153,-26),(151,-34),
     (145,-38),(138,-35),(131,-32),(122,-34),(115,-34),(113,-26)],
    [(173,-35),(178,-38),(174,-42),(167,-46),(172,-43),(175,-40)],
]

def proj(lon, lat, w, h):
    x = (lon + 178.0) / 358.0 * w
    y = (78.0 - lat) / 136.0 * h
    return round(x, 1), round(y, 1)

def map_svg(w=286, h=148):
    paths = []
    for poly in LANDMASSES:
        pts = " ".join(f"{'M' if i==0 else 'L'}{proj(lo, la, w, h)[0]},{proj(lo, la, w, h)[1]}"
                       for i, (lo, la) in enumerate(poly)) + " Z"
        paths.append(f'<path d="{pts}" fill="#DDD4BE" stroke="#92866D" stroke-width="0.8"/>')
    pinned = LEADS + CARDS
    dots, leaders = [], []
    seen = []
    for s in pinned:
        x, y = proj(s["lon"], s["lat"], w, h)
        seen.append((x, y))
    # short leader lifts for crowded Europe
    lift = {
        5: (-12, -10), 6: (6, -12), 11: (-16, 4), 4: (14, -14), 9: (8, -10),
    }
    for s in pinned:
        x, y = proj(s["lon"], s["lat"], w, h)
        dx, dy = lift.get(s["num"], (0, 0))
        lx, ly = x + dx, y + dy
        c = REGION_COLOR[s["region"]]
        leaders.append(f'<line x1="{x}" y1="{y}" x2="{lx}" y2="{ly}" stroke="{c}" stroke-width="0.8"/>')
        dots.append(f'<circle cx="{x}" cy="{y}" r="2.2" fill="{c}" stroke="#FFF" stroke-width="0.7"/>')
        leaders.append(f'<circle cx="{lx}" cy="{ly}" r="6.4" fill="{c}" stroke="#FFFFFF" stroke-width="1.1"/>'
                       f'<text x="{lx}" y="{ly+2.3}" font-family="Arial" font-size="6.6" '
                       f'font-weight="bold" fill="#FFFFFF" text-anchor="middle">{s["num"]}</text>')
    tally = region_tally()
    legend = " &#183; ".join(f'<tspan fill="{REGION_COLOR[k]}">{k.split(".")[0]} {v}</tspan>'
                             for k, v in tally.items())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid meet" '
            f'style="width:100%;height:100%;display:block">'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#F1EBDC"/>'
            f'{"".join(paths)}{"".join(leaders)}{"".join(dots)}</svg>'), tally

# ---------------------------------------------------------------- page
def region_pills():
    pills = []
    for label, color in REGIONS:
        n = region_tally()[label]
        pills.append(f'<span class="pill" style="background:{color}">{label} {n}</span>')
    return "".join(pills)

def lead_html(s):
    c = REGION_COLOR[s["region"]]
    return f'''
<div class="lead">
  {illo(s["illo"], 0, 0).replace("<svg ", f'<svg class="illo-lead" ')}
  <div class="kickrow">{numdot(s["num"], c)}<span class="place" style="color:{c}">{esc(s["place"])} &middot; {esc(s["field"])}</span>{badge(s["tier"])}</div>
  <div class="lead-h">{esc(s["headline"])}</div>
  <div class="lead-b">{esc(s["body"])}</div>
  <div class="why"><b>WHY IT MATTERS</b> {esc(s["why"])}</div>
  <div class="src">{esc(s["src"])}</div>
</div>'''

def card_html(s):
    c = REGION_COLOR[s["region"]]
    return f'''
<div class="card">
  <div class="card-illo">{illo(s["illo"], 0, 0).replace("<svg ", f'<svg class="illo-card" ')}
    <div class="card-badge">{badge(s["tier"])}</div></div>
  <div class="kickrow">{numdot(s["num"], c, 11, 6.6)}<span class="place" style="color:{c};font-size:7.6px">{esc(s["place"])} &middot; {esc(s["field"])}</span></div>
  <div class="card-h">{esc(s["headline"])}</div>
  <div class="card-b">{esc(s["body"])}</div>
  <div class="src">{esc(s["src"])}</div>
</div>'''

def brief_html(s):
    c = REGION_COLOR[s["region"]]
    tag = " (R)" if s["tier"] == "REPORTED" else ""
    return (f'<div class="brief">{numdot(s["num"], c, 11, 6.4)}'
            f'<span class="brief-place">{esc(s["place"])}:</span> {esc(s["text"])} '
            f'<span class="brief-src">({esc(s["src"])}{tag})</span></div>')

map_svg_str, _ = map_svg()

HTML = f'''<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
* {{ margin:0; padding:0; box-sizing:border-box; -webkit-font-smoothing:antialiased; text-rendering:geometricPrecision; }}
body {{ width:1024px; height:1024px; overflow:hidden; background:{PAPER};
       font-family:Arial, Helvetica, sans-serif; color:{INK}; }}
.page {{ padding:8px 10px 6px 10px; display:flex; flex-direction:column; height:100%; }}
.eyebrow {{ display:flex; justify-content:space-between; align-items:center;
            border-bottom:2px solid {INK}; padding-bottom:3px; }}
.eyebrow-l {{ font-size:9.5px; font-weight:bold; letter-spacing:1.1px; color:{RED}; }}
.eyebrow-r {{ font-size:9.5px; font-weight:bold; letter-spacing:0.4px; color:{INK}; }}
.masthead {{ font-family:"Times New Roman", Times, serif; font-weight:bold;
             font-size:48px; line-height:1.04; text-align:center; margin-top:2px; }}
.subdeck {{ font-family:"Times New Roman", Times, serif; font-style:italic;
            font-size:12.5px; text-align:center; color:#7F1D1D; margin-top:2px;
            font-weight:bold; }}
.pills {{ display:flex; gap:4px; justify-content:center; margin-top:4px; }}
.pill {{ color:#fff; font-size:8.6px; font-weight:bold; padding:2.5px 6px 2px 6px;
         border-radius:2px; line-height:1.15; }}
.utc {{ margin-top:4px; background:{NAVY}; color:#FFFFFF; font-size:8.8px; font-weight:bold;
        padding:3.5px 8px; display:flex; gap:0; line-height:1.25; }}
.utc b {{ color:#F5C518; }}
.utc .u {{ white-space:nowrap; }}
.utc i {{ font-style:normal; color:#B9C6D8; padding:0 4px; }}
.mainrow {{ display:flex; gap:6px; margin-top:4px; }}
.leads {{ display:flex; gap:6px; flex:1; }}
.lead {{ flex:1; background:{CARD}; border:1px solid {HAIR}; display:flex; flex-direction:column;
         position:relative; min-width:0; }}
.illo-lead {{ width:100%; height:78px; }}
.kickrow {{ display:flex; align-items:center; gap:4px; padding:4px 6px 0 6px; }}
.numdot {{ color:#fff; font-weight:bold; border-radius:50%; display:inline-flex;
           align-items:center; justify-content:center; line-height:1; flex:none; }}
.place {{ font-size:9.2px; font-weight:bold; letter-spacing:0.5px; flex:1; white-space:nowrap; }}
.badge {{ font-size:7.2px; font-weight:bold; padding:1.6px 4.5px 1.2px 4.5px; border-radius:2px;
          letter-spacing:0.4px; line-height:1.25; display:inline-flex; align-items:center; }}
.lead-h {{ font-size:15.5px; font-weight:bold; line-height:1.12; padding:3px 7px 0 7px;
           font-family:Arial, Helvetica, sans-serif; }}
.lead-b {{ font-size:9.3px; line-height:1.24; padding:3px 7px 0 7px; color:#2A251D; flex:1; }}
.why {{ font-size:8.8px; padding:3px 7px 0 7px; color:{RED}; }}
.src {{ font-size:8.2px; padding:2px 7px 5px 7px; color:#6B6252; }}
.kpiside {{ width:158px; flex:none; background:{NAVY}; color:#fff; padding:6px 8px;
            display:flex; flex-direction:column; }}
.kpiside h3 {{ font-size:9.5px; letter-spacing:0.8px; color:#F5C518; border-bottom:1px solid #3E5F8F;
               padding-bottom:3px; }}
.kpi {{ margin-top:6px; }}
.kpi .n {{ font-family:"Times New Roman", Times, serif; font-size:19px; font-weight:bold;
           line-height:1.04; color:#FFFFFF; }}
.kpi .t {{ font-size:8.2px; color:#C7D3E2; line-height:1.22; margin-top:1px; }}
.cards {{ display:grid; grid-template-columns:repeat(4, 1fr); gap:6px; margin-top:5px; }}
.card {{ background:{CARD}; border:1px solid {HAIR}; display:flex; flex-direction:column; min-width:0; }}
.card-illo {{ position:relative; }}
.illo-card {{ width:100%; height:48px; }}
.card-badge {{ position:absolute; top:4px; right:4px; }}
.card .kickrow {{ padding-top:3px; }}
.card-h {{ font-size:11.6px; font-weight:bold; line-height:1.12; padding:2px 6px 0 6px; }}
.card-b {{ font-size:8.5px; line-height:1.2; padding:3px 6px 0 6px; color:#2A251D; flex:1; }}
.card .src {{ padding:2px 6px 4px 6px; font-size:7.8px; }}
.bottomrow {{ display:flex; gap:8px; margin-top:5px; flex:1; min-height:0; }}
.mapbox {{ width:280px; flex:none; display:flex; flex-direction:column; }}
.mapbox .map-title {{ font-size:9.5px; font-weight:bold; letter-spacing:0.7px; color:{INK};
                      border-bottom:1.6px solid {INK}; padding-bottom:2px; }}
.mapbox .map-title span {{ color:#6B6252; font-weight:normal; letter-spacing:0; }}
.mapwrap {{ flex:1; min-height:0; display:flex; align-items:center; }}
.maplegend {{ font-size:8.4px; line-height:1.35; color:#57534E; }}
.briefs {{ flex:1 1 0; min-width:0; display:flex; gap:10px; align-content:flex-start; }}
.briefcol {{ flex:1 1 0; min-width:0; }}
.brief {{ font-size:8.2px; line-height:1.2; margin-bottom:1.8px; break-inside:avoid; }}
.brief .numdot {{ display:inline-block; vertical-align:1px; margin-right:3px; }}
.brief-place {{ font-weight:bold; }}
.brief-src {{ color:#6B6252; font-size:8.2px; white-space:nowrap; }}
.datecheck {{ margin-top:4px; border:1.6px solid {RED}; background:#FFF9F2; padding:3px 8px; }}
.datecheck .row {{ display:flex; gap:8px; align-items:flex-start; }}
.datecheck .tag {{ flex:none; background:{RED}; color:#fff; font-size:8.6px; font-weight:bold;
                   padding:1.5px 5px 1px 5px; border-radius:2px; line-height:1.3; }}
.datecheck .col {{ font-size:8.2px; line-height:1.35; color:#3A2F24; }}
.datecheck .col b {{ color:{RED}; }}
.footer {{ display:flex; justify-content:space-between; align-items:center; margin-top:3px;
           border-top:2px solid {INK}; padding-top:3px; }}
.howsure {{ font-size:8px; color:#3A2F24; }}
.howsure b {{ color:{INK}; }}
.note {{ font-size:7.8px; color:#6B6252; }}
</style></head>
<body><div class="page">
  <div class="eyebrow">
    <span class="eyebrow-l">THE DAY&rsquo;S NEWS, WORLDWIDE</span>
    <span class="eyebrow-r">{len(LEADS)+len(CARDS)+len(BRIEFS)} STORIES &middot; {len(REGIONS)} REGIONS &middot; {field_count()} FIELDS &middot; EVERY ONE FROM FRIDAY 27 NOVEMBER 2026</span>
  </div>
  <div class="masthead">Friday 27 November 2026</div>
  <div class="subdeck">{esc(SUBDECK)}</div>
  <div class="pills">{region_pills()}</div>
  <div class="utc"><b>FRIDAY IN UTC</b>&nbsp; {"".join(f'<span class="u">{esc(t)}</span><i>&middot;</i>' for t in UTC_ITEMS[:-1])}<span class="u">{esc(UTC_ITEMS[-1])}</span></div>
  <div class="mainrow">
    <div class="leads">{''.join(lead_html(s) for s in LEADS)}</div>
    <div class="kpiside"><h3>THE DAY IN NUMBERS</h3>
      {''.join(f'<div class="kpi"><div class="n">{esc(n)}</div><div class="t">{esc(t)}</div></div>' for n, t in KPI)}
    </div>
  </div>
  <div class="cards">{''.join(card_html(s) for s in CARDS)}</div>
  <div class="bottomrow">
    <div class="mapbox">
      <div class="map-title">WHERE IT HAPPENED &nbsp;<span>pins = pictured stories 1&ndash;12; colours = regions</span></div>
      <div class="mapwrap">{map_svg_str}</div>
      <div class="maplegend">Numbers match stories 1&ndash;12. Tally: {' &#183; '.join(f'<span style="color:{REGION_COLOR[k]};font-weight:bold">{k} {v}</span>' for k, v in region_tally().items())}</div>
    </div>
    <div class="briefs">
      <div class="briefcol">{''.join(brief_html(s) for s in BRIEFS[:10])}</div>
      <div class="briefcol">{''.join(brief_html(s) for s in BRIEFS[10:])}</div>
    </div>
  </div>
  <div class="datecheck"><div class="row">
    <span class="tag">DATE CHECK</span>
    <span class="col"><b>Left out, an earlier day:</b> {esc(" \u00b7 ".join(DATE_CHECK_LEFT))}.</span>
    <span class="col"><b>Left out, not yet:</b> {esc(" \u00b7 ".join(DATE_CHECK_NOTYET))}.</span>
  </div></div>
  <div class="footer">
    <span class="howsure"><b>HOW SURE:</b> <b style="color:#12315E">OFFICIAL</b> an authority&rsquo;s own word or count &middot; <b>CONFIRMED</b> 2+ wire outlets &middot; <b>REPORTED (R)</b> 1 outlet or one side &middot; <b style="color:{RED}">CLAIM</b> one side&rsquo;s account, unverified</span>
    <span class="note">{esc(FOOTER_NOTE)}</span>
  </div>
</div></body></html>'''

def render():
    html_path = OUT / "entry.html"
    html_path.write_text(HTML, encoding="utf-8")

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1024, "height": 1024},
                                device_scale_factor=2)
        page.goto(html_path.as_uri())
        page.wait_for_timeout(300)
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(200)
        overflow = page.evaluate("""() => {
            const b = document.body;
            return {sh: b.scrollHeight, sw: b.scrollWidth};
        }""")
        page.screenshot(path=str(OUT / "entry_2x.png"))
        browser.close()
    print("overflow check:", overflow)

    im = Image.open(OUT / "entry_2x.png").convert("RGB")
    assert im.size == (2048, 2048), f"unexpected render size {im.size}"
    small = im.resize((1024, 1024), Image.Resampling.LANCZOS)
    entry = OUT / "entry.png"
    # flat newspaper art quantizes losslessly-looking; keeps the file lean
    q = small.quantize(colors=256, method=Image.Quantize.FASTOCTREE,
                       dither=Image.Dither.FLOYDSTEINBERG)
    q.save(entry, optimize=True)
    print(f"entry.png: {entry.stat().st_size} bytes (palette-256)")

    # audit crops
    small.save(OUT / "thumb300.png", resize=(300, 300)) if False else \
        small.resize((300, 300), Image.Resampling.LANCZOS).save(OUT / "thumb300.png")
    (OUT / "zoom_top.png").unlink(missing_ok=True)
    im.crop((0, 0, 2048, 640)).resize((1024, 320), Image.Resampling.LANCZOS).save(OUT / "zoom_top.png")
    (OUT / "zoom_kickers.png").unlink(missing_ok=True)
    im.crop((0, 620, 2048, 1180)).save(OUT / "zoom_kickers.png")
    (OUT / "zoom_bottom.png").unlink(missing_ok=True)
    im.crop((0, 1700, 2048, 2048)).resize((1024, 174), Image.Resampling.LANCZOS).save(OUT / "zoom_bottom.png")
    return entry

if __name__ == "__main__":
    render()
