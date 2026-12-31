"""Generate the animated SVG cards used by the profile README.

Run:  python tools/build_assets.py
Writes every file into assets/. Edit the data lists below and re-run.
SVGs use only CSS animation and system fonts so GitHub renders them in <img>.
"""
from pathlib import Path
from xml.sax.saxutils import escape as esc

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

FONT = "'Segoe UI', 'Helvetica Neue', Ubuntu, Arial, sans-serif"
MONO = "'Cascadia Code', Consolas, 'SFMono-Regular', Menlo, monospace"
BG = """<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0%" stop-color="#0b1020"/><stop offset="60%" stop-color="#121a3a"/><stop offset="100%" stop-color="#1b1036"/>
</linearGradient>"""


def write(name, svg):
    (OUT / name).write_text(svg.strip() + "\n", encoding="utf-8")
    print("wrote", name)


# ---------------------------------------------------------------- achievements
ACHIEVEMENTS = [
    ("#FFB300", "#FF6D00", "trophy", "2026 Global Recognition Award", "International selection", "student leadership &amp; tech education"),
    ("#4285F4", "#34A853", "star", "Top 250 Google Student Ambassador", "of 900+ nationwide (GSA 2.0)", "now Mentor to 680+ ambassadors"),
    ("#FF9900", "#FFC46B", "cloud", "AWS Student Builder Campus Leader", "6-week campus outreach", "300+ AWS Builder Center sign-ups"),
    ("#00B4D8", "#7C4DFF", "bolt", "McKinsey Forward Alumni", "Problem solving, communication", "and leadership program"),
    ("#00E5A8", "#00B4D8", "rocket", "Top 1% Campus Ambassador", "EDC, IIT Delhi", "+ Top 1000 at Techfest IIT Bombay"),
    ("#E040FB", "#7C4DFF", "cap", "9.9 / 10 CGPA · Class Topper", "B.Tech AI &amp; Data Science", "BSA Crescent Institute · 1st year"),
]

ICONS = {
    "trophy": '<path d="M-14 -16h28v8a14 14 0 0 1-28 0z M-14 -12h-7a7 7 0 0 0 7 10 M14 -12h7a7 7 0 0 1-7 10 M-4 6h8v6h-8z M-10 12h20v4h-20z" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>',
    "star": '<path d="M0 -18l5.3 10.8 11.9 1.7-8.6 8.4 2 11.8L0 9.1l-10.6 5.6 2-11.8-8.6-8.4 11.9-1.7z" fill="#fff"/>',
    "cloud": '<path d="M-14 10h28a9 9 0 0 0 0-18 13 13 0 0 0-25-2 9 9 0 0 0-3 20z" fill="#fff"/>',
    "bolt": '<path d="M4 -19l-16 22h11l-4 16 16-22H0z" fill="#fff"/>',
    "rocket": '<path d="M0 -20c9 6 11 18 6 28h-12c-5-10-3-22 6-28z M-6 8l-7 8v-10z M6 8l7 8v-10z" fill="#fff"/><circle cx="0" cy="-4" r="4" fill="#0b1020"/>',
    "cap": '<path d="M0 -14l22 10-22 10-22-10z" fill="#fff"/><path d="M-12 2v9c6 5 18 5 24 0v-9" fill="none" stroke="#fff" stroke-width="3"/>',
}


