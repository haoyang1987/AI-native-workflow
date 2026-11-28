import { writeFile } from "node:fs/promises";
import { RUNTIME_CONFIG as runtime } from "../src/data/config.ts";
import { SCALE_SPEC as scale } from "../src/data/scale.ts";
import { LEVEL_LAYOUT as layout } from "../src/data/level.ts";
import { PHYSICS_SPEC } from "../src/data/physics.ts";
import { createWorld } from "../src/sim/createWorld.ts";
import { quantize } from "../src/sim/controls.ts";
import { update } from "../src/sim/update.ts";

const cases = [
  [0, 90, 0], [0, 90, 24], [0, 82, 0], [0, 100, 0],
  [-9, 90, 0], [9, 90, 0], [0, 126, 0], [5, 85, 18]
];

async function trial(physics, spec, samples) {
  const [side, walk, rest] = spec;
  const sim = await createWorld({ runtime, scale, layout, physics });
  const step = (x, z, swing) => update(sim, quantize(x, z, swing));
  for (let i = 0; i < Math.abs(side); i++) step(Math.sign(side), 0, 0);
  for (let i = 0; i < walk; i++) step(0, -1, 0);
  for (let i = 0; i < rest; i++) step(0, 0, 0);
  const hero = sim.hero.body.translation();
  let maxSpeed = 0, maxHeight = 0, maxRange = 0, meanSpeed = 0, broke = null;
  const contacts = [], positions = [];
  for (let i = 1; i <= 240; i++) {
    const emitted = step(0, 0, 1);
    const p = sim.ball.body.translation(), v = sim.ball.body.linvel(), hand = sim.hand.body.translation();
    const speed = Math.hypot(v.x, v.y, v.z);
    maxSpeed = Math.max(maxSpeed, speed);
    maxHeight = Math.max(maxHeight, p.y);
    maxRange = Math.max(maxRange, Math.hypot(hand.x - p.x, hand.y - p.y, hand.z - p.z));
    meanSpeed += speed / 240;
    for (const event of emitted) {
      if (event.target_id !== "A-front") continue;
      contacts.push(event);
      if (event.kind === "wall-broken") broke = i;
    }
    if (samples && i % 3 === 0) positions.push({ i, p, v, hand, spin: { ...sim.swingDrive } });
  }
  for (let i = 0; i < 85; i++) step(0, -1, 0);
  const crossed = sim.hero.body.translation().z + physics.player.radius < layout.aperture.north;
  sim.world.free();
  return { spec, broke, crossed, hero, maxSpeed, maxHeight, maxRange, meanSpeed, contacts, positions };
}

const [input, output, mode = "all"] = process.argv.slice(2);
const variants = JSON.parse(input ?? "[{}]");
const results = [];
for (const variant of variants) {
  const { chain, ...grip } = variant;
  const physics = { ...PHYSICS_SPEC,
    grip: { ...PHYSICS_SPEC.grip, ...grip },
    chain: { ...PHYSICS_SPEC.chain, ...chain } };
  const testCases = mode === "detail" ? cases.slice(0, 1) : mode === "center" ? cases.slice(0, 3) : cases;
  const outcomes = [];
  for (const spec of testCases) outcomes.push(await trial(physics, spec, mode === "detail"));
  const summary = { variant, hits: outcomes.map(x => x.contacts.filter(c => c.detail.usable).length),
    breaks: outcomes.map(x => x.broke), through: outcomes.filter(x => x.crossed).length,
    max_speed: Math.round(Math.max(...outcomes.map(x => x.maxSpeed))),
    max_range: +Math.max(...outcomes.map(x => x.maxRange)).toFixed(3),
    mean_speed: +(outcomes.reduce((a, x) => a + x.meanSpeed, 0) / outcomes.length).toFixed(2) };
  results.push({ summary, outcomes });
  console.log(JSON.stringify(summary));
}
if (output) await writeFile(output, JSON.stringify(results, null, 2), "utf8");
