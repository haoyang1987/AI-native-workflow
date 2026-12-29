import { RUNTIME_CONFIG } from "./config.ts";
import { SCALE_SPEC } from "./scale.ts";
import { PHYSICS_SPEC } from "./physics.ts";
import { apertureRegions, box, cutBox, prism, type Point } from "./solids.ts";

const wall = SCALE_SPEC.wall;
const wallTop = wall.height;
const wallThickness = wall.brick[2];
const heroStart: Point = [0, 0, 4.40];
const pitch = 43;
const pitchRise = Math.tan(pitch * Math.PI / 180);
const aperture: [number, number][] = [
  [-1.28, 1.08], [-0.82, 1.18], [-0.20, 1.03], [0.38, 1.18], [1.20, 1.08],
  [1.16, 1.49], [1.30, 1.77], [1.19, 2.063], [-1.19, 2.063], [-1.32, 1.69],
  [-1.16, 1.43]
];
const padRadius = 0.65;
const pads = [
  { id: "warehouse-unload", kind: "unload", center: [-1.40, 0, 3.60], radius: padRadius },
  { id: "warehouse-pad", kind: "warehouse", center: [-1.15, 0, 1.25], radius: padRadius },
  { id: "ball-pad", kind: "ball", center: [3.10, 0, 4.00], radius: padRadius }
];
const rooms = [
  { id: "A", front: -0.48, back: -6.88, sideStart: -2.00 },
  { id: "B", front: -9.00, back: -13.88, sideStart: -9.00 },
  { id: "C", front: -16.00, back: -20.88, sideStart: -16.00 }
];
const roomHalfWidth = 3.31;
const outerHalfWidth = 4.90;
const warehouseBounds = { west: -4.65, east: -1.85, north: 2.00, south: 5.20 };
const gateWidth = SCALE_SPEC.gate.clearWidth;
const gateHeight = SCALE_SPEC.gate.clearHeight;

