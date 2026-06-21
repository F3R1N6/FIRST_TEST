"""
Genera todos los assets visuales (SVG) del sitio GeoScan Ingeniería.
Escenas: hero con drone+montaña, ortomosaico térmico, topografía RTK,
seguimiento de obra/BIM, gemelo digital con HUD, y miniaturas de servicios.
Se guardan en static/img/*.svg para ser usados directamente en HTML.
"""
import os, math, random

OUT = os.path.join(os.path.dirname(__file__), "static", "img")
os.makedirs(OUT, exist_ok=True)

random.seed(7)

# ---------- Paleta ----------
NIGHT = "#0A0F1E"
PETROL = "#13203B"
PETROL2 = "#1A2540"
CYAN = "#00D4FF"
CYAN_SOFT = "#5CE6FF"
ORANGE = "#FF5C1A"
SNOW = "#E8EDF5"
MUTED = "#8A9BB8"


def save(name, svg):
    with open(os.path.join(OUT, f"{name}.svg"), "w") as f:
        f.write(svg)
    print("✓", name)


def lerp(a, b, t):
    return a + (b - a) * t


# ============================================================
# 1. HERO: Montaña costera al atardecer + drone con malla de escaneo
# ============================================================
def hero_scene():
    W, H = 1400, 620
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f"""
    <defs>
      <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#0a1326"/>
        <stop offset="35%" stop-color="#1b3358"/>
        <stop offset="62%" stop-color="#3d5a7a"/>
        <stop offset="78%" stop-color="#c98a5e"/>
        <stop offset="100%" stop-color="#f3b988"/>
      </linearGradient>
      <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#274258"/>
        <stop offset="100%" stop-color="#0c1726"/>
      </linearGradient>
      <linearGradient id="mountain1" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#23344a"/>
        <stop offset="100%" stop-color="#0d1722"/>
      </linearGradient>
      <linearGradient id="mountain2" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#14202f"/>
        <stop offset="100%" stop-color="#070d15"/>
      </linearGradient>
      <radialGradient id="sunGlow" cx="50%" cy="100%" r="75%">
        <stop offset="0%" stop-color="#ffe0b0" stop-opacity="1"/>
        <stop offset="25%" stop-color="#ffb877" stop-opacity="0.7"/>
        <stop offset="55%" stop-color="#ff9d5c" stop-opacity="0.3"/>
        <stop offset="100%" stop-color="#ff9d5c" stop-opacity="0"/>
      </radialGradient>
      <radialGradient id="sunCore" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="#fff3d8" stop-opacity="0.95"/>
        <stop offset="100%" stop-color="#ffcf8a" stop-opacity="0"/>
      </radialGradient>
      <radialGradient id="beamGrad" cx="50%" cy="0%" r="100%">
        <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.55"/>
        <stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/>
      </radialGradient>
      <linearGradient id="vgrad" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stop-color="{NIGHT}" stop-opacity="0.95"/>
        <stop offset="60%" stop-color="{NIGHT}" stop-opacity="0.55"/>
        <stop offset="100%" stop-color="{NIGHT}" stop-opacity="0"/>
      </linearGradient>
    </defs>
    <rect width="{W}" height="{H}" fill="url(#sky)"/>
    """)

    # Stars (top area only)
    parts.append('<g opacity="0.8">')
    for i in range(70):
        x = (i * 137.5) % W
        y = (i * 71.3) % (H * 0.32)
        r = 0.5 + (i % 3) * 0.4
        op = 0.3 + (i % 5) * 0.12
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" opacity="{op:.2f}"/>')
    parts.append("</g>")

    # Sun glow near horizon (drawn early, behind mountains)
    sun_cx, sun_cy = W*0.40, H*0.50
    parts.append(f'<ellipse cx="{sun_cx}" cy="{sun_cy+60}" rx="620" ry="320" fill="url(#sunGlow)"/>')
    parts.append(f'<circle cx="{sun_cx}" cy="{sun_cy}" r="85" fill="url(#sunCore)"/>')
    parts.append(f'<circle cx="{sun_cx}" cy="{sun_cy}" r="36" fill="#fff6e6" opacity="0.95"/>')

    # Sea
    parts.append(f'<rect x="0" y="{H*0.58}" width="{W}" height="{H*0.42}" fill="url(#sea)"/>')
    # Sea highlight reflection band
    parts.append(f'<ellipse cx="{W*0.42}" cy="{H*0.6}" rx="420" ry="40" fill="#f3b988" opacity="0.18"/>')
    for i in range(8):
        y = H*0.64 + i*14
        op = 0.10 - i*0.01
        parts.append(f'<rect x="{W*0.1}" y="{y}" width="{W*0.65}" height="2" fill="#fff" opacity="{max(op,0.01):.2f}"/>')

    # Back mountain range (silhouette, far)
    def mountain_path(base_y, amp, seed, grad):
        pts = []
        n = 24
        rng = random.Random(seed)
        for i in range(n + 1):
            x = i / n * W
            y = base_y - abs(math.sin(i/n*math.pi*1.8 + seed)) * amp * (0.4+rng.random()*0.8)
            pts.append((x, y))
        d = f"M 0 {H} L 0 {pts[0][1]:.1f} "
        for x, y in pts[1:]:
            d += f"L {x:.1f} {y:.1f} "
        d += f"L {W} {H} Z"
        return f'<path d="{d}" fill="{grad}"/>'

    parts.append(mountain_path(H*0.62, 90, 3, "url(#mountain2)"))
    parts.append(mountain_path(H*0.66, 130, 9, "url(#mountain1)"))

    # Foreground rocky peninsula (left side, sharper)
    fg = f"""
    <path d="M 0 {H} L 0 {H*0.5}
      L {W*0.08} {H*0.46}
      L {W*0.14} {H*0.52}
      L {W*0.20} {H*0.42}
      L {W*0.27} {H*0.50}
      L {W*0.33} {H*0.44}
      L {W*0.40} {H*0.555}
      L {W*0.44} {H*0.50}
      L {W*0.50} {H*0.60}
      L {W*0.50} {H} Z" fill="#0a1118"/>
    """
    parts.append(fg)
    # rim light on peninsula ridge
    parts.append(f"""
    <path d="M {W*0.08} {H*0.46} L {W*0.14} {H*0.52} L {W*0.20} {H*0.42}
      L {W*0.27} {H*0.50} L {W*0.33} {H*0.44} L {W*0.40} {H*0.555}"
      fill="none" stroke="#e8a868" stroke-width="2" opacity="0.55"/>
    """)

    # Topographic scan grid overlaid on water/land (subtle, tech feel)
    parts.append('<g opacity="0.18" stroke="' + CYAN + '" stroke-width="0.6">')
    for i in range(16):
        x = i * (W/15)
        parts.append(f'<line x1="{x:.1f}" y1="{H*0.58}" x2="{x:.1f}" y2="{H}"/>')
    for i in range(10):
        y = H*0.58 + i*(H*0.42/9)
        parts.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}"/>')
    parts.append("</g>")

    # ---------- DRONE with scanning mesh (right side) ----------
    dx, dy = W*0.74, H*0.30
    # scanning wireframe mesh beneath drone (mountain wireframe overlay)
    parts.append('<g opacity="0.85">')
    mesh_pts = []
    cols, rows = 14, 8
    for r in range(rows+1):
        row_pts = []
        for c in range(cols+1):
            mx = dx - 320 + c*(640/cols)
            base_my = dy + 60 + r*(220/rows)
            wob = math.sin(c*0.6+r*0.4)*10
            row_pts.append((mx, base_my+wob))
        mesh_pts.append(row_pts)
    for r in range(rows+1):
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x,y in mesh_pts[r])
        op = 0.30 - (r/rows)*0.22
        parts.append(f'<path d="{d}" fill="none" stroke="{CYAN}" stroke-width="0.7" opacity="{max(op,0.05):.2f}"/>')
    for c in range(cols+1):
        d = "M " + " L ".join(f"{mesh_pts[r][c][0]:.1f} {mesh_pts[r][c][1]:.1f}" for r in range(rows+1))
        parts.append(f'<path d="{d}" fill="none" stroke="{CYAN}" stroke-width="0.5" opacity="0.14"/>')
    # mesh nodes glow
    for r in range(0, rows+1, 2):
        for c in range(0, cols+1, 2):
            x,y = mesh_pts[r][c]
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{CYAN_SOFT}" opacity="0.5"/>')
    parts.append("</g>")

    # beam from drone to mesh
    parts.append(f'<polygon points="{dx-10},{dy+20} {dx+10},{dy+20} {dx+220},{dy+260} {dx-220},{dy+260}" fill="url(#beamGrad)" opacity="0.5"/>')

    # Drone body (detailed)
    parts.append(f'<g transform="translate({dx},{dy})">')
    arm_len = 95
    for ang in (40, 140, 220, 320):
        rad = math.radians(ang)
        ax, ay = math.cos(rad)*arm_len, math.sin(rad)*arm_len*0.55
        parts.append(f'<line x1="0" y1="0" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#2b3a4f" stroke-width="4" stroke-linecap="round"/>')
        parts.append(f'<line x1="0" y1="0" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{MUTED}" stroke-width="1.4" opacity="0.5"/>')
        # motor
        parts.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="6" fill="#1c2533" stroke="{CYAN}" stroke-width="1"/>')
        # propeller blur disc
        parts.append(f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="34" ry="7" fill="{SNOW}" opacity="0.10"/>')
        parts.append(f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="7" ry="34" fill="{SNOW}" opacity="0.08"/>')
    # central body
    parts.append(f'<ellipse cx="0" cy="2" rx="34" ry="16" fill="#1c2738"/>')
    parts.append(f'<ellipse cx="0" cy="0" rx="30" ry="13" fill="#2a3a52"/>')
    parts.append(f'<rect x="-7" y="-6" width="14" height="10" rx="2" fill="{CYAN}" opacity="0.85"/>')
    # camera gimbal
    parts.append(f'<circle cx="0" cy="16" r="7" fill="#0d1420" stroke="{CYAN}" stroke-width="1.2"/>')
    parts.append(f'<circle cx="0" cy="16" r="3" fill="{CYAN}" opacity="0.8"/>')
    # status light blink (static glow)
    parts.append(f'<circle cx="-22" cy="-2" r="2" fill="{ORANGE}"/>')
    parts.append("</g>")

    # vignette to make text readable on left
    parts.append(f'<rect x="0" y="0" width="{W*0.5}" height="{H}" fill="url(#vgrad)" opacity="0.65"/>')
    # bottom fade for stat bar legibility
    parts.append(f'''<linearGradient id="bottomFade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{NIGHT}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{NIGHT}" stop-opacity="0.85"/>
    </linearGradient>''')
    parts.append(f'<rect x="0" y="{H*0.78}" width="{W}" height="{H*0.22}" fill="url(#bottomFade)"/>')

    parts.append("</svg>")
    save("hero_drone_mountain", "".join(parts))


# ============================================================
# 2. ORTOMOSAICO TÉRMICO (mapa de calor agrícola/industrial)
# ============================================================
def ortho_thermal():
    W, H = 700, 460
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<rect width="{W}" height="{H}" fill="#0a1018"/>')
    rng = random.Random(11)
    # thermal blobs grid (NDVI-like patchwork)
    cols, rows = 26, 18
    cw, ch = W/cols, H/rows
    colors_cold_to_hot = ["#1b3a8f", "#1f6fae", "#1f9e8a", "#2db35a", "#8fc73e",
                          "#d9c63a", "#e9912b", "#e1531f", "#b5271a"]
    base_field = [[0.0]*cols for _ in range(rows)]
    # generate smooth-ish noise via layered sine
    for r in range(rows):
        for c in range(cols):
            v = (math.sin(c*0.35+r*0.18)+1)/2*0.5 + (math.sin(r*0.5+c*0.12+2)+1)/2*0.5
            v += rng.uniform(-0.08,0.08)
            base_field[r][c] = max(0,min(1,v))
    for r in range(rows):
        for c in range(cols):
            v = base_field[r][c]
            idx = min(len(colors_cold_to_hot)-1, int(v*len(colors_cold_to_hot)))
            color = colors_cold_to_hot[idx]
            x, y = c*cw, r*ch
            p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw+0.5:.1f}" height="{ch+0.5:.1f}" fill="{color}" opacity="0.92"/>')
    # grid overlay
    p.append(f'<g stroke="{NIGHT}" stroke-width="0.4" opacity="0.25">')
    for c in range(cols+1):
        p.append(f'<line x1="{c*cw:.1f}" y1="0" x2="{c*cw:.1f}" y2="{H}"/>')
    for r in range(rows+1):
        p.append(f'<line x1="0" y1="{r*ch:.1f}" x2="{W}" y2="{r*ch:.1f}"/>')
    p.append("</g>")
    # parcel boundary lines (cyan, tech overlay)
    boundaries = [
        (0.05,0.08,0.4,0.34), (0.5,0.08,0.45,0.34),
        (0.05,0.46,0.28,0.46), (0.36,0.46,0.30,0.46), (0.69,0.46,0.26,0.46)
    ]
    for bx,by,bw,bh in boundaries:
        p.append(f'<rect x="{bx*W:.1f}" y="{by*H:.1f}" width="{bw*W:.1f}" height="{bh*H:.1f}" fill="none" stroke="{CYAN}" stroke-width="1.4" opacity="0.85"/>')
    # GCP markers
    for gx,gy in [(0.08,0.1),(0.92,0.1),(0.08,0.9),(0.92,0.9),(0.5,0.5)]:
        x,y = gx*W, gy*H
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{ORANGE}" stroke-width="2"/>')
        p.append(f'<line x1="{x-10:.1f}" y1="{y:.1f}" x2="{x+10:.1f}" y2="{y:.1f}" stroke="{ORANGE}" stroke-width="1.4"/>')
        p.append(f'<line x1="{x:.1f}" y1="{y-10:.1f}" x2="{x:.1f}" y2="{y+10:.1f}" stroke="{ORANGE}" stroke-width="1.4"/>')
    p.append("</svg>")
    save("ortho_thermal", "".join(p))


# ============================================================
# 3. TOPOGRAFÍA: ingeniero con estación + nube de puntos verde-cian
# ============================================================
def topo_scene():
    W, H = 700, 460
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f"""<defs>
      <linearGradient id="tsky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#16243d"/><stop offset="100%" stop-color="#0a1220"/>
      </linearGradient>
    </defs>""")
    p.append(f'<rect width="{W}" height="{H}" fill="url(#tsky)"/>')
    # ground
    p.append(f'<rect x="0" y="{H*0.62}" width="{W}" height="{H*0.38}" fill="#1a2418"/>')
    # point cloud terrain mesh (cyan/green wireframe, the "data layer")
    rng = random.Random(5)
    cols, rows = 22, 10
    pts = [[None]*cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            x = W*0.30 + c*(W*0.66/cols)
            base_y = H*0.62 - r*14
            wob = math.sin(c*0.5+r*0.3)*8 + rng.uniform(-3,3)
            pts[r][c] = (x, base_y+wob)
    p.append('<g opacity="0.85">')
    for r in range(rows):
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x,y in pts[r])
        op = 0.55 - r*0.04
        col = CYAN if r%3==0 else "#3fd6a0"
        p.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="0.8" opacity="{max(op,0.08):.2f}"/>')
    for c in range(0,cols,2):
        d = "M " + " L ".join(f"{pts[r][c][0]:.1f} {pts[r][c][1]:.1f}" for r in range(rows))
        p.append(f'<path d="{d}" fill="none" stroke="{CYAN}" stroke-width="0.5" opacity="0.18"/>')
    p.append('</g>')
    # surveyor figure (simplified geometric silhouette)
    fx, fy = W*0.18, H*0.78
    p.append(f'<g transform="translate({fx},{fy})">')
    # legs
    p.append('<rect x="-10" y="40" width="9" height="40" rx="3" fill="#1c2530"/>')
    p.append('<rect x="3" y="40" width="9" height="40" rx="3" fill="#1c2530"/>')
    # torso (safety vest orange)
    p.append('<rect x="-14" y="-5" width="30" height="48" rx="6" fill="#ff7a1a"/>')
    p.append('<rect x="-14" y="-5" width="30" height="48" rx="6" fill="none" stroke="#ffd9a8" stroke-width="1.5" opacity="0.5"/>')
    # reflective stripes
    p.append('<rect x="-14" y="8" width="30" height="4" fill="#fff" opacity="0.85"/>')
    p.append('<rect x="-14" y="22" width="30" height="4" fill="#fff" opacity="0.85"/>')
    # arms
    p.append('<rect x="-22" y="0" width="9" height="32" rx="4" fill="#2c3a4a" transform="rotate(15 -22 0)"/>')
    p.append('<rect x="14" y="0" width="9" height="28" rx="4" fill="#2c3a4a" transform="rotate(-25 23 0)"/>')
    # head + helmet
    p.append('<circle cx="0" cy="-18" r="11" fill="#e0b08c"/>')
    p.append('<path d="M -13 -22 A 13 13 0 0 1 13 -22 L 13 -18 L -13 -18 Z" fill="#fff"/>')
    p.append('</g>')
    # tripod + total station
    tx, ty = W*0.30, H*0.86
    p.append(f'<g transform="translate({tx},{ty})">')
    p.append('<line x1="0" y1="0" x2="-26" y2="50" stroke="#d4b94a" stroke-width="3"/>')
    p.append('<line x1="0" y1="0" x2="26" y2="50" stroke="#d4b94a" stroke-width="3"/>')
    p.append('<line x1="0" y1="0" x2="0" y2="52" stroke="#d4b94a" stroke-width="3"/>')
    p.append('<rect x="-12" y="-34" width="24" height="34" rx="3" fill="#222b36" stroke="#444" stroke-width="1"/>')
    p.append(f'<rect x="-8" y="-28" width="16" height="8" rx="1" fill="{CYAN}" opacity="0.6"/>')
    p.append('<circle cx="0" cy="-40" r="6" fill="#1a2028"/>')
    p.append('</g>')
    # laser sight line from station to mesh
    p.append(f'<line x1="{tx}" y1="{ty-40}" x2="{W*0.78}" y2="{H*0.42}" stroke="{ORANGE}" stroke-width="1" stroke-dasharray="4,3" opacity="0.6"/>')
    # elevation contour rings top-right corner (decorative)
    for i in range(5):
        r = 20+i*16
        p.append(f'<circle cx="{W*0.86}" cy="{H*0.18}" r="{r}" fill="none" stroke="{CYAN}" stroke-width="0.6" opacity="{0.4-i*0.06:.2f}"/>')
    p.append("</svg>")
    save("topo_scene", "".join(p))


