"""Junctions as a cloud in the plane of Proposition 10 of Notes 03, drawn as SVG with the standard library.

x is the smaller child over the trunk and y the larger, so every junction lies in the triangle above the
diagonal. On the same panel go the curve of the predicted exponent and Murray's curve, x^3 + y^3 = 1, when
that is another curve.

A real cloud is read from its own file by the committed reader of Notes 03, at the moment the figure is
made, and is never copied into results/. The title of a panel names what it shows.

Run:  python3 -m growth.cloud RUN        writes beside-the-mesentery.svg beside a run
"""
import importlib.util
import math
import os
import sys
from xml.sax.saxutils import escape

from growth import origin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIDE, MARGIN, HEAD = 360, 52, 84        # the inner square of a panel, the margin round it, and the room for its title
MESENTERY = (("913-segment-network-5326404ccfb63684.txt", 0.5), ("546-segment-network-92a4a277645feabe.txt", 0.01))
TRUNK = 15.0                            # a real junction is drawn when its trunk is this wide, in microns
MURRAY = 3.0


def notes_03():
    """The committed check of Notes 03, loaded by path, for its reader of the Secomb files."""
    spec = importlib.util.spec_from_file_location("check_junctions", os.path.join(ROOT, "theory", "check_junctions.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def real(name):
    """The cloud of one mesentery network, as the check of Notes 03 reads it: every junction whose trunk is
    15 microns or wider, with x the smaller child over the trunk and y the larger."""
    return [(r[2] / r[0], r[1] / r[0]) for r in notes_03().secomb_junctions(name) if r[0] >= TRUNK]


def simulated(path):
    """The cloud of a run, its tag and its summary. A folder without a tag is refused."""
    tag, summary = origin.read(path)
    return [(float(r["x"]), float(r["y"])) for r in origin.table(path, "junctions.csv")], tag, summary


def curve(alpha, samples=240):
    """Points of x^alpha + y^alpha = 1, from beside (0, 1) to beside (1, 0), with x increasing. With
    x^alpha = sin^2 and y^alpha = cos^2 of an angle that runs from 0 to a right angle."""
    return [(math.sin(t) ** (2.0 / alpha), math.cos(t) ** (2.0 / alpha))
            for t in [(i + 0.5) / samples * math.pi / 2.0 for i in range(samples)]]


def panel(cloud, alpha, title, lines, left, colour="#1f4e9c"):
    """One cloud, its two curves and its axes, in a panel whose left edge is `left` pixels out."""
    x0, y0 = left + MARGIN, HEAD + MARGIN

    def at(x, y):
        return x0 + x * SIDE, y0 + (1.0 - y) * SIDE

    def path(points):
        return " ".join("%.2f,%.2f" % at(*p) for p in points)

    out = ['<rect x="%d" y="0" width="%d" height="%d" fill="#ffffff"/>' % (left, SIDE + 2 * MARGIN, HEAD + SIDE + 2 * MARGIN)]
    out.append('<text x="%d" y="20" font-size="14">%s</text>' % (left + MARGIN, escape(title)))
    out += ['<text x="%d" y="%d" font-size="11" fill="#444444">%s</text>' % (left + MARGIN, 38 + 14 * i, escape(line))
            for i, line in enumerate(lines)]
    out.append('<rect x="%.2f" y="%.2f" width="%d" height="%d" fill="none" stroke="#000000"/>' % (x0, y0, SIDE, SIDE))
    out.append('<polyline points="%s" fill="none" stroke="#999999" stroke-dasharray="4,4"/>' % path([(0.0, 0.0), (1.0, 1.0)]))
    if alpha != MURRAY:
        out.append('<polyline points="%s" fill="none" stroke="#2e8b57" stroke-width="1.5"/>' % path(curve(MURRAY)))
    out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (path(curve(alpha)), colour))
    legend = [("x^%g + y^%g = 1" % (alpha, alpha), colour)]
    if alpha != MURRAY:
        legend.append(("Murray's, x^3 + y^3 = 1", "#2e8b57"))
    (lx, ly) = at(0.0, 0.0)
    for i, (label, ink) in enumerate(legend):        # the legend sits in the empty corner below the diagonal
        top = ly - 18 - 16 * len(legend) + 16 * i
        out.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1.5"/>' % (lx + 10, top, lx + 30, top, ink))
        out.append('<text x="%.2f" y="%.2f" font-size="11" fill="%s">%s</text>' % (lx + 35, top + 4, ink, escape(label)))
    out += ['<circle cx="%.2f" cy="%.2f" r="3" fill="#000000" fill-opacity="0.45"/>' % at(*p) for p in cloud]
    for tick in (0.0, 0.5, 1.0):
        (tx, ty), (lx, ly) = at(tick, 0.0), at(0.0, tick)
        out.append('<text x="%.2f" y="%.2f" font-size="11" text-anchor="middle">%g</text>' % (tx, ty + 15, tick))
        out.append('<text x="%.2f" y="%.2f" font-size="11" text-anchor="end">%g</text>' % (lx - 6, ly + 4, tick))
    (bx, by), (lx, ly) = at(0.5, 0.0), at(0.0, 0.5)
    out.append('<text x="%.2f" y="%.2f" font-size="12" text-anchor="middle">x: smaller child over trunk</text>' % (bx, by + 34))
    out.append('<text x="%.2f" y="%.2f" font-size="12" text-anchor="middle" transform="rotate(-90 %.2f %.2f)">y: larger child over trunk</text>'
               % (lx - 36, ly, lx - 36, ly))
    return "\n".join(out)


def document(panels):
    """An SVG document with panels side by side. Each gives its points, the predicted exponent, a title and
    the lines under it."""
    width = len(panels) * (SIDE + 2 * MARGIN)
    head = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
            'font-family="Helvetica, Arial, sans-serif">\n' % (width, HEAD + SIDE + 2 * MARGIN, width, HEAD + SIDE + 2 * MARGIN))
    body = [panel(p["points"], p["alpha"], p["title"], p["lines"], i * (SIDE + 2 * MARGIN)) for i, p in enumerate(panels)]
    return head + "\n".join(body) + "\n</svg>\n"