function alongWall(id, axis, start, end, fixed, count, breakable = false, cracked = false) {
  const span = end - start;
  const origin = axis === "x" ? [(start + end) / 2, 0, fixed] : [fixed, 0, (start + end) / 2];
  const solid = (label, a, b, bottom, top, depth, surface) => {
    const center = (a + b) / 2, y = (bottom + top) / 2, length = b - a;
    return axis === "x"
      ? box(id + "/" + label, [center, y, fixed], [length, top - bottom, depth], surface)
      : box(id + "/" + label, [fixed, y, center], [depth, top - bottom, length], surface);
  };
  const parts = [];
  const [brickLength, brickHeight] = wall.brick;
  const seam = Math.min(wall.headJoint, span / count * 0.037);
  const interior = Math.min(brickLength, (span - seam * (count - 1)) / (count - 1.08));
  const ends = span - (count - 2) * interior - (count - 1) * seam;
  for (let row = 0; row < wall.courses; row++) {
    const y = row * wall.pitch;
    let pos = start;
    for (let column = 0; column < count; column++) {
      const leading = ends * (row % 2 ? 0.67 : 0.33);
      const length = column === 0 ? leading : column === count - 1 ? ends - leading : interior;
      const brim = pos + length;
      const tone = ((row * 13 + column * 7) ^ id.charCodeAt(0)) % 7;
      const tag = (breakable ? "break-stone-" : "boundary-stone-") + tone;
      parts.push(solid("course-" + row + "-" + column, pos, brim, y, y + brickHeight, wallThickness, tag));
      if (column < count - 1) {
        parts.push(solid("joint-" + row + "-" + column, brim, brim + seam, y, y + brickHeight,
          wallThickness - 0.027, "mortar"));
      }
      pos = brim + seam;
    }
    const mortarTop = row === wall.courses - 1 ? wallTop - wall.capHeight : (row + 1) * wall.pitch;
    parts.push(solid("bed-" + row, start, end, y + brickHeight, mortarTop,
      wallThickness - 0.028, "mortar"));
  }
  for (let col = 0; col < wall.capBricks; col++) {
    const a = start + span * col / wall.capBricks;
    const b = start + span * (col + 1) / wall.capBricks;
    parts.push(solid("cap-" + col, a, b, wallTop - wall.capHeight, wallTop, wallThickness,
      (breakable ? "break-cap-" : "boundary-cap-") + (col % 2)));
  }

  const role = breakable ? "break-wall" : "boundary";
  const base = { id, role, origin, axis, start, end, fixed, courses: wall.courses, stonesPerCourse: count, span };
  if (!cracked) return { ...base, shapes: parts };

  const apertureMin = Math.min(...aperture.map(([x]) => x));
  const apertureMax = Math.max(...aperture.map(([x]) => x));
  const qMin = Math.min(...aperture.map(([, q]) => q));
  const qMax = Math.max(...aperture.map(([, q]) => q));
  const solids = parts.flatMap(part => {
    const [cx, cy, cz] = part.center, [w, h, d] = part.size;
    const left = cx - w / 2, right = cx + w / 2;
    const lowest = cy - h / 2 - (cz + d / 2) * pitchRise;
    const highest = cy + h / 2 - (cz - d / 2) * pitchRise;
    if (right <= apertureMin || left >= apertureMax || highest <= qMin || lowest >= qMax) return [part];
    return cutBox(part, apertureRegions(aperture, left, right, pitchRise, false));
  });
  const passThickness = 2 * Math.min(PHYSICS_SPEC.chain.radius, PHYSICS_SPEC.player.radius,
    PHYSICS_SPEC.npc.skeleton.radius, PHYSICS_SPEC.npc.refugee.radius, ...RUNTIME_CONFIG.ball_radii_m);
  const gap = Math.min(0.050, 0.75 * passThickness);
  const width = gap / 6;
  const period = gap + width;
  const ties = [];
  for (let k = Math.floor(apertureMin / period); k <= Math.ceil(apertureMax / period); k++) {
    const x = k * period;
    const bar = solid("tie-" + k, x - width / 2, x + width / 2, 0, wallTop, wallThickness, "iron-tie");
    const regions = apertureRegions(aperture, x - width / 2, x + width / 2, pitchRise, true);
    ties.push(...cutBox(bar, regions));
  }
  return { ...base, shapes: [...solids, ...ties], ties: { gap, width, period, passThickness, count: ties.length } };
}

const staticParts = [];
const wallAt = (id, axis, lo, hi, at, count, breakable = false, cracked = false) =>
  staticParts.push(alongWall(id, axis, lo, hi, at, count, breakable, cracked));

for (const sign of [-1, 1]) {
  const side = sign < 0 ? "west" : "east";
  for (const [i, ends] of [[-22.50, -16.40], [-16.40, -10.30], [-10.30, -4.20], [-4.20, 1.90], [1.90, 8.00]].entries()) {
    wallAt("outer-" + side + "-" + i, "z", ends[0], ends[1], sign * outerHalfWidth, 11);
  }
}
wallAt("outer-south", "x", -5.11, 5.11, 8.00, 19);
wallAt("outer-north", "x", -5.11, 5.11, -22.50, 19);
wallAt("gate-west-wall", "x", -outerHalfWidth, -1.73, 0, 6);
wallAt("gate-east-wall", "x", 1.73, outerHalfWidth, 0, 6);

for (const room of rooms) {
  wallAt(room.id + "-front", "x", -roomHalfWidth, roomHalfWidth, room.front, wall.frontBricks, true, room.id === "A");
  wallAt(room.id + "-back", "x", -roomHalfWidth, roomHalfWidth, room.back, wall.frontBricks, true);
  wallAt(room.id + "-left", "z", room.back, room.sideStart, -roomHalfWidth, wall.sideBricks, true);
  wallAt(room.id + "-right", "z", room.back, room.sideStart, roomHalfWidth, wall.sideBricks, true);
  wallAt(room.id + "-seal-west", "x", -outerHalfWidth, -roomHalfWidth, room.front, 3);
  wallAt(room.id + "-seal-east", "x", roomHalfWidth, outerHalfWidth, room.front, 3);
}
wallAt("A-seal-west-return", "z", rooms[0].sideStart, rooms[0].front, -roomHalfWidth, 3);
wallAt("A-seal-east-return", "z", rooms[0].sideStart, rooms[0].front, roomHalfWidth, 3);

