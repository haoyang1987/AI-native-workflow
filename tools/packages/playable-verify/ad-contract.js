// Deterministic host doubles exercise readiness, visibility, and user CTA routing.
import {adBridge} from '../playable-core/adapters.js';

export function checkHosts(){
  const url='https://example.invalid/game', calls=[], states=[];
  const callbacks=new Map();
  const host={getState:()=>'loading',isViewable:()=>true,
    addEventListener:(name,cb)=>callbacks.set(name,cb),open:arg=>calls.push(arg)};
  const click=adBridge({mraid:host},s=>states.push(s));
  if(click(url)||calls.length)return false;
  callbacks.get('ready')();
  callbacks.get('viewableChange')(false);
  if(click(url))return false;
  callbacks.get('viewableChange')(true);
  callbacks.get('audioVolumeChange')(0);
  if(!click(url)||calls.pop()!==url||states.at(-1).audio!==false)return false;
  for(const [name,fixture] of [
    ['fb',{FbPlayableAd:{onCTAClick:()=>calls.push('fb')}}],
    ['ironSource',{dapi:{openStoreUrl:()=>calls.push('ironSource')}}],
    ['appLovin',{mraid:{getState:()=>'default',open:()=>calls.push('appLovin')}}]
  ])if(!adBridge(fixture,()=>{})(url)||calls.pop()!==name)return false;
  return true;
}
