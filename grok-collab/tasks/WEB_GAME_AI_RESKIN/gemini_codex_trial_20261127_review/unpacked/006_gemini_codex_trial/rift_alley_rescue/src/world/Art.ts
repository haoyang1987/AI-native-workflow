import * as THREE from 'three';

export type Point = readonly [number, number, number];
export type Finish = string | THREE.Material | THREE.Material[];
const up = new THREE.Vector3(0, 1, 0);

export function group(parent: THREE.Object3D, x = 0, y = 0, z = 0): THREE.Group {
  const result = new THREE.Group();
  result.position.set(x, y, z);
  parent.add(result);
  return result;
}

export class Art {
  private readonly geometries = new Set<THREE.BufferGeometry>();
  private readonly materials = new Set<THREE.Material>();
  private readonly textures = new Set<THREE.Texture>();
  private readonly paints = new Map<string, THREE.MeshStandardMaterial>();
  private readonly cylinders = new Map<string, THREE.CylinderGeometry>();
  private readonly cube = new THREE.BoxGeometry();
  private readonly sphere = new THREE.SphereGeometry(1, 16, 12);

  paint(color: string, metalness = 0): THREE.MeshStandardMaterial {
    const key = `${color}/${metalness}`;
    let material = this.paints.get(key);
    if (!material) {
      material = new THREE.MeshStandardMaterial({ color, metalness, roughness: metalness ? 0.39 : 0.84, flatShading: true });
      this.paints.set(key, material);
    }
    return material;
  }

  canvas(draw: (ctx: CanvasRenderingContext2D) => void): THREE.CanvasTexture {
    const canvas = document.createElement('canvas');
    canvas.width = canvas.height = 256;
    const ctx = canvas.getContext('2d');
    if (!ctx) throw new Error('无法创建场景纹理');
    draw(ctx);
    const map = new THREE.CanvasTexture(canvas);
    map.colorSpace = THREE.SRGBColorSpace;
    map.wrapS = map.wrapT = THREE.RepeatWrapping;
    map.anisotropy = 4;
    this.textures.add(map);
    return map;
  }

  mesh(parent: THREE.Object3D, geometry: THREE.BufferGeometry, finish: Finish, pos: Point, size: Point = [1, 1, 1]): THREE.Mesh {
    const material = typeof finish === 'string' ? this.paint(finish) : finish;
    const mesh = new THREE.Mesh(geometry, material);
    mesh.position.set(...pos);
    mesh.scale.set(...size);
    mesh.castShadow = mesh.receiveShadow = true;
    this.geometries.add(geometry);
    for (const item of Array.isArray(material) ? material : [material]) this.materials.add(item);
    parent.add(mesh);
    return mesh;
  }

  box(p: THREE.Object3D, pos: Point, size: Point, finish: Finish): THREE.Mesh {
    return this.mesh(p, this.cube, finish, pos, size);
  }

  oval(p: THREE.Object3D, pos: Point, radii: Point, finish: Finish): THREE.Mesh {
    return this.mesh(p, this.sphere, finish, pos, radii);
  }

  tube(p: THREE.Object3D, pos: Point, top: number, bottom: number, height: number, finish: Finish, sides = 12): THREE.Mesh {
    const key = `${top}/${bottom}/${sides}`;
    let geometry = this.cylinders.get(key);
    if (!geometry) {
      geometry = new THREE.CylinderGeometry(top, bottom, 1, sides);
      this.cylinders.set(key, geometry);
    }
    return this.mesh(p, geometry, finish, pos, [1, height, 1]);
  }

  beam(p: THREE.Object3D, from: Point, to: Point, width: number, depth: number, finish: Finish): THREE.Mesh {
    const delta = new THREE.Vector3(to[0] - from[0], to[1] - from[1], to[2] - from[2]);
    const center: Point = [(to[0] + from[0]) / 2, (to[1] + from[1]) / 2, (to[2] + from[2]) / 2];
    const mesh = this.box(p, center, [width, delta.length(), depth], finish);
    mesh.quaternion.setFromUnitVectors(up, delta.normalize());
    return mesh;
  }

  roof(p: THREE.Object3D, width: number, depth: number, top: number, rise: number, finish: Finish): void {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute([-1,0,-1, 1,0,-1, 0,1,-1, -1,0,1, 1,0,1, 0,1,1], 3));
    geo.setIndex([0,2,1, 3,4,5, 0,3,5, 0,5,2, 1,2,5, 1,5,4, 0,1,4, 0,4,3]);
    geo.computeVertexNormals();
    this.mesh(p, geo, finish, [0, top - rise, 0], [width / 2, rise, depth / 2]);
  }

  dispose(): void {
    for (const geometry of this.geometries) geometry.dispose();
    for (const material of this.materials) material.dispose();
    for (const texture of this.textures) texture.dispose();
  }
}
