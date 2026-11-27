import { resolve, join } from 'node:path';
import { readFileSync, existsSync, writeFileSync, statSync, mkdirSync } from 'node:fs';
import { createHash } from 'node:crypto';

const root = resolve(process.cwd());
const out = join(root, 'shots_v0_2_11');
const cfgPath = join(root, 'src', 'config.ts');
const thiefPath = join(root, 'src', 'v12', 'thief.ts');
const scenePath = join(root, 'src', 'v12', 'scene.ts');
const logicPath = join(root, 'src', 'v12', 'logic.ts');
const htmlPath = join(root, 'dist', 'K2_003P01_K2B_v0.2.11.html');
const logPath = join(out, 'shots_log.json');
const expectedConfigSha = '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA';
const checks = [];
const failed = [];
const check = (name, ok, detail = '') => {
  checks.push({ name, ok: !!ok, detail: String(detail).slice(0, 900) });
  if (!ok) failed.push(name);
};
const read = (path) => existsSync(path) ? readFileSync(path, 'utf8') : '';
const sha256 = (path) => existsSync(path) ? createHash('sha256').update(readFileSync(path)).digest('hex').toUpperCase() : null;
const cfg = read(cfgPath);
const thief = read(thiefPath);
const scene = read(scenePath);
const logic = read(logicPath);
const html = read(htmlPath);
let log = null;
try { log = JSON.parse(readFileSync(logPath, 'utf8')); } catch {}
const shots = Array.isArray(log?.shots) ? log.shots : [];
const byName = (name) => shots.find((shot) => shot?.name === name);
const approach = byName('K2B0211_05a_approach.png');
const roar = byName('K2B0211_05b_roar.png');
const flee = byName('K2B0211_05c_wolf_flee.png');
const target = (shot) => shot?.visual?.targetWolf || null;

