#!/usr/bin/env python3
"""
===============================================================================
PARAMETRIC FREECAD MODEL: OFFICE CORNER TECH CABINET & FLOATING WALNUT SHELVES
(Final Hybrid Design — Open Divider-Free Lower Box + Slat Spine + 2 Shelves)
===============================================================================
Matches `option_d_final_mockup.jpg` on Scott's 41.0" (45° chamfered) office wall:
  1. OPEN LOWER FLOOR CABINET (SAME 32.00" WIDTH AS SHELVES, NO CENTER DIVIDER):
     - Outer Size: 32.00" W x 16.50" D x 28.00" H (leaves 4.50" wall reveal L/R).
     - Recessed 2.50" Walnut plinth + 1.50" Walnut/Birch bottom deck + 22.00"
       tall x 30.50" wide uninterrupted open bay (holds Corsair PC tower on left
       with 3.6" top USB access clearance + felt storage bin on right).
     - Square 90° 3/4" PureBond Birch side gables (13.25" D x 22.00" H, notched
       at bottom-rear for baseboard) stop flush at the back of the 3.25" 45°
       front corner chamfers — ZERO table-saw bevels needed!
     - 2.00"-thick Torsion-Box Walnut Top Deck (holds Mini PC & Wi-Fi Router)
       + concealed 3/4" Birch upper-rear anti-racking wall anchor cleat.
  2. TWO HOLLOW-BOX FLOATING WALNUT SHELVES ABOVE (32.00" W x 10.00" D x 2.00" T):
     - Middle Shelf (Z = 39.0"–41.0"): 11.0" clear below for router antennas;
       holds tall 12" spiral piano sheet music, Chapman Piloting, & Go gopher.
     - Top Shelf (Z = 54.0"–56.0"): 13.0" clear below for sheet music; holds
       Knuth, Lord of the Rings, and programming hardcovers.
     - Mounted on internal 1.00"-thick laminated Birch stud E-cleats.
  3. 3-SEGMENT MAGNETIC SLAT CABLE SPINE (16.00" WIDE):
     - Runs inside the open cabinet back (22.0" H), above the tech deck (11.0" H),
       and between the two floating shelves (13.0" H) — fits 2x 24"x24" Walldi
       walnut slat tiles or solid S4S walnut slats with a hidden 9.0"x0.75"
       cable raceway behind magnetic snap-off panels!
===============================================================================
"""

import os
import sys
import math
import FreeCAD
import Part
import Spreadsheet
import TechDraw

FreeCAD.Units.setSchema(3)  # ImperialDecimal (inches)
FreeCAD.ParamGet("User parameter:BaseApp/Preferences/Units").SetInt("UserSchema", 3)

INCH = 25.4  # mm per inch


def in_to_mm(val):
    return val * INCH


def v_in(x, y, z):
    return FreeCAD.Vector(x * INCH, y * INCH, z * INCH)


print("=" * 78)
print("  BUILDING FREECAD HYBRID CORNER UNIT (OPEN LOWER BOX + SLAT SPINE + SHELVES)")
print(f"  FreeCAD Version: {FreeCAD.Version()}")
print("=" * 78)

# =============================================================================
# 1. MASTER PARAMETERS (INCHES)
# =============================================================================
WALL_CHAMFER_W       = 41.00   # Measured width across 45° back wall
WALL_CENTER_X        = WALL_CHAMFER_W / 2.0  # 20.50"
BASEBOARD_H          = 4.25
BASEBOARD_T          = 0.625

# Shared Width Across Cabinet & Both Floating Shelves
UNIT_WIDTH           = 32.00   # Same 32.00" width for cabinet & floating shelves!
SIDE_MARGIN          = (WALL_CHAMFER_W - UNIT_WIDTH) / 2.0  # 4.50" each side
UNIT_X_MIN           = SIDE_MARGIN                          # 4.50"
UNIT_X_MAX           = WALL_CHAMFER_W - SIDE_MARGIN         # 36.50"

# Lower Open Cabinet (No Center Divider, Deeper Than Shelves)
CAB_DEPTH            = 16.50   # Deeper than 10" shelves to hold Corsair PC tower
CAB_CORNER_CLIP      = 3.25    # 3.25" x 3.25" 45° front corner chamfer
PLINTH_H             = 2.50    # Recessed walnut toe-kick plinth (Z = 0.00..2.50")
PLINTH_INSET_SIDE    = 1.50
PLINTH_INSET_FRONT   = 1.75
CAB_BOT_THICK        = 1.50    # 3/4" Walnut top face + 3/4" Birch substrate (Z = 2.50..4.00")
CAB_BOT_Z_TOP        = PLINTH_H + CAB_BOT_THICK             # 4.00"
CAB_CLEAR_H          = 22.00   # 22.00" open bay height (3.65" clearance above 18.35" ATX PC)
CAB_SIDE_T           = 0.75    # 3/4" PureBond Birch side gables (no center divider!)
CAB_SIDE_DEPTH       = CAB_DEPTH - CAB_CORNER_CLIP          # 13.25" square side panels!
CAB_TOP_Z_BOT        = CAB_BOT_Z_TOP + CAB_CLEAR_H          # 26.00"
CAB_TOP_THICK        = 2.00    # 2.00" Torsion-Box Walnut Tech Deck (Z = 26.00..28.00")
CAB_TOP_Z_TOP        = CAB_TOP_Z_BOT + CAB_TOP_THICK        # 28.00"
REAR_ANCHOR_CLEAT_H  = 3.50    # Concealed 3/4" Birch anti-racking cleat under rear of top deck

# Hollow-Box Floating Walnut Shelves Above (2 Shelves)
TOP_SKIN_T           = 0.75    # 3/4" PureBond Walnut top skin
CORE_CLEAT_H         = 1.00    # 1.00" laminated Birch internal E-cleat & ribs
BOT_SKIN_T           = 0.25    # 1/4" PureBond Birch (stained walnut) bottom skin
SHELF_THICK          = TOP_SKIN_T + CORE_CLEAT_H + BOT_SKIN_T  # 2.00"
FASCIA_T             = 0.25    # Perimeter walnut edge wrap / fascia
SHELF_DEPTH          = 10.00   # 10.00" deep upper floating shelves
SHELF_CORNER_CLIP    = 2.00    # 2.00" x 2.00" 45° front corner chamfer

MID_SHELF_Z_BOT      = 39.00   # 11.00" clear above 28.00" Tech Deck for router antennas
MID_SHELF_Z_TOP      = MID_SHELF_Z_BOT + SHELF_THICK        # 41.00"

TOP_SHELF_Z_BOT      = 54.00   # 13.00" clear above Mid Shelf for tall spiral sheet music!
TOP_SHELF_Z_TOP      = TOP_SHELF_Z_BOT + SHELF_THICK        # 56.00"

# Internal E-Cleat & Cable Slot Parameters
LEDGER_DEPTH         = 1.50
CENTER_CABLE_GAP_W   = 4.00
ARM_WIDTH            = 1.50

