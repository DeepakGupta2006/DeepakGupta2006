#!/usr/bin/env python3
"""Generates the animated SVG assets + README.md. Edit CONFIG, run: python build.py"""
import random, textwrap, pathlib
from xml.sax.saxutils import escape as esc

CONFIG = {
    "name": "Deepak R Gupta",
    "username": "DeepakGupta2006",
    "role": "AI/ML  ·  FULL STACK  ·  DSA",
    "pill": "BUILD · SHIP · REPEAT",
    "site_label": "deepakgupta.vercel.app",
    "site_url": "https://deepak-portfolio-deepak-gupta-s-project.vercel.app/",
    "bio": "I turn messy data and half-formed ideas into products that work, from React front-ends to ML pipelines.",
    "motto": "Build simple. Make it work. Then scale.",
    "photo": "photo.jpg",
    "gitfut_url": "https://gitfut.com/DeepakGupta2006?country=in",
    # False = Ice Blade card drawn by build.py (numbers sync from GitFut). True = use GitFut's own downloaded picture.
    "use_gitfut_image": False,
    "card": {"overall": 64, "pos": "CAM", "name": "R GUPTA", "pac": 69, "sho": 60, "pas": 64, "dri": 76, "def": 35, "phy": 64},
    "chips": ["he/him", "BCA", "Full-Stack", "AI / ML"],
    # Edit these three links. Email must start with mailto:
    "links": {
        "linkedin":  "https://www.linkedin.com/in/deepak-gupta-821945296/",
        "email":     "https://mail.google.com/mail/?view=cm&fs=1&to=dg7842661@gmail.com&su=Hello%20Deepak",
        "instagram": "https://www.instagram.com/deepakkk____21",
    },
    # A different quote is picked each day (the stats workflow rebuilds this every 12 hours).
    "dev_quotes": [
        ("Programs must be written for people to read, and only incidentally for machines to execute.", "HAROLD ABELSON"),
        ("Talk is cheap. Show me the code.", "LINUS TORVALDS"),
        ("Premature optimization is the root of all evil.", "DONALD KNUTH"),
        ("Make it work, make it right, make it fast.", "KENT BECK"),
        ("Simplicity is prerequisite for reliability.", "EDSGER W. DIJKSTRA"),
        ("Any fool can write code that a computer can understand. Good programmers write code that humans can understand.", "MARTIN FOWLER"),
        ("The best way to predict the future is to invent it.", "ALAN KAY"),
    ],
    # "orbit" = animated orbiting icons, "marquee" = the old scrolling rows (uses stack_rows below)
    "stack_style": "orbit",
    "stack_orbits": [
        {"name": "LANGUAGES", "rx": 150, "ry": 82, "dur": 34, "dir": 1,
         "items": [("Python","python"),("JavaScript","javascript"),("TypeScript","typescript"),("C++","cplusplus"),("HTML","html5"),("CSS","css3")]},
        {"name": "FRAMEWORKS & AI", "rx": 275, "ry": 140, "dur": 52, "dir": -1,
         "items": [("React","react"),("Next.js","nextdotjs"),("Node.js","nodedotjs"),("Tailwind","tailwindcss"),("FastAPI","fastapi"),("Flask","flask"),("TensorFlow","tensorflow"),("PyTorch","pytorch"),("Pandas","pandas")]},
        {"name": "DATA & TOOLS", "rx": 395, "ry": 196, "dur": 74, "dir": 1,
         "items": [("MongoDB","mongodb"),("PostgreSQL","postgresql"),("MySQL","mysql"),("Docker","docker"),("Git","git"),("GitHub","github"),("Vercel","vercel"),("Linux","linux"),("Postman","postman"),("VS Code","vscode")]},
    ],
    "stack_rows": [
        [("C++","cplusplus"),("React","react"),("Next.js","nextdotjs"),("Tailwind","tailwindcss"),("HTML","html5"),("CSS","css3"),("JavaScript","javascript"),("TypeScript","typescript"),("Python","python"),("Node.js","nodedotjs")],
        [("FastAPI","fastapi"),("VS Code","vscode"),("MongoDB","mongodb"),("PostgreSQL","postgresql"),("MySQL","mysql"),("Docker","docker"),("Git","git"),("GitHub","github"),("Flutter","flutter"),("Flask","flask")],
        [("Hugging Face","huggingface"),("Firebase","firebase"),("Vercel","vercel"),("Netlify","netlify"),("Linux","linux"),("Postman","postman"),("TensorFlow","tensorflow"),("PyTorch","pytorch"),("Pandas","pandas"),("NumPy","numpy")],
    ],
    # Optional: type your numbers here to show them before the workflow has run. Leave None to use live data.
    # Example: {"contributions": 120, "stars": 3, "prs": 5, "issues": 1, "repos": 9, "followers": 4}
    "stats_manual": None,
    "projects": [
        {"name": "Zero Spoof", "desc": "Anti-spoofing system that detects fake faces, photos and replay attacks before they get access.",
         "tags": ["Python", "OpenCV", "Deep Learning"], "lang": "Python",
         "live": "",  # <- paste the live website link of this project here, example "https://my-app.vercel.app"
         "url": "https://zero-spoof.vercel.app"},
        {"name": "Fake News Detector", "desc": "NLP model that reads a news headline or article and tells you if it is real or fake.",
         "tags": ["Python", "NLP", "scikit-learn", "Flask"], "lang": "Python",
         "live": "",  # <- paste the live website link of this project here, example "https://my-app.vercel.app"
         "url": "https://fake-news-detector-frontend-ochre.vercel.app"},
        {"name": "NextCart", "desc": "Full-stack shopping website with product pages, live cart, checkout and an admin panel.",
         "tags": ["Next.js", "React", "MongoDB", "Tailwind"], "lang": "JavaScript",
         "live": "",  # <- paste the live website link of this project here, example "https://my-app.vercel.app"
         "url": "https://next-cart-abc.vercel.app"},
        {"name": "Food Delivery", "desc": "Food ordering app with menu browsing, cart, order placing and order tracking.",
         "tags": ["React", "Node.js", "Express", "MongoDB"], "lang": "JavaScript",
         "live": "",  # <- paste the live website link of this project here, example "https://my-app.vercel.app"
         "url": "https://food-del-frontend-lpgx.onrender.com"},
    ],
    "sections": ["About Me", "Tech Stack", "Featured Projects", "GitHub Stats", "Contribution Graph", "Let's Connect", "Random Dev Quote"],
}

# ===== COLOR PALETTE: change PALETTE to: aurora, iceblade, viper, inferno, orchid or crimson =====
PALETTE = "iceblade"
PALETTES = {
    "aurora":   dict(c=("#22d3ee", "#818cf8", "#e879f9"), bg="#0a0c14", card=("{CARD[0]}", "{CARD[1]}", "{CARD[2]}"), ct=("{CT[0]}", "{CT[1]}"), pan=("{PAN[0]}", "{PAN[1]}"), proj=("#34d399", "#38bdf8", "#818cf8", "#fb923c")),
    "iceblade": dict(c=("#e0f2fe", "#38bdf8", "#2563eb"), bg="#050a14", card=("#1d4ed8", "#173a9c", "#0a1650"), ct=("#eaf4ff", "#b9d8ff"), pan=("#0b1426", "#070d1b"), proj=("#e0f2fe", "#38bdf8", "#60a5fa", "#2563eb"), blob=("#0ea5e9", "#2563eb", "#7dd3fc")),
    "viper":    dict(c=("#b6ff3b", "#00f0c8", "#2f9bff"), bg="#04090c", card=("#0e8f7e", "#0a5a63", "#06222e"), ct=("#d9fff3", "#9ff5dc"), pan=("#0b1a1a", "#070f12"), proj=("#b6ff3b", "#00f0c8", "#38bdf8", "#a3e635")),
    "inferno":  dict(c=("#ffd60a", "#ff7a00", "#ff1744"), bg="#0c0604", card=("#b3260f", "#6e1409", "#2a0805"), ct=("#ffe9d6", "#ffc9a3"), pan=("#1a0b08", "#0f0705"), proj=("#ffd60a", "#ff7a00", "#ff4d4d", "#ffb703")),
    "orchid":   dict(c=("#ff6ec7", "#c026d3", "#7c3aed"), bg="#0c0510", card=("#a21caf", "#6b1b8c", "#2a0a45"), ct=("#ffe4f6", "#f5b5ea"), pan=("#150a1c", "#0d0612"), proj=("#ff6ec7", "#c026d3", "#a78bfa", "#f472b6")),
    "crimson":  dict(c=("#e27884", "#c5205a", "#a30b44"), bg="#14050b", card=("#b3154f", "#7d0a38", "#3a0618"), ct=("#f7c9d1", "#f0a3ad"), pan=("#1c0a12", "#12060b"), proj=("#e27884", "#c5205a", "#f0a3ad", "#a30b44")),
}
_P = PALETTES[PALETTE]
C1, C2, C3 = _P["c"]; BG = _P["bg"]; CARD = _P["card"]; CT = _P["ct"]; PAN = _P["pan"]; PROJ = _P["proj"]; BL = _P.get("blob", _P["c"])
ROOT = pathlib.Path(__file__).parent
LANG_COLORS = {"Python": "#3b8fe6", "JavaScript": "#f7df1e", "TypeScript": "#3178c6", "Java": "#f89820", "C++": "#f34b7d", "C": "#a8b9cc",
               "HTML": "#e34c26", "CSS": "#9b6bff", "Jupyter Notebook": "#f37626", "PHP": "#8892bf", "Go": "#00add8", "Rust": "#dea584",
               "Kotlin": "#a97bff", "Dart": "#00b4ab", "Shell": "#89e051", "SQL": "#e38c00"}
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"
OUT = pathlib.Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

