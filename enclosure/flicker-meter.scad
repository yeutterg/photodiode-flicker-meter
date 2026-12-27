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
//          "lid_preview" | "assembled" | "all"
//
// Print box, lid and doors in black (stray light matters). The labels are
// raised 0.6 mm on the lid: swap to white filament at that layer, or export
// part="labels" as a second body for a multi-material printer.
// Measure your board; every dimension is a named parameter.

part = "all";
$fn = 64;

// Labels use TeX Gyre Heros, a free Helvetica clone bundled in fonts/ (GUST
// Font License), so the STLs come out the same everywhere. On a Mac you can
// set font_bold = "Helvetica:style=Bold" and font_reg = "Helvetica".
use <fonts/texgyreheros-bold.otf>
use <fonts/texgyreheros-regular.otf>
font_bold = "TeX Gyre Heros:style=Bold";
font_reg = "TeX Gyre Heros:style=Regular";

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
corner_r = 5.0;                    // outer corner radius
chamfer = 1.2;                     // soft chamfer on the box bottom and lid top edges
margin = [5.0, 7.0];               // board to inner wall (x, y); y leaves room for the test points
board_gap = 3.2;                   // lid underside to board top: keeps the photodiodes close to their windows
batt = [48.5, 26.5, 17.5];         // 9 V battery lying flat
inner = [board[0] + 2 * margin[0], board[1] + 2 * margin[1],
         board_gap + board[2] + 3.0 /* solder tails */ + batt[2] + 1.5];
outer = [inner[0] + 2 * wall, inner[1] + 2 * wall, inner[2] + floor_t];
post = 6.5;                        // corner posts, M3 self-tap holes for the lid
post_xy = [for (x = [wall + post / 2, outer[0] - wall - post / 2], y = [wall + post / 2, outer[1] - wall - post / 2]) [x, y]];
B0 = [wall + margin[0], wall + margin[1]];  // board origin in box/lid xy
function L(p) = [B0[0] + p[0], B0[1] + p[1]];

// Lid screws: M3 countersunk (flat head), sits flush.
csk_d = 6.0;
csk_depth = 1.6;

// Doors
door_t = 1.2;
lip = 1.6;                         // how far each rail overlaps the door
over_t = 0.8;                      // thickness of the overhang that holds a door down
clr = 0.3;
rail_w = 2.4;

// Tripod: captive 1/4"-20 hex nut in a pad on the +x end wall.
pad = [28, 8];                     // width (y), depth (x)
nut_af = 11.5;
nut_t = 6.0;
screw_d = 6.8;

label_h = 0.6;
engrave = 0.6;

// Rounded rectangle slab.
module rrect(s, r) {
    r2 = min(r, s[0] / 2 - 0.01, s[1] / 2 - 0.01);
    hull() for (x = [r2, s[0] - r2], y = [r2, s[1] - r2]) translate([x, y, 0]) cylinder(r = r2, h = s[2]);
}

// Rounded box with chamfered bottom (cb) and top (ct) edges.
module soft_box(s, r, cb = 0, ct = 0) {
    hull() {
        if (cb > 0) translate([cb, cb, 0]) rrect([s[0] - 2 * cb, s[1] - 2 * cb, 0.01], r - cb);
        translate([0, 0, cb]) rrect([s[0], s[1], s[2] - cb - ct], r);
        if (ct > 0) translate([ct, ct, s[2] - 0.01]) rrect([s[0] - 2 * ct, s[1] - 2 * ct, 0.01], r - ct);
    }
}

// ------------------------------------------------------------ box
batt_open = [batt[0] + 1.5, batt[1] + 1.5];
batt_at = [wall + 6, (outer[1] - batt_open[1]) / 2];