# 3-Segment Vertical Birch & Walnut Slat Cable Spine (16.00" W, Centered)
SPINE_WIDTH          = 16.00
SPINE_X_MIN          = WALL_CENTER_X - SPINE_WIDTH / 2.0    # 12.50"
SPINE_X_MAX          = WALL_CENTER_X + SPINE_WIDTH / 2.0    # 28.50"
RACEWAY_CLEAT_T      = 0.75    # 3/4" Birch wall strips
RACEWAY_CLEAT_W      = 3.50    # Leaves 9.00" W x 0.75" D hidden cable channel
RACEWAY_CHANNEL_W    = SPINE_WIDTH - 2 * RACEWAY_CLEAT_W    # 9.00"
SPINE_BACKER_T       = 0.25    # 1/4" Birch snap-on backer
SLAT_THICK           = 0.50
SLAT_WIDTH           = 1.00
SLAT_COUNT           = 9       # 9 x 1.00" + 8 x 0.875" = 16.000"
SLAT_GAP             = (SPINE_WIDTH - SLAT_COUNT * SLAT_WIDTH) / (SLAT_COUNT - 1)  # 0.875"
SPINE_TOTAL_DEPTH    = RACEWAY_CLEAT_T + SPINE_BACKER_T + SLAT_THICK               # 1.50"

# Recessed Magnet Hardware Parameters (1/2" dia x 1/8" countersunk neodymium magnets + 1/16" strike washers)
# Aligned at X = 13.00" (center of Slat #1) and X = 28.00" (center of Slat #9) so the Forstner bit spur
# lands directly behind a 1/2"-thick solid Walnut slat (3/4" combined wood thickness) and NEVER pokes through a gap!
MAG_RADIUS           = 0.250   # 1/2" (0.50") diameter magnet & strike disc
MAG_POCKET_RADIUS    = 0.258   # Slight radial clearance for 1/2" Forstner counterbore
MAG_CLEAT_DEPTH      = 0.125   # 1/8" flush counterbore in front face of 3/4" Birch wall cleats
STRIKE_WASHER_DEPTH  = 0.0625  # 1/16" flush counterbore in back face of 1/4" Birch backer (behind outer slats)
MAG_X_LEFT           = SPINE_X_MIN + SLAT_WIDTH / 2.0       # 13.00" (center of Slat #1)
MAG_X_RIGHT          = SPINE_X_MAX - SLAT_WIDTH / 2.0       # 28.00" (center of Slat #9)

SPINE_CAB_Z_BOT      = CAB_BOT_Z_TOP                        # 4.00" (inside open lower cabinet!)
SPINE_CAB_H          = CAB_TOP_Z_BOT - CAB_BOT_Z_TOP        # 22.00" (fits 24"x24" Tile #1!)
SPINE_MID_Z_BOT      = CAB_TOP_Z_TOP                        # 28.00"
SPINE_MID_H          = MID_SHELF_Z_BOT - CAB_TOP_Z_TOP      # 11.00" \
SPINE_UPPER_Z_BOT    = MID_SHELF_Z_TOP                      # 41.00"  }-> 11" + 13" = 24.00" (Tile #2!)
SPINE_UPPER_H        = TOP_SHELF_Z_BOT - MID_SHELF_Z_TOP    # 13.00" /

# =============================================================================
# 2. INITIALIZE FREECAD DOCUMENT, SPREADSHEET & GROUPS
# =============================================================================
doc = FreeCAD.newDocument("Corner_Shelf_Hybrid_Unit")
doc.Label = "Corner Tech Cabinet & Floating Walnut Shelves"

sheet = doc.addObject("Spreadsheet::Sheet", "Parameters")
sheet.Label = "00 Parametric Dimensions"
params_rows = [
    ("Parameter", "Value", "Notes"),
    ("Wall_Chamfer_Width", f"{WALL_CHAMFER_W:.2f} in", "45-degree chamfered back wall"),
    ("Unit_Width", f"{UNIT_WIDTH:.2f} in", "Identical width for lower cabinet & upper shelves (4.5 in margins)"),
    ("Cabinet_Depth", f"{CAB_DEPTH:.2f} in", "Deeper lower cabinet holds Corsair ATX PC tower"),
    ("Cabinet_Top_Height", f"{CAB_TOP_Z_TOP:.2f} in", "Tech deck for Mini PC & Wi-Fi Router"),
    ("Cabinet_Clear_Opening", f"{UNIT_WIDTH - 2*CAB_SIDE_T:.2f} W x {CAB_CLEAR_H:.2f} H in", "Single open bay — NO center divider!"),
    ("Cabinet_Birch_Sides", f"{CAB_SIDE_DEPTH:.2f} D x {CAB_CLEAR_H:.2f} H in", "Square 90-deg 3/4 Birch panels ending behind 3.25 in chamfer"),
    ("Floating_Shelf_Depth", f"{SHELF_DEPTH:.2f} in", "Middle & Top hollow-box Walnut floating shelves"),
    ("Mid_Shelf_Top_Height", f"{MID_SHELF_Z_TOP:.2f} in", "11.00 in clear below for router antennas"),
    ("Top_Shelf_Top_Height", f"{TOP_SHELF_Z_TOP:.2f} in", "13.00 in clear below for tall spiral sheet music"),
    ("Slat_Spine_Segments", "22.0 in + 11.0 in + 13.0 in", "16.0 in wide; fits two 24x24 in slat tiles with zero seams"),
    ("Hidden_Cable_Raceway", f"{RACEWAY_CHANNEL_W:.2f} W x {RACEWAY_CLEAT_T:.2f} D in", "Magnetic snap-off covers behind PC & tech deck"),
]
for r_idx, (k, v, note) in enumerate(params_rows, start=1):
    sheet.set(f"A{r_idx}", k)
    sheet.set(f"B{r_idx}", v)
    sheet.set(f"C{r_idx}", note)


def make_group(name, label, parent=None):
    g = doc.addObject("App::DocumentObjectGroup", name)
    g.Label = label
    if parent:
        parent.addObject(g)
    return g


grp_room     = make_group("01_Room_Corner_Context", "01 Room Corner, Standing Desk & Dog Bed (Ref)")
grp_skeleton = make_group("02_Wall_Cleats_And_Raceway", "02 Internal Birch E-Cleats & Cable Raceway")
grp_magnets  = make_group("02b_Recessed_Magnets", "02b Recessed 1/2 in Neodymium Magnets & Strike Discs", grp_skeleton)
grp_cabinet  = make_group("03_Open_Lower_Cabinet", "03 Open Divider-Free Lower Cabinet (32x16.5x28 in)")
grp_spine    = make_group("04_Slat_Cable_Spine", "04 Birch & Walnut Slat Cable Spine (3 Segments)")
grp_shelves  = make_group("05_Floating_Walnut_Shelves", "05 Upper Hollow-Box Floating Walnut Shelves")
grp_smid     = make_group("05a_Mid_Shelf_Music", "05a Middle Floating Shelf (39-41 in, 10 in D)", grp_shelves)
grp_stop     = make_group("05b_Top_Shelf_Books", "05b Top Floating Shelf (54-56 in, 10 in D)", grp_shelves)
grp_staging  = make_group("06_PC_Tech_And_Books", "06 Corsair PC, Basket, Mini PC, Router & Books")

