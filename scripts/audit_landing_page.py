#!/usr/bin/env python3
"""
Audit a landing page against the local-business-landing-page design contract.

Usage:
    python audit_landing_page.py <file-or-directory> [--strict] [--quiet]

Exit codes:
    0  no errors (warnings may exist, or --strict was not set)
    1  at least one ERROR, or at least one WARN with --strict

The script catches mechanical violations only. It cannot tell you whether the
design is good, whether the photos are real, or whether the testimonials were
invented. Review those yourself.

Standard library only. No dependencies.
"""

import argparse
import colorsys
import os
import re
import sys

SCANNED_EXTENSIONS = {
    ".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx",
    ".vue", ".svelte", ".astro", ".php",
}
MARKUP_EXTENSIONS = (".html", ".htm", ".php", ".astro", ".jsx", ".tsx", ".vue", ".svelte")
SKIP_DIRS = {"node_modules", ".git", ".next", "dist", "build", "vendor", ".venv"}

ERROR = "ERROR"
WARN = "WARN"

# (id, severity, compiled pattern, message)
RULES = [
    # --- copy -------------------------------------------------------------
    ("em-dash", ERROR, re.compile("\u2014"),
     "Em dash in content. Use a period, comma, colon or parentheses."),
    ("it-is-not-x", ERROR, re.compile(
        r"\b(?:it['\u2019]?s|it is)\s+not\s+[^.,;!?<>]{1,60}[,.]?\s*(?:it['\u2019]?s|it is)\b", re.I),
     "\"It's not X, it's Y\" construction. State what the thing is."),
    ("nao-e-x-e-y", ERROR, re.compile(
        r"\bn[a\u00e3]o\s+\u00e9\s+[^.,;!?<>]{1,60},\s*\u00e9\b", re.I),
     "\"Nao e X, e Y\" construction. State what the thing is."),
    ("filler-verbs", WARN, re.compile(
        r"\b(unlock|elevate|seamless(ly)?|revolutionize|transform your|journey|"
        r"unleash|desbloqueie|revolucion(e|ar)|jornada)\b", re.I),
     "Marketing filler. Replace with a specific, verifiable statement."),

    # --- icons and ornament ----------------------------------------------
    ("lucide", ERROR, re.compile(r"lucide", re.I),
     "Lucide icons. Draw the few icons this page needs, or use none."),
    ("emoji", ERROR, re.compile(
        "[\U0001F000-\U0001FAFF\u2600-\u2610\u2612-\u2704\u2706-\u2712"
        "\u2716-\u2727\u2729-\u27BF\u2B00-\u2BFF\uFE0F]"),
     "Emoji in the interface. Use words."),
    ("sparkle-glyph", ERROR, re.compile(r"[\u2728\u2B50]"),
     "Sparkle ornament. Reads as AI generated and means nothing to the business."),
    ("sparkle-icon", WARN, re.compile(r"\bSparkles?\b|sparkle-|icon-sparkle", re.I),
     "Sparkle icon. Only acceptable if the word is real copy for this business."),
    ("checkmark-bullet", ERROR, re.compile("[\u2713\u2714\u2705\u2611\u2718]"),
     "Checkmark bullet. Use a plain list or spacing."),
    ("checkmark-icon-in-list", WARN, re.compile(
        r"<li[^>]*>\s*(<svg|<i[^>]*class=\"[^\"]*check)", re.I),
     "Check icon inside a list item. Remove the ornament."),

    # --- color and surface -------------------------------------------------
    ("gradient-text", ERROR, re.compile(
        r"(-webkit-)?background-clip\s*:\s*text|text-transparent|"
        r"bg-clip-text|bg-gradient-to-[a-z]+[^\"']*text-transparent", re.I),
     "Gradient text. Use one solid ink color."),
    ("gradient-in-heading", ERROR, re.compile(
        r"h[1-6][^{}]{0,80}\{[^}]*linear-gradient", re.I | re.S),
     "Gradient applied to a heading."),
    ("white-page-base", ERROR, re.compile(
        r"(?:^|\})\s*(?:html|body|:root)[^{}]*\{[^}]*background[^;}]*"
        r"(?:#fff\b|#ffffff\b|\bwhite\b)", re.I | re.S | re.M),
     "Pure white page background. Use a tinted base."),
    ("white-body-class", ERROR, re.compile(r"<body[^>]*class=\"[^\"]*\bbg-white\b", re.I),
     "Pure white page background via utility class."),
    ("harsh-gradient", WARN, re.compile(r"linear-gradient\([^)]*,[^)]*,[^)]*\)", re.I),
     "Multi-stop gradient. Allowed only as a single-hue opacity scrim over a photo."),
    ("conic-gradient", WARN, re.compile(r"conic-gradient\(", re.I),
     "Conic gradient. Almost always decorative filler."),
    ("radial-orb-or-dot-grid", WARN, re.compile(r"radial-gradient\(", re.I),
     "Radial gradient. Check this is not an orb backdrop or a dot grid."),

    # --- depth and material ------------------------------------------------
    ("box-shadow", ERROR, re.compile(r"box-shadow\s*:\s*(?!none|0\s+0\s+0\s+0)[^;}]+", re.I),
     "Drop shadow. Separate elements with hairline rules, tint or space."),
    ("shadow-utility", ERROR, re.compile(r"class=\"[^\"]*\bshadow-(sm|md|lg|xl|2xl)\b", re.I),
     "Drop shadow utility class."),
    ("drop-shadow-filter", ERROR, re.compile(r"drop-shadow\(", re.I),
     "drop-shadow() filter."),
    ("glassmorphism", ERROR, re.compile(r"backdrop-filter\s*:|backdrop-blur|glassmorph", re.I),
     "Glassmorphism / liquid glass. Use an opaque surface."),
    ("side-tab-border", WARN, re.compile(r"border-left\s*:\s*(?:[3-9]|1\d)px", re.I),
     "Thick left accent border on a card. Emphasize with background or type instead."),

    # --- geometry ----------------------------------------------------------
    ("radius-utility", ERROR, re.compile(r"\brounded-(md|lg|xl|2xl|3xl)\b", re.I),
     "Soft corner radius utility. Default to 0, up to 4px if justified."),
    ("radius-full", WARN, re.compile(r"\brounded-full\b", re.I),
     "Fully rounded element. Only for genuinely circular content such as a round mark."),

    # --- layout ------------------------------------------------------------
    ("three-across", WARN, re.compile(r"repeat\(\s*3\s*,|\bgrid-cols-3\b", re.I),
     "Three items in a row. Show the real number of services, weighted by value."),
    ("bento", WARN, re.compile(r"bento|grid-auto-flow\s*:\s*dense", re.I),
     "Bento grid. Let the content dictate the layout."),
    ("terminal-window", WARN, re.compile(r"class=\"[^\"]*terminal|<pre[^>]*>\s*\$\s", re.I),
     "Terminal window. Irrelevant to a local business page."),
    ("eyebrow-tag", WARN, re.compile(
        r"class=\"[^\"]{0,60}(eyebrow|badge|pill|chip|tag)[^\"]{0,60}\"[^>]*>"
        r"[^<]{1,60}</(span|div|p)>\s*<h[1-3]", re.I | re.S),
     "Eyebrow tag above a title. Start with the heading."),
    ("three-pricing-tiers", WARN, re.compile(r"(pricing-card|price-card|plan-card|\btier\b)", re.I),
     "Pricing tier markup. Publish the real commercial structure, not three plans."),

    # --- typography --------------------------------------------------------
    ("banned-font", ERROR, re.compile(
        r"font-family[^;}\n]*(Inter|Geist|Space\s*Grotesk)|"
        r"family=(Inter|Geist|Space\+Grotesk)|"
        r"--font[\w-]*\s*:[^;]*(Inter|Geist|Space\s*Grotesk)|"
        r"font-(sans|display|body)\s*:\s*\[?['\"](Inter|Geist|Space Grotesk)"),
     "Inter / Geist / Space Grotesk. Choose a pairing justified by this business."),

    # --- motion ------------------------------------------------------------
    ("scroll-animation", ERROR, re.compile(
        r"data-aos|AOS\.init|ScrollTrigger|whileInView|animation-timeline|"
        r"scroll-timeline|new WOW|animate-on-scroll|\breveal-on-scroll\b", re.I),
     "Scroll-triggered animation. The page must be complete when it paints."),
    ("intersection-observer", WARN, re.compile(r"IntersectionObserver", re.I),
     "IntersectionObserver. Fine for lazy loading, banned for scroll reveals."),
    ("transition-all", ERROR, re.compile(r"transition\s*:\s*all|\btransition-all\b", re.I),
     "transition: all. Animate one property, on interactive elements only."),
    ("hover-transform", ERROR, re.compile(
        r":hover[^{}]{0,40}\{[^}]*transform|hover:(scale|-?translate|rotate|shadow)-", re.I | re.S),
     "Hover transform. Use an instant color, underline or border change."),
    ("animated-arrow", WARN, re.compile(r"(scroll-down|bounce|arrow-down)[^\"']{0,20}(anim|bounce)", re.I),
     "Animated arrow. Remove it."),
]