# ============================================================
# 4. SEGUIMIENTO DE OBRA / BIM: skyline wireframe + grúa
# ============================================================
def bim_construction():
    W, H = 700, 460
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f"""<defs>
      <linearGradient id="csky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#0e1830"/><stop offset="100%" stop-color="#1c2e4a"/>
      </linearGradient></defs>""")
    p.append(f'<rect width="{W}" height="{H}" fill="url(#csky)"/>')
    p.append(f'<rect x="0" y="{H*0.78}" width="{W}" height="{H*0.22}" fill="#0d1118"/>')
    # ground grid
    p.append(f'<g stroke="{CYAN}" stroke-width="0.4" opacity="0.15">')
    for i in range(14):
        p.append(f'<line x1="{i*(W/13):.1f}" y1="{H*0.78}" x2="{i*(W/13):.1f}" y2="{H}"/>')
    p.append("</g>")

    rng = random.Random(3)
    buildings = [
        (0.04, 0.40, 0.10, 0.38, "#283c5a", 6),
        (0.16, 0.30, 0.11, 0.48, "#324870", 8),
        (0.29, 0.18, 0.12, 0.60, "#3a5488", 10),  # tallest, wireframe BIM
        (0.43, 0.34, 0.10, 0.44, "#2c4060", 7),
        (0.55, 0.46, 0.09, 0.32, "#283c5a", 5),
    ]
    for bx,by,bw,bh,col,floors in buildings:
        x,y,w,h = bx*W, by*H, bw*W, bh*H
        is_bim = (bx == 0.29)
        if is_bim:
            # wireframe building (the "digital model" one)
            p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="rgba(0,212,255,0.06)" stroke="{CYAN}" stroke-width="1.6"/>')
            for f in range(1, floors):
                fy = y + h*f/floors
                p.append(f'<line x1="{x:.1f}" y1="{fy:.1f}" x2="{x+w:.1f}" y2="{fy:.1f}" stroke="{CYAN}" stroke-width="0.6" opacity="0.55"/>')
            for c in range(1,4):
                cx = x + w*c/4
                p.append(f'<line x1="{cx:.1f}" y1="{y:.1f}" x2="{cx:.1f}" y2="{y+h:.1f}" stroke="{CYAN}" stroke-width="0.5" opacity="0.35"/>')
            # node markers (BIM data points)
            for f in range(0, floors, 2):
                fy = y + h*f/floors + 6
                p.append(f'<circle cx="{x+w*0.5:.1f}" cy="{fy:.1f}" r="2.4" fill="{ORANGE}"/>')
        else:
            p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{col}"/>')
            # windows
            wcols = max(2,int(bw*22)); wrows = floors
            for wr in range(wrows):
                for wc in range(wcols):
                    if rng.random() < 0.7:
                        wx = x + 4 + wc*(w-8)/wcols
                        wy = y + 4 + wr*(h-8)/wrows
                        lit = rng.random() < 0.35
                        wcol = "#ffd98a" if lit else "#0c1420"
                        p.append(f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{(w-8)/wcols-2:.1f}" height="{(h-8)/wrows-2:.1f}" fill="{wcol}" opacity="{0.9 if lit else 0.6}"/>')

    # Crane
    cx = W*0.34
    p.append(f'<g transform="translate({cx},0)">')
    p.append(f'<line x1="0" y1="{H*0.10}" x2="0" y2="{H*0.78}" stroke="#cfd6e0" stroke-width="3"/>')
    p.append(f'<line x1="-90" y1="{H*0.12}" x2="60" y2="{H*0.12}" stroke="#cfd6e0" stroke-width="2.5"/>')
    p.append(f'<line x1="0" y1="{H*0.10}" x2="-90" y2="{H*0.12}" stroke="#cfd6e0" stroke-width="1.5"/>')
    p.append(f'<line x1="0" y1="{H*0.10}" x2="60" y2="{H*0.12}" stroke="#cfd6e0" stroke-width="1.5"/>')
    p.append(f'<line x1="-78" y1="{H*0.12}" x2="-78" y2="{H*0.22}" stroke="#cfd6e0" stroke-width="1.2"/>')
    p.append(f'<rect x="-86" y="{H*0.22}" width="16" height="8" fill="{ORANGE}"/>')
    p.append("</g>")

    # progress comparison bar overlay (like in the reference image)
    barY = H*0.92
    p.append(f'<rect x="{W*0.05}" y="{barY}" width="{W*0.9}" height="3" fill="#2a3850"/>')
    p.append(f'<rect x="{W*0.05}" y="{barY}" width="{W*0.42}" height="3" fill="{CYAN}"/>')
    p.append(f'<circle cx="{W*0.47}" cy="{barY+1.5}" r="5" fill="{CYAN}" stroke="#fff" stroke-width="1"/>')
    p.append("</svg>")
    save("bim_construction", "".join(p))


# ============================================================
# 5. GEMELO DIGITAL: planta industrial + panel HUD
# ============================================================
def digital_twin():
    W, H = 700, 460
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f"""<defs>
      <linearGradient id="dsky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#0a1424"/><stop offset="100%" stop-color="#162338"/>
      </linearGradient></defs>""")
    p.append(f'<rect width="{W}" height="{H}" fill="url(#dsky)"/>')
    # ground
    p.append(f'<rect x="0" y="{H*0.7}" width="{W}" height="{H*0.3}" fill="#0c1118"/>')
    p.append(f'<g stroke="{CYAN}" stroke-width="0.4" opacity="0.15">')
    for i in range(18):
        p.append(f'<line x1="{i*(W/17):.1f}" y1="{H*0.7}" x2="{i*(W/17):.1f}" y2="{H}"/>')
    p.append("</g>")
    # Industrial silhouette: tanks + chimneys + pipe racks
    p.append(f'<ellipse cx="{W*0.18}" cy="{H*0.66}" rx="55" ry="14" fill="#222e3e"/>')
    p.append(f'<rect x="{W*0.18-55}" y="{H*0.42}" width="110" height="{H*0.24}" fill="#2a3850"/>')
    p.append(f'<ellipse cx="{W*0.18}" cy="{H*0.42}" rx="55" ry="14" fill="#34466a"/>')
    p.append(f'<rect x="{W*0.40}" y="{H*0.30}" width="18" height="{H*0.40}" fill="#1d2738"/>')
    p.append(f'<rect x="{W*0.45}" y="{H*0.22}" width="14" height="{H*0.48}" fill="#1d2738"/>')
    # smoke glow
    p.append(f'<circle cx="{W*0.41}" cy="{H*0.26}" r="10" fill="#ff5c1a" opacity="0.25"/>')
    p.append(f'<rect x="{W*0.55}" y="{H*0.55}" width="120" height="14" fill="#26344a"/>')
    for i in range(5):
        p.append(f'<line x1="{W*0.55+i*28}" y1="{H*0.55}" x2="{W*0.55+i*28}" y2="{H*0.7}" stroke="#26344a" stroke-width="6"/>')

    # data overlay grid mapped on the plant (digital twin layer)
    p.append('<g opacity="0.5">')
    for i in range(10):
        x = W*0.05 + i*(W*0.7/9)
        p.append(f'<line x1="{x:.1f}" y1="{H*0.2}" x2="{x:.1f}" y2="{H*0.72}" stroke="{CYAN}" stroke-width="0.4" opacity="0.25"/>')
    p.append('</g>')

    # IoT sensor pulses
    sensors = [(0.18,0.42),(0.42,0.30),(0.60,0.55),(0.18,0.58)]
    for sx,sy in sensors:
        x,y = sx*W, sy*H
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="none" stroke="{ORANGE}" stroke-width="1" opacity="0.5"/>')
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{ORANGE}"/>')

    # connecting data lines to HUD panel
    panel_x, panel_y, panel_w, panel_h = W*0.68, H*0.06, W*0.29, H*0.62
    for sx,sy in sensors:
        x,y = sx*W, sy*H
        p.append(f'<path d="M {x:.1f} {y:.1f} Q {x+80:.1f} {y-30:.1f} {panel_x:.1f} {panel_y+panel_h*0.5:.1f}" fill="none" stroke="{CYAN}" stroke-width="0.6" opacity="0.35" stroke-dasharray="3,3"/>')

    # HUD Panel
    p.append(f'<rect x="{panel_x:.1f}" y="{panel_y:.1f}" width="{panel_w:.1f}" height="{panel_h:.1f}" rx="4" fill="#0d1830" opacity="0.92" stroke="{CYAN}" stroke-width="1"/>')
    # corner brackets
    cl = 14
    for cx0,cy0,dx1,dy1 in [(panel_x,panel_y,1,1),(panel_x+panel_w,panel_y,-1,1),(panel_x,panel_y+panel_h,1,-1),(panel_x+panel_w,panel_y+panel_h,-1,-1)]:
        p.append(f'<path d="M {cx0:.1f} {cy0+dy1*0:.1f} L {cx0+dx1*cl:.1f} {cy0:.1f} M {cx0:.1f} {cy0:.1f} L {cx0:.1f} {cy0+dy1*cl:.1f}" stroke="{CYAN}" stroke-width="2"/>')
    p.append(f'<text x="{panel_x+12:.1f}" y="{panel_y+22:.1f}" font-family="monospace" font-size="11" fill="{CYAN}" font-weight="bold">DIGITAL TWIN · LIVE</text>')
    p.append(f'<line x1="{panel_x+12:.1f}" y1="{panel_y+30:.1f}" x2="{panel_x+panel_w-12:.1f}" y2="{panel_y+30:.1f}" stroke="{CYAN}" stroke-width="0.5" opacity="0.4"/>')
    labels = [("Temp. promedio","24.3°C", "#8fe3ff"),("Vibración","0.021g","#8fe3ff"),
              ("Carga operativa","87%","#ffd27a"),("Estado general","NOMINAL","#5cf07a")]
    for i,(l,v,c) in enumerate(labels):
        ly = panel_y+50+i*26
        p.append(f'<text x="{panel_x+12:.1f}" y="{ly:.1f}" font-family="monospace" font-size="9.5" fill="#9fb3d0">{l}</text>')
        p.append(f'<text x="{panel_x+panel_w-12:.1f}" y="{ly:.1f}" font-family="monospace" font-size="9.5" fill="{c}" text-anchor="end" font-weight="bold">{v}</text>')
    # mini sparkline chart
    chart_y = panel_y+panel_h-70
    p.append(f'<text x="{panel_x+12:.1f}" y="{chart_y-6:.1f}" font-family="monospace" font-size="8.5" fill="#9fb3d0">SENSOR TREND · 24H</text>')
    pts2 = []
    rng2 = random.Random(8)
    for i in range(24):
        x = panel_x+12 + i*((panel_w-24)/23)
        y = chart_y + 30 + math.sin(i*0.5)*14 + rng2.uniform(-4,4)
        pts2.append((x,y))
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x,y in pts2)
    p.append(f'<path d="{d}" fill="none" stroke="{CYAN}" stroke-width="1.4"/>')
    area_d = d + f" L {pts2[-1][0]:.1f} {chart_y+50:.1f} L {pts2[0][0]:.1f} {chart_y+50:.1f} Z"
    p.append(f'<path d="{area_d}" fill="{CYAN}" opacity="0.12"/>')

    p.append("</svg>")
    save("digital_twin", "".join(p))