# Colors
COL_WALNUT       = (0.36, 0.22, 0.13)
COL_WALNUT_DARK  = (0.28, 0.16, 0.09)
COL_BIRCH_PLY    = (0.92, 0.83, 0.65)
COL_BIRCH_CLEAT  = (0.86, 0.74, 0.52)
COL_WALL_CREAM   = (0.93, 0.90, 0.84)
COL_DESK_WALNUT  = (0.42, 0.26, 0.16)
COL_DARK_TECH    = (0.14, 0.15, 0.17)
COL_FELT_BIN     = (0.24, 0.25, 0.27)
COL_ROUTER_WHITE = (0.92, 0.93, 0.95)
COL_CABLE_BLUE   = (0.12, 0.48, 0.85)
COL_DOG_BED      = (0.46, 0.48, 0.51)


def set_style(obj, color, transparency=0):
    if hasattr(obj, "ViewObject") and obj.ViewObject:
        obj.ViewObject.ShapeColor = color
        obj.ViewObject.LineColor = (0.15, 0.15, 0.15)
        obj.ViewObject.Transparency = transparency


def add_shape(name, label, group, shape, color, transparency=0):
    obj = doc.addObject("Part::Feature", name)
    obj.Label = label
    obj.Shape = shape
    group.addObject(obj)
    set_style(obj, color, transparency)
    return obj


def make_prism_xy(pts_xy_in, z_bot_in, height_in):
    verts = [v_in(px, py, z_bot_in) for (px, py) in pts_xy_in]
    verts.append(verts[0])
    wire = Part.makePolygon(verts)
    face = Part.Face(wire)
    return face.extrude(v_in(0, 0, height_in))


def make_box_part(name, label, group, x, y, z, dx, dy, dz, color, transparency=0):
    shape = Part.makeBox(in_to_mm(dx), in_to_mm(dy), in_to_mm(dz), v_in(x, y, z))
    return add_shape(name, label, group, shape, color, transparency)


# =============================================================================
# 3. GROUP 01: 41" CHAMFERED ROOM WALLS, STANDING DESK & DOG BED IN FRONT
# =============================================================================
print("  [*] Modeling 41\" angled corner walls, standing desk & dog bed...")
wall_t = 1.00
side_wall_len = 30.00
s45 = side_wall_len / math.sqrt(2.0)

wall_poly = [
    (-s45, -s45),
    (0.0, 0.0),
    (WALL_CHAMFER_W, 0.0),
    (WALL_CHAMFER_W + s45, -s45),
    (WALL_CHAMFER_W + s45 + wall_t * 0.707, -s45 + wall_t * 0.707),
    (WALL_CHAMFER_W, wall_t),
    (0.0, wall_t),
    (-s45 - wall_t * 0.707, -s45 + wall_t * 0.707),
]
add_shape("Corner_Walls_41in_Chamfer", "41in Chamfered Corner Walls", grp_room,
          make_prism_xy(wall_poly, 0.0, 74.0), COL_WALL_CREAM, transparency=65)

make_box_part("Baseboard_41in", "Baseboard Trim (4.25 in H)", grp_room,
              0.0, -BASEBOARD_T, 0.0, WALL_CHAMFER_W, BASEBOARD_T, BASEBOARD_H,
              (0.96, 0.96, 0.96), transparency=45)

# Standing desk corner on left wall (6.5" from crease, 25" deep, seated at 29"–30")
u_lx, u_ly = -0.7071068, -0.7071068
n_lx, n_ly = +0.7071068, -0.7071068
g_desk = 6.5
d_desk = 25.0
w_desk_slice = 18.0
p1 = (g_desk * u_lx, g_desk * u_ly)
p2 = (p1[0] + d_desk * n_lx, p1[1] + d_desk * n_ly)
p3 = (p2[0] + w_desk_slice * u_lx, p2[1] + w_desk_slice * u_ly)
p4 = (p1[0] + w_desk_slice * u_lx, p1[1] + w_desk_slice * u_ly)
add_shape("Standing_Desk_Corner_Ref", "Standing Desk Corner (Seated 30 in)", grp_room,
          make_prism_xy([p1, p2, p3, p4], 29.0, 1.0), COL_DESK_WALNUT, transparency=40)

# Dog Bed positioned cleanly on the rug in front of the open lower cabinet
make_box_part("Dog_Bed_In_Front", "Dog Bed on Floor in Front", grp_room,
              WALL_CENTER_X - 13.0, -(CAB_DEPTH + 21.5), 0.0, 26.0, 20.0, 6.0,
              COL_DOG_BED, transparency=45)


# =============================================================================
# 4. GROUP 03: OPEN DIVIDER-FREE LOWER CABINET (32.0" W x 16.5" D x 28.0" H)
# =============================================================================
print("  [*] Modeling Open Divider-Free Lower Cabinet (32\" W x 16.5\" D x 28\" H)...")
millwork_solids = []

x0, x1 = UNIT_X_MIN, UNIT_X_MAX

# 4a. Recessed Dark Walnut Plinth Box (29.0" W x 14.0" D x 2.5" H, notched clear of baseboard)
plinth_w = UNIT_WIDTH - 2 * PLINTH_INSET_SIDE  # 29.00"
plinth_y_back = -0.75  # clears 0.625" baseboard
plinth_d = (CAB_DEPTH - PLINTH_INSET_FRONT) - 0.75  # 14.00"
plinth_outer = Part.makeBox(in_to_mm(plinth_w), in_to_mm(plinth_d), in_to_mm(PLINTH_H),
                            v_in(x0 + PLINTH_INSET_SIDE, -(0.75 + plinth_d), 0.0))
plinth_void = Part.makeBox(in_to_mm(plinth_w - 1.50), in_to_mm(plinth_d - 1.50), in_to_mm(PLINTH_H + 0.2),
                           v_in(x0 + PLINTH_INSET_SIDE + 0.75, -(0.75 + plinth_d - 0.75), -0.1))
plinth_obj = add_shape("Cab_Recessed_Plinth", "Cabinet Recessed Plinth (3/4 Birch w/ Walnut Wrap, 29x14x2.5 in)",
                       grp_cabinet, plinth_outer.cut(plinth_void), COL_WALNUT_DARK)
millwork_solids.append(plinth_obj)

# 4b. Bottom Deck Slab (1.50" thick: 3/4" Birch lower layer + 3/4" Walnut upper deck, 3.25" 45° corner clips)
cc = CAB_CORNER_CLIP
cab_plan_pts = [
    (x0, 0.0),
    (x1, 0.0),
    (x1, -(CAB_DEPTH - cc)),
    (x1 - cc, -CAB_DEPTH),
    (x0 + cc, -CAB_DEPTH),
    (x0, -(CAB_DEPTH - cc)),
]
# Notch rear 0.70" x 1.85" at Z=2.50..4.25" so bottom slab pushes flush over 4.25" baseboard!
bot_birch_shape = make_prism_xy(cab_plan_pts, PLINTH_H, 0.75)
bb_cut_bot = Part.makeBox(in_to_mm(UNIT_WIDTH + 1.0), in_to_mm(BASEBOARD_T + 0.05), in_to_mm(2.0),
                          v_in(x0 - 0.5, -(BASEBOARD_T + 0.05), PLINTH_H - 0.1))
