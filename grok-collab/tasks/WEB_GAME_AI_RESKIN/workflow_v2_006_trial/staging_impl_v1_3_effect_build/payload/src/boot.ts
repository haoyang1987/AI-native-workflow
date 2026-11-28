import { bounds } from "./data/solids.ts";

const rawSHA = "90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e";
const runtimeSHA = "6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096";
const snapshotPath = "/inputs/CONFIG_APPROVED_SNAPSHOT.json";

export function expect(path, condition, expected, actual) {
  if (!condition) {
    throw new Error(path + "，期望 " + JSON.stringify(expected) + "，实得 " + JSON.stringify(actual));
  }
}

export function readExport(module, path, name) {
  const keys = Object.keys(module);
  expect(path, keys.length === 1 && keys[0] === name, [name], keys);
  return module[name];
}

export function canonical(value) {
  if (Array.isArray(value)) return "[" + value.map(canonical).join(",") + "]";
  if (value !== null && typeof value === "object") {
    return "{" + Object.keys(value).sort().map(key => JSON.stringify(key) + ":" + canonical(value[key])).join(",") + "}";
  }
  return JSON.stringify(value);
}

export async function sha256(bytes) {
  const source = typeof bytes === "string" ? new TextEncoder().encode(bytes) : bytes;
  const digest = await crypto.subtle.digest("SHA-256", source);
  return Array.from(new Uint8Array(digest), n => n.toString(16).padStart(2, "0")).join("");
}

function validateTree(data, path) {
  if (typeof data === "number") expect(path, Number.isFinite(data), "finite number", data);
  if (typeof data === "object" && data !== null) {
    for (const [key, value] of Object.entries(data)) validateTree(value, path + "." + key);
    Object.freeze(data);
    return;
  }
  expect(path, ["number", "string", "boolean"].includes(typeof data), "data scalar", data);
}

function equal(path, actual, expected) {
  expect(path, canonical(actual) === canonical(expected), expected, actual);
}

function near(path, actual, expected) {
  expect(path, Math.abs(actual - expected) < 1e-8, expected, actual);
}

function uniqueIds(path, items) {
  const ids = items.map(item => item.id);
  expect(path, ids.every(id => typeof id === "string" && id.length > 0)
    && new Set(ids).size === ids.length, "unique non-empty IDs", ids);
}

function validateShapeSet(layout, obj) {
  expect(obj.id + ".shapes", obj.shapes.length > 0, "non-empty", obj.shapes.length);
  uniqueIds(obj.id + ".shapeIDs", obj.shapes);
  for (const shape of obj.shapes) {
    if (shape.kind === "box") {
      expect(shape.id + ".size", shape.size.length === 3 && shape.size.every(n => n > 0), "positive vec3", shape.size);
    } else {
      expect(shape.id + ".kind", shape.kind === "hull", "hull", shape.kind);
      expect(shape.id + ".faces", shape.vertices.length >= 4 && shape.faces.length >= 4
        && shape.vertices.every(point => point.length === 3)
        && shape.faces.every(face => face.length >= 3 && face.every(index =>
          Number.isInteger(index) && index >= 0 && index < shape.vertices.length)),
        "closed polyhedron", [shape.vertices, shape.faces]);
    }
    const { min, max } = bounds([shape]);
    expect(shape.id + ".bounds", min[0] >= layout.world.x[0] - 1e-8
      && max[0] <= layout.world.x[1] + 1e-8
      && min[2] >= layout.world.z[0] - 1e-8 && max[2] <= layout.world.z[1] + 1e-8
      && min[1] >= -1e-8 && max[1] > min[1], "inside level boundary and above floor", { min, max });
  }
}

