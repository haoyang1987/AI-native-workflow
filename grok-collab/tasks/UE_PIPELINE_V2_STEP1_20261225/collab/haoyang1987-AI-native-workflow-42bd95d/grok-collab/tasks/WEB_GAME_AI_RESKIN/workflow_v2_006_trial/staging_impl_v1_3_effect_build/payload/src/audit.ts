import { canonical, expect, sha256 } from "./boot.ts";
import { counters } from "./sim/rules.ts";
import { validateInput } from "./sim/controls.ts";

const lineJSON = rows => rows.map(row => JSON.stringify(row)).join("\n") + "\n";
const floatBytes = new DataView(new ArrayBuffer(8));

function float64Bits(number) {
  floatBytes.setFloat64(0, number, true);
  return floatBytes.getUint32(0, true).toString(16).padStart(8, "0")
    + floatBytes.getUint32(4, true).toString(16).padStart(8, "0");
}

function stateBits(value) {
  return JSON.stringify(value, (_key, object) => {
    if (typeof object === "number") return float64Bits(object);
    if (!Array.isArray(object) && object && typeof object === "object") {
      return Object.fromEntries(Object.keys(object).sort().map(key => [key, object[key]]));
    }
    return object;
  });
}

function snapshotBody(record) {
  const identity = { id: record.id, role: record.role, active: record.active, mode: record.mode,
    hits: record.hits, heading: record.heading, speed: record.speed };
  if (!record.active) return identity;
  const body = record.body;
  return {
    ...identity, position: body.translation(), rotation: body.rotation(), velocity: body.linvel(),
    angularVelocity: body.angvel(), mass: body.mass(), sleeping: body.isSleeping()
  };
}

function stateBytes(sim) {
  return stateBits({
    tick: sim.tick, random: sim.random, swing_drive: sim.swingDrive,
    bodies: [...sim.registry.values()].sort((a, b) => a.id.localeCompare(b.id, "en")).map(snapshotBody),
    balances: counters(sim),
    contacts: [...sim.activeContacts.entries()].sort(([a], [b]) => a.localeCompare(b, "en")),
    hero_sensors: sim.heroSensorIds,
    bricks: [...sim.bricks.values()].sort((a, b) => a.id.localeCompare(b.id, "en")),
    coins: [...sim.coins.values()].sort((a, b) => a.id.localeCompare(b.id, "en")),
    pads: [...sim.padState.entries()].sort(([a], [b]) => a.localeCompare(b, "en")),
    warehouseRevision: sim.warehouseRevision, pathRevision: sim.pathRevision
  });
}

export async function identity(basis, sim) {
  const { runtime, scale, layout, physics, build, rawSHA, runtimeSHA } = basis;
  const gameplay = canonical({
    schema: "006-gameplay-1",
    frozen_technical_version: "1.3",
    config_raw_sha: rawSHA,
    config_subset_sha: runtimeSHA,
    build_sha: build.build_sha,
    rapier_wasm_sha: build.rapier_wasm_sha,
    config: runtime,
    scale,
    layout,
    physics,
    order: ["drive", "rapier", "hero-sensors", "impacts", "pickup", "unload", "trade", "rescue"],
    rule_source: ["src/sim/update.ts", "src/sim/rules.ts", "src/sim/movement.ts", "src/sim/createWorld.ts"]
  }) + "\n";
  const inputHeader = Object.freeze({
    schema: "006-input-1", build_sha: build.build_sha, rapier_wasm_sha: build.rapier_wasm_sha,
    gameplay_sha: await sha256(gameplay), seed: physics.seed, initial_state_sha: await sha256(stateBytes(sim))
  });
  return { gameplay, inputHeader };
}

export function parseInputs(text, expected) {
  const lines = text.trimEnd().split("\n");
  const head = JSON.parse(lines.shift());
  expect("input.header", canonical(head) === canonical(expected), expected, head);
  return lines.map((line, i) => {
    const row = JSON.parse(line);
    validateInput(row, true);
    expect("input.tick[" + i + "]", row.tick === i + 1, i + 1, row.tick);
    return { x: row.x, z: row.z, swing: row.swing };
  });
}

export function recorder(sim, basis, runIdentity, skin, skinSha) {
  const applied = [], digests = [], events = [];
  return {
    applied,
    append(input, emitted, control) {
      applied.push({ tick: sim.tick, x: input.x, z: input.z, swing: input.swing });
      if (control) events.push({ tick: sim.tick, kind: "control-source", subject_id: "hero",
        target_id: control, detail: {} });
      for (const event of emitted) events.push(event);
      const tick = sim.tick;
      digests.push(sha256(stateBytes(sim)).then(state_sha => ({ tick, state_sha })));
    },
    async output(view, clockInfo, inputShaOverride = null) {
      expect("audit.applied", applied.length === sim.tick, sim.tick, applied.length);
      const input = lineJSON([runIdentity.inputHeader, ...applied]);
      const inputSha = inputShaOverride ?? await sha256(input);
      const sample = view.sample();
      expect("audit.activeView.draws", sample.draws > 0, "at least one submitted frame", sample.draws);
      const poseList = [...sim.registry.values()].sort((a, b) => a.id.localeCompare(b.id, "en")).map(record => ({
        id: record.id,
        type: record.role === "sensor" ? "sensor" : record.role === "grip" ? "driver" : "entity",
        role: record.role,
        pose: sim.current.poses[record.id] ?? null,
        visual_ref: view.objects.get(record.id)?.ref ?? null,
        shape_refs: record.colliders.map(c => c.shapeRef),
        status: record.active ? "active" : "removed"
      }));
      const runtime = {
        build_sha: basis.build.build_sha,
        rapier_wasm_sha: basis.build.rapier_wasm_sha,
        rapier_module_sha: basis.build.rapier_module_sha,
        gameplay_sha: runIdentity.inputHeader.gameplay_sha,
        skin_sha: skinSha, skin, dt: sim.config.fixed_dt_seconds, rapier_dt: sim.world.timestep,
        rapier_solver_iterations: sim.world.numSolverIterations, rapier_max_ccd_substeps: sim.world.maxCcdSubsteps,
        update_entry: "src/sim/update.ts:update(sim,tickInput)", update_calls: sim.updateCalls,
        ...sample,
        entities: poseList,
        systems: [
          { id: "clock", entry: "src/main.ts:frame", status: clockInfo.frames ? "active" : "unused" },
          { id: "rapier", entry: "src/sim/update.ts:update", status: sim.updateCalls ? "active" : "unused" },
          { id: "hero-sensors", entry: "src/sim/update.ts:intersectionPairsWith", status: sim.updateCalls ? "active" : "unused" },
          { id: "input", entry: "src/sim/controls.ts:bindControls", status: "active" },
          { id: "renderer", entry: "src/view/createView.ts:renderer.render(scene, camera)", status: "active" },
          { id: "skin/" + (skin === "primary" ? "alternate" : "primary"), entry: "src/view/skin.ts:SKIN", status: "unused" }
        ],
        build_files: basis.build.build_files,
        clock: clockInfo
      };
      const settlement = {
        tick: sim.tick, input_sha: inputSha, gameplay_sha: runIdentity.inputHeader.gameplay_sha,
        ...counters(sim)
      };
      return {
        input, gameplay: runIdentity.gameplay, runtime, settlement,
        ticks: lineJSON(await Promise.all(digests)), events: lineJSON(events)
      };
    }
  };
}