module box() {
    difference() {
        union() {
            difference() {
                soft_box(outer, corner_r, chamfer, 0);
                translate([wall, wall, floor_t]) rrect([inner[0], inner[1], inner[2] + 1], corner_r - wall);
            }
            for (q = post_xy) translate([q[0] - post / 2, q[1] - post / 2, 0]) rrect([post, post, outer[2]], 1.0);
            // fill the inner corners behind the posts
            for (q = post_xy) hull() {
                translate([q[0] - post / 2, q[1] - post / 2, 0]) cube([post, post, outer[2]]);
                translate([q[0] < outer[0] / 2 ? wall : q[0], q[1] < outer[1] / 2 ? wall : q[1], 0]) cube([post / 2, post / 2, outer[2]]);
            }
            // low walls that keep the battery over its door
            translate([batt_at[0] - 1.6, batt_at[1] - 1.6, 0]) difference() {
                rrect([batt_open[0] + 3.2, batt_open[1] + 3.2, floor_t + 5], 1.6);
                translate([1.6, 1.6, -1]) cube([batt_open[0], batt_open[1], 10]);
                translate([batt_open[0], 1.6 + 4, floor_t]) cube([4, 8, 10]);   // snap-lead notch
            }
            // tripod pad, blended into the end wall
            translate([outer[0] - corner_r, (outer[1] - pad[0]) / 2, 0])
                hull() {
                    translate([0, 0, chamfer]) rrect([corner_r, pad[0], outer[2] - chamfer], 3);
                    translate([0, 3, chamfer + 2]) rrect([corner_r + pad[1], pad[0] - 6, outer[2] - 2 * chamfer - 6], 3);
                }
        }
        for (q = post_xy) translate([q[0], q[1], outer[2] - 12]) cylinder(d = 2.6, h = 13);
        // battery door: opening through the floor plus a groove in the floor's
        // underside, open at the -x end so the door slides out sideways
        translate([batt_at[0], batt_at[1], -1]) cube([batt_open[0], batt_open[1], floor_t + 2]);
        translate([-1, batt_at[1] - lip, -0.01]) cube([batt_at[0] + 1 + batt_open[0] + lip, batt_open[1] + 2 * lip, door_t + clr]);
        // tripod: screw hole from the pad face, nut pocket, drop-in slot from above
        cy = outer[1] / 2; cz = outer[2] / 2; face = outer[0] + pad[1];
        translate([face + 1, cy, cz]) rotate([0, -90, 0]) cylinder(d = screw_d, h = pad[1] + wall + 2);
        translate([face + 0.01, cy, cz]) rotate([0, -90, 0]) cylinder(d1 = screw_d + 1.6, d2 = screw_d, h = 0.8);
        nx = face - 2.4 - nut_t;
        translate([nx, cy, cz]) rotate([0, 90, 0]) rotate([0, 0, 30]) cylinder(d = nut_af / cos(30) + 0.3, h = nut_t, $fn = 6);
        translate([nx, cy - nut_af / 2 - 0.15, cz]) cube([nut_t, nut_af + 0.3, outer[2]]);
    }
}

// The battery door: a plate that slides into the floor groove, with a raised
// tongue that fills the floor opening (so the bottom is flat), finger grip
// ridges at the open end and "9V" engraved on the outside.
module battery_door() {
    len = batt_at[0] + batt_open[0] + lip - 0.3;
    wid = batt_open[1] + 2 * lip - 2 * clr;
    difference() {
        union() {
            cube([len, wid, door_t]);
            translate([batt_at[0] + clr, lip, door_t - 0.01]) cube([batt_open[0] - 2 * clr, batt_open[1] - 2 * clr, floor_t - door_t - clr]);
        }
        translate([batt_at[0] + batt_open[0] / 2, wid / 2, -0.01]) mirror([1, 0, 0]) linear_extrude(engrave)
            text("9V", size = 7, font = font_bold, halign = "center", valign = "center");
        for (i = [0 : 3]) translate([1.6 + i * 1.6, 2.5, -0.01]) cube([0.7, wid - 5, 0.5]);
    }
}

// ------------------------------------------------------------ lid
sx = [for (q = sensors) q[0]];
sy = [for (q = sensors) q[1]];
sensor_open = [max(sx) - min(sx) + win[0], max(sy) - min(sy) + win[1]];   // footprint of all windows
sensor_at = L([min(sx) - win[0] / 2, min(sy) - win[1] / 2]);
sensor_run = sensor_at[0];         // the door enters from the lid's -x edge
rail_len = sensor_run + sensor_open[0] + lip;
plinth_w = sensor_open[1] + 2 * (lip + clr + rail_w);
plinth_h = door_t + clr + over_t;
stop_x = rail_len + 3.0;           // end of the plinth (door stop)