const gate = { id: "gate", role: "gate", origin: [0, 0, 0], shapes: [] };
for (const sign of [-1, 1]) {
  const side = sign < 0 ? "west" : "east";
  const opening = gateWidth / 2;
  gate.shapes.push(
    box("gate/" + side + "/plinth-step", [sign * (opening + 0.172), 0.07, 0.045], [0.344, 0.14, 0.57], "plinth"),
    box("gate/" + side + "/stone-foot", [sign * (opening + 0.156), 0.233, 0.015], [0.312, 0.186, 0.46], "plinth-light"),
    box("gate/" + side + "/column", [sign * (opening + 0.131), 1.33, 0], [0.262, 2.008, 0.36], "gate-red"),
    box("gate/" + side + "/foot-ring", [sign * (opening + 0.146), 0.365, 0], [0.292, 0.08, 0.409], "black-wood"),
    box("gate/" + side + "/capital", [sign * (opening + 0.15), 2.205, 0], [0.30, 0.14, 0.435], "gate-gold")
  );
}
gate.shapes.push(
  box("gate/beam", [0, (gateHeight + 2.64) / 2, 0], [3.65, 2.64 - gateHeight, 0.50], "gate-red"),
  box("gate/beam-band", [0, 2.377, 0.255], [3.35, 0.048, 0.025], "gate-gold"),
  box("gate/plaque", [0, 2.666, 0.454], [1.32, 0.222, 0.060], "black-wood"),
  prism("gate/roof", "x", -2.12, 2.12,
    [[-0.247, 2.697], [0.442, 2.593], [0.357, 2.725], [0.042, SCALE_SPEC.gate.beamTop], [-0.079, 2.90]], "hero-roof")
);
for (const sign of [-1, 1]) {
  const lo = sign < 0 ? -2.22 : 2.07, hi = sign < 0 ? -2.07 : 2.22;
  gate.shapes.push(prism("gate/roof-end/" + sign, "x", lo, hi,
    [[-0.230, 2.737], [0.46, 2.683], [0.361, 2.788], [0.065, SCALE_SPEC.gate.beamTop], [-0.065, 2.916]], "roof-rim"));
}
staticParts.push(gate);

function warehouseAt(tier) {
  const { west, east, north, south } = warehouseBounds;
  const top = SCALE_SPEC.warehouse.roofHeights[tier];
  const middle = (west + east) / 2;
  const trim = 0.087 + tier * 0.014;
  const eave = 2.27 + tier * 0.19;
  const parts = [];
  for (const x of [west + 0.182, east - 0.162]) {
    for (const z of [north + 0.15, south - 0.15]) {
      const id = "warehouse/post/" + x + "/" + z;
      const postWidth = 0.17 + tier * 0.025;
      parts.push(box(id, [x, eave / 2, z], [postWidth, eave, postWidth], "timber"));
      parts.push(box(id + "/foot", [x, 0.07, z], [0.264, 0.14, 0.30], "plinth"));
    }
  }
  for (const z of [north + 0.15, south - 0.15]) {
    parts.push(box("warehouse/crossbeam/" + z, [middle, eave - 0.072, z],
      [2.63, 0.144, 0.18], "timber-edge"));
    if (tier > 0) {
      parts.push(prism("warehouse/rafter/" + z, "z", z - 0.076, z + 0.076,
        [[west + 0.14, eave], [east - 0.14, eave], [middle, top - 0.14]], "timber"));
    }
  }
  parts.push(box("warehouse/west-fence", [west + 0.16, 0.48, (north + south) / 2],
    [0.14, 0.158, 2.98], "timber-edge"));
  parts.push(box("warehouse/north-rail", [middle, 0.57, north + 0.15], [2.61, 0.155, 0.14], "timber"));
  const roof = tier ? "tile-roof" : "wood-roof";
  parts.push(
    prism("warehouse/roof-west", "z", north, south,
      [[west, eave], [middle, top - trim], [middle, top], [west, eave + trim]], roof),
    prism("warehouse/roof-east", "z", north, south,
      [[middle, top - trim], [east, eave], [east, eave + trim], [middle, top]], roof)
  );

  const slots = [];
  for (let n = 0; n < RUNTIME_CONFIG.brick_capacities[tier]; n++) {
    const column = n % 4, row = Math.floor(n / 4);
    const center = [-4.265 + 0.645 * column, 0.179 + wall.brick[1] / 2, 4.70 - row * 0.55];
    slots.push({ id: "warehouse/slot/" + (n + 1), center });
    parts.push(box("warehouse/tray/" + n, [center[0], 0.129, center[2]], [0.612, 0.10, 0.51], "rack"));
    parts.push(box("warehouse/tray/" + n + "/lip", [center[0], 0.157, center[2] + 0.237],
      [0.609, 0.097, 0.033], "timber-edge"));
  }
  return { id: "warehouse", role: "warehouse", origin: [middle, 0, (north + south) / 2], tier, shapes: parts, slots };
}

