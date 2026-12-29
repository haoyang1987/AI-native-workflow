export const INPUT_MAX = 32767;
export const NEUTRAL = Object.freeze({ x: 0, z: 0, swing: 0 });
const deviceKeys = new Set(["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "KeyW", "KeyA", "KeyS", "KeyD", "Space"]);

export function quantize(x, z, swing) {
  const scale = Math.max(1, Math.hypot(x, z));
  return { x: Math.round(x / scale * INPUT_MAX) || 0, z: Math.round(z / scale * INPUT_MAX) || 0,
    swing: swing ? 1 : 0 };
}

export function decode(input) {
  const size = Math.max(INPUT_MAX, Math.hypot(input.x, input.z));
  return { x: input.x / size, z: input.z / size, swing: input.swing === 1 };
}

export function validateInput(value, withTick = false) {
  const keys = Object.keys(value).sort().join(",");
  const magnitude = Math.hypot(value.x, value.z);
  if (keys !== (withTick ? "swing,tick,x,z" : "swing,x,z")
    || !Number.isInteger(value.x) || !Number.isInteger(value.z)
    || Math.abs(value.x) > INPUT_MAX || Math.abs(value.z) > INPUT_MAX
    || magnitude > INPUT_MAX + Math.SQRT1_2 + 1e-8
    || (value.swing !== 0 && value.swing !== 1)) {
    throw new Error("输入行越界或结构不匹配 " + JSON.stringify(value));
  }
}

export function bindControls(canvas, intent, focus) {
  const held = new Set(), steering = new Map();
  const clear = () => { held.clear(); steering.clear(); };

  const key = (event, down) => {
    if (!deviceKeys.has(event.code)) return;
    event.preventDefault();
    if (down) {
      if (!held.has(event.code)) intent();
      held.add(event.code);
    } else {
      held.delete(event.code);
    }
  };
  const downKey = event => key(event, true);
  const upKey = event => key(event, false);
  const down = event => {
    event.preventDefault();
    const size = canvas.getBoundingClientRect();
    const swing = event.button === 2 || event.clientX > size.left + size.width * 0.57;
    steering.set(event.pointerId, { x: event.clientX, y: event.clientY, dx: 0, dz: 0, swing });
    canvas.setPointerCapture(event.pointerId);
    intent();
  };
  const move = event => {
    const p = steering.get(event.pointerId);
    if (!p || p.swing) return;
    const reach = Math.max(26, canvas.clientWidth * 0.13);
    p.dx = (event.clientX - p.x) / reach;
    p.dz = (event.clientY - p.y) / reach;
  };
  const up = event => steering.delete(event.pointerId);
  const context = event => event.preventDefault();
  const hidden = () => {
    if (document.hidden) clear();
    focus(!document.hidden && document.hasFocus());
  };
  const blur = () => { clear(); focus(false); };
  const focused = () => focus(!document.hidden);

  window.addEventListener("keydown", downKey);
  window.addEventListener("keyup", upKey);
  window.addEventListener("blur", blur);
  window.addEventListener("focus", focused);
  document.addEventListener("visibilitychange", hidden);
  canvas.addEventListener("pointerdown", down);
  canvas.addEventListener("pointermove", move);
  canvas.addEventListener("pointerup", up);
  canvas.addEventListener("pointercancel", up);
  canvas.addEventListener("lostpointercapture", up);
  canvas.addEventListener("contextmenu", context);

  return {
    read() {
      const any = (...keys) => keys.some(key => held.has(key));
      let x = Number(any("KeyD", "ArrowRight")) - Number(any("KeyA", "ArrowLeft"));
      let z = Number(any("KeyS", "ArrowDown")) - Number(any("KeyW", "ArrowUp"));
      let swing = held.has("Space");
      for (const p of steering.values()) {
        if (p.swing) swing = true;
        else { x += p.dx; z += p.dz; }
      }
      return quantize(x, z, swing);
    },
    clear
  };
}