bot_birch_shape = bot_birch_shape.cut(bb_cut_bot)
bot_birch_obj = add_shape("Cab_Bottom_Birch_Core", "Cabinet Bottom Core (3/4 Birch, 32x16.5 in)",
                          grp_cabinet, bot_birch_shape, COL_BIRCH_PLY)

bot_walnut_shape = make_prism_xy(cab_plan_pts, PLINTH_H + 0.75, 0.75).cut(bb_cut_bot)
bot_walnut_obj = add_shape("Cab_Bottom_Walnut_Deck", "Cabinet Bottom Deck (3/4 Walnut Top, 32x16.5 in)",
                           grp_cabinet, bot_walnut_shape, COL_WALNUT)
millwork_solids.extend([bot_birch_obj, bot_walnut_obj])

# 4c. Left & Right Vertical 3/4" Birch Side Gables (Square 90° cuts, 13.25" D x 22.00" H — NO CENTER DIVIDER!)
side_raw_l = Part.makeBox(in_to_mm(CAB_SIDE_T), in_to_mm(CAB_SIDE_DEPTH), in_to_mm(CAB_CLEAR_H),
                          v_in(x0, -CAB_SIDE_DEPTH, CAB_BOT_Z_TOP))
# Small bottom-rear notch (0.65" D x 0.35" H) clears top of 4.25" baseboard
bb_side_cut_l = Part.makeBox(in_to_mm(CAB_SIDE_T + 0.2), in_to_mm(BASEBOARD_T + 0.05), in_to_mm(0.35),
                             v_in(x0 - 0.1, -(BASEBOARD_T + 0.05), CAB_BOT_Z_TOP - 0.05))
side_l_obj = add_shape("Cab_Side_Gable_Left", f"Cabinet Left Side (3/4 Birch, {CAB_SIDE_DEPTH:.2f}x{CAB_CLEAR_H:.1f} in)",
                       grp_cabinet, side_raw_l.cut(bb_side_cut_l), COL_BIRCH_PLY)

side_raw_r = Part.makeBox(in_to_mm(CAB_SIDE_T), in_to_mm(CAB_SIDE_DEPTH), in_to_mm(CAB_CLEAR_H),
                          v_in(x1 - CAB_SIDE_T, -CAB_SIDE_DEPTH, CAB_BOT_Z_TOP))
bb_side_cut_r = Part.makeBox(in_to_mm(CAB_SIDE_T + 0.2), in_to_mm(BASEBOARD_T + 0.05), in_to_mm(0.35),
                             v_in(x1 - CAB_SIDE_T - 0.1, -(BASEBOARD_T + 0.05), CAB_BOT_Z_TOP - 0.05))
side_r_obj = add_shape("Cab_Side_Gable_Right", f"Cabinet Right Side (3/4 Birch, {CAB_SIDE_DEPTH:.2f}x{CAB_CLEAR_H:.1f} in)",
                       grp_cabinet, side_raw_r.cut(bb_side_cut_r), COL_BIRCH_PLY)
millwork_solids.extend([side_l_obj, side_r_obj])

# 4d. Concealed Upper-Rear Anti-Racking Wall Anchor Cleats (Left & Right of 16" Spine, 3/4" Birch x 3.5" H)
# Prevents any lateral sway across the 30.5" divider-free open span and anchors cabinet to wall studs!
wing_w = SPINE_X_MIN - (x0 + CAB_SIDE_T)  # 12.50 - 5.25 = 7.25"
anti_rack_l = make_box_part(
    "Cab_Rear_Anchor_Cleat_L", "Cabinet Rear Anti-Racking Anchor L (3/4 Birch, 7.25x3.5 in)",
    grp_skeleton, x0 + CAB_SIDE_T, -0.75, CAB_TOP_Z_BOT - REAR_ANCHOR_CLEAT_H,
    wing_w, 0.75, REAR_ANCHOR_CLEAT_H, COL_BIRCH_CLEAT,
)
anti_rack_r = make_box_part(
    "Cab_Rear_Anchor_Cleat_R", "Cabinet Rear Anti-Racking Anchor R (3/4 Birch, 7.25x3.5 in)",
    grp_skeleton, SPINE_X_MAX, -0.75, CAB_TOP_Z_BOT - REAR_ANCHOR_CLEAT_H,
    wing_w, 0.75, REAR_ANCHOR_CLEAT_H, COL_BIRCH_CLEAT,
)
millwork_solids.extend([anti_rack_l, anti_rack_r])


