# Photodiode flicker meter

A two-channel light sensor for an oscilloscope. Two BPW34 photodiodes turn
light into a voltage your scope probes can clip onto, so you can see the
waveform of an LED lamp, a dimmer, or a display backlight: PWM frequency,
duty cycle, ripple, steps in a fade.

- Two channels with different gains, so one can watch the full waveform while
  the other zooms in on small ripple or a dim tail.
- Each channel has its own range switch (four combinations).
- Battery powered (9 V), so there is no mains hum in the measurement.
- Scope probes hook onto test-point loops on the lid; no BNC cables needed.
- 3D-printed enclosure with a slide-off sensor cover (closed = dark
  reference), a battery behind a removable door, and a 1/4"-20 tripod mount.

![Lid](enclosure/renders/lid-3d.png)

## How it works

![Schematic](electronics/schematic.png)

Each photodiode is reverse-biased from the 9 V battery (cathode to +9 V,
through a 100 Ω / 10 µF / 100 nF filter). Light makes a current flow through
the diode into a load resistor to ground; the voltage across that resistor is
what the scope sees:

    V_out = photocurrent × R_load

A BPW34 gives very roughly 50–70 µA per 1000 lux of white LED light (it is
most sensitive in the near infrared, so treat it as a relative measurement,
not a lux meter).

| Channel | Switch position | R_load | Bandwidth with a 10× probe (~15 pF) | Use |
|---|---|---|---|---|
| CH1 | 1k | 1 kΩ | > 1 MHz (diode-limited) | Bright light, fast edges |
| CH1 | 100k | 100 kΩ | ~60 kHz | Medium light |
| CH2 | 10k | 10 kΩ | ~400 kHz | Bright to medium light |
| CH2 | 1M | 1 MΩ | ~6 kHz | Very dim light, slow ripple |

Bandwidth is about 1 / (2π · R_load · C), where C is the photodiode
capacitance (about 25 pF at 9 V) plus the probe's. A higher resistor gives
more signal but less bandwidth. With the 1 MΩ range, use a 10× probe, not
1×: a 1× probe and its cable add around 100 pF and cut the bandwidth to about
1.5 kHz. The output saturates near 9 V; if the trace flattens at the top,
switch to the lower resistor.

## Parts

You need these plus a soldering iron, some solder and a 3D printer.

### DigiKey

