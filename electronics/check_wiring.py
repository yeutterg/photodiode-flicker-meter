"""Trace the perfboard layout and compare it with the schematic:
    python3 check_wiring.py

Follows the board's own copper and the links in layout.py, and fails if a pin is
on the wrong net, two nets touch, a net is in two pieces, or a hole is used twice.
It checks the layout on paper only, so still do the meter check in the README.
"""
from layout import LINKS, PARTS, split, strip

# The schematic, as net -> the pins on it (see schematic.py)
SCHEMATIC = {
    "BATT+": {"B1.+", "SW1.1"},
    "SWITCHED": {"SW1.2", "R1.1"},
    "+9V": {"R1.2", "C1.+", "C2.1", "D1.K", "D2.K", "D3.K", "D4.K"},
    "CH1": {"D1.A", "R2.1", "TP1.1"},
    "CH2": {"D2.A", "R3.1", "TP2.1"},
    "CH3": {"D3.A", "R4.1", "TP3.1"},
    "CH4": {"D4.A", "R5.1", "TP4.1"},
    "GND": {"B1.-", "C1.-", "C2.2", "R2.2", "R3.2", "R4.2", "R5.2", "TP5.1", "TP6.1"},
}

parent = {}


def find(a):
    parent.setdefault(a, a)
    while parent[a] != a:
        a = parent[a]
    return a


def join(a, b):
    parent[find(a)] = find(b)


problems = []
used = {}
pins = {f"{name}.{pin}": hole for name, (_, _, legs) in PARTS.items() for pin, hole in legs.items()}
for what, hole in [*pins.items(), *((f"link {a}-{b}", h) for a, b, _ in LINKS for h in (a, b))]:
    row, col = split(hole)
    if not 1 <= col <= 30:
        problems.append(f"{what}: there is no hole {hole}")
    if hole in used:
        problems.append(f"{what} and {used[hole]} both use hole {hole}")
    used[hole] = what

for a, b, _ in LINKS:
    join(strip(a), strip(b))
for name, (kind, _, legs) in PARTS.items():
    if kind == "testpoint":  # one piece of metal with two legs
        join(strip(legs["1"]), strip(legs["2"]))

traced = {}
for pin, hole in pins.items():
    traced.setdefault(find(strip(hole)), set()).add(pin)
second_legs = {f"{n}.2" for n, (kind, _, _) in PARTS.items() if kind == "testpoint"}
groups = [g - second_legs for g in traced.values()]

for net, want in SCHEMATIC.items():
    got = [g for g in groups if g & want]
    if got != [want]:
        problems.append(f"{net}: wanted {sorted(want)}, traced {[sorted(g) for g in got]}")
for a, b, net in LINKS:
    here = next((g for root, g in traced.items() if root == find(strip(a))), set())
    if not here & SCHEMATIC[net]:
        problems.append(f"link {a}-{b} is labelled {net} but isn't on it")

for net in SCHEMATIC:
    print(f"{net:9}", ", ".join(f"{p} {pins[p]}" for p in sorted(SCHEMATIC[net])))
if problems:
    raise SystemExit("\nWRONG:\n" + "\n".join(problems))
print(f"\nok: {len(SCHEMATIC)} nets match the schematic, {len(used)} holes, none used twice")
