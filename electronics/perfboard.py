"""Draw the wiring on an Adafruit Perma-Proto half-size board (top view).

    uv run --with matplotlib python3 perfboard.py  ->  perfboard.png, perfboard.svg

The Perma-Proto is laid out like a half-size breadboard: 30 numbered columns;
holes a-e of one column are joined, f-j likewise; a +/- rail pair runs along
each long edge. Top and bottom rails are NOT joined (a jumper does that here).
Coordinates match enclosure/flicker-meter.scad. Four photodiodes sit in a
tight cluster: anodes in columns 14 and 18, all cathodes in column 16. Each
BPW34 lies across two columns (its legs are 5.1 mm apart):
  D1 row c -> CH1 (1 k), D2 row e -> CH2 (10 k)    upper half
  D3 row f -> CH3 (100 k), D4 row h -> CH4 (1 M)   lower half
Upper and lower columns are separate strips, so column 14 top is CH1 and
column 14 bottom is CH3, and so on.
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
COL_A, COL_K, COL_B = 14, 16, 18
# Test points sit in the enclosure's front side wall, 9 mm in front of the
# board's lower edge, at these x positions (board coordinates; matches tp_x in
# enclosure/flicker-meter.scad).
TP_Y = -9.0
TP_XS = [13.15 + 11.0 * i for i in range(6)]
TP_NAMES = ["GND", "CH1", "CH2", "CH3", "CH4", "GND"]


def h(col, row):
    return (X0 + (col - 1) * P, ROWS[row])


RED, BLK, YEL, BLU, GRN, PUR = "#d62728", "#222222", "#e6b800", "#1f77b4", "#2ca02c", "#9467bd"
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


def photodiode(acol, row, name):
    a, k = h(acol, row), h(COL_K, row)
    cx, cy = (a[0] + k[0]) / 2, a[1]
    ax.add_patch(Rectangle((cx - 2.7, cy - 2.15), 5.4, 4.3, fc="#222", ec="#ccc", lw=1, zorder=8))
    ax.add_patch(Rectangle((cx - 1.5, cy - 1.5), 3.0, 3.0, fc="#7a5cff", ec="none", alpha=0.8, zorder=9))
    for p in (a, k):
        ax.add_patch(Circle(p, 0.45, fc="#ddd", ec="black", lw=0.5, zorder=10))
    ax.text(a[0], cy + 0.1, "A", fontsize=5.5, color="white", ha="center", va="bottom", zorder=11)
    ax.text(k[0], cy + 0.1, "K", fontsize=5.5, color="white", ha="center", va="bottom", zorder=11)
    right = acol > COL_K
    ax.text(cx + (3.1 if right else -3.1), cy, name, fontsize=7, color="white", ha="left" if right else "right",
            va="center", zorder=10, fontweight="bold")
    dashed_rect(cx, cy, 4.4, 4.4, "", color="#ccf")


def test_point(x, y, label, color):
    ax.add_patch(Circle((x, y), 1.6, fc=color, ec="black", lw=1, zorder=8))
    ax.add_patch(Circle((x, y), 0.7, fc="white", ec="black", lw=0.5, zorder=9))
    ax.text(x, y - 2.4, label, ha="center", va="top", fontsize=8, fontweight="bold", zorder=9)


# --- supply ---------------------------------------------------------------------------
# battery red goes through the power switch (SW1, left end wall) first
SW = (-9.0, 25.4)
ax.add_patch(Rectangle((SW[0] - 3.4, SW[1] - 6.35), 6.86, 12.7, fc="#333", ec="black", lw=1, zorder=7))
for dy in (-3.96, 0, 3.96):
    ax.add_patch(Circle((SW[0] + 1.8, SW[1] + dy), 0.8, fc="#ccc", ec="black", lw=0.5, zorder=8))
ax.text(SW[0], SW[1] - 8.2, "SW1 power\n(left wall,\nunder board)", ha="center", va="top", fontsize=7)
wire((h(2, "a")[0] - 6, 60), (SW[0] + 1.8, SW[1] - 3.96), RED, via=(SW[0] + 4.6, SW[1] - 3.96))
ax.text(h(2, "a")[0] - 6, 60.8, "9 V snap RED", ha="center", fontsize=7.5)
wire((SW[0] + 1.8, SW[1]), h(2, "a"), RED)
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
# join the top and bottom rails (they are separate on this board)
wire(h(30, "T+"), h(30, "B+"), RED, via=(h(30, "T+")[0] + 2.6, 25.4))
wire(h(29, "T-"), h(29, "B-"), BLK, via=(h(29, "T-")[0] + 4.2, 25.4))

# --- sensors and channels ---------------------------------------------------------------------
ax.plot([-6, 87.3], [TP_Y, TP_Y], color="#777", lw=7, alpha=0.45, solid_capstyle="round", zorder=2)
ax.text(87.8, TP_Y, "front wall\nof the box", fontsize=7, color="#444", va="center")
for acol, row, name, rname, val, rrow, rail, trow, ti, dx, wc in (
        (COL_A, "c", "D1", "R2", "1k", "a", "T-", "b", 1, -1.27, YEL),
        (COL_B, "e", "D2", "R3", "10k", "a", "T-", "b", 2, 1.6, BLU),
        (COL_A, "f", "D3", "R4", "100k", "j", "B-", "i", 3, 1.27, GRN),
        (COL_B, "h", "D4", "R5", "1M", "j", "B-", "i", 4, 0.9, PUR)):
    photodiode(acol, row, name)
    resistor(h(acol, rrow), h(acol, rail), rname, val, label_dx=-1.4)
    p0 = h(acol, trow)
    x1 = p0[0] + dx
    end = (TP_XS[ti], TP_Y + 1.6)
    ax.plot([p0[0], x1, x1, end[0]], [p0[1], p0[1] - 0.8, -2.0 - 0.8 * ti, end[1]], color=wc, lw=3,
            solid_capstyle="round", solid_joinstyle="round", zorder=5)
    dot(p0, wc)
    dot(end, wc)
for i, n in enumerate(TP_NAMES):
    test_point(TP_XS[i], TP_Y, n, "#222" if n == "GND" else "#d33")
wire(h(COL_K, "a"), h(COL_K, "T+"), RED)       # upper cathodes (D1, D2) to +9 V
wire(h(COL_K, "j"), h(COL_K, "B+"), RED)       # lower cathodes (D3, D4) to +9 V
wire(h(6, "B-"), (TP_XS[0], TP_Y + 1.6), BLK)
wire(h(27, "B-"), (TP_XS[5], TP_Y + 1.6), BLK)

ax.set_xlim(-16, 92)
ax.set_ylim(-34, 66)
ax.set_title("Four-channel photodiode flicker meter: wiring on an Adafruit Perma-Proto half-size (top view, parts side)", fontsize=12)
ax.text(-13, -16,
        "Four channels, all live: each photodiode's anode strip is that channel's node, with its load resistor to the - rail and a wire to its red test point.\n"
        "Upper half: D1 (row c) feeds CH1 through 1 k, D2 (row e) feeds CH2 through 10 k. Lower half: D3 (row f) feeds CH3 through 100 k, D4 (row h) feeds CH4 through 1 M.\n"
        "All cathodes (K, the leg by the marked corner) are in column 16; a short red jumper takes each half's column 16 to its + rail.\n"
        "Red and black jumpers at columns 29-30 join the top and bottom rails, which are separate on this board.\n"
        "Power: battery red to SW1's bottom lug (nearest the floor), centre lug to column 2 row a. A toggle joins the centre to the lug opposite the lever, so lever up = on.\n"
        "Test points snap into the box's front wall, in a row GND, CH1, CH2, CH3, CH4, GND; solder ~6 cm wires from them to the board (the drawn routes are only a guide).\n"
        "Wire colours: red +9 V, black GND, yellow CH1, blue CH2, green CH3, purple CH4. Lay resistors flat: everything must stay under 3.2 mm except in the dashed relief zone.",
        fontsize=8, va="top")
fig.savefig(HERE / "perfboard.png", dpi=150, bbox_inches="tight")
fig.savefig(HERE / "perfboard.svg", bbox_inches="tight")
print("ok")