| Qty | Part | Manufacturer part | DigiKey part | Price each (qty 1, Dec 2026) |
|---|---|---|---|---|
| 3 | Photodiode (1 spare) | Vishay BPW34 | [751-1015-ND](https://www.digikey.com/en/products/detail/vishay-semiconductor-opto-division/BPW34/1681149) | $1.37 |
| 3 | SPDT slide switch, 2.5 mm pins (1 spare) | E-Switch EG1218 | [EG1903-ND](https://www.digikey.com/en/products/detail/e-switch/EG1218/101726) | ~$0.70 |
| 2 | Test point, red (CH1, CH2) | Keystone 5010 | [36-5010-ND](https://www.digikey.com/en/products/detail/keystone-electronics/5010/255332) | $0.29 |
| 2 | Test point, black (GND) | Keystone 5011 | [36-5011-ND](https://www.digikey.com/en/products/detail/keystone-electronics/5011/255333) | $0.28 |
| 1 | 9 V alkaline battery | Energizer EN22 | [EN22](https://www.digikey.com/en/products/detail/energizer-battery-company/EN22/704825) | $2.58 |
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
¼ W resistors work; 1 % ones keep the two channels' gains accurate.

### Amazon or a hardware store

- 1/4"-20 hex nut (tripod mount)
- 6 × M3 × 8 mm pan-head screws (4 for the lid, 2 to hang the board), ideally
  self-tapping for plastic
- 22 AWG solid hookup wire in a few colours
- Optional: copper foil tape with conductive adhesive, to line the box as a
  shield (connect it to GND). Usually unnecessary: the meter runs on a battery
  and only the 1 MΩ range has a high-impedance node. Add it only if, with the
  sensor door closed on the 1M range, you see 50/60 Hz or switching-supply
  hash on the scope. DigiKey sells 3M 1181, but at around $50 a roll; a
  generic roll from Amazon is a fraction of that.
- Black PLA for the enclosure, a little white PLA for the labels

## Wiring on the perfboard

![Perfboard wiring](electronics/perfboard.png)

The Adafruit Perma-Proto half-size board is wired like a half-size
breadboard: each numbered column's holes a–e are joined, f–j likewise, and a
+/- rail pair runs along each long edge. The top and bottom + rails are not
joined, so a jumper at column 30 links them.

- **CH1** uses column 10, **CH2** column 24. That column (rows a–e) joins the
  switch's middle pin, the wire up to the channel's red test point, and a short
  jumper across the centre gap to the photodiode's anode.
- Each **slide switch** sits in row b with its three pins in three neighbouring
  columns. The outer pins each get a load resistor laid flat up to the − rail.
- Each **photodiode** lies flat in row g with the sensitive face up: anode (A)
  in the channel's column, cathode (K, the leg by the marked corner) two
  columns over, jumpered to the bottom + rail.
- **Height limit:** the board hangs 3.2 mm under the lid. Lay the resistors
  flat. The two capacitors go in the dashed zone by the rails (columns 2–6),
  where the lid has a pocket that gives 4.8 mm; lay them on their side.
- **Test points** snap into the lid, not the board. Solder a short wire
  (about 5 cm) from each test point's legs to the board before closing the lid.

Check the switch direction with a multimeter before closing up: the lid labels
assume that pushing the slider toward a value connects that resistor. If yours
is the other way, swap the two resistors or relabel.

## Enclosure

![Exploded view](enclosure/renders/overview.png)

`enclosure/flicker-meter.scad` (OpenSCAD) is fully parametric; the STLs in
`enclosure/stl/` are exported from it with the defaults.

| Part | File | Notes |
|---|---|---|
| Box | `stl/box.stl` | Floor has the battery door slot; tripod nut drops into a pocket in the end wall |
| Lid | `stl/lid.stl` | Print upside down (top face on the bed); standoffs and test-point bosses face up |
| Labels | `stl/labels.stl` | Raised 0.6 mm text; print in white with a filament change or as a second body |
| Sensor door | `stl/sensor_door.stl` | Slides along rails over both sensor windows; slide it off to measure |
| Battery door | `stl/battery_door.stl` | Slides out of the floor sideways to swap the battery |

Print in black PLA, 0.2 mm layers, 3 walls, 20 % infill. No supports should be
needed except possibly under the tripod nut pocket.

![Battery door](enclosure/renders/box-bottom-battery-door.png)
![Tripod mount](enclosure/renders/tripod-mount.png)

**Before printing, check against your parts:** board size and mounting-hole
positions (`board`, `board_holes`), the switch body (`sw_body`), the test-point
hole (`tp_hole`, 1.6 mm snap fit), and your 1/4"-20 nut (`nut_af`, `nut_t`).

## Assembly

1. Print the parts. Press the 1/4"-20 nut into its pocket from the top of the box.
2. Solder the board as in the wiring picture. Leave about 5 cm wires for the
   four test points and the battery snap.
3. Push the four test points into the lid from the top (red at CH1/CH2, black
   at GND) and solder their wires.
4. Screw the board to the lid standoffs (M3 × 8) so the switch sliders come up
   through their windows and the photodiodes sit under the sensor windows.
5. Clip the battery in, lay it in the floor bay and slide the battery door shut.
6. Screw the lid onto the box (M3 × 8, four corners). Slide the sensor door on.

## Using it

1. Clip each probe's ground lead to a GND loop and its tip to CH1 / CH2.
   Use 10× probes and DC coupling.
2. With the sensor door closed, note the dark baseline (should be near 0 V).
3. Slide the door off, point the sensors at the light, and pick ranges: start
   with CH1 at 1k and CH2 at 1M; switch down if a trace hits the top (~9 V).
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
