import * as THREE from 'three';

export class FollowCamera {
  readonly camera = new THREE.PerspectiveCamera(42, 9 / 16, 0.075, 100);
  private readonly focus = new THREE.Vector3();
  private readonly target = new THREE.Vector3();
  private readonly lag = new THREE.Vector3();
  private readonly offset = new THREE.Vector3(0, Math.sin(54 * Math.PI / 180), Math.cos(54 * Math.PI / 180));
  private readonly observer: ResizeObserver;
  private distance = 15.5;
  private ready = false;

  constructor(container: HTMLElement, renderer: THREE.WebGLRenderer) {
    const resize = (): void => {
      const rect = container.getBoundingClientRect();
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
      renderer.setSize(Math.max(1, Math.round(rect.width)), Math.max(1, Math.round(rect.height)), false);
      this.camera.updateProjectionMatrix();
    };
    this.observer = new ResizeObserver(resize);
    this.observer.observe(container); resize();
  }

  update(heroFeet: THREE.Vector3, ballCenter: THREE.Vector3, dt: number): void {
    this.target.lerpVectors(heroFeet, ballCenter, 0.25);
    this.target.y += 0.72; this.target.z -= 0.35;
    const camp = THREE.MathUtils.smoothstep(heroFeet.z, 0.5, 4.8);
    const desiredDistance = 14.1 + camp * 1.65;
    if (!this.ready) {
      this.focus.copy(this.target); this.distance = desiredDistance; this.ready = true;
    } else {
      this.focus.lerp(this.target, 1 - Math.exp(-9 * dt));
      this.lag.subVectors(this.focus, this.target).clampLength(0, 0.18);
      this.focus.copy(this.target).add(this.lag);
      this.distance = THREE.MathUtils.damp(this.distance, desiredDistance, 5, dt);
    }
    this.camera.position.copy(this.focus).addScaledVector(this.offset, this.distance);
    this.camera.lookAt(this.focus);
  }

  dispose(): void { this.observer.disconnect(); }
}
