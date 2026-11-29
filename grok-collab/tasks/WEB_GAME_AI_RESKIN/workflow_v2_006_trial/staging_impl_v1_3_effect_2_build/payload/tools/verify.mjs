import { createHash } from "node:crypto";
import { spawn, execFile } from "node:child_process";
import { once } from "node:events";
import { mkdir, readFile, writeFile, access } from "node:fs/promises";
import { setTimeout as delay } from "node:timers/promises";
import { promisify } from "node:util";
import assert from "node:assert/strict";
import { startServer } from "./serve.mjs";
import { verifyGeometryPhysics } from "./physics-checks.mjs";
import { startChromium } from "./local-chromium.mjs";

const outputRoot = process.argv[2] ?? "evidence";
const jsonLine = rows => rows.map(row => JSON.stringify(row)).join("\n") + "\n";
const sha256 = data => createHash("sha256").update(data).digest("hex");
const write = (path, data) => writeFile(outputRoot + "/" + path, data);
const json = (path, value) => write(path, JSON.stringify(value, null, 2) + "\n");
const tickMs = 1000 / 60;
const run = promisify(execFile);
const size = { width: 540, height: 960 };

async function chromePath() {
  for (const path of [process.env.SLICE_CHROME,
    "C:/Program Files/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"].filter(Boolean)) {
    try {
      await access(path);
      return path;
    } catch (error) {
      if (error.code !== "ENOENT") throw error;
    }
  }
  throw new Error("No local Chromium executable. Set SLICE_CHROME to the installed browser.");
}

async function open(page, url, audit = true) {
  await page.goto(url + (audit ? "/?audit=1" : "/"));
  await page.waitForFunction(() => document.documentElement?.dataset.ready, { timeout: 30000 });
  const status = await page.evaluate(() => ({
    ready: document.documentElement.dataset.ready,
    error: document.querySelector("#error").textContent
  }));
  assert.equal(status.ready, "yes", status.error);
}

function readJSONLines(text) {
  return text.trimEnd().split("\n").filter(Boolean).map(line => JSON.parse(line));
}

function encoder() {
  const child = spawn("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y", "-framerate", "30",
    "-f", "image2pipe", "-vcodec", "png", "-i", "pipe:0", "-an", "-c:v", "libx264", "-pix_fmt",
    "yuv420p", "-vf", "setsar=1", "-preset", "fast", "-crf", "17", "-movflags", "+faststart",
    outputRoot + "/review.mp4"], { windowsHide: true, stdio: ["pipe", "ignore", "pipe"] });
  const errors = [];
  child.stderr.on("data", chunk => errors.push(chunk));
  child.stdin.on("error", error => {
    if (error.code !== "EPIPE") errors.push(Buffer.from(error.message));
  });
  const closed = once(child, "close");
  return {
    async push(png) {
      if (!child.stdin.write(png)) await Promise.race([once(child.stdin, "drain"), closed]);
    },
    async finish() {
      child.stdin.end();
      const [code] = await closed;
      assert.equal(code, 0, Buffer.concat(errors).toString("utf8"));
    },
    stop() { if (child.exitCode === null) child.kill(); }
  };
}

async function inspectOpening(page) {
  const observations = [], keep = new Set([0, 16, 36, 48, 72, 108, 178, 180]);
  for (let k = 0; k <= 180; k++) {
    const sample = await page.evaluate(async ({ k, milliseconds, save }) => {
      const { inspectOpening } = await import("/src/view/opening.ts");
      const app = window.implement;
      const tick = app.frame(milliseconds, Infinity);
      const { sim, view } = app.state;
      if (tick !== k) throw new Error("opening frame expected tick " + k + ", actual " + tick);
      const shot = inspectOpening(view, sim, k ? 0.5 : 1);
      for (const actor of shot.people) {
        for (const part of Object.values(actor.sightlines)) {
          if (part.gateRays?.length) {
            const grazing = part.gateRays.reduce((a, b) => a[0][1] > b[0][1] ? a : b);
            part.first_visible_ray = part.gateRays[0];
            part.highest_visible_ray = grazing;
          }
          delete part.gateRays;
        }
      }
      return { shot, png: save ? app.capture() : null };
    }, { k, milliseconds: k ? (k + 0.5) * tickMs : 0, save: keep.has(k) });
    if (sample.png) await write("opening/tick-" + String(k).padStart(3, "0") + ".png", Buffer.from(sample.png, "base64"));
    observations.push(sample.shot);
  }
  await json("opening/measurements.json", observations);
  await json("opening/summary.json", assertOpening(observations));
}

