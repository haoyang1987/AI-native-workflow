// The bot receives the same public snapshot used by the renderer. Its only output
// is a movement vector and the held state of the swing control.
export class AutoBot {
  constructor() {
    this.startTick = undefined;
  }

  sample(state) {
    this.startTick ??= state.tick;
    const elapsed = state.tick - this.startTick;
    if (elapsed < 66 || state.survivor.rescued) return { x: 0, z: 0, swing: false };
    if (elapsed < 150) return { x: 0, z: 0, swing: true };
    const destination = state.cabinetBroken ? state.survivor : { x: -0.15, z: -2.50 };
    const dx = destination.x - state.hero.x, dz = destination.z - state.hero.z;
    const distance = Math.hypot(dx, dz) || 1;
    return { x: dx / distance, z: dz / distance, swing: true };
  }
}