def save(name, w, h, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>',
        encoding="utf-8")

GRAD = f'''<linearGradient id="aur" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C1}"/><stop offset=".5" stop-color="{C2}"/><stop offset="1" stop-color="{C3}"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C2}" stop-opacity="0"/><stop offset=".5" stop-color="{C1}"/><stop offset="1" stop-color="{C3}" stop-opacity="0"/></linearGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'''

def stars(n, w, h, seed, ymax=None):
    r = random.Random(seed); s = ""
    for _ in range(n):
        x, y, rad = r.uniform(8, w-8), r.uniform(8, (ymax or h)-8), r.choice([.7, 1, 1.3, 1.8])
        d, b = r.uniform(2, 5), r.uniform(0, 4)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad}" fill="#fff" opacity=".6"><animate attributeName="opacity" values=".15;.9;.15" dur="{d:.1f}s" begin="-{b:.1f}s" repeatCount="indefinite"/></circle>'
    return s

# ---------------- banner ----------------
def banner(c, footer=False):
    W, H = 1000, (150 if footer else 320)
    name = c["name"].upper()
    size = max(34, min(70, int(900 / (len(name) * 0.78))))
    grid = ""
    hz = H - 105 if not footer else 0
    if not footer:
        for t in range(8):
            y = hz + 105 * (t/7)**2
            grid += f'<line x1="0" x2="{W}" y1="{y:.1f}" y2="{y:.1f}"/>'
        for x in range(-700, 1701, 110):
            grid += f'<line x1="500" y1="{hz}" x2="{x}" y2="{H}"/>'
    blobs = f'''
<circle r="140" fill="{BL[0]}" opacity=".38" filter="url(#blur)"><animate attributeName="cx" values="180;360;180" dur="14s" repeatCount="indefinite"/><animate attributeName="cy" values="90;200;90" dur="11s" repeatCount="indefinite"/></circle>
<circle r="150" fill="{BL[1]}" opacity=".42" filter="url(#blur)"><animate attributeName="cx" values="520;640;520" dur="16s" repeatCount="indefinite"/><animate attributeName="cy" values="60;{H-40};60" dur="13s" repeatCount="indefinite"/></circle>
<circle r="130" fill="{BL[2]}" opacity=".26" filter="url(#blur)"><animate attributeName="cx" values="860;700;860" dur="15s" repeatCount="indefinite"/><animate attributeName="cy" values="220;80;220" dur="12s" repeatCount="indefinite"/></circle>'''
    corners = f'''<g fill="none" stroke="url(#aur)" stroke-width="2.5" stroke-linecap="round" filter="url(#glow)">
<path d="M26 56V28a2 2 0 0 1 2-2h28"/><path d="M974 56V28a2 2 0 0 0-2-2h-28"/>
<path d="M26 {H-56}v28a2 2 0 0 0 2 2h28"/><path d="M974 {H-56}v28a2 2 0 0 1-2 2h-28"/></g>'''
    if footer:
        body = f'''<defs>{GRAD}<filter id="blur" filterUnits="userSpaceOnUse" x="-400" y="-400" width="1800" height="1000"><feGaussianBlur stdDeviation="45"/></filter>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>
<linearGradient id="nm" gradientUnits="userSpaceOnUse" x1="0" x2="500" y1="0" y2="0" spreadMethod="repeat"><stop offset="0" stop-color="#e0f2fe"/><stop offset=".33" stop-color="{C1}"/><stop offset=".66" stop-color="{C2}"/><stop offset="1" stop-color="#e0f2fe"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="500 0" dur="7s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="sweep" gradientUnits="userSpaceOnUse" x1="-300" x2="-100" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1400 0" dur="6s" repeatCount="indefinite"/></linearGradient></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>{blobs}{stars(30,W,H,7)}<rect width="{W}" height="{H}" fill="url(#sweep)" transform="skewX(-18)"/></g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="21" fill="none" stroke="url(#aur)" stroke-opacity=".55" stroke-width="1.5"/>
{corners}
<text x="500" y="83" text-anchor="middle" font-family="{MONO}" font-size="20" font-weight="700" letter-spacing="10" fill="url(#nm)">THANKS FOR VISITING</text>'''
        save("footer.svg", W, H, body); return
    body = f'''<defs>{GRAD}<filter id="blur" filterUnits="userSpaceOnUse" x="-400" y="-400" width="1800" height="1000"><feGaussianBlur stdDeviation="50"/></filter>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>
<linearGradient id="gm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
<mask id="gmask"><rect y="{hz}" width="{W}" height="105" fill="url(#gm)"/></mask>
<linearGradient id="nm" gradientUnits="userSpaceOnUse" x1="0" x2="500" y1="0" y2="0" spreadMethod="repeat"><stop offset="0" stop-color="#e0f2fe"/><stop offset=".33" stop-color="{C1}"/><stop offset=".66" stop-color="{C2}"/><stop offset="1" stop-color="#e0f2fe"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="500 0" dur="7s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="sweep" gradientUnits="userSpaceOnUse" x1="-300" x2="-100" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".10"/><stop offset="1" stop-color="#fff" stop-opacity="0"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1400 0" dur="6s" repeatCount="indefinite"/></linearGradient></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>{blobs}
<g mask="url(#gmask)" stroke="{C1}" stroke-opacity=".35" stroke-width="1">{grid}</g>
{stars(46,W,H,11,hz)}<rect width="{W}" height="{H}" fill="url(#sweep)" transform="skewX(-18)"/></g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="21" fill="none" stroke="url(#aur)" stroke-opacity=".6" stroke-width="1.5"/>
{corners}
<g transform="translate(500 66)"><rect x="-150" y="-17" width="300" height="34" rx="17" fill="#0f172a" fill-opacity=".7" stroke="url(#aur)" stroke-width="1.3"/>
<circle cx="-128" r="3.5" fill="{C1}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
<text x="10" y="4.5" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="700" letter-spacing="3" fill="#e2e8f0">{esc(c["pill"])}</text></g>
<text x="500" y="{148}" text-anchor="middle" font-family="{SANS}" font-size="{size}" font-weight="800" letter-spacing="7" fill="url(#nm)" filter="url(#glow)">{esc(name)}</text>
<text x="500" y="188" text-anchor="middle" font-family="{SANS}" font-size="15" letter-spacing="5" fill="#cbd5e1">{esc(c["role"])}</text>
<g transform="translate(500 244)"><rect x="-160" y="-19" width="320" height="38" rx="19" fill="#0f172a" fill-opacity=".8" stroke="url(#aur)" stroke-width="1.3"/>
<path d="M-34-19H141a19 19 0 0 1 0 38H-34z" fill="url(#aur)"/>
<text x="-97" y="4.5" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="2" fill="#e2e8f0">PORTFOLIO</text>
<text x="53" y="4.5" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="800" fill="{BG}">{esc(c["site_label"])}</text></g>'''
    save("banner.svg", W, H, body)