function assertOpening(shots) {
  const hand = [], skull = [];
  let handClearance = Infinity, edgeClearance = Infinity;
  for (const shot of shots) {
    const t = "opening tick " + shot.tick + " ";
    assert.equal(shot.camera.camera_type, "OrthographicCamera", t);
    assert.deepEqual(shot.camera.drawing_buffer, [1080, 1920], t);
    assert.ok(Math.abs(shot.camera.pitch_deg - 43) < 1e-7 && shot.camera.zoom === 1, t);
    const { left, right, top, bottom } = shot.camera.frustum;
    assert.ok(Math.abs(right - left - 10.8) < 1e-7 && Math.abs(top - bottom - 19.2) < 1e-7, t + "frustum");
    assert.ok(Math.abs(shot.camera.target[2] - 2.4) < 1e-6, t + "neutral camera target");
    assert.ok(shot.gate.west_plinth_visible && shot.gate.plaque_visible && shot.gate.bounds.min[2] > -0.27, t + "gate");
    assert.ok(Math.abs(shot.warehouse_clearance.north_gap - 0.10) < 1e-6
      && Math.abs(shot.warehouse_clearance.east_gap - 0.05) < 1e-6, t + "footprint");
    for (const foot of shot.warehouse_clearance.feet) {
      assert.equal(foot.hit, "warehouse", t + "foot visibility");
      assert.ok(foot.clearance > 0, t + "foot clearance");
    }
    assert.ok(shot.warehouse_clearance.hero_lower_bound > 0, t + "hero contour");
    for (const pad of shot.pads) {
      assert.equal(pad.cropped.length, 0, t + pad.id + " cropped arc");
      assert.equal(pad.hidden.length, 0, t + pad.id + " masked arc " + JSON.stringify(pad.hidden[0]));
      assert.ok(pad.graphics.every(point => point.hit === pad.id), t + pad.id + " graphics");
      assert.ok(pad.min_forewall_clearance >= (pad.id === "warehouse-pad" ? 0.15 : 0), t + pad.id + " south wall");
    }
    for (const actor of shot.people) {
      assert.ok(actor.bounds.max[2] < -0.69 && actor.collision_south < -0.69, t + actor.id + " north envelope");
      for (const [name, sample] of Object.entries(actor.sightlines)) {
        if (name === "fingertip") {
          assert.notEqual(sample.hit, "gate", t + "fingertip is under the beam");
          const clearance = shot.gate.beam_bottom - sample.gate_ray[0][1];
          assert.ok(clearance > 0, t + "fingertip clearance");
          handClearance = Math.min(handClearance, clearance);
          continue;
        }
        assert.ok(sample.visible >= 10, t + actor.id + "/" + name + " active opening");
        assert.ok(!sample.blocker.gate, t + actor.id + "/" + name + " beam obscures");
      }
    }
    assert.ok(shot.crack.filter(s => s.hit === "A-front" && s.part?.includes("course-")).length >= 4,
      t + "wall and edges through gate");
    assert.ok(!["gate", "A-front"].includes(shot.upper_edge[0].hit), t + "ray under the upper edge");
    assert.equal(shot.upper_edge[1].hit, "A-front", t + "stone above the upper edge");
    edgeClearance = Math.min(edgeClearance, shot.upper_edge[0].beam_clearance);
    assert.ok(edgeClearance > 0, t + "edge clearance");
    for (const entry of shot.assets) assert.ok(entry.screen.every(p => p.inside), t + entry.id + " in frame");
    hand.push(shot.people[1].sightlines.hand.projection);
    skull.push(shot.people[0].sightlines.head.projection);
  }
  const spread = (rows, key) => Math.max(...rows.map(n => n[key])) - Math.min(...rows.map(n => n[key]));
  assert.ok(spread(hand, "x") > 23 && spread(hand, "y") > 12, "waving hand in active camera");
  assert.ok(spread(skull, "x") > 15, "skull silhouette sways in active camera");
  return {
    frames_sampled: shots.length,
    tick_interval: [shots[0].tick, shots.at(-1).tick],
    camera_at_start: shots[0].camera,
    gate_at_start: shots[0].gate,
    minimum_sampled_beam_clearance_m: { fingertip_ray: handClearance, ray_below_crack_upper_edge: edgeClearance },
    minimum_sampled_southern_wall_clearance_m: Object.fromEntries(shots[0].pads.map((pad, i) => [pad.id,
      Math.min(...shots.map(shot => shot.pads[i].min_forewall_clearance))])),
    warehouse_at_start: shots[0].warehouse_clearance,
    actor_southern_bounds_m: shots[0].people.map((person, i) => ({ id: person.id,
      model: Math.max(...shots.map(shot => shot.people[i].bounds.max[2])),
      collision: Math.max(...shots.map(shot => shot.people[i].collision_south)) })),
    movement_span_px: { hand_x: spread(hand, "x"), hand_y: spread(hand, "y"), skull_x: spread(skull, "x") }
  };
}

