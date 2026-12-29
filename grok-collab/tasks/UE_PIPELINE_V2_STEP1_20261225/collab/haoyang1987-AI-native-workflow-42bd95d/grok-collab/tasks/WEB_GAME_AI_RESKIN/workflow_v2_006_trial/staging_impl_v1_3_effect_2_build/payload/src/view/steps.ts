const clamp = (n, lo, hi) => Math.max(lo, Math.min(hi, n));
const mix = (a, b, t) => a + (b - a) * t;

function stance(origin, yaw, side) {
  const x = side * 0.205, z = -0.072;
  return { position: [origin[0] + Math.cos(yaw) * x + Math.sin(yaw) * z,
    origin[1] + 0.129, origin[2] - Math.sin(yaw) * x + Math.cos(yaw) * z],
  yaw, planted: true };
}

export function createTurnSteps() {
  let current, previous, motion, foot = 0, age = 0, settling = 0;
  function tick(before, after) {
    const { held, speed } = after.swingDrive;
    if (!current && !held) return;
    if (!current) {
      const { position } = before.poses.hero;
      current = [-1, 1].map(side => stance(position, before.swingDrive.yaw, side));
      foot = 0;
      age = 0;
    }
    previous = current;
    if (!held) {
      settling++;
      if (settling >= 9) {
        current = previous = motion = null;
        settling = 0;
        return;
      }
    } else {
      settling = 0;
    }
    if (!motion) {
      if (!held) return;
      const length = Math.round(clamp(10 - speed * 0.32, 6, 10));
      const origin = after.poses.hero.position.map((n, i) => n + (n - before.poses.hero.position[i]) * (length + 2));
      const targetYaw = after.swingDrive.yaw + speed * (length + 2) / 60;
      motion = { length, from: current[foot], to: stance(origin, targetYaw, foot === 0 ? -1 : 1) };
    }
    age++;
    const progress = age / motion.length;
    const smooth = progress * progress * (3 - 2 * progress);
    const position = motion.from.position.map((n, i) => mix(n, motion.to.position[i], smooth));
    position[1] += Math.sin(Math.PI * progress) * (0.11 + speed * 0.004);
    current = [...previous];
    current[foot] = { position, yaw: mix(motion.from.yaw, motion.to.yaw, smooth), planted: progress === 1 };
    if (progress === 1) {
      foot = 1 - foot;
      motion = null;
      age = 0;
    }
  }

  return {
    tick,
    sample(alpha) {
      if (!current) return { feet: null, footWeight: 0 };
      const feet = current.map((next, i) => ({
        position: next.position.map((n, j) => mix(previous[i].position[j], n, alpha)),
        yaw: mix(previous[i].yaw, next.yaw, alpha),
        planted: next.planted && previous[i].planted
      }));
      return { feet, footWeight: 1 - settling / 9 };
    }
  };
}
