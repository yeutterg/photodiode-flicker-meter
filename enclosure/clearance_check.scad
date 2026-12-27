// Interference check: battery vs. the board, its parts and solder tails.
// Renders the intersection; an empty result means no collision.
include <flicker-meter.scad>
part = "none";
lid_z = outer[2];                                   // lid underside (box top)
board_top = lid_z - board_gap;
// tails comes from flicker-meter.scad
batt_box = [batt_at[0], batt_at[1], floor_t, batt[0], batt[1], batt[2] + batt_lip + 0.3];
echo(str("outer ", outer, "  inner ", inner));
echo(str("battery top z=", floor_t + batt[2], "  solder-tail bottom z=", board_top - board[2] - tails,
         "  clearance=", board_top - board[2] - tails - (floor_t + batt[2]), " mm"));
echo(str("battery x ", batt_at[0], "..", batt_at[0] + batt[0], "  y ", batt_at[1], "..", batt_at[1] + batt[1]));
echo(str("sensors x ", L([min(sx), 0])[0] - 2.7, "..", L([max(sx), 0])[0] + 2.7,
         "  y ", L([0, min(sy)])[1] - 2.15, "..", L([0, max(sy)])[1] + 2.15));
intersection() {
    translate([batt_box[0], batt_box[1], batt_box[2]]) cube([batt_box[3], batt_box[4], batt_box[5]]);
    translate([B0[0], B0[1], board_top - board[2] - tails]) cube([board[0], board[1], board[2] + tails + board_gap]);
}
