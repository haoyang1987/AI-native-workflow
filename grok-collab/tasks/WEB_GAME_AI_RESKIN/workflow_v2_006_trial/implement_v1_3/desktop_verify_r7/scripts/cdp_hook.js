(function(){
  if (window.__r7Hooked) return "already";
  window.__r7Hooked = true;
  window.__r7Events = [];
  function rec(obj, ev){
    obj.t = Date.now();
    try { obj.iso = new Date().toISOString(); } catch (e) { obj.iso = ""; }
    try { obj.hasFocus = document.hasFocus(); } catch (e) { obj.hasFocus = null; }
    try { obj.hidden = document.hidden; } catch (e) { obj.hidden = null; }
    try { obj.ready = (document.documentElement && document.documentElement.dataset) ? (document.documentElement.dataset.ready || "") : ""; } catch (e) { obj.ready = ""; }
    if (ev) {
      try {
        var tgt = ev.target;
        obj.targetId = (tgt && tgt.id) ? String(tgt.id) : "";
        obj.targetTag = (tgt && tgt.tagName) ? String(tgt.tagName) : "";
      } catch (e) {
        obj.targetId = "";
        obj.targetTag = "";
      }
      try { if ("clientX" in ev) { obj.clientX = ev.clientX; obj.clientY = ev.clientY; } } catch (e) {}
      try { if ("button" in ev) { obj.button = ev.button; } } catch (e) {}
      try { if ("buttons" in ev) { obj.buttons = ev.buttons; } } catch (e) {}
      try { if ("pointerId" in ev) { obj.pointerId = ev.pointerId; } } catch (e) {}
      try { if ("pointerType" in ev) { obj.pointerType = ev.pointerType; } } catch (e) {}
      try { if ("key" in ev) { obj.key = ev.key; } } catch (e) {}
      try { if ("code" in ev) { obj.code = ev.code; } } catch (e) {}
      try { if ("keyCode" in ev) { obj.keyCode = ev.keyCode; } } catch (e) {}
      try {
        if (ev.touches && ev.touches.length) {
          obj.touch0X = ev.touches[0].clientX;
          obj.touch0Y = ev.touches[0].clientY;
        } else if (ev.changedTouches && ev.changedTouches.length) {
          obj.touch0X = ev.changedTouches[0].clientX;
          obj.touch0Y = ev.changedTouches[0].clientY;
        }
      } catch (e) {}
    }
    window.__r7Events.push(obj);
    if (window.__r7Events.length > 800) window.__r7Events.splice(0, window.__r7Events.length - 800);
  }
  var ptrTypes = ["pointerdown","pointerup","mousedown","mouseup","touchstart","touchend"];
  var keyTypes = ["keydown","keyup"];
  function hookTarget(target, prefix){
    if (!target) return;
    var flag = "__r7Hook_" + prefix;
    if (target[flag]) return;
    target[flag] = true;
    ptrTypes.forEach(function(type){
      target.addEventListener(type, function(e){ rec({type: prefix + "." + type, listener: prefix}, e); }, true);
    });
    keyTypes.forEach(function(type){
      target.addEventListener(type, function(e){ rec({type: prefix + "." + type, listener: prefix}, e); }, true);
    });
  }
  hookTarget(window, "window");
  hookTarget(document, "document");
  function hookCanvas(){
    var c = document.querySelector("#game");
    if (!c) return false;
    hookTarget(c, "game");
    return true;
  }
  hookCanvas();
  if (!document.querySelector("#game")) {
    var obs = new MutationObserver(function(){ if (hookCanvas()) try { obs.disconnect(); } catch (e) {} });
    obs.observe(document.documentElement || document, {childList:true, subtree:true});
  }
  window.addEventListener("blur", function(){ rec({type:"window.blur"}); }, true);
  window.addEventListener("focus", function(){ rec({type:"window.focus"}); }, true);
  document.addEventListener("visibilitychange", function(){
    rec({type:"visibilitychange", visibilityState: document.visibilityState});
  }, true);
  rec({type:"hook_installed"});
  return "ok";
})()