module lid() {
    difference() {
        union() {
            soft_box([outer[0], outer[1], lid_t], corner_r, 0, chamfer);
            // board standoffs hanging below the lid
            for (h = board_holes) translate([L(h)[0], L(h)[1], -board_gap]) cylinder(d = 6, h = board_gap + 0.01);
            // locating lip just inside the box walls
            translate([wall + clr, wall + clr, -2]) difference() {
                rrect([inner[0] - 2 * clr, inner[1] - 2 * clr, 2.01], corner_r - wall - clr);
                translate([1.6, 1.6, -1]) rrect([inner[0] - 2 * clr - 3.2, inner[1] - 2 * clr - 3.2, 4], 1);
            }
            // the sensor-door plinth: a low band with soft edges across the lid
            translate([0, sensor_at[1] - lip - clr - rail_w, lid_t - 0.01]) plinth();
        }
        // door channel inside the plinth, open at the lid's -x edge
        translate([-1, sensor_at[1] - lip - clr, lid_t - 0.02]) cube([rail_len + 1, sensor_open[1] + 2 * (lip + clr), door_t + clr]);
        translate([-1, sensor_at[1], lid_t - 0.02]) cube([rail_len + 1, sensor_open[1], plinth_h + 1]);
        // corner screws: countersunk M3
        for (q = post_xy) {
            translate([q[0], q[1], -3]) cylinder(d = 3.4, h = lid_t + 10);
            translate([q[0], q[1], lid_t - csk_depth]) cylinder(d1 = 3.4, d2 = csk_d + 0.01, h = csk_depth + 0.01);
            translate([q[0] - post / 2 - 0.4, q[1] - post / 2 - 0.4, -2.1]) cube([post + 0.8, post + 0.8, 2.1]);
        }
        // standoff screw holes (M3 self-tap, from below)
        for (h = board_holes) translate([L(h)[0], L(h)[1], -board_gap - 1]) cylinder(d = 2.6, h = board_gap + lid_t - 0.6);
        // sensor windows
        for (q = sensors) translate([L(q)[0] - win[0] / 2, L(q)[1] - win[1] / 2, -1]) cube([win[0], win[1], lid_t + 10]);
        // relief over the supply capacitors (board columns 2-6, by the rails)
        translate([L(cap_zone[0])[0], L(cap_zone[0])[1], -1]) cube([cap_zone[1][0] - cap_zone[0][0], cap_zone[1][1] - cap_zone[0][1], 1 + cap_relief]);
        // test points: snap holes in a thinned boss, with a shallow spot face on top
        for (t = tps) {
            translate([L(t)[0], L(t)[1], -3]) cylinder(d = tp_hole, h = lid_t + 4);
            translate([L(t)[0], L(t)[1], -3]) cylinder(d = 5, h = 3 + lid_t - tp_boss_t);
        }
    }
}

module plinth() {
    c = 0.6;
    hull() {
        translate([0, 0, 0]) cube([stop_x - 2, plinth_w, 0.01]);
        translate([0, c, 0]) cube([stop_x - 2 - c, plinth_w - 2 * c, plinth_h]);
        translate([stop_x - 2.5, plinth_w / 2, 0]) scale([1, plinth_w / 5, 1]) cylinder(d = 5, h = 0.01);
        translate([stop_x - 2.5 - c, plinth_w / 2, 0]) scale([1, (plinth_w - 2 * c) / 5, 1]) cylinder(d = 5, h = plinth_h);
    }
}

module sensor_door() {
    len = rail_len - 0.3;
    wid = sensor_open[1] + 2 * lip;
    difference() {
        cube([len, wid, door_t]);
        translate([len - 0.01, wid / 2, -1]) cylinder(r = 0.01, h = 1);
    }
    // finger grip at the outer end
    for (i = [0 : 3]) translate([1.6 + i * 1.6, 2.2, door_t]) cube([0.7, wid - 4.4, 0.6]);
}

// ------------------------------------------------------------ labels
module label(txt, p, size, f = font_bold, ha = "center", va = "center", sp = 1.0) {
    translate([p[0], p[1], lid_t]) linear_extrude(label_h)
        text(txt, size = size, font = f, halign = ha, valign = va, spacing = sp);
}

ranges = ["1k", "10k", "100k", "1M"];
module labels() {
    // test points: channel name nearest the loop, its range beyond
    for (t = tps) {
        top = t[1] > board[1] / 2;
        q = L([t[0], t[1]]);
        d = top ? -1 : 1;
        i = t[2] == "CH1" ? 0 : t[2] == "CH2" ? 1 : t[2] == "CH3" ? 2 : t[2] == "CH4" ? 3 : -1;
        label(t[2], [q[0], q[1] + d * 3.9], t[2] == "GND" ? 2.3 : 2.6);
        if (i >= 0) label(ranges[i], [q[0], q[1] + d * 7.0], 2.0, font_reg);
    }
    // name plate
    tx = outer[0] - 7.0;
    label("BPW34", [tx, outer[1] / 2 + 2.4], 5.6, font_bold, "right");
    label("FLICKER METER", [tx, outer[1] / 2 - 3.4], 2.1, font_reg, "right", sp = 1.2);
}

// ------------------------------------------------------------ layout
if (part == "box") box();
else if (part == "lid") lid();
else if (part == "sensor_door") sensor_door();
else if (part == "battery_door") battery_door();
else if (part == "labels") labels();
else if (part == "lid_preview") { color("#2b2b2b") lid(); color("white") labels(); }
else if (part == "assembled") {
    color("#2b2b2b") box();
    translate([0, 0, outer[2]]) { color("#2b2b2b") lid(); color("white") labels(); }
    color("#3a3a3a") translate([0.3, sensor_at[1] - lip, outer[2] + lid_t]) sensor_door();
}
else {
    color("#2b2b2b") box();
    translate([0, outer[1] + 14, 2]) { color("#2b2b2b") lid(); color("white") labels(); }
    translate([0, -34, 0]) color("#3a3a3a") battery_door();
    translate([0, -50, 0]) color("#3a3a3a") sensor_door();
}