function inputText(header, inputs) {
  return jsonLine([header, ...inputs.map((row, i) => ({ tick: i + 1, x: row.x, z: row.z, swing: row.swing }))]);
}

async function advance(page, current, next) {
  let tick = current;
  for (; tick < next;) {
    const old = tick;
    const count = Math.min(330, next - tick);
    tick = await page.evaluate(count => window.implement.runTicks(count, false), count);
    assert.equal(tick, old + count, "replay consumed tick rows");
  }
  return tick;
}

async function drawAndMeasure(page, label) {
  const snap = await page.evaluate(async () => {
    const THREE = await import("three");
    const app = window.implement;
    app.runTicks(0, true);
    const { sim, view } = app.state;
    const sample = {};
    for (const id of ["hero", "gate", "warehouse", "A-front", "ball"]) {
      const object = view.objects.get(id).object;
      const record = sim.registry.get(id);
      const shape0 = record.colliders[0]?.collider.shape;
      const envelope = new THREE.Box3().setFromObject(object, true);
      let physicalTop = null;
      if (record.instance?.shapes && record.active) {
        physicalTop = Math.max(...record.colliders.map(({ collider }) => {
          const shape = collider.shape;
          return collider.translation().y + (shape.halfExtents?.y ?? Math.max(...shape.vertices.filter((_, i) => i % 3 === 1)));
        }));
      }
      sample[id] = { active: record.active, view: { min: envelope.min.toArray(), max: envelope.max.toArray() },
        pose: sim.current.poses[id]?.position ?? null, radius: shape0?.radius ?? null, mass: record.active ? record.body.mass() : null,
        shapeCount: record.colliders.length, physical_top: physicalTop };
    }
    const load = new THREE.Box3();
    for (const brick of view.carried.children) if (brick.visible) load.expandByObject(brick, true);
    return { tick: sim.tick, image: app.capture(), sample, carried_top: load.isEmpty() ? null : load.max.y,
      carry_visual_count: view.carried.children.filter(p => p.visible).length };
  });
  await write("opening/" + label + ".png", Buffer.from(snap.image, "base64"));
  delete snap.image;
  return snap;
}

async function saveRun(folder, trace) {
  await Promise.all([
    json(folder + "/runtime.json", trace.runtime), json(folder + "/settlement.json", trace.settlement),
    write(folder + "/ticks.jsonl", trace.ticks), write(folder + "/events.jsonl", trace.events)
  ]);
}

