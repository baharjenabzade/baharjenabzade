"""
Generates the animated SVGs used by the profile README.

Edit the CONTENT section below, then run:
    python tools/build_svgs.py
All files are written to ./assets.

Animations use SMIL + CSS inside the SVG, which GitHub renders in <img> tags
(no JavaScript, no external fonts — both are blocked by GitHub).
"""
import os
import random
from html import escape

# ───────────────────────────── CONTENT ─────────────────────────────

NAME = "Zahra Jenabzadeh"
AKA = "aka Bahar — Persian for “spring” 🌸"
ROLES = [
    "AI Researcher & ML Engineer",
    "Federated Learning · Privacy",
    "LLMs & Multi-Agent Systems",
    "Computer Vision · Geometric DL",
]
CHIPS = ["Shiraz, Iran", "B.Sc. Computer Engineering", "IELTS 8.0 · GRE 316"]

TERMINAL = [
    ("cmd", "whoami"),
    ("out", [("Zahra “Bahar” Jenabzadeh", "w"), (" — AI researcher & ML engineer · B.Sc. Computer Eng. · Shiraz", "m")]),
    ("cmd", "cat mission.txt"),
    ("out", [("Building intelligent, trustworthy and privacy-preserving AI that works in the real world.", "m")]),
    ("cmd", "ls ./research"),
    ("out", [("federated-learning/  peft-lora/  multi-agent-llms/  computer-vision/  geometric-dl/", "v")]),
    ("cmd", "cat now.txt"),
    ("out", [("▸ ", "t"), ("Graph transformers for rooftop image orthorectification @ Shiraz University", "m")]),
    ("out", [("▸ ", "t"), ("Shipping TYPECAST & AI BLOGGER — Gemini agents, RAG, Three.js", "m")]),
    ("cmd", "echo $PASSION"),
    ("out", [("“AI that learns from everyone — without exposing anyone.”", "p")]),
]

PASSIONS = [
    ("fl", "Federated Learning", ["Personalized FL, homomorphic", "encryption, secure clustering", "and DP-SGD. Privacy by design."]),
    ("agents", "LLMs & Agents", ["PEFT / LoRA fine-tuning, RAG", "and multi-agent systems", "that reason together."]),
    ("cv", "Computer Vision", ["Segmentation, diffusion and", "geometric deep learning with", "graph transformers."]),
    ("xai", "Explainable AI", ["Fuzzy logic & interpretable", "models — AI people can", "understand and trust."]),
]

TIMELINE = [
    ("Dec 2025 – now", "Research Assistant", "Shiraz University", [
        "Transformer framework that turns rooftop perspective images into true orthographic views",
        "Maps rooftop polygon vertices across coordinate spaces with local + global graph transformers",
    ]),
    ("Dec 2025 – Sep 2026", "Research Assistant", "Shiraz University", [
        "Fine-tuned SOTA transformer models for dental image segmentation + data augmentation",
        "Generated synthetic dental images with diffusion models to fight scarce medical data",
    ]),
    ("May 2024 – Oct 2025", "Research Assistant", "IMDEA Networks Institute · Madrid", [
        "SAFE-PFL: encrypts only 10% of parameters with no accuracy loss, at 12.68% overhead",
        "Homomorphic encryption, secure clustering, DP-SGD · follow-up: federated LoRA for LLMs",
    ]),
    ("Apr – Aug 2025", "ML Engineer / AI Researcher", "Canada Prime Jobs · Vancouver", [
        "LLM multi-agent recruitment workflows with Gemini, prompt engineering and RAG",
        "Data collection, evaluation and figures for two AI-recruitment manuscripts",
    ]),
    ("Mar – Oct 2023", "B.Sc. Thesis Researcher", "Shiraz University", [
        "Unsupervised Mamdani fuzzy system fusing VADER, AFINN, TextBlob & SentiWordNet",
        "Up to 83.7% accuracy, ~10% above prior fuzzy systems, with no large-scale training",
    ]),
    ("Jul – Sep 2022", "Web Development Intern", "Asre Andishe · Shiraz", [
        "GIS web app showing XML data on maps with OpenLayers, GeoServer, WFS and WMS",
    ]),
    ("2019 – 2023", "Teaching & Community", "Shiraz University · IEEE WIE · ACM", [
        "TA for 3 terms: Algorithm Design, Data Structures · math tutor at Alvand Institute",
        "Assistant to the president, IEEE Women in Engineering · Hour of Code volunteer",
    ]),
]