# =============================================================================
# 5. HOLLOW-BOX BUILDER (USED FOR CABINET 2" TOP TECH DECK & BOTH UPPER SHELVES)
# =============================================================================
def build_hollow_slab(tag_id, label_prefix, grp, z_bot, depth, corner_clip, is_wall_ecleat=True, has_cable_slot=False):
    """
    Builds a 2.00"-thick chamfered Walnut torsion-box slab:
      - Top 3/4" PureBond Walnut skin
      - Bottom 1/4" PureBond Birch/Walnut skin
      - Perimeter 1/4" Walnut edge wrap (2.00" H)
      - Internal 1.00" Birch structural skeleton (either wall-mounted E-Cleat
        for floating shelves, or full-span twin torsion beams for the 30.5"
        divider-free cabinet top deck!)
    """
    solids = []
    f = FASCIA_T
    c = corner_clip

    outer_pts = [
        (x0, 0.0),
        (x1, 0.0),
        (x1, -(depth - c)),
        (x1 - c, -depth),
        (x0 + c, -depth),
        (x0, -(depth - c)),
    ]
    d_diag = f * (math.sqrt(2.0) - 1.0)
    inner_pts = [
        (x0 + f, 0.0),
        (x1 - f, 0.0),
        (x1 - f, -(depth - c - d_diag)),
        (x1 - c - d_diag, -(depth - f)),
        (x0 + c + d_diag, -(depth - f)),
        (x0 + f, -(depth - c - d_diag)),
    ]

    # Top 3/4" Walnut Skin
    top_shape = make_prism_xy(inner_pts, z_bot + BOT_SKIN_T + CORE_CLEAT_H, TOP_SKIN_T)
    if has_cable_slot:
        slot_cut = Part.makeBox(
            in_to_mm(CENTER_CABLE_GAP_W), in_to_mm(2.15), in_to_mm(TOP_SKIN_T + 0.2),
            v_in(WALL_CENTER_X - CENTER_CABLE_GAP_W / 2.0, -2.10, z_bot + BOT_SKIN_T + CORE_CLEAT_H - 0.1),
        )
        top_shape = top_shape.cut(slot_cut)
    top_obj = add_shape(f"{tag_id}_Top_Walnut_Skin",
                        f"{label_prefix} Top Skin (3/4 Walnut, {UNIT_WIDTH - 2*f:.1f}x{depth - f:.2f} in)",
                        grp, top_shape, COL_WALNUT)
    solids.append(top_obj)

    # Bottom 1/4" Skin
    bot_shape = make_prism_xy(inner_pts, z_bot, BOT_SKIN_T)
    if has_cable_slot:
        slot_cut_b = Part.makeBox(
            in_to_mm(CENTER_CABLE_GAP_W), in_to_mm(2.15), in_to_mm(BOT_SKIN_T + 0.2),
            v_in(WALL_CENTER_X - CENTER_CABLE_GAP_W / 2.0, -2.10, z_bot - 0.1),
        )
        bot_shape = bot_shape.cut(slot_cut_b)
    bot_obj = add_shape(f"{tag_id}_Bottom_Skin",
                        f"{label_prefix} Bottom Skin (1/4 Ply, {UNIT_WIDTH - 2*f:.1f}x{depth - f:.2f} in)",
                        grp, bot_shape, COL_WALNUT_DARK)
    solids.append(bot_obj)

    # Perimeter 2.00"-Tall Walnut Fascia / Edge Band
    fascia_shape = make_prism_xy(outer_pts, z_bot, SHELF_THICK).cut(
        make_prism_xy(inner_pts, z_bot - 0.1, SHELF_THICK + 0.2)
    )
    fascia_obj = add_shape(f"{tag_id}_Walnut_Perimeter_Fascia",
                           f"{label_prefix} Walnut Edge Wrap (2.00 in H)",
                           grp, fascia_shape, COL_WALNUT_DARK)
    solids.append(fascia_obj)

    z_core = z_bot + BOT_SKIN_T
    rib_w = (x1 - c) - (x0 + c) - 0.50

    if is_wall_ecleat:
        # Floating Shelf Internal Birch Wall E-Cleat
        ledger_inset = 0.75
        led_l_x0 = x0 + ledger_inset
        led_l_w  = (WALL_CENTER_X - CENTER_CABLE_GAP_W / 2.0) - led_l_x0
        led_r_x0 = WALL_CENTER_X + CENTER_CABLE_GAP_W / 2.0
        led_r_w  = (x1 - ledger_inset) - led_r_x0

        led_l = Part.makeBox(in_to_mm(led_l_w), in_to_mm(LEDGER_DEPTH), in_to_mm(CORE_CLEAT_H),
                             v_in(led_l_x0, -LEDGER_DEPTH, z_core))
        led_r = Part.makeBox(in_to_mm(led_r_w), in_to_mm(LEDGER_DEPTH), in_to_mm(CORE_CLEAT_H),
                             v_in(led_r_x0, -LEDGER_DEPTH, z_core))

        arm_len = depth - LEDGER_DEPTH - f - 1.25
        arm_xs = [
            x0 + c + 0.50,
            WALL_CENTER_X - CENTER_CABLE_GAP_W / 2.0 - ARM_WIDTH - 0.50,
            WALL_CENTER_X + CENTER_CABLE_GAP_W / 2.0 + 0.50,
            x1 - c - ARM_WIDTH - 0.50,
        ]
        ecleat_parts = [led_l, led_r]
        for ax in arm_xs:
            ecleat_parts.append(
                Part.makeBox(in_to_mm(ARM_WIDTH), in_to_mm(arm_len), in_to_mm(CORE_CLEAT_H),
                             v_in(ax, -(LEDGER_DEPTH + arm_len), z_core))
            )

        front_rib = Part.makeBox(in_to_mm(rib_w), in_to_mm(1.00), in_to_mm(CORE_CLEAT_H),
                                 v_in(WALL_CENTER_X - rib_w / 2.0, -(depth - f - 1.00), z_core))
        add_shape(f"{tag_id}_Internal_Front_Rib",
                  f"{label_prefix} Internal Front Rib (1x1x{rib_w:.1f} in Birch)",
                  grp, front_rib, COL_BIRCH_PLY)

        ecleat_obj = add_shape(f"{tag_id}_Wall_ECleat",
                               f"{label_prefix} Wall E-Cleat (1.00 in Laminated Birch)",
                               grp_skeleton, Part.makeCompound(ecleat_parts), COL_BIRCH_CLEAT)
        solids.append(ecleat_obj)
    else:
        # Cabinet Top Torsion-Box Internal Frame (spans 30.5" with ZERO sag and NO center divider!)
        # Full-span front beam + mid beam + left/right end blocks + split rear ledger (around 4" cable slot)
        beam_span = UNIT_WIDTH - 2 * f - 3.00  # 28.50" (sits cleanly between 1.50" left & right end blocks)
        front_beam = Part.makeBox(in_to_mm(rib_w), in_to_mm(1.50), in_to_mm(CORE_CLEAT_H),
                                  v_in(WALL_CENTER_X - rib_w / 2.0, -(depth - f - 1.50), z_core))
        mid_beam = Part.makeBox(in_to_mm(beam_span), in_to_mm(1.50), in_to_mm(CORE_CLEAT_H),
                                v_in(WALL_CENTER_X - beam_span / 2.0, -8.50, z_core))
        side_blk_l = Part.makeBox(in_to_mm(1.50), in_to_mm(CAB_SIDE_DEPTH - 0.50), in_to_mm(CORE_CLEAT_H),
                                  v_in(x0 + f, -(CAB_SIDE_DEPTH - 0.50), z_core))
        side_blk_r = Part.makeBox(in_to_mm(1.50), in_to_mm(CAB_SIDE_DEPTH - 0.50), in_to_mm(CORE_CLEAT_H),
                                  v_in(x1 - f - 1.50, -(CAB_SIDE_DEPTH - 0.50), z_core))
        rear_l_w = (WALL_CENTER_X - CENTER_CABLE_GAP_W / 2.0) - (x0 + f + 1.50)
        rear_l = Part.makeBox(in_to_mm(rear_l_w), in_to_mm(1.50), in_to_mm(CORE_CLEAT_H),
                              v_in(x0 + f + 1.50, -1.50, z_core))
        rear_r = Part.makeBox(in_to_mm(rear_l_w), in_to_mm(1.50), in_to_mm(CORE_CLEAT_H),
                              v_in(WALL_CENTER_X + CENTER_CABLE_GAP_W / 2.0, -1.50, z_core))
        torsion_obj = add_shape(
            f"{tag_id}_Torsion_Core",
            "Cabinet Top Torsion-Box Core (1.00 in Birch Twin-Beam Frame)",
            grp, Part.makeCompound([front_beam, mid_beam, side_blk_l, side_blk_r, rear_l, rear_r]),
            COL_BIRCH_CLEAT,
        )
        solids.append(torsion_obj)

    return solids


print("  [*] Modeling Cabinet 2.0\" Torsion-Box Tech Deck & 2 Floating Walnut Shelves...")
cab_top_solids = build_hollow_slab(
    "CabTop", "Cabinet Tech Deck", grp_cabinet,
    CAB_TOP_Z_BOT, CAB_DEPTH, CAB_CORNER_CLIP, is_wall_ecleat=False, has_cable_slot=True
)
mid_shelf_solids = build_hollow_slab(
    "MidShelf", "Middle Floating Shelf", grp_smid,
    MID_SHELF_Z_BOT, SHELF_DEPTH, SHELF_CORNER_CLIP, is_wall_ecleat=True, has_cable_slot=False
)
top_shelf_solids = build_hollow_slab(
    "TopShelf", "Top Floating Shelf", grp_stop,
    TOP_SHELF_Z_BOT, SHELF_DEPTH, SHELF_CORNER_CLIP, is_wall_ecleat=True, has_cable_slot=False
)
millwork_solids.extend(cab_top_solids + mid_shelf_solids + top_shelf_solids)


