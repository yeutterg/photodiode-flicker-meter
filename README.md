# Photodiode flicker meter

A four-channel light sensor for an oscilloscope. Four BPW34 photodiodes turn
light into voltages your scope probes can clip onto, so you can see the
waveform of an LED lamp, a dimmer, or a display backlight: PWM frequency,
duty cycle, ripple, steps in a fade.

- Four fixed channels, all live at once, each with a different gain (1 kΩ,
  10 kΩ, 100 kΩ, 1 MΩ). No range switches: clip onto whichever channels you need.
  A 4-channel scope sees all of them; a 2-channel scope picks any two.
- The four sensors sit in a tight cluster (about 10 × 23 mm), so they all see
  the same light.
- Battery powered (9 V), so there is no mains hum in the measurement, with a
  power slide switch on the end wall.
- Scope probes hook onto test-point loops in a row on the front side wall
  (GND, CH1–CH4, GND), so probes and cables stay out of the light path and
  every probe has a short ground lead; no BNC cables needed.
- 3D-printed enclosure with a slide-off sensor cover (closed = dark
  reference), a battery behind a removable door, and a 1/4"-20 tripod mount.

![In use: sensor door open, test points fitted](enclosure/renders/showcase.png)

## How it works

![Schematic](electronics/schematic.png)

Each photodiode is reverse-biased from the 9 V battery (cathode to +9 V,
through a 100 Ω / 10 µF / 100 nF filter). Light makes a current flow through
the diode into its load resistor to ground; the voltage across that resistor
is what the scope sees:

    V_out = photocurrent × R_load

A BPW34 gives very roughly 50–70 µA per 1000 lux of white LED light (it is
most sensitive in the near infrared, so treat it as a relative measurement,
not a lux meter).

| Channel | R_load | Bandwidth with a 10× probe (~15 pF) | Use |
|---|---|---|---|
| CH1 | 1 kΩ | ~3 MHz (diode-limited) | Bright light, fast edges |
| CH2 | 10 kΩ | ~400 kHz | Bright to medium light |
| CH3 | 100 kΩ | ~40 kHz | Medium to dim light |
| CH4 | 1 MΩ | ~4 kHz | Very dim light, slow ripple |

Bandwidth is about 1 / (2π · R_load · C), where C is the photodiode
capacitance (about 25 pF at 9 V) plus the probe's. A higher resistor gives
more signal but less bandwidth. With the 1 MΩ range, use a 10× probe, not
1×: a 1× probe and its cable add around 100 pF and cut the bandwidth to about
1.5 kHz. A channel's output saturates near 9 V; if its trace flattens at the
top, move the probe to a lower-resistance channel.

Why four sensors instead of one sensor with a range switch or several taps:
one photodiode can only feed one load. Stacking resistors in series and
tapping between them makes every tap as slow as the largest resistor, which
throws away the fast range. Separate sensors keep each channel's full
bandwidth, and all four ranges are available at once.

## Parts

You need these plus a soldering iron, some solder and a 3D printer.

### DigiKey