PROJECTS = [
    ("typecast", "TYPECAST", "#F472B6", ["Type a word on a 3D antique typewriter; Gemini", "sketches it in pencil and a vision judge scores it."], ["React", "Three.js", "Gemini"]),
    ("aiblogger", "AI Blogger", "#FBBF24", ["Multi-stage agent that researches, plans and", "writes SEO-ready blog posts for any company."], ["Python", "LiteLLM", "RAG"]),
    ("safepfl", "SAFE-PFL", "#A78BFA", ["Secure personalized FL: encrypts only 10% of", "parameters and defends reconstruction attacks."], ["PyTorch", "HE", "DP-SGD"]),
    ("behravan", "BehravanAI", "#FF8FB1", ["Multi-agent assistant that spots mental-health", "concerns and routes to RAG-grounded agents."], ["LangChain", "RAG", "Streamlit"]),
    ("smoothie", "Smoothie", "#5EEAD4", ["AI agent that coaches learners for the", "IELTS speaking test."], ["TypeScript", "AI Agent", "Docker"]),
    ("fuzzy", "Fuzzy Sentiment", "#FB923C", ["Unsupervised Mamdani fuzzy sentiment system —", "up to 83.7% accuracy (AISoft23)."], ["Python", "Fuzzy Logic", "NLP"]),
    ("teeth", "Teeth Segmentation", "#60A5FA", ["SOTA transformer segmentation boosted with", "augmentation & diffusion-generated images."], ["PyTorch", "Vision", "Diffusion"]),
    ("gpt2", "GPT-2 Decipher", "#34D399", ["Inference pipeline for a fine-tuned GPT-2", "that deciphers encrypted text."], ["Python", "PyTorch", "NLP"]),
]

FOOTER_QUOTE = "Always learning, researching, and building."

# ───────────────────────────── STYLE ──────────────────────────────

BG1, BG2, BG3 = "#0D0B1E", "#15103A", "#0A1B2B"
VIOLET, TEAL, PINK, INK, MUTED = "#A78BFA", "#5EEAD4", "#FF8FB1", "#EDEBFF", "#A6A3C7"
SANS = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, 'SF Mono', Menlo, monospace"
MONO_W = 0.61  # approx. advance width of a mono glyph, in em

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
rnd = random.Random(7)


def e(s):
    return escape(s, quote=True)


def write(name, body):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(body)
    print("wrote", name)


def base_defs(w, h):
    return f"""
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{BG1}"/><stop offset=".55" stop-color="{BG2}"/><stop offset="1" stop-color="{BG3}"/>
  </linearGradient>
  <linearGradient id="spring" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">
    <stop offset="0" stop-color="{PINK}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{TEAL}"/>
  </linearGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
    <circle cx="1" cy="1" r="1" fill="#ffffff" opacity=".06"/>
  </pattern>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath>"""


