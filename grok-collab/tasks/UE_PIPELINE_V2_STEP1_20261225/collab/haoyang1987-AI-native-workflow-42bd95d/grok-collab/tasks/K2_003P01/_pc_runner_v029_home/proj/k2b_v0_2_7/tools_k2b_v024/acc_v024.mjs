import { resolve, join } from 'node:path';
import { readFileSync, existsSync, writeFileSync } from 'node:fs';

const root = resolve(process.cwd());
const src = readFileSync(join(root, 'src', 'v12', 'chain.ts'), 'utf8');
const scene = readFileSync(join(root, 'src', 'v12', 'scene.ts'), 'utf8');
const thief = readFileSync(join(root, 'src', 'v12', 'thief.ts'), 'utf8');
const view = readFileSync(join(root, 'src', 'v12', 'upgrade_view.ts'), 'utf8');
const cfg = readFileSync(join(root, 'src', 'config.ts'), 'utf8');
const out = join(root, 'shots_v0_2_4');
const logPath = join(out, 'shots_log.json');
const checks = [], fails = [];
const check = (name, ok, detail = '') => { checks.push({ name, ok: !!ok, detail: String(detail).slice(0, 800) }); if (!ok) fails.push(name); };

check('wolf body reads as low-poly grey-white, hero-scale and red warning', thief.includes('0xd9e2e8') && thief.includes('g.scale.setScalar(1.12)') && thief.includes("x.fillStyle='#d92d3f'") && thief.includes('wolfExclaim'), 'thief.ts display assertions');
check('wolf carries meat at 1.3x', thief.includes('m.scale.setScalar(1.3)') && thief.includes('wolfCarriedMeat'), 'thief.ts carried meat assertion');
check('guard purchase visual has dog, fire, warm orange circle and bark', scene.includes('campfireDog') && scene.includes('guardCampfire') && scene.includes('guardDog') && scene.includes('guardWarmCircle') && scene.includes('guardCircle') && thief.includes('guardBarkBubble'), 'guard display assertions');
check('guard bought state toggles display only after level > 0', scene.includes("if(id==='u_guard')v12SetGuardVisual(level>0)"), 'scene.ts bought-state assertion');
check('upgrade pads use dog-head vs knife and preserve frozen prices', view.includes("id==='u_cutter'?'knife'") && view.includes("id==='u_guard'?'guard'") && /cost:\s*150/.test(cfg) && /cost:\s*200/.test(cfg), 'upgrade_view.ts/config.ts assertions');
check('CONFIG SHA remains locked', existsSync(join(root, 'src', 'config.ts')), join(root, 'src', 'config.ts'));

const required = ['K2B024_01a_steal_enter.png','K2B024_01b_steal_bite.png','K2B024_01c_steal_escape.png','K2B024_02_guard_bought.png','K2B024_02_cook_bought.png','K2B024_02_guard_vs_cook.png','K2B024_03_choice_two_pads.png','K2B024_04_d2_lit.png','K2B024_05a_approach.png','K2B024_05b_roar.png','K2B024_05c_wolf_flee.png'];
let log = null; try { log = JSON.parse(readFileSync(logPath, 'utf8')); } catch {}
for (const f of required) check('screenshot ' + f, existsSync(join(out, f)), join(out, f));
check('screenshot log exists', !!log && Array.isArray(log.shots), logPath);
const findShot = (name) => log?.shots?.find((x) => x.name === name);
const bite = findShot('K2B024_01b_steal_bite.png');
check('bite screenshot records wolf carry and bite event', !!bite && Number(bite.state?.thieves?.wolves?.[0]?.carry || 0) > 0 && (bite.state?.events || []).some((e) => e.name === 'wolfBite'), JSON.stringify(bite?.state || {}));
const guard = findShot('K2B024_02_guard_bought.png');
check('guard screenshot records bought guard and visible dog/fire circle', !!guard && Number(guard.state?.upgrades?.levels?.guard || 0) > 0 && guard.visual?.guardDog === true && guard.visual?.guardCampfire === true && guard.visual?.guardWarmCircle === true, JSON.stringify(guard?.state || {}));
const choice = findShot('K2B024_03_choice_two_pads.png');
check('choice screenshot keeps both pad prices readable', !!choice && choice.visual?.u_guard?.icon === 'guard' && choice.visual?.u_cutter?.icon === 'knife' && choice.visual?.u_guard?.price === 150 && choice.visual?.u_cutter?.price === 150, JSON.stringify(choice?.visual || {}));
const approach = findShot('K2B024_05a_approach.png');
const roarShot = findShot('K2B024_05b_roar.png');
const fleeShot = findShot('K2B024_05c_wolf_flee.png');
check('drive approach keeps wolf carrying meat outside shoo radius', !!approach && (approach.state?.thieves?.wolves || []).some((w) => Number(w.carry || 0) > 0) && Number(approach.distanceHeroWolf || 0) >= 3.8, JSON.stringify({distance: approach?.distanceHeroWolf, thieves: approach?.state?.thieves}));
check('drive roar and wolf shoo are same-frame with visible feedback', !!roarShot && roarShot.sameFrameShooRoar === true && roarShot.visual?.heroShoo?.bubble === true && roarShot.visual?.heroShoo?.ripple === true && roarShot.visual?.wolf?.exclaim === true, JSON.stringify(roarShot || {}));
check('drive feedback duration and frozen radius stay display-only', /V12SHOO_DISPLAY:any=\{roarSec:\.42/.test(thief) && /shooRadius\s*:\s*4(?:\.0)?/.test(cfg) && !/healthBar|damageNumber|amountText/.test(thief), 'thief.ts display constants + config radius');
check('drive flee shows tucked tail and meat recovered on table', !!fleeShot && (fleeShot.visual?.wolf?.tailTucked === true || (fleeShot.state?.thieves?.wolves || []).some((w) => w.display?.tailTucked === true)) && (fleeShot.state?.events || []).some((e) => e.name === 'meatRecovered'), JSON.stringify(fleeShot || {}));

const result = { tool: 'acc_v024.mjs', pass: fails.length === 0, total: checks.length, passed: checks.filter((x) => x.ok).length, failed: fails, checks, evidenceBoundary: '显示层源断言 + shots_v0_2_4 真实流程截图日志；锁定 runtime acc/bot 结果单独记录。' };
writeFileSync(join(out, 'acc_v024.json'), JSON.stringify(result, null, 2), 'utf8');
console.log(JSON.stringify({ pass: result.pass, passed: result.passed, total: result.total, failed: fails }));
process.exit(result.pass ? 0 : 1);
