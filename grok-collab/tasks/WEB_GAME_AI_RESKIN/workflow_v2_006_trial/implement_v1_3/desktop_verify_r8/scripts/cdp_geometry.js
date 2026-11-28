(function(){
  var c = document.querySelector("#game");
  var rect = null;
  var canvas = null;
  if (c) {
    var r = c.getBoundingClientRect();
    rect = {left:r.left, top:r.top, right:r.right, bottom:r.bottom, width:r.width, height:r.height, x:r.x, y:r.y};
    canvas = {width:c.width, height:c.height, clientWidth:c.clientWidth, clientHeight:c.clientHeight};
  }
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
    cssRect: rect,
    canvas: canvas,
    devicePixelRatio: null,
    innerWidth: null,
    innerHeight: null,
    scrollX: null,
    scrollY: null,
    visualViewport: vv,
    hasFocus: null,
    hidden: null,
    ready: "",
    url: "",
    title: ""
  };
  try { out.devicePixelRatio = window.devicePixelRatio; } catch (e) {}
  try { out.innerWidth = window.innerWidth; out.innerHeight = window.innerHeight; } catch (e) {}
  try { out.scrollX = window.scrollX; out.scrollY = window.scrollY; } catch (e) {}
  try { out.hasFocus = document.hasFocus(); } catch (e) {}
  try { out.hidden = document.hidden; } catch (e) {}
  try { out.ready = (document.documentElement && document.documentElement.dataset) ? (document.documentElement.dataset.ready || "") : ""; } catch (e) {}
  try { out.url = location.href; } catch (e) {}
  try { out.title = document.title; } catch (e) {}
  return JSON.stringify(out);
})()
