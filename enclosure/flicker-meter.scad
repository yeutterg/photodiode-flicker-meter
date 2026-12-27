// Four-channel photodiode flicker meter: enclosure (OpenSCAD 2021+).
//
// The Adafruit Perma-Proto half board hangs under the lid, parts side up, on
// two standoffs. Four BPW34 photodiodes sit in a tight cluster under four
// small windows; a removable slide door covers them (closed = dark
// reference). Six Keystone 5010/5011 test points snap into the lid itself:
// GND, CH1, CH2 past the top edge of the board, CH3, CH4, GND past the bottom
// edge. Short wires run from their legs to the board. The 9 V battery lies in
// the bottom of the box behind a removable slide door in the floor. A
// captive 1/4"-20 nut in one end wall takes a camera tripod.
//
//   part = "box" | "lid" | "sensor_door" | "battery_door" | "labels" |
//          "lid_preview" | "all"
//
// Print box, lid and doors in black (stray light matters). The labels are
// raised 0.6 mm on the lid: swap to white filament at that layer, or export
// part="labels" as a second body for a multi-material printer.
// Measure your board; every dimension is a named parameter.

part = "all";
$fn = 48;

// ------------------------------------------------------------ board layout
// Perma-Proto half: 81 x 51 x 1.6 mm, mounting holes 73.7 mm apart on the
// long centre line. Coordinates are mm from the board's lower-left corner,
// top view, matching electronics/perfboard.py (0.1" grid, rows e and f 0.3"
// apart across the centre gap).
board = [81.3, 50.8, 1.6];
board_holes = [[3.8, 25.4], [77.5, 25.4]];
P = 2.54;
X0 = 3.5;                          // column 1
function col_x(c) = X0 + (c - 1) * P;
function row_y(r) = r < 5 ? 39.37 - r * P : 21.59 - (r - 5) * P;   // 0 = row a ... 9 = row j

// Each BPW34 lies across two columns (legs 5.1 mm apart). Anodes in columns
// 14 and 18, all four cathodes share column 16 (one strip per board half).
//   D1 row c (CH1), D2 row e (CH2), D3 row f (CH3), D4 row h (CH4)
col_a = 14;
col_b = 18;
sensors = [[col_x(col_a + 1), row_y(2)], [col_x(col_b - 1), row_y(4)],
           [col_x(col_a + 1), row_y(5)], [col_x(col_b - 1), row_y(7)]];
// Test points: top edge GND, CH1, CH2; bottom edge CH3, CH4, GND.
tp_top = board[1] + 3.0;
tp_bot = -3.0;
tp_dx = P / 2;                     // beside the node column, clear of its resistor
tps = [[col_x(col_a) - 10.16 + tp_dx, tp_top, "GND"], [col_x(col_a) + tp_dx, tp_top, "CH1"],
       [col_x(col_b) + tp_dx, tp_top, "CH2"],
       [col_x(col_a) + tp_dx, tp_bot, "CH3"], [col_x(col_b) + tp_dx, tp_bot, "CH4"],
       [col_x(col_b) + 10.16 + tp_dx, tp_bot, "GND"]];

// ------------------------------------------------------------ parts
// Keystone 5010/5011: snap into a 1.6 mm hole in 1.57-2.36 mm material.
tp_hole = 1.65;
tp_boss_t = 1.6;                   // lid thinned to this under each test point
// Parts taller than board_gap (the 10 uF and 100 nF capacitors) lie flat in
// this zone; the lid underside is pocketed there for 3.2 + 1.6 = 4.8 mm.
cap_zone = [[4, 39], [17, 50]];
cap_relief = 1.6;
// BPW34: 3 x 3 mm sensitive area; window a little larger.
win = [4.4, 4.4];

// ------------------------------------------------------------ shell
wall = 2.4;
floor_t = 2.4;
lid_t = 2.4;
margin = [5.0, 7.0];               // board to inner wall (x, y); y leaves room for the test points
board_gap = 3.2;                   // lid underside to board top: keeps the photodiodes close to their windows
batt = [48.5, 26.5, 17.5];         // 9 V battery lying flat
inner = [board[0] + 2 * margin[0], board[1] + 2 * margin[1],
         board_gap + board[2] + 3.0 /* solder tails */ + batt[2] + 1.5];
outer = [inner[0] + 2 * wall, inner[1] + 2 * wall, inner[2] + floor_t];
post = 6.0;                        // corner posts, M3 self-tap holes for the lid
B0 = [wall + margin[0], wall + margin[1]];  // board origin in box/lid xy
function L(p) = [B0[0] + p[0], B0[1] + p[1]];

