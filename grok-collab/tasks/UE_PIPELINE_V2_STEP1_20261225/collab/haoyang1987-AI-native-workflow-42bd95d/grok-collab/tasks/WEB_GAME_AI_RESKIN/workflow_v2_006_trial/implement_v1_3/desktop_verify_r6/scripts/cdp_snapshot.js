(function(){
  var ev = window.__r6Events ? window.__r6Events.slice() : [];
  var canvasInfo = null;
  try {
    var c = document.querySelector("#game");
    if (c) {
      var r = c.getBoundingClientRect();
      canvasInfo = {width:c.width, height:c.height, clientWidth:c.clientWidth, clientHeight:c.clientHeight, left:r.left, top:r.top, right:r.right, bottom:r.bottom};
    }
  } catch (e) {}
  var out = {
    hasFocus: null,
    hidden: null,
    ready: "",
    visibilityState: "",
    url: "",
    title: "",
    hooked: !!window.__r6Hooked,
    canvas: canvasInfo,
    events: ev,
    eventCount: ev.length
  };
  try { out.hasFocus = document.hasFocus(); } catch (e) {}
  try { out.hidden = document.hidden; } catch (e) {}
  try { out.ready = (document.documentElement && document.documentElement.dataset) ? (document.documentElement.dataset.ready || "") : ""; } catch (e) {}
  try { out.visibilityState = document.visibilityState; } catch (e) {}
  try { out.url = location.href; } catch (e) {}
  try { out.title = document.title; } catch (e) {}
  return JSON.stringify(out);
})()