function validateLayout(layout, scale, config, physics) {
  const { rooms, static: entities, npcs, pads, warehouse, aperture } = layout;
  uniqueIds("LEVEL_LAYOUT.ids", [...entities, ...npcs, ...pads, warehouse.tiers[0]]);
  equal("LEVEL_LAYOUT.rooms.length", rooms.length, config.rooms);
  equal("LEVEL_LAYOUT.breakable.length", entities.filter(o => o.role === "break-wall").length, config.unique_wall_units);
  equal("LEVEL_LAYOUT.warehouse.tiers.length", warehouse.tiers.length, scale.warehouse.roofHeights.length);
  for (const room of rooms) {
    for (const side of ["front", "back", "left", "right"]) {
      const id = room.id + "-" + side;
      const segment = entities.find(o => o.id === id);
      expect(id, segment?.role === "break-wall", "break-wall", segment?.role);
      near(id + ".height", bounds(segment.shapes).max[1], scale.wall.height);
      equal(id + ".courses", segment.courses, config.visible_brick_layers_max);
    }
    equal(room.id + ".skeletons", npcs.filter(n => n.room === room.id && n.role === "skeleton").length,
      config.skeletons_per_room);
    equal(room.id + ".refugees", npcs.filter(n => n.room === room.id && n.role === "refugee").length,
      config.refugees_per_room);
    for (const role of ["table", "pillar"]) {
      const instance = entities.find(o => o.id === room.id + "-" + role);
      expect(room.id + "-" + role, instance?.role === role, role, instance?.role);
    }
  }
  for (const obj of [...entities, ...warehouse.tiers]) validateShapeSet(layout, obj);
  const gate = entities.find(o => o.role === "gate");
  expect("LEVEL_LAYOUT.gate", !!gate, "gate entity", gate?.id);
  const gateBounds = bounds(gate.shapes);
  near("gate.top", gateBounds.max[1], scale.gate.beamTop);
  expect("gate.northernEdge", gateBounds.min[2] > aperture.south, "Z > " + aperture.south, gateBounds.min[2]);
  const beam = gate.shapes.find(s => s.id === "gate/beam");
  near("gate.beam.clearHeight", bounds([beam]).min[1], scale.gate.clearHeight);
  const west = gate.shapes.find(s => s.id === "gate/west/column");
  const east = gate.shapes.find(s => s.id === "gate/east/column");
  near("gate.columns.clearWidth", bounds([east]).min[0] - bounds([west]).max[0], scale.gate.clearWidth);
  const upgrades = pads.filter(p => p.kind !== "unload");
  const warehousePad = upgrades.find(p => p.kind === "warehouse");
  expect("LEVEL_LAYOUT.pads", pads.length === 3 && upgrades.length === 2 && !!warehousePad
    && upgrades.some(p => p.kind === "ball"), ["unload", "warehouse", "ball"], pads);
  const lowParts = gate.shapes.map(part => ({ part: part.id, ...bounds([part]) }))
    .filter(part => part.min[1] < scale.gate.clearHeight
      && part.min[0] < warehousePad.center[0] + warehousePad.radius
      && part.max[0] > warehousePad.center[0] - warehousePad.radius);
  for (const part of lowParts) {
    expect(part.part + ".padClearance", part.max[2] <= 0.55, "Z ≤ 0.55", part.max[2]);
  }
  for (const [tier, building] of warehouse.tiers.entries()) {
    equal(building.id + ".tier" + tier + ".capacity", building.slots.length, config.brick_capacities[tier]);
    uniqueIds(building.id + ".tier" + tier + ".slots", building.slots);
    const limits = bounds(building.shapes);
    near("warehouse.tier" + tier + ".height", limits.max[1], scale.warehouse.roofHeights[tier]);
    near("warehouse.tier" + tier + ".north", limits.min[2] - (warehousePad.center[2] + warehousePad.radius), 0.10);
    near("warehouse.tier" + tier + ".east", warehousePad.center[0] - warehousePad.radius - limits.max[0], 0.05);
    near("warehouse.tier" + tier + ".south", limits.max[2], warehouse.bounds.south);
    near("warehouse.tier" + tier + ".west", limits.min[0], warehouse.bounds.west);
  }
  for (const [i, a] of pads.entries()) {
    for (const b of pads.slice(i + 1)) {
      expect(a.id + "/" + b.id, Math.hypot(a.center[0] - b.center[0], a.center[2] - b.center[2]) > a.radius + b.radius,
        "non-overlapping sensors", [a, b]);
    }
  }
  for (const id of ["A-skeleton-1", "A-refugee"]) {
    const npc = npcs.find(n => n.id === id);
    const south = npc.origin[2] + physics.npc[npc.role].radius;
    expect(id + ".bodySouth", south < aperture.north, "Z < " + aperture.north, south);
  }
  near("PHYSICS_SPEC.chain.totalLength", physics.chain.linkCount * physics.chain.linkLength, config.effective_chain_length_m);
  near("PHYSICS_SPEC.chain.endpointLimit", physics.chain.endpointLimit, config.effective_chain_length_m);
  near("LEVEL_LAYOUT.camera.width", layout.camera.width, scale.camera_width);
  near("LEVEL_LAYOUT.camera.aspect", layout.camera.width / layout.camera.height, 9 / 16);
}

async function fetchRequired(url) {
  const response = await fetch(url, { cache: "no-store" });
  expect(url, response.ok, "HTTP 200", response.status);
  return response;
}

async function importRequired(path, name, load) {
  let module;
  try {
    module = await load();
  } catch (error) {
    throw new Error(path + "，期望具名导出 " + name + "，模块装载失败 " + error.message, { cause: error });
  }
  return readExport(module, path, name);
}

export async function loadBasis(loadSkin) {
  const raw = await (await fetchRequired(snapshotPath)).arrayBuffer();
  equal(snapshotPath + " raw SHA256", await sha256(raw), rawSHA);
  const [runtime, scale, layout, physics] = await Promise.all([
    importRequired("src/data/config.ts", "RUNTIME_CONFIG", () => import("./data/config.ts")),
    importRequired("src/data/scale.ts", "SCALE_SPEC", () => import("./data/scale.ts")),
    importRequired("src/data/level.ts", "LEVEL_LAYOUT", () => import("./data/level.ts")),
    importRequired("src/data/physics.ts", "PHYSICS_SPEC", () => import("./data/physics.ts"))
  ]);
  const { limits, not_runtime_config, technical_values_to_determine_inside_approved_bounds, ...approved } =
    JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(raw));
  const projection = canonical(approved);
  equal(snapshotPath + " projected SHA256", await sha256(projection), runtimeSHA);
  equal("RUNTIME_CONFIG projection", runtime, approved);
  equal("RUNTIME_CONFIG.keyCount", Object.keys(runtime).length, 37);
  equal("RUNTIME_CONFIG.task", runtime.task, "T-3");
  equal("RUNTIME_CONFIG.version", runtime.version, "006-v0.3");
  equal("RUNTIME_CONFIG.fixed_dt_seconds", runtime.fixed_dt_seconds, 1 / 60);
  for (const [name, data] of Object.entries({ runtime, scale, layout, physics })) validateTree(data, name);
  validateLayout(layout, scale, runtime, physics);
  const skin = await loadSkin(layout);
  validateTree(skin, "SKIN");
  const build = await (await fetchRequired("/audit/build")).json();
  for (const key of ["build_sha", "rapier_wasm_sha", "rapier_module_sha"]) {
    expect("audit/build." + key, /^[0-9a-f]{64}$/.test(build[key]), "sha256", build[key]);
  }
  return { runtime, scale, layout, physics, skin, build, rawSHA, runtimeSHA };
}
