import * as THREE from "three";
import { expect, readExport } from "../boot.ts";
import { hasActor, makeActor } from "./rigs.ts";
import { cssTexture, makeArt, ground, plaque, surfaceKey, upgradePad } from "./art.ts";
import { loadActorAssets } from "./k2.ts";
import { createTurnSteps } from "./steps.ts";
import { weaponEffects } from "./weaponEffects.ts";

export async function loadSkin(layout) {
  let skinModule;
  try {
    skinModule = await import("./skin.ts");
  } catch (error) {
    throw new Error("src/view/skin.ts，期望具名导出 SKIN，模块装载失败 " + error.message, { cause: error });
  }
  const skins = readExport(skinModule, "src/view/skin.ts", "SKIN");
  expect("SKIN.variants", Object.keys(skins).sort().join(",") === "alternate,primary",
    ["alternate", "primary"], Object.keys(skins));
  for (const [name, theme] of Object.entries(skins)) {
    for (const role of ["hero", "skeleton", "refugee"]) {
      const model = theme.actors?.[role]?.model;
      expect("SKIN." + name + ".actors." + role + ".model", hasActor(role, model), "registered rig", model);
    }
    const surfaces = new Set([...layout.static, ...layout.warehouse.tiers]
      .flatMap(part => part.shapes.map(shape => surfaceKey(shape.surface))));
    surfaces.add("stored-brick");
    for (const surface of surfaces) {
      const color = theme.surfaces?.[surface];
      expect("SKIN." + name + ".surfaces." + surface, typeof color === "string" && /^#[0-9a-f]{6}$/i.test(color),
        "six-digit hexadecimal color", color);
    }
  }
  return skins;
}

