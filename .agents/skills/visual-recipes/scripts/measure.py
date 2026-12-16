"""Write a two-cup graduated jug as a standalone SVG, using exact quarter cups."""
import argparse
from fractions import Fraction
from pathlib import Path
from xml.sax.saxutils import escape

def label(n):
    whole, part = divmod(n, 4)
    return (str(whole) if whole else "") + ["", "¼", "½", "¾"][part]


# The scale is read on the front wall. Perspective changes the rim and the
# visible top of the contents, but never the spacing between graduations.
def level(ticks):
    return 354 - 33 * ticks


def draw(n, kind, name):
    handle, shadow, fill, edge, surface = {
        "dry": ("#ff251e", "#990712", "#fff1d8", "#e6b877", "#fff9ec"),
        "water": ("#009aff", "#003caa", "#91e4ff", "#139de9", "#c3f4ff"),
        "milk": ("#9760ee", "#50269d", "#fffdf6", "#d7d7ca", "#ffffff"),
    }[kind]
    y = level(n)
    red = "#c51c21"
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="500" height="462" viewBox="0 0 500 462">
<title>{escape(name)}, {label(n)} {'cup' if n==4 else 'cups'}</title>
<defs>
  <linearGradient id="handle" x2="1" y2=".15">
    <stop stop-color="{shadow}"/><stop offset=".38" stop-color="{handle}"/>
    <stop offset=".8" stop-color="{handle}"/><stop offset="1" stop-color="{shadow}"/>
  </linearGradient>
  <linearGradient id="glass">
    <stop stop-color="#86abc7"/><stop offset=".07" stop-color="#e2f3ff"/>
    <stop offset=".28" stop-color="#fff"/><stop offset=".7" stop-color="#eff8ff"/>
    <stop offset=".94" stop-color="#bbdaf0"/><stop offset="1" stop-color="#6992b4"/>
  </linearGradient>
  <linearGradient id="contents">
    <stop stop-color="{edge}"/><stop offset=".14" stop-color="{fill}"/>
    <stop offset=".7" stop-color="{fill}"/><stop offset="1" stop-color="{edge}"/>
  </linearGradient>
</defs>
<g stroke="#151921" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
  <path fill="url(#handle)" d="M355 86 Q458 39 472 144 L483 240
    C487 277 439 285 433 249 L420 159 Q416 125 359 150Z"/>
  <path d="M376 134 Q421 111 428 156 L440 238 Q444 266 471 252"
    fill="none" stroke="{shadow}" stroke-width="9"/>
  <path d="M390 87 Q452 76 461 146 L466 192" fill="none" stroke="white"
    opacity=".65" stroke-width="8"/>
  <path d="M384 93 Q393 88 405 88" stroke="white" stroke-width="8"/>
  <path fill="url(#glass)" d="M42 42 Q77 69 78 106 L88 335
    C89 393 364 393 366 335 L378 44Z"/>
  <g stroke="none">
    <path fill="url(#contents)" d="M91 {y-11} H361 L354 330
      C353 362 102 362 100 330Z"/>
    <ellipse cx="226" cy="{y-11}" rx="135" ry="12" fill="{surface}"
      stroke="{edge}" stroke-width="3"/>
    <path d="M100 {y-14} Q143 {y-25} 252 {y-21}" stroke="#fff"
      stroke-width="4" fill="none"/>
    <path fill="#fff" opacity=".8" d="M90 75 L108 82 L115 298 Q109 316 105 293Z"/>
    <path fill="#fff" opacity=".58" d="M320 79 L346 72 L335 324 L313 332Z"/>
    <path d="M99 333 C112 370 338 370 354 336" fill="none"
      stroke="#6486a8" stroke-width="4"/>
    <path d="M112 350 Q157 368 253 364" fill="none" stroke="#fff" stroke-width="5"/>
  </g>
  <path fill="#e3f4ff" d="M42 42 Q51 34 91 31 C144 2 376 4 378 44
    C375 78 137 79 88 52Z"/>
  <path fill="#b9d6eb" d="M68 42 L96 39 C141 14 350 13 365 43
    C349 66 140 68 93 47Z" stroke="#6389ab" stroke-width="3"/>
  <path d="M101 45 C170 32 306 32 350 49 C306 65 151 62 101 45" fill="#edf8ff" stroke="none"/>
  <path d="M91 33 Q128 15 244 15 M106 55 Q152 66 215 65" stroke="white" stroke-width="5" fill="none"/>
  <path d="M126 {level(8)} V{level(0)-6}" stroke="#25455b" stroke-width="4"/>
  <path d="M10 {y} H77 M55 {y-17} L77 {y} L55 {y+17}" stroke="{red}" stroke-width="12" fill="none"/>
  <path d="M90 {y} H359" stroke="{red}" stroke-width="5"/>
</g>
<g font-family="DejaVu Sans, sans-serif" font-weight="bold">"""]
    for i in range(1,9):
        h = level(i)
        active = i == n
        col = red if active else "#25455b"
        end = 161 if active or i % 2 == 0 else 143
        parts.append(f'<path d="M126 {h} H{end}" stroke="{col}" stroke-width="4"/>')
        if active:
            parts.append(f'<rect x="164" y="{h-19}" width="190" height="38" rx="12" fill="#ffffff" stroke="{red}" stroke-width="3"/>')
            parts.append(f'<text x="259" y="{h+10}" text-anchor="middle" font-size="28" fill="{red}">{label(n)} {"cup" if n==4 else "cups"}</text>')
        elif i % 2 == 0:
            parts.append(f'<text x="178" y="{h+8}" font-size="23" fill="{col}">{label(i)}</text>')
    parts.append(f'<text x="246" y="432" text-anchor="middle" font-size="32" fill="#20212a">{label(n)} {"cup" if n==4 else "cups"} {escape(name)}</text></g></svg>')
    return "\n".join(parts)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cups", help="Use 7/4 for 1¾, or a decimal such as 1.75")
    parser.add_argument("kind", choices=["dry", "water", "milk"])
    parser.add_argument("ingredient", help="Short ingredient name, e.g. mix")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        ticks = 4 * Fraction(args.cups)
    except (ValueError, ZeroDivisionError):
        parser.error("Supply a fraction or decimal number of cups.")
    if ticks.denominator != 1 or not 1 <= ticks <= 8:
        parser.error("Use exact quarter-cup increments from 1/4 through 2 cups. Never round a recipe.")
    if len(args.ingredient)>12 or args.output.suffix.lower() != ".svg":
        parser.error("Use a short ingredient name (up to 12 characters) and an .svg path.")
    args.output.write_text(draw(int(ticks), args.kind, args.ingredient), encoding="utf-8")