function compare(live, replay, reskin) {
  const original = readJSONLines(live.ticks);
  const traceEvents = row => readJSONLines(row.events).filter(item => item.kind !== "control-source");
  const leftEvents = traceEvents(live);
  const comparisons = [replay, reskin].map((target, index) => {
    const right = readJSONLines(target.ticks);
    const events = traceEvents(target);
    const first = original.findIndex((line, i) => right[i]?.state_sha !== line.state_sha);
    const matchEvents = jsonLine(leftEvents) === jsonLine(events);
    const matchSettled = JSON.stringify(live.settlement) === JSON.stringify(target.settlement);
    return {
      name: index ? "reskin" : "replay",
      paths: [index ? "reskin/runtime.json" : "replay/runtime.json",
        index ? "reskin/ticks.jsonl" : "replay/ticks.jsonl",
        index ? "reskin/events.jsonl" : "replay/events.jsonl",
        index ? "reskin/settlement.json" : "replay/settlement.json"],
      same_input: live.settlement.input_sha === target.settlement.input_sha,
      same_gameplay: live.runtime.gameplay_sha === target.runtime.gameplay_sha,
      same_initial_build: live.runtime.build_sha === target.runtime.build_sha
        && live.runtime.rapier_wasm_sha === target.runtime.rapier_wasm_sha,
      tick_counts: [original.length, right.length],
      first_mismatch_tick: first < 0 ? (original.length === right.length ? null : Math.min(original.length, right.length) + 1)
        : original[first].tick,
      events_match: matchEvents, settlement_match: matchSettled,
      skin_sha: [live.runtime.skin_sha, target.runtime.skin_sha]
    };
  });
  const t = live.settlement, brickTotal = t.bricks_ground + t.bricks_carried + t.bricks_stored + t.bricks_pledged + t.bricks_spent;
  return {
    source: ["input.jsonl", "gameplay.json", "live/runtime.json", "live/ticks.jsonl", "live/events.jsonl", "live/settlement.json"],
    comparisons, events_count: leftEvents.length,
    conservation: { brick_total: brickTotal, brick_expected: t.walls_broken * 3,
      coin_total: t.coins_collected, coin_balance_and_cost: t.coins_balance + t.coins_spent },
    settlement: t
  };
}

async function exportOpening(page, input, inputSHA, frameCount = 90) {
  await page.evaluate(input => window.implement.reset("primary", "replay", input), input);
  const ffmpeg = encoder();
  try {
    for (let i = 0; i < frameCount; i++) {
      const png = await page.evaluate(steps => {
        const a = window.implement;
        a.runTicks(steps);
        return a.capture();
      }, i === 0 ? 0 : 2);
      await ffmpeg.push(Buffer.from(png, "base64"));
    }
    await ffmpeg.finish();
  } finally {
    ffmpeg.stop();
  }
  const { stdout } = await run("ffprobe", ["-v", "error", "-select_streams", "v:0", "-count_frames",
    "-show_entries", "stream=codec_name,width,height,sample_aspect_ratio,r_frame_rate,nb_read_frames:format=format_name:format_tags=major_brand",
    "-of", "json", outputRoot + "/review.mp4"], { windowsHide: true });
  const read = JSON.parse(stdout), stream = read.streams[0];
  const format = read.format.format_name;
  const brand = read.format.tags?.major_brand;
  assert.ok(format.split(",").includes("mp4") && ["isom", "mp41", "mp42"].includes(brand));
  const probe = { container: "mp4", ffprobe_format: format, major_brand: brand, codec: stream.codec_name, width: stream.width,
    height: stream.height, sample_aspect_ratio: stream.sample_aspect_ratio, fps: stream.r_frame_rate,
    frame_count: Number(stream.nb_read_frames), input_sha: inputSHA, tick_interval: [0, (frameCount - 1) * 2],
    scope: "local-opening-only" };
  await json("video_probe.json", probe);
  assert.deepEqual([probe.codec, probe.width, probe.height, probe.sample_aspect_ratio, probe.fps, probe.frame_count],
    ["h264", 1080, 1920, "1:1", "30/1", frameCount]);
  return probe;
}

