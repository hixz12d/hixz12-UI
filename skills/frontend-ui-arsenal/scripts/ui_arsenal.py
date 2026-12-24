#!/usr/bin/env python3
"""
frontend-ui-arsenal CLI helper (Zero external dependencies, Python 3.8+)

Subcommands:
  catalog [query] [--category N]     Search 75+ curated AI/UI websites offline
  design-md [brand|--list] [--full]  List or live-fetch big-tech DESIGN.md specs (VoltAgent/awesome-design-md)
  component <source> [slug|--list]   Live-fetch component list or source code from shadcn/MagicUI/Aceternity/MotionPrimitives/AnimateUI/Coss
  svgl <query> [--raw]               Live-search official vector brand/tech SVG logos via api.svgl.app
  recipe [slug|--list]               Print zero-dependency 60fps CSS/HTML/SVG blueprints
"""

import argparse
import io
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# Ensure UTF-8 stdout on Windows terminals
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
else:
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

SKILL_ROOT = Path(__file__).resolve().parent.parent
UA_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) FrontendUIArsenal/1.0",
    "Accept": "application/json, text/plain, */*",
}

CATALOG = [
    # Category 1: AI-Native Specs & Machine Context
    {"cat": 1, "name": "Awesome DESIGN.md (VoltAgent / getdesign.md)", "url": "https://getdesign.md", "tags": "design.md tokens stripe linear claude vercel raycast apple cursor", "ai": "CLI `design-md <brand>` or `npx getdesign@latest add <slug>`"},
    {"cat": 1, "name": "DesignMD URL Extractor", "url": "https://designmd.app", "tags": "extract scrape url design.md tokens reverse-engineer", "ai": "Extract DESIGN.md from any live reference website URL"},
    {"cat": 1, "name": "Google Stitch", "url": "https://stitch.withgoogle.com", "tags": "google multi-screen prototype design.md mcp tokens", "ai": "Generate multi-page UI + export DESIGN.md / bridge via MCP"},
    {"cat": 1, "name": "A1 Gallery", "url": "https://www.a1.gallery", "tags": "gallery measured tokens layout mcp inspiration", "ai": "Connect A1 Gallery MCP for measured real-world layout specs"},
    {"cat": 1, "name": "llms.txt UI Docs Matrix", "url": "https://ui.shadcn.com/llms.txt", "tags": "llms.txt docs shadcn magicui coss nuxt heroui ark bits-ui", "ai": "Fetch `/llms.txt` directly to avoid hallucinating outdated props"},

    # Category 2: Copy-Paste Component Registries
    {"cat": 2, "name": "shadcn/ui & Official AI Elements", "url": "https://ui.shadcn.com", "tags": "shadcn radix tailwind components ai-elements chat mcp", "ai": "`npx shadcn@latest mcp` or `component shadcn --list`"},
    {"cat": 2, "name": "21st.dev (Community Registry & MCP)", "url": "https://21st.dev", "tags": "marketplace hero bento pricing cards animations mcp shaders", "ai": "`npx -y @21st-dev/cli@latest setup` for interactive MCP search"},
    {"cat": 2, "name": "Magic UI", "url": "https://magicui.design", "tags": "landing bento animated-beam border-beam marquee safari-mockup", "ai": "CLI `component magicui <slug>` fetches full registry JSON source"},
    {"cat": 2, "name": "Aceternity UI", "url": "https://ui.aceternity.com", "tags": "3d-card spotlight aurora lamp hero-parallax macbook-scroll", "ai": "CLI `component aceternity <slug>` fetches `/registry/<slug>.json`"},
    {"cat": 2, "name": "Cult UI", "url": "https://www.cult-ui.com", "tags": "fluted-glass apple-mockup dynamic-island ai-sdk blocks", "ai": "MIT open-source shadcn-compatible components"},
    {"cat": 2, "name": "Motion Primitives", "url": "https://motion-primitives.com", "tags": "micro-interactions tabs morphing-dialog progressive-blur accessible", "ai": "CLI `component motion-primitives <slug>` fetches `/c/<slug>.json`"},
    {"cat": 2, "name": "Animate UI", "url": "https://animate-ui.com", "tags": "animated radix base-ui react-aria fluid motion primitives", "ai": "CLI `component animate-ui <slug>` fetches `/r/<slug>.json`"},
    {"cat": 2, "name": "Coss UI (by Cal.com)", "url": "https://coss.com/ui", "tags": "base-ui tailwind clean saas forms dark-mode accessible", "ai": "CLI `component coss --list` reads `coss.com/ui/llms.txt`"},
    {"cat": 2, "name": "Origin UI", "url": "https://originui.com", "tags": "inputs selects forms buttons checkboxes variants micro-states", "ai": "Copy-paste Tailwind + React form primitives"},
    {"cat": 2, "name": "React Bits", "url": "https://reactbits.dev", "tags": "text-animations split-text blur-text background-studio shaders", "ai": "Copy-paste animated typography & Background Studio presets"},
    {"cat": 2, "name": "Fancy Components", "url": "https://www.fancycomponents.dev", "tags": "creative editorial micro-interactions playful motion", "ai": "Copy-paste or shadcn CLI install"},
    {"cat": 2, "name": "Skiper UI", "url": "https://skiper-ui.com", "tags": "uncommon editorial image-reveal dynamic-island hover-cards", "ai": "shadcn registry unique landing components"},
    {"cat": 2, "name": "Smooth UI", "url": "https://smoothui.dev", "tags": "buttery micro-interactions ai-blocks cards transitions", "ai": "`@smoothui` shadcn registry namespace"},
    {"cat": 2, "name": "Kibo UI", "url": "https://www.kibo-ui.com", "tags": "enterprise kanban gantt data-table rich-text dashboard", "ai": "Composable heavy SaaS stateful components"},
    {"cat": 2, "name": "Kokonut UI", "url": "https://kokonutui.com", "tags": "ai-chat agent-ui llm-input sidebar modern cards", "ai": "shadcn CLI compatible AI app components"},
    {"cat": 2, "name": "Evil Charts", "url": "https://evilcharts.com", "tags": "charts analytics dashboard recharts animated shadcn", "ai": "Copy-paste sleek animated dashboard charts"},
    {"cat": 2, "name": "Tremor", "url": "https://www.tremor.so", "tags": "kpi charts dashboard data-visualization react tailwind", "ai": "Copy-paste enterprise analytics primitives"},
    {"cat": 2, "name": "Uiverse", "url": "https://uiverse.io", "tags": "pure-css html tailwind buttons toggles loaders cards zero-js", "ai": "Framework-free pure HTML/CSS/Tailwind micro-elements"},

    # Category 3: Shaders, Backgrounds & SVG Textures
    {"cat": 3, "name": "Paper Shaders", "url": "https://shaders.paper.design", "tags": "webgl fragment-shader water caustics mesh-gradient grain lightweight", "ai": "`@paper-design/shaders` or port 60-line vanilla WebGL shader"},
    {"cat": 3, "name": "Unicorn Studio", "url": "https://www.unicorn.studio", "tags": "webgl lighting parallax fluid interactive background", "ai": "Visual WebGL lighting studio & shader composition reference"},
    {"cat": 3, "name": "ShaderGradient", "url": "https://www.shadergradient.co", "tags": "3d liquid silk mesh-gradient react figma", "ai": "`@shadergradient/react` (cap FPS & viewport-pause for laptops)"},
    {"cat": 3, "name": "ibelick Backgrounds & UI", "url": "https://bg.ibelick.com", "tags": "zero-js tailwind css grid dot-matrix radial-glow dark-mode", "ai": "60fps pure CSS/Tailwind background one-liners"},
    {"cat": 3, "name": "fffuel SVG Generators", "url": "https://fffuel.co", "tags": "svg noise grain waves blobs contours gradients vector zero-js", "ai": "50+ pure inline SVG texture/wave/noise generators"},
    {"cat": 3, "name": "Haikei & PatternCraft", "url": "https://haikei.app", "tags": "svg waves layered-peaks organic section-dividers patterns", "ai": "Organic SVG section dividers & seamless background patterns"},

    # Category 4: Section-by-Section Galleries & Product Flows
    {"cat": 4, "name": "Unsection", "url": "https://www.unsection.com", "tags": "sections hero feature pricing faq testimonial footer modular", "ai": "Lookup real website anatomy broken down section-by-section"},
    {"cat": 4, "name": "Supahero", "url": "https://www.supahero.io", "tags": "hero above-the-fold headline cta composition conversion", "ai": "Curated top-converting SaaS & studio hero sections"},
    {"cat": 4, "name": "BentoGrids", "url": "https://bentogrids.com", "tags": "bento asymmetrical grid cards apple stripe showcase", "ai": "Reference 12-column asymmetrical Bento spans & micro-UI"},
    {"cat": 4, "name": "Navbar Gallery & Footer.design", "url": "https://www.navbar.gallery", "tags": "navbar sticky floating-pill mega-menu footer layout", "ai": "Specialized navigation & footer architecture patterns"},
    {"cat": 4, "name": "Component.gallery", "url": "https://component.gallery", "tags": "design-systems specs naming anatomyprimer polaris", "ai": "Cross-company component anatomy & naming encyclopedia"},
    {"cat": 4, "name": "Godly", "url": "https://godly.website", "tags": "awwwards motion typography interactive craft cutting-edge", "ai": "Benchmark for top-1% creative web direction & motion"},
    {"cat": 4, "name": "SaaSpo & Lapa Ninja", "url": "https://saaspo.com", "tags": "saas landing-page conversion pricing structure marketing", "ai": "High-converting real-world SaaS homepage structures"},
    {"cat": 4, "name": "Dark Mode Design", "url": "https://www.darkmodedesign.com", "tags": "dark-mode elevation hairline top-shine contrast", "ai": "Study non-muddy dark surface hierarchies & lighting"},
    {"cat": 4, "name": "Mobbin & Refero", "url": "https://mobbin.com", "tags": "product-flows onboarding checkout empty-state dashboard refero", "ai": "Real production app/web user journeys & edge-case states"},
    {"cat": 4, "name": "MasterGo AI / Pixso / 即时设计 / 花瓣", "url": "https://mastergo.com", "tags": "chinese domestic ui mobile mini-program collaboration", "ai": "Chinese domestic product UX conventions & visual moodboards"},

    # Category 5: AI Visual Canvases & Code Workbenches
    {"cat": 5, "name": "v0 (by Vercel)", "url": "https://v0.app", "tags": "ai-generator react tailwind shadcn rapid-prototyping", "ai": "Scaffold complex shadcn blocks then refine locally"},
    {"cat": 5, "name": "Aura (by Meng To)", "url": "https://aura.build", "tags": "cinematic landing-page motion html tailwind design.md", "ai": "High-aesthetic landing drafts & live URL -> DESIGN.md"},
    {"cat": 5, "name": "Superdesign", "url": "https://www.superdesign.dev", "tags": "open-source ide-agent infinite-canvas variations cursor claude", "ai": "Parallel UI variations directly inside local IDE repo"},
    {"cat": 5, "name": "Onlook", "url": "https://onlook.com", "tags": "visual-editor live-react bidirectional-code git", "ai": "Visually tweak running local React DOM -> writes clean source"},
    {"cat": 5, "name": "MagicPath & Same.dev", "url": "https://www.magicpath.ai", "tags": "multi-agent infinite-canvas url-clone prototype", "ai": "Multi-agent canvas exploration & pixel-accurate URL replication"},

    # Category 6: Typography, OKLCH Color, Vector Icons & Motion
    {"cat": 6, "name": "Fontshare (ITF Free Commercial Fonts)", "url": "https://www.fontshare.com", "tags": "fonts satoshi general-sans cabinet-grotesk clash-display free", "ai": "Replace overused Inter with free commercial studio fonts"},
    {"cat": 6, "name": "Uncut.wtf", "url": "https://uncut.wtf", "tags": "open-source fonts display serif monospace contemporary ofl", "ai": "Self-hostable `.woff2` distinctive open-source typefaces"},
    {"cat": 6, "name": "Utopia Fluid Type & Space", "url": "https://utopia.fyi", "tags": "fluid responsive clamp typography spacing calculator", "ai": "Generate media-query-free CSS `clamp()` type & space scales"},
    {"cat": 6, "name": "OKLCH Picker & Radix Colors", "url": "https://oklch.com", "tags": "oklch color-science radix-colors apca contrast 12-step", "ai": "Perceptually uniform palettes & 12-step light/dark semantic scales"},
    {"cat": 6, "name": "SVGL (Official Brand Vector Logos API)", "url": "https://svgl.app", "tags": "svg brand-logos tech-icons api light-dark vector", "ai": "CLI `svgl <brand> --raw` fetches exact official SVG markup"},
    {"cat": 6, "name": "Icônes / Phosphor / Lucide / Tabler", "url": "https://icones.js.org", "tags": "icons svg lucide phosphor tabler stroke consistent", "ai": "Unified stroke-width UI icons (never use emojis as UI icons)"},
    {"cat": 6, "name": "Animations.dev & Easings.net", "url": "https://animations.dev", "tags": "easing cubic-bezier spring micro-interactions polish", "ai": "Use fast-out `cubic-bezier(0.16, 1, 0.3, 1)` at 160-260ms"},

    # Category 7: AI Guardrails, MCP Bridges & Companion Skills
    {"cat": 7, "name": "ui-ux-pro-max + Impeccable + Taste Skill", "url": "https://impeccable.style", "tags": "skills audit anti-slop guardrails playwright qa", "ai": "Pair local `ui-ux-pro-max` rules + Playwright 1440px/360px QA"},
]

