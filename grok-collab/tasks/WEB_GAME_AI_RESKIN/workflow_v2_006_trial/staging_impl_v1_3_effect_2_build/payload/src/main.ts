import { expect, loadBasis, sha256, canonical } from "./boot.ts";
import { createWorld } from "./sim/createWorld.ts";
import { bindControls, NEUTRAL } from "./sim/controls.ts";
import { update } from "./sim/update.ts";
import { createView, loadSkin } from "./view/createView.ts";
import { identity, parseInputs, recorder } from "./audit.ts";

const canvas = document.querySelector("#game");
const manualClock = new URL(location.href).searchParams.get("audit") === "1";

async function start() {
  const basis = await loadBasis(loadSkin);
  let sim, view, track, runIdentity, source, replay, takeover, variant;
  const step = basis.runtime.fixed_dt_seconds;
  const skinHashes = Object.fromEntries(await Promise.all(Object.entries(basis.skin).map(async ([name, skin]) => [
    name, await sha256(canonical(skin))
  ])));
  let acc = 0, lastTime = null, foreground = true, frames = 0, debtYields = 0;

  const controls = bindControls(canvas,
    () => { if (source === "demo") takeover = true; },
    active => {
      foreground = active;
      lastTime = null;
      if (!active) controls.clear();
    });

  async function reset(skin = "primary", mode = "live", data = null) {
    const proposedSim = await createWorld(basis);
    const meta = await identity(basis, proposedSim);
    let rows = null;
    try {
      if (data !== null) rows = parseInputs(data, meta.inputHeader);
      expect("input.source", ["live", "demo", "replay"].includes(mode)
        && ((mode === "live") === (rows === null)), "valid source and input", mode);
    } catch (error) {
      proposedSim.world.free();
      throw error;
    }
    if (view) view.dispose();
    if (sim) sim.world.free();
    sim = proposedSim;
    view = await createView(sim, basis, canvas, skin);
    variant = skin;
    runIdentity = meta;
    track = recorder(sim, basis, meta, variant, skinHashes[skin]);
    source = mode;
    replay = rows;
    takeover = false;
    acc = 0;
    lastTime = null;
    frames = 0;
    debtYields = 0;
    controls.clear();
    foreground = manualClock || (!document.hidden && document.hasFocus());
    view.render(sim.previous, sim.current, 1);
  }

  function nextInput() {
    if (takeover) {
      takeover = false;
      source = "live";
      replay = null;
      return [controls.read(), "live"];
    }
    if (source === "live") return [controls.read(), null];
    if (sim.tick < replay.length) return [replay[sim.tick], null];
    if (source === "replay") return [null, null];
    return [NEUTRAL, null];
  }

  function nextTick() {
    const [input, control] = nextInput();
    if (!input) return false;
    const emitted = update(sim, input);
    track.append(input, emitted, control);
    view.receive(emitted);
    return true;
  }

  function frame(now, budget = 9) {
    frames++;
    if (foreground && lastTime !== null) acc += Math.max(0, (now - lastTime) / 1000);
    lastTime = foreground ? now : null;
    const start = performance.now();
    while (foreground && acc >= step) {
      if (!nextTick()) break;
      acc -= step;
      if (performance.now() - start >= budget) {
        debtYields++;
        break;
      }
    }
    const alpha = sim.tick ? (acc % step) / step : 1;
    view.render(sim.previous, sim.current, alpha);
    return sim.tick;
  }

  await reset();
  if (manualClock) {
    window.implement = {
      reset,
      startDemo(input) { return reset(variant, "demo", input); },
      runTicks(count, draw = true) {
        for (let i = 0; i < count && nextTick(); i++) {}
        if (draw) view.render(sim.previous, sim.current, 1);
        return sim.tick;
      },
      frame,
      async seek(tick, inputText, skin = variant) {
        await reset(skin, "replay", inputText);
        expect("seek.tick", Number.isInteger(tick) && tick >= 0 && tick <= replay.length,
          [0, replay.length], tick);
        for (let i = 0; i < tick; i++) nextTick();
        view.render(sim.previous, sim.current, 1);
      },
      get state() { return { sim, view, basis }; },
      inputHeader() { return runIdentity.inputHeader; },
      report(inputShaOverride = null) { return track.output(view, { frames, debt_yields: debtYields, accrued: acc }, inputShaOverride); },
      capture() { return canvas.toDataURL("image/png").split(",")[1]; }
    };
  } else {
    function loop(now) {
      frame(now);
      requestAnimationFrame(loop);
    }
    requestAnimationFrame(loop);
  }
  document.documentElement.dataset.ready = "yes";
}

start().catch(error => {
  const target = document.querySelector("#error");
  target.textContent = error.message;
  target.hidden = false;
  document.documentElement.dataset.ready = "error";
  console.error(error);
});