const pos = new THREE.Vector3(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion();
const lerp = (a, b, alpha) => a + (b - a) * alpha;

function at(frame, frameBefore, id, alpha) {
  const to = frame.poses[id];
  const from = frameBefore.poses[id] ?? to;
  return {
    ...to,
    position: to.position.map((n, i) => lerp(from.position[i], n, alpha)),
    rotation: q1.set(...from.rotation).slerp(q2.set(...to.rotation), alpha)
  };
}

function drawHUD(ctx, sim) {
  const items = [[sim.coinsCollected - sim.coinsSpent, "#efbd62", "coin"],
    [[...sim.bricks.values()].filter(b => b.location === "carried").length
      + "/" + sim.config.brick_capacities[sim.warehouseTier], "#d6a582", "brick"],
    [sim.npcs.filter(n => n.mode === "returned").length + "/" + sim.config.rooms, "#bad7b3", "person"]];
  ctx.font = "600 35px 'Segoe UI', sans-serif";
  ctx.textBaseline = "middle";
  for (const [i, [value, fill, icon]] of items.entries()) {
    const x = 46 + i * 143, y = 45;
    ctx.shadowColor = "#2933335b"; ctx.shadowBlur = 13; ctx.shadowOffsetY = 4;
    ctx.fillStyle = "#292c2de8";
    ctx.beginPath(); ctx.roundRect(x, y, 131, 58, 14); ctx.fill();
    ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
    ctx.fillStyle = fill;
    if (icon === "coin") {
      ctx.beginPath(); ctx.arc(x + 29, y + 29, 11, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = "#754f26"; ctx.lineWidth = 2;
      ctx.strokeRect(x + 25, y + 25, 8, 8);
    } else if (icon === "brick") {
      ctx.beginPath(); ctx.roundRect(x + 17, y + 21, 24, 16, 2); ctx.fill();
      ctx.strokeStyle = "#754f38"; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(x + 18, y + 28); ctx.lineTo(x + 40, y + 28); ctx.stroke();
    } else {
      ctx.beginPath(); ctx.arc(x + 28, y + 21, 6, 0, Math.PI * 2);
      ctx.roundRect(x + 19, y + 28, 18, 14, 5); ctx.fill();
    }
    ctx.fillStyle = "#fff2cf";
    ctx.fillText(String(value), x + 48, y + 30);
  }
}

export async function createView(sim, basis, canvas, variant) {
  const skin = basis.skin[variant];
  expect("SKIN." + variant, !!skin, "present variant", variant);
  const actorAssets = await loadActorAssets(skin);
  const art = makeArt(skin);
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(skin.sky);
  const cameraSpec = basis.layout.camera;
  const camera = new THREE.OrthographicCamera(-cameraSpec.width / 2, cameraSpec.width / 2,
    cameraSpec.height / 2, -cameraSpec.height / 2, 0.01, 96);
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(1080, 1920, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  canvas.width = 1080;
  canvas.height = 1920;
  const output = canvas.getContext("2d", { alpha: false });
  expect("canvas.context", !!output, "2D compositor", output);

  const light = new THREE.HemisphereLight(skin.ambient, "#826f63", 1.72);
  scene.add(light);
  const sun = new THREE.DirectionalLight(skin.sunlight, 2.52);
  sun.position.set(-8, 16, 12);
  sun.target.position.set(0, 0, -5.2);
  sun.castShadow = true;
  sun.shadow.bias = -0.00018;
  sun.shadow.normalBias = 0.016;
  sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -12, right: 12, top: 16, bottom: -16, near: 0.5, far: 57 });
  sun.shadow.camera.updateProjectionMatrix();
  scene.add(sun, sun.target);

  const links = new Map(), objects = new Map(), actors = new Map(), pads = new Map();
  const turnSteps = createTurnSteps();
  const motion = weaponEffects(scene);
  let handIK = true, lastHeroPose;
  // Keep materials and geometry owned by the view. The simulation never reads these objects.
  const metal = new THREE.MeshStandardMaterial({ color: skin.metal, roughness: 0.37, metalness: 0.52 });
  const bands = [
    new THREE.MeshStandardMaterial({ color: "#8b9794", metalness: 0.56, roughness: 0.37 }),
    new THREE.MeshStandardMaterial({ color: "#d6a270", metalness: 0.47, roughness: 0.31 })
  ];
  const ballShape = new THREE.SphereGeometry(1, 36, 24);
  const rivetShape = new THREE.IcosahedronGeometry(0.057, 1);
  const ringShape = new THREE.TorusGeometry(0.046, 0.014, 7, 18);
  const coinShape = new THREE.CylinderGeometry(0.111, 0.111, 0.035, 18);
  const coinMat = new THREE.MeshStandardMaterial({ color: "#f2c15e", roughness: 0.29, metalness: 0.44,
    emissive: "#a36e2b", emissiveIntensity: 0.30 });
  const brickGeo = art.brickGeometry(basis.scale.wall.brick);
  const brickMat = art.brick;
  const weapon = new THREE.Group();
  const bowl = new THREE.Mesh(ballShape, metal);
  bowl.castShadow = bowl.receiveShadow = true;
  weapon.add(bowl);
  for (const [i, band] of bands.entries()) {
    const trim = new THREE.Mesh(new THREE.TorusGeometry(0.972, i ? 0.018 : 0.023, 8, 36), band);
    trim.rotation.x = i ? Math.PI / 2 : Math.PI / 3;
    trim.visible = false;
    trim.userData.minTier = i + 2;
    weapon.add(trim);
  }
  for (let k = 0; k < 10; k++) {
    const angle = k * Math.PI / 5;
    const pin = new THREE.Mesh(rivetShape, bands[0]);
    pin.position.set(Math.cos(angle) * 0.935, Math.sin(angle) * 0.935, 0.10);
    pin.visible = false;
    pin.userData.minTier = 2;
    weapon.add(pin);
  }

  function add(id, ref, object) {
    object.userData.entityId = id;
    object.name = id;
    scene.add(object);
    objects.set(id, { object, ref });
    return object;
  }
  add("ball", "visual/iron-sphere", weapon);
  for (const record of sim.registry.values()) {
    if (record.role === "ball") continue;
    if (record.role === "floor") {
      add(record.id, "visual/paving", ground(skin, record.instance));
    } else if (record.instance?.shapes) {
      const group = art.shapes(record.instance);
      if (record.id === "gate") group.add(plaque(skin, record.instance.shapes.find(part => part.id === "gate/plaque")));
      add(record.id, "visual/" + record.role, group);
    } else if (record.role === "hero" || record.role === "skeleton" || record.role === "refugee") {
      const rig = makeActor(record.role, skin, basis.scale, actorAssets[record.role]);
      actors.set(record.id, rig);
      add(record.id, "visual/" + skin.actors[record.role].model, rig.root);
    } else if (record.role === "chain") {
      const ring = new THREE.Mesh(ringShape, metal);
      const { linkLength, radius } = basis.physics.chain;
      ring.scale.set(radius / 0.06, (linkLength + radius * 2) / 0.12, radius / 0.06);
      ring.rotation.y = links.size % 2 ? Math.PI / 2 : 0;
      ring.castShadow = true;
      const pivot = new THREE.Group();
      pivot.add(ring);
      links.set(record.id, add(record.id, "visual/chain-link", pivot));
    } else if (record.role === "grip") {
      const grip = new THREE.Mesh(new THREE.CylinderGeometry(0.038, 0.038, 0.154, 9), metal);
      grip.rotation.z = Math.PI / 6;
      add(record.id, "visual/grip", grip);
    } else if (record.role === "sensor" && record.instance.kind !== "unload") {
      const pad = upgradePad(record.instance, skin);
      pads.set(record.id, pad);
      add(record.id, "visual/ground-pad/" + record.instance.kind, pad.root);
    }
  }

  const carried = new THREE.Group();
  const hero = actors.get("hero").root;
  carried.name = "hero/carried-bricks";
  hero.add(carried);
  const carryCount = sim.config.visible_brick_layers_max;
  for (let i = 0; i < carryCount; i++) {
    const brick = new THREE.Mesh(brickGeo, brickMat);
    brick.castShadow = true;
    carried.add(brick);
  }

  const effects = new THREE.Group();
  const chips = new THREE.IcosahedronGeometry(0.095, 0);
  const ringGeo = new THREE.TorusGeometry(1, 0.031, 5, 40);
  const ringMat = new THREE.MeshBasicMaterial({ color: "#fee6a1", transparent: true, opacity: 0.75, depthWrite: false });
  const dustTex = cssTexture(96, 96, ctx => {
    const gradient = ctx.createRadialGradient(48, 48, 3, 48, 48, 48);
    gradient.addColorStop(0, "#fff7e5cf");
    gradient.addColorStop(0.37, "#ead8be8a");
    gradient.addColorStop(0.73, "#d2bb9e35");
    gradient.addColorStop(1, "#c2ac8d00");
    ctx.fillStyle = gradient;
    ctx.fillRect(0, 0, 96, 96);
  });
  const dustStyle = new THREE.SpriteMaterial({ map: dustTex, color: "#dac3a2", transparent: true, depthWrite: false });
  scene.add(effects);
  const fx = [];
  let previousRevision = sim.warehouseRevision;
  let draws = 0;
  let peakRenderMs = 0;

  function particle(geometry, material, start, end, seconds, delay = 0) {
    const mesh = new THREE.Mesh(geometry, material);
    mesh.position.set(...start);
    effects.add(mesh);
    const frame = sim.tick;
    fx.push({ mesh, start, end, birth: frame + delay, ttl: seconds * 60 });
    return mesh;
  }

  function receive(events) {
    turnSteps.tick(sim.previous, sim.current);
    motion.receive(sim.current, sim.previous);
    for (const { kind, detail } of events) {
      if (["wall-broken", "wall-cracked", "skeleton-defeated"].includes(kind)) {
        const p = detail.position;
        const isBone = kind === "skeleton-defeated";
        const collapse = kind === "wall-broken";
        const number = collapse ? 32 : kind === "wall-cracked" ? 10 : 18;
        for (let k = 0; k < number; k++) {
          const a = k * 2.39996;
          const spread = collapse ? 0.7 : 0;
          const reach = 0.34 + 0.075 * (k % 8) + spread;
          const start = [p[0] + spread * Math.cos(a), Math.min(2.25, p[1] + spread * (k % 5) * 0.26),
            p[2] + spread * Math.sin(a) * 0.35];
          const end = [start[0] + Math.cos(a) * reach, 0.068, start[2] + Math.sin(a) * reach];
          const d = particle(chips, isBone ? bands[1] : brickMat, start, end, 0.42 + (k % 13) * 0.023);
          d.scale.multiplyScalar((k % 5 + 3) * (collapse ? 0.35 : 0.19));
        }
        if (!isBone) {
          for (let k = 0; k < (collapse ? 9 : 4); k++) {
            const angle = k * 2.39996;
            const size = (collapse ? 0.9 : 0.49) * (1 + (k % 3) * 0.2);
            const dx = Math.cos(angle) * size, dz = Math.sin(angle) * size;
            const cloud = new THREE.Sprite(dustStyle.clone());
            const base = [p[0] + dx * 0.24, Math.max(0.16, p[1] - k * 0.025), p[2] + dz * 0.24];
            cloud.position.set(...base);
            effects.add(cloud);
            fx.push({ mesh: cloud, start: base, end: [base[0] + dx, base[1] + 0.19, base[2] + dz],
              birth: sim.tick + k % 3, ttl: collapse ? 36 : 24, dust: size });
          }
        }
      }
      if (kind === "brick-picked" || kind === "brick-unloaded" || kind === "coin-picked") {
        const to = [...detail.to];
        if (kind !== "brick-unloaded") to[1] += 0.68;
        particle(kind === "coin-picked" ? coinShape : brickGeo,
          kind === "coin-picked" ? coinMat : brickMat, detail.from, to, 0.28);
      }
      if ((kind === "ball-trade" || kind === "warehouse-trade") && ["partial", "upgraded"].includes(detail.status)) {
        const p = detail.at, up = [...p];
        up[1] += 0.018;
        const here = tupleHero();
        const coin = kind === "ball-trade";
        const count = coin ? detail.cost : detail.ids.length;
        for (let i = 0; i < count; i++) {
          const start = coin ? [here[0], here[1] + 0.95, here[2]] : [
            basis.layout.warehouse.tiers[0].origin[0], 1.26, basis.layout.warehouse.tiers[0].origin[2]
          ];
          particle(coin ? coinShape : brickGeo, coin ? coinMat : brickMat, start, up, 0.47, i * 2);
        }
        if (detail.status === "upgraded") {
          const center = detail.position ?? up;
          const ring = particle(ringGeo, ringMat, center, center, 0.67);
          ring.rotation.x = -Math.PI / 2;
          ring.userData.ring = true;
        }
      }
      if (kind === "refugee-follows" || kind === "refugee-returned") {
        const p = [...detail.position]; p[1] = 0.037;
        const ring = particle(ringGeo, ringMat, p, p, 0.56);
        ring.rotation.x = -Math.PI / 2;
        ring.userData.ring = true;
      }
    }
  }

  function tupleHero() {
    const { x, y, z } = sim.hero.body.translation();
    return [x, y, z];
  }

  function animateEffects(time) {
    for (let i = fx.length - 1; i >= 0; i--) {
      const p = fx[i], ell = (time - p.birth) / p.ttl;
      if (ell > 1) {
        effects.remove(p.mesh);
        if (p.dust) p.mesh.material.dispose();
        fx.splice(i, 1);
        continue;
      }
      p.mesh.visible = ell >= 0;
      if (ell < 0) continue;
      if (p.dust) {
        const { mesh } = p;
        const drift = 1 - (1 - ell) ** 2;
        mesh.position.set(...p.start.map((n, j) => lerp(n, p.end[j], drift)));
        mesh.scale.setScalar(p.dust * (0.31 + ell * 1.22));
        mesh.material.opacity = Math.min(0.46, ell * 4 + 0.12) * (1 - ell) ** 1.29;
        continue;
      }
      if (p.mesh.userData.ring) {
        p.mesh.scale.setScalar(0.35 + ell * 0.81);
        continue;
      }
      p.mesh.position.set(lerp(p.start[0], p.end[0], ell),
        lerp(p.start[1], p.end[1], ell) + Math.sin(ell * Math.PI) * 0.54,
        lerp(p.start[2], p.end[2], ell));
      p.mesh.rotation.set(ell * 4.1, ell * 2.2, ell * -1.2);
    }
  }

  function animateWorld(previous, current, alpha) {
    if (previousRevision !== sim.warehouseRevision) {
      previousRevision = sim.warehouseRevision;
      const old = objects.get("warehouse").object;
      scene.remove(old);
      old.traverse(object => object.geometry?.dispose());
      add("warehouse", "visual/warehouse", art.shapes(sim.registry.get("warehouse").instance));
    }
    const time = lerp(previous.tick, current.tick, alpha);
    const grip = at(current, previous, "hand", alpha).position;
    const turn = { ...current.swingDrive, ...turnSteps.sample(alpha), handIK,
      yaw: lerp(previous.swingDrive.yaw, current.swingDrive.yaw, alpha),
      extension: lerp(previous.swingDrive.extension, current.swingDrive.extension, alpha) };
    lastHeroPose = { ...turn, grip };
    for (const [id, record] of sim.registry) {
      let object = objects.get(id)?.object;
      if ((record.role === "brick" || record.role === "coin") && !object && record.active) {
        const isCoin = record.role === "coin";
        object = new THREE.Mesh(isCoin ? coinShape : brickGeo, isCoin ? coinMat : brickMat);
        object.castShadow = true;
        add(id, isCoin ? "visual/coin" : "visual/full-brick", object);
      }
      if (!object) continue;
      object.visible = record.active;
      if (!record.active || record.instance?.shapes || record.role === "sensor") continue;
      const pose = at(current, previous, id, alpha);
      object.position.set(...pose.position);
      const actor = actors.get(id);
      if (actor) {
        const heading = pose.heading;
        object.rotation.y = record.role === "hero" ? turn.yaw : Math.atan2(heading[0], heading[1]);
        actor.pose(time, pose, grip, turn);
      } else if (record.role === "coin") {
        object.rotation.set(0.16, time * 0.089, 0.24);
        object.position.y += 0.054 * Math.sin(time * 0.125 + id.length);
      } else {
        object.quaternion.copy(pose.rotation);
      }
    }
    const size = sim.config.ball_radii_m[sim.ballLevel - 1];
    weapon.scale.setScalar(size);
    for (const object of weapon.children) {
      if (object.userData.minTier) object.visible = sim.ballLevel >= object.userData.minTier;
    }
    const carriedBricks = [...sim.bricks.values()].filter(b => b.location === "carried").length;
    const [, height, depth] = sim.scale.wall.brick;
    for (const [i, brick] of carried.children.entries()) {
      brick.visible = i < carriedBricks;
      const y0 = 0.075 + 0.69 * (1 - Math.min(carriedBricks, carryCount) / carryCount);
      brick.position.set(0, y0 + (i + 0.5) * height, -0.152 - depth / 2);
    }
    const tiers = sim.warehouseTier, level = sim.ballLevel;
    const dwell = Math.round(sim.config.pad_confirmation_seconds / sim.config.fixed_dt_seconds);
    for (const [id, pad] of pads) {
      const state = sim.padState.get(id);
      const warehouse = id === "warehouse-pad";
      const pledged = [...sim.bricks.values()].filter(b => b.location === "pledged").length;
      const need = warehouse ? sim.config.warehouse_upgrade_brick_costs[tiers] - pledged : sim.config.ball_upgrade_coin_costs[level - 1];
      let hint = "";
      if (state.feedback === "short" || state.feedback === "partial") {
        const shortfall = warehouse ? need : need - (sim.coinsCollected - sim.coinsSpent);
        if (shortfall > 0) hint = "缺 " + shortfall + (warehouse ? " 砖" : " 金币");
      } else if (state.feedback === "no-space" || state.feedback === "chain-range") {
        hint = "空间不足";
      }
      pad.refresh(state.inside ? "active" : "closed", Number.isFinite(need) ? need : undefined,
        Math.min(1, state.steadyTicks / dwell), hint);
    }
    animateEffects(time);
  }

  function render(previous, current, alpha) {
    const start = performance.now();
    animateWorld(previous, current, alpha);
    const z = lerp(previous.targetZ, current.targetZ, alpha);
    const target = pos.set(0, 0, z);
    camera.position.set(cameraSpec.offset[0], cameraSpec.offset[1], target.z + cameraSpec.offset[2]);
    camera.lookAt(target);
    camera.updateMatrixWorld(true);
    motion.render(lerp(previous.tick, current.tick, alpha), weapon.position, weapon.scale.x, camera);
    renderer.render(scene, camera);
    output.drawImage(renderer.domElement, 0, 0);
    drawHUD(output, sim);
    draws++;
    peakRenderMs = Math.max(peakRenderMs, performance.now() - start);
    activeTargetZ = z;
  }

  let activeTargetZ = sim.cameraTargetZ;
  return {
    scene, renderer, camera, canvas, objects, actors, pads, carried,
    receive, render,
    setHandIK(enabled) { handIK = enabled; },
    heroPose() { return { ...lastHeroPose, ...actors.get("hero").measure?.() }; },
    sample() {
      const direction = camera.getWorldDirection(new THREE.Vector3());
      const gl = renderer.getContext(), debug = gl.getExtension("WEBGL_debug_renderer_info");
      const drawingBuffer = renderer.getDrawingBufferSize(new THREE.Vector2()).toArray();
      return {
        draws, render_peak_ms: peakRenderMs, camera_type: camera.type,
        frustum: { left: camera.left, right: camera.right, top: camera.top,
          bottom: camera.bottom, near: camera.near, far: camera.far },
        pitch_deg: Math.atan2(-direction.y, Math.hypot(direction.x, direction.z)) * 180 / Math.PI,
        position: camera.position.toArray(), target: [0, 0, activeTargetZ],
        zoom: camera.zoom, drawing_buffer: drawingBuffer, canvas: [canvas.width, canvas.height],
        renderer: debug ? gl.getParameter(debug.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER)
      };
    },
    dispose() {
      renderer.dispose();
      motion.dispose();
      dustTex.dispose();
      dustStyle.dispose();
      for (const actor of actors.values()) actor.dispose?.();
      for (const { object } of objects.values()) {
        object.traverse(o => { if (o.isMesh) o.geometry?.dispose(); });
      }
    }
  };
}
