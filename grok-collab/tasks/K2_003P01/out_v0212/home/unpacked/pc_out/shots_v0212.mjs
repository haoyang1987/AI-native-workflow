import { createRequire } from 'node:module';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { mkdirSync, writeFileSync, readFileSync } from 'node:fs';

const require = createRequire(import.meta.url);
const puppeteer = require('C:/Users/Admin/playable_k2/k2_three/node_modules/puppeteer-core');
const root = resolve(process.cwd());
const out = join(root, 'shots_v0_2_12');
mkdirSync(out, { recursive: true });
const html = join(root, 'dist', 'K2_003P01_K2B_v0.2.12.html');
const displaySource = readFileSync(join(root, 'src', 'v12', 'thief.ts'), 'utf8');
const displayRingMax = Number((displaySource.match(/ringMax:([0-9.]+)/) || [])[1] || 0);
const smokeOnly = process.env.K2B0212_SMOKE === '1';
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const logs = [];
const errors = [];
let browser = null;
let page = null;

const withTimeout = async (promise, ms, label) => {
  let timer;
  try {
    return await Promise.race([
      promise,
      new Promise((_, reject) => { timer = setTimeout(() => reject(new Error(label)), ms); })
    ]);
  } finally {
    clearTimeout(timer);
  }
};

const eventTime = (state, name) => {
  const events = (state?.events || []).filter((e) => e?.name === name);
  return events.length ? Number(events[events.length - 1].t) : null;
};

const distanceTo = (state, wolf) => wolf ? Math.hypot(
  Number(state?.hero?.x || 0) - Number(wolf.x || 0),
  Number(state?.hero?.z || 0) - Number(wolf.z || 0)
) : Infinity;

const driveWolf = (state) => {
  const wolves = state?.thieves?.wolves || [];
  return wolves
    .filter((w) => w.state === 'shoo' || w.state === 'flee' || w.display?.meatReturning || Number(w.carry || 0) > 0)
    .sort((a, b) => distanceTo(state, a) - distanceTo(state, b))[0] || wolves[0] || null;
};

