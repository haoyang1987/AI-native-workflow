(function(){
  var ev = window.__r7Events ? window.__r7Events.slice() : [];
  var canvasInfo = null;
  var rectInfo = null;
  try {
    var c = document.querySelector("#game");
    if (c) {
      var r = c.getBoundingClientRect();
      rectInfo = {left:r.left, top:r.top, right:r.right, bottom:r.bottom, width:r.width, height:r.height, x:r.x, y:r.y};
      canvasInfo = {width:c.width, height:c.height, clientWidth:c.clientWidth, clientHeight:c.clientHeight, left:r.left, top:r.top, right:r.right, bottom:r.bottom, cssWidth:r.width, cssHeight:r.height};
    }
  } catch (e) {}
  var vv = null;
  try {
    if (window.visualViewport) {
      vv = {
        offsetLeft: visualViewport.offsetLeft,
        offsetTop: visualViewport.offsetTop,
        pageLeft: visualViewport.pageLeft,
        pageTop: visualViewport.pageTop,
        width: visualViewport.width,
        height: visualViewport.height,
        scale: visualViewport.scale
      };
    }
  } catch (e) {}
  var out = {
    hasFocus: null,
    hidden: null,
    ready: "",
    visibilityState: "",
    url: "",
    title: "",
    hooked: !!window.__r7Hooked,
    canvas: canvasInfo,
    cssRect: rectInfo,
    devicePixelRatio: null,
    innerWidth: null,
    innerHeight: null,
    scrollX: null,
    scrollY: null,
    visualViewport: vv,
    events: ev,
    eventCount: ev.length
  };
  try { out.hasFocus = document.hasFocus(); } catch (e) {}
  try { out.hidden = document.hidden; } catch (e) {}
  try { out.ready = (document.documentElement && document.documentElement.dataset) ? (document.documentElement.dataset.ready || "") : ""; } catch (e) {}
  try { out.visibilityState = document.visibilityState; } catch (e) {}
  try { out.url = location.href; } catch (e) {}
  try { out.title = document.title; } catch (e) {}
  try { out.devicePixelRatio = window.devicePixelRatio; } catch (e) {}
  try { out.innerWidth = window.innerWidth; out.innerHeight = window.innerHeight; } catch (e) {}
  try { out.scrollX = window.scrollX; out.scrollY = window.scrollY; } catch (e) {}
  return JSON.stringify(out);
})()
