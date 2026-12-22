export interface Box {minX:number; maxX:number; minZ:number; maxZ:number}
export interface Contact {t:number; nx:number; nz:number}
export interface Particle {x:number;z:number;vx:number;vz:number}
export interface ChainParameters {angle:number; length:number; stiffness:number; damping:number}
export interface ISimPhysics {
  ray(x:number,z:number,dx:number,dz:number,b:Box):Contact|null;
  sweepCircle(x:number,z:number,dx:number,dz:number,r:number,b:Box):Contact|null;
  sweepAABB(x:number,z:number,dx:number,dz:number,hx:number,hz:number,b:Box):Contact|null;
  sweepCapsule(ax:number,az:number,bx:number,bz:number,dx:number,dz:number,r:number,b:Box):Contact|null;
  spring(x:number,v:number,target:number,k:number,damping:number,dt:number):[number,number];
  chainBall(ball:Particle,anchor:{x:number;z:number},p:ChainParameters,dt?:number):Particle;
}
export const tier0:Readonly<ISimPhysics>;
export function mountPhysics(adapter?:ISimPhysics):ISimPhysics;