# =============================================================================
# 6. GROUP 04: 3-SEGMENT VERTICAL BIRCH & WALNUT SLAT CABLE SPINE
# =============================================================================
print("  [*] Modeling 3-Segment Slat Cable Spine (Inside Cabinet + Mid + Upper)...")

spine_segments = [
    ("Cab",   SPINE_CAB_Z_BOT,   SPINE_CAB_H,   "Inside Cabinet (Magnetic Pop-Off Cover)"),
    ("Mid",   SPINE_MID_Z_BOT,   SPINE_MID_H,   "Above Tech Deck (Magnetic Pop-Off Cover)"),
    ("Upper", SPINE_UPPER_Z_BOT, SPINE_UPPER_H, "Between Floating Shelves"),
]

for seg_id, z_bot, seg_h, desc in spine_segments:
    # Magnet Z centers: inset 2.5" from top/bottom on 22" Cab spine, 2.0" on 11" Mid & 13" Upper spines
    z_inset = 2.50 if seg_h > 15.0 else 2.00
    mag_zs = [z_bot + z_inset, z_bot + seg_h - z_inset]

    cleat_l_shape = Part.makeBox(in_to_mm(RACEWAY_CLEAT_W), in_to_mm(RACEWAY_CLEAT_T), in_to_mm(seg_h),
                                 v_in(SPINE_X_MIN, -RACEWAY_CLEAT_T, z_bot))
    cleat_r_shape = Part.makeBox(in_to_mm(RACEWAY_CLEAT_W), in_to_mm(RACEWAY_CLEAT_T), in_to_mm(seg_h),
                                 v_in(SPINE_X_MAX - RACEWAY_CLEAT_W, -RACEWAY_CLEAT_T, z_bot))
    backer_shape  = Part.makeBox(in_to_mm(SPINE_WIDTH), in_to_mm(SPINE_BACKER_T), in_to_mm(seg_h),
                                 v_in(SPINE_X_MIN, -(RACEWAY_CLEAT_T + SPINE_BACKER_T), z_bot))

    cleat_mags = []
    backer_washers = []
    y_axis = FreeCAD.Vector(0, 1, 0)

    for mz in mag_zs:
        for side_tag, mx, target_cleat in [("L", MAG_X_LEFT, "L"), ("R", MAG_X_RIGHT, "R")]:
            # 1. Counterbore 1/2" dia x 1/8" deep into front face (Y = -0.75" -> -0.625") of 3/4" Wall Cleat
            pocket_cleat = Part.makeCylinder(
                in_to_mm(MAG_POCKET_RADIUS), in_to_mm(MAG_CLEAT_DEPTH + 0.02),
                v_in(mx, -(RACEWAY_CLEAT_T + 0.02), mz), y_axis
            )
            if target_cleat == "L":
                cleat_l_shape = cleat_l_shape.cut(pocket_cleat)
            else:
                cleat_r_shape = cleat_r_shape.cut(pocket_cleat)

            # Flush 1/2" x 1/8" Neodymium Cup Magnet inside cleat pocket
            mag_cyl = Part.makeCylinder(
                in_to_mm(MAG_RADIUS), in_to_mm(MAG_CLEAT_DEPTH),
                v_in(mx, -RACEWAY_CLEAT_T, mz), y_axis
            )
            cleat_mags.append(mag_cyl)

            # 2. Counterbore 1/2" dia x 1/16" deep into back face (Y = -0.8125" -> -0.75") of 1/4" Birch Backer
            #    (Aligned directly behind outer 1" Walnut slats so Forstner spur never pokes through a gap!)
            pocket_backer = Part.makeCylinder(
                in_to_mm(MAG_POCKET_RADIUS), in_to_mm(STRIKE_WASHER_DEPTH + 0.02),
                v_in(mx, -(RACEWAY_CLEAT_T + STRIKE_WASHER_DEPTH), mz), y_axis
            )
            backer_shape = backer_shape.cut(pocket_backer)

            # Flush 1/2" x 1/16" Steel Strike Washer inside backer pocket
            washer_cyl = Part.makeCylinder(
                in_to_mm(MAG_RADIUS), in_to_mm(STRIKE_WASHER_DEPTH),
                v_in(mx, -(RACEWAY_CLEAT_T + STRIKE_WASHER_DEPTH), mz), y_axis
            )
            backer_washers.append(washer_cyl)

    cleat_l = add_shape(
        f"Spine_{seg_id}_WallCleat_L",
        f"Spine {seg_id} Wall Cleat L (3/4 Birch w/ 1/2 in Magnet Counterbores)",
        grp_skeleton, cleat_l_shape, COL_BIRCH_CLEAT,
    )
    cleat_r = add_shape(
        f"Spine_{seg_id}_WallCleat_R",
        f"Spine {seg_id} Wall Cleat R (3/4 Birch w/ 1/2 in Magnet Counterbores)",
        grp_skeleton, cleat_r_shape, COL_BIRCH_CLEAT,
    )
    backer = add_shape(
        f"Spine_{seg_id}_Birch_Backer",
        f"Spine {seg_id} Backer ({desc}, 1/4 Birch w/ Flush Strike Pockets)",
        grp_spine, backer_shape, COL_BIRCH_PLY,
    )
    mags_obj = add_shape(
        f"Spine_{seg_id}_Cleat_Magnets_4x",
        f"Spine {seg_id} Recessed Neodymium Magnets (4x 1/2x1/8 in)",
        grp_magnets, Part.makeCompound(cleat_mags), (0.78, 0.82, 0.86),
    )
    washers_obj = add_shape(
        f"Spine_{seg_id}_Strike_Washers_4x",
        f"Spine {seg_id} Recessed Steel Strike Washers (4x 1/2x1/16 in)",
        grp_magnets, Part.makeCompound(backer_washers), (0.32, 0.35, 0.38),
    )
    slat_boxes = [
        Part.makeBox(in_to_mm(SLAT_WIDTH), in_to_mm(SLAT_THICK), in_to_mm(seg_h),
                     v_in(SPINE_X_MIN + i * (SLAT_WIDTH + SLAT_GAP), -SPINE_TOTAL_DEPTH, z_bot))
        for i in range(SLAT_COUNT)
    ]
    slats_obj = add_shape(
        f"Spine_{seg_id}_Walnut_Slats_9x",
        f"Spine {seg_id} Walnut Slats (9x 0.5x1.0x{seg_h:.1f} in)",
        grp_spine, Part.makeCompound(slat_boxes), COL_WALNUT,
    )
    millwork_solids.extend([cleat_l, cleat_r, backer, mags_obj, washers_obj, slats_obj])

# Hidden cables inside the 9.0" x 0.75" raceway
cable_eth = Part.makeCylinder(in_to_mm(0.16), in_to_mm(25.0), v_in(WALL_CENTER_X - 0.8, -0.38, 4.0))
cable_pwr = Part.makeCylinder(in_to_mm(0.20), in_to_mm(25.0), v_in(WALL_CENTER_X + 0.8, -0.38, 4.0))
add_shape("Hidden_Ethernet_Cable", "Hidden Cat6 Cable (Inside Raceway)", grp_skeleton, cable_eth, COL_CABLE_BLUE)
add_shape("Hidden_Power_Cord", "Hidden Power Cord (Inside Raceway)", grp_skeleton, cable_pwr, COL_DARK_TECH)


