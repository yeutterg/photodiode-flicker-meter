# Photodiode flicker meter

A four-channel light sensor for an oscilloscope. Four BPW34 photodiodes turn
light into voltages your scope probes can clip onto, so you can see the
waveform of an LED lamp, a dimmer, or a display backlight: PWM frequency,
duty cycle, ripple, steps in a fade.

- Four fixed channels, all live at once, each with a different gain (1 kΩ,
  10 kΩ, 100 kΩ, 1 MΩ). No range switches: clip onto whichever channels you need.
  A 4-channel scope sees all of them; a 2-channel scope picks any two.
- The four sensors sit in a tight 2 × 2 square (about 12 × 12 mm), so they all
  see nearly the same light.
- Battery powered (9 V), so there is no mains hum in the measurement.
- One sliding door covers the sensors and works the power switch: closed is
  OFF (blue flag), open is ON (yellow flag). The switch is hidden under it.
- Scope probes hook onto test-point loops in a row along a recessed ledge at
  the front of the lid (GND, CH1–CH4, GND). They solder straight into the
  board, and every probe has a GND loop close by; no BNC cables needed.
- 3D-printed enclosure, 89 × 56 × 30 mm, with a battery behind a sliding door
  underneath and a 1/4"-20 tripod mount in the back.

![In use: sensor door open, switched on](enclosure/renders/showcase.png)

