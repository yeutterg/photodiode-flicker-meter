// Four-channel photodiode flicker meter: enclosure (OpenSCAD 2021+).
//
// The Adafruit Perma-Proto half board hangs under the lid, parts side up, on
// two standoffs. Four BPW34 photodiodes sit in a tight cluster under four
// small windows; a removable slide door covers them (closed = dark
// reference). Six Keystone 5010/5011 test points snap into the front side
// wall (GND CH1 CH2 CH3 CH4 GND), so probes leave from the side and the
// sensor face stays clear. Short wires run from their legs to the board. The
// 9 V battery lies flat at the right end, under the board, held by four lipped
// standoffs, behind a slide door in the floor. An EG1201A slide switch on the
// left end wall turns it on. A captive 1/4"-20 nut in the right end wall takes
// a camera tripod.
//
//   part = "box" | "lid" | "sensor_door" | "battery_door" | "labels" | "box_labels" |
//          "lid_preview" | "assembled" | "showcase" | "all"
//
// Print box, lid and doors in black (stray light matters). The labels are
// raised 0.6 mm: on the lid, swap to white filament at that layer, or export
// part="labels" as a second body; the front- and end-wall labels
// (part="box_labels") are vertical, so print them as a second body or paint them.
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
// Test points: one row on the front side wall, GND CH1 CH2 CH3 CH4 GND,
// so the probes leave from the side and the sensor face stays clear.
tp_names = ["GND", "CH1", "CH2", "CH3", "CH4", "GND"];
tp_pitch = 11.0;                   // centre spacing along the wall

// ------------------------------------------------------------ parts
// Keystone 5010/5011: snap into a 1.6 mm hole in 1.57-2.36 mm material.
tp_hole = 1.65;
tp_boss_t = 1.6;                   // wall thinned to this behind each test point
// Parts taller than board_gap (the 10 uF and 100 nF capacitors) lie flat in
// this zone; the lid underside is pocketed there for 3.2 + 1.6 = 4.8 mm.
cap_zone = [[4, 39], [17, 50]];
cap_relief = 1.6;
// BPW34: 3 x 3 mm sensitive area; window a little larger.
win = [4.4, 4.4];

// ------------------------------------------------------------ shell
wall = 2.0;
floor_t = 2.0;
lid_t = 2.0;
corner_r = 5.0;                    // outer corner radius
chamfer = 1.2;                     // soft chamfer on the box bottom and lid top edges
margin = [2.5, 7.0];               // board to inner wall (x, y); y leaves room for the test points
board_gap = 3.2;                   // lid underside to board top: keeps the photodiodes close to their windows
batt = [26.5, 48.5, 17.5];         // 9 V battery lying flat, long side along y
tails = 2.2;                       // trimmed solder tails under the board
batt_lip = 1.0;                    // lips on the battery standoffs that stop it rising
inner = [board[0] + 2 * margin[0], board[1] + 2 * margin[1],
         board_gap + board[2] + tails + 0.8 /* air */ + batt_lip + 0.3 + batt[2]];
outer = [inner[0] + 2 * wall, inner[1] + 2 * wall, inner[2] + floor_t];
tp_x = [for (i = [0 : 5]) outer[0] / 2 + (i - 2.5) * tp_pitch];   // along the front wall
tp_z = outer[2] / 2 + 1.5;         // height of the row on the wall
// Power switch: E-Switch EG1201A panel-mount slide switch, screwed to the
// inside of the left end wall (2 x M2) in the free space under the board.
// Flange 19 x 5.8 mm, holes 2.3 mm at 15.5 mm; 3 x 3 mm slider stands 5.5 mm
// off the flange (3.5 mm through the wall) and travels 3 mm.
sw_slot = [3.0 + 3.0 + 0.6, 3.0 + 0.5];  // slider travel + width, plus clearance
sw_pitch = 15.5;
sw_screw = 2.4;
sw_z = floor_t + 8.5;
post = 6.5;                        // corner posts, M3 self-tap holes for the lid
post_xy = [for (x = [wall + post / 2, outer[0] - wall - post / 2], y = [wall + post / 2, outer[1] - wall - post / 2]) [x, y]];
B0 = [wall + margin[0], wall + margin[1]];  // board origin in box/lid xy
function L(p) = [B0[0] + p[0], B0[1] + p[1]];

