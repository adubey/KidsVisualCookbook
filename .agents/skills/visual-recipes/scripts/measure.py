"""Write a two-cup graduated jug as a standalone SVG, using exact quarter cups."""
import argparse
from fractions import Fraction
from pathlib import Path
from xml.sax.saxutils import escape

def label(n):
    whole, part = divmod(n, 4)
    return (str(whole) if whole else "") + ["", "¼", "½", "¾"][part]

def draw(n, kind, name):
    handle, fill = {
        "dry": ("#ef443b", "#ffe9b6"),
        "water": ("#119adb", "#a1e5ff"),
        "milk": ("#7252b8", "#fffcf2"),
    }[kind]
    # Straight walls. Keep the bottom at y=366 and every quarter cup 36 units high.
    y = 366 - n * 36
    red = "#c51c21"
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="500" height="462" viewBox="0 0 500 462">
<title>{escape(name)}, {label(n)} {'cup' if n==4 else 'cups'}</title>
<g stroke="#20212a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M361 77 H415 Q466 77 466 130 V255 Q466 302 417 302 H360 V265 H410 Q428 265 428 247 V135 Q428 114 409 114 H361Z" fill="{handle}"/>
<path d="M56 40 H375 V360 Q375 380 355 380 H108 Q88 380 88 360 V77Z" fill="#eaf8fc"/>
<path d="M100 {y} H363 V356 Q363 366 353 366 H110 Q100 366 100 356Z" fill="{fill}" stroke="none"/>
<path d="M112 {y+5} V{min(355,y+28)}" stroke="white"/>
<path d="M117 78 V366" stroke="#25455b" stroke-width="3"/>
<path d="M12 {y} H80 M60 {y-15} L80 {y} L60 {y+15}" stroke="{red}" stroke-width="11" fill="none"/>
<path d="M99 {y} H363" stroke="{red}" stroke-width="5"/>
</g>
<g font-family="DejaVu Sans, sans-serif" font-weight="bold">"""]
    for i in range(1,9):
        h = 366 - 36*i
        active = i == n
        col = red if active else "#25455b"
        end = 161 if active or i % 2 == 0 else 138
        parts.append(f'<path d="M117 {h} H{end}" stroke="{col}" stroke-width="4"/>')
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
