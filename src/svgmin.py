"""SVG minifier: paths become relative commands rounded to a tenth, and redundant attributes are removed.

Rounding is done on the absolute coordinates and the relative values are computed from the already rounded points,
so the error does not accumulate (max. 0.05 units on the 96×96 grid).
"""
import re

_TOK = re.compile(r"[MLCZmlcz]|-?\d*\.?\d+(?:e-?\d+)?")
NARGS = {"M": 2, "L": 2, "C": 6, "Z": 0}


def _fmt(v):
    """v is an integer in tenths → shortest notation ('.5', '-1.2', '12')."""
    sign = "-" if v < 0 else ""
    v = abs(v)
    i, f = divmod(v, 10)
    out = (str(i) if i else "") + ("." + str(f) if f else "")
    return sign + (out or "0")


_NUM = re.compile(r"-?\d*\.?\d+")


def _join(nums):
    """Joins numbers with as few spaces as possible; ".5" may only be glued to a number that already has a dot (otherwise "1.5" would result)."""
    out = ""
    for t in nums:
        if out:
            last = _NUM.findall(out)[-1]
            if not t.startswith("-") and not (t.startswith(".") and "." in last):
                out += " "
        out += t
    return out


def minify_d(d):
    toks = _TOK.findall(d)
    i, cmd, cx, cy = 0, None, 0, 0
    out, last = [], None
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i].upper()
            i += 1
            if cmd == "Z":
                out.append("z")
                last = "z"
                continue
        n = NARGS[cmd]
        vals = [float(t) for t in toks[i:i + n]]
        i += n
        pts = [(round(vals[k] * 10), round(vals[k + 1] * 10)) for k in range(0, n, 2)]
        if cmd == "M":
            x, y = pts[0]
            out.append("M" + _join([_fmt(x), _fmt(y)]))
            last = "M"
            cmd = "L"
            cx, cy = x, y
            continue
        rel = []
        for (px, py) in pts:
            rel += [_fmt(px - cx), _fmt(py - cy)]
        letter = "l" if cmd == "L" else "c"
        seg = _join(rel)
        if last == letter:
            sep = "" if seg.startswith("-") else " "
            out.append(sep + seg)
        else:
            out.append(letter + seg)
        last = letter
        cx, cy = pts[-1]
    return "".join(out)


def slim_svg(s):
    s = re.sub(r"<\?xml[^>]*\?>\s*", "", s)
    s = s.replace(' xmlns:xlink="http://www.w3.org/1999/xlink"', "").replace(' stroke-miterlimit="10"', "")
    s = s.replace(' stroke-opacity="1"', "").replace('width="96px" height="96px"', 'width="96" height="96"')
    return re.sub(r' d="([^"]*)"', lambda m: ' d="' + minify_d(m.group(1)) + '"', s)