def svg(points, alpha, title, lines):
    """A document with one panel."""
    return document([dict(points=points, alpha=alpha, title=title, lines=lines)])


def mesentery():
    """The two real clouds, each with the lines that name its file and its rounding."""
    panels = []
    for name, step in MESENTERY:
        segments = int(name.split("-")[0])
        points = real(name)
        panels.append(dict(points=points, alpha=MURRAY, title="Mesentery network with %d segments" % segments, lines=[
            "%d junctions with a trunk of %g microns or wider" % (len(points), TRUNK),
            "the real cloud, and Murray's curve",
            "read from %s" % name, "diameters as published, rounded in steps of %g microns" % step]))
    return panels


def beside(path):
    """A document with the two mesentery clouds and then the cloud of a run. No distance is drawn between
    them: none is defined."""
    points, tag, summary = simulated(path)
    name = origin.SIMULATED.split(":")[0]
    last = dict(points=points, alpha=summary["alpha"], title="%s: %s setting, %s, %s" % (
        name.capitalize(), tag["setting"]["name"], tag["layout"]["name"], os.path.basename(path)), lines=[
        "%d junctions; %d segments inside the box, %d at the floor" % (summary["junctions"], summary["inside"], summary["at_floor"]),
        "the predicted curve is Murray's curve" if summary["alpha"] == MURRAY else "the predicted curve, and Murray's",
        "grown by the designed rule of Notes 04, Proposition 13; seed %d" % tag["start"]["seed"],
        "read from %s" % os.path.join(os.path.basename(path), "junctions.csv")])
    return document(mesentery() + [last])


def main(argv):
    """Write beside-the-mesentery.svg in the folder of a run, and say where."""
    if len(argv) != 1:
        print(__doc__)
        return 2
    path = argv[0]
    target = os.path.join(path, "beside-the-mesentery.svg")
    with open(target, "w", encoding="utf-8") as f:
        f.write(beside(path))
    print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