check('CONFIG SHA 保持锁定', sha256(cfgPath) === expectedConfigSha, sha256(cfgPath));
check('CONFIG 保留 shooRadius=4.0', /shooRadius:\s*4\.0\b/.test(cfg), 'config.ts');
check('CONFIG 未混入显示常量', !/V12SHOO_DISPLAY|ringMax:\s*6\.4|bubbleGap/.test(cfg), 'config.ts');
check('dist 存在且版本串正确', existsSync(htmlPath) && html.includes('K2_003P01_K2B v0.2.11'), htmlPath);
check('dist 内嵌 CONFIG SHA 正确', html.includes(expectedConfigSha.toLowerCase()), sha256(cfgPath));
check('thief.ts 承载显示常量', /const V12SHOO_DISPLAY:any=\{/.test(thief) && /ringMax:6\.4/.test(thief), 'thief.ts');
check('气泡白底黑描边与深色文字', /fillStyle='#ffffff'/.test(thief) && /strokeStyle='#121820'/.test(thief) && /fillStyle='#182433'/.test(thief), 'bubble texture');
check('气泡关闭深度测试并提前渲染', /depthTest:false,depthWrite:false/.test(thief) && /b\.renderOrder=101/.test(thief), 'bubble material/renderOrder');
check('气泡锚点跟随背负堆高度', /V12CarryVisual\?\.userData\?\.height/.test(thief) && /localToWorld\(new THREE\.Vector3\(-1,y,0\)\)/.test(thief), 'stackH + localToWorld');
check('波纹不透明、加粗且显示半径为 6.4', /ringOuter:\.90/.test(thief) && /rippleOpacity:1/.test(thief) && /ringMax:6\.4/.test(thief), 'ripple display constants');
check('波纹关闭深度测试', /new THREE\.MeshBasicMaterial\(\{color:0xffc02e,transparent:true,opacity:V12SHOO_DISPLAY\.rippleOpacity,depthTest:false,depthWrite:false/.test(thief), 'ripple material');
check('波纹不参与驱赶判定', !/ringMax[^\\n]*shooRadius|shooRadius[^\\n]*ringMax/.test(thief) && /v12Dist\(V12Hero\.x,V12Hero\.z,\[g\.position\.x,g\.position\.z\]\)<=Number\(p\.shooRadius/.test(thief), 'single CONFIG radius branch');
check('松口同帧清理狼嘴肉并保留回桌 transit', /function v12ThiefClearMeat/.test(thief) && /v12ThiefClearMeat\(g\);g\.userData\.mouthMeatClearedAt/.test(thief) && /v12Transit\(\[g\.position\.x,g\.position\.z\],p/.test(thief), 'wolf mouth clear');
check('runtime 日志提供嘴边肉与飞行肉证据', /mouthMeatVisible/.test(thief) && /meatReturning/.test(thief), 'snapshot fields');
check('红 !、后跳、夹尾仍保留', /wolfExclaim/.test(thief) && /shooJumpUntil/.test(thief) && /tailTucked/.test(thief), 'existing feedback');
check('低速截图接口不改默认玩法', /function v12SetTimeScale\(k:number\)\{ V12TimeScale=Math\.max\(\.05,Math\.min\(8/.test(logic), 'debug setter lower bound .05');
check('不新增 HP/伤害字等显示', !/healthBar|damageNumber|amountText/.test(thief), 'thief.ts');
check('日志存在且只含三张目标帧', !!log && shots.length === 3 && !!approach && !!roar && !!flee && shots.every((s) => /^K2B0211_05[abc]_/.test(s.name)), JSON.stringify(shots.map((s) => s.name)));
check('未重拍 01/02/03/04 回归帧', !shots.some((s) => /_0[1-4][a-z_]/.test(s.name)), JSON.stringify(shots.map((s) => s.name)));
check('截图文件均存在且非空', ['K2B0211_05a_approach.png', 'K2B0211_05b_roar.png', 'K2B0211_05c_wolf_flee.png'].every((name) => {
  const p = join(out, name);
  return existsSync(p) && statSync(p).size > 0;
}), out);
check('截图日志无脚本/浏览器错误', !!log && Array.isArray(log.errors) && log.errors.length === 0, JSON.stringify(log?.errors || []));
check('每帧日志含时间、事件差值和可见性字段', shots.every((s) =>
  Number.isFinite(Number(s.gameSec)) &&
  s.eventTimes && Object.hasOwn(s.eventTimes, 'heroRoar') && Object.hasOwn(s.eventTimes, 'wolfShooed') && Object.hasOwn(s.eventTimes, 'meatRecovered') &&
  s.eventDiffs && s.visual?.visibleWolfCount !== undefined &&
  s.visual?.targetWolf?.heroToWolfDot !== undefined &&
  s.visual?.targetWolf?.mouthMeatVisible !== undefined &&
  s.visual?.flyingMeat && s.visual?.bubble?.bbox &&
  s.visual?.bubble?.stackTopScreenY !== undefined &&
  s.visual?.ripple?.currentRadius !== undefined
), 'shots_log schema');
check('05a 英雄在 4 格外且狼叼肉', !!approach && Number(approach.visual?.targetDistance) > 4.0 && Number(target(approach)?.carry || 0) > 0 && target(approach)?.mouthMeatVisible === true, JSON.stringify({ distance: approach?.visual?.targetDistance, target: target(approach) }));
check('05a 气泡脚本记录白底黑描边来源', !!approach && approach.sourceDisplay?.bubbleWhiteFill === true && approach.sourceDisplay?.bubbleBlackOutline === true, JSON.stringify(approach?.sourceDisplay));
const roarTimesEqual = !!roar && roar.eventTimes?.heroRoar !== null && roar.eventTimes?.wolfShooed !== null && roar.eventTimes.heroRoar === roar.eventTimes.wolfShooed;
check('05b heroRoar 与 wolfShooed 同一游戏帧', roarTimesEqual, JSON.stringify(roar?.eventTimes));
check('05b 气泡、波纹、红 ! 同帧可见', !!roar && roar.visual?.heroShoo?.bubble === true && roar.visual?.heroShoo?.ripple === true && target(roar)?.exclaimVisible === true, JSON.stringify({ heroShoo: roar?.visual?.heroShoo, wolf: target(roar) }));
check('05b 气泡锚点在背负堆顶上方且深度测试关闭', !!roar && roar.visual?.bubble?.aboveStack === true && roar.visual?.bubble?.anchorScreenY < roar.visual?.bubble?.stackTopScreenY && roar.visual?.bubble?.depthTest === false, JSON.stringify(roar?.visual?.bubble));
const lightRadius = Number(roar?.visual?.ripple?.lightCircleRadius || flee?.visual?.ripple?.lightCircleRadius || 0);
const ringMax = Number(log?.displayRingMax || roar?.sourceDisplay?.ringMax || 0);
check('波纹最大半径超过光圈 1.5 倍且大于 4.8', ringMax > 4.8 && lightRadius > 0 && ringMax >= lightRadius * 1.5, JSON.stringify({ ringMax, lightRadius }));
check('05b 波纹当前显示有不透明线条', !!roar && roar.visual?.ripple?.visible === true && Number(roar.visual?.ripple?.opacity || 0) > 0 && roar.visual?.ripple?.depthTest === false, JSON.stringify(roar?.visual?.ripple));
const fleeTarget = target(flee);
const fleeGameDelta = flee && flee.eventTimes?.wolfShooed !== null ? Number(flee.gameSec) - Number(flee.eventTimes.wolfShooed) : null;
const dropBackFlyMid = !!fleeTarget && fleeTarget.state === 'shoo' && fleeTarget.display?.meatReturning === true && fleeGameDelta >= .10 && fleeGameDelta <= .25;
const justLanded = !!flee && flee.eventTimes?.meatRecovered !== null && Number(flee.gameSec) - Number(flee.eventTimes.meatRecovered) <= .08;
check('05c 狼嘴无肉且朝背离英雄方向', !!fleeTarget && fleeTarget.mouthMeatVisible === false && Number(fleeTarget.heroToWolfDot) > 0, JSON.stringify(fleeTarget));
check('05c 回桌肉在空中或刚落桌', !!flee && (flee.visual?.flyingMeat?.visible === true || justLanded), JSON.stringify({ flyingMeat: flee?.visual?.flyingMeat, justLanded, delta: fleeGameDelta }));
const stealM = cfg.match(/steal:\s*Object\.freeze\(\[\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\]\)/); const fleeDisp = (!!fleeTarget && !!stealM) ? Math.hypot(Number(fleeTarget.position?.x) - Number(stealM[1]), Number(fleeTarget.position?.z) - Number(stealM[2])) : 0; const singleLeave = !!flee && Number(flee.visual?.visibleWolfCount) === 1 && fleeTarget?.visible === true && fleeDisp >= 0.9 && flee.leaveTableVisible === true; check('05c dropBackFly 中段，或 单狼+目标狼位移≥0.9+离桌可见（二选一）', !!flee && (dropBackFlyMid || singleLeave), JSON.stringify({ visibleWolfCount: flee?.visual?.visibleWolfCount, dropBackFlyMid, singleLeave, fleeDisp: Number(fleeDisp.toFixed(3)), leaveTableVisible: flee?.leaveTableVisible, steal: stealM ? [Number(stealM[1]), Number(stealM[2])] : null, delta: fleeGameDelta }));
check('05c 保留红 !/夹尾/背离显示状态', !!fleeTarget && fleeTarget.tailTucked === true && Number(fleeTarget.heroToWolfDot) > 0, JSON.stringify(fleeTarget));

const result = {
  tool: 'acc_v0211.mjs',
  pass: failed.length === 0,
  total: checks.length,
  passed: checks.filter((c) => c.ok).length,
  failed,
  checks,
  evidenceBoundary: '源代码显示断言 + shots_v0_2_11 三帧真实流程日志；完整 runtime acc/base 与 bot 结果由 runner 单独记录。'
};
mkdirSync(out, { recursive: true });
writeFileSync(join(out, 'acc_v0211.json'), JSON.stringify(result, null, 2), 'utf8');
console.log(JSON.stringify({ pass: result.pass, passed: result.passed, total: result.total, failed }));
process.exit(result.pass ? 0 : 1);