async function clockAndInputChecks(page, input) {
  const trace = await page.evaluate(async input => {
    const a = window.implement;
    const rows = input.trimEnd().split("\n").slice(0, 17);
    const videoInput = rows.join("\n") + "\n";
    await a.reset("primary", "replay", videoInput);
    a.frame(0, Infinity);
    const budgeted = a.frame(100.5, 0);
    const carriedDebt = a.frame(100.5, Infinity);
    window.dispatchEvent(new Event("blur"));
    const paused = a.frame(6100, Infinity);
    window.dispatchEvent(new Event("focus"));
    const resumed = a.frame(6200, Infinity);
    const afterResumeTick = a.frame(6217, Infinity);
    let rejectedMissing = false, rejectedHead = false, rejectedOutOfRange = false;
    try { await a.reset("primary", "replay", [rows[0], ...rows.slice(2)].join("\n")); }
    catch (error) { rejectedMissing = error.message.includes("input.tick"); }
    try { await a.reset("primary", "replay", rows.join("\n").replace('"schema":"006-input-1"', '"schema":"bad"')); }
    catch (error) { rejectedHead = error.message.includes("input.header"); }
    const malformed = JSON.parse(rows[1]); malformed.x = 32768;
    try { await a.reset("primary", "replay", rows[0] + "\n" + JSON.stringify(malformed)); }
    catch (error) { rejectedOutOfRange = error.message.includes("输入行越界"); }
    await a.seek(5, videoInput);
    const sought = a.state.sim.tick;
    return { budgeted, carriedDebt, paused, resumed, afterResumeTick, sought,
      rejectedMissing, rejectedHead, rejectedOutOfRange };
  }, input);
  assert.deepEqual(trace, { budgeted: 1, carriedDebt: 6, paused: 6, resumed: 6,
    afterResumeTick: 7, sought: 5, rejectedMissing: true, rejectedHead: true, rejectedOutOfRange: true });
  return trace;
}

async function checkNormalAndBadBoot(browser, url) {
  const normal = await browser.newPage(size);
  await open(normal, url, false);
  const picture = await normal.screenshot();
  await normal.keyboard.down("ArrowUp");
  await delay(500);
  await normal.keyboard.up("ArrowUp");
  const moved = await normal.screenshot();
  assert.notEqual(sha256(picture), sha256(moved));
  await normal.close();

  const wrong = await browser.newPage(size);
  await wrong.replaceResponse(url + "/inputs/CONFIG_APPROVED_SNAPSHOT.json", "application/json", "{}");
  await wrong.goto(url + "/?audit=1");
  await wrong.waitForFunction(() => document.documentElement?.dataset.ready === "error");
  const reject = await wrong.evaluate(() => ({
    halted: !window.implement, error: document.querySelector("#error").textContent
  }));
  await wrong.close();
  assert.equal(reject.halted, true);
  assert.match(reject.error, /raw SHA256/);
  const wrongExport = await browser.newPage(size);
  await wrongExport.replaceResponse(url + "/src/data/level.ts", "text/javascript", "export const OTHER_LAYOUT = {};");
  await wrongExport.goto(url + "/?audit=1");
  await wrongExport.waitForFunction(() => document.documentElement?.dataset.ready === "error");
  const exportRejection = await wrongExport.evaluate(() => ({
    halted: !window.implement, error: document.querySelector("#error").textContent
  }));
  await wrongExport.close();
  assert.equal(exportRejection.halted, true);
  assert.match(exportRejection.error, /src\/data\/level.ts.*LEVEL_LAYOUT.*OTHER_LAYOUT/);
  return { normal_start: true, keyboard_frame_changed: true, raw_config_mismatch: reject, missing_layout_export: exportRejection };
}

function validatePhysics({ reports, dimensions }) {
  for (const result of reports) {
    if (result.case_id.startsWith("aperture-ray/")) {
      assert.equal(result.observed.gap, null);
      assert.equal(result.observed.center_rod.id, "A-front");
    }
    if (result.case_id === "aperture-solid-sweeps") assert.deepEqual(result.observed.misses, []);
    if (result.case_id === "gate-pad-physical-clearance") {
      assert.ok(result.observed.collision.min[2] > -0.27 && result.observed.low_south <= 0.55);
    }
    if (result.case_id.endsWith("shape-sweep")) assert.equal(result.observed?.hit ?? null, result.expected);
    if (result.case_id === "player-walks-into-pier") assert.ok(result.observed.at[2] > 0.5 && result.observed.speed < 0.02);
    if (result.case_id === "player-before-break") assert.ok(result.observed.at[2] > -0.07 && result.observed.wall_active);
  }
  assert.ok(Math.abs(dimensions.chain.axial_total - 2.16) < 1e-6);
}