# =============================================================================
# 7. GROUP 06: CORSAIR PC TOWER, FELT BASKET, MINI PC, ROUTER & BOOKS
# =============================================================================
print("  [*] Staging Corsair PC tower, felt basket, Mini PC, Router & Books...")

# Corsair ATX Mid-Tower PC inside left of open lower bay (9.0" W x 15.0" D x 18.35" H)
make_box_part("Corsair_PC_Tower", "Corsair Desktop PC Tower (9.0x15.0x18.35 in)", grp_staging,
              6.25, -16.0, CAB_BOT_Z_TOP, 9.0, 14.5, 18.35, COL_DARK_TECH)

# Charcoal Felt Storage Basket on right of open lower bay (13.0" W x 11.5" D x 9.5" H)
basket_outer = Part.makeBox(in_to_mm(13.0), in_to_mm(11.5), in_to_mm(9.5),
                            v_in(21.5, -14.5, CAB_BOT_Z_TOP))
basket_inner = Part.makeBox(in_to_mm(12.2), in_to_mm(10.7), in_to_mm(9.0),
                            v_in(21.9, -14.1, CAB_BOT_Z_TOP + 0.6))
add_shape("Charcoal_Felt_Basket", "Charcoal Felt Storage Basket (13x11.5x9.5 in)", grp_staging,
          basket_outer.cut(basket_inner), COL_FELT_BIN)

# Mini PC + Wi-Fi Router sitting on top of the 28.0" Cabinet Tech Deck
make_box_part("Mini_PC_Box", "Mini PC (5x5x1.8 in)", grp_staging,
              10.0, -9.5, CAB_TOP_Z_TOP, 5.0, 5.0, 1.8, COL_DARK_TECH)

make_box_part("WiFi_Router_Body", "Wi-Fi Router", grp_staging,
              25.0, -9.5, CAB_TOP_Z_TOP, 6.2, 4.8, 1.4, COL_ROUTER_WHITE)
ant_l = Part.makeCylinder(in_to_mm(0.20), in_to_mm(5.5), v_in(25.7, -5.2, CAB_TOP_Z_TOP + 1.4))
ant_r = Part.makeCylinder(in_to_mm(0.20), in_to_mm(5.5), v_in(30.5, -5.2, CAB_TOP_Z_TOP + 1.4))
add_shape("WiFi_Router_Antennas", "Router Antennas", grp_staging,
          Part.makeCompound([ant_l, ant_r]), COL_ROUTER_WHITE)


def make_walnut_bookend(name, label, x_outer, z_shelf_top, side="L"):
    cheek_t, be_d, be_h, foot_w, y_back = 0.75, 6.50, 5.50, 3.00, -1.75
    if side == "L":
        cheek = Part.makeBox(in_to_mm(cheek_t), in_to_mm(be_d), in_to_mm(be_h),
                             v_in(x_outer, y_back - be_d, z_shelf_top))
        foot = Part.makeBox(in_to_mm(foot_w), in_to_mm(be_d), in_to_mm(0.25),
                            v_in(x_outer + cheek_t, y_back - be_d, z_shelf_top))
    else:
        cheek = Part.makeBox(in_to_mm(cheek_t), in_to_mm(be_d), in_to_mm(be_h),
                             v_in(x_outer - cheek_t, y_back - be_d, z_shelf_top))
        foot = Part.makeBox(in_to_mm(foot_w), in_to_mm(be_d), in_to_mm(0.25),
                            v_in(x_outer - cheek_t - foot_w, y_back - be_d, z_shelf_top))
    obj = add_shape(name, label, grp_staging, cheek.fuse(foot), COL_WALNUT)
    millwork_solids.append(obj)
    return obj


make_walnut_bookend("Bookend_Mid_L", "Walnut Bookend Middle Left", 9.0, MID_SHELF_Z_TOP, "L")
make_walnut_bookend("Bookend_Mid_R", "Walnut Bookend Middle Right", 19.5, MID_SHELF_Z_TOP, "R")
make_walnut_bookend("Bookend_Top_L", "Walnut Bookend Top Left", 9.5, TOP_SHELF_Z_TOP, "L")
make_walnut_bookend("Bookend_Top_R", "Walnut Bookend Top Right", 31.5, TOP_SHELF_Z_TOP, "R")

# Spiral Sheet Music & Chapman on Middle Shelf (13.0" clear height!)
mid_books_spec = [
    ("Music_Book_1", 9.75,  0.55, 8.2, 12.0, (0.94, 0.94, 0.96)),
    ("Music_Book_2", 10.35, 0.55, 8.2, 12.2, (0.88, 0.90, 0.93)),
    ("Music_Book_3", 10.95, 0.60, 8.0, 11.8, (0.95, 0.93, 0.88)),
    ("Chapman_Piloting", 11.60, 1.65, 8.2, 11.6, (0.78, 0.14, 0.18)),
    ("Music_Binder_4", 13.30, 0.85, 8.1, 11.9, (0.20, 0.22, 0.26)),
]
for bname, bx, bw, bd, bh, bcol in mid_books_spec:
    make_box_part(bname, bname.replace("_", " "), grp_staging,
                  bx, -1.65 - bd, MID_SHELF_Z_TOP + 0.25, bw, bd, bh, bcol)

# Go Gopher Plushie on right side of Middle Shelf!
gopher_body = Part.makeCylinder(in_to_mm(2.1), in_to_mm(5.5), v_in(26.0, -5.5, MID_SHELF_Z_TOP))
add_shape("Go_Gopher_Plushie", "Blue Go Gopher Plushie", grp_staging, gopher_body, (0.35, 0.72, 0.90))

# Hardcovers on Top Shelf
top_books_spec = [
    ("LotR_1",    10.25, 1.35, 6.5, 9.2, (0.16, 0.18, 0.22)),
    ("LotR_2",    11.65, 1.35, 6.5, 9.2, (0.16, 0.18, 0.22)),
    ("LotR_3",    13.05, 1.40, 6.5, 9.2, (0.16, 0.18, 0.22)),
    ("Knuth_V1",  14.55, 1.65, 7.0, 9.6, (0.88, 0.86, 0.80)),
    ("Knuth_V2",  16.25, 1.65, 7.0, 9.6, (0.88, 0.86, 0.80)),
    ("Knuth_V3",  17.95, 1.65, 7.0, 9.6, (0.88, 0.86, 0.80)),
    ("Knuth_V4A", 19.65, 1.75, 7.0, 9.6, (0.88, 0.86, 0.80)),
    ("Go_Book",   21.50, 1.10, 6.8, 9.1, (0.12, 0.52, 0.78)),
    ("Art_Of_Elec", 22.65, 2.10, 7.2, 9.8, (0.24, 0.34, 0.48)),
]
for bname, bx, bw, bd, bh, bcol in top_books_spec:
    make_box_part(bname, bname.replace("_", " "), grp_staging,
                  bx, -1.65 - bd, TOP_SHELF_Z_TOP + 0.25, bw, bd, bh, bcol)

doc.recompute()
print("  [+] All 3D solid assemblies built and recomputed cleanly!")