def achievements():
    w, h, cols, cw, ch, gap = 1200, 400, 3, 380, 180, 30
    cards = []
    for i, (c1, c2, icon, title, l1, l2) in enumerate(ACHIEVEMENTS):
        x = 20 + (i % cols) * (cw + 10)
        y = (i // cols) * (ch + gap) + 10
        d = i * 0.15
        cards.append(f"""
<g class="card" style="animation-delay:{d}s" transform="translate({x},{y})">
  <linearGradient id="g{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
  <rect width="{cw}" height="{ch}" rx="18" fill="#0f1630"/>
  <rect width="{cw}" height="{ch}" rx="18" fill="url(#g{i})" opacity="0.10"/>
  <rect x="1.5" y="1.5" width="{cw-3}" height="{ch-3}" rx="17" fill="none" stroke="url(#g{i})" stroke-width="2.5" class="border" style="animation-delay:{d}s"/>
  <circle cx="58" cy="62" r="34" fill="url(#g{i})" filter="url(#glow)" opacity="0.55"/>
  <circle cx="58" cy="62" r="30" fill="url(#g{i})"/>
  <g transform="translate(58,62)">{ICONS[icon]}</g>
  <text x="108" y="56" class="t">{title if len(title) < 22 else ''}</text>
  {'' if len(title) < 22 else f'<text x="108" y="46" class="t">{title.rsplit(" ", 2)[0]}</text><text x="108" y="72" class="t">{" ".join(title.rsplit(" ", 2)[1:])}</text>'}
  <rect x="24" y="112" width="{cw-48}" height="1" fill="#ffffff" opacity="0.12"/>
  <text x="24" y="140" class="s">{l1}</text>
  <text x="24" y="164" class="s2">{l2}</text>
  <rect class="shine" x="-120" y="0" width="80" height="{ch}" fill="url(#shine)" style="animation-delay:{1.5 + i*0.4}s"/>
</g>""")
    write("honours-cards.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
  <linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.14"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <clipPath id="clip"><rect width="{w}" height="{h}"/></clipPath>
</defs>
<style>
  .t{{font:700 21px {FONT};fill:#fff}}
  .s{{font:600 16px {FONT};fill:#c9d4ff}}
  .s2{{font:400 15px {FONT};fill:#8f9bc8}}
  .card{{opacity:0;animation:rise .8s ease-out forwards}}
  @keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1}}}}
  .border{{stroke-dasharray:300 80;animation:dash 6s linear infinite}}
  @keyframes dash{{to{{stroke-dashoffset:-760}}}}
  .shine{{animation:sweep 5s ease-in-out infinite}}
  @keyframes sweep{{0%{{transform:translateX(0)}}35%,100%{{transform:translateX(560px)}}}}
</style>
<g clip-path="url(#clip)">{''.join(cards)}</g>
</svg>""")


# ---------------------------------------------------------------- impact strip
IMPACT = [
    ("47", "public repositories", "#4FC3F7"),
    ("354", "contributions this year", "#00E5A8"),
    ("15+", "live deployments", "#7C4DFF"),
    ("10+", "SIH prototypes", "#FFB300"),
    ("33", "pull requests", "#E040FB"),
    ("7K+", "LinkedIn followers", "#FF9900"),
]


def impact():
    w, h = 1200, 170
    tiles = []
    tw = 190
    for i, (num, label, col) in enumerate(IMPACT):
        x = 5 + i * (tw + 10)
        tiles.append(f"""
<g transform="translate({x},10)">
  <rect width="{tw}" height="150" rx="16" fill="#0f1630" stroke="{col}" stroke-opacity="0.45"/>
  <rect x="20" y="0" width="{tw-40}" height="3" rx="1.5" fill="{col}" class="bar" style="animation-delay:{i*0.3}s"/>
  <text x="{tw/2}" y="78" text-anchor="middle" class="n" fill="{col}" style="animation-delay:{i*0.12}s">{num}</text>
  <text x="{tw/2}" y="116" text-anchor="middle" class="l">{label}</text>
</g>""")
    write("impact.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
  .n{{font:800 44px {FONT};opacity:0;animation:pop .7s cubic-bezier(.2,1.4,.4,1) forwards}}
  @keyframes pop{{from{{opacity:0;transform:scale(.6);transform-origin:center}}to{{opacity:1}}}}
  .l{{font:600 15px {FONT};fill:#b8c2e8;letter-spacing:.5px}}
  .bar{{animation:glow 2.4s ease-in-out infinite}}
  @keyframes glow{{50%{{opacity:.25}}}}
</style>
{''.join(tiles)}
</svg>""")


# ---------------------------------------------------------------- terminal card
CODE = [
    [("kw", "const "), ("var", "assrar"), ("p", " = {")],
    [("p", "  "), ("key", "role"), ("p", ": "), ("str", '"AI &amp; Data Science @ BSA Crescent"'), ("p", ",")],
    [("p", "  "), ("key", "base"), ("p", ": "), ("str", '"Chennai, India"'), ("p", ",")],
    [("p", "  "), ("key", "builds"), ("p", ": ["), ("str", '"AI products"'), ("p", ", "), ("str", '"SIH prototypes"'), ("p", "],")],
    [("p", "  "), ("key", "cloud"), ("p", ": ["), ("str", '"Azure"'), ("p", ", "), ("str", '"AWS"'), ("p", ", "), ("str", '"GCP"'), ("p", ", "), ("str", '"Docker"'), ("p", "],")],
    [("p", "  "), ("key", "ai"), ("p", ": ["), ("str", '"ML"'), ("p", ", "), ("str", '"Agents"'), ("p", ", "), ("str", '"MCP"'), ("p", ", "), ("str", '"Gemini"'), ("p", "],")],
    [("p", "  "), ("key", "leads"), ("p", ": "), ("str", '"GSA Mentor · AWS SBCL"'), ("p", ",")],
    [("p", "  "), ("key", "openTo"), ("p", ": ["), ("str", '"internships"'), ("p", ", "), ("str", '"collabs"'), ("p", "],")],
    [("p", "};")],
    [],
    [("c", "// shipping something new every week")],
]
COLORS = {"kw": "#C792EA", "var": "#82AAFF", "key": "#FFCB6B", "str": "#C3E88D", "p": "#A6ACCD", "c": "#5f6a94"}


def terminal():
    w, h = 560, 450
    lines = []
    for i, toks in enumerate(CODE):
        spans = "".join(f'<tspan fill="{COLORS[k]}">{t}</tspan>' for k, t in toks)
        y = 96 + i * 30
        lines.append(f'<text x="58" y="{y}" class="code" style="animation-delay:{0.3 + i*0.28:.2f}s">{spans}</text>'
                     f'<text x="22" y="{y}" class="ln">{i+1}</text>')
    last_y = 96 + (len(CODE) - 1) * 30
    write("terminal.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>{BG}
  <linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="#4fc3f7"/><stop offset=".5" stop-color="#7c4dff"/><stop offset="1" stop-color="#00e5a8"/></linearGradient>
</defs>
<style>
  .code{{font:500 18px {MONO};opacity:0;animation:type .35s steps(8) forwards}}
  @keyframes type{{to{{opacity:1}}}}
  .ln{{font:400 14px {MONO};fill:#3b4470}}
  .title{{font:600 14px {FONT};fill:#8f9bc8}}
  .cur{{animation:blink 1s steps(1) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
</style>
<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15" fill="none" stroke="url(#edge)" stroke-opacity=".7" stroke-width="2"/>
<rect width="{w}" height="46" rx="16" fill="#ffffff" fill-opacity=".04"/>
<circle cx="26" cy="23" r="7" fill="#ff5f56"/><circle cx="50" cy="23" r="7" fill="#ffbd2e"/><circle cx="74" cy="23" r="7" fill="#27c93f"/>
<text x="{w/2}" y="28" text-anchor="middle" class="title">~/assrar/about.js</text>
{''.join(lines)}
<rect x="462" y="{last_y-17}" width="10" height="20" fill="#00e5a8" class="cur"/>
</svg>""")


# ---------------------------------------------------------------- project cards
PROJECTS = [
    ("soil", "AI Soil Analytics System", ["Soil nutrient assessment and", "crop advisory, live on Azure"], ["FastAPI", "OpenCV", "Postgres", "Azure"], "#00E5A8", "#4CAF50"),
    ("aapdasetu", "AapdaSetu", ["Local-first community flood", "preparedness · SIH 26223"], ["TypeScript", "Offline-first", "Live"], "#4FC3F7", "#1E88E5"),
    ("astralab", "AstraLab", ["Space-rover demonstrator with", "mission control · SIH 26226"], ["TypeScript", "Telemetry", "Live"], "#B388FF", "#7C4DFF"),
    ("anvil", "Anvil Editor", ["AI code editor with a Claude", "coding agent and MCP support"], ["Electron", "Monaco", "MCP"], "#FF8A65", "#D97757"),
    ("workforce", "Workforce Insights", ["Explainable attrition risk,", "fairness checks, AI assistant"], ["Python", "SHAP", "ML", "Live"], "#FFD54F", "#FF9900"),
    ("researcher", "Open Deep Researcher", ["Local workspace that writes", "evidence-led, cited reports"], ["Python", "LLM", "RAG"], "#F48FB1", "#E040FB"),
]


def project_cards():
    w, h = 580, 210
    for slug, title, desc, tags, c1, c2 in PROJECTS:
        tx, chips = 28, []
        for t in tags:
            tw = 16 + len(t) * 8.4
            live = t == "Live"
            chips.append(f'<g transform="translate({tx:.0f},160)"><rect width="{tw:.0f}" height="28" rx="14" fill="{"#00e5a8" if live else "#ffffff"}" fill-opacity="{".18" if live else ".07"}" stroke="{c1 if not live else "#00e5a8"}" stroke-opacity=".5"/>'
                         f'<text x="{tw/2:.0f}" y="19" text-anchor="middle" class="chip" fill="{"#00e5a8" if live else "#dfe5ff"}">{("● " if live else "") + t}</text></g>')
            tx += tw + 8
        write(f"project-{slug}.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>{BG}
  <linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
  <filter id="blur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="30"/></filter>
  <clipPath id="c"><rect width="{w}" height="{h}" rx="18"/></clipPath>
</defs>
<style>
  .t{{font:800 26px {FONT};fill:#fff}}
  .d{{font:400 16px {FONT};fill:#b8c2e8}}
  .chip{{font:600 13px {FONT}}}
  .go{{font:700 14px {FONT};fill:{c1}}}
  .orb{{animation:drift 8s ease-in-out infinite}}
  @keyframes drift{{50%{{transform:translate(-40px,20px)}}}}
  .edge{{stroke-dasharray:260 120;animation:run 7s linear infinite}}
  @keyframes run{{to{{stroke-dashoffset:-1520}}}}
  .arrow{{animation:nudge 1.6s ease-in-out infinite}}
  @keyframes nudge{{50%{{transform:translateX(6px)}}}}
</style>
<g clip-path="url(#c)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <circle class="orb" cx="{w-60}" cy="40" r="90" fill="url(#a)" opacity=".35" filter="url(#blur)"/>
  <rect x="0" y="0" width="6" height="{h}" fill="url(#a)"/>
</g>
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="17" fill="none" stroke="#ffffff" stroke-opacity=".08" stroke-width="2"/>
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="17" fill="none" stroke="url(#a)" stroke-width="2.5" class="edge"/>
<text x="28" y="52" class="t">{title}</text>
<text x="28" y="88" class="d">{desc[0]}</text>
<text x="28" y="112" class="d">{desc[1]}</text>
{''.join(chips)}
<g class="arrow"><text x="{w-30}" y="52" text-anchor="end" class="go">VIEW →</text></g>
</svg>""")


# ---------------------------------------------------------------- connect
GITHUB_PATH = ("M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z")

BUTTONS = [
    ("linkedin", "LinkedIn", "mohammed-assrar", "#0A66C2", "#4FC3F7",
     '<rect x="-16" y="-16" width="32" height="32" rx="6" fill="#0A66C2"/><text x="0" y="8" text-anchor="middle" style="font:800 20px Arial,sans-serif;fill:#fff">in</text>'),
    ("email", "Email", "epicassrar0311", "#EA4335", "#FFB300",
     '<rect x="-17" y="-12" width="34" height="24" rx="4" fill="#EA4335"/><path d="M-15 -9l15 11 15-11" fill="none" stroke="#fff" stroke-width="2.5"/>'),
    ("github", "GitHub", "Assrar2007", "#7C4DFF", "#00E5A8",
     f'<g transform="translate(-16,-16) scale(2)"><path d="{GITHUB_PATH}" fill="#fff"/></g>'),
]


def connect():
    w, h = 1200, 230
    write("connect.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>{BG}
  <linearGradient id="tx" x1="0" x2="1"><stop offset="0" stop-color="#4fc3f7"/><stop offset=".5" stop-color="#7c4dff"/><stop offset="1" stop-color="#00e5a8"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;-1 0" dur="6s" repeatCount="indefinite"/></linearGradient>
  <filter id="b" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="35"/></filter>
  <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="#fff" stroke-opacity=".05"/></pattern>
</defs>
<style>
  .h{{font:800 46px {FONT};fill:url(#tx)}}
  .s{{font:500 19px {FONT};fill:#c9d4ff}}
  .dot{{animation:orbit 10s linear infinite;transform-origin:600px 115px}}
  @keyframes orbit{{to{{transform:rotate(360deg)}}}}
  .o1{{animation:float 9s ease-in-out infinite}} .o2{{animation:float 11s ease-in-out infinite reverse}}
  @keyframes float{{50%{{transform:translate(40px,-20px)}}}}
</style>
<rect width="{w}" height="{h}" rx="20" fill="url(#bg)"/>
<rect width="{w}" height="{h}" rx="20" fill="url(#grid)"/>
<circle class="o1" cx="180" cy="60" r="110" fill="#00b4d8" opacity=".3" filter="url(#b)"/>
<circle class="o2" cx="1030" cy="180" r="120" fill="#7c4dff" opacity=".35" filter="url(#b)"/>
<g class="dot"><circle cx="600" cy="10" r="4" fill="#00e5a8"/><circle cx="600" cy="220" r="3" fill="#7c4dff"/></g>
<text x="600" y="108" text-anchor="middle" class="h">Let's build something that matters</text>
<text x="600" y="150" text-anchor="middle" class="s">Open to internships, collaborations, hackathons and tech-for-impact projects</text>
<text x="600" y="182" text-anchor="middle" class="s" style="fill:#8f9bc8;font-size:16px">Chennai, India · B.Tech AI &amp; Data Science 2025–2029</text>
</svg>""")
    bw, bh = 300, 84
    for slug, name, handle, c1, c2, icon in BUTTONS:
        write(f"btn-{slug}.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{bw}" height="{bh}" viewBox="0 0 {bw} {bh}">
<defs>{BG}
  <linearGradient id="e" x1="0" x2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
  <filter id="g" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="8"/></filter>
</defs>
<style>
  .n{{font:800 20px {FONT};fill:#fff}}
  .hd{{font:500 14px {FONT};fill:#9aa6d6}}
  .ring{{stroke-dasharray:180 90;animation:r 4s linear infinite}}
  @keyframes r{{to{{stroke-dashoffset:-750}}}}
  .pulse{{animation:p 2.2s ease-in-out infinite;transform-origin:44px 42px}}
  @keyframes p{{50%{{transform:scale(1.18);opacity:.2}}}}
</style>
<rect x="2" y="2" width="{bw-4}" height="{bh-4}" rx="{(bh-4)/2}" fill="url(#bg)"/>
<rect x="2" y="2" width="{bw-4}" height="{bh-4}" rx="{(bh-4)/2}" fill="none" stroke="#fff" stroke-opacity=".1" stroke-width="2"/>
<rect x="2" y="2" width="{bw-4}" height="{bh-4}" rx="{(bh-4)/2}" fill="none" stroke="url(#e)" stroke-width="3" class="ring"/>
<circle cx="44" cy="42" r="26" fill="{c1}" opacity=".5" filter="url(#g)" class="pulse"/>
<g transform="translate(44,42)">{icon}</g>
<text x="86" y="38" class="n">{name}</text>
<text x="86" y="60" class="hd">{handle}</text>
<text x="{bw-30}" y="48" text-anchor="end" style="font:700 20px {FONT};fill:{c2}">↗</text>
</svg>""")


# ---------------------------------------------------------------- section headers
SECTIONS = [
    ("about", "About me", "who I am and what I build", "#4FC3F7"),
    ("honours", "Honours &amp; impact", "recognition along the way", "#FFB300"),
    ("opensource", "Open source", "programs I contribute to", "#7C4DFF"),
    ("activity", "Shipping log", "live from my GitHub, updated daily", "#00E5A8"),
    ("projects", "Featured projects", "click a card to open the repo", "#00E5A8"),
    ("stack", "Tech stack", "what I ship with", "#4FC3F7"),
    ("stats", "GitHub analytics", "updated live", "#E040FB"),
    ("skyline", "Contribution universe", "my commits in 3D, the snake eats them daily", "#00E5A8"),
    ("connect", "Connect", "say hi", "#FF9900"),
]


def headers():
    w, h = 1200, 92
    for slug, title, sub, col in SECTIONS:
        write(f"h-{slug}.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>
<style>
  .t{{font:800 40px {FONT};fill:{col}}}
  .s{{font:500 21px {FONT};fill:#8f9bc8}}
  .line{{animation:grow 1.2s ease-out forwards;transform-origin:0 0;transform:scaleX(0)}}
  @keyframes grow{{to{{transform:scaleX(1)}}}}
  .sq{{animation:spin 6s linear infinite;transform-origin:18px 36px}}
  @keyframes spin{{to{{transform:rotate(360deg)}}}}
</style>
<rect class="sq" x="8" y="26" width="20" height="20" rx="5" fill="none" stroke="{col}" stroke-width="3"/>
<text x="50" y="50" class="t">{title}</text>
<text x="{46 + len(title.replace('&amp;','&')) * 21.5 + 28:.0f}" y="49" class="s">// {sub}</text>
<rect class="line" x="0" y="80" width="{w}" height="3" rx="1.5" fill="url(#l)"/>
</svg>""")


# ---------------------------------------------------------------- intro chips
CHIPS = [
    ("linkedin", "7K+ followers", "on LinkedIn", "#0A66C2", "#4FC3F7",
     '<rect x="-13" y="-13" width="26" height="26" rx="6" fill="#0A66C2"/><text x="0" y="6" text-anchor="middle" style="font:800 16px Arial,sans-serif;fill:#fff">in</text>'),
    ("location", "Chennai, India", "based in", "#00E5A8", "#00B4D8",
     '<path d="M0 -14a10 10 0 0 1 10 10c0 8-10 18-10 18s-10-10-10-18a10 10 0 0 1 10-10z" fill="#00E5A8"/><circle cx="0" cy="-4" r="4" fill="#0b1020"/>'),
    ("open", "Internships &amp; collabs", "open to", "#FFB300", "#FF6D00",
     '<circle r="12" fill="#FFB300" opacity=".25" class="ping"/><circle r="7" fill="#FFB300"/>'),
    ("building", "AI agents &amp; MCP", "currently building", "#B388FF", "#E040FB",
     '<path d="M0 -14l3.5 9.5L13 -1l-9.5 3.5L0 12l-3.5-9.5L-13 -1l9.5-3.5z" fill="#B388FF" class="twinkle"/>'),
]


def chips():
    w, h = 310, 70
    for slug, value, label, c1, c2, icon in CHIPS:
        write(f"chip-{slug}.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>{BG}
  <linearGradient id="e" x1="0" x2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
  <filter id="g" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="7"/></filter>
</defs>
<style>
  .l{{font:600 12px {FONT};fill:#8f9bc8;letter-spacing:1.5px;text-transform:uppercase}}
  .v{{font:800 18px {FONT};fill:#fff}}
  .ring{{stroke-dasharray:150 70;animation:r 5s linear infinite}}
  @keyframes r{{to{{stroke-dashoffset:-660}}}}
  .ping{{animation:ping 1.8s ease-out infinite;transform-origin:0 0}}
  @keyframes ping{{0%{{transform:scale(.6);opacity:.6}}100%{{transform:scale(1.9);opacity:0}}}}
  .twinkle{{animation:tw 2.4s ease-in-out infinite;transform-origin:0 0}}
  @keyframes tw{{50%{{transform:rotate(45deg) scale(.8)}}}}
</style>
<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="{(h-4)/2}" fill="url(#bg)"/>
<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="{(h-4)/2}" fill="none" stroke="#fff" stroke-opacity=".1" stroke-width="2"/>
<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="{(h-4)/2}" fill="none" stroke="url(#e)" stroke-width="2.5" class="ring"/>
<circle cx="36" cy="35" r="20" fill="{c1}" opacity=".35" filter="url(#g)"/>
<g transform="translate(36,35)">{icon}</g>
<text x="68" y="29" class="l">{label}</text>
<text x="68" y="50" class="v">{value}</text>
</svg>""")


if __name__ == "__main__":
    chips()
    achievements()
    impact()
    terminal()
    project_cards()
    connect()
    headers()
