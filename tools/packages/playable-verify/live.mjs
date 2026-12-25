// Normal rAF entry point. Capture a left-stick circular gesture, then the
// release and a right-button swing while the live WebAudio graph is unlocked.
import {resolve} from 'node:path';
import {openPage} from '../video-studio/browser.mjs';
const page=await openPage(resolve('tools/examples/006-rift-alley-rescue/dist/index.html'),
  {studio:false,width:540,height:960,seed:6006});
try{
  async function mouse(type,x,y,button,buttons){
    await page.send('Input.dispatchMouseEvent',{type,x,y,button,buttons,clickCount:type==='mousePressed'?1:0});
  }
  const waitTicks=n=>page.evaluate(`new Promise(resolve=>{const end=__STUDIO__.getMetrics().tick+${n};
    const poll=()=>__STUDIO__.getMetrics().tick>=end?resolve():requestAnimationFrame(poll);poll()})`);
  await mouse('mousePressed',120,690,'left',1);
  for(const a of [0,.31,.62,.94,1.18])await mouse('mouseMoved',120+54*Math.cos(a),690+54*Math.sin(a),'none',1);
  await waitTicks(65);await mouse('mouseReleased',145,739,'left',0);
  await waitTicks(3);
  await mouse('mousePressed',120,690,'right',2);await waitTicks(65);
  await mouse('mouseReleased',120,690,'right',0);
  await page.send('Input.dispatchKeyEvent',{type:'keyDown',key:'w',code:'KeyW'});
  await page.send('Input.dispatchKeyEvent',{type:'keyDown',key:' ',code:'Space'});
  await waitTicks(130);
  for(const [key,code] of [['w','KeyW'],[' ','Space']])await page.send('Input.dispatchKeyEvent',{type:'keyUp',key,code});
  const metrics=await page.evaluate('__STUDIO__.getMetrics()'),events=await page.evaluate('__STUDIO__.exportAudioEvents()');
  const swings=events.filter(e=>e.kind==='swing'),arcs=events.filter(e=>e.kind==='full-arc');
  const result={entry:'normal rAF',gestures:['left-stick circle','right mouse','W + Space approach and swing'],wallBreaks:events.filter(e=>e.kind==='wall-break'),metrics,swings,arcs};
  console.log(JSON.stringify(result,null,2));
  if(!metrics.manual||metrics.audioState!=='running'||!metrics.shakeFrames||!metrics.holdFrames||
     metrics.contextAttributes.preserveDrawingBuffer||swings.length<2||arcs.length<1||!result.wallBreaks.length)process.exitCode=1;
}finally{await page.close();}
