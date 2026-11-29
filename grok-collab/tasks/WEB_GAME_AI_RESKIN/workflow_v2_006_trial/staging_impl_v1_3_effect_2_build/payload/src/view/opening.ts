import * as THREE from "three";

const toVector = p => new THREE.Vector3(...p);
const idOf = object => object.userData.entityId ?? (object.parent ? idOf(object.parent) : null);

function project(camera, point) {
  const image = point.clone().project(camera);
  return { x: (image.x + 1) * 540, y: (1 - image.y) * 960, inside: Math.abs(image.x) <= 1 && Math.abs(image.y) <= 1 };
}

function worldEnvelope(root) {
  const range = new THREE.Box3();
  root.traverseVisible(object => {
    if (!object.isMesh) return;
    const verts = object.geometry.getAttribute("position");
    const p = new THREE.Vector3();
    for (let i = 0; i < verts.count; i++) {
      object.getVertexPosition(i, p).applyMatrix4(object.matrixWorld);
      range.expandByPoint(p);
    }
  });
  return range;
}

function center(mesh) {
  return mesh.getWorldPosition(new THREE.Vector3());
}

function partEnvelope(root, id) {
  const range = new THREE.Box3(), point = new THREE.Vector3();
  root.traverseVisible(object => {
    const refs = object.userData.shapeRefs;
    if (!refs) return;
    const vertices = object.geometry.getAttribute("position");
    for (let i = 0; i < refs.length; i++) {
      if (refs[i] !== id) continue;
      for (let j = 0; j < 3; j++) {
        point.fromBufferAttribute(vertices, i * 3 + j).applyMatrix4(object.matrixWorld);
        range.expandByPoint(point);
      }
    }
  });
  return range;
}

function measureTube(ray, depths) {
  return depths.map(z => {
    const t = (z - ray.origin.z) / ray.direction.z;
    const p = ray.at(t, new THREE.Vector3());
    return [p.x, p.y, p.z];
  });
}

