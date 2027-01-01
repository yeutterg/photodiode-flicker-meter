"""Draw the wiring on an Adafruit Perma-Proto half-size board, both sides.

    uv run --with matplotlib python3 perfboard.py  ->  perfboard.png, perfboard.svg

Every hole comes from layout.py, which check_wiring.py compares with the
schematic. The top picture is the parts side. The bottom one is the same board
turned over left to right, so column 1 is on the right, with the wire links.
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

from layout import BOARD, LINKS, MOUNTS, PARTS, P, X0, Y, xy

HERE = pathlib.Path(__file__).parent
W, H = BOARD
INK, RED, BLUE, GOLD = "#1c1d1f", "#d8433b", "#1f86c4", "#c9a24a"
NET = {"CH1": "#d9a400", "CH2": "#e8398b", "CH3": "#2f7fe6", "CH4": "#7d8590", "GND": "#1c1d1f", "+9V": "#d62728"}
NODE = {"D1": "CH1", "D2": "CH2", "D3": "CH3", "D4": "CH4"}
VALUE = {"100R": "100 Ω", "1k": "1 kΩ", "10k": "10 kΩ", "100k": "100 kΩ", "1M": "1 MΩ"}
BANDS = {  # 1 %, five bands
    "100R": ["#7b3f00", "#111", "#111", "#111", "#7b3f00"], "1k": ["#7b3f00", "#111", "#111", "#7b3f00", "#7b3f00"],
    "10k": ["#7b3f00", "#111", "#111", "#d00", "#7b3f00"], "100k": ["#7b3f00", "#111", "#111", "#f80", "#7b3f00"],
    "1M": ["#7b3f00", "#111", "#111", "#ee0", "#7b3f00"]}

plt.rcParams["svg.hashsalt"] = "flicker-meter"  # the same SVG every run
fig, (top, under) = plt.subplots(2, 1, figsize=(15, 21.5))


def board(ax, flip, title):
    """Draw the bare board and return a function from a hole to its place."""
    sx = (lambda x: W - x) if flip else (lambda x: x)
    at = lambda hole: (sx(xy(hole)[0]), xy(hole)[1])
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=14, fontweight="bold", loc="left")
    ax.add_patch(FancyBboxPatch((0, 0), W, H, boxstyle="round,pad=0,rounding_size=2.5", fc="#f4f5f6", ec="#8b9097", lw=1.5))
    for x, y in MOUNTS:
        ax.add_patch(Circle((sx(x), y), 1.6, fc="white", ec="#8b9097"))
    for rail, line in (("f+", -1.75), ("f-", 1.75), ("b+", -1.75), ("b-", 1.75)):
        colour = RED if rail[1] == "+" else BLUE
        y = Y[rail]
        ax.plot([2.6, W - 2.6], [y + line] * 2, color=colour, lw=1.6)
        ax.plot([sx(X0), sx(X0 + 29 * P)], [y, y], color=colour, lw=7, alpha=0.18, solid_capstyle="round")
        for x in (1.5, W - 1.5):
            ax.text(x, y, {"+": "+", "-": "−"}[rail[1]], color=colour, fontsize=14, fontweight="bold", ha="center", va="center")
    for col in range(1, 31):
        x = sx(X0 + (col - 1) * P)
        for a, b in ("AE", "FJ"):
            ax.plot([x, x], [Y[a], Y[b]], color=GOLD, lw=6, alpha=0.28, solid_capstyle="round")
        for row in Y:
            ax.add_patch(Circle((x, Y[row]), 0.5, fc="white", ec=GOLD, lw=2.6))
        for y in (Y["J"] + 1.55, Y["A"] - 1.55):
            ax.text(x, y, str(col), ha="center", va="center", fontsize=7, color=INK)
    for row in "ABCDEFGHIJ":
        for x in (W - 1.5,) if flip else (1.5, W - 1.5):  # the ground link runs along the other edge
            ax.text(x, Y[row], row, ha="center", va="center", fontsize=8, color=INK)
    return at


def leg(ax, p, z=12):
    ax.add_patch(Circle(p, 0.5, fc="#cfd3d8", ec=INK, lw=0.8, zorder=z))


def tag(ax, x, y, text, colour=INK, **kw):
    kw = {"ha": "center", "va": "center", "fontsize": 9, "fontweight": "bold", "zorder": 20, **kw}
    ax.text(x, y, text, color=colour, bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.88), **kw)


# --- parts side ----------------------------------------------------------------------------------
at = board(top, False, "Parts side: contacts toward you, column 1 on the left")


def resistor(name, value, a, b, label):
    (ax_, ay), (bx, by) = at(a), at(b)
    mx, my = (ax_ + bx) / 2, (ay + by) / 2
    length = ((bx - ax_) ** 2 + (by - ay) ** 2) ** 0.5
    ux, uy = (bx - ax_) / length, (by - ay) / length
    corner = lambda u, v: (mx + u * ux - v * uy, my + u * uy + v * ux)
    top.plot([ax_, bx], [ay, by], color="#9aa0a6", lw=2.2, zorder=8)
    top.add_patch(Polygon([corner(-3.5, -1.25), corner(3.5, -1.25), corner(3.5, 1.25), corner(-3.5, 1.25)],
                          fc="#8cc0e0", ec=INK, lw=0.9, zorder=9))
    for i, c in enumerate(BANDS[value]):
        u = -2.3 + i * 1.05 + (0.3 if i == 4 else 0)
        top.add_patch(Polygon([corner(u, -1.25), corner(u + 0.5, -1.25), corner(u + 0.5, 1.25), corner(u, 1.25)],
                              fc=c, ec="none", zorder=10))
    leg(top, (ax_, ay))
    leg(top, (bx, by))
    tag(top, *label, f"{name}  {VALUE[value]}", fontsize=8.5)


LABEL = {"R1": (27.2, 54.3), "R2": (40.5, 54.3), "R3": (24.6, 18.7), "R4": (52.6, 18.7), "R5": (54.5, 54.3)}
for name, (kind, value, legs) in PARTS.items():
    if kind == "resistor":
        resistor(name, value, legs["1"], legs["2"], LABEL[name])
    elif kind == "photodiode":
        a, k = at(legs["A"]), at(legs["K"])
        cx, cy = (a[0] + k[0]) / 2, a[1]
        top.add_patch(Rectangle((cx - 2.33, cy - 2.15), 4.66, 4.3, fc="#23262b", ec=INK, lw=1, zorder=10))
        top.add_patch(Rectangle((cx - 1.5, cy - 1.5), 3, 3, fc="#6a5ad0", ec="none", zorder=11))
        top.text(cx, cy, f"{name}\n{NODE[name]}", fontsize=7.5, color="white", ha="center", va="center", zorder=12, fontweight="bold")
        for p, letter in ((a, "A"), (k, "K")):
            leg(top, p, 12)
            top.text(p[0], p[1], letter, fontsize=5.5, ha="center", va="center", zorder=13, fontweight="bold")
    elif kind == "testpoint":
        a, b = at(legs["1"]), at(legs["2"])
        top.plot([a[0], b[0]], [a[1], b[1]], color="#9aa0a6", lw=3, zorder=9)
        leg(top, a)
        leg(top, b)
        cx = (a[0] + b[0]) / 2
        top.add_patch(Circle((cx, a[1]), 1.05, fc="#1c1d1f" if value == "GND" else "#cf3a30", ec=INK, lw=0.9, zorder=13))
        top.plot([cx, cx], [a[1] - 1.1, -1.6], color="#9aa0a6", lw=0.9, ls=":", zorder=7)
        top.text(cx, -2.0, value, ha="center", va="top", fontsize=12, fontweight="bold", color=NET[value])
        top.text(cx, -4.6, name, ha="center", va="top", fontsize=8, color="#555")

c = at(PARTS["C1"][2]["+"]), at(PARTS["C1"][2]["-"])
for p in c:
    top.plot([p[0], p[0] - 2.2], [p[1], p[1]], color="#9aa0a6", lw=2, zorder=8)
    leg(top, p)
x1, y1 = c[0][0] - 2.0, (c[0][1] + c[1][1]) / 2
top.add_patch(Rectangle((x1 - 11, y1 - 2.5), 11, 5, fc="#22509a", ec=INK, lw=1, zorder=10))
top.add_patch(Rectangle((x1 - 11, y1 + 1.1), 11, 1.4, fc="#dfe6f2", ec="none", zorder=11))
top.text(x1 - 5.5, y1 + 1.8, "−   −   −", fontsize=8, ha="center", va="center", zorder=12, fontweight="bold")
top.text(x1 - 5.5, y1 - 0.8, "C1  10 µF", fontsize=8.5, color="white", ha="center", va="center", zorder=12, fontweight="bold")
c = at(PARTS["C2"][2]["1"]), at(PARTS["C2"][2]["2"])
for p in c:
    top.plot([p[0], p[0] + 1.6], [p[1], p[1]], color="#9aa0a6", lw=2, zorder=8)
    leg(top, p)
top.add_patch(FancyBboxPatch((c[0][0] + 1.5, c[0][1] - 0.7), 4.2, 3.9, boxstyle="round,pad=0,rounding_size=0.8", fc="#e39a33", ec=INK, lw=0.9, zorder=10))
tag(top, c[0][0] + 5.2, 54.3, "C2  100 nF", fontsize=8.5)

s1, s2 = at(PARTS["SW1"][2]["1"]), at(PARTS["SW1"][2]["2"])
cx = s2[0]  # the body is centred on the middle lug; the clipped one would be to its right
top.add_patch(Rectangle((cx - 5.6, s1[1] - 2.9), 11.2, 5.8, fc="#2b2e33", ec=INK, lw=1, alpha=0.55, zorder=8))
leg(top, s1)
leg(top, s2)
top.plot([cx + 2.2, cx + 3.8], [s1[1] - 0.8, s1[1] + 0.8], color="#cfd3d8", lw=1.6, zorder=12)
top.plot([cx + 2.2, cx + 3.8], [s1[1] + 0.8, s1[1] - 0.8], color="#cfd3d8", lw=1.6, zorder=12)
tag(top, cx - 0.3, s1[1] - 5.0, "SW1  EG1201A, third lug clipped off", fontsize=8)

for pin, text, colour, end in (("+", "9 V snap RED", RED, (6.5, 57.2)), ("-", "9 V snap BLACK", INK, (72, 57.2))):
    p = at(PARTS["B1"][2][pin])
    top.plot([p[0], end[0]], [p[1], end[1] - 0.9], color=colour, lw=2.4, zorder=14 if pin == "-" else 7, solid_capstyle="round")
    top.add_patch(Circle(p, 0.6, fc=colour, ec="white", lw=0.8, zorder=15))
    top.text(*end, text, color=colour, fontsize=10, fontweight="bold", ha="center", va="bottom")
top.text(0, -8.2,
         "Anode (A) and cathode (K): D1 and D2 have the cathode on the right (column 15), D3 and D4 on the left (column 16).\n"
         "C1 lies flat toward column 1 with its striped − side in the − rail. The snap leads go in from underneath.",
         fontsize=10, va="top", color=INK)
top.set_xlim(-2, W + 2)
top.set_ylim(-13, 60)

# --- underside -----------------------------------------------------------------------------------
at = board(under, True, "Underside: turned over left to right, so column 1 is on the right. All eleven links go here")
for a, b, net in LINKS:
    pa, pb = at(a), at(b)
    pts = [pa, pb]
    if a == "H16":  # beside the D15 - D16 joint, not on top of it
        x = pa[0] - 1.2
        pts = [pa, (x, pa[1] - 1.5), (x, pb[1] + 1.5), pb]
    if a[:2] == "f-" and b[:2] == "b-":  # round the mounting hole
        x = pa[0] - 1.9
        pts = [pa, (x, pa[1] + 1.6), (x, pb[1] - 1.6), pb]
    under.plot(*zip(*pts), color="white", lw=7, zorder=9, solid_capstyle="round", solid_joinstyle="round")
    under.plot(*zip(*pts), color=NET[net], lw=4, zorder=10, solid_capstyle="round", solid_joinstyle="round")
    for p in (pa, pb):
        under.add_patch(Circle(p, 0.72, fc=NET[net], ec="white", lw=1, zorder=11))


def note(text, hole, dx, dy, net):
    x, y = at(hole)
    under.annotate(text, (x, y), (x + dx, y + dy), fontsize=9.5, fontweight="bold", color=NET[net], ha="center", va="center", zorder=20,
                   arrowprops=dict(arrowstyle="-", color=NET[net], lw=0.9),
                   bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=NET[net], lw=0.8))


note("CH1:  I13 – B8", "I13", 14, -9.5, "CH1")
note("CH4:  I18 – B23", "I18", -13, -9.5, "CH4")
note("I15 – I16", "I15", 9, 2.5, "+9V")
note("J16 – back + rail", "J16", -10, 2.5, "+9V")
note("H16 – C16", "H16", -6.3, -8.2, "+9V")
note("D15 – D16", "D15", 9, -2.2, "+9V")
for hole in ("f-3", "f-9", "f-14", "f-28"):
    x, y = at(hole)
    under.text(x, -1.4, f"B{hole[2:]} –\nfront −", fontsize=9, fontweight="bold", color=NET["GND"], ha="center", va="top")
    under.plot([x, x], [y - 0.8, -0.9], color=NET["GND"], lw=0.9, ls=":", zorder=7)
x, y = at("f-30")
under.text(x - 2.5, -1.4, "front − to\nback −, at 30", fontsize=9, fontweight="bold", color=NET["GND"], ha="center", va="top")
under.text(0, -7.6,
           "Use 30 AWG insulated wire, kept flat and never crossed on top of another. Red carries +9 V, black is GND.\n"
           "CH2 and CH3 need no link: their sensors share a strip with their contacts. Leave the front + rail empty.\n"
           "Nothing may stand more than 0.9 mm below the board. The copper on this side is bare.",
           fontsize=10, va="top", color=INK)
under.set_xlim(-2, W + 2)
under.set_ylim(-14, 53)

fig.subplots_adjust(hspace=0.06, left=0.02, right=0.98, top=0.97, bottom=0.01)
fig.savefig(HERE / "perfboard.png", dpi=130, bbox_inches="tight", facecolor="white")
fig.savefig(HERE / "perfboard.svg", bbox_inches="tight", facecolor="white", metadata={"Date": None})
print("ok")
