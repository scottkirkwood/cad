// Shared parametric library for ventilated, open-back puck enclosures
// Designed for support-free printing front-face down on Bambu H2C in black PLA.

// Print orientation helper:
// Model is constructed upright:
//   X: width (0 .. total_w)
//   Y: depth (0 = front face .. total_d = open back)
//   Z: height (0 = bottom of feet .. total_h = top face)
// Rotating [90, 0, 0] and translating [0, total_h, 0] places the front face
// flat on the build plate (Z = 0) with the open back facing up (+Z).
module orient_for_print(total_h) {
    translate([0, total_h, 0])
        rotate([90, 0, 0])
            children();
}

// 45-degree triangular gusset running along Y (front-to-back)
module y_gusset(length_y, size) {
    rotate([-90, 0, 0])
        linear_extrude(height = length_y)
            polygon([[0, 0], [size, 0], [0, size]]);
}

// Ventilated puck enclosure supporting 1 or more side-by-side compartments
// compartments: list of interior widths, e.g. [172, 114] for dual, [134] for wifi
module puck_box(
    compartments,
    interior_d,
    interior_h,
    wall = 3.2,
    front_wall = 3.6,
    divider = 3.2,
    foot_h = 6.0,
    foot_w = 10.0,
    gusset_size = 7.0,
    rear_beam_h = 4.5,
    rear_beam_t = 3.2,
    hex_r = 6.5,
    hex_gap = 2.8,
    front_grooves = true,
    groove_h = 2.4,
    groove_pitch = 6.0,
    groove_depth = 1.0,
    print_ready = true
) {
    n = len(compartments);
    sum_w = [for (i = [0 : n - 1]) compartments[i]];
    // Cumulative sum helper
    function cumsum(v, i) = i == 0 ? v[0] : v[i] + cumsum(v, i - 1);

    interior_total_w = cumsum(compartments, n - 1) + (n - 1) * divider;
    total_w = 2 * wall + interior_total_w;
    total_d = front_wall + interior_d;
    total_h = foot_h + wall + interior_h + wall;

    module upright_box() {
        difference() {
            union() {
                // 1. Main outer shell (front, top, left, right, bottom)
                translate([0, 0, foot_h]) {
                    // Front wall
                    cube([total_w, front_wall, total_h - foot_h]);
                    // Left wall
                    cube([wall, total_d, total_h - foot_h]);
                    // Right wall
                    translate([total_w - wall, 0, 0])
                        cube([wall, total_d, total_h - foot_h]);
                    // Top wall
                    translate([0, 0, total_h - foot_h - wall])
                        cube([total_w, total_d, wall]);
                    // Bottom plate (solid here; honeycomb cut out below)
                    cube([total_w, total_d, wall]);
                }

                // 3. Center divider(s) / buttresses + top corner gussets
                for (i = [0 : n - 1]) {
                    x_start = wall + (i == 0 ? 0 : cumsum(compartments, i - 1) + i * divider);
                    w_i = compartments[i];

                    // Top-left gusset in compartment (y_gusset already extends in -Z)
                    translate([x_start, front_wall, foot_h + wall + interior_h])
                        y_gusset(interior_d, gusset_size);

                    // Top-right gusset in compartment
                    translate([x_start + w_i, front_wall, foot_h + wall + interior_h])
                        scale([-1, 1, 1])
                            y_gusset(interior_d, gusset_size);

                    // Divider wall after compartment (except after last)
                    if (i < n - 1) {
                        translate([x_start + w_i, front_wall, foot_h + wall])
                            cube([divider, interior_d, interior_h]);
                    }

                    // Top-back stiffening beam along the long side (X) with 45-deg
                    // chamfer toward the front so it prints support-free front-face down
                    if (rear_beam_h > 0) {
                        z_top = foot_h + wall + interior_h;
                        translate([x_start, 0, z_top])
                            rotate([0, 90, 0])
                                linear_extrude(height = w_i)
                                    polygon([
                                        [0, total_d - rear_beam_t - rear_beam_h],
                                        [rear_beam_h, total_d - rear_beam_t],
                                        [rear_beam_h, total_d],
                                        [0, total_d]
                                    ]);
                    }
                }

                // 4. Standoff feet rails (left, right, and center/dividers)
                // Rails run front-to-back with a 45-deg chamfered arch in the middle
                // for side-to-side airflow and 100% support-free printing.
                rail_positions = n > 1
                    ? concat([0, total_w - foot_w], [
                        for (i = [0 : n - 2])
                            wall + cumsum(compartments, i) + i * divider + divider / 2 - foot_w / 2
                      ])
                    : [0, total_w - foot_w];

                for (rx = rail_positions) {
                    translate([rx, 0, 0])
                        difference() {
                            cube([foot_w, total_d, foot_h + 0.1]);
                            // Side-to-side airflow arch in the middle of the rail
                            // 45-degree chamfered trapezoid so it prints support-free along +Y
                            arch_start = 18;
                            arch_end = total_d - 18;
                            if (arch_end - arch_start > 20) {
                                translate([-0.1, 0, -0.1])
                                    rotate([0, 90, 0])
                                        linear_extrude(height = foot_w + 0.2)
                                            polygon([
                                                [0, arch_start],
                                                [-(foot_h - 1.5), arch_start + (foot_h - 1.5)],
                                                [-(foot_h - 1.5), arch_end - (foot_h - 1.5)],
                                                [0, arch_end]
                                            ]);
                            }
                        }
                }
            }

            // 5. Honeycomb cutout in the bottom plate
            // Elongated pointy-top hexagons (scale Y by 1.35) so overhangs are ~40 deg
            hex_dy = (hex_r * 1.5 + hex_gap) * 1.35;
            hex_dx = (sqrt(3) * hex_r + hex_gap);
            margin_x = wall + 8.0;
            margin_y_front = front_wall + 8.0;
            margin_y_back = 8.0;

            intersection() {
                // Keep honeycomb strictly inside each compartment's floor margin
                union() {
                    for (i = [0 : n - 1]) {
                        x0 = wall + (i == 0 ? 0 : cumsum(compartments, i - 1) + i * divider);
                        w_i = compartments[i];
                        translate([x0 + 6.0, margin_y_front, foot_h - 0.1])
                            cube([w_i - 12.0, total_d - margin_y_front - margin_y_back, wall + 0.2]);
                    }
                }
                // Hex grid
                translate([0, 0, foot_h - 0.2])
                    for (row = [0 : floor(total_d / hex_dy) + 1]) {
                        y_pos = row * hex_dy;
                        x_off = (row % 2 == 1) ? hex_dx / 2 : 0;
                        for (col = [0 : floor(total_w / hex_dx) + 1]) {
                            x_pos = col * hex_dx + x_off;
                            translate([x_pos, y_pos, 0])
                                scale([1, 1.35, 1])
                                    rotate([0, 0, 30])
                                        cylinder(r = hex_r, h = wall + 0.4, $fn = 6);
                        }
                    }
            }

            // 6. Front decorative horizontal grooves (blind/recessed, zero light leak)
            if (front_grooves) {
                border_x = 10.0;
                border_z = 8.0;
                z_start = foot_h + border_z;
                z_end = total_h - border_z;
                num_grooves = floor((z_end - z_start) / groove_pitch);
                // Center the groove array vertically on the front face
                used_h = (num_grooves - 1) * groove_pitch + groove_h;
                z_offset = foot_h + (total_h - foot_h - used_h) / 2;

                for (g = [0 : num_grooves - 1]) {
                    translate([border_x, -0.05, z_offset + g * groove_pitch])
                        cube([total_w - 2 * border_x, groove_depth + 0.05, groove_h]);
                }
            }
        }
    }

    if (print_ready) {
        orient_for_print(total_h)
            upright_box();
    } else {
        upright_box();
    }
}
