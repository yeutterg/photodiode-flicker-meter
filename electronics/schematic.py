"""Draw the front-end schematic:
    uv run --with schemdraw --with matplotlib python3 schematic.py  ->  schematic.svg, schematic.png
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

HERE = pathlib.Path(__file__).parent
TOP, NODE, GND = 7.0, 3.0, -1.5   # +9 V rail, sensor node, ground rail (y)
CHANNELS = [  # name, diode, resistor, test point
    ("CH1", "D1", "R2 1 kΩ", "TP1"),
    ("CH2", "D2", "R3 10 kΩ", "TP2"),
    ("CH3", "D3", "R4 100 kΩ", "TP3"),
    ("CH4", "D4", "R5 1 MΩ", "TP4"),
]


def channel(d, x, name, diode, res, tp):
    # Reverse-biased photodiode: anode at the node, cathode at +9 V.
    d.add(elm.Photodiode().endpoints((x, NODE), (x, TOP)).label(f"{diode}\nBPW34", loc="bottom", ofst=0.3))
    d.add(elm.Dot().at((x, NODE)))
    d.add(elm.Resistor().endpoints((x, NODE), (x, GND)).label(res, loc="bottom", ofst=0.2))
    d.add(elm.Line().endpoints((x, NODE), (x + 1.6, NODE)))
    d.add(elm.Dot(open=True).at((x + 1.6, NODE)).label(f"{tp}\n{name}", loc="top", ofst=0.15))


with schemdraw.Drawing(show=False) as d:
    d.config(fontsize=10, unit=2.0)
    d.add(elm.Battery().endpoints((0, GND), (0, TOP - 1.5)).label("B1  9 V", loc="bottom", ofst=0.3))
    d.add(elm.Label().at((0.35, TOP - 1.7)).label("+", fontsize=12))
    d.add(elm.Line().endpoints((0, TOP - 1.5), (0, TOP)))
    d.add(elm.Switch().endpoints((0, TOP), (2.2, TOP)).label("SW1\npower", loc="top"))
    d.add(elm.Resistor().endpoints((2.2, TOP), (5, TOP)).label("R1 100 Ω"))
    d.add(elm.Dot().at((5, TOP)).label("+9V", loc="top"))
    d.add(elm.Capacitor(polar=True).endpoints((6, TOP), (6, GND)).label("C1\n10 µF", loc="bottom"))
    d.add(elm.Capacitor().endpoints((7.6, TOP), (7.6, GND)).label("C2\n100 nF", loc="bottom"))
    xs = [10.0 + 4.0 * i for i in range(len(CHANNELS))]
    for x, ch in zip(xs, CHANNELS):
        channel(d, x, *ch)
    d.add(elm.Line().endpoints((5, TOP), (xs[-1], TOP)))
    d.add(elm.Line().endpoints((0, GND), (xs[-1] + 2.5, GND)))
    d.add(elm.Ground().at((0, GND)))
    d.add(elm.Dot(open=True).at((xs[-1] + 2.5, GND)).label("TP5, TP6\nGND", loc="right"))
    d.add(elm.Label().at((0, GND - 1.6)).label(
        "Four identical channels, all live at once; only the load resistor differs. Each output = that sensor's photocurrent × its resistor.\n"
        "Photodiodes are reverse-biased (cathode to +9 V). TP1-TP4: red test points (probe tips). TP5, TP6: black test points (probe grounds). SW1: power slide switch, worked by the sliding sensor door.\n"
        "Every probe ground is tied together inside the scope, so one GND clip is enough; a second, nearby one keeps leads short.",
        loc="right", fontsize=9, halign="left"))
    d.save(str(HERE / "schematic.svg"), transparent=False)
    d.save(str(HERE / "schematic.png"), dpi=160, transparent=False)
print("ok")
