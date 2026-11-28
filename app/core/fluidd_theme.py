#LICENSE
#
#Copyright (C) 2026  sterling motuz <Sterling@dexabyte.ca>
#
#for https://github.com/printer-buddy/printer-buddy
#
#SPDX-License-Identifier: AGPL-3.0-only
#
#Additional term (AGPL-3.0 section 7b, keep author credit): keep this header
#
#Additional term (AGPL-3.0 section 7c, mark changed versions): if you make any changes, you must include a CHANGELOG with all changes and their dates
"""Translate a Fluidd or Mainsail custom.css into a Printer Buddy theme.css.

Both are Vuetify apps, so their themes style Vuetify classes (.v-card, .v-btn, .v-app-bar...) that don't exist in
Printer Buddy. Each rule whose selector maps to a Printer Buddy part keeps its look-only properties; layout properties
and everything that doesn't map are dropped. @keyframes and @font-face are kept. url()s are handed to `want` so only
files from the printer's own config folder are used (the result still goes through main._theme_css)."""
from __future__ import annotations

import posixpath
import re

# Printer Buddy parts, as the selectors its stylesheets use
PANEL = ":is(#page, #home).bd :is(.pb-card, .bd-rail), .panel, .card"
HEAD = ":is(#page, #home).bd .pb-card > header"
TITLE = ".bd-top h1, :is(#page, #home).bd .pb-card > header .pb-title"
TOP = ".bd-top, .top"
RAIL = ":is(#page, #home).bd .bd-rail"
RAIL_BTN = ":is(#page, #home).bd .bd-rail button"
# every ordinary button: not the rail's, not a panel title strip's, not the cards that are buttons (spools, theme cards, panel library),
# not the sensor names in Thermals (buttons that look like labels)
BUTTON = "button:not(.bd-rail button, .pb-card > header button, .pb-mmu-gate, .pb-thmcard, .bd-libgrid button, .pb-tname)"
BTN_ON = ':is([aria-pressed="true"], [aria-current="true"], .on)'

LOOK = re.compile(r"^(-webkit-)?(background(-[a-z]+)*|backdrop-filter|border(-[a-z]+)*|box-shadow|color|opacity|filter|"
                  r"text-shadow|letter-spacing|font-family|font-weight|font-style|transition(-[a-z]+)*|animation(-[a-z]+)*|"
                  r"outline(-[a-z]+)*|fill|stroke)$")
PSEUDO = {"content", "position", "top", "left", "right", "bottom", "inset", "width", "height", "z-index", "pointer-events",
          "transform", "transform-origin", "will-change", "mix-blend-mode"}
BAD_VALUE = re.compile(r"[<>{}\\]|expression\(|javascript:|@import|image-set\(|-moz-binding|behavior\s*:", re.I)
URL = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^'"()\s]*))\s*\)""", re.I)
IMG = (".png", ".jpg", ".jpeg", ".gif", ".svg")
FONT = (".woff2", ".woff", ".ttf", ".otf")


def _blocks(css: str):
    """Top-level (prelude, body) pairs, braces matched; comments already gone."""
    i, n = 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            return
        depth, k = 1, j + 1
        while k < n and depth:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        yield css[i:j].strip(), css[j + 1:k - 1]
        i = k


def _map_selector(sel: str) -> tuple[str, str] | None:
    """(Printer Buddy selector, kind) for one Fluidd/Mainsail selector, or None when it doesn't map."""
    s = re.sub(r"\s+", " ", sel.strip())
    s = re.sub(r"\[data-v-[0-9a-f]+\]", "", s)
    m = re.search(r"(::?(?:before|after))$", s)
    pseudo = m.group(1).replace("::", ":").replace(":", "::") if m else ""
    if pseudo:
        s = s[:m.start()].strip()
    state = ""
    for st in (":hover", ":focus-visible", ":focus", ":active", ":disabled"):
        if s.endswith(st):
            state, s = st, s[:-len(st)]
            break
    # drop the app wrappers and theme qualifiers Vuetify puts around everything
    s = re.sub(r"\.theme--(dark|light)", "", s)
    s = re.sub(r"^(?:\.fluidd|\.v-application|#app|\.v-main|\.v-main__wrap)(?=[ .#>]|$)\s*>?\s*", "", s).strip()
    s = re.sub(r"^(?:\.v-application|\.v-main|\.v-main__wrap)\s+", "", s).strip()
    if s == "html":
        return "html" + pseudo, "pseudo" if pseudo else "page"
    if s == "":   # the app wrapper itself: only its ::before / ::after overlays mean anything here
        return ("body" + pseudo, "pseudo") if pseudo else None
    if s in ("body", "#app"):
        return "body" + pseudo, "pseudo" if pseudo else "page"
    if s == ":root":
        return ":root", "root"
    if pseudo:
        return None
    if ".v-btn" in s:
        pos = re.sub(r":not\([^)]*\)", "", s)   # classes the selector requires, not the ones it rules out
        if re.search(r"\.error\b|\.v-btn--icon(?![-\w])|\.v-btn--fab", pos):
            return None
        if re.search(r"\.v-btn--active|\.v-item--active", pos):
            return BUTTON + BTN_ON, "button"
        if "v-btn--disabled" in pos or state == ":disabled":
            return BUTTON.replace("button:not(", "button:disabled:not(", 1), "button"
        if state in (":hover", ":focus", ":focus-visible"):
            return BUTTON.replace("button:not(", "button:not(:disabled):hover:not(", 1), "button"
        if state == ":active":
            return BUTTON.replace("button:not(", "button:active:not(", 1), "button"
        return BUTTON, "button"
    if state:
        if ".v-navigation-drawer" in s and ".v-list-item" in s and state == ":hover":
            return RAIL_BTN + ":hover", "button"
        return None
    if re.search(r"\.v-toolbar__title|\.v-card__title|\.collapsable-card-title|\.card-heading", s):
        return TITLE, "title"
    if ".v-navigation-drawer" in s:
        if ".v-list-item--active" in s:
            return RAIL_BTN + '[aria-current="true"]', "button"
        return (RAIL, "panel") if s.endswith(("v-navigation-drawer", "v-navigation-drawer.v-sheet")) else None
    if re.search(r"\.v-app-bar|\.app-bar", s) or (".v-toolbar" in s and not re.search(r"\.panel|\.v-card|\.collapsable", s)):
        return (TOP, "panel") if re.search(r"\.(v-app-bar|v-toolbar|app-bar)(\.[\w-]+)*$", s) else None
    if re.search(r"\.panel|\.v-card|collapsable-card", s) and ".v-toolbar" in s:
        return (HEAD, "panel") if re.search(r"\.v-toolbar(\.[\w-]+)*$", s) else None
    if re.fullmatch(r"(\.v-sheet)?\.v-card|\.v-sheet|\.panel|\.v-expansion-panel|\.v-card\.v-sheet|\.collapsable-card", s):
        return PANEL, "panel"
    return None


