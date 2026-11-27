export interface InputFrame { moveX: number; moveZ: number; confirm: boolean }
export type BallTier = 0 | 1 | 2;
export type ShedLevel = 0 | 1 | 2;
export type EntityKind = 'ground' | 'boundary' | 'shed' | 'wall' | 'furniture' | 'skeleton' | 'hero' | 'ball';
export interface EntityRef { id: string; kind: EntityKind }
export interface VerticalBounds { bottom: number; top: number; height: number }
export interface ScaleReport {
  unitsPerMeter: number;
  tolerance: number;
  scaleMatchesTargets: boolean;
  groundColliderTop: number;
  hero: { mesh: VerticalBounds; capsule: VerticalBounds; gripAboveFeet: number };
  walls: { id: string; mesh: VerticalBounds; collider: VerticalBounds }[];
  destroyedWallCount: number;
  shed: { level: ShedLevel; mesh: VerticalBounds; footprintColliderTop: number };
  archway: VerticalBounds;
  streetHouses: VerticalBounds[];
  ball: { tier: BallTier; mesh: VerticalBounds; visualRadius: number; colliderRadius: number; colliderMassKg: number; bodyMassKg: number };
  chain: { jointLimit: number; physicsAnchorDistance: number; renderedGripDistance: number; linkCount: number };
}
export interface GameDebug {
  getScaleReport(): ScaleReport;
  setBallTier(tier: BallTier): void;
  setShedLevel(level: ShedLevel): void;
}
declare global { interface Window { __GAME_DEBUG__: GameDebug } }
