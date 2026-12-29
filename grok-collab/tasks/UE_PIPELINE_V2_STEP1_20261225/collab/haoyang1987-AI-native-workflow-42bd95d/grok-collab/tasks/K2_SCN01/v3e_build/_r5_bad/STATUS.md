# K2_SCN01 v3e — r5

## Changes vs r4
- `_r4/` backup kept
- Outside SITE_PERIMETER_WALL: PERIMETER_CLIP + STRICT_PAD_GROUND_KILL (site-wide)
- WH south spur: pad hugged to WH south; bisect SITE_SIDEWALK/PERIMETER on WH-south plane; delete any ground face with a vertex south of WH south wall; remove props south of that line
- Close-ups: target from interior WALL AABB → wall-top NDC refine → wall-only hide_render pixel feedback; ortho=25.5; 55°/−20° unchanged

## Close-up targets (world)
| building  | target (x,y,z)        | wall-only NDC (cx,cy) |
|-----------|-----------------------|------------------------|
| police    | 9.199, 23.393, 0.6    | 0.498, 0.486           |
| warehouse | 30.438, 12.204, 0.6   | 0.499, 0.494           |
| clinic    | 4.806, 7.071, 0.6     | 0.499, 0.494           |

## Self-check
- PASS: no non-wall mesh verts south of WH exterior south wall (x∈[24,38]) in assembled .blend
- PASS: wall-only probe renders place each building’s walls at image center (±2% NDC)
- NOTE: warehouse CU lower third is black void — site ends at WH south after spur removal (walls still centered)
- Blender: PC background 5.2 factory-startup