CATEGORY_NAMES = {
    1: "1. AI 原生设计规范与机器可读库 (DESIGN.md / llms.txt)",
    2: "2. 源码直拷型组件与微交互注册表 (shadcn Registry 生态)",
    3: "3. 光影着色器 (Shaders)、噪点纹理与轻量背景生成器",
    4: "4. 按区块拆解的真实网页与产品流程灵感画廊",
    5: "5. AI 视觉画布、双向源码编辑与原型工作台",
    6: "6. 字体排版、OKLCH 色彩科学、正版品牌 SVG 与缓动曲线",
    7: "7. AI 审美护栏生态 (MCP 服务器与配套 Skills)",
}


def http_get(url: str, timeout: int = 10) -> str:
    req = urllib.request.Request(url, headers=UA_HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def cmd_catalog(args: argparse.Namespace) -> int:
    q = (args.query or "").strip().lower()
    terms = [t for t in q.split() if t]
    matches = []
    for item in CATALOG:
        if args.category and item["cat"] != args.category:
            continue
        hay = f"{item['name']} {item['url']} {item['tags']} {item['ai']}".lower()
        if all(t in hay for t in terms):
            matches.append(item)

    if not matches:
        print(f"No catalog entries matched query='{args.query}' category={args.category}.")
        return 1

    grouped = {}
    for m in matches:
        grouped.setdefault(m["cat"], []).append(m)

    for cat_id in sorted(grouped):
        print(f"\n=== {CATEGORY_NAMES[cat_id]} ===")
        for m in grouped[cat_id]:
            print(f"• {m['name']}  ({m['url']})")
            print(f"  AI 调用: {m['ai']}")
    print(f"\nMatched {len(matches)} resources. Deep manual: {SKILL_ROOT / 'references' / 'directory-7-categories.md'}")
    return 0


def list_design_md_brands() -> list:
    url = "https://api.github.com/repos/VoltAgent/awesome-design-md/contents/design-md"
    data = json.loads(http_get(url))
    return sorted(x["name"] for x in data if x.get("type") == "dir")


def fetch_design_md(brand: str) -> str:
    return http_get(
        f"https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/{urllib.parse.quote(brand)}/DESIGN.md"
    )


def resolve_design_md_brand(brand: str) -> str:
    """Map a short name to its dotted slug (linear -> linear.app); return "" if not exactly one match."""
    try:
        matches = [b for b in list_design_md_brands() if b.lower().split(".")[0] == brand]
    except (urllib.error.URLError, ValueError):
        return ""
    return matches[0] if len(matches) == 1 else ""


def cmd_design_md(args: argparse.Namespace) -> int:
    if args.list or not args.brand:
        brands = list_design_md_brands()
        q = (args.brand or "").strip().lower()
        if q:
            brands = [b for b in brands if q in b.lower()]
        print(f"Available DESIGN.md brands ({len(brands)}):")
        for i in range(0, len(brands), 6):
            print("  " + ", ".join(brands[i : i + 6]))
        print("\nFetch one: python scripts/ui_arsenal.py design-md stripe [--full] [--save ./DESIGN.reference.md]")
        return 0

    brand = args.brand.strip().lower()
    try:
        content = fetch_design_md(brand)
    except urllib.error.HTTPError as exc:
        resolved = resolve_design_md_brand(brand) if exc.code == 404 else ""
        if not resolved or resolved == brand:
            print(f"Brand '{brand}' not found ({exc}). Run with --list to see valid slugs.", file=sys.stderr)
            return 1
        print(f"Brand '{brand}' resolved to '{resolved}'.", file=sys.stderr)
        brand = resolved
        content = fetch_design_md(brand)

    if args.save:
        out_path = Path(args.save).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")
        print(f"Saved {len(content)} chars of {brand} DESIGN.md -> {out_path}")
        return 0

    lines = content.splitlines()
    limit = len(lines) if args.full else min(120, len(lines))
    print("\n".join(lines[:limit]))
    if not args.full and len(lines) > limit:
        print(f"\n... [Showing {limit}/{len(lines)} lines. Pass --full or --save <path> for complete DESIGN.md]")
    return 0


REGISTRY_CONFIG = {
    "magicui": {
        "list_url": "https://magicui.design/llms.txt",
        "list_type": "llms_txt",
        "item_url": "https://magicui.design/r/{slug}.json",
    },
    "aceternity": {
        "list_url": None,
        "list_type": "curated",
        "curated": [
            "3d-card", "aurora-background", "background-beams", "bento-grid",
            "card-hover-effect", "card-spotlight", "container-scroll-animation",
            "floating-dock", "floating-navbar", "focus-cards", "glowing-effect",
            "hero-highlight", "hero-parallax", "infinite-moving-cards", "lamp",
            "macbook-scroll", "moving-border", "sparkles", "spotlight", "timeline",
            "tracing-beam", "wobble-card",
        ],
        "item_url": "https://ui.aceternity.com/registry/{slug}.json",
    },
    "motion-primitives": {
        "list_url": "https://motion-primitives.com/c/registry.json",
        "list_type": "registry_json",
        "item_url": "https://motion-primitives.com/c/{slug}.json",
    },
    "animate-ui": {
        "list_url": "https://animate-ui.com/r/registry.json",
        "list_type": "registry_json",
        "item_url": "https://animate-ui.com/r/{slug}.json",
    },
    "shadcn": {
        "list_url": "https://ui.shadcn.com/r/index.json",
        "list_type": "index_array",
        "item_url": "https://ui.shadcn.com/llms.txt",
    },
    "coss": {
        "list_url": "https://coss.com/ui/llms.txt",
        "list_type": "llms_txt",
        "item_url": None,
    },
}


def cmd_component(args: argparse.Namespace) -> int:
    src = args.source.lower()
    cfg = REGISTRY_CONFIG[src]

    if args.list or not args.slug:
        ltype = cfg["list_type"]
        if ltype == "curated":
            print(f"Popular {src} registry slugs (fetch via `component {src} <slug>`):")
            for s in cfg["curated"]:
                print(f"  - {s}")
            return 0
        raw = http_get(cfg["list_url"])
        if ltype == "llms_txt":
            lines = raw.splitlines()
            print("\n".join(lines[:100]))
            if len(lines) > 100:
                print(f"\n... [{len(lines)} lines total at {cfg['list_url']}]")
        elif ltype == "registry_json":
            items = json.loads(raw).get("items", [])
            for it in items[:80]:
                print(f"  - {it.get('name')}: {it.get('title', '')} {it.get('description', '')[:70]}")
            print(f"\nTotal items: {len(items)}")
        elif ltype == "index_array":
            items = json.loads(raw)
            names = [x.get("name") for x in items if x.get("name")]
            for i in range(0, len(names), 6):
                print("  " + ", ".join(names[i : i + 6]))
        return 0

    if not cfg["item_url"] or src == "shadcn":
        print(f"For {src}, inspect `--list` or `{cfg['list_url']}` / `npx shadcn@latest add {args.slug}`.")
        return 0

    url = cfg["item_url"].format(slug=urllib.parse.quote(args.slug.strip()))
    try:
        data = json.loads(http_get(url))
    except Exception as exc:
        print(f"Failed to fetch {url}: {exc}", file=sys.stderr)
        return 1

    print(f"# Component: {data.get('name')} ({src})")
    if data.get("description"):
        print(f"Description: {data['description']}")
    if data.get("dependencies"):
        print(f"Dependencies: {', '.join(data['dependencies'])}")
    for f in data.get("files", []):
        print(f"\n--- File: {f.get('path') or f.get('target') or 'component.tsx'} ---")
        content = f.get("content", "")
        print(content if args.full else "\n".join(content.splitlines()[:140]))
        if not args.full and len(content.splitlines()) > 140:
            print("\n... [Truncated at 140 lines; pass --full for entire source]")
    return 0


def svgl_match_rank(title: str, query: str) -> int:
    """Lower is closer: exact title, then first word (Node.js for node), then prefix, then anything else."""
    title, query = title.strip().lower(), query.strip().lower()
    if title == query:
        return 0
    if re.split(r"[^\w]+", title)[0] == query:
        return 1
    return 2 if title.startswith(query) else 3


def cmd_svgl(args: argparse.Namespace) -> int:
    q = urllib.parse.quote(args.query.strip())
    url = f"https://api.svgl.app?search={q}"
    try:
        items = json.loads(http_get(url))
    except urllib.error.HTTPError as exc:
        if exc.code != 404:
            raise
        items = []  # The API answers 404 when nothing matches
    if not items:
        print(f"No SVGL logos matched '{args.query}'.")
        return 1

    # The API returns substring hits in arbitrary order (github -> GitHub Copilot first), so put the closest title on top.
    # Equally close titles: shortest first, so claude -> Claude AI rather than Claude Code.
    items.sort(key=lambda it: (svgl_match_rank(it.get("title") or "", args.query), len(it.get("title") or "")))

    for it in items[:8]:
        route = it.get("route")
        print(f"• {it.get('title')} [{it.get('category')}]")
        if isinstance(route, dict):
            for k, v in route.items():
                print(f"  {k}: {v}")
        else:
            print(f"  svg: {route}")

    if args.raw:
        top = items[0].get("route")
        svg_url = top.get("light") if isinstance(top, dict) else top
        if svg_url:
            print(f"\n--- Raw SVG ({svg_url}) ---")
            print(http_get(svg_url))
    return 0


RECIPE_MAP = {
    "stripe-card": "配方 1：Stripe 级浅色空气感卡片",
    "linear-dark": "配方 2：Linear / Raycast 级深色表面阶梯",
    "optical-rim": "配方 3：零重绘静态光学流光边",
    "browser-mockup": "配方 4：Browser Mockup",
    "animated-beam": "配方 5：Animated Beam",
    "bento-grid": "配方 6：12 列不对称 Bento Grid",
    "triple-font": "配方 7：Claude / Editorial 级「三体混排系统",
    "floating-nav": "配方 8：悬浮毛玻璃胶囊顶栏",
}


def cmd_recipe(args: argparse.Namespace) -> int:
    manual = (SKILL_ROOT / "references" / "craft-recipes-60fps.md").read_text(encoding="utf-8")
    if args.list or not args.slug:
        print("Available zero-dependency 60fps UI recipes:")
        for slug, heading in RECIPE_MAP.items():
            print(f"  - {slug:<16} ({heading})")
        return 0

    slug = args.slug.strip().lower()
    marker = RECIPE_MAP.get(slug)
    if not marker:
        print(f"Unknown recipe '{slug}'. Use --list.", file=sys.stderr)
        return 1

    sections = re.split(r"\n(?=### 配方 \d+：)", manual)
    for sec in sections:
        if marker in sec:
            print(sec.strip())
            return 0
    print(manual)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Frontend UI Arsenal CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_cat = sub.add_parser("catalog", help="Search curated UI/AI websites offline")
    p_cat.add_argument("query", nargs="?", default="", help="Keyword filter (e.g. bento, shader, font, dark)")
    p_cat.add_argument("--category", "-c", type=int, choices=list( range(1, 8) ), help="Filter by category 1..7")
    p_cat.set_defaults(func=cmd_catalog)

    p_dm = sub.add_parser("design-md", help="List or fetch big-tech DESIGN.md specs")
    p_dm.add_argument("brand", nargs="?", default="", help="Brand slug (e.g. stripe, linear, anthropic, vercel, raycast)")
    p_dm.add_argument("--list", "-l", action="store_true", help="List available brand slugs")
    p_dm.add_argument("--full", action="store_true", help="Print entire DESIGN.md without truncation")
    p_dm.add_argument("--save", help="Save DESIGN.md to file path")
    p_dm.set_defaults(func=cmd_design_md)

    p_comp = sub.add_parser("component", help="Fetch live component list or source code from registries")
    p_comp.add_argument("source", choices=list(REGISTRY_CONFIG.keys()))
    p_comp.add_argument("slug", nargs="?", default="", help="Component slug (e.g. animated-beam, 3d-card)")
    p_comp.add_argument("--list", "-l", action="store_true", help="List available components")
    p_comp.add_argument("--full", action="store_true", help="Print full component source without truncation")
    p_comp.set_defaults(func=cmd_component)

    p_svg = sub.add_parser("svgl", help="Search official brand SVG logos via api.svgl.app")
    p_svg.add_argument("query", help="Brand/tech name (e.g. astro, github, openai, stripe)")
    p_svg.add_argument("--raw", action="store_true", help="Download and print raw <svg> markup of top match")
    p_svg.set_defaults(func=cmd_svgl)

    p_rec = sub.add_parser("recipe", help="Print 60fps zero-dependency CSS/HTML/SVG UI recipes")
    p_rec.add_argument("slug", nargs="?", default="", help="Recipe slug (e.g. stripe-card, browser-mockup, animated-beam)")
    p_rec.add_argument("--list", "-l", action="store_true", help="List available recipes")
    p_rec.set_defaults(func=cmd_recipe)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
