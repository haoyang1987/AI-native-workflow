// Container-provided bridges. Network destinations come from deployment config.
export function adBridge(win,receipt) {
  const m=win.mraid,d=win.dapi;
  let ready=false, visible=true, audio=true;
  const sync=()=>receipt({ready,visible,audio});
  function visibility(v){visible=!!(typeof v==='object'?v.isViewable:v);sync();}
  function volume(v){audio=Number(v)>0;sync();}
  function initMraid(){
    ready=true;
    if(m.isViewable) visible=!!m.isViewable();
    m.addEventListener?.('viewableChange',visibility);
    if(String(m.getVersion?.()||'3').startsWith('3')) m.addEventListener?.('audioVolumeChange',volume);
    sync();
  }
  function initDapi(){
    ready=true;
    if(d.isViewable) visible=!!d.isViewable();
    d.addEventListener?.('adVisible',visibility);
    d.addEventListener?.('audioVolumeChange',volume);
    sync();
  }
  if(m?.getState?.()==='loading'){sync();m.addEventListener('ready',initMraid);}
  else if(m)initMraid();
  else if(d?.isReady && !d.isReady()){sync();d.addEventListener('ready',initDapi);}
  else if(d)initDapi();
  else{ready=true;sync();}
  return function cta(url) {
    if(!visible || !ready) return false;
    if(win.FbPlayableAd?.onCTAClick) win.FbPlayableAd.onCTAClick();
    else if(d?.openStoreUrl) d.openStoreUrl();
    else if(m?.open && url) m.open(url);
    else if(typeof win.install==='function') win.install();
    else if(url) win.open(url,'_blank','noopener');
    else return false;
    return true;
  };
}
