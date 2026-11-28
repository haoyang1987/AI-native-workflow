import assert from "node:assert/strict";
import { readFile, writeFile, mkdir } from "node:fs/promises";
import { registerHooks } from "node:module";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { setImmediate } from "node:timers/promises";
import { createHash } from "node:crypto";

const [unpacked, origin, evidence] = process.argv.slice(2);
const appRoot = pathToFileURL(unpacked + "/").href;
const adapter = new URL("./render-fixture.mjs", import.meta.url).href;
registerHooks({
  resolve(specifier, context, nextResolve) {
    if (specifier === "three" && context.parentURL?.startsWith(appRoot)) {
      return { url: adapter, shortCircuit: true };
    }
    return nextResolve(specifier, context);
  }
});

const network = globalThis.fetch;
globalThis.fetch = (resource, options) => network(typeof resource === "string" && resource.startsWith("/")
  ? origin + resource : resource, options);
globalThis.self = globalThis;
globalThis.createImageBitmap = async blob => {
  const header = new DataView(await blob.arrayBuffer());
  assert.equal(header.getUint32(0), 0x89504e47);
  return { width: header.getUint32(16), height: header.getUint32(20), close() {} };
};
const context = new Proxy({}, {
  get(target, key) {
    if (key === "createRadialGradient" || key === "createLinearGradient") return () => ({ addColorStop() {} });
    return target[key] ?? (() => {});
  }
});
const canvas = Object.assign(new EventTarget(), {
  getContext: () => context, getBoundingClientRect: () => ({ left: 0, width: 1080 }),
  clientWidth: 1080, setPointerCapture() {}
});
const error = { hidden: true, textContent: "" };
globalThis.location = new URL(origin + "/?audit=1");
globalThis.window = new EventTarget();
globalThis.document = Object.assign(new EventTarget(), {
  querySelector: id => id === "#game" ? canvas : error, createElement: () => ({ getContext: () => context }),
  documentElement: { dataset: {} }, hasFocus: () => true, hidden: false
});
await import(new URL("src/main.ts", appRoot));
for (let i = 0; !document.documentElement.dataset.ready && i < 1000; i++) {
  await new Promise(resolve => setTimeout(resolve, 10));
}
assert.equal(document.documentElement.dataset.ready, "yes", error.textContent);
const app = window.implement;
const { inspectOpening } = await import(new URL("src/view/opening.ts", appRoot));
const { verifyGeometryPhysics } = await import("./physics-checks.mjs");
const primary = app.state.view.objects;
assert.equal(primary.get("hero").ref, "visual/SKL-0052");
for (const id of ["A-refugee", "B-refugee", "C-refugee"]) assert.equal(primary.get(id).ref, "visual/CHR-0074");

function send(type, attributes = {}) {
  const target = type.startsWith("key") ? window : canvas;
  target.dispatchEvent(Object.assign(new Event(type, { cancelable: true }), attributes));
}

function hold(code, ticks) {
  send("keydown", { code });
  app.runTicks(ticks);
  send("keyup", { code });
}

const strJSON = value => JSON.stringify(value, null, 2) + "\n";
const readLines = text => text.trim().split("\n").filter(Boolean).map(line => JSON.parse(line));
const file = (name, data) => writeFile(join(evidence, name), data, "utf8");
const openFrames = [];
for (const at of [0, 18, 36, 72, 180]) {
  app.runTicks(at - app.state.sim.tick);
  openFrames.push(inspectOpening(app.state.view, app.state.sim));
}
const geometry = await verifyGeometryPhysics();
await file("geometry.json", strJSON({ dimensions: geometry.dimensions, opening: openFrames,
  method: "Rapier and Three scene, no WebGL" }));
await file("contacts.jsonl", geometry.reports.map(row => JSON.stringify(row)).join("\n") + "\n");

await app.reset("primary");
hold("ArrowUp", 145);
const pre = app.state.sim.hero.body.translation();
assert(app.state.sim.registry.get("A-front").active);
assert(pre.z > -0.27 && pre.z < 0.12);
const routes = [];
for (const [name, side, walk, rest] of [
  ["center", 0, 90, 0], ["center-rest", 0, 90, 24], ["north-lip", 0, 100, 0],
  ["south-approach", 0, 82, 0], ["left", -9, 90, 0], ["right", 9, 90, 0],
  ["right-recenter", 5, 85, 18], ["against-wall", 0, 126, 0]
]) {
  await app.reset("primary");
  if (side) hold(side > 0 ? "ArrowRight" : "ArrowLeft", Math.abs(side));
  hold("ArrowUp", walk);
  app.runTicks(rest);
  const start = app.state.sim.hero.body.translation();
  const startTick = app.state.sim.tick;
  if (name === "right-recenter") {
    send("pointerdown", { pointerId: 9, button: 2, clientX: 990, clientY: 650 });
  } else send("keydown", { code: "Space" });
  for (let i = 0; i < 240 && app.state.sim.registry.get("A-front").active; i++) app.runTicks(1, false);
  if (name === "right-recenter") send("pointerup", { pointerId: 9 });
  else send("keyup", { code: "Space" });
  app.runTicks(0);
  const turn = app.state.view.heroPose();
  hold("ArrowUp", 85);
  const result = await app.report();
  const relevant = readLines(result.events).filter(row => row.target_id === "A-front");
  const end = app.state.sim.hero.body.translation();
  const broken = relevant.find(row => row.kind === "wall-broken");
  assert(broken, name);
  assert.equal(new Set(broken.detail.brick_ids).size, 3, name);
  assert(end.z + app.state.basis.physics.player.radius < app.state.basis.layout.aperture.north, name);
  assert(app.state.sim.registry.get("gate").active && app.state.sim.registry.get("A-left").active
    && app.state.sim.registry.get("A-right").active, name);
  const usable = relevant.filter(row => row.kind === "weapon-contact" && row.detail.usable);
  assert.equal(usable.length, 2, name);
  assert(usable.every(row => row.detail.relative_speed >= 4 && row.detail.impulse_Ns >= 1.15));
  routes.push({ name, input: { side_ticks: side, forward_ticks: walk, rest_ticks: rest,
    swing_ticks: broken.tick - startTick, entry_ticks: 85, device: name === "right-recenter" ? "pointer" : "keyboard" },
  start, end, events: relevant, turn });
  await file("wall-" + name + ".input.jsonl", result.input);
}
await file("wall-entry.json", strJSON({ method: "packaged device-input path with fixed ticks in Node, no browser",
  no_swing_before_break: pre, wall_north_face: app.state.basis.layout.aperture.north, scenarios: routes }));
