// Each voice uses a fixed noise buffer and event-derived tuning. Live and
// offline contexts use identical source graphs and 60 Hz event timestamps.
import {xorshift32} from './sim.js';
const params={
  shot:[280,7000,.085,.14], hit:[125,2600,.09,.13], break:[83,1700,.25,.48],
  swing:[90,3300,.16,.16], gain:[710,2400,.20,.21], fall:[61,1100,.32,.38],
  boss:[45,720,.55,.44], cta:[220,1400,.5,.22], step:[106,800,.095,.12]
};
function voice(kind) {
  if (/break|destroy/.test(kind)) return 'break';
  if (/pickup|rescue|upgrade|node|collect/.test(kind)) return 'gain';
  if (/shot|fire/.test(kind)) return 'shot';
  if (/hit|damage/.test(kind)) return 'hit';
  if (/down|wipe|kill/.test(kind)) return 'fall';
  if (/boss/.test(kind)) return 'boss';
  if (/swing|arc/.test(kind)) return 'swing';
  if (kind==='cta') return 'cta';
  return 'step';
}
const rate=48000,variants=4;
const bassline=[55,55,65.406,48.999,55,73.416,65.406,48.999];
function compressor(ctx) {
  const master=ctx.createDynamicsCompressor();
  master.threshold.value=-16;master.ratio.value=5;master.connect(ctx.destination);
  return master;
}
// Accumulate layers in a fixed order. Scheduling several oscillators into the
// same OfflineAudioContext summing junction can vary the final float by an ULP.
function addTone(samples,start,hz,end,seconds,level,triangle=false) {
  const count=Math.floor(seconds*rate),attack=Math.floor(.008*rate);
  const pitchStep=Math.pow(end/hz,1/count),release=Math.pow(.0001/level,1/(count-attack));
  let phase=0,env=level;
  for(let i=0;i<count;i++){
    const wave=triangle ? 1-4*Math.abs(phase-.5) : Math.sin(phase*2*Math.PI);
    const gain=i<attack?level*i/attack:env;
    samples[start+i]+=gain*wave;
    if(i>=attack)env*=release;
    phase+=hz/rate;phase-=Math.floor(phase);hz*=pitchStep;
  }
}
function makeBank(seed) {
  const bank=new Map();
  for(const [name,[pitch,cut,seconds,amp]] of Object.entries(params)){
    const count=Math.ceil(seconds*rate);
    for(let variant=0;variant<variants;variant++){
      const pcm=new Float32Array(count+1),jitter=.88+.08*variant;
      addTone(pcm,0,pitch*jitter,name==='gain'?pitch*1.75:pitch*.43,seconds,amp);
      let rng=xorshift32((seed||1)^(variant+1)*3853),filtered=0;
      let cutoff=cut*jitter,noiseAmp=amp*(name==='gain'?.12:.84);
      const sweep=Math.pow(190/cutoff,1/count),decay=Math.pow(.0001/noiseAmp,1/count);
      for(let i=0;i<count;i++){
        rng=xorshift32(rng);
        const alpha=1-Math.exp(-2*Math.PI*cutoff/rate);
        filtered+=alpha*(rng/2147483648-1-filtered);
        pcm[i]+=filtered*noiseAmp;
        cutoff*=sweep;noiseAmp*=decay;
      }
      bank.set(name+variant,pcm);
    }
  }
  for(let i=0;i<8;i++){
    const pcm=new Float32Array(Math.ceil(.31*rate)),bass=bassline[i];
    addTone(pcm,0,bass*2,bass,.29,.16,true);
    if(i%2===0)addTone(pcm,0,95,36,.14,.24);
    if(i%4===3)addTone(pcm,Math.round(.09*rate),bass*8,bass*6,.21,.09,true);
    bank.set('beat'+i,pcm);
  }
  return bank;
}
function emitter(seed,play) {
  let lastTick=-1;
  const heard=new Set();
  return (event)=>{
    if(lastTick!==event.tick){heard.clear();lastTick=event.tick;}
    const id=voice(event.kind);
    if(heard.has(id))return;
    heard.add(id);
    const salt=xorshift32((Math.imul(event.tick+5,2654435761)^seed)>>>0);
    const pan=Number.isFinite(event.x)?Math.tanh(event.x/4)*.7:((salt>>>9)%21-10)*.047;
    play(id+(salt%variants),pan,event.tick);
  };
}
export function liveAudio(seed) {
  const ctx=new AudioContext(),master=compressor(ctx),clips=new Map();
  for(const [key,pcm] of makeBank(seed)){
    const buf=ctx.createBuffer(1,pcm.length,rate);buf.copyToChannel(pcm,0);clips.set(key,buf);
  }
  function play(key,pan) {
    const src=ctx.createBufferSource(),p=ctx.createStereoPanner();
    src.buffer=clips.get(key);p.pan.value=pan;src.connect(p).connect(master);
    src.onended=()=>{src.disconnect();p.disconnect();};src.start();
  }
  const emit=emitter(seed,play);
  return {state:()=>ctx.state,unlock:()=>ctx.resume(),suspend:()=>ctx.suspend(),tick(tick,events){
    if(ctx.state!=='running')return;
    if(tick%24===1)play('beat'+(Math.floor(tick/24)%8),0);
    for(const event of events)emit(event);
  }};
}
export async function offlineWav(events,seconds,seed) {
  const frames=Math.round(seconds*rate);
  if(!(frames>0&&frames<=rate*300))throw RangeError('audio duration out of range');
  const bank=makeBank(seed),ctx=new OfflineAudioContext(2,frames,rate);
  const stereo=ctx.createBuffer(2,frames,rate),left=stereo.getChannelData(0),right=stereo.getChannelData(1);
  function play(key,pan,tick){
    const wave=bank.get(key),start=Math.max(0,tick-1)*800;
    const end=Math.min(wave.length,frames-start),angle=(pan+1)*Math.PI/4;
    const l=Math.cos(angle),r=Math.sin(angle);
    for(let i=0;i<end;i++){left[start+i]+=wave[i]*l;right[start+i]+=wave[i]*r;}
  }
  for(let i=0;i*19200<frames;i++)play('beat'+(i%8),0,i*24+1);
  const emit=emitter(seed,play);for(const event of events)emit(event);
  const src=ctx.createBufferSource();src.buffer=stereo;src.connect(compressor(ctx));src.start();
  const buf=await ctx.startRendering(), bytes=new Uint8Array(44+frames*4),v=new DataView(bytes.buffer);
  const str=(at,s)=>bytes.set(new TextEncoder().encode(s),at);
  str(0,'RIFF');v.setUint32(4,bytes.length-8,true);str(8,'WAVEfmt ');
  v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);
  v.setUint32(24,rate,true);v.setUint32(28,rate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);
  str(36,'data');v.setUint32(40,frames*4,true);
  for(let c=0;c<2;c++){const s=buf.getChannelData(c);
    for(let i=0;i<frames;i++) v.setInt16(44+4*i+c*2,Math.round(Math.max(-1,Math.min(1,s[i]))*32767),true);
  }
  const chunks=[];
  for(let i=0;i<bytes.length;i+=24576) chunks.push(btoa(String.fromCharCode(...bytes.subarray(i,i+24576))));
  return chunks.join('');
}
