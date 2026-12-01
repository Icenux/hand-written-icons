"""Shared pieces of the web output (UI set and the web sprites of the desktop set).

Every stroke path carries the class hw-main (main stroke) or hw-sub (the thinner second pencil pass) and plain
presentation attributes as defaults, so the icons look right without any CSS and contain no inline styles
(nothing is blocked by a strict Content-Security-Policy). The rules below only add CSS variables on top:

  --hw-color        colour of the strokes             (default: currentColor, i.e. CSS `color`)
  --hw-color-2      colour of the second, thin stroke (default: --hw-color)
  --hw-w            stroke thickness on the 96 grid   (default: 4.4; the thin stroke is half of it)
  --hw-sub-opacity  opacity of the thin stroke        (default: .55)
"""
import handicons as h


def css(default="currentColor"):
    """The variable rules; `default` is the stroke colour when --hw-color is not set."""
    w, sub_w = h.PASSES[0][0], h.PASSES[1][0] / h.PASSES[0][0]
    return (f".hw-main{{stroke:var(--hw-color,{default});stroke-width:calc(var(--hw-w,{w:g})*1px)}}\n"
            f".hw-sub{{stroke:var(--hw-color-2,var(--hw-color,{default}));stroke-width:calc(var(--hw-w,{w:g})*{sub_w:g}px);"
            f"stroke-opacity:var(--hw-sub-opacity,{h.PASSES[1][2]:g})}}")


def stylesheet():
    """style.css for inline SVG (files, JS strings): the variables only reach inline icons through a page stylesheet."""
    return ("/* hand-written-icons – optional stylesheet for inline icons (SVG files, JS strings).\n"
            "   The icons work without it (colour from CSS `color`); with it, set these variables on the icon\n"
            "   or on any parent element:\n"
            + "\n".join("   " + l.strip() for l in __doc__.splitlines() if l.strip().startswith("--hw-"))
            + "\n   Sprites (<use href=\"sprite.svg#…\">) carry these rules themselves. */\n" + css() + "\n")


def symbol(name, paths, seed, color="currentColor"):
    paint, body = h.svg_parts(paths, seed, color, classes=True)
    return f'<symbol id="{name}" viewBox="0 0 96 96"><g {paint}>{body}</g></symbol>'


def sprite(symbols, default="currentColor"):
    """<svg> with <symbol>s; the rules live in the sprite's own <style>, so the variables work with <use> without style.css."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" aria-hidden="true">\n'
            f"<style>{css(default)}</style>\n" + "\n".join(symbols) + "\n</svg>\n")
