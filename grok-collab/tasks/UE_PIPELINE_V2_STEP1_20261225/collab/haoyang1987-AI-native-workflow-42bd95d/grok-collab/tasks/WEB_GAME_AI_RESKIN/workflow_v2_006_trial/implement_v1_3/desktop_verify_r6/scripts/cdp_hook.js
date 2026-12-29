(function(){
  if (window.__r6Hooked) return "already";
  window.__r6Hooked = true;
  window.__r6Events = [];
  function rec(obj){
    obj.t = Date.now();
    try { obj.iso = new Date().toISOString(); } catch (e) { obj.iso = ""; }
    try { obj.hasFocus = document.hasFocus(); } catch (e) { obj.hasFocus = null; }
    try { obj.hidden = document.hidden; } catch (e) { obj.hidden = null; }
    try { obj.ready = (document.documentElement && document.documentElement.dataset) ? (document.documentElement.dataset.ready || "") : ""; } catch (e) { obj.ready = ""; }
    window.__r6Events.push(obj);
    if (window.__r6Events.length > 500) window.__r6Events.splice(0, window.__r6Events.length - 500);
  }
  window.addEventListener("blur", function(){ rec({type:"window.blur"}); }, true);
  window.addEventListener("focus", function(){ rec({type:"window.focus"}); }, true);
  document.addEventListener("visibilitychange", function(){
    rec({type:"visibilitychange", visibilityState: document.visibilityState});
  }, true);
  function hookCanvas(){
    var c = document.querySelector("#game");
    if (!c) return false;
    if (c.__r6Ptr) return true;
    c.__r6Ptr = true;
    c.addEventListener("pointerdown", function(e){
      rec({type:"canvas.pointerdown", clientX:e.clientX, clientY:e.clientY, button:e.button, pointerId:e.pointerId, buttons:e.buttons});
    }, true);
    c.addEventListener("pointerup", function(e){
      rec({type:"canvas.pointerup", clientX:e.clientX, clientY:e.clientY, button:e.button, pointerId:e.pointerId, buttons:e.buttons});
    }, true);
    return true;
  }
  hookCanvas();
  if (!document.querySelector("#game")) {
    var obs = new MutationObserver(function(){ if (hookCanvas()) try { obs.disconnect(); } catch (e) {} });
    obs.observe(document.documentElement || document, {childList:true, subtree:true});
  }
  rec({type:"hook_installed"});
  return "ok";
})()
