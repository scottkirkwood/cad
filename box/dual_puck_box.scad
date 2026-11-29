// Dual-puck enclosure for:
//   Left:  White streaming puck (Google TV Streamer ~162 x 76 x 27 mm)
//   Right: Black TV puck (Rogers Xfinity ~105 x 95 x 28 mm)
//
// Printed in black PLA on Bambu H2C, front-face down (zero supports).
// Total outer dimensions (upright): ~295.6 W x 111.6 D x 54.4 H mm

use <box_lib.scad>;

// Interior compartment widths [left_puck, right_puck] (mm)
left_puck_w  = 172;
right_puck_w = 114;

// Shared interior depth & height (mm)
interior_d = 108;
interior_h = 42;

// Set to true for STL export (front face flat on Z=0), false to preview upright
print_ready = true;

puck_box(
    compartments = [left_puck_w, right_puck_w],
    interior_d   = interior_d,
    interior_h   = interior_h,
    print_ready  = print_ready
);
