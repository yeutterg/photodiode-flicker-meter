"""Draw the wiring on an Adafruit Perma-Proto half-size board (top view).

    uv run --with matplotlib python3 perfboard.py  ->  perfboard.png, perfboard.svg

The Perma-Proto is laid out like a half-size breadboard: 30 numbered columns;
holes a-e of one column are joined, f-j likewise; a +/- rail pair runs along
each long edge. Top and bottom rails are NOT joined (a jumper does that here).
Coordinates match enclosure/flicker-meter.scad: CH1 lives in column 10, CH2 in
column 24, the range switches in row b; each photodiode lies in row g of the
lower half, anode in the channel's column, cathode two columns over (its legs
are 5.1 mm apart), and a short jumper crosses the centre gap to the node.
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

HERE = pathlib.Path(__file__).parent
P = 2.54
X0 = 3.5
# 0.1" grid; rows e and f are 0.3" apart across the centre gap.
ROWS = {"T-": 46.99, "T+": 44.45}
for i, r in enumerate("abcde"):
    ROWS[r] = 39.37 - i * P
for i, r in enumerate("fghij"):
    ROWS[r] = 21.59 - i * P
ROWS.update({"B+": 6.35, "B-": 3.81})
CH1, CH2 = 10, 24
TP_Y = 50.8 + 3.0          # test points in the lid, just past the board edge


def h(col, row):
    return (X0 + (col - 1) * P, ROWS[row])


RED, BLK, YEL, BLU = "#d62728", "#222222", "#e6b800", "#1f77b4"
fig, ax = plt.subplots(figsize=(15, 10.5))
ax.set_aspect("equal")
ax.axis("off")

# --- board -------------------------------------------------------------------
ax.add_patch(FancyBboxPatch((0, 0), 81.3, 50.8, boxstyle="round,pad=0,rounding_size=2", fc="#2f6f3e", ec="#1d4a28", lw=2))
for mx in (3.8, 77.5):
    ax.add_patch(Circle((mx, 25.4), 1.6, fc="white", ec="#999"))
for r, c in (("T-", "#3a7bd5"), ("T+", "#e05555"), ("B+", "#e05555"), ("B-", "#3a7bd5")):
    ax.plot([X0 - 1, X0 + 29 * P + 1], [ROWS[r]] * 2, color=c, lw=6, alpha=0.35, solid_capstyle="round")
    ax.text(X0 - 2.6, ROWS[r], r[1], color=c, fontsize=12, fontweight="bold", ha="center", va="center")
for col in range(1, 31):
    x = h(col, "a")[0]
    for grp in ("abcde", "fghij"):
        ax.plot([x, x], [ROWS[grp[0]], ROWS[grp[-1]]], color="#c8a24a", lw=4, alpha=0.35)
    for r in ROWS:
        ax.add_patch(Circle(h(col, r), 0.42, fc="#d9c27a", ec="#8a7330", lw=0.5))
for col in (1, 5, 10, 15, 20, 24, 30):
    ax.text(h(col, "a")[0], 41.2, str(col), ha="center", fontsize=7, color="white")
for r in "abcdefghij":
    ax.text(X0 - 2.2, ROWS[r], r, ha="center", va="center", fontsize=7, color="white")

# --- enclosure outline features (dashed): lid windows and test points ----------
def dashed_rect(cx, cy, w, hh, text, color="white"):
    ax.add_patch(Rectangle((cx - w / 2, cy - hh / 2), w, hh, fill=False, ec=color, ls="--", lw=1.0, zorder=3))
    if text:
        ax.text(cx, cy + hh / 2 + 0.5, text, ha="center", va="bottom", fontsize=6.5, color=color, zorder=3)


# --- drawing helpers --------------------------------------------------------------
def dot(p, color, z=6):
    ax.add_patch(Circle(p, 0.55, fc=color, ec="black", lw=0.6, zorder=z))


def wire(a, b, color, z=5, via=None):
    pts = [a] + ([via] if via else []) + [b]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=3, solid_capstyle="round", zorder=z)
    dot(a, color, z + 1)
    dot(b, color, z + 1)


BANDS = {"100R": ["#7b3f00", "#111", "#111", "#111", "#7b3f00"], "1k": ["#7b3f00", "#111", "#111", "#7b3f00", "#7b3f00"],
         "10k": ["#7b3f00", "#111", "#111", "#d00", "#7b3f00"], "100k": ["#7b3f00", "#111", "#111", "#f80", "#7b3f00"],
         "1M": ["#7b3f00", "#111", "#111", "#ee0", "#7b3f00"]}


def resistor(a, b, name, value, z=7, label_dx=1.8):
    ax.plot([a[0], b[0]], [a[1], b[1]], color="#aaa", lw=1.6, zorder=z)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    vertical = abs(a[0] - b[0]) < abs(a[1] - b[1])
    w, hh = (1.9, 5.2) if vertical else (5.2, 1.9)
    ax.add_patch(FancyBboxPatch((mx - w / 2, my - hh / 2), w, hh, boxstyle="round,pad=0,rounding_size=0.8",
                                fc="#7fb3d5", ec="black", lw=0.8, zorder=z + 1))
    for i, c in enumerate(BANDS[value]):
        off = -1.6 + i * 0.8
        if vertical:
            ax.add_patch(Rectangle((mx - w / 2, my + off), w, 0.4, fc=c, ec="none", zorder=z + 2))
        else:
            ax.add_patch(Rectangle((mx + off, my - hh / 2), 0.4, hh, fc=c, ec="none", zorder=z + 2))
    for p in (a, b):
        ax.add_patch(Circle(p, 0.5, fc="#bbb", ec="black", lw=0.6, zorder=z + 2))
    ax.text(mx + label_dx, my, f"{name}\n{value}", fontsize=6.5, color="white", ha="left" if label_dx > 0 else "right",
            va="center", zorder=9, fontweight="bold")


def slide_switch(col, name, left_val, right_val):
    cx, cy = h(col, "b")
    ax.add_patch(Rectangle((cx - 5.8, cy - 2.0), 11.6, 4.0, fc="#111", ec="#888", lw=1, zorder=8))
    ax.add_patch(Rectangle((cx - 2.25, cy - 1.0), 2.0, 2.0, fc="#666", ec="#bbb", lw=0.8, zorder=9))
    for dc in (-1, 0, 1):
        ax.add_patch(Circle(h(col + dc, "b"), 0.45, fc="#ddd", ec="black", lw=0.5, zorder=10))
    ax.text(cx, cy - 2.4, f"{name} (EG1218)", ha="center", va="top", fontsize=7, color="white", zorder=10, fontweight="bold")
    ax.text(cx - 6.1, cy - 0.3, f"{left_val} ", ha="right", va="center", fontsize=6.5, color="#ffd27f", zorder=10,
            bbox=dict(fc="#2f6f3e", ec="none", pad=0.3))
    ax.text(cx + 6.1, cy - 0.3, f" {right_val}", ha="left", va="center", fontsize=6.5, color="#ffd27f", zorder=10,
            bbox=dict(fc="#2f6f3e", ec="none", pad=0.3))


def photodiode(col, name):
    a, k = h(col, "g"), h(col + 2, "g")
    cx, cy = (a[0] + k[0]) / 2, a[1]
    ax.add_patch(Rectangle((cx - 2.7, cy - 2.15), 5.4, 4.3, fc="#222", ec="#ccc", lw=1, zorder=8))
    ax.add_patch(Rectangle((cx - 1.5, cy - 1.5), 3.0, 3.0, fc="#7a5cff", ec="none", alpha=0.8, zorder=9))
    for p in (a, k):
        ax.add_patch(Circle(p, 0.45, fc="#ddd", ec="black", lw=0.5, zorder=10))
    ax.text(a[0], cy - 3.0, "A", fontsize=6, color="white", ha="center", va="top", zorder=10)
    ax.text(k[0], cy - 3.0, "K", fontsize=6, color="white", ha="center", va="top", zorder=10)
    ax.text(cx - 3.2, cy, name, fontsize=7, color="white", ha="right", va="center", zorder=10, fontweight="bold")


def test_point(x, label, color):
    ax.add_patch(Circle((x, TP_Y), 1.6, fc=color, ec="black", lw=1, zorder=8))
    ax.add_patch(Circle((x, TP_Y), 0.7, fc="white", ec="black", lw=0.5, zorder=9))
    ax.text(x, TP_Y + 2.2, label, ha="center", va="bottom", fontsize=8, fontweight="bold", zorder=9)


# --- supply ---------------------------------------------------------------------------
wire((h(2, "a")[0] - 6, 60), h(2, "a"), RED)
ax.text(h(2, "a")[0] - 6, 60.8, "9 V snap RED", ha="center", fontsize=7.5)
wire((h(3, "T-")[0] - 13, 57), h(3, "T-"), BLK)
ax.text(h(3, "T-")[0] - 13, 57.8, "9 V snap BLACK", ha="center", fontsize=7.5)
resistor(h(2, "c"), h(4, "T+"), "R1", "100R", label_dx=1.6)
# C1 and C2 lie flat in the lid's relief zone (columns 4-6)
for col, name, fc in ((5, "C2\n100nF", "#e8a33d"), (6, "C1 10µF\n(- leg to -)", "#1b3f8b")):
    p1, p2 = h(col, "T+"), h(col, "T-")
    ax.add_patch(Rectangle((p1[0] - 0.9, p1[1] - 0.4), 1.8, p2[1] - p1[1] + 0.8, fc=fc, ec="black", lw=0.8, zorder=8))
    ax.text(p1[0] + 0.9 if col == 6 else p1[0] - 1.0, p1[1] - 2.0, name, fontsize=5.8, color="white",
            ha="left" if col == 6 else "right", va="top", zorder=9)
dashed_rect(10.5, 44.5, 13, 11, "", color="#9ad")
ax.text(-1.5, 40.0, "dashed box:\nlid relief,\ncaps lie\nflat here", fontsize=6, color="#557", ha="right", va="center")
# top + rail to bottom + rail (they are separate on this board)
wire(h(30, "T+"), h(30, "B+"), RED, via=(h(30, "T+")[0] + 2.6, 25.4))

# --- channels ------------------------------------------------------------------------------
for col, chan, sname, dname, rl, rr, vl, vr, wc in (
        (CH1, "CH1", "S1", "D1\nsensor A", "R2", "R3", "1k", "100k", YEL),
        (CH2, "CH2", "S2", "D2\nsensor B", "R4", "R5", "10k", "1M", BLU)):
    slide_switch(col, sname, vl, vr)
    resistor(h(col - 1, "a"), h(col - 1, "T-"), rl, vl, label_dx=-1.4)
    resistor(h(col + 1, "a"), h(col + 1, "T-"), rr, vr, label_dx=1.4)
    photodiode(col, dname)
    wire(h(col, "e"), h(col, "f"), wc)                       # node strip to the anode strip, across the gap
    wire(h(col + 2, "j"), h(col + 2, "B+"), RED)             # cathode strip to +9 V
    wire(h(col, "a"), (h(col, "a")[0], TP_Y - 1.6), wc)      # node to the lid test point
    test_point(h(col, "a")[0], chan, "#d33")
    dashed_rect(h(col + 1, "g")[0], ROWS["g"], 6.5, 6.5, "lid window", color="#ccf")
for gx, gcol in ((h(CH1, "a")[0] - 9, 7), (h(CH2, "a")[0] + 9, 28)):
    wire(h(gcol, "T-"), (gx, TP_Y - 1.6), BLK, via=(gx, ROWS["T-"] + 1.5) if abs(gx - h(gcol, 'T-')[0]) > 0.5 else None)
    test_point(gx, "GND", "#222")

ax.set_xlim(-14, 92)
ax.set_ylim(-17, 66)
ax.set_title("Photodiode flicker meter: wiring on an Adafruit Perma-Proto half-size (top view, parts side)", fontsize=12)
ax.text(-13, -4,
        "How it works: each sensor node strip (column 10 = CH1, column 24 = CH2) joins the photodiode anode, the switch's middle pin "
        "and the wire up to that channel's test point.\n"
        "The switch's outer pins sit in the neighbouring columns; each one has its own load resistor down to the - rail. "
        "Slider toward a value = that resistor (check with a meter).\n"
        "Each photodiode lies in row g: anode (A) in the channel's lower strip, which a short jumper joins to the node across the centre gap; cathode (K, the marked leg)\n"
        "two columns over, jumpered to the bottom + rail. A red jumper at column 30 joins the top and bottom + rails (they are separate on this board).\n"
        "Test points (red CH1/CH2, black GND) snap into the lid just past the top edge of the board; run short wires up to them before "
        "closing the lid.\n"
        "Wire colours: red +9 V, black GND, yellow CH1, blue CH2. Resistors: 1/4 W, laid flat (everything on the board must stay "
        "under 3.2 mm, except in the dashed relief zone).",
        fontsize=8, va="top")
fig.savefig(HERE / "perfboard.png", dpi=150, bbox_inches="tight")
fig.savefig(HERE / "perfboard.svg", bbox_inches="tight")
print("ok")