# ============================================================
# 6. INSPECCIÓN DE PUENTE/TORRE con drone + termografía
# ============================================================
def bridge_inspection():
    W, H = 700, 460
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f"""<defs><linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0c1626"/><stop offset="100%" stop-color="#1a2c40"/>
    </linearGradient></defs>""")
    p.append(f'<rect width="{W}" height="{H}" fill="url(#bsky)"/>')
    # river
    p.append(f'<rect x="0" y="{H*0.66}" width="{W}" height="{H*0.34}" fill="#0c1f2c"/>')
    rng = random.Random(2)
    for i in range(6):
        y = H*0.7+i*16
        p.append(f'<path d="M 0 {y} ' + " ".join(f"Q {W*0.25} {y+8+rng.uniform(-3,3)} {W*0.5} {y} T {W} {y}") + f'" fill="none" stroke="#1e90c8" stroke-width="0.7" opacity="0.25"/>')

    # bridge towers
    for tx in (W*0.28, W*0.72):
        p.append(f'<rect x="{tx-9}" y="{H*0.18}" width="18" height="{H*0.5}" fill="#3a4a5c"/>')
        p.append(f'<rect x="{tx-9}" y="{H*0.18}" width="18" height="{H*0.5}" fill="none" stroke="{CYAN}" stroke-width="0.6" opacity="0.3"/>')
    # deck
    p.append(f'<rect x="0" y="{H*0.62}" width="{W}" height="16" fill="#46586c"/>')
    p.append(f'<rect x="0" y="{H*0.62}" width="{W}" height="4" fill="#5a6e84"/>')
    # cables
    for tx in (W*0.28, W*0.72):
        for i in range(9):
            ax = tx-130+i*32.5
            p.append(f'<line x1="{tx}" y1="{H*0.22}" x2="{ax}" y2="{H*0.62}" stroke="#b8c4d0" stroke-width="0.8" opacity="0.7"/>')

    # thermal hotspot on deck/tower joint (anomaly detected)
    p.append(f'<defs><radialGradient id="hot" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#ff3300" stop-opacity="0.7"/><stop offset="50%" stop-color="#ff8800" stop-opacity="0.35"/><stop offset="100%" stop-color="#ff8800" stop-opacity="0"/></radialGradient></defs>')
    p.append(f'<ellipse cx="{W*0.28}" cy="{H*0.60}" rx="34" ry="22" fill="url(#hot)"/>')
    p.append(f'<rect x="{W*0.28-30}" y="{H*0.60-22}" width="60" height="44" fill="none" stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="3,2"/>')
    p.append(f'<text x="{W*0.28}" y="{H*0.60-28}" font-family="monospace" font-size="9" fill="{ORANGE}" text-anchor="middle">ANOMALÍA · 68°C</text>')

    # drone inspecting
    dx,dy = W*0.55, H*0.30
    p.append(f'<g transform="translate({dx},{dy}) scale(0.8)">')
    for ang in (35,145,215,325):
        rad = math.radians(ang)
        ax,ay = math.cos(rad)*70, math.sin(rad)*40
        p.append(f'<line x1="0" y1="0" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{MUTED}" stroke-width="2.4"/>')
        p.append(f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="24" ry="5" fill="{SNOW}" opacity="0.12"/>')
    p.append(f'<ellipse cx="0" cy="0" rx="24" ry="11" fill="#2a3a52"/>')
    p.append(f'<circle cx="0" cy="12" r="5" fill="#0d1420" stroke="{ORANGE}" stroke-width="1.2"/>')
    p.append("</g>")
    # sightline to hotspot
    p.append(f'<line x1="{dx}" y1="{dy+10}" x2="{W*0.28}" y2="{H*0.60-22}" stroke="{ORANGE}" stroke-width="0.8" stroke-dasharray="3,3" opacity="0.7"/>')
    p.append("</svg>")
    save("bridge_inspection", "".join(p))


# ============================================================
# 7. CURSOS / FORMACIÓN: aula + dron de práctica
# ============================================================
def training_scene():
    W, H = 700, 460
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f"""<defs><linearGradient id="trsky" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#101c34"/><stop offset="100%" stop-color="#1c2c48"/>
    </linearGradient></defs>""")
    p.append(f'<rect width="{W}" height="{H}" fill="url(#trsky)"/>')
    # screen / projection board
    p.append(f'<rect x="{W*0.08}" y="{H*0.12}" width="{W*0.5}" height="{H*0.42}" fill="#0a1424" stroke="{CYAN}" stroke-width="1.5"/>')
    # mini BIM model on screen
    bx,by = W*0.20, H*0.42
    for f in range(5):
        fy = by - f*22
        p.append(f'<rect x="{bx:.1f}" y="{fy-20:.1f}" width="90" height="20" fill="none" stroke="{CYAN}" stroke-width="1" opacity="{0.8-f*0.1:.2f}"/>')
    p.append(f'<text x="{W*0.10}" y="{H*0.18}" font-family="monospace" font-size="10" fill="{CYAN}">CURSO · MODELADO BIM</text>')
    # drone diagram on screen
    p.append(f'<g transform="translate({W*0.42},{H*0.28})" stroke="{CYAN_SOFT}" stroke-width="1" fill="none" opacity="0.8">')
    for ang in (45,135,225,315):
        rad = math.radians(ang)
        ax,ay = math.cos(rad)*30, math.sin(rad)*18
        p.append(f'<line x1="0" y1="0" x2="{ax:.1f}" y2="{ay:.1f}"/>')
        p.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="8"/>')
    p.append('<circle cx="0" cy="0" r="10" fill="#0a1424"/>')
    p.append('</g>')

    # desks with laptops (simplified)
    rng = random.Random(4)
    for i in range(3):
        dx = W*0.12 + i*W*0.18
        dy = H*0.68
        p.append(f'<rect x="{dx:.1f}" y="{dy:.1f}" width="80" height="8" fill="#2a3850"/>')
        p.append(f'<rect x="{dx+15:.1f}" y="{dy-22:.1f}" width="50" height="24" rx="2" fill="#0d1622" stroke="{CYAN}" stroke-width="0.8"/>')
        p.append(f'<rect x="{dx+18:.1f}" y="{dy-19:.1f}" width="44" height="16" fill="{CYAN}" opacity="0.18"/>')

    # certificate badge floating right
    p.append(f'<g transform="translate({W*0.78},{H*0.55})">')
    p.append('<circle cx="0" cy="0" r="46" fill="#142238" stroke="' + ORANGE + '" stroke-width="2"/>')
    p.append('<circle cx="0" cy="0" r="36" fill="none" stroke="' + ORANGE + '" stroke-width="1" opacity="0.5"/>')
    p.append(f'<text x="0" y="-4" font-family="monospace" font-size="11" fill="{ORANGE}" text-anchor="middle" font-weight="bold">CERT</text>')
    p.append(f'<text x="0" y="10" font-family="monospace" font-size="8" fill="{SNOW}" text-anchor="middle">UAV / BIM</text>')
    p.append('</g>')
    p.append("</svg>")
    save("training_scene", "".join(p))


# ============================================================
# 8. PATTERN: textura topográfica de fondo (para secciones)
# ============================================================
def topo_pattern_bg():
    W, H = 1400, 700
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>')
    cx, cy = W*0.5, H*0.5
    for ring in range(26, 0, -1):
        r = ring/26*min(W,H)*0.55
        pts = []
        for i in range(0, 361, 4):
            a = math.radians(i)
            n1 = math.sin(a*3+ring*0.5)*r*0.18
            n2 = math.sin(a*5-ring*0.3)*r*0.09
            rad = r+n1+n2
            pts.append((cx+math.cos(a)*rad, cy+math.sin(a)*rad*0.5))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x,y in pts) + " Z"
        op = 0.05 + (26-ring)*0.012
        p.append(f'<path d="{d}" fill="none" stroke="{CYAN}" stroke-width="0.8" opacity="{min(op,0.35):.3f}"/>')
    p.append("</svg>")
    save("topo_pattern_bg", "".join(p))


if __name__ == "__main__":
    hero_scene()
    ortho_thermal()
    topo_scene()
    bim_construction()
    digital_twin()
    bridge_inspection()
    training_scene()
    topo_pattern_bg()
    print("\nTodos los assets generados en static/img/")