> **This version hasn't been printed or built yet.** The fits, springs and
> clicks are worked out on paper. Print and try the parts in
> [Print these first](#print-these-first) before the rest. The previous
> enclosure and wiring (OpenSCAD) are at commit
> [`ca372a0`](https://github.com/yeutterg/photodiode-flicker-meter/tree/ca372a0);
> the two don't mix.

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

You need these plus a soldering iron, some solder, a multimeter, flush cutters,
a small file and a 3D printer.

### DigiKey

| Qty | Part | Manufacturer part | DigiKey part | Price each (qty 1, Dec 2026) |
|---|---|---|---|---|
| 5 | Photodiode (1 spare) | Vishay BPW34 | [751-1015-ND](https://www.digikey.com/en/products/detail/vishay-semiconductor-opto-division/BPW34/1681149) | $1.37 |
| 4 | Test point, red (CH1–CH4); its two legs spread into two neighbouring holes | Keystone 5010 | [36-5010-ND](https://www.digikey.com/en/products/detail/keystone-electronics/5010/255332) | $0.29 |
| 2 | Test point, black (GND); same | Keystone 5011 | [36-5011-ND](https://www.digikey.com/en/products/detail/keystone-electronics/5011/255333) | $0.28 |
| 1 | 9 V alkaline battery (6LF22) | Panasonic 6LF22XWA/B (or Energizer EN22) | 11-6LF22XWA/B-ND ([EN22](https://www.digikey.com/en/products/detail/energizer-battery-company/EN22/704825)) | ~$2–3 |
| 1 | Power switch, slide SPDT, 5.5 mm actuator, solder lugs. Trimmed and filed to stand on the board, see [Assembly](#assembly) | E-Switch EG1201A | [EG1201A](https://www.digikey.com/en/products/detail/e-switch/EG1201A/101723) | ~$0.84 |
| 1 | 9 V battery snap | Keystone 233 | [36-233-ND](https://www.digikey.com/en/products/detail/keystone-electronics/233/68726) | $0.69 |
| 1 | Resistor 100 Ω, ¼ W 1 % | Yageo MFR-25FBF52-100R | 100XBK-ND | $0.10 |
| 1 | Resistor 1 kΩ, ¼ W 1 % | Yageo MFR-25FBF52-1K (or TE LR1F1K0) | 1.00KXBK-ND (A105951CT-ND) | $0.10 |
| 1 | Resistor 10 kΩ, ¼ W 1 % | Yageo MFR-25FBF52-10K | 10.0KXBK-ND | $0.10 |
| 1 | Resistor 100 kΩ, ¼ W 1 % | Yageo MFR-25FBF52-100K (or TE LR1F100K) | 100KXBK-ND (A105945CT-ND) | $0.10 |
| 1 | Resistor 1 MΩ, ¼ W 1 % | Yageo MFR-25FBF52-1M | 1.00MXBK-ND | $0.10 |
| 1 | Capacitor 10 µF, 25 V or more | TDK FG28X5R1E106MRT06, or a generic radial can **no more than 5 mm across** and about 11 mm long | 445-181284-1-ND | $0.50 |
| 1 | Capacitor 100 nF, 50 V | TDK FG28X7R1H104KNT06 (any 100 nF works) | 445-173588-1-ND | $0.27 |
| 1 | Perfboard, half-size breadboard layout | Adafruit Perma-Proto half (1609) | [1528-1195-ND](https://www.digikey.com/en/products/detail/adafruit-industries-llc/1609/5353655) | $4.50 |

Resistors, capacitors and battery are common: use what you have. Any ¼ W
resistors up to 2.5 × 7 mm fit; 1 % ones keep the channels' gain ratios
accurate. A 6.3 mm capacitor can won't fit under the lid. The board has to be
the Adafruit 1609: the case is built around its holes.

### Amazon or a hardware store

- 1/4"-20 hex nut (tripod mount)
- 2 × M3 × 25 mm countersunk (flat-head) screws. They go in from underneath,
  hold the base, board and lid together, and cut their own thread in the plastic
- 30 AWG insulated solid wire (wire-wrap wire), about 0.5 m. Thicker wire won't
  fit under the board
- Super glue (a drop for each flag) and masking tape
- PLA in black, white, yellow, pink and blue. Use an opaque black, to keep
  stray light out. PETG suits the base better if you have it: its battery
  springs stay bent, and PLA slowly gives

## Wiring on the perfboard

![Perfboard wiring](electronics/perfboard.png)

The Adafruit Perma-Proto half-size board is wired like a half-size
breadboard. Hold it parts side up with the contacts toward you, so column 1 is
on the left. Row letters here are the ones printed on the board: **A is nearest
you, J is at the back.** Holes A–E of a column are joined, F–J likewise, and the
two halves are separate. A rail pair runs along each long edge:

| Rail pair | Inner rail (beside the rows) | Outer rail (by the edge) |
|---|---|---|
| Front, beside row A | − | + |
| Back, beside row J | + | − |

Check this with a multimeter before you solder anything: A1 to E1 should beep,
F1 to J1 should beep, E1 to F1 should not, and the front rails should not beep
to the back ones. (Earlier versions of this README had the letters and the front
rails the other way round.)

### On top

| Part | From | To |
|---|---|---|
| R1 100 Ω | J8 | back + rail, column 11 |
| R2 1 kΩ | J13 | back − rail, column 15 |
| R3 10 kΩ | C13 | C9 |
| R4 100 kΩ | C18 | C14 |
| R5 1 MΩ | J18 | back − rail, column 20 |
| C1 10 µF | + (long leg) in the back + rail, column 7 | − (striped side) in the back − rail, column 7 |
| C2 100 nF | back + rail, column 24 | back − rail, column 24 |
| SW1 power switch | G7 | G8 |
| 9 V snap | red: J7 | black: back − rail, column 26 |

| Sensor | Channel | Row | Anode (A) column | Cathode (K) column |
|---|---|---|---|---|
| D1 | CH1 | F | 13 | 15 |
| D2 | CH2 | E | 13 | 15 |
| D3 | CH3 | E | 18 | 16 |
| D4 | CH4 | F | 18 | 16 |

Mind the directions: the two pairs face each other, cathodes in the middle.

| Test point | Holes in row A |
|---|---|
| GND (black) | 2 and 3 |
| CH1 (red) | 7 and 8 |
| CH2 (red) | 12 and 13 |
| CH3 (red) | 17 and 18 |
| CH4 (red) | 22 and 23 |
| GND (black) | 27 and 28 |

### Underneath

Insulated 30 AWG wire, laid flat, never one on top of another. The copper on
this side is bare. Turned over, column 1 is on the right.

| Link | Holes |
|---|---|
| CH1 to its contact | I13 – B8 |
| CH4 to its contact | I18 – B23 |
| +9 V to the cathodes | I15 – I16, D15 – D16, H16 – C16, J16 – back + rail at column 16 |
| Ground | B3, B9, B14 and B28, each to the front − rail at the same column |
| Ground, front to back | front − rail – back − rail at column 30 |

CH2 and CH3 need no link, because their sensors share a strip with their
contacts. Leave the front + rail empty. Nothing needs it, and the battery
voltage stays away from the contacts.

**Trim everything underneath to 0.9 mm or less.** The battery lies just below,
with a 0.6 mm plastic sheet between, and its case is metal.

`electronics/layout.py` holds every hole once. The picture is drawn from it, and
`electronics/check_wiring.py` traces it along the board's copper and compares
the result with the schematic.

## Enclosure

![Lid: channels, sensors and stripes](enclosure/renders/lid-top.png)
![Sensor door closed, OFF showing](enclosure/renders/showcase-closed.png)
![The board, ready for the lid](enclosure/renders/board.png)

89 × 56.4 × 30.2 mm; the test-point loops stand about 1 mm above the lid. The
battery lies under the board, which sets the height:

![Cut through the case, seen from the left](enclosure/renders/section.png)

- **Sensor door and switch:** the door slides 21.6 mm. Near each end, a springy
  pocket on its underside pushes the switch knob across its 3 mm of travel, with
  0.4 mm to spare. The door clicks at both stops, and the OFF or ON flag shows at
  its own end only.
- **Battery:** side walls, stops and two springy fingers hold it. The separate
  black sheet on two pegs keeps its metal case off the solder, so don't leave it
  out.
- **Tripod nut:** drops into a pocket in the middle of the back wall. On a
  tripod the contacts face up and the sensors face sideways.
- **Sensor spacer:** the small H-shaped part holds the four sensors level and
  3.2 mm tall while you solder them. It stays in.

![Underneath](enclosure/renders/underside.png)
![Battery door open](enclosure/renders/battery-door.png)
![Inside the base: sheet, battery and tripod nut](enclosure/renders/box-inside.png)
![Tripod mount in the back](enclosure/renders/tripod-mount.png)

### Files

| Part | STL | Notes |
|---|---|---|
| Lid | `stl/lid.stl` | Face down. Supports in the sensor door's track only |
| Base | `stl/box.stl` | Open side up. Supports behind the front edge, where the battery door slides in |
| Sensor door | `stl/sensor_door.stl` | |
| Label plate | `stl/label_plate.stl` | The ledge's floor, with the contact labels. Face down |
| Battery door | `stl/battery_door.stl` | Face down |
| Battery sheet | `stl/battery_sheet.stl` | Keeps the battery off the solder |
| Sensor spacer | `stl/sensor_spacer.stl` | |
| OFF and ON flags | `stl/flag_off.stl`, `stl/flag_on.stl` | 0.4 mm thick, glued into the lid |

All paths are under `enclosure/`. The STLs are already turned the right way for
the bed, but they have no colours. For those, use the 3MFs:

| File | What's on it | Colours |
|---|---|---|
| `print/plate-1-case.3mf` | everything but the flags | black, white, yellow, pink, blue |
| `print/plate-2-off-flag.3mf` | OFF flag | blue, black |
| `print/plate-3-on-flag.3mf` | ON flag | yellow, black |

`flicker-meter.step` is the whole assembly for other CAD programs (the board is
simplified to a plain sheet). `source/` has the editable model, as text files for
the 3D Builds CAD tool in Claude.

### Printing

0.2 mm layers, 3 walls, 20 % infill. The 3MFs are laid out for a 260 mm bed
(Creality K2) and carry those settings, but they haven't been opened in every
slicer, so look over the preview, the supports especially.

The case takes five colours. Many colour systems hold four spools: print the
pink parts in white to save one. The colours are inlaid flush and only a few
layers deep. A single-colour print works too, but most of the markings won't show.

### Print these first

Nothing here has been proven on a real print. Try these fits, in this order,
before printing the base:

1. **Lid, sensor door and both flags.** The door should click at each end and
   slide without jamming.
2. **Your switch, trimmed, in the lid's seat.** With the meter on its two lugs,
   ON should beep and OFF should not, every time.
3. **One test point and the filed switch lugs in the board.** Its holes measure
   about 1.1 mm in Adafruit's file.
4. **The label plate** over the test points. Its finest strokes are about 0.4 mm.
5. **Then the base and battery door**, with your battery and snap. The snap's
   depth (8 mm) is an estimate.

## Assembly

Wear eye protection for the clipping and filing.

1. **Prints.** Pull the supports out of the lid's door track and from behind the
   base's front edge. Glue the OFF flag into the left seat and the ON flag beside
   the sensor openings, one small drop each. Slide the sensor door in from the
   left end, grip side up, until it clicks.
2. **Switch.** Clip off one end lug. Slide the knob away from that end: the two
   lugs left should beep together, and not with the knob at the other end. File
   about 0.35 mm off the outer edge of each until they drop into G7 and G8. Cut
   the knob so 1.7 mm stands above the metal plate (1.5 to 1.8 mm is fine).
3. **Resistors,** lying flat. Measure each one first.
4. **Sensors.** Find each cathode with the meter's diode setting: when it shows
   about 0.4 to 0.7 V, the black lead is on the cathode. Lay the spacer on the
   board and stand the sensors on it. Solder one leg of each, check that they sit
   level, then do the rest.
5. **Capacitors.** C1 lies flat toward column 1, C2 toward column 30. C1 can burst
   if it's backwards: the striped side goes in the − rail.
6. **Test points.** Spread each one's two legs into its pair of holes, with the
   loop facing the front. Use the label plate to line them up, then lift it off.
7. **Links underneath,** then trim everything there to 0.9 mm.
8. **Switch to board.** Turn the lid face down with the door at ON. Push the knob
   toward the end that the door slides in from, and set the switch in its seat,
   knob in the pocket under the door, clipped lug toward the sensor openings. Lay
   the label plate over the test points and lower the board in, guiding the lugs
   into G7 and G8. Tape it down, solder, and trim. Slide the door both ways: ON
   should beep, OFF should not.
9. **Snap.** Without a battery, solder red to J7 and black to the back − rail at
   column 26, from underneath.
10. **Test for shorts before any battery.** Cover the sensors with black tape,
    door at ON. From GND, CH1 to CH4 should read about 1 kΩ, 10 kΩ, 100 kΩ and
    1 MΩ. Across the snap, red lead on red, the reading should climb well past
    10 kΩ. If it stays near 100 Ω or less, find the short first. No channel should
    beep to another or to the back + rail.
11. **Try it open.** Keep the board off anything metal and touch the battery on the
    right way round. The back + rail should read about 9 V to GND, and each channel
    should rise in light. One stuck near 9 V even in the dark has its sensor
    backwards. If anything gets warm, pull the battery. Unplug it when you're done.
12. **Close it.** Press the nut into the back pocket and lay the black sheet on its
    two pegs. Pass the snap down through the gap at the right end of the sheet, with
    its red lead along the back. Lower the lid on; nothing should be pinched. Drive
    the two M3 × 25 screws from underneath and stop as soon as they're snug.
13. **Battery.** Clip the snap on, put that end in first, and press the battery down
    and back. Slide the 9V door in from the front until it clicks.

## Using it

1. Clip each probe's tip to a channel and its ground lead to the nearest GND
   loop. One ground clip is enough electrically (all probe grounds join inside
   the scope); a short ground on each probe keeps fast edges clean on CH1.
   Use 10× probes and DC coupling.
2. Slide the door open. ON shows and the power is on. For the dark baseline
   (should be near 0 V), leave it on and cover the sensors with a piece of card.
3. Point the sensors at the light. Watch the
   channels that are neither flat at the bottom nor clipped at the top
   (~9 V): bright lamps usually suit CH1/CH2, dim or deep-dimmed ones CH3/CH4.
   Keep small lamps a little way back, because each sensor sees the light from a
   slightly different spot.
4. Slide the door shut to switch off.
5. Flicker percent = (max − min) / (max + min) × 100, from the scope's
   max/min measurements. Modulation depth, frequency and duty cycle come
   straight from the trace.

A fresh 9 V battery lasts a long time: in the dark the draw is nanoamps, and
under bright light a few hundred microamps.

The contacts are for low voltage only. Never clip them to mains wiring.

## Regenerating the drawings

    cd electronics
    uv run --with schemdraw --with matplotlib python3 schematic.py
    uv run --with matplotlib python3 perfboard.py
    python3 check_wiring.py

To move a part or a wire, change `layout.py`, then run the last two again. The
enclosure's print files and renders are exported from the model in
`enclosure/source/`, not by a script.

## License

MIT, except the lettering outlines (SIL Open Font License) and the perfboard in
the CAD source (Creative Commons Attribution/Share-Alike); see
[`enclosure/licenses`](enclosure/licenses/README.md).