await mkdir(outputRoot, { recursive: true });
for (const sub of ["opening", "live", "replay", "reskin", "probe"]) await mkdir(outputRoot + "/" + sub, { recursive: true });
const { server, url } = await startServer();
let browser;
try {
  browser = await startChromium(await chromePath());
  const page = await browser.newPage(size);
  page.pageError = message => console.error(message);
  await open(page, url);
  await inspectOpening(page);
  console.log("Opening recorded and measured from active renderer");

  const physics = await verifyGeometryPhysics();
  validatePhysics(physics);
  const plan = await page.evaluate(async () => {
    const { buildTrajectory, findNarrowRejection } = await import("/tools/trajectory.mjs");
    const path = await buildTrajectory();
    const prefix = path.checkpoints.find(point => point.label === "B ready for ball").tick;
    const narrow = await findNarrowRejection(path.inputs.slice(0, prefix));
    return { ...path, narrow };
  });
  console.log("Planned " + plan.inputs.length + " input ticks from the current browser's Rapier world");
  const expected = {
    walls_broken: 12, skeletons_defeated: 6, rescued_at_base: 3, ball_level: 3, warehouse_tier: 2,
    coins_collected: 36, coins_spent: 22, coins_balance: 14, bricks_ground: 0, bricks_carried: 0,
    bricks_stored: 16, bricks_pledged: 0, bricks_spent: 20
  };
  assert.deepEqual(plan.counters, expected);
  assert.ok(plan.loadedPass && plan.maxPass && plan.maxChainCleared, "loaded player and full chain clear the entrance");
  assert.ok(plan.narrow, "an outer-wall expansion denial can be reproduced by input");
  const header = await page.evaluate(() => window.implement.inputHeader());
  const oldTail = Array.from({ length: 24 }, () => ({ x: -32767, z: 0, swing: 0 }));
  const planned = inputText(header, [...plan.inputs, ...oldTail]);
  const inputTicks = plan.inputs.length;
  await page.evaluate(data => window.implement.startDemo(data), planned);
  let at = await page.evaluate(milliseconds => {
    const a = window.implement;
    a.frame(0, Infinity);
    return a.frame(milliseconds, Infinity);
  }, 180.5 * tickMs);
  assert.equal(at, 180);
  const marks = new Map([["full-load-at-gate", plan.loadedPass.tick],
    ["full-ball-at-gate", plan.maxChainCleared.tick], ["tier-one", plan.checkpoints.find(p => p.label === "A supplies").tick],
    ["tier-two", plan.checkpoints.find(p => p.label === "B supplies").tick],
    ["first-wall-open", plan.checkpoints.find(p => p.label === "A-front broken").tick]]);
  const keyframes = {};
  for (const [label, tick] of [...marks.entries()].sort((a, b) => a[1] - b[1])) {
    at = await advance(page, at, tick);
    keyframes[label] = await drawAndMeasure(page, label);
  }
  assert.ok(keyframes["full-load-at-gate"].carried_top > 0 && keyframes["full-load-at-gate"].carried_top < 2.30);
  assert.equal(keyframes["full-load-at-gate"].carry_visual_count, 6);
  assert.ok(Math.abs(keyframes["full-ball-at-gate"].sample.ball.radius - 0.51) < 1e-7);
  for (const [label, height] of [["first-wall-open", 3.00], ["tier-one", 3.42], ["tier-two", 3.84]]) {
    const shed = keyframes[label].sample.warehouse;
    assert.ok(Math.abs(shed.view.max[1] - height) < 1e-6 && Math.abs(shed.physical_top - height) < 1e-6,
      label + " warehouse height is measured in both engines");
  }
  at = await advance(page, at, inputTicks);
  await page.keyboard.down("ArrowRight");
  at = await advance(page, at, inputTicks + 12);
  await page.keyboard.up("ArrowRight");
  at = await advance(page, at, inputTicks + 24);
  const live = await page.evaluate(async () => {
    window.implement.runTicks(0, true);
    return await window.implement.report();
  });
  const liveRows = readJSONLines(live.input).slice(1);
  assert.equal(liveRows[inputTicks].x, 32767);
  assert.equal(liveRows[inputTicks + 12].x, 0);
  const liveEvents = readJSONLines(live.events);
  const control = liveEvents.filter(e => e.kind === "control-source");
  assert.deepEqual(control.map(e => [e.tick, e.target_id]), [[inputTicks + 1, "live"]]);
  const { tick, input_sha, gameplay_sha, ...applied } = live.settlement;
  assert.deepEqual(applied, expected);
  assert.equal(sha256(live.input), input_sha);
  assert.equal(sha256(live.gameplay), gameplay_sha);
  await write("input.jsonl", live.input);
  await write("gameplay.json", live.gameplay);
  await saveRun("live", live);
  console.log("Live plan and device takeover recorded at tick " + control[0].tick);

  const runs = [];
  for (const [folder, variant] of [["replay", "primary"], ["reskin", "alternate"]]) {
    await page.evaluate(({ variant, input }) => window.implement.reset(variant, "replay", input), { variant, input: live.input });
    if (folder === "reskin") {
      const png = await page.evaluate(() => window.implement.capture());
      await write("opening/reskin-start.png", Buffer.from(png, "base64"));
    }
    await advance(page, 0, at);
    const captured = await page.evaluate(async () => {
      window.implement.runTicks(0, true);
      return await window.implement.report();
    });
    assert.equal(captured.input, live.input);
    await saveRun(folder, captured);
    runs.push(captured);
  }

  const comparison = compare(live, ...runs);
  await json("comparison.json", comparison);
  for (const result of comparison.comparisons) {
    assert.equal(result.first_mismatch_tick, null);
    assert.ok(result.same_input && result.same_gameplay && result.same_initial_build
      && result.settlement_match && result.events_match, JSON.stringify(result));
  }
  assert.equal(comparison.comparisons[0].skin_sha[0], comparison.comparisons[0].skin_sha[1]);
  assert.notEqual(comparison.comparisons[1].skin_sha[0], comparison.comparisons[1].skin_sha[1]);
  assert.equal(comparison.conservation.brick_total, comparison.conservation.brick_expected);
  assert.equal(comparison.conservation.coin_total, comparison.conservation.coin_balance_and_cost);
  console.log("Same-input and reskin comparisons match across " + at + " ticks");

  await json("geometry.json", {
    input_sha, active_opening: "opening/measurements.json", runtime: "live/runtime.json", keyframes,
    colliders: physics.dimensions, trajectory: plan.checkpoints, ball_upgrades: plan.supportPasses,
    joint_sampling: plan.stats, actual_loaded_crossing: plan.loadedPass, actual_tier_three_crossing: plan.maxPass,
    actual_tier_three_chain_clear: plan.maxChainCleared,
    debris_after_36_ticks: plan.groundSamples
  });
  const dynamicRows = plan.dynamicContacts.map(item => ({
    tick: item.tick, case_id: "dynamic-contact", body_id: item.id, obstacle_id: item.obstacle,
    expected: "nonzero Rapier impulse", observed: item
  }));
  const transactionRows = liveEvents.filter(e => ["ball-trade", "warehouse-trade"].includes(e.kind)).map(item => ({
    tick: item.tick, case_id: item.kind, body_id: item.subject_id, obstacle_id: item.target_id,
    expected: "zero charge on rejection and atomic upgrade on confirmation", observed: item.detail
  }));
  const tradeAt = new Set(liveEvents.filter(e => e.kind.endsWith("-trade")).map(e => e.tick));
  const entered = new Map(), passes = [];
  for (const e of liveEvents) {
    if (e.kind === "pad-enter") entered.set(e.target_id, e.tick);
    if (e.kind === "pad-leave") {
      const arrival = entered.get(e.target_id);
      if (arrival && !Array.from(tradeAt).some(tick => tick >= arrival && tick <= e.tick)
        && liveRows.slice(arrival - 1, e.tick).every(row => row.x || row.z)) {
        passes.push({ tick: e.tick, case_id: "walk-through-pad", body_id: "hero", obstacle_id: e.target_id,
          expected: "zero transactions", observed: { enter_tick: arrival, leave_tick: e.tick, transactions: 0,
            input: "input.jsonl", input_sha } });
      }
    }
  }
  assert.deepEqual([...new Set(passes.map(p => p.obstacle_id))].sort(), ["ball-pad", "warehouse-pad"]);
  assert.ok(transactionRows.some(t => t.case_id === "warehouse-trade" && t.observed.status === "partial"));
  const narrowInput = inputText(header, plan.narrow.inputs);
  const narrowSHA = sha256(narrowInput);
  await page.evaluate(input => window.implement.reset("primary", "replay", input), narrowInput);
  await advance(page, 0, plan.narrow.inputs.length);
  const narrowed = await page.evaluate(async () => {
    window.implement.runTicks(0, true);
    const trace = await window.implement.report();
    return { events: trace.events, settlement: trace.settlement };
  });
  const denial = readJSONLines(narrowed.events).find(e => e.tick === plan.narrow.trade.tick && e.kind === "ball-trade");
  assert.deepEqual(denial, plan.narrow.trade);
  assert.equal(denial.detail.before, denial.detail.after);
  assert.equal(narrowed.settlement.ball_level, 2);
  await write("probe/narrow-input.jsonl", narrowInput);
  await write("probe/narrow-events.jsonl", narrowed.events);
  const narrowRow = {
    tick: denial.tick, case_id: "narrow-ball-expansion", body_id: "ball", obstacle_id: denial.detail.clearance.blocker,
    expected: "keep level and coin balance when the enlarged shape hits the east boundary",
    observed: { ...denial.detail, input: "probe/narrow-input.jsonl", input_sha: narrowSHA,
      prefix_ticks: plan.narrow.prefix_ticks }
  };
  await write("contacts.jsonl", jsonLine([...physics.reports, ...dynamicRows, ...transactionRows, ...passes, narrowRow]));

  const clock = await clockAndInputChecks(page, live.input);
  const boot = await checkNormalAndBadBoot(browser, url);
  await json("validation.json", { clock, boot, browser: browser.version, renderer: browser.gpu, headless: true,
    canvas: [1080, 1920], recording_scope: outputRoot, controls: control, final_tick: at });
  const probed = await exportOpening(page, live.input, input_sha);
  console.log("Local review video verified " + JSON.stringify(probed));

  const manifestPaths = [
    "index.html", "package.json", "package-lock.json", "TECH_PLAN.md", "FREEZE_TECH_PLAN.md", "TRIAL_KICKOFF.md",
    "BRIEF_IMPLEMENT_v1_2_hop3.md", "HEADER_IMPLEMENT.json",
    "CREATIVE_PLAN.md", "APPROVED_RUNTIME_KEYS.md", "inputs/CONFIG_APPROVED_SNAPSHOT.json",
    "inputs/APPROVED_RUNTIME_KEYS_37_SUBSET.json", "rules/PLAYABLE_DEMO_WORKFLOW.md", "rules/AGENTS_SECTION6.md",
    "tools/serve.mjs", "tools/verify.mjs", "tools/trajectory.mjs", "tools/physics-checks.mjs", "tools/local-chromium.mjs",
    "node_modules/@dimforge/rapier3d-compat/rapier.mjs",
    "node_modules/three/build/three.module.js", "node_modules/three/build/three.core.js",
    ...live.runtime.build_files.map(item => item.path),
    ...["art", "createView", "rigs", "skin", "opening"].map(stem => "src/view/" + stem + ".ts"),
    ...["input.jsonl", "gameplay.json", "comparison.json", "geometry.json", "contacts.jsonl", "validation.json",
      "review.mp4", "video_probe.json", "opening/measurements.json", "opening/summary.json", "probe/narrow-input.jsonl",
      "probe/narrow-events.jsonl"].map(path => outputRoot + "/" + path),
    ...["live", "replay", "reskin"].flatMap(folder => ["runtime.json", "settlement.json", "ticks.jsonl", "events.jsonl"]
      .map(path => outputRoot + "/" + folder + "/" + path)),
    ...["tick-000", "tick-016", "tick-036", "tick-048", "tick-072", "tick-108", "tick-178", "tick-180",
      "first-wall-open", "full-load-at-gate", "full-ball-at-gate", "tier-one", "tier-two", "reskin-start"]
      .map(file => outputRoot + "/opening/" + file + ".png")
  ];
  await json("sha256.json", await Promise.all([...new Set(manifestPaths)].sort().map(async path => ({
    path, sha256: sha256(await readFile(path))
  }))));
} catch (error) {
  if (browser?.logs) console.error(browser.logs);
  throw error;
} finally {
  await browser?.close();
  server.close();
}
