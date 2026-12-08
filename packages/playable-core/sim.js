import {mountPhysics} from './physics.js';

export const DT=1/60;
export function xorshift32(v) {
  v ^= v << 13; v ^= v >>> 17; v ^= v << 5;
  return v >>> 0;
}
export function quantize(v) {
  return Number.isFinite(v) ? Math.max(-127,Math.min(127,Math.round(v))) : 0;
}

// Sorting dictionaries leaves ordered collections and IEEE doubles intact. Reject
// values that JSON would silently erase or coerce into a legitimate state.
export function canonical(v) {
  if (v===null || typeof v==='string' || typeof v==='boolean') return JSON.stringify(v);
  if (typeof v==='number' && Number.isFinite(v)) return JSON.stringify(v);
  if (Array.isArray(v)) return '['+v.map(canonical).join(',')+']';
  if (v && Object.getPrototypeOf(v)===Object.prototype) {
    return '{'+Object.keys(v).sort().map(k=>JSON.stringify(k)+':'+canonical(v[k])).join(',')+'}';
  }
  throw TypeError('Non-serializable simulation state');
}
export async function stateSha(value) {
  const digest=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(canonical(value)));
  return Array.from(new Uint8Array(digest),b=>b.toString(16).padStart(2,'0')).join('');
}

export function makeSim(rules,spec,seed=1,physics) {
  if (!Number.isInteger(seed) || seed<0 || seed>0xffffffff) throw RangeError('seed must be uint32');
  const state=rules.createState(spec,seed);
  state.config={project:spec.id,rules:spec.rules};
  if(spec.level) state.config.level=spec.level;
  if(spec.physics) state.config.physics=spec.physics;
  state.tick=0; state.rng=seed || 0x6d2b79f5;
  const events=[],track=[];
  const api={physics:mountPhysics(physics),
    random(){state.rng=xorshift32(state.rng);return state.rng/4294967296;},
    emit(kind,data={}){events.push({...data,tick:state.tick,kind});}
  };
  return {state,events,track,step(row,dt=DT){
    if (dt!==DT) throw RangeError('Only fixed 1/60 s steps are supported');
    row ??=rules.bot(state,spec);
    if (!Array.isArray(row) || row.length!==4 || row[0]!==state.tick+1) throw RangeError('input tick/row mismatch');
    const input=[row[0],quantize(row[1]),quantize(row[2]),Number.isInteger(row[3]) ? row[3]&255 : 0];
    track.push(input); state.tick++; rules.update(state,input,api,spec);
    return state;
  }};
}