def _decls(body: str, kind: str, urls) -> list[str]:
    out = []
    for d in body.split(";"):
        prop, _, val = d.partition(":")
        prop, val = prop.strip(), val.replace("!important", "").strip()
        p = prop.lower()
        if not prop or not val or BAD_VALUE.search(val):
            continue
        if p.startswith("--"):
            if kind not in ("root", "page"):
                continue
        elif not (LOOK.match(p) or (kind == "pseudo" and p in PSEUDO) or (kind == "button" and p == "transform")):
            continue
        if "url(" in val.lower():
            val = urls(val, IMG + FONT)
            if val is None:
                continue
        out.append(f"{prop}: {val} !important")
    return out


def translate(css: str, base: str, want) -> tuple[str, dict]:
    """theme.css text and a report {kept: {part: rules}, dropped: n}. want(config_path, kinds) -> local file name or None."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    report, dropped, out = {}, 0, []

    def urls(val, kinds):
        bad = False

        def to(m):
            nonlocal bad
            u = next(g for g in m.groups() if g is not None).strip()
            p = re.sub(r"^/?server/files/config/", "", u) if u.startswith(("/server/", "server/")) else posixpath.join(base, u)
            p = posixpath.normpath(p)
            name = None if re.match(r"^[a-z]+:|^/|^#|\.\.", u) or p.startswith("..") else want(p, kinds)
            if not name:
                bad = True
                return "none"
            return f'url("{name}")'
        val = URL.sub(to, val)
        return None if bad else val

    for pre, body in _blocks(css):
        low = pre.lower()
        if low.startswith("@keyframes "):
            name = pre.split(None, 1)[1].strip()
            if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
                continue
            frames = []
            for sel, fb in _blocks(body):
                if re.fullmatch(r"(from|to|\d+(\.\d+)?%)(\s*,\s*(from|to|\d+(\.\d+)?%))*", sel.strip()):
                    ds = [d.replace(" !important", "") for d in _decls(fb, "pseudo", urls)]
                    if ds:
                        frames.append(f"  {sel.strip()} {{ {'; '.join(ds)}; }}")
            if frames:
                out.append(f"@keyframes {name} {{\n" + "\n".join(frames) + "\n}")
                report["animations"] = report.get("animations", 0) + 1
            continue
        if low.startswith("@font-face"):
            fam = re.search(r"font-family\s*:\s*(['\"]?)([A-Za-z0-9 _-]{1,40})\1", body)
            src = re.search(r"src\s*:\s*([^;]+)", body)
            if fam and src:
                s = urls(src.group(1), FONT)
                if s and "url(" in s:
                    out.append(f'@font-face {{ font-family: "{fam.group(2)}"; src: {s}; font-display: swap; }}')
                    report["fonts"] = report.get("fonts", 0) + 1
                    continue
            dropped += 1
            continue
        if low.startswith("@"):
            dropped += 1
            continue
        mapped = {}
        for sel in pre.split(","):
            hit = _map_selector(sel)
            if hit:
                mapped.setdefault(hit[1], []).append(hit[0])
        if not mapped:
            dropped += 1
            continue
        for kind, sels in mapped.items():
            ds = _decls(body, kind, urls)
            if ds:
                out.append(f"{', '.join(dict.fromkeys(sels))} {{ {'; '.join(ds)}; }}")
                report[kind] = report.get(kind, 0) + 1
    return "\n".join(out) + "\n", {"kept": report, "dropped": dropped}
