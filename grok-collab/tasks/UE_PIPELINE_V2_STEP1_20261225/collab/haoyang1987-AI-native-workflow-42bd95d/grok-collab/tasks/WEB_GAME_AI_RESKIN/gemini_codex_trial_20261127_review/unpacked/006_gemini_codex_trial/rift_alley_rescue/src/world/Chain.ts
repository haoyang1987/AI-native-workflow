import * as THREE from 'three';
import { CHAIN_EFFECTIVE_LENGTH } from '../config';
import { Art } from './Art';

export class Chain {
  readonly links: THREE.Mesh[];
  private readonly samples = Array.from({ length: 25 }, () => new THREE.Vector3());
  private readonly arc = new Float64Array(25);
  private readonly ends = Array.from({ length: 11 }, () => new THREE.Vector3());
  private readonly up = new THREE.Vector3(0, 1, 0);
  private readonly tangent = new THREE.Vector3();

  constructor(a: Art, scene: THREE.Scene) {
    const geo = new THREE.TorusGeometry(1, 0.215, 7, 18);
    this.links = Array.from({ length: 10 }, (_, i) => a.mesh(scene, geo, a.paint(i % 2 ? '#58635f' : '#76817b', 0.47), [0, 0, 0]));
  }

  update(hand: THREE.Vector3, ball: THREE.Vector3, yaw: number): void {
    const rightX = Math.cos(yaw) * 0.80;
    const rightZ = -Math.sin(yaw) * 0.80;
    const sample = (sag: number): number => {
      let length = 0;
      for (let i = 0; i < this.samples.length; i++) {
        const t = i / (this.samples.length - 1);
        const bow = 4 * t * (1 - t) * sag;
        const p = this.samples[i].lerpVectors(hand, ball, t);
        p.x += rightX * bow; p.z += rightZ * bow;
        p.y = Math.max(0.069, p.y - bow);
        if (i > 0) length += p.distanceTo(this.samples[i - 1]);
        this.arc[i] = length;
      }
      return length;
    };
    let sag = 0;
    if (hand.distanceTo(ball) < CHAIN_EFFECTIVE_LENGTH - 0.001) {
      let low = 0, high = 3.2;
      for (let i = 0; i < 9; i++) {
        const mid = (low + high) / 2;
        if (sample(mid) < CHAIN_EFFECTIVE_LENGTH) low = mid; else high = mid;
      }
      sag = (low + high) / 2;
    }
    const length = sample(sag);
    let j = 1;
    for (let i = 0; i < this.ends.length; i++) {
      const target = length * i / this.links.length;
      while (j < this.arc.length - 1 && this.arc[j] < target) j++;
      const part = (target - this.arc[j - 1]) / Math.max(1e-9, this.arc[j] - this.arc[j - 1]);
      this.ends[i].lerpVectors(this.samples[j - 1], this.samples[j], part);
    }
    this.links.forEach((link, i) => {
      const from = this.ends[i], to = this.ends[i + 1];
      this.tangent.subVectors(to, from);
      const span = this.tangent.length();
      link.position.lerpVectors(from, to, 0.5);
      link.scale.set(0.057, Math.max(0.025, span * 0.55), 0.057);
      if (span > 1e-7) link.quaternion.setFromUnitVectors(this.up, this.tangent.multiplyScalar(1 / span));
      link.rotateY(i % 2 ? 1.80 : 0.23);
    });
  }
}
