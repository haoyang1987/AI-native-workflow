import * as THREE from "three";
import { cssTexture } from "./art.ts";

const tail = 10;

export function weaponEffects(scene) {
  const points = [];
  const geometry = new THREE.BufferGeometry();
  const positions = new THREE.BufferAttribute(new Float32Array((tail + 2) * 6), 3);
  const strength = new THREE.BufferAttribute(new Float32Array((tail + 2) * 2), 1);
  geometry.setAttribute("position", positions.setUsage(THREE.DynamicDrawUsage));
  geometry.setAttribute("strength", strength.setUsage(THREE.DynamicDrawUsage));
  const indices = [];
  for (let i = 0; i < tail + 1; i++) indices.push(i * 2, i * 2 + 1, i * 2 + 2,
    i * 2 + 1, i * 2 + 3, i * 2 + 2);
  geometry.setIndex(indices);
  const material = new THREE.ShaderMaterial({
    vertexShader: `
      attribute float strength;
      varying float alpha;
      void main() {
        alpha = strength;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: `
      varying float alpha;
      void main() {
        gl_FragColor = vec4(1.0, 0.88, 0.72, alpha);
      }
    `,
    transparent: true, depthWrite: false, side: THREE.DoubleSide
  });
  const ribbon = new THREE.Mesh(geometry, material);
  ribbon.frustumCulled = false;
  ribbon.visible = false;
  scene.add(ribbon);

  const shadowTex = cssTexture(64, 64, ctx => {
    const falloff = ctx.createRadialGradient(32, 32, 3, 32, 32, 32);
    falloff.addColorStop(0, "#000000d0");
    falloff.addColorStop(0.46, "#00000087");
    falloff.addColorStop(1, "#00000000");
    ctx.fillStyle = falloff;
    ctx.fillRect(0, 0, 64, 64);
  });
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.MeshBasicMaterial({
    map: shadowTex, transparent: true, depthWrite: false, color: "#241b15", polygonOffset: true,
    polygonOffsetFactor: -1, polygonOffsetUnits: -1
  }));
  shadow.rotation.x = -Math.PI / 2;
  shadow.renderOrder = 1;
  scene.add(shadow);

  const widthAxis = new THREE.Vector3();
  const current = new THREE.Vector3();
  const a = new THREE.Vector3(), b = new THREE.Vector3();
  return {
    receive(frame, before) {
      points.push({ tick: frame.tick, position: frame.poses.ball.position,
        speed: Math.hypot(...frame.poses.ball.position.map((value, i) => value - before.poses.ball.position[i])) * 60,
        swing: frame.swingDrive.extension });
      if (points.length > tail + 1) points.shift();
    },
    render(time, ball, radius, camera) {
      const height = Math.max(0, ball.y - radius);
      const spread = radius * (1.26 + Math.min(1.25, height) * 0.29);
      shadow.position.set(ball.x, 0.006, ball.z);
      shadow.scale.set(spread, spread * 0.84, 1);
      shadow.material.opacity = 0.62 / (1 + height * 1.65);

      const active = points.filter(point => point.tick < time && time - point.tick < tail + 1);
      const head = points.at(-1);
      ribbon.visible = active.length > 1 && !!head;
      if (!ribbon.visible) return;
      active.push({ ...head, tick: time, position: ball.toArray() });
      const towardCamera = camera.getWorldDirection(current).negate();
      let maximum = 0;
      for (const [i, point] of active.entries()) {
        const age = Math.max(0, 1 - (time - point.tick) / tail);
        const fast = Math.min(1, Math.max(0, (point.speed - 3.2) / 6));
        const opacity = age * age * fast * (0.22 + 0.21 * point.swing);
        maximum = Math.max(maximum, opacity);
        const past = active[Math.max(0, i - 1)].position, next = active[Math.min(active.length - 1, i + 1)].position;
        const span = Math.hypot(...next.map((value, j) => value - past[j]));
        const width = span > 0.92 ? 0 : radius * (0.10 + age * 0.38);
        widthAxis.fromArray(next).sub(a.fromArray(past)).cross(towardCamera).normalize().multiplyScalar(width);
        a.fromArray(point.position).add(widthAxis);
        b.fromArray(point.position).sub(widthAxis);
        positions.setXYZ(i * 2, a.x, a.y, a.z);
        positions.setXYZ(i * 2 + 1, b.x, b.y, b.z);
        strength.setX(i * 2, span > 0.92 ? 0 : opacity);
        strength.setX(i * 2 + 1, span > 0.92 ? 0 : opacity * 0.46);
      }
      geometry.setDrawRange(0, (active.length - 1) * 6);
      positions.needsUpdate = strength.needsUpdate = true;
      ribbon.visible = maximum > 0.025;
    },
    dispose() {
      geometry.dispose();
      material.dispose();
      shadowTex.dispose();
      shadow.geometry.dispose();
      shadow.material.dispose();
    }
  };
}