function roomObjects(room, index) {
  const z = room.front;
  const table = [-2.10, 0, index === 0 ? -5.30 : z - 3.30];
  const post = [2.30, 0, index === 0 ? -3.10 : z - 1.10];
  const [x, , tz] = table;
  const id = room.id + "-table";
  const tableTop = SCALE_SPEC.table.top;
  const parts = [box(id + "/slab", [x, tableTop - SCALE_SPEC.table.slab[1] / 2, tz],
    SCALE_SPEC.table.slab as Point, "table-top")];
  for (const dx of [-0.49, 0.49]) {
    for (const dz of [-0.263, 0.263]) {
      parts.push(box(id + "/leg/" + dx + "/" + dz, [x + dx, 0.375, tz + dz], [0.14, 0.75, 0.14], "timber"));
    }
  }
  const pillarId = room.id + "-pillar";
  const section = SCALE_SPEC.pillar.section;
  staticParts.push({ id, role: "table", origin: table, shapes: parts }, {
    id: pillarId, role: "pillar", origin: post,
    shapes: [box(pillarId + "/column", [post[0], wallTop / 2, post[2]], [section, wallTop, section], "timber")]
  });
  return [
    { id: room.id + "-skeleton-1", room: room.id, role: "skeleton",
      origin: index === 0 ? [-0.74, 0, -1.04] : [-1.20, 0, z - 2.00] },
    { id: room.id + "-skeleton-2", room: room.id, role: "skeleton",
      origin: [1.40, 0, index === 0 ? -4.80 : z - 2.80] },
    { id: room.id + "-refugee", room: room.id, role: "refugee",
      origin: index === 0 ? [0.66, 0, -1.04] : [0.60, 0, z - 3.90] }
  ];
}

const npcs = rooms.flatMap(roomObjects);
const warehouse = { bounds: warehouseBounds, tiers: [0, 1, 2].map(warehouseAt) };
const camera = {
  type: "OrthographicCamera", pitch,
  targetOffset: 2, followDivisor: 12,
  offset: [0, 16 * pitchRise, 16],
  width: SCALE_SPEC.camera_width, height: SCALE_SPEC.camera_width * 16 / 9
};

export const LEVEL_LAYOUT = {
  id: "006-v1.2",
  orientation: { north: "-Z", right: "+X", vertical: "+Y" },
  world: { x: [-5.11, 5.11], z: [-22.71, 8.21], floorY: 0 },
  base: { z: [0, 8], returnX: [-1.40, 1.40], returnZ: [2, 6], lane: [-0.45, 1.40],
    rally: [[1.80, 0, 5.21], [2.38, 0, 5.53], [1.78, 0, 5.91]] },
  heroStart, rooms, npcs, pads, warehouse, camera,
  static: staticParts.sort((a, b) => a.id.localeCompare(b.id, "en")),
  aperture: { north: -0.69, south: -0.27, outline: aperture, rise: pitchRise }
};
