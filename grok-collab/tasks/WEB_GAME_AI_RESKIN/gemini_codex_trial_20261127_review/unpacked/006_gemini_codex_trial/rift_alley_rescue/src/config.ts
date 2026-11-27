export const FIXED_DT = 1 / 60;
export const HERO_HEIGHT = 1.97;
export const CHAIN_EFFECTIVE_LENGTH = 2.16;
export const BALL_RADII = [0.34, 0.425, 0.51] as const;
export const BALL_MASS_KG = 2.80;
export const BALL_UPGRADE_COSTS = [10, 12] as const;
export const WALL_TOP_HEIGHT = 2.40;
export const WALL_COUNT = 12;
export const SKELETON_COUNT = 6;
export const REFUGEE_COUNT = 3;
export const SHED_ROOF_BASE_TOP = 3.00;
export const SHED_ROOF_STEP = 0.42;
export const SHED_UPGRADE_COSTS = [8, 12] as const;
export const BRICK_CARRY_CAPS = [8, 12, 16] as const;
export const ARCHWAY_HEIGHT = 2.94;
export const STREET_HOUSE_HEIGHTS = [2.56, 2.74] as const;
export const HERO_SPAWN = { x: 0, z: 6.5 } as const;
export const COIN_PAD = { x: -3.4, z: 5.8, radius: 1.35 } as const;
export const BRICK_PAD = { x: 3.4, z: 5.8, radius: 1.35 } as const;
export const BASE_SAFE_ZONE = { x: 0, z: 9.2, radius: 1.8 } as const;
export const SHED_CENTER = { x: 5.9, z: 6.0 } as const;
export const ARCHWAY_CENTER = { x: 0, z: 11.4 } as const;
export const SHED_FOOTPRINT = { width: 1.66, depth: 2.76, height: 2.46 } as const;
export const HAND_GRIP = { x: 0.46, y: 1.05, z: -0.12 } as const;
export const BRICKS_PER_WALL = 3;
export const COINS_PER_SKELETON = 6;
export const WORLD_BOUNDS = { halfWidth: 13, north: -24, south: 16 } as const;
export const ROOMS = [
  { front: 0.5, back: -5.5 },
  { front: -6.0, back: -12.0 },
  { front: -12.5, back: -18.5 },
] as const;

export interface Footprint { id: string; x: number; z: number; width: number; depth: number }
export interface FurnitureSpec extends Footprint { kind: 'crate' | 'table'; height: number }

// Each front pair leaves a 2.40 m doorway. The rear of each room opens into the next threshold.
export const WALL_SPECS: readonly Footprint[] = [
  { id: 'r1-front-left', x: -2.63, z: 0.29, width: 2.86, depth: 0.42 },
  { id: 'r1-front-right', x: 2.63, z: 0.29, width: 2.86, depth: 0.42 },
  { id: 'r1-west', x: -3.85, z: -2.71, width: 0.42, depth: 5.58 },
  { id: 'r1-east', x: 3.85, z: -2.71, width: 0.42, depth: 5.58 },
  { id: 'r2-front-left', x: -2.63, z: -6.21, width: 2.86, depth: 0.42 },
  { id: 'r2-front-right', x: 2.63, z: -6.21, width: 2.86, depth: 0.42 },
  { id: 'r2-west', x: -3.85, z: -9.21, width: 0.42, depth: 5.58 },
  { id: 'r2-east', x: 3.85, z: -9.21, width: 0.42, depth: 5.58 },
  { id: 'r3-front-left', x: -2.63, z: -12.71, width: 2.86, depth: 0.42 },
  { id: 'r3-front-right', x: 2.63, z: -12.71, width: 2.86, depth: 0.42 },
  { id: 'r3-west', x: -3.85, z: -15.71, width: 0.42, depth: 5.58 },
  { id: 'r3-east', x: 3.85, z: -15.71, width: 0.42, depth: 5.58 },
];
export const FURNITURE_SPECS: readonly FurnitureSpec[] = [
  { id: 'r1-crate', kind: 'crate', x: -2.55, z: -2.65, width: 0.92, depth: 0.84, height: 0.86 },
  { id: 'r1-table', kind: 'table', x: 2.48, z: -4.3, width: 1.35, depth: 0.73, height: 0.89 },
  { id: 'r2-table', kind: 'table', x: -2.35, z: -8.75, width: 1.42, depth: 0.78, height: 0.92 },
  { id: 'r2-crate', kind: 'crate', x: 2.63, z: -10.85, width: 0.86, depth: 0.86, height: 0.94 },
  { id: 'r3-crate-a', kind: 'crate', x: -2.6, z: -15.08, width: 1.08, depth: 0.87, height: 0.88 },
  { id: 'r3-crate-b', kind: 'crate', x: 2.59, z: -14.49, width: 0.76, depth: 0.73, height: 0.78 },
  { id: 'r3-table', kind: 'table', x: 2.28, z: -17.45, width: 1.32, depth: 0.78, height: 0.90 },
];
export const SKELETONS = ROOMS.flatMap(({ front }, i) => [
  { id: `r${i + 1}-guard-a`, x: -1.28, z: front - 2.08 },
  { id: `r${i + 1}-guard-b`, x: 1.38, z: front - 3.72 },
]);
export const REFUGEES = ROOMS.map(({ back }, i) => ({ x: -1.04, z: back + 0.67, room: i }));
