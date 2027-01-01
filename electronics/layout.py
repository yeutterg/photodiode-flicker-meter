"""Where every part and wire goes on the Adafruit Perma-Proto half-size board (1609).

The one source for perfboard.py (draws it) and check_wiring.py (traces it).

Board held parts side up, contacts toward you: column 1 is on the left, and the
letters are the ones printed on the board, A nearest you and J at the back.
Holes A-E of one column are joined, F-J likewise. A rail pair runs along each
long edge; on both, + and - are where the board prints them:
    front pair: - is the inner rail (beside row A), + the outer one
    back pair:  + is the inner rail (beside row J), - the outer one
A hole is "J13" (row, column), or "b-15" / "b+15" / "f-3" / "f+3" for a rail
(back or front, + or -, beside that column).
"""

P = 2.54
X0 = 3.81  # column 1, from the board's left edge
Y = {"f+": 3.81, "f-": 6.35, "b+": 44.45, "b-": 46.99}  # from the front edge
Y.update({r: 11.43 + i * P for i, r in enumerate("ABCDE")})
Y.update({r: 29.21 + i * P for i, r in enumerate("FGHIJ")})
BOARD = (81.28, 50.8)
MOUNTS = [(3.81, 25.4), (77.47, 25.4)]


def split(hole):
    """'J13' -> ('J', 13), 'b-15' -> ('b-', 15)"""
    n = 2 if hole[0] in "bf" else 1
    return hole[:n], int(hole[n:])


def xy(hole):
    row, col = split(hole)
    return X0 + (col - 1) * P, Y[row]


def strip(hole):
    """The piece of copper that a hole belongs to."""
    row, col = split(hole)
    if row in Y and len(row) == 2:
        return {"f+": "front + rail", "f-": "front - rail", "b+": "back + rail", "b-": "back - rail"}[row]
    return f"{'A-E' if row in 'ABCDE' else 'F-J'} of column {col}"


# name: (kind, value, {pin: hole}). A test point is one piece of metal with a leg in each of its two holes.
PARTS = {
    "D1": ("photodiode", "BPW34", {"A": "F13", "K": "F15"}),
    "D2": ("photodiode", "BPW34", {"A": "E13", "K": "E15"}),
    "D3": ("photodiode", "BPW34", {"A": "E18", "K": "E16"}),
    "D4": ("photodiode", "BPW34", {"A": "F18", "K": "F16"}),
    "R1": ("resistor", "100R", {"1": "J8", "2": "b+11"}),
    "R2": ("resistor", "1k", {"1": "J13", "2": "b-15"}),
    "R3": ("resistor", "10k", {"1": "C13", "2": "C9"}),
    "R4": ("resistor", "100k", {"1": "C18", "2": "C14"}),
    "R5": ("resistor", "1M", {"1": "J18", "2": "b-20"}),
    "C1": ("electrolytic", "10uF", {"+": "b+7", "-": "b-7"}),
    "C2": ("ceramic", "100nF", {"1": "b+24", "2": "b-24"}),
    "SW1": ("switch", "EG1201A", {"1": "G7", "2": "G8"}),
    "TP5": ("testpoint", "GND", {"1": "A2", "2": "A3"}),
    "TP1": ("testpoint", "CH1", {"1": "A7", "2": "A8"}),
    "TP2": ("testpoint", "CH2", {"1": "A12", "2": "A13"}),
    "TP3": ("testpoint", "CH3", {"1": "A17", "2": "A18"}),
    "TP4": ("testpoint", "CH4", {"1": "A22", "2": "A23"}),
    "TP6": ("testpoint", "GND", {"1": "A27", "2": "A28"}),
    "B1": ("battery", "9V", {"+": "J7", "-": "b-26"}),
}

# Insulated 30 AWG links, all on the underside: (from, to, what it carries)
LINKS = [
    ("I13", "B8", "CH1"),
    ("I18", "B23", "CH4"),
    ("I15", "I16", "+9V"),
    ("D15", "D16", "+9V"),
    ("H16", "C16", "+9V"),
    ("J16", "b+16", "+9V"),
    ("B3", "f-3", "GND"),
    ("B9", "f-9", "GND"),
    ("B14", "f-14", "GND"),
    ("B28", "f-28", "GND"),
    ("f-30", "b-30", "GND"),
]
