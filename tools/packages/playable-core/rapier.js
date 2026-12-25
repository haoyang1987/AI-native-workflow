// Optional Tier-1 factory. The caller owns the versioned Rapier module, its
// initialized world, collider groups and world-space query implementations.
import {mountPhysics,tier0} from './physics.js';
export function mountRapier({world,queries}) {
  if (!world || typeof world.step!=='function' || typeof world.castShape!=='function') {
    throw TypeError('An initialized Rapier World is required');
  }
  return mountPhysics({...queries, spring:tier0.spring, chainBall:tier0.chainBall});
}