// Doors
door_t = 1.2;
lip = 1.6;                         // how far each rail overlaps the door
over_t = 0.8;                      // thickness of the overhang that holds a door down
clr = 0.3;
rail_w = 2.0;

// Tripod: captive 1/4"-20 hex nut in a pad on the +x end wall.
pad = [26, 9];                     // width (y), depth (x)
nut_af = 11.5;
nut_t = 6.0;
screw_d = 6.8;

label_h = 0.6;
font = "Liberation Sans:style=Bold";

module rbox(s, r = 2) {
    hull() for (x = [r, s[0] - r], y = [r, s[1] - r]) translate([x, y, 0]) cylinder(r = r, h = s[2]);
}

// ------------------------------------------------------------ box
batt_open = [batt[0] + 1.5, batt[1] + 1.5];
batt_at = [wall + 6, (outer[1] - batt_open[1]) / 2];

module box() {
    difference() {
        union() {
            difference() {
                rbox(outer);
                translate([wall, wall, floor_t]) cube([inner[0], inner[1], inner[2] + 1]);
            }
            for (x = [wall, wall + inner[0] - post], y = [wall, wall + inner[1] - post])
                translate([x, y, 0]) cube([post, post, outer[2]]);
            // low walls that keep the battery over its door
            translate([batt_at[0] - 1.6, batt_at[1] - 1.6, 0]) difference() {
                cube([batt_open[0] + 3.2, batt_open[1] + 3.2, floor_t + 5]);
                translate([1.6, 1.6, -1]) cube([batt_open[0], batt_open[1], 10]);
                translate([batt_open[0], 1.6 + 4, floor_t]) cube([4, 8, 10]);   // snap-lead notch
            }
            // tripod pad
            translate([outer[0] - 1, (outer[1] - pad[0]) / 2, 0])
                hull() {
                    cube([1, pad[0], outer[2]]);
                    translate([pad[1], 2, 2]) cube([0.01, pad[0] - 4, outer[2] - 4]);
                }
        }
        for (x = [wall + post / 2, wall + inner[0] - post / 2], y = [wall + post / 2, wall + inner[1] - post / 2])
            translate([x, y, outer[2] - 12]) cylinder(d = 2.6, h = 13);
        // battery door: opening through the floor plus a groove in the floor's
        // underside, open at the -x end so the door slides out sideways
        translate([batt_at[0], batt_at[1], -1]) cube([batt_open[0], batt_open[1], floor_t + 2]);
        translate([-1, batt_at[1] - lip, -0.01]) cube([batt_at[0] + 1 + batt_open[0] + lip, batt_open[1] + 2 * lip, door_t + clr]);
        // tripod: screw hole from the pad face, nut pocket, drop-in slot from above
        cy = outer[1] / 2; cz = outer[2] / 2; face = outer[0] - 1 + pad[1];
        translate([face + 1, cy, cz]) rotate([0, -90, 0]) cylinder(d = screw_d, h = pad[1] + wall + 2);
        nx = face - 2.4 - nut_t;
        translate([nx, cy, cz]) rotate([0, 90, 0]) rotate([0, 0, 30]) cylinder(d = nut_af / cos(30) + 0.3, h = nut_t, $fn = 6);
        translate([nx, cy - nut_af / 2 - 0.15, cz]) cube([nut_t, nut_af + 0.3, outer[2]]);
    }
}

// The battery door: a plate that slides into the floor groove, with a raised
// tongue that fills the floor opening (so the bottom is flat) and a grip.
module battery_door() {
    len = batt_at[0] + batt_open[0] + lip - 0.3;
    wid = batt_open[1] + 2 * lip - 2 * clr;
    cube([len, wid, door_t]);
    translate([batt_at[0] + clr, lip - clr + clr, door_t - 0.01]) cube([batt_open[0] - 2 * clr, batt_open[1] - 2 * clr, floor_t - door_t - clr]);
    for (i = [0 : 2]) translate([1.2 + i * 1.6, 2, -0.6]) cube([0.8, wid - 4, 0.61]);
}

// ------------------------------------------------------------ lid
sx = [for (q = sensors) q[0]];
sy = [for (q = sensors) q[1]];
sensor_open = [max(sx) - min(sx) + win[0], max(sy) - min(sy) + win[1]];   // footprint of all windows
sensor_at = L([min(sx) - win[0] / 2, min(sy) - win[1] / 2]);
sensor_run = sensor_at[0];         // the door enters from the lid's -x edge
rail_len = sensor_run + sensor_open[0] + lip;