// Lid screws: M3 countersunk (flat head), sits flush.
csk_d = 6.0;
csk_depth = 1.4;

// Doors
door_t = 1.2;
lip = 1.6;                         // how far each rail overlaps the door
over_t = 0.8;                      // thickness of the overhang that holds a door down
clr = 0.3;
rail_w = 2.0;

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
// The battery lies flat at the +x end of the box, clear of the sensor cluster,
// and loads from below through a door that slides out of the floor toward -y.
// Four corner standoffs locate it; their small inward lips stop it rising
// toward the board.
batt_open = [batt[0] + 1.2, batt[1] + 1.2];
batt_at = [outer[0] - wall - 1.8 - batt_open[0], (outer[1] - batt_open[1]) / 2];
batt_post = [7, 1.6];              // standoff leg length, thickness
batt_post_h = floor_t + batt[2] + 0.3;

module batt_standoff() {
    // L-shaped corner standoff with a 45-degree lip over the battery corner
    l = batt_post[0]; t = batt_post[1];
    cube([l, t, batt_post_h + batt_lip]);
    cube([t, l, batt_post_h + batt_lip]);
    for (r = [[0, 0], [1, 0]]) hull() {
        translate([0, 0, batt_post_h - batt_lip]) cube([r[0] ? t : l, r[0] ? l : t, 0.01]);
        translate([0, 0, batt_post_h]) cube([r[0] ? t + batt_lip : l, r[0] ? l : t + batt_lip, batt_lip]);
    }
}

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
            // battery standoffs at the four corners of the bay
            for (c = [[0, 0, 0], [1, 0, 90], [1, 1, 180], [0, 1, 270]])
                translate([batt_at[0] + c[0] * batt_open[0], batt_at[1] + c[1] * batt_open[1], 0])
                    rotate([0, 0, c[2]]) translate([-batt_post[1], -batt_post[1], 0]) batt_standoff();
            // tripod pad, blended into the end wall
            translate([outer[0] - wall, (outer[1] - pad[0]) / 2, 0])
                hull() {
                    translate([0, 0, chamfer]) cube([wall, pad[0], outer[2] - chamfer]);
                    translate([0, 3, chamfer + 2]) rrect([wall + pad[1], pad[0] - 6, outer[2] - 2 * chamfer - 6], 3);
                }
        }
        for (q = post_xy) translate([q[0], q[1], outer[2] - 12]) cylinder(d = 2.6, h = 13);
        // test points in the front wall: snap holes, wall thinned behind each one
        for (x = tp_x) {
            translate([x, -1, tp_z]) rotate([-90, 0, 0]) cylinder(d = tp_hole, h = wall + 2);
            translate([x, tp_boss_t, tp_z]) rotate([-90, 0, 0]) cylinder(d = 5.5, h = wall);
        }
        // power switch: slider slot and two M2 screw holes through the left end wall
        translate([-1, outer[1] / 2 - sw_slot[0] / 2, sw_z - sw_slot[1] / 2]) cube([wall + 2, sw_slot[0], sw_slot[1]]);
        for (dy = [-1, 1] * sw_pitch / 2) translate([-1, outer[1] / 2 + dy, sw_z]) rotate([0, 90, 0]) cylinder(d = sw_screw, h = wall + 2);
        // battery door: opening through the floor plus a groove in the floor's
        // underside, open at the -y edge so the door slides out
        translate([batt_at[0], batt_at[1], -1]) cube([batt_open[0], batt_open[1], floor_t + 2]);
        translate([batt_at[0] - lip, -1, -0.01]) cube([batt_open[0] + 2 * lip, batt_at[1] + 1 + batt_open[1] + lip, door_t + clr]);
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
    len = batt_at[1] + batt_open[1] + lip - 0.3;     // along y
    wid = batt_open[0] + 2 * lip - 2 * clr;          // along x
    difference() {
        union() {
            cube([wid, len, door_t]);
            translate([lip, batt_at[1] + clr, door_t - 0.01]) cube([batt_open[0] - 2 * clr, batt_open[1] - 2 * clr, floor_t - door_t - clr]);
        }
        translate([wid / 2, batt_at[1] + batt_open[1] / 2, -0.01]) mirror([1, 0, 0]) linear_extrude(engrave)
            rotate([0, 0, 90]) text("9V", size = 8, font = font_bold, halign = "center", valign = "center");
        for (i = [0 : 3]) translate([2.5, 1.6 + i * 1.6, -0.01]) cube([wid - 5, 0.7, 0.5]);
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

// Per channel: load, -3 dB bandwidth ("speed", photodiode ~25 pF plus a 10x
// probe ~15 pF), and the illuminance that drives the output to ~8 V full
// scale ("depth", BPW34 ~60 uA/klx of white LED light; approximate).
ranges = [["1k", "3 MHz", "130 klx"], ["10k", "400 kHz", "13 klx"],
          ["100k", "40 kHz", "1.3 klx"], ["1M", "4 kHz", "130 lx"]];

// 2D text scaled to an exact width.
module wtext(txt, w, f) { resize([w, 0], auto = [true, true]) text(txt, font = f, size = 5, halign = "right", valign = "baseline"); }

module labels() {
    // which window feeds which channel, beside the door stop
    lx = stop_x + 1.8;
    for (i = [0 : 3]) label(str("CH", i + 1), [lx, L(sensors[i])[1]], 2.0, font_reg, "left");
    // name plate: both lines exactly the same width, right-aligned
    // (top band, right, clear of the corner screw)
    tx = outer[0] - 11.0;
    tw = 24;
    translate([tx, outer[1] - 11.5, lid_t]) linear_extrude(label_h) wtext("BPW34", tw, font_bold);
    translate([tx, outer[1] - 15.8, lid_t]) linear_extrude(label_h) wtext("FLICKER METER", tw, font_reg);
}

// Raised labels on the front wall, above and below each test point. They are
// vertical, so colour them with a second material (part="box_labels") or a
// paint pen; a layer-height filament swap cannot reach them.
module wlabel(txt, x, z, size, f) {
    translate([x, 0.01, z]) rotate([90, 0, 0]) linear_extrude(label_h)
        text(txt, size = size, font = f, halign = "center", valign = "center");
}
module box_labels() {
    for (i = [0 : 5]) {
        x = tp_x[i];
        n = tp_names[i];
        wlabel(n, x, tp_z + 4.6, n == "GND" ? 2.2 : 2.5, font_bold);
        c = i - 1;
        if (c >= 0 && c < 4) {
            wlabel(ranges[c][0], x, tp_z - 5.0, 2.0, font_bold);
            wlabel(ranges[c][1], x, tp_z - 7.5, 1.7, font_reg);
            wlabel(ranges[c][2], x, tp_z - 9.8, 1.7, font_reg);
        }
    }
    // power switch, left end wall: OFF toward the front, ON toward the back
    for (k = [0, 1]) translate([0.01, outer[1] / 2 + (k == 0 ? 1 : -1) * (sw_pitch / 2 + 6.6), sw_z]) rotate([90, 0, -90])
        linear_extrude(label_h) text(["ON", "OFF"][k], size = 2.4, font = font_bold, halign = "center", valign = "center");
    // legend at the right end of the row
    lx = tp_x[5] + tp_pitch * 0.75;
    for (k = [0 : 2]) translate([lx, 0.01, tp_z - 5.0 - [0, 2.5, 4.8][k]]) rotate([90, 0, 0]) linear_extrude(label_h)
        text(["range", "bandwidth", "full scale"][k], size = 1.5, font = font_reg, halign = "left", valign = "center");
}

// ------------------------------------------------------------ showcase
// Assembled, sensor door slid back, with the board, photodiodes and
// test-point loops modelled so you can see how it looks in use.
module tp_loop(c) {
    color(c) cylinder(d = 3.2, h = 2.4);
    color("#c8c8c8") {
        for (x = [-1.4, 1.4]) translate([x, 0, 2.0]) cylinder(d = 0.8, h = 2.6);
        translate([0, 0, 5.6]) rotate([90, 0, 0]) rotate_extrude($fn = 32) translate([1.4, 0]) circle(d = 0.8, $fn = 12);
    }
}
module bpw34() {
    color("#1a1a1a") translate([-2.7, -2.15, 0]) cube([5.4, 4.3, 3.0]);
    color("#4b5d9a") translate([-1.5, -1.5, 2.99]) cube([3.0, 3.0, 0.05]);
}
module power_switch() {        // EG1201A as fitted, slider at ON; origin on the inner wall face, x outward
    color("#222") {
        translate([-1.2, -9.5, -2.9]) difference() {
            cube([1.2, 19, 5.8]);
            for (dy = [1.75, 17.25]) translate([-1, dy, 2.9]) rotate([0, 90, 0]) cylinder(d = 2.3, h = 3);
        }
        translate([-1.2 - 5.0, -5.55, -2.9]) cube([5.0, 11.1, 5.8]);
        translate([0, 0, -1.5]) cube([5.5, 3.0, 3.0]);   // slider, 5.5 mm off the flange, at the ON end
    }
    color("#bbb") for (k = [-1, 0, 1])
        translate([-6.2 - 3.5, k * 2.5 - 0.2, -0.5]) cube([3.5, 0.4, 1.0]);
    color("#999") for (dy = [-1, 1] * sw_pitch / 2) translate([wall, dy, 0]) rotate([0, 90, 0]) cylinder(d = 3.8, h = 1.2);
}
module showcase() {
    lz = outer[2];
    color("#262626") box();
    translate([0, 0, lz]) { color("#262626") lid(); color("#f2f2f2") labels(); }
    // board and sensors under the lid
    translate([B0[0], B0[1], lz - board_gap - board[2]]) color("#2f6f3e") cube(board);
    for (q = sensors) translate([L(q)[0], L(q)[1], lz - board_gap]) bpw34();
    // test points
    color("#f2f2f2") box_labels();
    translate([wall, outer[1] / 2, sw_z]) mirror([1, 0, 0]) power_switch();
    for (i = [0 : 5]) translate([tp_x[i], 0, tp_z]) rotate([90, 0, 0]) tp_loop(tp_names[i] == "GND" ? "#111" : "#c62828");
    // sensor door slid back toward the -x edge
    color("#333") translate([-sensor_open[0] - 6, sensor_at[1] - lip, lz + lid_t]) sensor_door();
}

// ------------------------------------------------------------ layout
if (part == "box") box();
else if (part == "lid") lid();
else if (part == "sensor_door") sensor_door();
else if (part == "battery_door") battery_door();
else if (part == "labels") labels();
else if (part == "box_labels") box_labels();
else if (part == "lid_preview") { color("#2b2b2b") lid(); color("white") labels(); }
else if (part == "showcase") showcase();
else if (part == "assembled") {
    color("#2b2b2b") box();
    color("white") box_labels();
    translate([0, 0, outer[2]]) { color("#2b2b2b") lid(); color("white") labels(); }
    color("#3a3a3a") translate([0.3, sensor_at[1] - lip, outer[2] + lid_t]) sensor_door();
}
else {
    color("#2b2b2b") box();
    color("white") box_labels();
    translate([0, outer[1] + 14, 2]) { color("#2b2b2b") lid(); color("white") labels(); }
    translate([outer[0] + 12, 0, 0]) color("#3a3a3a") battery_door();
    translate([0, -22, 0]) color("#3a3a3a") sensor_door();
}
