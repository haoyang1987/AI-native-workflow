import { RUNTIME_CONFIG } from "./config.ts";
import { SCALE_SPEC } from "./scale.ts";

const WORLD = 1;
const HERO = 2;
const NPC = 4;
const BALL = 8;
const LINK = 16;
const BRICK = 32;
const AREA = 64;
const groups = (own, hits) => ((own << 16) | hits) >>> 0;

export const PHYSICS_SPEC = {
  group: {
    world: groups(WORLD, HERO | NPC | BALL | LINK | BRICK),
    hero: groups(HERO, WORLD | NPC | AREA),
    npc: groups(NPC, WORLD | HERO | NPC | BALL),
    ball: groups(BALL, WORLD | NPC),
    link: groups(LINK, WORLD),
    brick: groups(BRICK, WORLD | BRICK),
    heroSensor: groups(AREA, HERO)
  },
  player: {
    radius: 0.242,
    height: SCALE_SPEC.hero.idleHeight,
    correctionGap: 0.006
  },
  npc: {
    skeleton: { radius: 0.235, height: 1.19 },
    refugee: { radius: 0.235, height: 1.22 },
    patrolSpeed: 0.72,
    followSpeed: 2.05
  },
  chain: {
    linkCount: 8,
    linkLength: RUNTIME_CONFIG.effective_chain_length_m / 8,
    endpointLimit: RUNTIME_CONFIG.effective_chain_length_m,
    radius: 0.046,
    linkMass: 0.70,
    linkFriction: 0.07,
    linkLinearDrag: 0.80,
    linkAngularDrag: 0.88,
    softCcdDistance: 0.20,
    ballLinearDrag: 0.10,
    ballAngularDrag: 0.20
  },
  grip: {
    neutral: [0.31, 1.14, 0.15],
    extended: [0.62, 1.45, 0.2976],
    spinSpeed: 11,
    acceleration: 59,
    braking: 64,
    reachOutRate: 5,
    recoverRate: 6,
    turnRate: 11,
    lead: 1.12,
    leadGain: 6.1,
    minSyncSpeed: 4.9,
    syncDistance: [0.94, 1.75],
    syncMinRate: 2.2
  },
  contact: {
    restSpeed: 0.02,
    wallHits: [2, 2, 1],
    skeletonHits: 1,
    wallRestitution: 0.17,
    ballRestitution: 0.33,
    floorFriction: 0.74,
    ballFriction: 0.44,
    floorMeasureTolerance: 0.002
  },
  seed: 60012
};
