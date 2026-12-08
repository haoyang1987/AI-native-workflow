// Sweeps use metres in the XZ plane. Time of impact is a fraction of displacement.
export function ray(x, z, dx, dz, b) {
  let lo = 0, hi = 1, nx = 0, nz = 0;
  for (const [p, v, min, max, horizontal] of [
    [x, dx, b.minX, b.maxX, true], [z, dz, b.minZ, b.maxZ, false]
  ]) {
    if (!v) {
      if (p < min || p > max) return null;
      continue;
    }
    const a = (min - p) / v, c = (max - p) / v;
    if (Math.min(a, c) > lo) {
      lo = Math.min(a, c);
      nx = horizontal ? -Math.sign(v) : 0;
      nz = horizontal ? 0 : -Math.sign(v);
    }
    hi = Math.min(hi, Math.max(a, c));
    if (hi < lo) return null;
  }
  return {t: lo, nx, nz};
}

export function sweepAABB(x,z,dx,dz,hx,hz,b) {
  return ray(x,z,dx,dz,{minX:b.minX-hx,maxX:b.maxX+hx,minZ:b.minZ-hz,maxZ:b.maxZ+hz});
}

function earlier(a,b) { return b && (!a || b.t < a.t) ? b : a; }

// Moving point against a rounded corner of a box or endpoint of a capsule.
function disk(x,z,dx,dz,r) {
  const a=dx*dx+dz*dz, b=x*dx+z*dz, c=x*x+z*z-r*r;
  if (c <= 0) return {t:0,nx:0,nz:0};
  const disc=b*b-a*c;
  if (!a || disc<0 || b>=0) return null;
  const t=(-b-Math.sqrt(disc))/a;
  return t<=1 ? {t,nx:(x+t*dx)/r,nz:(z+t*dz)/r} : null;
}
export function sweepCircle(x,z,dx,dz,r,b) {
  if (!r) return ray(x,z,dx,dz,b);
  let hit=earlier(sweepAABB(x,z,dx,dz,r,0,b),sweepAABB(x,z,dx,dz,0,r,b));
  for (const cx of [b.minX,b.maxX]) for (const cz of [b.minZ,b.maxZ]) {
    hit=earlier(hit,disk(x-cx,z-cz,dx,dz,r));
  }
  return hit;
}

// Endpoint caps against the box, plus all box corners against the capsule body.
export function sweepCapsule(ax,az,bx,bz,dx,dz,r,box) {
  let hit=earlier(sweepCircle(ax,az,dx,dz,r,box),sweepCircle(bx,bz,dx,dz,r,box));
  const len=Math.hypot(bx-ax,bz-az);
  if (!len) return hit;
  const ux=(bx-ax)/len, uz=(bz-az)/len;
  if (ray(ax,az,bx-ax,bz-az,box)) return {t:0,nx:0,nz:0};
  for (const x of [box.minX,box.maxX]) for (const z of [box.minZ,box.maxZ]) {
    const qx=x-ax, qz=z-az;
    const p=ray(qx*ux+qz*uz,qz*ux-qx*uz,-dx*ux-dz*uz,dx*uz-dz*ux,
      {minX:0,maxX:len,minZ:-r,maxZ:r});
    if (p) hit=earlier(hit,{t:p.t,nx:-p.nx*ux+p.nz*uz,nz:-p.nx*uz-p.nz*ux});
  }
  return hit;
}

export function spring(x,v,target,k,damping,dt) {
  const velocity=(v+(target-x)*k*dt)/(1+damping*dt);
  return [x+velocity*dt,velocity];
}
export function chainBall(ball,anchor,p,dt=1/60) {
  [ball.x,ball.vx]=spring(ball.x,ball.vx,anchor.x+Math.cos(p.angle)*p.length,p.stiffness,p.damping,dt);
  [ball.z,ball.vz]=spring(ball.z,ball.vz,anchor.z+Math.sin(p.angle)*p.length,p.stiffness,p.damping,dt);
  return ball;
}
export const tier0=Object.freeze({ray,sweepCircle,sweepAABB,sweepCapsule,spring,chainBall});
export function mountPhysics(adapter=tier0) {
  for (const key of Object.keys(tier0)) if (typeof adapter[key]!=='function') throw Error('ISimPhysics missing '+key);
  return adapter;
}
