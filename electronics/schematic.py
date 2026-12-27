"""Draw the front-end schematic:  python3 schematic.py  ->  schematic.svg, schematic.png"""
import pathlib
import schemdraw
import schemdraw.elements as elm

HERE = pathlib.Path(__file__).parent
TOP, NODE, GND = 7.0, 3.6, -2.0   # +9 V rail, sensor node, ground rail (y)


def channel(d, x, name, sensor, r_bright, r_dim, jack):
    # Reverse-biased photodiode: anode (start) at the node, cathode (end) at +9 V.
    d.add(elm.Photodiode().endpoints((x, NODE), (x, TOP)).label(f"{sensor}\nBPW34", loc="bottom", ofst=0.3))
    d.add(elm.Dot().at((x, NODE)))
    d.add(elm.Label().at((x - 0.15, NODE + 0.35)).label(name, loc="left", fontsize=11))
    # Output to the scope test point (probe tip); probe ground goes on a GND test point.
    d.add(elm.Line().endpoints((x, NODE), (x + 2.6, NODE)))
    d.add(elm.Dot(open=True).at((x + 2.6, NODE)).label(jack, loc="right"))
    # Range switch pole: common at the node, throws to the two load resistors.
    d.add(elm.Line().endpoints((x, NODE), (x, NODE - 0.7)))
    sw = d.add(elm.SwitchSpdt2().down().anchor("a").at((x, NODE - 0.7)))
    bx, cx = x + 1.1, x - 1.1
    b, c = sw.absanchors["b"], sw.absanchors["c"]
    hi, lo = (b, c) if b[0] > c[0] else (c, b)
    d.add(elm.Line().endpoints(hi, (bx, hi[1])))
    d.add(elm.Line().endpoints(lo, (cx, lo[1])))
    d.add(elm.Resistor().endpoints((cx, lo[1]), (cx, GND)).label(f"{r_bright}\nBRIGHT", loc="top"))
    d.add(elm.Resistor().endpoints((bx, hi[1]), (bx, GND)).label(f"{r_dim}\nDIM", loc="bottom"))
    d.add(elm.Label().at((x + 0.45, NODE - 1.2)).label(f"S{'1' if name == 'CH1' else '2'} EG1218", loc="right", fontsize=10))


with schemdraw.Drawing(show=False) as d:
    d.config(fontsize=10, unit=2.0)
    # Supply
    d.add(elm.Battery().endpoints((0, GND), (0, TOP - 1.5)).label("B1  9 V", loc="bottom", ofst=0.3))
    d.add(elm.Label().at((0.35, TOP - 1.7)).label("+", fontsize=12))
    d.add(elm.Line().endpoints((0, TOP - 1.5), (0, TOP)))
    d.add(elm.Resistor().endpoints((0, TOP), (3, TOP)).label("R1 100 Ω"))
    d.add(elm.Dot().at((3, TOP)).label("+9V", loc="top"))
    d.add(elm.Capacitor(polar=True).endpoints((4, TOP), (4, GND)).label("C1\n10 µF", loc="bottom"))
    d.add(elm.Capacitor().endpoints((5.6, TOP), (5.6, GND)).label("C2\n100 nF", loc="bottom"))
    channel(d, 9.0, "CH1", "D1 sensor A", "R2 1 kΩ", "R3 100 kΩ", "TP1 CH1\n(red test point)")
    channel(d, 16.0, "CH2", "D2 sensor B", "R4 10 kΩ", "R5 1 MΩ", "TP2 CH2\n(red test point)")
    # Rails
    d.add(elm.Line().endpoints((3, TOP), (16.0, TOP)))
    d.add(elm.Line().endpoints((0, GND), (17.1, GND)))
    d.add(elm.Ground().at((0, GND)))
    d.add(elm.Label().at((0, GND - 1.6)).label(
        "S1 and S2 are independent SPDT slide switches: CH1 range 1 kΩ / 100 kΩ, CH2 range 10 kΩ / 1 MΩ.\n"
        "Photodiodes are reverse-biased (cathode to +9 V); each output = photocurrent × the selected resistor.\n"
        "Two black GND test points (TP3, TP4) for the probe ground clips, the battery minus and the optional copper-foil lining connect to the ground rail.",
        loc="right", fontsize=9, halign="left"))
    d.save(str(HERE / "schematic.svg"), transparent=False)
    d.save(str(HERE / "schematic.png"), dpi=160, transparent=False)
print("ok")