module lid() {
    difference() {
        union() {
            rbox([outer[0], outer[1], lid_t]);
            // board standoffs hanging below the lid
            for (h = board_holes) translate([L(h)[0], L(h)[1], -board_gap]) cylinder(d = 6, h = board_gap + 0.01);
            // locating lip just inside the box walls
            translate([wall + clr, wall + clr, -2]) difference() {
                cube([inner[0] - 2 * clr, inner[1] - 2 * clr, 2.01]);
                translate([1.6, 1.6, -1]) cube([inner[0] - 2 * clr - 3.2, inner[1] - 2 * clr - 3.2, 4]);
            }
            // rails for the sensor door, on the lid top
            translate([0, sensor_at[1], lid_t - 0.01]) sensor_rails();
        }
        // corner screws, and lip cut-outs around the posts
        for (x = [wall + post / 2, wall + inner[0] - post / 2], y = [wall + post / 2, wall + inner[1] - post / 2]) {
            translate([x, y, -3]) cylinder(d = 3.4, h = lid_t + 10);
            translate([x - post / 2 - 0.4, y - post / 2 - 0.4, -2.1]) cube([post + 0.8, post + 0.8, 2.1]);
        }
        // standoff screw holes (M3 self-tap, from below)
        for (h = board_holes) translate([L(h)[0], L(h)[1], -board_gap - 1]) cylinder(d = 2.6, h = board_gap + lid_t - 0.6);
        // sensor windows
        for (q = sensors) translate([L(q)[0] - win[0] / 2, L(q)[1] - win[1] / 2, -1]) cube([win[0], win[1], lid_t + 10]);
        // relief over the supply capacitors (board columns 2-6, by the rails)
        translate([L(cap_zone[0])[0], L(cap_zone[0])[1], -1]) cube([cap_zone[1][0] - cap_zone[0][0], cap_zone[1][1] - cap_zone[0][1], 1 + cap_relief]);
        // test points: snap holes in a thinned boss
        for (t = tps) {
            translate([L(t)[0], L(t)[1], -3]) cylinder(d = tp_hole, h = lid_t + 4);
            translate([L(t)[0], L(t)[1], -3]) cylinder(d = 5, h = 3 + lid_t - tp_boss_t);
        }
    }
}

// Door rails along the lid top; the door slides in from the lid's -x edge
// and stops against an end block just past the windows.
module sensor_rails() {
    h = door_t + clr + over_t;
    for (side = [0, 1]) {
        y0 = side == 0 ? -lip - clr - rail_w : sensor_open[1] + lip + clr;
        translate([0, y0, 0]) cube([rail_len, rail_w, h]);
        translate([0, side == 0 ? y0 + rail_w - 0.01 : y0 - lip + 0.01, door_t + clr]) cube([rail_len, lip, over_t]);
    }
    translate([rail_len, -lip - clr - rail_w, 0]) cube([2.4, sensor_open[1] + 2 * (lip + clr + rail_w), h]);
}

module sensor_door() {
    len = rail_len - 0.3;
    wid = sensor_open[1] + 2 * lip;
    cube([len, wid, door_t]);
    for (i = [0 : 3]) translate([2 + i * 1.8, 2, door_t]) cube([0.9, wid - 4, 0.8]);
}

// ------------------------------------------------------------ labels
module label(txt, p, size = 3.0, dx = 0, dy = 0, ha = "center") {
    translate([p[0] + dx, p[1] + dy, lid_t]) linear_extrude(label_h)
        text(txt, size = size, font = font, halign = ha, valign = "center");
}

module labels() {
    for (t = tps) {
        top = t[1] > board[1] / 2;
        label(t[2], L([t[0], t[1]]), t[2] == "GND" ? 2.2 : 2.6, 0, top ? -4.2 : 4.2);
    }
    // which window feeds which channel: to the right of the door's end stop
    names = ["CH1 1k", "CH2 10k", "CH3 100k", "CH4 1M"];
    lx = L([max(sx) + win[0] / 2 + lip + clr + 2.4 + 2.0, 0])[0];
    for (i = [0 : 3]) label(names[i], [lx, L(sensors[i])[1]], 2.2, 0, 0, "left");
    label("9V", [outer[0] - 18, 8], 3.0);
}

// ------------------------------------------------------------ layout
if (part == "box") box();
else if (part == "lid") lid();
else if (part == "sensor_door") sensor_door();
else if (part == "battery_door") battery_door();
else if (part == "labels") labels();
else if (part == "lid_preview") { color("#333") lid(); color("white") labels(); }
else {
    color("#333") box();
    translate([0, outer[1] + 14, 2]) { color("#333") lid(); color("white") labels(); }
    translate([0, -34, 0]) color("#555") battery_door();
    translate([0, -50, 0]) color("#555") sensor_door();
}