const brickBreaks = routes.filter(({ events }) => {
  const broke = events.findLast(event => event.kind === "wall-broken");
  return events.some(event => event.tick === broke.tick && event.kind === "weapon-contact"
    && event.detail.usable && event.detail.shapes.some(shape => shape.includes("/course-")));
});
assert(brickBreaks.length >= 2, "at least two real masonry contacts on the breaking tick");
console.log("Packaged input: A-front broke and capsule crossed in", routes.length, "scenarios; stone on final hit:", brickBreaks.length);

const trajectory = JSON.parse(await readFile(resolve("evidence/v1_3/trajectory.json"), "utf8"));
await app.reset("primary");
const input = [app.inputHeader(), ...trajectory.inputs.map(({ x, z, swing }, i) => ({ tick: i + 1, x, z, swing }))]
  .map(row => JSON.stringify(row)).join("\n") + "\n";
await file("input.jsonl", input);
const results = {};
for (const [name, variant, mode] of [
  ["demo", "primary", "demo"], ["replay", "primary", "replay"], ["reskin", "alternate", "replay"]
]) {
  await app.reset(variant, mode, input);
  for (let i = 0; i < trajectory.inputs.length; i += 200) {
    app.runTicks(Math.min(200, trajectory.inputs.length - i), false);
    await setImmediate();
  }
  app.runTicks(0);
  const report = await app.report();
  const out = join(evidence, name);
  await mkdir(out, { recursive: true });
  const payload = { "runtime.json": strJSON(report.runtime), "settlement.json": strJSON(report.settlement),
    "ticks.jsonl": report.ticks, "events.jsonl": report.events };
  await Promise.all(Object.entries(payload).map(([path, data]) => writeFile(join(out, path), data, "utf8")));
  results[name] = report;
  console.log(name, report.settlement.tick, report.settlement.walls_broken, report.settlement.rescued_at_base);
}
const { demo, replay, reskin } = results;
assert.equal(demo.input, input);
assert.equal(demo.events, replay.events);
assert.equal(demo.events, reskin.events);
assert.equal(demo.ticks, replay.ticks);
assert.equal(demo.ticks, reskin.ticks);
assert.deepEqual(demo.settlement, replay.settlement);
assert.deepEqual(demo.settlement, reskin.settlement);
assert.notEqual(demo.runtime.skin_sha, reskin.runtime.skin_sha);
for (const [key, value] of Object.entries(trajectory.counters)) assert.equal(demo.settlement[key], value, key);
const composed = demo.settlement;
assert.equal(composed.coins_collected, composed.coins_spent + composed.coins_balance);
assert.equal(composed.walls_broken * 3, composed.bricks_ground + composed.bricks_carried
  + composed.bricks_stored + composed.bricks_pledged + composed.bricks_spent);
await file("gameplay.json", demo.gameplay);
const hash = bytes => createHash("sha256").update(bytes).digest("hex");
await file("comparison.json", strJSON({
  method: "packaged main/update and assets on a Node scene submission fixture, no WebGL",
  match: true, runs: ["demo", "replay", "reskin"], ticks_compared: demo.settlement.tick,
  input_sha: hash(input), tick_stream_sha: hash(demo.ticks), event_stream_sha: hash(demo.events),
  gameplay_sha: hash(demo.gameplay), skin_sha: [demo.runtime.skin_sha, reskin.runtime.skin_sha],
  settlement: demo.settlement
}));

await app.startDemo(input);
app.runTicks(25, false);
const beforeTakeover = app.state.sim.hero.body.translation();
hold("ArrowRight", 2);
const takeover = await app.report();
const controls = readLines(takeover.events).filter(row => row.kind === "control-source");
assert.equal(controls.length, 1);
assert.equal(controls[0].tick, 26);
assert.equal(takeover.settlement.tick, 27);
const afterTakeover = app.state.sim.hero.body.translation();
assert(afterTakeover.x > beforeTakeover.x);
await app.seek(27, takeover.input);
const takeoverReplay = await app.report();
assert.equal(takeover.ticks, takeoverReplay.ticks);
await file("takeover.json", strJSON({ method: "same packaged DOM input handler in Node, no browser",
  control: controls[0], replay_ticks_match: true, beforeTakeover, afterTakeover }));