# =============================================================================
# 8. GROUP 07: TECHDRAW SHOP BLUEPRINT PAGE
# =============================================================================
print("  [*] Generating TechDraw Blueprint Sheet...")
grp_drawings = make_group("07_Technical_Drawings", "07 Technical Drawings (Shop Blueprint)")
tmpl_file = "/home/scott/20p/cad/bambu-table/drawing_template.svg"

page = None
if os.path.exists(tmpl_file):
    page = doc.addObject("TechDraw::DrawPage", "Page_Corner_Unit_Shop_Sheet")
    page.Label = "Hybrid Corner Unit - Elevations & Specs"
    template = doc.addObject("TechDraw::DrawSVGTemplate", "Template_Corner_Unit")
    template.Template = tmpl_file
    page.Template = template
    grp_drawings.addObject(page)
    grp_drawings.addObject(template)
    doc.recompute()

    template.setEditFieldContent("DrawingTitle1", "OFFICE CORNER TECH CABINET & FLOATING WALNUT SHELVES")
    template.setEditFieldContent("DrawingTitle2", "32\" OPEN DIVIDER-FREE LOWER BOX + 2 FLOATING SHELVES")
    template.setEditFieldContent("DrawingTitle3", "MAGNETIC SLAT CABLE RACEWAY • 41\" CHAMFERED WALL")
    template.setEditFieldContent("DrawnBy", "Scott Kirkwood")
    template.setEditFieldContent("Sheet", "1 of 1")
    template.setEditFieldContent("scale", "1:16")
    template.setEditFieldContent("CompanyName", "OFFICE MILLWORK BLUEPRINTS")
    template.setEditFieldContent("CompanyAddress", "ALL UNITS: INCHES (\")")

    v_front = doc.addObject("TechDraw::DrawViewPart", "View_Front_Elevation")
    v_front.Source = millwork_solids
    v_front.Direction = FreeCAD.Vector(0, -1, 0)
    v_front.XDirection = FreeCAD.Vector(1, 0, 0)
    v_front.ScaleType = "Custom"
    v_front.Scale = 0.065
    page.addView(v_front)
    v_front.X = 105.0
    v_front.Y = 160.0
    grp_drawings.addObject(v_front)

    v_side = doc.addObject("TechDraw::DrawViewPart", "View_Side_Section")
    v_side.Source = millwork_solids
    v_side.Direction = FreeCAD.Vector(1, 0, 0)
    v_side.XDirection = FreeCAD.Vector(0, -1, 0)
    v_side.ScaleType = "Custom"
    v_side.Scale = 0.065
    page.addView(v_side)
    v_side.X = 225.0
    v_side.Y = 160.0
    grp_drawings.addObject(v_side)

    v_iso = doc.addObject("TechDraw::DrawViewPart", "View_Isometric_3D")
    v_iso.Source = millwork_solids
    v_iso.Direction = FreeCAD.Vector(-0.8, -1.2, 0.7)
    v_iso.XDirection = FreeCAD.Vector(1.2, -0.8, 0.0)
    v_iso.ScaleType = "Custom"
    v_iso.Scale = 0.055
    page.addView(v_iso)
    v_iso.X = 340.0
    v_iso.Y = 165.0
    grp_drawings.addObject(v_iso)

    doc.recompute()


# =============================================================================
# 9. SAVE .FCStd, .STEP, .DXF, AND 3D RENDERS
# =============================================================================
out_dir = "/home/scott/20p/cad/corner-shelf"
os.makedirs(out_dir, exist_ok=True)

fcstd_path = os.path.join(out_dir, "corner_shelf_unit.FCStd")
doc.saveAs(fcstd_path)
print(f"  [+] Saved FreeCAD document: {fcstd_path}")

try:
    import FreeCADGui
    gdoc = FreeCADGui.getDocument(doc.Name) if hasattr(FreeCADGui, "getDocument") else None
    if gdoc:
        for obj in doc.Objects:
            vobj = gdoc.getObject(obj.Name)
            if vobj and (obj.isDerivedFrom("TechDraw::DrawPage") or obj.isDerivedFrom("TechDraw::DrawView")):
                vobj.Visibility = False
        view = gdoc.ActiveView
        if view:
            view.setCameraType("Perspective")
            cam_rot = FreeCAD.Rotation(FreeCAD.Vector(1, 0, 0), 76)
            yaw_rot = FreeCAD.Rotation(FreeCAD.Vector(0, 0, 1), -15)
            view.setCameraOrientation(yaw_rot.multiply(cam_rot))
            view.fitAll()
            FreeCADGui.updateGui()
            assembled_img = os.path.join(out_dir, "freecad_assembled.png")
            view.saveImage(assembled_img, 1600, 1200, "White")
            print(f"  [+] Saved FreeCAD 3D assembled render: {assembled_img}")

            # Save X-Ray / Cutaway render showing Torsion-Box Tech Deck, E-Cleat & Hidden Cable Raceway!
            room_and_books = [o.Name for o in grp_room.Group] + [o.Name for o in grp_staging.Group]
            hide_for_cutaway = [
                "CabTop_Top_Walnut_Skin",
                "MidShelf_Top_Walnut_Skin",
                "Spine_Cab_Birch_Backer",
                "Spine_Cab_Walnut_Slats_9x",
                "Spine_Cab_Strike_Washers_4x",
            ] + room_and_books
            for hname in hide_for_cutaway:
                vo = gdoc.getObject(hname)
                if vo:
                    vo.Visibility = False
            cam_cut = FreeCAD.Rotation(FreeCAD.Vector(1, 0, 0), 68)
            yaw_cut = FreeCAD.Rotation(FreeCAD.Vector(0, 0, 1), 22)
            view.setCameraOrientation(yaw_cut.multiply(cam_cut))
            view.fitAll()
            FreeCADGui.updateGui()
            cutaway_img = os.path.join(out_dir, "freecad_cutaway.png")
            view.saveImage(cutaway_img, 1600, 1200, "White")
            print(f"  [+] Saved FreeCAD 3D cutaway render: {cutaway_img}")

            # Restore full assembled visibility
            for hname in hide_for_cutaway:
                vo = gdoc.getObject(hname)
                if vo:
                    vo.Visibility = True
            view.setCameraOrientation(yaw_rot.multiply(cam_rot))
            view.fitAll()
            FreeCADGui.updateGui()
        doc.save()
        print("  [+] Configured FreeCAD GUI view & colors.")
except Exception as e:
    print(f"  [!] GUI view note: {e}")

step_path = os.path.join(out_dir, "corner_shelf_unit.step")
export_parts = [
    obj for obj in doc.Objects
    if obj.isDerivedFrom("Part::Feature") and hasattr(obj, "Shape") and obj.Shape and obj.Shape.isValid()
]
Part.export(export_parts, step_path)
print(f"  [+] Exported STEP solid assembly: {step_path} ({len(export_parts)} parts)")

if page:
    dxf_path = os.path.join(out_dir, "shop_sheet_corner_unit.dxf")
    try:
        TechDraw.writeDXFPage(page, dxf_path)
        print(f"  [+] Exported DXF blueprint: {dxf_path}")
    except Exception as e:
        print(f"  [!] DXF export note: {e}")

print("=" * 78)
print("  HYBRID CORNER UNIT FREECAD GENERATION COMPLETE!")
print("=" * 78)
os._exit(0)