def frame(w, h, inner, extra_defs="", style=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
<defs>{base_defs(w, h)}{extra_defs}</defs>
<style>
  .sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
  {style}
</style>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" fill="url(#dots)"/>
{inner}
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="17.5" stroke="url(#spring)" stroke-opacity=".35"/>
</svg>
"""


PETAL = "M0,0 C4,-7 11,-5 9,2 C7,8 1,7 0,0Z"


def petals(w, h, n, opacity=0.55):
    out = []
    for _ in range(n):
        x = rnd.uniform(0, w)
        drift = rnd.uniform(-120, 120)
        dur = rnd.uniform(10, 18)
        delay = -rnd.uniform(0, dur)
        s = rnd.uniform(0.7, 1.5)
        col = rnd.choice([PINK, PINK, "#FFC2D4", VIOLET])
        spin = rnd.choice([360, -360])
        out.append(f"""  <g opacity="{opacity}">
    <animateTransform attributeName="transform" type="translate" values="{x:.0f},-20; {x+drift/2:.0f},{h/2:.0f}; {x+drift:.0f},{h+20}" dur="{dur:.1f}s" begin="{delay:.1f}s" repeatCount="indefinite"/>
    <path d="{PETAL}" fill="{col}" transform="scale({s:.2f})">
      <animateTransform attributeName="transform" type="rotate" from="0" to="{spin}" dur="{dur/2:.1f}s" begin="{delay:.1f}s" additive="sum" repeatCount="indefinite"/>
    </path>
  </g>""")
    return "\n".join(out)


def typing_clip(cid, x, y, h, text, size, begin, cps=0.045):
    """Clip rect that reveals `text` char by char starting at `begin` (s). Returns (clip svg, end time)."""
    cw = size * MONO_W
    n = len(text)
    dur = max(n * cps, 0.05)
    vals = ";".join(f"{i*cw:.1f}" for i in range(n + 1))
    kt = ";".join(f"{i/(n):.4f}" if n else "0" for i in range(n + 1))
    clip = f"""<clipPath id="{cid}"><rect x="{x}" y="{y}" height="{h}" width="0">
  <animate attributeName="width" values="{vals}" keyTimes="{kt}" calcMode="discrete" begin="{begin:.2f}s" dur="{dur:.2f}s" fill="freeze"/>
</rect></clipPath>"""
    return clip, begin + dur


# ───────────────────────────── HERO ───────────────────────────────

def hero():
    W, H = 1200, 400
    parts, defs = [], []

    # neural network (right side)
    layers_x = [820, 915, 1010, 1105]
    counts = [3, 5, 5, 3]
    nodes = []
    for lx, c in zip(layers_x, counts):
        col = []
        for i in range(c):
            y = 200 + (i - (c - 1) / 2) * 52
            col.append((lx, y))
        nodes.append(col)
    edges = []
    for a, b in zip(nodes, nodes[1:]):
        for p in a:
            for q in b:
                edges.append((p, q))
    parts.append('  <g stroke="#A78BFA" stroke-opacity=".16" stroke-width="1">')
    for (x1, y1), (x2, y2) in edges:
        parts.append(f'    <line x1="{x1}" y1="{y1:.0f}" x2="{x2}" y2="{y2:.0f}"/>')
    parts.append("  </g>")
    for (x1, y1), (x2, y2) in rnd.sample(edges, 18):
        dur = rnd.uniform(1.4, 2.6)
        col = rnd.choice([TEAL, PINK, VIOLET])
        parts.append(f"""  <circle r="2.6" fill="{col}" filter="url(#glow)">
    <animateMotion path="M{x1},{y1:.0f} L{x2},{y2:.0f}" dur="{dur:.1f}s" begin="{-rnd.uniform(0,dur):.1f}s" repeatCount="indefinite"/>
  </circle>""")
    for li, col in enumerate(nodes):
        color = [PINK, VIOLET, VIOLET, TEAL][li]
        for (x, y) in col:
            d = rnd.uniform(1.8, 3.2)
            parts.append(f"""  <circle cx="{x}" cy="{y:.0f}" r="9" fill="{BG1}" stroke="{color}" stroke-width="1.6"/>
  <circle cx="{x}" cy="{y:.0f}" r="3" fill="{color}"><animate attributeName="r" values="2;4.5;2" dur="{d:.1f}s" begin="{-rnd.uniform(0,d):.1f}s" repeatCount="indefinite"/></circle>""")

    parts.append(petals(W, H, 16))

    # left text
    parts.append(f'  <text x="70" y="112" class="mono" font-size="17" fill="{TEAL}">~/hello-world $ <tspan fill="{INK}">whoami</tspan></text>')
    parts.append(f"""  <text x="66" y="182" class="sans" font-size="62" font-weight="800" fill="url(#nameGrad)" letter-spacing="-1">{e(NAME)}</text>""")
    parts.append(f'  <text x="70" y="218" class="sans" font-size="19" fill="{MUTED}" font-style="italic">{e(AKA)}</text>')

    # typing roles (loop)
    size, D = 25, 4.2
    T = D * len(ROLES)
    cw = size * MONO_W
    px = 70 + 2 * cw  # after "> "
    parts.append(f'  <text x="70" y="275" class="mono" font-size="{size}" fill="{PINK}" font-weight="700">&gt;</text>')
    for i, role in enumerate(ROLES):
        n = len(role)
        t0 = i * D
        times, widths = [0.0], [0.0]
        type_dur = n * 0.055
        for k in range(n + 1):
            times.append(t0 + 0.15 + k * 0.055); widths.append(k * cw)
        hold_end = t0 + 0.15 + type_dur + 1.9
        for k in range(n, -1, -1):
            times.append(hold_end + (n - k) * 0.02); widths.append(k * cw)
        times.append(t0 + D); widths.append(0)  # slot over: caret hidden from here
        if t0 + D < T:
            times.append(T); widths.append(0)
        kt = ";".join(f"{min(t/T,1):.4f}" for t in times)
        wv = ";".join(f"{w:.1f}" for w in widths)
        xv = ";".join(f"{px + w:.1f}" for w in widths)
        defs.append(f"""<clipPath id="role{i}"><rect x="{px:.1f}" y="245" height="40" width="0">
  <animate attributeName="width" values="{wv}" keyTimes="{kt}" calcMode="discrete" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>""")
        parts.append(f'  <text x="{px:.1f}" y="275" class="mono" font-size="{size}" fill="{INK}" clip-path="url(#role{i})">{e(role)}</text>')
        # caret follows the active role only while it is on screen
        vis = ";".join("1" if (t0 <= t < t0 + D - 0.01) else "0" for t in times)
        parts.append(f"""  <rect y="253" width="12" height="27" fill="{TEAL}" x="{px:.1f}" opacity="0">
    <animate attributeName="x" values="{xv}" keyTimes="{kt}" calcMode="discrete" dur="{T}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="{vis}" keyTimes="{kt}" calcMode="discrete" dur="{T}s" repeatCount="indefinite"/>
  </rect>""")

    # chips
    x = 70
    for chip in CHIPS:
        w = len(chip) * 8.4 + 44
        parts.append(f"""  <g transform="translate({x:.0f},318)">
    <rect width="{w:.0f}" height="34" rx="17" fill="#ffffff" fill-opacity=".04" stroke="url(#spring)" stroke-opacity=".6"/>
    <circle cx="18" cy="17" r="4" fill="{TEAL}"><animate attributeName="opacity" values="1;.25;1" dur="2.4s" repeatCount="indefinite"/></circle>
    <text x="32" y="22" class="sans" font-size="15" fill="{INK}">{e(chip)}</text>
  </g>""")
        x += w + 12

    extra = "\n" + "\n".join(defs) + f"""
  <linearGradient id="nameGrad" x1="0" y1="0" x2="600" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">
    <stop offset="0" stop-color="{PINK}"/><stop offset=".45" stop-color="{VIOLET}"/><stop offset="1" stop-color="{TEAL}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;600 0;0 0" dur="8s" repeatCount="indefinite"/>
  </linearGradient>"""
    write("hero.svg", frame(W, H, "\n".join(parts), extra))


# ─────────────────────────── TERMINAL ─────────────────────────────

def terminal():
    W, size, lh, top = 1200, 17, 31, 92
    H = top + len(TERMINAL) * lh + 50
    colors = {"w": INK, "m": MUTED, "v": VIOLET, "t": TEAL, "p": PINK}
    parts, defs = [], []
    parts.append(f"""  <rect width="{W}" height="48" fill="#ffffff" fill-opacity=".04"/>
  <circle cx="30" cy="24" r="7" fill="#FF5F57"/><circle cx="54" cy="24" r="7" fill="#FEBC2E"/><circle cx="78" cy="24" r="7" fill="#28C840"/>
  <text x="{W/2}" y="30" text-anchor="middle" class="mono" font-size="14" fill="{MUTED}">bahar@shiraz: ~/about-me</text>""")
    t = 0.6
    prompt = "bahar@shiraz ~ $ "
    pw = len(prompt) * size * MONO_W
    for i, (kind, val) in enumerate(TERMINAL):
        y = top + i * lh
        if kind == "cmd":
            parts.append(f"""  <g opacity="0"><animate attributeName="opacity" to="1" begin="{t:.2f}s" dur=".01s" fill="freeze"/>
    <text x="40" y="{y}" class="mono" font-size="{size}" fill="{TEAL}">{e(prompt)}</text></g>""")
            clip, end = typing_clip(f"c{i}", 40 + pw, y - 20, 28, val, size, t + 0.35, 0.07)
            defs.append(clip)
            parts.append(f'  <text x="{40+pw:.1f}" y="{y}" class="mono" font-size="{size}" fill="{INK}" clip-path="url(#c{i})">{e(val)}</text>')
            t = end + 0.35
        else:
            spans = "".join(f'<tspan fill="{colors[c]}">{e(s)}</tspan>' for s, c in val)
            parts.append(f"""  <text x="40" y="{y}" class="mono" font-size="{size}" opacity="0">{spans}
    <animate attributeName="opacity" to="1" begin="{t:.2f}s" dur=".25s" fill="freeze"/></text>""")
            t += 0.3
    y = top + len(TERMINAL) * lh
    parts.append(f"""  <g opacity="0"><animate attributeName="opacity" to="1" begin="{t:.2f}s" dur=".01s" fill="freeze"/>
    <text x="40" y="{y}" class="mono" font-size="{size}" fill="{TEAL}">{e(prompt)}</text>
    <rect x="{40+pw:.1f}" y="{y-16}" width="10" height="20" fill="{PINK}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite"/></rect></g>""")
    write("about.svg", frame(W, H, "\n".join(parts), "\n" + "\n".join(defs)))


# ─────────────────────────── PASSIONS ─────────────────────────────

def icon(kind, cx, cy, color):
    if kind == "fl":  # server + clients exchanging updates
        s = [f'<circle cx="{cx}" cy="{cy}" r="16" fill="{color}" fill-opacity=".15" stroke="{color}" stroke-width="2"/>',
             f'<path d="M{cx-6},{cy-4}h12M{cx-6},{cy+1}h12M{cx-6},{cy+6}h12" stroke="{color}" stroke-width="2" stroke-linecap="round"/>']
        for k, (dx, dy) in enumerate([(-70, -30), (70, -30), (-70, 34), (70, 34)]):
            x, y = cx + dx, cy + dy
            s.append(f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="{color}" stroke-opacity=".3" stroke-dasharray="3 4"/>')
            s.append(f'<rect x="{x-11}" y="{y-8}" width="22" height="16" rx="3" fill="{BG1}" stroke="{INK}" stroke-opacity=".7"/>')
            s.append(f'<circle r="3" fill="{TEAL}" filter="url(#glow)"><animateMotion path="M{x},{y} L{cx},{cy}" dur="2s" begin="{k*0.5}s" repeatCount="indefinite"/></circle>')
            s.append(f'<circle r="3" fill="{PINK}" filter="url(#glow)" opacity="0"><animateMotion path="M{cx},{cy} L{x},{y}" dur="2s" begin="{k*0.5+1}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" dur="2s" begin="{k*0.5+1}s" repeatCount="indefinite"/></circle>')
        s.append(f'<circle cx="{cx}" cy="{cy}" r="16" stroke="{color}" fill="none"><animate attributeName="r" values="16;30" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2s" repeatCount="indefinite"/></circle>')
        return "\n    ".join(s)
    if kind == "agents":  # three agents passing messages
        pts = [(cx, cy - 38), (cx - 60, cy + 30), (cx + 60, cy + 30)]
        path = f"M{pts[0][0]},{pts[0][1]} L{pts[2][0]},{pts[2][1]} L{pts[1][0]},{pts[1][1]} Z"
        s = [f'<path d="{path}" stroke="{color}" stroke-opacity=".35" stroke-dasharray="4 5"><animate attributeName="stroke-dashoffset" from="0" to="-18" dur="1s" repeatCount="indefinite"/></path>']
        for k, (x, y) in enumerate(pts):
            s.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{BG1}" stroke="{[PINK, VIOLET, TEAL][k]}" stroke-width="2"/>')
            s.append(f'<circle cx="{x-5}" cy="{y-2}" r="2.2" fill="{INK}"/><circle cx="{x+5}" cy="{y-2}" r="2.2" fill="{INK}"/>')
            s.append(f'<path d="M{x-5},{y+6} q5,4 10,0" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
        for k in range(3):
            s.append(f'<circle r="3.4" fill="{[TEAL, PINK, VIOLET][k]}" filter="url(#glow)"><animateMotion path="{path}" dur="4.5s" begin="{-k*1.5}s" repeatCount="indefinite"/></circle>')
        return "\n    ".join(s)
    if kind == "cv":  # image grid + scanning line + segmentation mask
        x0, y0, sz = cx - 50, cy - 45, 100
        s = [f'<rect x="{x0}" y="{y0}" width="{sz}" height="{sz-10}" rx="8" fill="{BG1}" stroke="{color}" stroke-opacity=".6"/>']
        for g in range(1, 5):
            s.append(f'<line x1="{x0+g*20}" y1="{y0}" x2="{x0+g*20}" y2="{y0+sz-10}" stroke="{INK}" stroke-opacity=".06"/>')
            s.append(f'<line x1="{x0}" y1="{y0+g*18}" x2="{x0+sz}" y2="{y0+g*18}" stroke="{INK}" stroke-opacity=".06"/>')
        s.append(f'<path d="M{cx-26},{cy+20} q8,-48 26,-46 q20,2 26,46 q-26,10 -52,0z" fill="{PINK}" fill-opacity=".25" stroke="{PINK}" stroke-width="1.6"><animate attributeName="fill-opacity" values=".05;.35;.05" dur="3s" repeatCount="indefinite"/></path>')
        s.append(f'<rect x="{x0}" y="{y0}" width="{sz}" height="3" fill="{TEAL}" filter="url(#glow)"><animate attributeName="y" values="{y0};{y0+sz-13};{y0}" dur="3s" repeatCount="indefinite"/></rect>')
        for (dx, dy) in [(-62, -52), (62, -52), (-62, 52), (62, 52)]:
            sx, sy = (1 if dx > 0 else -1), (1 if dy > 0 else -1)
            s.append(f'<path d="M{cx+dx-12*sx},{cy+dy} h{12*sx} v{-12*sy}" stroke="{color}" stroke-width="2.5" stroke-linecap="round"/>')
        return "\n    ".join(s)
    # xai: fuzzy membership functions drawing themselves
    base = cy + 40
    s = [f'<line x1="{cx-80}" y1="{base}" x2="{cx+80}" y2="{base}" stroke="{INK}" stroke-opacity=".35"/>']
    for k, (a, b, c, col) in enumerate([(-80, -45, -5, PINK), (-40, 0, 40, VIOLET), (5, 45, 80, TEAL)]):
        d = f"M{cx+a},{base} L{cx+b},{cy-40} L{cx+c},{base}"
        s.append(f'<path d="{d}" stroke="{col}" stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="200" stroke-dashoffset="200"><animate attributeName="stroke-dashoffset" values="200;0;0;200" keyTimes="0;.35;.8;1" dur="4s" begin="{k*0.3}s" repeatCount="indefinite"/></path>')
    s.append(f'<line x1="{cx-60}" y1="{cy-44}" x2="{cx-60}" y2="{base}" stroke="{INK}" stroke-opacity=".7" stroke-dasharray="3 3"><animate attributeName="x1" values="{cx-60};{cx+60};{cx-60}" dur="6s" repeatCount="indefinite"/><animate attributeName="x2" values="{cx-60};{cx+60};{cx-60}" dur="6s" repeatCount="indefinite"/></line>')
    return "\n    ".join(s)


def passions():
    W, H = 1200, 330
    cw, gap, pad = 270, 20, 30
    parts = []
    for i, (kind, title, lines) in enumerate(PASSIONS):
        x = pad + i * (cw + gap)
        color = [VIOLET, PINK, TEAL, "#FBBF24"][i]
        parts.append(f"""  <g class="card" style="animation-delay:{i*0.15}s">
    <rect x="{x}" y="24" width="{cw}" height="282" rx="16" fill="#ffffff" fill-opacity=".035" stroke="{color}" stroke-opacity=".35"/>
    <rect x="{x+24}" y="24" width="60" height="3" rx="1.5" fill="{color}"/>
    {icon(kind, x + cw / 2, 118, color)}
    <text x="{x+24}" y="222" class="sans" font-size="21" font-weight="700" fill="{INK}">{e(title)}</text>""")
        for k, ln in enumerate(lines):
            parts.append(f'    <text x="{x+24}" y="{250+k*21}" class="sans" font-size="14.5" fill="{MUTED}">{e(ln)}</text>')
        parts.append("  </g>")
    style = ".card{opacity:0;animation:rise .8s ease-out forwards} @keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}"
    write("passions.svg", frame(W, H, "\n".join(parts), style=style))


# ─────────────────────────── TIMELINE ─────────────────────────────

def timeline():
    W, top, lx = 1200, 40, 262
    rows = [66 + 25 * len(b) for *_, b in TIMELINE]  # card height grows with bullet count
    ys = [top + sum(r + 16 for r in rows[:i]) for i in range(len(rows))]
    H = ys[-1] + rows[-1] + 30
    parts = [f"""  <line x1="{lx}" y1="{top}" x2="{lx}" y2="{H-30}" stroke="url(#vline)" stroke-width="3" stroke-linecap="round" stroke-dasharray="{H}" stroke-dashoffset="{H}">
    <animate attributeName="stroke-dashoffset" to="0" dur="2s" fill="freeze"/></line>"""]
    for i, (date, role, org, bullets) in enumerate(TIMELINE):
        y = ys[i]
        color = [PINK, VIOLET, TEAL, "#FBBF24"][i % 4]
        d = 0.3 + i * 0.3
        parts.append(f"""  <g class="item" style="animation-delay:{d:.2f}s">
    <text x="{lx-30}" y="{y+26}" text-anchor="end" class="mono" font-size="15" font-weight="700" fill="{color}">{e(date)}</text>
    <circle cx="{lx}" cy="{y+20}" r="9" fill="{BG1}" stroke="{color}" stroke-width="3"/>
    <circle cx="{lx}" cy="{y+20}" r="9" stroke="{color}" fill="none"><animate attributeName="r" values="9;20" dur="2.2s" begin="{d:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0" dur="2.2s" begin="{d:.2f}s" repeatCount="indefinite"/></circle>
    <rect x="{lx+30}" y="{y-4}" width="{W-lx-60}" height="{rows[i]}" rx="14" fill="#ffffff" fill-opacity=".035" stroke="{color}" stroke-opacity=".25"/>
    <text x="{lx+54}" y="{y+26}" class="sans" font-size="20" font-weight="700" fill="{INK}">{e(role)} <tspan fill="{color}" font-weight="600" font-size="16">  @ {e(org)}</tspan></text>""")
        for k, b in enumerate(bullets):
            parts.append(f'    <text x="{lx+54}" y="{y+56+k*25}" class="sans" font-size="15" fill="{MUTED}"><tspan fill="{color}">▹ </tspan>{e(b)}</text>')
        parts.append("  </g>")
    extra = f"""
  <linearGradient id="vline" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PINK}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{TEAL}"/></linearGradient>"""
    style = ".item{opacity:0;animation:slide .7s ease-out forwards} @keyframes slide{from{opacity:0;transform:translateX(24px)}to{opacity:1;transform:none}}"
    write("experience.svg", frame(W, H, "\n".join(parts), extra, style))


# ─────────────────────────── PROJECTS ─────────────────────────────

def project_card(slug, title, color, desc, tags):
    W, H = 590, 200
    tag_svg, x = [], 28
    for t in tags:
        w = len(t) * 7.6 + 24
        tag_svg.append(f'<rect x="{x}" y="150" width="{w:.0f}" height="28" rx="14" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".45"/><text x="{x+12}" y="169" class="mono" font-size="13" fill="{color}">{e(t)}</text>')
        x += w + 8
    inner = f"""  <rect width="6" height="{H}" fill="{color}"/>
  <circle cx="{W-60}" cy="60" r="70" fill="{color}" opacity=".08"><animate attributeName="r" values="60;80;60" dur="5s" repeatCount="indefinite"/></circle>
  <g transform="translate({W-60},60)">
    <circle r="22" stroke="{color}" stroke-opacity=".35" stroke-dasharray="3 5"/>
    <g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/><circle cx="22" r="4" fill="{color}" filter="url(#glow)"/></g>
    <path d="M-6,6 L6,-6 M-2,-6 H6 V2" stroke="{INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <text x="28" y="54" class="sans" font-size="27" font-weight="800" fill="{INK}">{e(title)}</text>
  <text x="28" y="92" class="sans" font-size="15.5" fill="{MUTED}">{e(desc[0])}</text>
  <text x="28" y="115" class="sans" font-size="15.5" fill="{MUTED}">{e(desc[1])}</text>
  {''.join(tag_svg)}"""
    write(f"project-{slug}.svg", frame(W, H, inner))


# ─────────────────────────── DIVIDER / FOOTER ─────────────────────

def divider():
    W, H = 1200, 24
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">
<defs>
  <linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{PINK}" stop-opacity="0"/><stop offset=".2" stop-color="{PINK}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset=".8" stop-color="{TEAL}"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></linearGradient>
  <filter id="g" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<rect x="0" y="11" width="{W}" height="2" fill="url(#l)" opacity=".55"/>
<g><animateTransform attributeName="transform" type="translate" values="-80 0;{W} 0" dur="5s" repeatCount="indefinite"/>
  <rect y="9" width="80" height="6" rx="3" fill="{INK}" filter="url(#g)" opacity=".8"/></g>
<path d="{PETAL}" fill="{PINK}" transform="translate({W/2-5},8) scale(.9)"/>
</svg>
"""
    write("divider.svg", svg)


def footer():
    W, H = 1200, 170
    waves = []
    for k, (col, op, dur, amp) in enumerate([(VIOLET, .25, 9, 14), (PINK, .22, 7, 10), (TEAL, .2, 11, 12)]):
        y = 110 + k * 12
        d1 = f"M0,{y} C300,{y-amp} 300,{y+amp} 600,{y} C900,{y-amp} 900,{y+amp} 1200,{y} V{H} H0Z"
        d2 = f"M0,{y} C300,{y+amp} 300,{y-amp} 600,{y} C900,{y+amp} 900,{y-amp} 1200,{y} V{H} H0Z"
        waves.append(f'<path d="{d1}" fill="{col}" fill-opacity="{op}"><animate attributeName="d" values="{d1};{d2};{d1}" dur="{dur}s" repeatCount="indefinite"/></path>')
    inner = petals(W, H, 10, 0.5) + "\n  " + "\n  ".join(waves) + f"""
  <text x="{W/2}" y="70" text-anchor="middle" class="sans" font-size="24" font-weight="600" fill="url(#spring)">✦ {e(FOOTER_QUOTE)} ✦</text>"""
    write("footer.svg", frame(W, H, inner))


if __name__ == "__main__":
    hero()
    terminal()
    passions()
    timeline()
    for p in PROJECTS:
        project_card(*p)
    divider()
    footer()