# ---------------- headers & divider ----------------
def header(title, idx):
    W, H = 1000, 84
    tw = len(title) * 17.5
    lx1, lx2 = 500 - tw/2 - 24, 500 + tw/2 + 24
    body = f'''<defs>{GRAD}<linearGradient id="lf" x1="0" x2="1"><stop offset="0" stop-color="{C1}" stop-opacity="0"/><stop offset="1" stop-color="{C2}"/></linearGradient>
<linearGradient id="rf" x1="0" x2="1"><stop offset="0" stop-color="{C3}"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{C2}" stop-opacity=".30"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="500" cy="42" rx="{tw/2+130:.0f}" ry="34" fill="url(#halo)"/>
<rect x="{lx1-250:.0f}" y="41" width="250" height="2" fill="url(#lf)" rx="1"/><rect x="{lx2:.0f}" y="41" width="250" height="2" fill="url(#rf)" rx="1"/>
<circle cy="42" r="3.5" fill="#fff" filter="url(#glow)"><animate attributeName="cx" values="{lx1-250:.0f};{lx1:.0f};{lx1-250:.0f}" dur="3.2s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;0" dur="3.2s" repeatCount="indefinite"/></circle>
<circle cy="42" r="3.5" fill="#fff" filter="url(#glow)"><animate attributeName="cx" values="{lx2+250:.0f};{lx2:.0f};{lx2+250:.0f}" dur="3.2s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;0" dur="3.2s" repeatCount="indefinite"/></circle>
<text x="500" y="52" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="800" letter-spacing="1.5" fill="url(#aur)">{esc(title)}</text>
<rect x="470" y="66" width="60" height="3" rx="1.5" fill="url(#aur)"><animate attributeName="width" values="20;60;20" dur="3s" repeatCount="indefinite"/><animate attributeName="x" values="490;470;490" dur="3s" repeatCount="indefinite"/></rect>
<text x="{lx1-262:.0f}" y="46" text-anchor="end" font-family="{MONO}" font-size="11" fill="#64748b" letter-spacing="2">0{idx}</text>'''
    save(f"h{idx}.svg", W, H, body)

def divider():
    W, H = 1000, 28
    body = f'''<defs>{GRAD}</defs><rect x="40" y="13" width="920" height="2" fill="url(#fade)" rx="1"/>
<circle cy="14" r="3" fill="#fff" filter="url(#glow)"><animate attributeName="cx" values="60;940;60" dur="7s" repeatCount="indefinite"/></circle>
<g transform="translate(500 14)"><rect x="-6" y="-6" width="12" height="12" transform="rotate(45)" fill="{BG}" stroke="url(#aur)" stroke-width="1.8" filter="url(#glow)"><animateTransform attributeName="transform" type="rotate" from="45" to="405" dur="9s" repeatCount="indefinite"/></rect></g>'''
    save("divider.svg", W, H, body)

# ---------------- chips / stack / projects ----------------
def chips(c):
    items = c["chips"]; ws = [len(t)*8.4+34 for t in items]; total = sum(ws) + 14*(len(items)-1)
    W, H = 1000, 56; x = 500 - total/2; body = f"<defs>{GRAD}</defs>"
    for i, (t, w) in enumerate(zip(items, ws)):
        body += f'''<g transform="translate({x:.0f} 10)"><rect width="{w:.0f}" height="34" rx="17" fill="#111827" stroke="url(#aur)" stroke-width="1.3"/><circle cx="16" cy="17" r="3" fill="{[C1,C2,C3][i%3]}"><animate attributeName="opacity" values="1;.3;1" dur="2.4s" begin="{i*.4}s" repeatCount="indefinite"/></circle><text x="{w/2+6:.0f}" y="21.5" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="#e2e8f0">{esc(t)}</text></g>'''
        x += w + 14
    save("chips.svg", W, H, body)