export function inspectOpening(view, sim, alpha = 1) {
  const { camera, scene, objects, actors } = view;
  const meshes = [];
  scene.traverseVisible(object => { if (object.isMesh && idOf(object)) meshes.push(object); });
  const ray = new THREE.Raycaster();

  function hitPoint(point) {
    const ndc = point.clone().project(camera);
    ray.setFromCamera(ndc, camera);
    const hit = ray.intersectObjects(meshes, false)[0];
    return {
      id: hit ? idOf(hit.object) : null,
      part: hit?.object.userData.shapeRefs?.[hit.faceIndex] ?? null,
      where: hit?.point.toArray() ?? null,
      sightline: ray.ray.clone()
    };
  }
  function pixelRay(x, y) {
    ray.setFromCamera(new THREE.Vector2(x / 540 - 1, 1 - y / 960), camera);
    const hit = ray.intersectObjects(meshes, false)[0];
    return { id: hit ? idOf(hit.object) : null, sightline: ray.ray.clone() };
  }

  const southernWall = worldEnvelope(objects.get("outer-south").object);
  const warehouse = worldEnvelope(objects.get("warehouse").object);
  const gate = worldEnvelope(objects.get("gate").object);
  const hero = worldEnvelope(objects.get("hero").object);
  const southFace = southernWall.min.z;
  const horizontal = camera.getWorldDirection(new THREE.Vector3());
  const northFace = sim.layout.aperture.north;

  const foreWall = point => {
    hitPoint(point);
    const [, y] = measureTube(ray.ray, [southFace])[0];
    return y - southernWall.max.y;
  };
  const pads = [];
  for (const pad of sim.layout.pads.filter(p => p.kind !== "unload")) {
    const root = objects.get(pad.id).object;
    const face = view.pads.get(pad.id).face;
    const envelope = worldEnvelope(root);
    const vertices = face.geometry.getAttribute("position");
    const edge = [], cropped = [], hidden = [];
    const p = new THREE.Vector3(), next = new THREE.Vector3();
    let lowestClearance = Infinity;
    for (let i = 1; i < vertices.count - 1; i++) {
      next.fromBufferAttribute(vertices, i + 1);
      p.fromBufferAttribute(vertices, i).lerp(next, 0.5).multiplyScalar(0.9985).applyMatrix4(face.matrixWorld);
      const projection = project(camera, p);
      const hit = hitPoint(p);
      if (!projection.inside) cropped.push(i);
      if (hit.id !== pad.id) hidden.push({ point: p.toArray(), hit: hit.id, where: hit.where });
      edge.push([projection.x, projection.y]);
    }
    for (const xyz of [[pad.center[0], 0.02, envelope.max.z],
      [pad.center[0], 0, envelope.max.z]]) {
      lowestClearance = Math.min(lowestClearance, foreWall(toVector(xyz)));
    }
    const graphics = [];
    for (const [part, u, v] of [["icon-center", 0, -0.14], ["label-center", 0, 0.30],
      ["label-left", -0.30, 0.30], ["label-right", 0.30, 0.30]]) {
      const point = toVector([pad.center[0] + u * pad.radius, 0.020, pad.center[2] + v * pad.radius]);
      const hit = hitPoint(point);
      graphics.push({ part, x: project(camera, point).x, y: project(camera, point).y, hit: hit.id });
    }
    pads.push({
      id: pad.id, radius: pad.radius, bounds: { min: envelope.min.toArray(), max: envelope.max.toArray() },
      edge_samples: edge.length, cropped, hidden, graphics, min_forewall_clearance: lowestClearance
    });
  }

  function visibility(part, id) {
    const { mesh = part, includes } = part;
    const best = { visible: 0, blocker: {}, gateRays: [] };
    const verts = mesh.geometry.getAttribute("position");
    const projected = [];
    const tmp = new THREE.Vector3();
    for (let i = 0; i < verts.count; i += 2) {
      if (includes && !includes(tmp.fromBufferAttribute(verts, i))) continue;
      mesh.getVertexPosition(i, tmp).applyMatrix4(mesh.matrixWorld);
      projected.push(project(camera, tmp));
    }
    const x0 = Math.min(...projected.map(p => p.x)), x1 = Math.max(...projected.map(p => p.x));
    const y0 = Math.min(...projected.map(p => p.y)), y1 = Math.max(...projected.map(p => p.y));
    const at = includes ? { x: (x0 + x1) / 2, y: (y0 + y1) / 2 } : project(camera, center(mesh));
    for (let j = 1; j < 6; j++) {
      for (let i = 1; i < 6; i++) {
        const x = x0 + (x1 - x0) * i / 6, y = y0 + (y1 - y0) * j / 6;
        const { id: hit, sightline } = pixelRay(x, y);
        const gateRay = measureTube(sightline, [0.25, sim.layout.aperture.south, northFace]);
        const [gx, gy] = gateRay[0];
        if (hit === id && Math.abs(gx) < sim.scale.gate.clearWidth / 2 && gy > 0 && gy < sim.scale.gate.clearHeight) {
          best.visible++;
          best.gateRays.push(gateRay);
        } else {
          best.blocker[hit ?? "void"] = (best.blocker[hit ?? "void"] ?? 0) + 1;
        }
      }
    }
    return { ...best, projection: at, screen_bounds: { x0, x1, y0, y1 } };
  }

  const people = [];
  for (const id of ["A-skeleton-1", "A-refugee"]) {
    const actor = actors.get(id);
    const envelope = worldEnvelope(actor.root);
    const record = sim.registry.get(id), col = record.colliders[0].collider;
    const parts = {};
    for (const [name, mesh] of Object.entries(actor.parts)) {
      if (Array.isArray(mesh)) continue;
      parts[name] = visibility(mesh, id);
    }
    const fingers = actor.parts.fingers;
    if (fingers) {
      const finger = fingers[0];
      const range = worldEnvelope(finger);
      const tip = center(finger);
      tip.y = range.max.y;
      const hit = hitPoint(tip.clone().add(new THREE.Vector3(0, -0.001, 0.0003)));
      const projected = measureTube(hit.sightline, [0.25, sim.layout.aperture.south, northFace]);
      parts.fingertip = { tip: tip.toArray(), projection: project(camera, tip), hit: hit.id, gate_ray: projected };
    }
    people.push({
      id, bounds: { min: envelope.min.toArray(), max: envelope.max.toArray() },
      collision_south: col.translation().z + col.shape.radius,
      sightlines: parts
    });
  }
  const crack = [[-1.405, 1.59], [-0.63, 1.04], [0.18, 1.035], [1.40, 1.61], [0.93, 1.119]].map(([x, q]) => {
    const z = sim.layout.aperture.south;
    const found = hitPoint(toVector([x, q + z * sim.layout.aperture.rise, z]));
    return { x, q, hit: found.id, part: found.part, where: found.where,
      sightline: measureTube(found.sightline, [0.25, z, northFace]) };
  });
  const gatePlinth = hitPoint(toVector([-1.65, 0.075, 0.331]));
  const gatePlaque = hitPoint(toVector([0, 2.665, 0.485]));
  const beam = partEnvelope(objects.get("gate").object, "gate/beam");
  const upper = sim.layout.aperture.outline.find(([x]) => x === 1.19)[1];
  const probeX = sim.registry.get("A-front").instance.ties.period / 2;
  const upperEdge = [upper - 0.002, upper + 0.001].map(q => {
    const z = sim.layout.aperture.south;
    const hit = hitPoint(toVector([probeX, q + z * sim.layout.aperture.rise, z]));
    const path = measureTube(hit.sightline, [beam.max.z, z, northFace]);
    return { q, hit: hit.id, piece: hit.part, path, beam_clearance: beam.min.y - path[0][1] };
  });
  const warehouseFeet = [warehouse.min.x + 0.182, warehouse.max.x - 0.162].map(x => {
    const p = toVector([x, 0.012, warehouse.max.z]);
    const hit = hitPoint(p);
    return { point: p.toArray(), hit: hit.id, where: hit.where, clearance: foreWall(p) };
  });
  const asset = id => {
    const group = objects.get(id).object, bounds = worldEnvelope(group);
    const screen = [new THREE.Vector3(bounds.min.x, bounds.max.y, bounds.min.z),
      new THREE.Vector3(bounds.max.x, bounds.min.y, bounds.max.z)].map(p => project(camera, p));
    return { id, screen, bounds: { min: bounds.min.toArray(), max: bounds.max.toArray() } };
  };
  return {
    tick: sim.tick, render_alpha: alpha, camera: view.sample(), pads, people, crack, upper_edge: upperEdge, assets: ["hero", "hand", "ball",
      "gate", "warehouse"].map(asset),
    south_wall: { north_face: southFace, top: southernWall.max.y, direction: horizontal.toArray() },
    warehouse_clearance: {
      north_gap: warehouse.min.z - pads.find(p => p.id === "warehouse-pad").bounds.max[2],
      east_gap: pads.find(p => p.id === "warehouse-pad").bounds.min[0] - warehouse.max.x,
      feet: warehouseFeet,
      min_forewall_clearance: foreWall(new THREE.Vector3(warehouse.max.x, warehouse.min.y, warehouse.max.z)),
      hero_lower_bound: foreWall(new THREE.Vector3(hero.max.x, hero.min.y, hero.max.z))
    },
    gate: {
      west_plinth_visible: gatePlinth.id === "gate",
      plaque_visible: gatePlaque.id === "gate",
      beam_south: beam.max.z,
      beam_bottom: beam.min.y,
      bounds: { min: gate.min.toArray(), max: gate.max.toArray() }
    }
  };
}