async function main() {
  browser = await puppeteer.launch({
    headless: true,
    executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
    args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required']
  });
  page = await browser.newPage();
  await page.setViewport({ width: 540, height: 960, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
  page.on('pageerror', (e) => errors.push('page: ' + e.message));
  page.on('console', (m) => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
  await page.goto(pathToFileURL(html).href, { waitUntil: 'load' });
  await wait(800);

  const state = () => page.evaluate(() => window.__WOS1?.debug?.state?.() || {});
  const stats = () => page.evaluate(() => window.__WOS1?.debug?.stats?.() || {});
  const setTimeScale = (scale) => page.evaluate((n) => window.__WOS1?.debug?.setTimeScale?.(n), scale);
  const stop = () => page.evaluate(() => window.__WOS1?.debug?.stop?.());
  const waitState = async (predicate, timeout = 20000, poll = 40) => {
    const started = Date.now();
    let last = {};
    while (Date.now() - started <= timeout) {
      last = await state();
      if (predicate(last)) return last;
      await wait(poll);
    }
    throw new Error('state wait timeout: ' + JSON.stringify(last).slice(0, 1000));
  };
  const waitFrame = async (predicate, timeout = 6000, poll = 15) => {
    const started = Date.now();
    let last = null;
    while (Date.now() - started <= timeout) {
      last = await capture(true);
      if (predicate(last)) return last;
      await wait(poll);
    }
    throw new Error('frame wait timeout: ' + JSON.stringify(last).slice(0, 1400));
  };
  const moveTo = async (x, z, settle = 20) => {
    await withTimeout(
      page.evaluate(([a, b]) => window.__WOS1?.debug?.moveTo?.(a, b), [x, z]),
      20000,
      'moveTo timeout: ' + x + ',' + z
    );
    if (settle > 0) await wait(settle);
  };

  const capture = (preferReturningTarget = false) => page.evaluate((preferTarget) => {
    const w = window.__WOS1;
    const scene = w?.debug?.three?.scene;
    const camera = w?.debug?.three?.camera;
    const s = w?.debug?.state?.() || {};
    const st = w?.debug?.stats?.() || {};
    const events = s.events || [];
    const node = (name) => scene?.getObjectByName(name) || null;
    const hero = node('hero');
    const bubble = node('heroRoarBubble');
    const ripple = node('heroShooRipple');
    const fx = node('heroShooFeedback');
    const stack = node('carryStack');
    const counterPile = node('counterPile');
    const warmCircle = node('guardWarmCircle');
    const vector = (x, y, z) => new THREE.Vector3(x, y, z);
    const worldPosition = (obj) => {
      if (!obj) return null;
      const p = vector(0, 0, 0);
      obj.getWorldPosition(p);
      return { x: Number(p.x), y: Number(p.y), z: Number(p.z) };
    };
    const screenPosition = (p) => {
      if (!p || !camera) return null;
      const q = vector(p.x, p.y, p.z).project(camera);
      return { x: (q.x * .5 + .5) * window.innerWidth, y: (-q.y * .5 + .5) * window.innerHeight };
    };
    const screenBox = (obj) => {
      if (!obj || !camera) return null;
      const p = vector(0, 0, 0);
      obj.getWorldPosition(p);
      const scale = new THREE.Vector3();
      obj.getWorldScale(scale);
      const right = new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld, 0).normalize().multiplyScalar(scale.x * .5);
      const up = new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld, 1).normalize().multiplyScalar(scale.y * .5);
      const points = [
        p.clone().add(right).add(up),
        p.clone().add(right).sub(up),
        p.clone().sub(right).add(up),
        p.clone().sub(right).sub(up)
      ].map(screenPosition);
      if (points.some((x) => !x)) return null;
      const xs = points.map((x) => x.x), ys = points.map((x) => x.y);
      const left = Math.min(...xs), rightPx = Math.max(...xs), top = Math.min(...ys), bottom = Math.max(...ys);
      return { x: left, y: top, left, right: rightPx, top, bottom, width: rightPx - left, height: bottom - top };
    };
    const rgb = (ctx, x, y) => {
      try { return Array.from(ctx.getImageData(x, y, 1, 1).data); } catch { return null; }
    };
    const bubbleCanvas = bubble?.material?.map?.image;
    const bubbleCtx = bubbleCanvas?.getContext?.('2d');
    const bubbleWorld = worldPosition(bubble);
    const stackHeight = Number(stack?.userData?.height || 0);
    const counterPileCount = Number(counterPile?.userData?.n || 0);
    const counterWorld = worldPosition(counterPile);
    const tableSurfaceY = Number(counterWorld?.y ?? 1.33);
    const stackTop = hero ? hero.localToWorld(vector(-1, 1 + stackHeight, 0)) : null;
    const stackTopScreen = screenPosition(stackTop);
    const bubbleBBox = screenBox(bubble);
    const bubbleTexture = bubbleCtx ? {
      fillSample: rgb(bubbleCtx, 30, 35),
      outlineSample: rgb(bubbleCtx, 12, 54),
      textSample: rgb(bubbleCtx, 128, 54)
    } : null;
    const wolves = scene ? scene.children.filter((g) => g?.name === 'thiefWolf') : [];
    const heroState = s.hero || {};
    const wolfRows = wolves.map((g) => {
      const logicP = worldPosition(g) || { x: 0, y: 0, z: 0 };
      const p = worldPosition(g.userData?.visualRoot) || logicP;
      const hx = p.x - Number(heroState.x || 0), hz = p.z - Number(heroState.z || 0);
      const hd = Math.hypot(hx, hz) || 1;
      const forward = { x: Math.cos(g.rotation.y), z: -Math.sin(g.rotation.y) };
      const mouth = (g.userData?.meatMeshes || []).filter((m) => m?.parent && m.visible !== false);
      const bodyScale = new THREE.Vector3();
      g.userData?.body?.getWorldScale?.(bodyScale);
      const wolfBodyLen = Math.max(.01, Number(bodyScale.x || 0) * 2 || Number(g.userData?.wolfBodyLen || 0));
      return {
        state: g.userData?.state || null,
        phase: g.userData?.state || null,
        visible: g.visible !== false && !!g.parent,
        position: { x: p.x, y: p.y, z: p.z },
        logicPosition: { x: logicP.x, y: logicP.y, z: logicP.z },
        rotationY: Number(g.rotation.y || 0),
        carry: Number(g.userData?.carry || 0),
        wolfBodyLen,
        wolfBodyLenMethod: 'wolfBody.getWorldScale().x × 2（SphereGeometry 半径=1）',
        forward,
        heroToWolf: { x: hx / hd, z: hz / hd },
        heroToWolfDot: forward.x * hx / hd + forward.z * hz / hd,
        mouthMeatVisible: mouth.length > 0,
        mouthMeatCount: mouth.length,
        exclaimVisible: !!g.getObjectByName('wolfExclaim')?.visible,
        tailTucked: !!g.userData?.tailTucked,
        jump: Number(g.userData?.shooJumpUntil || 0) > Number(st.worldTime || 0),
        shooFeedbackAt: g.userData?.shooFeedbackAt ?? null,
        dropPending: Number(g.userData?.dropPending || 0),
        display: {
          exclaim: !!g.userData?.exclaim?.visible,
          jump: Number(g.userData?.shooJumpUntil || 0) > Number(st.worldTime || 0),
          tailTucked: !!g.userData?.tailTucked,
          fleeAway: !!g.userData?.fleeVisual && g.userData?.state === 'flee',
          fleeOffsetBody: Number(g.userData?.visualRoot?.position?.x || 0) / wolfBodyLen,
          meatReturning: Number(g.userData?.dropPending || 0) > 0
        }
      };
    });
    const targetRank = (g) =>
      Number(g.display?.meatReturning) * 1000 +
      (g.state === 'shoo' ? 100 : g.state === 'flee' ? 50 : 0) +
      Number(g.carry || 0);
    const target = wolfRows
      .filter((g) => g.carry > 0 || g.state === 'shoo' || g.state === 'flee')
      .sort((a, b) => {
        const distanceDelta = Math.hypot(a.position.x - heroState.x, a.position.z - heroState.z) -
          Math.hypot(b.position.x - heroState.x, b.position.z - heroState.z);
        return preferTarget ? targetRank(b) - targetRank(a) || distanceDelta : distanceDelta;
      })[0] || wolfRows[0] || null;
    const transitItems = scene ? scene.children.filter((m) => m?.name === 'transitItem' && m.visible !== false) : [];
    const flyingMeat = transitItems
      .filter((m) => Number(m.material?.color?.getHex?.() || 0) === 0x8d3f2d)
      .map((m) => {
        const p = worldPosition(m);
        return { visible: m.visible !== false, position: p, airborne: !!p && Number(p.y) > tableSurfaceY + .05, materialColor: '0x' + Number(m.material?.color?.getHex?.() || 0).toString(16) };
      });
    const et = (name) => {
      const a = events.filter((e) => e?.name === name);
      return a.length ? Number(a[a.length - 1].t) : null;
    };
    const heroRoar = et('heroRoar');
    const wolfShooed = et('wolfShooed');
    const recoveredAfterShoo = events.filter((e) => e?.name === 'meatRecovered' && wolfShooed !== null && Number(e.t) >= wolfShooed);
    const eventTimes = {
      heroRoar,
      wolfShooed,
      meatRecovered: recoveredAfterShoo.length ? Number(recoveredAfterShoo[recoveredAfterShoo.length - 1].t) : null
    };
    const ringOuter = Number(ripple?.geometry?.parameters?.outerRadius || 0);
    const lightCircleRadius = Number(warmCircle?.geometry?.parameters?.radius || 0);
    const currentRippleRadius = ripple ? ringOuter * Number(ripple.scale.x || 0) : 0;
    const targetDistance = target ? Math.hypot(target.position.x - Number(heroState.x || 0), target.position.z - Number(heroState.z || 0)) : null;
    const routeSteal = w?.config?.v12?.thief?.route?.steal;
    const fleeDisp = target && Array.isArray(routeSteal) && Number(target.wolfBodyLen) > 0
      ? Math.hypot(Number(target.position.x) - Number(routeSteal[0]), Number(target.position.z) - Number(routeSteal[1])) / Number(target.wolfBodyLen)
      : null;
    const meatHorizontalLeave = !!target && flyingMeat.some((m) => m.position &&
      Math.hypot(Number(m.position.x) - Number(target.position.x), Number(m.position.z) - Number(target.position.z)) >= .45);
    return {
      gameSec: Number(st.worldTime ?? events.at(-1)?.t ?? 0),
      timeScale: Number(st.timeScale ?? 0),
      state: {
        stage: s.stage,
        hero: s.hero,
        carry: s.carry,
        table: s.table,
        cash: s.cash,
        spent: s.spent,
        thieves: s.thieves,
        events: events.slice(-40)
      },
      eventTimes,
      eventDiffs: {
        wolfShooedMinusHeroRoar: eventTimes.heroRoar !== null && eventTimes.wolfShooed !== null ? Number((eventTimes.wolfShooed - eventTimes.heroRoar).toFixed(3)) : null,
        meatRecoveredMinusWolfShooed: eventTimes.meatRecovered !== null && eventTimes.wolfShooed !== null ? Number((eventTimes.meatRecovered - eventTimes.wolfShooed).toFixed(3)) : null
      },
      visual: {
        heroShoo: { feedback: !!fx?.visible, bubble: !!bubble?.visible, ripple: !!ripple?.visible },
        bubble: {
          visible: !!bubble?.visible,
          world: bubbleWorld,
          bbox: bubbleBBox,
          stackHeight,
          stackTopScreenY: stackTopScreen?.y ?? null,
          anchorScreenY: screenPosition(vector(bubbleWorld?.x || 0, bubbleWorld?.y || 0, bubbleWorld?.z || 0))?.y ?? null,
          aboveStack: !!bubbleWorld && !!stackTopScreen && screenPosition(vector(bubbleWorld.x, bubbleWorld.y, bubbleWorld.z)).y < stackTopScreen.y,
          depthTest: bubble?.material?.depthTest ?? null,
          depthWrite: bubble?.material?.depthWrite ?? null,
          texture: bubbleTexture
        },
        ripple: {
          visible: !!ripple?.visible,
          currentRadius: currentRippleRadius,
          innerRadius: Number(ripple?.geometry?.parameters?.innerRadius || 0),
          outerRadius: ringOuter,
          scale: Number(ripple?.scale.x || 0),
          lightCircleRadius,
          depthTest: ripple?.material?.depthTest ?? null,
          opacity: Number(ripple?.material?.opacity ?? 0)
        },
        counterPile: {
          visible: !!counterPile && counterPile.visible !== false,
          count: counterPileCount
        },
        wolves: wolfRows,
        targetWolf: target,
        fleeDisp,
        wolfBodyLen: target?.wolfBodyLen ?? null,
        wolfBodyLenMethod: target?.wolfBodyLenMethod ?? null,
        visibleWolfCount: wolfRows.filter((g) => g.visible).length,
        targetDistance,
        flyingMeat: { visible: flyingMeat.length > 0, items: flyingMeat, horizontalLeave: meatHorizontalLeave, tableSurfaceY, airborneCount: flyingMeat.filter((m) => m.airborne).length }
      }
    };
  }, preferReturningTarget);

  const C = await page.evaluate(() => window.__WOS1.config.v12);
  const P = {
    yard: [1.5, -.4],
    g2: C.stations.zones.g2_putCounter,
    g1: C.stations.zones.g1_cash,
    g3: C.stations.zones.g3_putLegs,
    raw: C.stations.zones.g4_takeRaw,
    grill: C.stations.zones.g5_putGrill,
    roast: C.stations.zones.g6_takeRoast,
    steal: C.thief.route.steal,
    wolfView: [24, -4]
  };
  const near = C.bear.positions.slice().sort((a, b) => b[0] - a[0]).slice(0, 8);
  const shooRadius = Number(C.thief.pace.shooRadius);

  async function hunt() {
    await moveTo(...P.yard);
    for (const q of near) {
      if ((await state()).carry.leg >= 12) break;
      await moveTo(q[0] + 1, q[1], 80);
    }
    await moveTo(...P.yard);
  }
  async function processLoop() {
    await moveTo(...P.g3);
    await wait(450);
    const s = await state();
    if (!s.belts?.belt1) {
      await moveTo(...P.raw);
      await wait(350);
      await moveTo(...P.grill);
      await wait(600);
      await moveTo(...P.roast);
      await wait(600);
    }
    await moveTo(...P.g2);
    await wait(800);
  }
  async function earnRound() {
    await hunt();
    await processLoop();
    await moveTo(...P.g1);
    await wait(900);
    await moveTo(...P.yard);
  }

  async function moveRelativeToWolf(distance) {
    for (let i = 0; i < 10; i++) {
      const s = await state();
      const wolf = driveWolf(s);
      if (!wolf) throw new Error('没有可用的目标狼');
      const dx = Number(s.hero.x) - Number(wolf.x);
      const dz = Number(s.hero.z) - Number(wolf.z);
      const d = Math.hypot(dx, dz) || 1;
      await moveTo(Number(wolf.x) + dx / d * distance, Number(wolf.z) + dz / d * distance, 15);
      const after = await state();
      const actual = driveWolf(after);
      if (actual && Math.abs(distanceTo(after, actual) - distance) < .45) return after;
    }
    return state();
  }

  async function moveRelativeToCarrier(distance) {
    for (let i = 0; i < 10; i++) {
      const s = await state();
      const wolf = (s.thieves?.wolves || [])
        .filter((w) => Number(w.carry || 0) > 0 && (w.state === 'in' || w.state === 'steal' || w.state === 'flee'))
        .sort((a, b) => distanceTo(s, a) - distanceTo(s, b))[0];
      if (!wolf) throw new Error('没有可用的下一只叼肉狼');
      const dx = Number(s.hero.x) - Number(wolf.x);
      const dz = Number(s.hero.z) - Number(wolf.z);
      const d = Math.hypot(dx, dz) || 1;
      await moveTo(Number(wolf.x) + dx / d * distance, Number(wolf.z) + dz / d * distance, 15);
      const after = await state();
      const actual = (after.thieves?.wolves || [])
        .filter((w) => Number(w.carry || 0) > 0 && (w.state === 'in' || w.state === 'steal' || w.state === 'flee'))
        .sort((a, b) => distanceTo(after, a) - distanceTo(after, b))[0];
      if (actual && Math.abs(distanceTo(after, actual) - distance) < .45) return after;
    }
    return state();
  }

  async function takeShot(name, label, frameOverride = null) {
    const path = join(out, name);
    await page.screenshot({ path });
    const frame = frameOverride || await capture();
    const target = frame?.visual?.targetWolf;
    const wolfBodyLen = Number(frame?.visual?.wolfBodyLen || target?.wolfBodyLen || 0);
    const routeSteal = C.thief.route.steal;
    const fleeDisp = Number.isFinite(Number(frame?.visual?.fleeDisp))
      ? Number(frame.visual.fleeDisp)
      : target && wolfBodyLen > 0
        ? Math.hypot(Number(target.position?.x || 0) - Number(routeSteal[0]), Number(target.position?.z || 0) - Number(routeSteal[1])) / wolfBodyLen
        : null;
    const meatAirborne = Number.isInteger(frame?.visual?.flyingMeat?.airborneCount)
      ? Number(frame.visual.flyingMeat.airborneCount)
      : (frame?.visual?.flyingMeat?.items || []).filter((item) => item?.airborne === true).length;
    const fiveC = /^K2B0212_05c_/.test(name);
    logs.push({
      name,
      label,
      ...frame,
      ...(fiveC ? {
        fleeDisp,
        wolfBodyLen,
        wolfBodyLenMethod: String(frame?.visual?.wolfBodyLenMethod || target?.wolfBodyLenMethod || 'wolfBody.getWorldScale().x × 2（SphereGeometry 半径=1）'),
        meatAirborne,
        redMark: !!target?.exclaimVisible
      } : {}),
      sourceDisplay: {
        ringMax: displayRingMax,
        bubbleWhiteFill: /fillStyle='#ffffff'/.test(displaySource),
        bubbleBlackOutline: /strokeStyle='#121820'/.test(displaySource)
      }
    });
    return frame;
  }

  await setTimeScale(8);
  for (let i = 0; i < 14; i++) await earnRound();
  await moveTo(...P.wolfView);
  await waitState((s) => (s.thieves?.wolves || []).some((w) => (w.state === 'in' || w.state === 'steal') && Number(w.carry || 0) > 0), 30000, 60);

  await moveRelativeToWolf(shooRadius + .55);
  await setTimeScale(.08);
  await wait(80);
  await takeShot('K2B0212_05a_approach.png', '05a 驱赶前：英雄在 4 格外，目标狼仍叼肉。');
  if (smokeOnly) return;

  await moveRelativeToWolf(shooRadius - .30);
  await waitState((s) => {
    const roar = eventTime(s, 'heroRoar'), shoo = eventTime(s, 'wolfShooed');
    return roar !== null && shoo !== null && roar === shoo;
  }, 20000, 30);
  await takeShot('K2B0212_05b_roar.png', '05b 同帧反馈：吼!、波纹、红 ! 同时可见。');

  await setTimeScale(.05);
  let shooT = eventTime(await state(), 'wolfShooed');
  const retryStartedAt = Number((await stats()).worldTime || 0);
  const retryDeadline = retryStartedAt + 900;
  const maxDriveAttempts = 5;
  let driveAttempt = 1;
  let lastWaitError = null;

  const waitForCarrier = async () => {
    const started = Date.now();
    let last = {};
    while (Date.now() - started <= 30000) {
      last = await state();
      const gameSec = Number((await stats()).worldTime || 0);
      if (gameSec > retryDeadline) break;
      const carrier = (last.thieves?.wolves || [])
        .filter((w) => Number(w.carry || 0) > 0 && (w.state === 'in' || w.state === 'steal' || w.state === 'flee'))
        .sort((a, b) => distanceTo(last, a) - distanceTo(last, b))[0];
      if (carrier) return carrier;
      await wait(40);
    }
    throw new Error('05c 未在 15 游戏分钟内等到下一只叼肉狼: ' + JSON.stringify(last).slice(0, 1000));
  };

  const frame05cSignals = (frame) => {
    const target = frame?.visual?.targetWolf;
    const wolfShooedAt = frame?.eventTimes?.wolfShooed;
    const wolfShooedDelta = wolfShooedAt !== null && wolfShooedAt !== undefined
      ? Number(frame.gameSec) - Number(wolfShooedAt)
      : null;
    const recoveredAt = frame?.eventTimes?.meatRecovered;
    const recoveredDelta = recoveredAt !== null && recoveredAt !== undefined
      ? Number(frame.gameSec) - Number(recoveredAt)
      : null;
    const justLanded = recoveredDelta !== null && recoveredDelta >= 0 && recoveredDelta <= .08;
    const flyingMeatVisible = frame?.visual?.flyingMeat?.visible === true;
      const meatAirborne = Number(frame?.visual?.flyingMeat?.airborneCount || 0);
      const redMark = !!target?.exclaimVisible;
      const fleeDisp = Number(frame?.visual?.fleeDisp || 0);
    const horizontalLeave = flyingMeatVisible && (
      frame?.visual?.flyingMeat?.horizontalLeave === true ||
      (!!target && (frame?.visual?.flyingMeat?.items || []).some((item) => item?.position &&
        Math.hypot(Number(item.position.x) - Number(target.position.x), Number(item.position.z) - Number(target.position.z)) >= .45)));
    const leaveTableVisible = !!target &&
      Math.hypot(Number(target.position?.x || 0) - Number(P.steal[0]), Number(target.position?.z || 0) - Number(P.steal[1])) >= .9;
    const dropBackFlyMid = !!target && target.visible === true &&
      target.state === 'shoo' &&
      target.display?.meatReturning === true &&
      flyingMeatVisible &&
        meatAirborne >= 1 &&
      horizontalLeave &&
        !redMark && fleeDisp >= 1 &&
        wolfShooedDelta !== null && wolfShooedDelta >= .12 && wolfShooedDelta <= .32;
    const singleLeave = !!target && target.visible === true &&
      Number(frame?.visual?.visibleWolfCount) === 1 &&
        !redMark && fleeDisp >= 1 &&
      leaveTableVisible &&
        meatAirborne >= 1 && (flyingMeatVisible || justLanded);
    const path = dropBackFlyMid ? 'dropBackFlyMid' : singleLeave ? 'singleLeave' : null;
    return {
      horizontalLeave,
      justLanded,
      landedReadable: justLanded,
      meatReadable: flyingMeatVisible || justLanded,
      fleeAway: target?.display?.fleeAway === true,
      leaveTableVisible,
      wolfAway: target?.display?.fleeAway === true || leaveTableVisible,
      onlyOneVisible: Number(frame?.visual?.visibleWolfCount) === 1,
        fleeDisp,
        meatAirborne,
        redMark,
      dropBackFlyMid,
      singleLeave,
      path,
      wolfShooedDelta
    };
  };

  const is05cFrame = (frame) => {
    const target = frame?.visual?.targetWolf;
    const signals = frame05cSignals(frame);
    return !!target &&
      target.mouthMeatVisible === false &&
      Number(target.heroToWolfDot) > 0 &&
      target.exclaimVisible === false &&
      target.tailTucked === true &&
      Number(signals.fleeDisp) >= 1 &&
      Number(signals.meatAirborne) >= 1 &&
      !!signals.path;
  };

  while (true) {
    const driveStartedAt = Number((await stats()).worldTime || 0);
    let candidate = null;
    try {
      candidate = await waitFrame(is05cFrame, 15000, 15);
    } catch (error) {
      lastWaitError = error;
    }
    if (candidate) {
      const fleeShot = await takeShot('K2B0212_05c_wolf_flee.png', '05c 飞肉已水平离狼或已落桌，且狼已离开桌角。', candidate);
      if (!is05cFrame(fleeShot)) {
        logs.pop();
        lastWaitError = new Error('05c 截图落点已离开自然取帧条件');
        continue;
      }
      const fleeLog = logs[logs.length - 1];
      const signals = frame05cSignals(fleeShot);
      fleeLog.driveAttempt = driveAttempt;
      fleeLog.waitedGameSec = Number((Number(fleeShot.gameSec) - driveStartedAt).toFixed(3));
      Object.assign(fleeLog, signals);
      fleeLog.path = signals.path;
      let previousCandidate = fleeShot;
      for (let i = 1; i <= 3; i++) {
        let candidateFrame = null;
        try {
          const previousGameSec = Number(previousCandidate?.gameSec || 0);
          candidateFrame = await waitFrame((frame) => is05cFrame(frame) && Number(frame.gameSec) >= previousGameSec + .014, 6000, 15);
        } catch (error) {
          lastWaitError = error;
          break;
        }
        await takeShot(`K2B0212_05c_cand${i}.png`, `05c 候选${i}：自然低速轮询中的逃跑中段。`, candidateFrame);
        previousCandidate = candidateFrame;
      }
      break;
    }

    const gameSec = Number((await stats()).worldTime || 0);
    if (driveAttempt >= maxDriveAttempts || gameSec >= retryDeadline) {
      throw new Error(`05c 取帧失败：已尝试 ${driveAttempt} 次驱赶，最后错误 ${String(lastWaitError?.message || lastWaitError || '未知')}`);
    }

    const previousShooT = shooT;
    await setTimeScale(8);
    await waitForCarrier();
    await setTimeScale(.05);
    await moveRelativeToCarrier(shooRadius - .30);
    await waitState((s) => {
      const roar = eventTime(s, 'heroRoar'), shoo = eventTime(s, 'wolfShooed');
      return roar !== null && shoo !== null && shoo > previousShooT && roar === shoo;
    }, 20000, 30);
    shooT = eventTime(await state(), 'wolfShooed');
    driveAttempt += 1;
  }

  await setTimeScale(1);
  await stop();
}

try {
  await main();
} catch (error) {
  errors.push(String(error?.stack || error));
  console.error(JSON.stringify({ error: String(error?.stack || error) }));
  process.exitCode = 1;
} finally {
  if (page && !smokeOnly) {
    try { await page.evaluate(() => window.__WOS1?.debug?.stop?.()); } catch {}
  }
  if (browser) {
    try { await browser.close(); } catch {}
  }
  writeFileSync(join(out, 'shots_log.json'), JSON.stringify({
    viewport: { width: 540, height: 960 },
    requestedTimeScale: { approach: .08, roar: .08, flee: .05 },
    displayRingMax,
    shots: logs,
    errors
  }, null, 2), 'utf8');
  console.log(JSON.stringify({ shots: logs.map((x) => x.name), errors, smokeOnly }));
}