| Qty | Part | Manufacturer part | DigiKey part | Price each (qty 1, Dec 2026) |
|---|---|---|---|---|
| 5 | Photodiode (1 spare) | Vishay BPW34 | [751-1015-ND](https://www.digikey.com/en/products/detail/vishay-semiconductor-opto-division/BPW34/1681149) | $1.37 |
| 4 | Test point, red (CH1–CH4) | Keystone 5010 | [36-5010-ND](https://www.digikey.com/en/products/detail/keystone-electronics/5010/255332) | $0.29 |
| 2 | Test point, black (GND) | Keystone 5011 | [36-5011-ND](https://www.digikey.com/en/products/detail/keystone-electronics/5011/255333) | $0.28 |
| 1 | 9 V alkaline battery (6LF22) | Panasonic 6LF22XWA/B (or Energizer EN22) | 11-6LF22XWA/B-ND ([EN22](https://www.digikey.com/en/products/detail/energizer-battery-company/EN22/704825)) | ~$2–3 |
| 1 | Power switch, panel-mount slide SPDT, 5.5 mm actuator, solder lugs | E-Switch EG1201A (EG1201 has a 4 mm actuator that only stands 2 mm proud; it works but is harder to push) | [EG1201A](https://www.digikey.com/en/products/detail/e-switch/EG1201A/101723) ([EG1201](https://www.digikey.com/en/products/detail/e-switch/EG1201/101720)) | ~$0.84 |
| 1 | 9 V battery snap | Keystone 233 | [36-233-ND](https://www.digikey.com/en/products/detail/keystone-electronics/233/68726) | $0.69 |
| 1 | Resistor 100 Ω, ¼ W 1 % | Yageo MFR-25FBF52-100R | 100XBK-ND | $0.10 |
| 1 | Resistor 1 kΩ, ¼ W 1 % | Yageo MFR-25FBF52-1K (or TE LR1F1K0) | 1.00KXBK-ND (A105951CT-ND) | $0.10 |
| 1 | Resistor 10 kΩ, ¼ W 1 % | Yageo MFR-25FBF52-10K | 10.0KXBK-ND | $0.10 |
| 1 | Resistor 100 kΩ, ¼ W 1 % | Yageo MFR-25FBF52-100K (or TE LR1F100K) | 100KXBK-ND (A105945CT-ND) | $0.10 |
| 1 | Resistor 1 MΩ, ¼ W 1 % | Yageo MFR-25FBF52-1M | 1.00MXBK-ND | $0.10 |
| 1 | Capacitor 10 µF, 25 V or more | TDK FG28X5R1E106MRT06 (any 10 µF works) | 445-181284-1-ND | $0.50 |
| 1 | Capacitor 100 nF, 50 V | TDK FG28X7R1H104KNT06 (any 100 nF works) | 445-173588-1-ND | $0.27 |
| 1 | Perfboard, half-size breadboard layout | Adafruit Perma-Proto half (1609) | [1528-1195-ND](https://www.digikey.com/en/products/detail/adafruit-industries-llc/1609/5353655) | $4.50 |

Resistors, capacitors, battery and board are common: use what you have. Any
¼ W resistors work; 1 % ones keep the channels' gain ratios accurate.

### Amazon or a hardware store

- 1/4"-20 hex nut (tripod mount)
- 2 × M2 × 6 mm screws and 2 × M2 nuts for the power switch
- 4 × M3 × 8 mm countersunk (flat-head) screws for the lid, which sit flush
- 2 × M3 × 6 mm pan-head screws to hang the board from the lid standoffs
  (self-tapping screws for plastic work best for both)
- 22 AWG solid hookup wire in a few colours
- Optional: copper foil tape with conductive adhesive, to line the box as a
  shield (connect it to GND). Usually unnecessary: the meter runs on a battery
  and only the 1 MΩ range has a high-impedance node. Add it only if, with the
  sensor door closed, you see 50/60 Hz or switching-supply
  hash on CH4 (1 MΩ) on the scope. DigiKey sells 3M 1181, but at around $50 a roll; a
  generic roll from Amazon is a fraction of that.
- Black PLA for the enclosure, a little white PLA for the labels

## Wiring on the perfboard

![Perfboard wiring](electronics/perfboard.png)

The Adafruit Perma-Proto half-size board is wired like a half-size
breadboard: each numbered column's holes a–e are joined, f–j likewise, and a
+/- rail pair runs along each long edge. The top and bottom halves are
separate: column 14 rows a–e and column 14 rows f–j are different strips, and
the top and bottom rails are not joined (two jumpers at columns 29–30 join
them).

- **Photodiodes:** each BPW34 lies flat, sensitive face up, across two
  columns (its legs are 5.1 mm apart). All cathodes (K, the leg by the marked
  corner) go in column 16; anodes go in column 14 or 18:

  | Sensor | Row | Anode column | Channel | Load |
  |---|---|---|---|---|
  | D1 | c | 14 (top half) | CH1 | 1 kΩ |
  | D2 | e | 18 (top half) | CH2 | 10 kΩ |
  | D3 | f | 14 (bottom half) | CH3 | 100 kΩ |
  | D4 | h | 18 (bottom half) | CH4 | 1 MΩ |

- **Loads:** each anode strip gets its resistor, laid flat, to the nearest −
  rail, and a wire to its red test point.
- **Supply:** a short red jumper takes column 16 to the + rail in each half.
  R1 and the capacitors sit at the left end.
- **Height limit:** the board hangs 3.2 mm under the lid. Lay the resistors
  flat. The two capacitors go in the dashed zone by the rails (columns 2–6),
  where the lid has a pocket that gives 4.8 mm; lay them on their side.
- **Test points** snap into the box's front wall, not the board, in a row:
  GND, CH1, CH2, CH3, CH4, GND. Solder a wire (about 6 cm, so the lid can
  open) from each test point's legs to the board.

## Enclosure

![Exploded view](enclosure/renders/overview.png)
![Left end: power slide switch](enclosure/renders/showcase-left.png)
![Power switch close-up](enclosure/renders/showcase-switch.png)
![Front wall: contacts with range, bandwidth and full-scale light](enclosure/renders/showcase-front.png)

About 90 × 69 × 31 mm overall (plus the tripod pad).
`enclosure/clearance_check.scad` checks that the battery clears the board's
solder tails (2 mm with the defaults).

`enclosure/flicker-meter.scad` (OpenSCAD) is fully parametric; the STLs in
`enclosure/stl/` are exported from it with the defaults. Rounded corners and
soft chamfers, flush countersunk lid screws, and a low plinth that carries the
sensor door. The lid reads "BPW34 FLICKER METER" and marks which window feeds
which channel. The front wall labels every contact with its channel, range,
bandwidth and full-scale light.

The labels use TeX Gyre Heros, a free Helvetica clone, bundled in
`enclosure/fonts/` under the GUST Font License so the model renders the same
on any machine. To use real Helvetica on a Mac, set
`font_bold = "Helvetica:style=Bold"` and `font_reg = "Helvetica"` at the top of
the SCAD file.

| Part | File | Notes |
|---|---|---|
| Box | `stl/box.stl` | The battery lies flat at one end, clear of the sensors, located by four lipped corner standoffs; tripod nut drops into a pocket in the end wall |
| Lid | `stl/lid.stl` | Print upside down (top face on the bed); standoffs and test-point bosses face up |
| Lid labels | `stl/labels.stl` | Raised 0.6 mm text on the lid; print in white with a filament change at that layer, or as a second body |
| Front-wall labels | `stl/box_labels.stl` | Raised text on the vertical front wall; a layer filament change can't colour it, so print it as a second body on a multi-material printer, or touch it up with a white paint pen |
| Sensor door | `stl/sensor_door.stl` | Slides along rails over the four sensor windows; slide it off to measure |
| Battery door | `stl/battery_door.stl` | Slides out of the floor toward the front to swap the battery |

Print in black PLA, 0.2 mm layers, 3 walls, 20 % infill. No supports should be
needed except possibly under the tripod nut pocket.

![Battery door](enclosure/renders/box-bottom-battery-door.png)
![Battery door, outside](enclosure/renders/battery-door.png)
![Tripod mount](enclosure/renders/tripod-mount.png)

**Before printing, check against your parts:** board size and mounting-hole
positions (`board`, `board_holes`), the test-point hole (`tp_hole`, 1.6 mm snap fit), and your 1/4"-20 nut (`nut_af`, `nut_t`).

## Assembly

1. Print the parts. Press the 1/4"-20 nut into its pocket from the top of the box.
2. Solder the board as in the wiring picture. Leave about 6 cm wires for the
   six test points, the power switch and the battery snap, so the lid can
   open with everything connected.
3. Screw the power switch to the inside of the left end wall, slider through
   the slot, with two M2 × 6 screws from outside and M2 nuts inside. Centre lug
   to the board; battery red to the outer lug that connects to the centre with
   the slider at the ON end (check with a meter).
4. Push the six test points into the front wall from outside (red at
   CH1–CH4, black at the two GNDs) and solder their wires to the board.
5. Screw the board to the lid standoffs (M3 × 6) so the photodiodes sit under
   the four sensor windows.
6. Clip the battery in and push it up through the floor opening between the four standoffs
   (their lips stop it short of the board), then slide the battery door shut.
7. Screw the lid onto the box (M3 × 8 countersunk, four corners). Slide the
   sensor door on.

## Using it

1. Clip each probe's tip to a channel and its ground lead to the nearest GND
   loop. One ground clip is enough electrically (all probe grounds join inside
   the scope); a short ground on each probe keeps fast edges clean on CH1.
   Use 10× probes and DC coupling.
2. Slide the power switch to ON. With the sensor door closed, note the dark baseline (should be near 0 V).
3. Slide the door off and point the sensors at the light. Watch the
   channels that are neither flat at the bottom nor clipped at the top
   (~9 V): bright lamps usually suit CH1/CH2, dim or deep-dimmed ones CH3/CH4.
4. Flicker percent = (max − min) / (max + min) × 100, from the scope's
   max/min measurements. Modulation depth, frequency and duty cycle come
   straight from the trace.

A fresh 9 V battery lasts a long time: in the dark the draw is nanoamps, and
under bright light a few hundred microamps.

## Regenerating the drawings

    cd electronics
    uv run --with schemdraw --with matplotlib python3 schematic.py
    uv run --with matplotlib python3 perfboard.py

    cd enclosure
    openscad -o stl/lid.stl -D 'part="lid"' flicker-meter.scad   # likewise box, labels, sensor_door, battery_door

## License

MIT