def stack(c):
    if c.get("stack_style") == "marquee": return stack_marquee(c)
    import json, math
    icons = json.loads((pathlib.Path(__file__).parent / "icons.json").read_text(encoding="utf-8"))
    icons["vscode"] = {"path": "M17.6 2.2L21.5 4.1V19.9L17.6 21.8L7.4 12.9L4.1 15.4L2.5 14.6V9.4L4.1 8.6L7.4 11.1ZM17.6 7.9L11.4 12L17.6 16.1Z", "hex": "2f9be4"}
    over = {"numpy": "#4dabcf", "pandas": "#c084fc"}
    def col(key):
        if key in over: return over[key]
        h = icons[key]["hex"]; r, g, bl = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        return "#" + h if (.299*r + .587*g + .114*bl) / 255 > .32 else "#e2e8f0"
    W, H = 1000, 500; cx, cy = 500, 248
    ring_cols = [C1, C2, C3]
    rings = ""; items = ""; legend = ""
    for ri, ring in enumerate(c["stack_orbits"]):
        rx, ry, dur, d = ring["rx"], ring["ry"], ring["dur"], ring.get("dir", 1)
        rc = ring_cols[ri % 3]
        path = f"M{cx-rx} {cy}a{rx} {ry} 0 1 1 {2*rx} 0a{rx} {ry} 0 1 1 {-2*rx} 0"
        rings += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{rc}" stroke-opacity=".30" stroke-width="1.4" stroke-dasharray="2 7" stroke-linecap="round"/>'
        legend += (f'<circle cx="34" cy="{34+ri*22}" r="4.5" fill="{rc}"/><text x="46" y="{38+ri*22}" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="2.4" fill="#cbd5e1">{esc(ring["name"])}</text>')
        n = len(ring["items"])
        for i, (name, key) in enumerate(ring["items"]):
            rule = ' fill-rule="evenodd"' if key == "vscode" else ""
            kp = '' if d > 0 else ' keyPoints="1;0" keyTimes="0;1" calcMode="linear"'
            items += (f'<g><animateMotion dur="{dur}s" begin="-{dur*i/n:.1f}s" repeatCount="indefinite" path="{path}"{kp}/>'
                      f'<circle r="25" fill="{rc}" fill-opacity=".10" filter="url(#glow)"/>'
                      f'<circle r="22" fill="url(#orb)" stroke="{rc}" stroke-opacity=".85" stroke-width="1.5"/>'
                      f'<g transform="translate(-11 -11) scale(.9167)"><path d="{icons[key]["path"]}" fill="{col(key)}"{rule}/></g>'
                      f'<text y="39" text-anchor="middle" font-family="{SANS}" font-size="10.5" font-weight="700" fill="#e2e8f0" stroke="{BG}" stroke-width="3.2" paint-order="stroke">{esc(name)}</text></g>')
    hexp = " ".join(f"{cx+50*math.cos(math.radians(a)):.1f},{cy+50*math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))
    core = (f'<circle cx="{cx}" cy="{cy}" r="92" fill="url(#core)"/>'
            f'<g transform="translate({cx} {cy})"><polygon points="{" ".join(f"{62*math.cos(math.radians(a)):.1f},{62*math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))}" fill="none" stroke="url(#aur)" stroke-opacity=".5" stroke-width="1.4" stroke-dasharray="5 8"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="30s" repeatCount="indefinite"/></polygon></g>'
            f'<polygon points="{hexp}" fill="{BG}" stroke="url(#aur)" stroke-width="2.2" filter="url(#glow)"/>'
            f'<text x="{cx}" y="{cy+9}" text-anchor="middle" font-family="{MONO}" font-size="28" font-weight="800" fill="url(#aur)">&lt;/&gt;</text>'
            f'<text x="{cx}" y="{cy+30}" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" letter-spacing="3" fill="#94a3b8">FULL STACK</text>')
    body = f"""<defs>{GRAD}
<radialGradient id="orb" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#1b2740"/><stop offset="1" stop-color="{BG}"/></radialGradient>
<radialGradient id="core" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{C2}" stop-opacity=".38"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></radialGradient>
<linearGradient id="obg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PAN[0]}"/><stop offset="1" stop-color="{PAN[1]}"/></linearGradient></defs>
<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="22" fill="url(#obg)" stroke="url(#aur)" stroke-opacity=".75" stroke-width="1.6"/>
{stars(34, W, H, 21)}{rings}{core}{legend}{items}
{laser('st', W, H, f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="22"/>', '6.4s', '.35')}"""
    save("stack.svg", W, H, body)

def stack_marquee(c):
    import json
    icons = json.loads((pathlib.Path(__file__).parent / "icons.json").read_text(encoding="utf-8"))
    icons["vscode"] = {"path": "M17.6 2.2L21.5 4.1V19.9L17.6 21.8L7.4 12.9L4.1 15.4L2.5 14.6V9.4L4.1 8.6L7.4 11.1ZM17.6 7.9L11.4 12L17.6 16.1Z", "hex": "2f9be4"}
    over = {"numpy": "#4dabcf", "pandas": "#c084fc"}
    def col(key):
        if key in over: return over[key]
        h = icons[key]["hex"]; r, g, bl = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        return "#" + h if (.299*r + .587*g + .114*bl) / 255 > .32 else "#e2e8f0"
    W, PADY, ROW_H, GAP = 1000, 30, 40, 26
    rows = c["stack_rows"]; H = PADY*2 + len(rows)*ROW_H + (len(rows)-1)*GAP
    out = ""
    for r, row in enumerate(rows):
        y = PADY + r*(ROW_H + GAP)
        def make(off):
            sx = ""; x = off
            for name, key in row:
                w = 52 + len(name)*8.3
                rule = ' fill-rule="evenodd"' if key == "vscode" else ""
                sx += (f'<g transform="translate({x:.1f} {y})"><rect width="{w:.1f}" height="{ROW_H}" rx="12" fill="url(#chipbg)" stroke="#2c3a58"/>'
                       f'<g transform="translate(16 9) scale(.9167)"><path d="{icons[key]["path"]}" fill="{col(key)}"{rule}/></g>'
                       f'<text x="46" y="25.5" font-family="{SANS}" font-size="14.5" font-weight="600" fill="#e2e8f0">{esc(name)}</text></g>')
                x += w + 14
            return sx, x - off
        one, tw = make(0); two, _ = make(tw)
        frm, to = ("0 0", f"-{tw:.1f} 0") if r % 2 == 0 else (f"-{tw:.1f} 0", "0 0")
        out += f'<g><animateTransform attributeName="transform" type="translate" from="{frm}" to="{to}" dur="{tw/46:.1f}s" repeatCount="indefinite"/>{one}{two}</g>'
    body = f"""<defs>{GRAD}<linearGradient id="chipbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121a2c"/><stop offset="1" stop-color="#0a101d"/></linearGradient>
<linearGradient id="ef" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset=".07" stop-color="#fff"/><stop offset=".93" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="em"><rect width="{W}" height="{H}" fill="url(#ef)"/></mask>
<clipPath id="pc"><rect x="6" y="8" width="{W-12}" height="{H-16}" rx="16"/></clipPath>
<radialGradient id="tg" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="{C2}" stop-opacity=".16"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></radialGradient></defs>
<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="22" fill="#0a111c" stroke="url(#aur)" stroke-width="1.6"/>
<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="22" fill="url(#tg)"/>
<g clip-path="url(#pc)"><g mask="url(#em)">{out}</g></g>"""
    save("stack.svg", W, H, body)

def cards(c):
    for i, p in enumerate(c["projects"], 1):
        p = dict(p); p.setdefault("color", PROJ[(i-1) % len(PROJ)])
        W, H = 480, 216
        lines = textwrap.wrap(p["desc"], 52)[:2]
        desc = "".join(f'<text x="26" y="{88+i2*21}" font-family="{SANS}" font-size="13.5" fill="#94a3b8">{esc(l)}</text>' for i2, l in enumerate(lines))
        tx = 26; tg = ""
        for t in p["tags"]:
            w = len(t)*7.2 + 24
            if tx + w > W - 26: break
            tg += f'<g transform="translate({tx:.0f} 130)"><rect width="{w:.0f}" height="24" rx="12" fill="{p['color']}" fill-opacity=".12" stroke="{p['color']}" stroke-opacity=".55"/><text x="{w/2:.0f}" y="16" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#e2e8f0">{esc(t)}</text></g>'
            tx += w + 8
        body = f'''<defs>{GRAD}<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="-480" x2="0" y1="0" y2="0" spreadMethod="repeat"><stop offset="0" stop-color="{C1}"/><stop offset=".5" stop-color="{C2}"/><stop offset="1" stop-color="{C3}"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="480 0" dur="5s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="bg{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PAN[0]}"/><stop offset="1" stop-color="{PAN[1]}"/></linearGradient></defs>
<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="16" fill="url(#bg{i})" stroke="url(#g{i})" stroke-width="1.6"/>
<circle cx="{W-34}" cy="34" r="54" fill="{p['color']}" opacity=".09"/>
<clipPath id="lc{i}"><rect x="2" y="2" width="{W-4}" height="{H-4}" rx="16"/></clipPath>
<linearGradient id="ls{i}" gradientUnits="userSpaceOnUse" x1="-100" x2="-10" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".42" stop-color="{C1}" stop-opacity=".30"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset=".58" stop-color="{C3}" stop-opacity=".30"/><stop offset="1" stop-color="#fff" stop-opacity="0"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="680 0" dur="4.2s" repeatCount="indefinite"/></linearGradient>
<g clip-path="url(#lc{i})"><rect width="{W}" height="{H}" fill="url(#ls{i})" opacity=".6" transform="skewX(-20)"/></g>
<text x="{W-26}" y="40" text-anchor="end" font-family="{MONO}" font-size="26" font-weight="800" fill="{p['color']}" opacity=".55">0{i}</text>
<text x="26" y="30" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="3" fill="#64748b">FEATURED PROJECT</text>
<text x="26" y="58" font-family="{SANS}" font-size="21" font-weight="800" fill="url(#aur)">{esc(p["name"])}</text>
{desc}{tg}
<rect x="26" y="170" width="{W-52}" height="1" fill="#1e293b"/>
<circle cx="32" cy="193" r="5.5" fill="{LANG_COLORS.get(p['lang'], p['color'])}" stroke="#fff" stroke-opacity=".35" stroke-width="1"/><text x="44" y="197" font-family="{SANS}" font-size="12.5" fill="#cbd5e1">{esc(p["lang"])}</text>
<g transform="translate({W-26-150} 180)"><rect width="150" height="26" rx="13" fill="url(#aur)"/><text x="75" y="17.5" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="800" letter-spacing="1.5" fill="{BG}">LIVE PROJECT ↗</text></g>'''
        save(f"project{i}.svg", W, H, body)

def laser(uid, W, H, clip_inner, dur="4.6s", op=".55"):
    """Animated laser sweep clipped to the shapes in clip_inner."""
    return (f'<clipPath id="lz{uid}">{clip_inner}</clipPath>'
            f'<linearGradient id="ls{uid}" gradientUnits="userSpaceOnUse" x1="-130" x2="-20" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset=".42" stop-color="{C1}" stop-opacity=".30"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset=".58" stop-color="{C3}" stop-opacity=".30"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
            f'<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{W+260}" dur="{dur}" repeatCount="indefinite"/></linearGradient>'
            f'<g clip-path="url(#lz{uid})"><rect width="{W}" height="{H}" fill="url(#ls{uid})" opacity="{op}" transform="skewX(-20)"/></g>')

def about(c):
    import base64, math
    W, H = 1000, 360
    photo = pathlib.Path(__file__).parent / c.get("photo", "photo.jpg")
    ty, th = 32, 295
    cx = 305
    lines = textwrap.wrap(c["bio"], 46)
    ws = [len(t)*8.2 + 38 for t in c["chips"]]; tot = sum(ws) + 12*(len(ws)-1)
    block = len(lines)*26 + 30 + 34 + 62
    y0 = ty + (th - block)/2 + 16
    t = ""
    for i, l in enumerate(lines):
        t += f'<text x="{cx}" y="{y0+i*26:.0f}" text-anchor="middle" font-family="{SANS}" font-size="16.5" fill="#94a3b8">{esc(l)}</text>'
    cy = y0 + (len(lines)-1)*26 + 28
    x = cx - tot/2
    for i, (tx, w) in enumerate(zip(c["chips"], ws)):
        t += (f'<g transform="translate({x:.0f} {cy:.0f})"><rect width="{w:.0f}" height="34" rx="17" fill="#0f172a" fill-opacity=".85" stroke="url(#aur)" stroke-width="1.4"/>'
              f'<rect x="3" y="3" width="{w-6:.0f}" height="28" rx="14" fill="none" stroke="{C2}" stroke-opacity=".28"/>'
              f'<text x="{w/2:.0f}" y="21.5" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="700" fill="#e2e8f0">{esc(tx)}</text></g>')
        x += w + 12
    my = cy + 34 + 38
    t += f'<text x="{cx}" y="{my:.0f}" text-anchor="middle" font-family="Georgia,\'Times New Roman\',serif" font-style="italic" font-size="18" fill="#cbd5e1">{esc(c["motto"])}</text>'

    # ---- jigsaw puzzle: pieces fly in, lock together and reveal the photo, then scatter and repeat ----
    cols, rows = 6, 7
    pw_, ph_ = 252, 315; ix, iy = 684, 22
    cw, chh = pw_/cols, ph_/rows
    rng = random.Random(11)
    hs = [[rng.choice((-1, 1)) for _ in range(cols-1)] for _ in range(rows)]
    vs = [[rng.choice((-1, 1)) for _ in range(cols)] for _ in range(rows-1)]
    KNOB = [("L", [(.38, 0)]), ("C", [(.40, .02), (.38, .10), (.34, .15)]), ("C", [(.28, .23), (.40, .32), (.50, .32)]),
            ("C", [(.60, .32), (.72, .23), (.66, .15)]), ("C", [(.62, .10), (.60, .02), (.62, 0)]), ("L", [(1, 0)])]
    def edge(p0, p1, sg):
        if sg == 0: return f"L{p1[0]:.1f} {p1[1]:.1f}"
        ux, uy = p1[0]-p0[0], p1[1]-p0[1]; l = math.hypot(ux, uy); nx, ny = uy/l, -ux/l
        pt = lambda t, h: f"{p0[0]+ux*t+nx*sg*h*l:.1f} {p0[1]+uy*t+ny*sg*h*l:.1f}"
        return "".join(cmd + " ".join(pt(t, h) for t, h in pts) + " " for cmd, pts in KNOB)
    b64 = base64.b64encode(photo.read_bytes()).decode() if photo.exists() else ""
    def _rgb(h): h = h.lstrip("#"); return [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    tint = c.get("photo_tint", True)
    stops = [_rgb(c.get("photo_shadow", "#050d22")), _rgb(C3), _rgb(C2), _rgb(C1)]
    tv = lambda i: " ".join(f"{st[i]:.3f}" for st in stops)
    duo = (f'<filter id="duo" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".2126 .7152 .0722 0 0 .2126 .7152 .0722 0 0 .2126 .7152 .0722 0 0 0 0 0 1 0"/>'
           f'<feComponentTransfer><feFuncR type="linear" slope="1.3"/><feFuncG type="linear" slope="1.3"/><feFuncB type="linear" slope="1.3"/></feComponentTransfer>'
           f'<feComponentTransfer><feFuncR type="table" tableValues="{tv(0)}"/><feFuncG type="table" tableValues="{tv(1)}"/><feFuncB type="table" tableValues="{tv(2)}"/></feComponentTransfer></filter>') if tint else ""
    ftr = ' filter="url(#duo)"' if tint else ""
    defs = duo + (f'<image id="phimg"{ftr} href="data:image/jpeg;base64,{b64}" x="{ix}" y="{iy}" width="{pw_}" height="{ph_}" preserveAspectRatio="xMidYMin slice"/>' if b64 else "")
    pieces = ""; n = 0
    for r in range(rows):
        for cc in range(cols):
            x0, y0 = ix + cc*cw, iy + r*chh; x1, y1 = x0 + cw, y0 + chh
            top = 0 if r == 0 else -vs[r-1][cc]; right = 0 if cc == cols-1 else hs[r][cc]
            bottom = 0 if r == rows-1 else vs[r][cc]; left = 0 if cc == 0 else -hs[r][cc-1]
            d = (f"M{x0:.1f} {y0:.1f}" + edge((x0, y0), (x1, y0), top) + edge((x1, y0), (x1, y1), right)
                 + edge((x1, y1), (x0, y1), bottom) + edge((x0, y1), (x0, y0), left) + "Z")
            pcx, pcy = (x0+x1)/2, (y0+y1)/2
            sx, sy, rot = rng.uniform(-170, 170), rng.uniform(-140, 140), rng.uniform(-40, 40)
            dl = .3 + rng.uniform(0, 3.4); ka = dl/12; kb = ka + 1.9/12; kc = 10.2/12
            kt = f"0;{ka:.4f};{kb:.4f};{kc:.4f};1"
            tr = f'<animateTransform attributeName="transform" type="translate" values="{sx:.0f} {sy:.0f};{sx:.0f} {sy:.0f};0 0;0 0;{sx:.0f} {sy:.0f}" keyTimes="{kt}" dur="12s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;.3 .1 .2 1;0 0 1 1;.6 0 .8 .4"/>'
            ro = f'<animateTransform attributeName="transform" type="rotate" values="{rot:.0f} {pcx:.0f} {pcy:.0f};{rot:.0f} {pcx:.0f} {pcy:.0f};0 {pcx:.0f} {pcy:.0f};0 {pcx:.0f} {pcy:.0f};{rot:.0f} {pcx:.0f} {pcy:.0f}" keyTimes="{kt}" dur="12s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;.3 .1 .2 1;0 0 1 1;.6 0 .8 .4"/>'
            op = f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{ka:.4f};{min(ka+.02, kb):.4f};{kc:.4f};1" dur="12s" repeatCount="indefinite"/>'
            defs += f'<clipPath id="pz{n}"><path d="{d}"/></clipPath>'
            pieces += (f'<g>{tr}{op}<g>{ro}<g clip-path="url(#pz{n})"><use href="#phimg"/><path d="{d}" fill="url(#glass)"/></g>'
                       f'<path d="{d}" fill="none" stroke="#04080f" stroke-opacity=".75" stroke-width="1.5"/><path d="{d}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width=".6"/></g></g>')
            n += 1
    full = (f'<use href="#phimg" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.46;.49;.835;.855;1" dur="12s" repeatCount="indefinite"/></use>') if b64 else ""
    br = f"""<g fill="none" stroke="url(#aur)" stroke-width="3" stroke-linecap="round" filter="url(#glow)">
<path d="M{ix-14} {iy+26}V{iy-8}H{ix+20}"/><path d="M{ix+pw_+14} {iy+26}V{iy-8}H{ix+pw_-20}"/>
<path d="M{ix-14} {iy+ph_-26}V{iy+ph_+8}H{ix+20}"/><path d="M{ix+pw_+14} {iy+ph_-26}V{iy+ph_+8}H{ix+pw_-20}"/></g>"""
    body = f"""<defs>{GRAD}{defs}
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".14"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="{C3}" stop-opacity=".14"/></linearGradient>
<radialGradient id="aura" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{C2}" stop-opacity=".30"/><stop offset=".65" stop-color="{C1}" stop-opacity=".07"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></radialGradient>
<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{C2}" stop-opacity=".14"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="{cx}" cy="{ty+th/2}" rx="340" ry="150" fill="url(#halo)"/>
<ellipse cx="{ix+pw_/2}" cy="{iy+ph_/2}" rx="230" ry="215" fill="url(#aura)"/>
{t}
<rect x="{ix}" y="{iy}" width="{pw_}" height="{ph_}" fill="{BG}" fill-opacity=".55"/>
{pieces}
{full}
{br}
{laser('ab', W, H, f'<rect x="{ix}" y="{iy}" width="{pw_}" height="{ph_}"/>', '5.2s', '.5')}"""
    save("about.svg", W, H, body)

# ---------------- scouting card + stats panels ----------------
def load_stats():
    import json
    f = pathlib.Path(__file__).parent / "data" / "stats.json"
    try: return json.loads(f.read_text(encoding="utf-8"))
    except Exception: return None

def fmt(v): return f"{v:,}" if isinstance(v, int) else "–"

def sync_gitfut(c):
    """If the workflow fetched your real GitFut numbers (data/gitfut.json), use them on the card."""
    import json
    try: d = json.loads((ROOT / "data" / "gitfut.json").read_text(encoding="utf-8"))
    except Exception: return
    for k in ("overall", "pos", "pac", "sho", "pas", "dri", "def", "phy"):
        if d.get(k) not in (None, ""): c["card"][k] = d[k]

def card(c):
    import base64
    k = c["card"]; W, H = 290, 400
    FONT = "'Bebas Neue','Oswald','Arial Narrow','Segoe UI',Arial,sans-serif"
    photo = pathlib.Path(__file__).parent / c.get("photo", "photo.jpg")
    img = ""
    if photo.exists():
        b64 = base64.b64encode(photo.read_bytes()).decode()
        img = f'<image href="data:image/jpeg;base64,{b64}" x="112" y="34" width="150" height="195" preserveAspectRatio="xMidYMin slice" clip-path="url(#ph)" mask="url(#pf)"/>'
    shape = "M145 8C175 22 215 28 262 28V300C262 340 220 372 145 394C70 372 28 340 28 300V28C75 28 115 22 145 8Z"
    TL = lambda txt, size: f'textLength="{len(str(txt))*size*.5:.0f}" lengthAdjust="spacingAndGlyphs"'
    def stat(v, lab, x, y):
        return (f'<text x="{x}" y="{y}" text-anchor="end" font-family="{FONT}" font-size="27" font-weight="700" fill="#f4faff" {TL(v, 27)}>{v}</text>'
                f'<text x="{x+7}" y="{y}" font-family="{FONT}" font-size="21" font-weight="400" fill="{CT[1]}" {TL(lab, 21)}>{lab}</text>')
    lang = esc(str(c["card"].get("lang", "JS")))
    body = f'''<defs>{GRAD}
<linearGradient id="br" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CARD[0]}"/><stop offset=".55" stop-color="{CARD[1]}"/><stop offset="1" stop-color="{CARD[2]}"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="{C1}" stop-opacity=".16"/><stop offset="1" stop-color="{C2}" stop-opacity=".30"/></linearGradient>
<pattern id="brush" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><rect width="3" height="1" fill="#fff" opacity=".07"/></pattern>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4faff"/><stop offset=".5" stop-color="{C2}"/><stop offset="1" stop-color="#f4faff"/></linearGradient>
<linearGradient id="pfg" x1="0" y1="0" x2="0" y2="1"><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<radialGradient id="pfr" cx=".5" cy=".45" r=".56"><stop offset=".62" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
<mask id="pf"><rect x="104" y="26" width="166" height="206" fill="url(#pfr)"/></mask>
<clipPath id="ph"><rect x="112" y="34" width="150" height="195"/></clipPath>
<clipPath id="cs"><path d="{shape}"/></clipPath>
<radialGradient id="cg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{C2}" stop-opacity=".30"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></radialGradient>
<radialGradient id="soft" cx=".5" cy=".42" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="-120" x2="-40" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".42" stop-color="{C1}" stop-opacity=".30"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset=".58" stop-color="{C3}" stop-opacity=".30"/><stop offset="1" stop-color="#fff" stop-opacity="0"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="470" dur="4.8s" repeatCount="indefinite"/></linearGradient></defs>
<ellipse cx="145" cy="200" rx="150" ry="195" fill="url(#cg)"/>
<path d="{shape}" fill="url(#br)"/>
<g clip-path="url(#cs)"><rect x="145" y="0" width="150" height="{H}" fill="url(#metal)"/><rect width="{W}" height="{H}" fill="url(#brush)"/>
<text x="150" y="250" text-anchor="middle" font-family="{FONT}" font-size="150" font-style="italic" font-weight="700" fill="#fff" opacity=".07" transform="rotate(-8 150 250)">FUT</text>
<ellipse cx="183" cy="120" rx="82" ry="92" fill="url(#soft)" opacity=".45"/></g>
{img}
<g clip-path="url(#cs)"><rect x="0" y="0" width="{W}" height="{H}" fill="url(#shine)" opacity=".7" transform="skewX(-18)"/></g>
<path d="{shape}" fill="none" stroke="url(#rim)" stroke-width="3.2"/>
<path d="{shape}" fill="none" stroke="{C1}" stroke-opacity=".65" stroke-width="1.1" transform="translate(145 200) scale(.935) translate(-145 -200)"/>
<path d="{shape}" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width=".8" stroke-dasharray="2 5" transform="translate(145 200) scale(.905) translate(-145 -200)"/>
<text x="66" y="108" text-anchor="middle" font-family="{FONT}" font-size="58" font-weight="700" fill="#f4faff" {TL(k["overall"], 58)}>{k["overall"]}</text>
<text x="66" y="134" text-anchor="middle" font-family="{FONT}" font-size="25" fill="{CT[0]}" {TL(k["pos"], 25)}>{esc(k["pos"])}</text>
<rect x="46" y="143" width="40" height="1.3" fill="{CT[0]}" opacity=".5"/>
<g transform="translate(51 154)"><rect width="30" height="20" rx="2" fill="#fff"/><rect width="30" height="6.7" fill="#ff9933"/><rect y="13.3" width="30" height="6.7" fill="#138808"/><circle cx="15" cy="10" r="2.5" fill="none" stroke="#000080" stroke-width="1"/><rect width="30" height="20" rx="2" fill="none" stroke="{CT[0]}" stroke-opacity=".5"/></g>
<rect x="51" y="184" width="30" height="30" rx="3" fill="#f7df1e"/><text x="66" y="206" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="#111" {TL(lang, 19)}>{lang}</text>
<text x="145" y="270" text-anchor="middle" font-family="{FONT}" font-size="34" font-weight="700" fill="#f4faff" {TL(k["name"], 34)}>{esc(k["name"])}</text>
<rect x="64" y="277" width="162" height="1.5" fill="{CT[0]}" opacity=".55"/>
{stat(k["pac"],"PAC",98,308)}{stat(k["sho"],"SHO",98,334)}{stat(k["pas"],"PAS",98,360)}
<rect x="145" y="289" width="1.5" height="76" fill="{CT[0]}" opacity=".4"/>
{stat(k["dri"],"DRI",179,308)}{stat(k["def"],"DEF",179,334)}{stat(k["phy"],"PHY",179,360)}
<text x="145" y="381" text-anchor="middle" font-family="{MONO}" font-size="8" font-weight="700" letter-spacing="2.5" fill="{CT[1]}" opacity=".85">GITFUT.COM</text>'''
    save("card.svg", W, H, body)

def panels(c, st):
    import datetime as _dt
    W, H = 700, 400; pw, ph = 345, 195
    def panel(x, y, title, right=""):
        return (f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="16" fill="url(#pbg)" stroke="url(#pst)" stroke-width="1.4"/>'
                f'<text x="{x+22}" y="{y+34}" font-family="{SANS}" font-size="16" font-weight="800" fill="url(#aur)">{esc(title)}</text>'
                f'<text x="{x+pw-22}" y="{y+33}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="#64748b">{esc(right)}</text>'
                f'<rect x="{x+22}" y="{y+45}" width="{pw-44}" height="1" fill="#1e293b"/>')
    u = "@" + c["username"]
    s = st or {}
    langs = s.get("languages")
    # 1) stats
    b = panel(0, 0, "GitHub Stats", u)
    rows = [("Contributions (year)", s.get("contributions")), ("Stars earned", s.get("stars")), ("Pull requests", s.get("prs")),
            ("Issues", s.get("issues")), ("Repositories", s.get("repos")), ("Followers", s.get("followers"))]
    for i, (lab, v) in enumerate(rows):
        y = 70 + i*20.5
        b += f'<text x="22" y="{y+4:.0f}" font-family="{SANS}" font-size="13" fill="#94a3b8">{lab}</text><text x="{pw-22}" y="{y+4:.0f}" text-anchor="end" font-family="{MONO}" font-size="13.5" font-weight="800" fill="{C1}">{fmt(v)}</text>'
    # 2) languages
    x0 = 355; b += panel(x0, 0, "Top Languages", "by code size")
    if langs:
        top = langs[:4]; other = round(100 - sum(l["pct"] for l in top), 1)
        if other > 0.1: top = top + [{"name": "Other", "pct": other, "color": "#475569"}]
        bx = x0 + 22; bw = pw - 44; cx = bx
        b += f'<clipPath id="lb"><rect x="{bx}" y="60" width="{bw}" height="9" rx="4.5"/></clipPath><g clip-path="url(#lb)">'
        tot = sum(l["pct"] for l in top) or 1
        for l in top:
            w = bw * l["pct"] / tot; b += f'<rect x="{cx:.1f}" y="60" width="{w+.5:.1f}" height="9" fill="{l["color"]}"/>'; cx += w
        b += '</g>'
        for i, l in enumerate(top):
            y = 94 + i*20
            b += f'<circle cx="{x0+28}" cy="{y}" r="4.5" fill="{l["color"]}"/><text x="{x0+42}" y="{y+4}" font-family="{SANS}" font-size="13" fill="#cbd5e1">{esc(l["name"])}</text><text x="{x0+pw-22}" y="{y+4}" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="#94a3b8">{l["pct"]}%</text>'
    else:
        b += f'<text x="{x0+pw/2}" y="110" text-anchor="middle" font-family="{SANS}" font-size="13" fill="#64748b">Fills automatically after the</text><text x="{x0+pw/2}" y="130" text-anchor="middle" font-family="{SANS}" font-size="13" fill="#64748b">first "Update GitHub stats" run</text>'
    # 3) streak (bottom-left)
    y0 = 205; b += panel(0, y0, "Contribution Streak", "past year")
    cur, lon = s.get("streak_current"), s.get("streak_longest")
    def md(d):
        try: return _dt.date.fromisoformat(d).strftime("%b %d").replace(" 0", " ")
        except Exception: return ""
    rng_ = f'{md(s.get("streak_start"))} – {md(s.get("streak_end"))}' if s.get("streak_start") else "–"
    for xx in (115, 230): b += f'<rect x="{xx}" y="{y0+62}" width="1" height="100" fill="#1e293b"/>'
    b += f'<text x="57" y="{y0+105}" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="800" fill="#f1f5f9">{fmt(s.get("contributions"))}</text><text x="57" y="{y0+126}" text-anchor="middle" font-family="{SANS}" font-size="11" fill="#94a3b8">Total</text><text x="57" y="{y0+140}" text-anchor="middle" font-family="{SANS}" font-size="11" fill="#64748b">contributions</text>'
    circ = 2*3.14159*27; frac = min(1, (cur or 0) / (lon or 1)) if lon else 0
    b += f'<g transform="translate(172 {y0+98})"><circle r="27" fill="none" stroke="#1e293b" stroke-width="6"/><circle r="27" fill="none" stroke="url(#aur)" stroke-width="6" stroke-linecap="round" transform="rotate(-90)" stroke-dasharray="{frac*circ:.1f} {circ:.1f}"><animate attributeName="stroke-dasharray" from="0 {circ:.1f}" to="{frac*circ:.1f} {circ:.1f}" dur="1.4s" fill="freeze"/></circle><text y="9" text-anchor="middle" font-family="{SANS}" font-size="24" font-weight="800" fill="#f1f5f9">{fmt(cur)}</text></g>'
    b += f'<text x="172" y="{y0+150}" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{C1}">Current Streak</text>'
    b += f'<text x="288" y="{y0+105}" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="800" fill="#f1f5f9">{fmt(lon)}</text><text x="288" y="{y0+126}" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{C3}">Longest</text><text x="288" y="{y0+142}" text-anchor="middle" font-family="{SANS}" font-size="10" fill="#64748b">{esc(rng_)}</text>'
    # 4) 30-day heatmap (bottom-right)
    daily = s.get("daily") or []
    b += panel(x0, y0, "30-Day Heatmap", "last 30 days")
    if len(daily) >= 7:
        vals = [d["count"] for d in daily]; dates = [_dt.date.fromisoformat(d["date"]) for d in daily]
        mx = max(vals) or 1; best = dates[vals.index(max(vals))]; total = sum(vals)
        off = dates[0].weekday(); cs, gp = 15, 3.5; gx, gy = x0 + 40, y0 + 58
        for i, lab in enumerate("MTWTFSS"):
            b += f'<text x="{gx-11}" y="{gy+i*(cs+gp)+12}" text-anchor="middle" font-family="{MONO}" font-size="9" fill="#64748b">{lab}</text>'
        for i, v in enumerate(vals):
            col_, row_ = (off+i)//7, (off+i) % 7
            fill = '#1a2438' if v == 0 else f'{C2}'; fo = "" if v == 0 else f' fill-opacity="{.22 + .78*(v/mx)**.7:.2f}"'
            pk = ' stroke="#fff" stroke-width="1.3"' if v == max(vals) else ""
            b += f'<rect x="{gx+col_*(cs+gp):.1f}" y="{gy+row_*(cs+gp):.1f}" width="{cs}" height="{cs}" rx="4" fill="{fill}"{fo}{pk}><animate attributeName="opacity" from="0" to="1" dur=".6s" begin="{i*.03:.2f}s" fill="freeze"/></rect>'
        tx = x0 + 178
        b += (f'<text x="{tx}" y="{y0+100}" font-family="{SANS}" font-size="38" font-weight="800" fill="#f1f5f9">{total}</text>'
              f'<text x="{tx}" y="{y0+120}" font-family="{SANS}" font-size="11.5" fill="#94a3b8">contributions</text>'
              f'<g transform="translate({tx} {y0+132})"><rect width="146" height="24" rx="12" fill="url(#aur)"/><text x="73" y="16" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="800" fill="{BG}">Peak · {max(vals)} · {best.strftime("%b")} {best.day}</text></g>'
              f'<text x="{tx}" y="{y0+178}" font-family="{MONO}" font-size="9" fill="#64748b">LESS</text>')
        for j in range(5):
            b += f'<rect x="{tx+30+j*17}" y="{y0+168}" width="12" height="12" rx="3.5" fill="{C2 if j else "#1a2438"}" fill-opacity="{[1,.28,.5,.75,1][j]}"/>'
        b += f'<text x="{tx+30+5*17+4}" y="{y0+178}" font-family="{MONO}" font-size="9" fill="#64748b">MORE</text>'
    else:
        b += f'<text x="{x0+pw/2}" y="{y0+110}" text-anchor="middle" font-family="{SANS}" font-size="13" fill="#64748b">Fills after the first stats run</text>'
    clip = f'<rect x="0" y="0" width="{pw}" height="{ph}" rx="16"/><rect x="{x0}" y="0" width="{pw}" height="{ph}" rx="16"/><rect x="0" y="{y0}" width="{pw}" height="{ph}" rx="16"/><rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" rx="16"/>'
    body = f'''<defs>{GRAD}<linearGradient id="pbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PAN[0]}"/><stop offset="1" stop-color="{PAN[1]}"/></linearGradient>
<linearGradient id="pst" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{C1}" stop-opacity=".55"/><stop offset=".5" stop-color="{C2}" stop-opacity=".35"/><stop offset="1" stop-color="{C3}" stop-opacity=".55"/></linearGradient></defs>{b}{laser("sp", W, H, clip, "5.4s", ".5")}'''
    save("stats-panels.svg", W, H, body)


def mono_path(xs, ys):
    n = len(xs)
    if n < 2: return ""
    dx = [xs[i+1]-xs[i] for i in range(n-1)]; dy = [ys[i+1]-ys[i] for i in range(n-1)]
    m = [dy[i]/dx[i] for i in range(n-1)]
    t = [m[0]] + [(m[i-1]+m[i])/2 if m[i-1]*m[i] > 0 else 0 for i in range(1, n-1)] + [m[-1]]
    for i in range(n-1):
        if m[i] == 0: t[i] = t[i+1] = 0
        else:
            a_, b_ = t[i]/m[i], t[i+1]/m[i]; q = a_*a_ + b_*b_
            if q > 9: k = 3/q**.5; t[i] = k*a_*m[i]; t[i+1] = k*b_*m[i]
    d = f"M{xs[0]:.1f} {ys[0]:.1f}"
    for i in range(n-1):
        h = dx[i]
        d += f" C{xs[i]+h/3:.1f} {ys[i]+t[i]*h/3:.1f} {xs[i+1]-h/3:.1f} {ys[i+1]-t[i+1]*h/3:.1f} {xs[i+1]:.1f} {ys[i+1]:.1f}"
    return d

def graph(c, st):
    import datetime as _dt
    W, H = 1000, 340; L, R, T, B = 96, 944, 100, 262
    daily = (st or {}).get("daily") or []
    n = len(daily); vals = [d["count"] for d in daily]
    mx = max(vals) if vals else 0
    ymax = max(4, ((mx + 3)//4)*4)
    def fd(s_):
        d = _dt.date.fromisoformat(s_); return f"{d.strftime('%b')} {d.day}"
    xs = [L + i*(R-L)/max(1, n-1) for i in range(n)]
    ys = [B - v/ymax*(B-T) for v in vals]
    grid = ""
    for k in range(5):
        yy = B - k*(B-T)/4
        grid += f'<line x1="{L}" x2="{R}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="#334155" stroke-opacity=".55" stroke-dasharray="3 6"/><text x="{L-16}" y="{yy+4:.1f}" text-anchor="end" font-family="{SANS}" font-size="12" fill="#64748b">{int(ymax*k/4)}</text>'
    if n >= 2:
        d = mono_path(xs, ys)
        area = d + f" L{xs[-1]:.1f} {B} L{xs[0]:.1f} {B} Z"
        marks = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="{BG}" stroke="#fff" stroke-width="1.6"/>' for x, y in list(zip(xs, ys))[:-1])
        pk = vals.index(mx)
        label = f"Peak · {mx} · {fd(daily[pk]['date'])}"; pw_ = len(label)*7.4 + 30
        px_ = min(max(xs[pk] - 10, L - 24), R - pw_)
        peak = (f'<g transform="translate({px_:.1f} {max(58, ys[pk]-40):.1f})"><rect width="{pw_:.1f}" height="28" rx="14" fill="url(#aur)"/>'
                f'<text x="{pw_/2:.1f}" y="18.5" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="800" fill="{BG}">{esc(label)}</text></g>') if mx > 0 else ""
        lab = ""
        for i in range(0, n, 5):
            lab += f'<text x="{xs[i]:.1f}" y="{B+22}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="#64748b">{fd(daily[i]["date"])}</text>'
        if (n-1) % 5: lab += f'<text x="{xs[-1]:.1f}" y="{B+22}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="#64748b">{fd(daily[-1]["date"])}</text>'
        chart = (f'<path d="{area}" fill="url(#ar)"/>'
                 f'<path d="{d}" fill="none" stroke="url(#lg)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" from="1" to="0" dur="2.2s" fill="freeze"/></path>'
                 f'{marks}<circle cx="{xs[-1]:.1f}" cy="{ys[-1]:.1f}" r="9" fill="{C1}" fill-opacity=".25"><animate attributeName="r" values="7;13;7" dur="2.4s" repeatCount="indefinite"/></circle>'
                 f'<circle cx="{xs[-1]:.1f}" cy="{ys[-1]:.1f}" r="5.5" fill="#fff"/>{peak}{lab}')
        total = sum(vals); rng = f"Last {n-1} days · {fd(daily[0]['date'])} – {fd(daily[-1]['date'])} · {total} total"
    else:
        chart = (f'<line x1="{L}" x2="{R}" y1="{B}" y2="{B}" stroke="url(#lg)" stroke-width="3"/>'
                 f'<text x="500" y="{(T+B)/2:.0f}" text-anchor="middle" font-family="{SANS}" font-size="14" fill="#64748b">Fills automatically after the first "Update GitHub stats" run</text>')
        rng = "Last 30 days"
    body = f"""<defs>{GRAD}<linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="{L}" x2="{R}" y1="0" y2="0"><stop offset="0" stop-color="{C1}"/><stop offset=".5" stop-color="{C2}"/><stop offset="1" stop-color="{C3}"/></linearGradient>
<linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C2}" stop-opacity=".38"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></linearGradient>
<linearGradient id="gbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PAN[0]}"/><stop offset="1" stop-color="{PAN[1]}"/></linearGradient></defs>
<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="20" fill="url(#gbg)" stroke="url(#aur)" stroke-opacity=".7" stroke-width="1.6"/>
<g fill="none" stroke="url(#aur)" stroke-width="2.6" stroke-linecap="round"><path d="M24 58V30a4 4 0 0 1 4-4h28"/><path d="M{W-24} {H-58}v28a4 4 0 0 1-4 4h-28"/></g>
<circle cx="76" cy="42" r="5" fill="{C1}"/><text x="92" y="48" font-family="{SANS}" font-size="18" font-weight="800" letter-spacing="1.2" fill="url(#aur)">CONTRIBUTION ACTIVITY</text>
<text x="{W-40}" y="47" text-anchor="end" font-family="{SANS}" font-size="14" fill="#e2e8f0">{esc(rng)}</text>
{grid}{chart}{laser("gr", W, H, f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="20"/>', "6.2s", ".4")}"""
    save("graph.svg", W, H, body)

def connect(c):
    import json
    icons = json.loads((pathlib.Path(__file__).parent / "icons.json").read_text(encoding="utf-8"))
    specs = [("linkedin", "LINKEDIN", ["#0a66c2", "#2b8be6"]),
             ("gmail", "EMAIL", ["#c5221f", "#f0584a"]),
             ("instagram", "INSTAGRAM", ["#f09433", "#dc2743", "#bc1888"])]
    for key, label, cols in specs:
        W, H = 200, 52
        stops = "".join(f'<stop offset="{i/(len(cols)-1):.2f}" stop-color="{cl}"/>' for i, cl in enumerate(cols))
        body = f"""<defs>{GRAD}<linearGradient id="bf" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient>
<linearGradient id="bs" gradientUnits="userSpaceOnUse" x1="-90" x2="-10" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="330 0" dur="3.6s" repeatCount="indefinite"/></linearGradient>
<clipPath id="bc"><rect x="2" y="2" width="{W-4}" height="{H-4}" rx="15"/></clipPath></defs>
<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="15" fill="url(#bf)" stroke="url(#aur)" stroke-width="2"/>
<rect x="5" y="4" width="{W-10}" height="20" rx="12" fill="#fff" fill-opacity=".14"/>
<g clip-path="url(#bc)"><rect width="{W}" height="{H}" fill="url(#bs)" opacity=".45" transform="skewX(-20)"/></g>
<g transform="translate(26 14)"><path d="{icons[key]['path']}" fill="#fff"/></g>
<text x="64" y="31.5" font-family="{MONO}" font-size="13.5" font-weight="800" letter-spacing="2" fill="#fff">{label}</text>"""
        save(f"btn-{key}.svg", W, H, body)

def devquote(c):
    import datetime as _dt
    q, a = random.Random(_dt.date.today().isoformat()).choice(c["dev_quotes"])
    lines = textwrap.wrap(q, 52)
    W = 1000; ly = 138; last = ly + (len(lines)-1)*36
    H = int(last + 22 + 56)
    txt = "".join(f'<text x="500" y="{ly+i*36}" text-anchor="middle" font-family="Georgia,\'Times New Roman\',serif" font-style="italic" font-size="26" fill="#f1f5f9">{esc(l)}</text>' for i, l in enumerate(lines))
    body = f"""<defs>{GRAD}<radialGradient id="qg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{C2}" stop-opacity=".22"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></radialGradient>
<linearGradient id="qb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151c32"/><stop offset="1" stop-color="#0b1020"/></linearGradient>
<clipPath id="qc"><rect x="62" y="4" width="876" height="{H-8}" rx="20"/></clipPath>
<linearGradient id="qs" gradientUnits="userSpaceOnUse" x1="-120" x2="-20" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".42" stop-color="{C1}" stop-opacity=".30"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset=".58" stop-color="{C3}" stop-opacity=".30"/><stop offset="1" stop-color="#fff" stop-opacity="0"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1160 0" dur="6s" repeatCount="indefinite"/></linearGradient></defs>
<rect x="62" y="4" width="876" height="{H-8}" rx="20" fill="url(#qb)" stroke="url(#aur)" stroke-opacity=".75" stroke-width="1.6"/>
<ellipse cx="500" cy="{H/2:.0f}" rx="380" ry="{H/2-10:.0f}" fill="url(#qg)"/>
<g clip-path="url(#qc)"><rect width="{W}" height="{H}" fill="url(#qs)" opacity=".5" transform="skewX(-20)"/></g>
<text x="500" y="104" text-anchor="middle" font-family="Georgia,'Times New Roman',serif" font-size="88" font-weight="700" fill="url(#aur)">“</text>
{txt}
<rect x="455" y="{last+22}" width="90" height="2" rx="1" fill="url(#aur)"/>
<text x="500" y="{last+50}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="800" letter-spacing="3" fill="url(#aur)">— {esc(a)}</text>"""
    save("devquote.svg", W, H, body)

def readme(c):
    u = c["username"]
    P = lambda i: f'<a href="{c["projects"][i].get("live") or c["projects"][i]["url"]}"><img src="assets/project{i+1}.svg" width="49%" alt="{c["projects"][i]["name"]}"/></a>'
    n = len(c["projects"])
    # If the workflow downloaded your live GitFut card image, show that. Otherwise use the generated card.
    card_src = "assets/card.svg"
    if c.get("use_gitfut_image"):
        for ext in ("png", "webp", "jpg"):
            if (pathlib.Path(__file__).parent / "assets" / f"gitfut-card.{ext}").exists():
                card_src = f"assets/gitfut-card.{ext}"; break
    L = c["links"]
    buttons = " ".join(f'<a href="{L[k]}"><img src="assets/btn-{i}.svg" height="52" alt="{n_}"/></a>' for k, i, n_ in [("linkedin", "linkedin", "LinkedIn"), ("email", "gmail", "Email"), ("instagram", "instagram", "Instagram")])
    proj = "\n".join(P(i) + ("\n" if i % 2 else " ") for i in range(n))
    md = f'''<div align="center">

<a href="{c["site_url"]}"><img src="assets/banner.svg" width="100%" alt="{c["name"]}"/></a>

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h1.svg" width="100%" alt="About Me"/>

<img src="assets/about.svg" width="100%" alt="About {c["name"]}"/>

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h2.svg" width="100%" alt="Tech Stack"/>

<img src="assets/stack.svg" width="100%" alt="Tech stack"/>

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h3.svg" width="100%" alt="Featured Projects"/>

{proj}

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h4.svg" width="100%" alt="GitHub Stats"/>

<a href="{c["gitfut_url"]}"><img src="{card_src}" width="28.8%" alt="GitFut card"/></a>
<img src="assets/stats-panels.svg" width="69.5%" alt="GitHub stats"/>

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h5.svg" width="100%" alt="Contribution Graph"/>

<img src="assets/graph.svg" width="100%" alt="Contribution graph"/>

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h6.svg" width="100%" alt="Let's Connect"/>

{buttons}

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h7.svg" width="100%" alt="Random Dev Quote"/>

<img src="assets/devquote.svg" width="100%" alt="Random dev quote"/>

<img src="assets/footer.svg" width="100%" alt="Thanks for visiting"/>

</div>
'''
    (pathlib.Path(__file__).parent / "README.md").write_text(md, encoding="utf-8")

if __name__ == "__main__":
    c = CONFIG
    st = load_stats() or c.get("stats_manual")
    sync_gitfut(c); banner(c); banner(c, footer=True); divider(); chips(c); about(c); card(c); panels(c, st); graph(c, st); stack(c); cards(c); connect(c); devquote(c)
    for i, s in enumerate(c["sections"], 1): header(s, i)
    readme(c); print("built:", sorted(p.name for p in OUT.iterdir()))