HEX_RE = re.compile(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b")
RADIUS_RE = re.compile(r"border-radius\s*:\s*([^;}]+)", re.I)


def hex_to_hsl(value):
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    r = int(value[0:2], 16) / 255.0
    g = int(value[2:4], 16) / 255.0
    b = int(value[4:6], 16) / 255.0
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h * 360.0, s, l


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def snippet_at(text, index, width=90):
    start = text.rfind("\n", 0, index) + 1
    end = text.find("\n", index)
    if end == -1:
        end = len(text)
    return text[start:end].strip()[:width]


def check_colors(text, path, findings):
    seen = {}
    hue_buckets = set()
    for m in HEX_RE.finditer(text):
        value = m.group(1)
        h, s, l = hex_to_hsl(value)
        key = value.lower()
        if s > 0.35 and 0.15 < l < 0.9:
            hue_buckets.add(int(h // 30))
        if key in seen:
            continue
        seen[key] = True
        line = line_of(text, m.start())
        if 255 <= h <= 310 and s > 0.25:
            findings.append((ERROR, "purple-palette", path, line,
                             "Purple / violet hue #%s. Derive the palette from the business itself."
                             % value))
        elif s >= 0.85 and 0.45 <= l <= 0.72:
            findings.append((WARN, "neon-color", path, line,
                             "High-chroma color #%s reads as neon. Check contrast and register."
                             % value))
        elif s > 0.35 and l >= 0.80:
            findings.append((WARN, "pastel-color", path, line,
                             "Pastel #%s. Reads as unserious for a paid or health decision." % value))
    if len(hue_buckets) > 4:
        findings.append((WARN, "rainbow-palette", path, 1,
                         "%d distinct hue families on this page. One accent, one support, neutrals."
                         % len(hue_buckets)))


def check_radius(text, path, findings):
    for m in RADIUS_RE.finditer(text):
        raw = m.group(1)
        for num, unit in re.findall(r"([\d.]+)(px|rem|em)", raw):
            px = float(num) * (16.0 if unit in ("rem", "em") else 1.0)
            if px > 4.0:
                findings.append((ERROR, "soft-radius", path, line_of(text, m.start()),
                                 "border-radius %s%s exceeds 4px." % (num, unit)))
                break
        else:
            if "%" in raw and "50%" not in raw:
                findings.append((WARN, "soft-radius", path, line_of(text, m.start()),
                                 "Percentage border-radius. Verify the shape is genuinely round."))


def check_head_meta(text, path, findings):
    if "<head" not in text.lower():
        return
    checks = [
        (r"rel=[\"']?(shortcut )?icon|apple-touch-icon", ERROR, "missing-favicon",
         "No favicon reference. Ship an .svg or .ico plus an apple touch icon."),
        (r"<title", ERROR, "missing-title", "No <title>. Include the service and the city."),
        (r"name=[\"']description", WARN, "missing-meta-description", "No meta description."),
        (r"application/ld\+json", WARN, "missing-schema",
         "No JSON-LD. Add LocalBusiness (or the correct subtype) matching the Google profile."),
        (r"href=[\"']tel:", WARN, "missing-tel-link",
         "No tel: link. Every phone number must be tappable."),
        (r"privac|termos|terms", WARN, "missing-legal-link",
         "No privacy or terms link. Required next to any form collecting personal data."),
        (r"og:image", WARN, "missing-og-image", "No Open Graph image (1200x630)."),
    ]
    for pattern, severity, rule_id, message in checks:
        if not re.search(pattern, text, re.I):
            findings.append((severity, rule_id, path, 1, message))


def check_markup(text, path, findings):
    for m in re.finditer(r"<img\b[^>]*>", text, re.I):
        tag = m.group(0)
        if not re.search(r"(width=|height=|aspect-ratio|aspect-\[|aspect-video|aspect-square)", tag, re.I):
            findings.append((WARN, "unreserved-image", path, line_of(text, m.start()),
                             "Image without reserved dimensions. Causes layout shift while loading."))
        if not re.search(r"\balt=", tag, re.I):
            findings.append((ERROR, "missing-alt", path, line_of(text, m.start()),
                             "Image without alt text describing what the photo actually shows."))

    for m in re.finditer(r"<iframe\b[^>]*>", text, re.I):
        tag = m.group(0)
        if not re.search(r"(width=|height=|aspect-ratio|aspect-\[)", tag, re.I):
            findings.append((WARN, "unreserved-iframe", path, line_of(text, m.start()),
                             "Iframe without reserved dimensions. Give it an aspect-ratio box "
                             "and a static placeholder."))

    header = re.search(r"<header\b.*?</header>", text, re.I | re.S)
    if header and not re.search(r"<(svg|img)\b", header.group(0), re.I):
        findings.append((WARN, "text-only-logo", path, line_of(text, header.start()),
                         "Header carries no logo mark. Request the vector, or set an intentional "
                         "wordmark flagged as temporary."))

    tiers = len(re.findall(r"(pricing-card|price-card|plan-card)", text, re.I))
    if tiers == 3:
        findings.append((WARN, "three-pricing-tiers", path, 1,
                         "Exactly three pricing cards. Publish the real commercial structure."))


def audit_file(path, findings):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            text = handle.read()
    except OSError as exc:
        findings.append((WARN, "unreadable", path, 1, str(exc)))
        return

    seen = set()
    for rule_id, severity, pattern, message in RULES:
        for m in pattern.finditer(text):
            line = line_of(text, m.start())
            key = (rule_id, line)
            if key in seen:
                continue
            seen.add(key)
            findings.append((severity, rule_id, path, line,
                             "%s  >> %s" % (message, snippet_at(text, m.start()))))

    check_colors(text, path, findings)
    check_radius(text, path, findings)
    check_head_meta(text, path, findings)
    if path.lower().endswith(MARKUP_EXTENSIONS):
        check_markup(text, path, findings)


def collect_files(target):
    if os.path.isfile(target):
        return [target]
    files = []
    for root, dirs, names in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            if os.path.splitext(name)[1].lower() in SCANNED_EXTENSIONS:
                files.append(os.path.join(root, name))
    return sorted(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="file or directory to audit")
    parser.add_argument("--strict", action="store_true", help="fail on warnings too")
    parser.add_argument("--quiet", action="store_true", help="summary only")
    args = parser.parse_args()

    files = collect_files(args.target)
    if not files:
        print("No scannable files found in %s" % args.target)
        return 0

    findings = []
    for path in files:
        audit_file(path, findings)

    errors = [f for f in findings if f[0] == ERROR]
    warnings = [f for f in findings if f[0] == WARN]

    if not args.quiet:
        for severity, group in ((ERROR, errors), (WARN, warnings)):
            if not group:
                continue
            print("\n%s (%d)" % (severity, len(group)))
            print("-" * 72)
            for _, rule_id, path, line, message in sorted(group, key=lambda f: (f[2], f[3])):
                print("%s:%d  [%s] %s" % (path, line, rule_id, message))

    print("\n%d file(s) scanned. %d error(s), %d warning(s)."
          % (len(files), len(errors), len(warnings)))
    if errors:
        print("Errors break the design contract. Fix them before delivering.")
    if warnings:
        print("Warnings need a fix or a stated justification.")
    if not errors and not warnings:
        print("Clean. Now review proof, copy and mobile behaviour by hand.")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
