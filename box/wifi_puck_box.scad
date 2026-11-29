// Single tall enclosure for the white WiFi puck on the right
// (Google Nest Wifi Pro ~117 W x 85 D x 130 H mm)
//
// Matching design: honeycomb ventilated bottom, standoff feet rails,
// open back, top corner gussets + center top rib, grooved front.
// Printed in black PLA on Bambu H2C, front-face down (zero supports).
// Total outer dimensions (upright): ~140.4 W x 118.6 D x 154.4 H mm

use <box_lib.scad>;

// Interior dimensions (mm)
wifi_puck_w = 134;
wifi_puck_d = 115;
wifi_puck_h = 144;

// Set to true for STL export (front face flat on Z=0), false to preview upright
print_ready = true;

puck_box(
    compartments = [wifi_puck_w],
    interior_d   = wifi_puck_d,
    interior_h   = wifi_puck_h,
    print_ready  = print_ready
);
