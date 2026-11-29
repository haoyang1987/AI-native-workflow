import { expect } from "../boot.ts";
import { decode, validateInput } from "./controls.ts";
import { samplePoses } from "./createWorld.ts";
import { drive } from "./movement.ts";
import { settleTick, weaponImpact } from "./rules.ts";

export function update(sim, tickInput) {
  validateInput(tickInput);
  const dt = sim.config.fixed_dt_seconds;
  expect("update.Rapier.timestep", sim.world.timestep === Math.fround(dt), Math.fround(dt), sim.world.timestep);
  sim.tick++;
  sim.updateCalls++;
  sim.events = [];
  sim.previous = sim.current;
  const ballVelocity = sim.ball.body.linvel();
  const npcVelocities = new Map(sim.npcs.filter(n => n.active).map(n => [n.id, n.body.linvel()]));
  const input = decode(tickInput);
  drive(sim, input);
  sim.world.step();
  const sensors = new Set();
  sim.world.intersectionPairsWith(sim.hero.colliders[0].collider, collider => {
    const id = sim.owner.get(collider.handle);
    if (id) sensors.add(id);
  });
  sim.heroSensorIds = [...sensors].sort();
  weaponImpact(sim, ballVelocity, npcVelocities);
  settleTick(sim, input, sensors);
  sim.cameraTargetZ += (sim.hero.body.translation().z - sim.layout.camera.targetOffset - sim.cameraTargetZ)
    / sim.layout.camera.followDivisor;
  sim.current = samplePoses(sim);
  return sim.events;
}
