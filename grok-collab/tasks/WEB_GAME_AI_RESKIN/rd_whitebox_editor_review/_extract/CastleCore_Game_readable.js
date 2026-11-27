class Game{\r
 constructor(level){let err=validate(level);if(err.length)throw Error(err.join('\\n'));this.level=clone(level);this.mode='demo';this.clock=0;this.index=0;this.state='ready';this.coins=0;this.kills=0;this.logs=[];this.sequence=0;this.module='cannon';this.loadout={hull:0,crew:'archer',top:'archer',mace:false,shield:false};this.enter(0);}\r
 log(type,data={}){this.logs.push({clock:+this.clock.toFixed(3),chapter:this.chapter.id,type,...data});}\r
 get chapter(){return this.level.chapters[this.index];}\r
 enter(index){this.index=index;this.local=0;this.firedSkills=new Set();this.deferredSkills=new Set();this.random=rng(this.level.seed+index*31);this.revision=(this.revision||0)+1;\r
  if(this.chapter.scene==='freeze'){this.log('freeze');return;}\r
  this.player={...this.chapter.spawn,angle:0,hp:this.level.rules.hp,tier:index>=2?2:0};this.enemies=[];this.resources=[];this.bullets=[];this.particles=[];this.explosions=[];this.coindrops=[];this.rings=[];this.tracks=[];this.trail=[];this.input={x:0,z:0};this.target=null;this.gun=0;this.cannon=0;this.empLeft=0;this.lastTrack={...this.player};this.smokeClock=0;this.spawnClock=0;this.levelFlash=0;this.moveDistance=0;this.combatActivated=this.chapter.scene!=='grass';this.cutFlash=.18;this.hurtFlash=0;this.skillFlash=0;\r
  Object.assign(this.player,{speed:0,turn:0,aimAngle:0});this.recoil=0;this.shotFlash=0;this.impactFlash=0;this.shake=0;this.coinFlash=0;this.installFlash=0;this.harvestSerial=0;this.coinSerial=0;this.shotSerial=0;this.pulseSerial=0;this.installSerial=0;\r
  const scene=this.chapter.scene;if(scene==='grass'){this.coins=0;this.kills=0;this.player.tier=0;this.buildGrass();}\r
  if(scene==='blue'){for(const [i,q] of [[9,-10],[-18,0],[-14,28],[26,23]].entries()){this.enemy('round',q[0],q[1],160);this.group(q[0]+3,q[1]+3,10,i);}this.enemy('giant',4,9,5000);this.player.tier=1;}if(scene==='ring'){const radius=this.level.formations.ringRadius,n=this.level.formations.ringCount;for(let i=0;i<n;i++){let a=i/n*Math.PI*2;this.enemy('round',Math.sin(a)*radius,Math.cos(a)*radius,160);this.group(Math.sin(a)*(radius-3),Math.cos(a)*(radius-3),14,i);}this.player.tier=2;}\r
  if(scene==='gate'){this.player.tier=2;this.enemy('giant',this.level.boss.x,this.level.boss.z,5000);for(let i=0;i<7;i++){let a=i/7*Math.PI*2;this.enemy('round',5+Math.sin(a)*16,5+Math.cos(a)*15,220);}for(let i=0;i<this.level.formations.gateGroups;i++){let a=i/this.level.formations.gateGroups*Math.PI*2;this.group(5+Math.sin(a)*11,8+Math.cos(a)*11,this.level.formations.groupSize,i);}this.enemy('wagon',13,1,100);this.enemy('wagon',-8,17,100);}\r
  if(scene==='loadout'){this.player.tier=0;this.loadout={hull:0,crew:'archer',top:'archer',mace:true,shield:true};}\r
  if(this.chapter.loadout)this.loadout=clone(this.chapter.loadout);\r
  this.log('cut',{index,scene});\r
 }\r
 buildGrass(){let random=this.random;for(const f of this.level.terrain.forests)for(let i=0;i<f.count;i++)this.resource('tree',f.x+(random()-.5)*f.w,f.z+(random()-.5)*f.d,1,1.2+random()*.7);\r
  for(let i=0;i<145;i++)this.resource('sheep',-14+random()*26,-38+random()*14,1,.6);\r
  // The reference has continuous harvest strips, not six mission crates.\r
  for(let i=0;i<54;i++){let t=i/53*5.5,p=this.pathPosition(t);this.resource(i<22?'sheep':'tree',p.x+(random()-.5)*3.6,p.z+(random()-.5)*1.5,1,i<22?.6:1.25);}\r
  for(let i=0;i<40;i++){const t=i<10?2+i*.05:4+(i-10)*.28,p=this.pathPosition(t);this.resource('tree',p.x+(random()-.5)*2.6,p.z+(random()-.5)*.6,1,1.2+random()*.3);}\r
  for(const strip of this.level.terrain.harvestStrips||[])for(let i=0;i<strip.count;i++){const t=strip.start+(strip.end-strip.start)*i/Math.max(1,strip.count-1),p=this.pathPosition(t);this.resource('tree',p.x+(random()-.5)*strip.width,p.z+(random()-.5)*.7,1,1.25+random()*.3);}\r
  for(const f of this.level.terrain.farms)for(let x=-f.w/2;x<f.w/2;x+=1)for(let z=-f.d/2;z<f.d/2;z+=1)this.resource('wheat',f.x+x,f.z+z,1,.55);\r
  for(const [i,f] of this.level.formations.grass.entries())this.group(f.x,f.z,f.count,i);\r
  for(const p of [[14,-4],[3,12],[31,15],[20,30],[-2,24]])this.enemy('round',...p,180);\r
  for(const p of [[26,12],[17,26],[33,30],[8,30]])this.enemy('wagon',...p,85);\r
 }\r
 resource(kind,x,z,value,size){this.resources.push({id:++this.sequence,kind,x,z,value,size,alive:true});}\r
 enemy(kind,x,z,hp=15,group=0){const e={id:++this.sequence,kind,x,z,origin:{x,z},hp,maxHp:hp,alive:true,angle:0,fire:.25+this.random()*1.6,shell:1+this.random()*2,group,radius:kind==='giant'?this.level.boss.radius:kind==='round'?1.8:kind==='wagon'?1.1:.22};this.enemies.push(e);return e;}\r
 group(x,z,n,group){let cols=Math.ceil(Math.sqrt(n));for(let i=0;i<n;i++)this.enemy('soldier',x+(i%cols-cols/2)*.5+(this.random()-.5)*.25,z+(Math.floor(i/cols)-cols/2)*.55+(this.random()-.5)*.25,this.chapter.scene==='gate'?70:18,group);}\r
 pathPosition(t){const path=this.chapter.path;if(!path.length)return this.chapter.spawn;for(let i=1;i<path.length;i++)if(t<=path[i].t){const a=path[i-1],b=path[i],k=clamp((t-a.t)/(b.t-a.t||1),0,1);return{x:a.x+(b.x-a.x)*k,z:a.z+(b.z-a.z)*k};}return path[path.length-1];}\r
 moveTo(p){this.target={x:p.x,z:p.z};this.input={x:0,z:0};}\r
 setMove(x,z){const m=Math.max(1,Math.hypot(x,z));this.input={x:x/m,z:z/m};this.target=null;}\r
 playerRadius(){return ((this.loadout.mace||this.loadout.shield)?3.8:this.loadout.hull?2.3:1.95)*(1+this.player.tier*.065);}\r
 canMove(x,z){if(x< -65||x>65||z< -65||z>65)return false;return !this.enemies.some(e=>e.alive&&(e.kind==='round'||e.kind==='giant')&&Math.hypot(x-e.x,z-e.z)<e.radius+this.playerRadius());}\r
 move(dx,dz){const p=this.player;if(this.canMove(p.x+dx,p.z))p.x+=dx;if(this.canMove(p.x,p.z+dz))p.z+=dz;}\r
 drop(x,z,value){this.coindrops.push({id:++this.sequence,x,z,value,age:0,collected:false});}\r
 damage(e,n,origin=this.player){if(!e.alive)return;e.hp-=n;e.flash=.15;if(e.hp<=0){e.alive=false;e.deathAge=0;e.deathAngle=Math.atan2(e.x-origin.x,e.z-origin.z);e.deathDelay=Math.min(.16,dist(e,origin)/90);this.kills++;if(['grass','ring'].includes(this.chapter.scene))this.drop(e.x,e.z,e.kind==='soldier'?1:10);this.burst(e.x,e.z,e.kind==='soldier'?.6:3);if(e.kind!=='soldier')for(let i=0;i<16;i++)this.particles.push({id:++this.sequence,x:e.x,z:e.z,y:1,dx:Math.sin(i*2.4)*(2+i%4),dz:Math.cos(i*2.4)*(2+i%4),age:0,kind:'stone'});}}\r
 burst(x,z,r=3,life=r>10?.48:r<1?.35:.55){this.explosions.push({id:++this.sequence,x,z,r,age:0,life});}\r
 pulse(){if(this.empLeft>1e-7||!['playing','ready'].includes(this.state)||['module','loadout','freeze'].includes(this.chapter.scene))return false;this.empLeft=this.level.rules.skillCooldown;const p=this.player,before=this.kills;this.burst(p.x,p.z,17);this.skillFlash=.4;this.impactFlash=.13;this.shake=.35;this.pulseSerial++;for(let i=0;i<10;i++){const a=i/10*Math.PI*2;this.burst(p.x+Math.sin(a)*12,p.z+Math.cos(a)*12,2.2,.32);}for(const e of this.enemies)if(dist(e,p)<17)this.damage(e,55,p);this.log('pulse',{kills:this.kills-before});return true;}\r
 choose(top){if(!['archer','cannon','flame'].includes(top))return false;if(this.module!==top)this.log('module',{top});this.module=top;this.loadout.top=top;return true;}\r
 configure(key,value){if(this.chapter.scene!=='loadout')return false;if(key==='hull'&&![0,1,2].includes(value))return false;if(key==='crew'&&!['archer','heavy'].includes(value))return false;if(key==='top'&&!['archer','cannon','flame'].includes(value))return false;if(['mace','shield'].includes(key)&&typeof value!=='boolean')return false;if(!['hull','crew','top','mace','shield'].includes(key))return false;if(this.loadout[key]===value)return true;this.loadout[key]=value;this.installFlash=.55;this.installSerial++;this.log('configure',{key,value});return true;}\r
 shoot(from,target,team,kind='arrow',damage=1,offset=0){const dx=target.x-from.x,dz=target.z-from.z,d=Math.hypot(dx,dz)||1;this.bullets.push({id:++this.sequence,x:from.x+offset,z:from.z,fromX:from.x+offset,fromZ:from.z,dx:dx/d,dz:dz/d,target:target.id,team,kind,damage,startY:team==='player'?5.6:from.kind==='soldier'?.8:from.kind==='giant'?8:3,travel:0,range:d,speed:kind==='arrow'?25:16,life:3});}\r
 update(dt){if(this.state!=='playing')return;let rest=Math.min(dt,.25);while(rest>1e-7){const s=Math.min(rest,1/60);this.step(s);rest-=s;}}\r
 step(dt){\r
  if(this.mode==='demo'){this.clock+=dt;while(this.index<6&&this.clock>=this.chapter.end)this.enter(this.index+1);this.local=this.clock-this.chapter.start;if(this.clock>=this.level.duration){this.clock=this.level.duration;this.state='ended';return;}}\r
  else {this.local+=dt;this.clock=Math.min(this.chapter.end-.001,this.chapter.start+this.local);}\r
  const scene=this.chapter.scene;if(scene==='freeze')return;\r
  for(const [key,rate]of[['recoil',7],['shotFlash',1],['impactFlash',1],['shake',1],['coinFlash',1],['installFlash',1]])this[key]=Math.max(0,this[key]-dt*rate);\r
  if(this.mode==='demo'){\r
   if(scene==='module'&&!this.chapter.loadout&&this.local>.9)this.choose('cannon');\r
   if(scene==='loadout'&&!this.chapter.loadout){this.configure('mace',this.local<1.65);this.configure('shield',this.local<1.65);this.configure('crew',this.local>1?'heavy':'archer');this.configure('top',this.local<1.4?'archer':this.local<2.35?'flame':'cannon');}\r
   if(!['loadout','module'].includes(scene)){this.moveTo(this.pathPosition(this.local+.12));for(let i=0;i<this.chapter.skills.length;i++)if(this.local>=this.chapter.skills[i]&&!this.firedSkills.has(i)){if(this.pulse())this.firedSkills.add(i);else if(!this.deferredSkills.has(i)){this.deferredSkills.add(i);this.log('skill_deferred',{event:i});}}}\r
  }\r
  if(['loadout','module'].includes(scene))return;\r
  const p=this.player,r=this.level.rules,moveSpeed=scene==='blue'?r.speed*2.2:r.speed;this.empLeft=Math.max(0,this.empLeft-dt);this.gun-=dt;this.cannon-=dt;this.levelFlash=Math.max(0,this.levelFlash-dt);this.hurtFlash=Math.max(0,this.hurtFlash-dt);this.skillFlash=Math.max(0,this.skillFlash-dt);this.cutFlash=Math.max(0,this.cutFlash-dt);\r
  const previous={x:p.x,z:p.z};let mx=this.input.x,mz=this.input.z;if(this.target){const d=dist(p,this.target);mx=d>1e-6?(this.target.x-p.x)/d:0;mz=d>1e-6?(this.target.z-p.z)/d:0;const step=Math.min(d,moveSpeed*dt);this.move(mx*step,mz*step);}else this.move(mx*moveSpeed*dt,mz*moveSpeed*dt);\r
  const moved=dist(p,previous);this.moveDistance+=moved;p.speed=moved/dt;if(moved>1e-6){const angle=Math.atan2(p.x-previous.x,p.z-previous.z),delta=Math.atan2(Math.sin(angle-p.angle),Math.cos(angle-p.angle));p.turn=delta;p.angle+=delta*(1-Math.exp(-dt*12));}else p.turn*=Math.exp(-dt*12);\r
  if(dist(p,this.lastTrack)>.38){this.tracks.push({x:p.x,z:p.z,angle:p.angle,t:this.local});this.lastTrack={...p};if(this.tracks.length>260)this.tracks.shift();}\r
  this.smokeClock-=dt;if(this.smokeClock<0){this.smokeClock=.08;this.trail.push({x:p.x-Math.sin(p.angle)*1.4,z:p.z-Math.cos(p.angle)*1.4,y:7+p.tier*.5,age:0});}\r
  for(const s of this.trail){s.age+=dt;s.x-=dt*.65;s.y+=dt*.2;}this.trail=this.trail.filter(s=>s.age<4);\r
  for(const c of this.resources){if(!c.alive){c.harvestAge=(c.harvestAge||0)+dt;continue;}if(dist(p,c)>=r.crushRadius+p.tier*.2)continue;if(c.kind==='sheep'){const len=dist(p,c)||1;c.x+=(c.x-p.x)/len*dt*4;c.z+=(c.z-p.z)/len*dt*4;continue;}c.alive=false;c.harvestAge=0;c.fallAngle=p.angle;this.harvestSerial++;this.drop(c.x,c.z,c.value);for(let j=0;j<5;j++)this.particles.push({id:++this.sequence,x:c.x,z:c.z,y:.5,dx:Math.sin(p.angle)*2+(this.random()-.5)*4,dz:Math.cos(p.angle)*2+(this.random()-.5)*4,age:0,kind:c.kind});}\r
  for(const d of this.coindrops){if(d.collected)continue;d.age+=dt;if(d.age<.12)continue;const len=dist(d,p);if(len<(scene==='ring'?24:r.coinMagnet)){const step=Math.min(len,dt*(scene==='ring'?24:14));d.x+=(p.x-d.x)/(len||1)*step;d.z+=(p.z-d.z)/(len||1)*step;}if(dist(d,p)<.8){d.collected=true;this.coins+=d.value;this.coinFlash=.2;this.coinSerial++;this.log('coin',{id:d.id,value:d.value});}}\r
  if(scene==='grass'){let tier=this.coins>=150?2:this.coins>=40?1:0;if(tier>p.tier){p.tier=tier;this.levelFlash=1.3;this.log('level',{tier});}}\r
  if(scene==='grass'&&p.z>-12)this.combatActivated=true;const targets=this.enemies.filter(e=>this.combatActivated&&e.alive&&dist(e,p)<r.range).sort((a,b)=>dist(a,p)-dist(b,p));\r
  if(this.gun<=0&&targets.length){this.gun=r.volleyInterval;const n=r.volleyCount+(p.tier*3)+(this.loadout.crew==='heavy'?7:0);for(let i=0;i<n;i++){const target=targets[i%Math.min(targets.length,20)];this.shoot(p,target,'player','arrow',r.arrowDamage,(i%5-2)*.25);}}\r
  if(targets.length)p.aimAngle=Math.atan2(targets[0].x-p.x,targets[0].z-p.z);\r
  if(this.cannon<=0&&targets.length&&this.loadout.top!=='archer'){this.cannon=this.loadout.top==='cannon'?.85:1.45;const target=targets.find(e=>e.kind!=='soldier')||targets[0];p.aimAngle=Math.atan2(target.x-p.x,target.z-p.z);this.shoot(p,target,'player',this.loadout.top==='flame'?'flame':'shell',this.loadout.top==='flame'?36:55);this.recoil=1;this.shotFlash=.09;this.shotSerial++;}\r
  for(const e of this.enemies){if(!e.alive){e.deathAge+=dt;continue;}if(!this.combatActivated)continue;e.flash=Math.max(0,(e.flash||0)-dt);const d=dist(e,p);e.angle=Math.atan2(p.x-e.x,p.z-e.z);if(d<26&&e.kind==='soldier'&&d>5){const v=scene==='gate'?1.1:.7;e.x+=(p.x-e.x)/(d||1)*dt*v;e.z+=(p.z-e.z)/(d||1)*dt*v;}if(e.kind==='wagon'&&d>5&&d<24){e.x+=(p.x-e.x)/(d||1)*dt*1.2;e.z+=(p.z-e.z)/(d||1)*dt*1.2;}\r
   if(e.kind==='giant'&&scene==='gate'&&(this.level.boss.motion??0)>0){const amount=this.level.boss.motion,nx=e.origin.x+Math.sin(this.local*.55)*1.2*amount,nz=e.origin.z+Math.sin(this.local*.4)*2.2*amount;if(Math.hypot(nx-p.x,nz-p.z)>=e.radius+this.playerRadius()+.1){e.distance=(e.distance||0)+Math.hypot(nx-e.x,nz-e.z);e.x=nx;e.z=nz;}}\r
   e.fire-=dt;e.shell-=dt;if(d<28&&e.fire<0){e.fire=e.kind==='soldier'?1.2:1.2;const n=e.kind==='giant'?12:e.kind==='round'?7:e.kind==='soldier'?2:1;for(let i=0;i<n;i++)this.shoot(e,{x:p.x+(i-n/2)*.28,z:p.z,id:'player'},'enemy','arrow',e.kind==='soldier'?.19:.38);}\r
   if(d<30&&e.kind!=='soldier'&&e.shell<0){e.shell=e.kind==='giant'?1.1:2.6;this.shoot(e,{...p,id:'player'},'enemy','shell',3);}\r
  }\r
  for(const b of this.bullets){b.life-=dt;b.x+=b.dx*b.speed*dt;b.z+=b.dz*b.speed*dt;b.travel+=b.speed*dt;if(b.travel>=b.range){if(b.kind!=='arrow'){this.burst(b.x,b.z,2.8);if(b.team==='player'){for(const e of this.enemies)if(e.alive&&dist(e,b)<3)this.damage(e,b.damage);}else if(dist(p,b)<3){p.hp-=b.damage;this.hurtFlash=.1;}}\r
    else if(b.team==='player'){const e=this.enemies.find(e=>e.id===b.target);if(e?.alive&&dist(e,b)<2)this.damage(e,b.damage);}else if(dist(p,b)<2){p.hp-=b.damage;this.hurtFlash=.08;}b.life=0;}}\r
  this.bullets=this.bullets.filter(b=>b.life>0);for(const e of this.explosions)e.age+=dt;this.explosions=this.explosions.filter(e=>e.age<e.life);for(const e of this.particles){e.age+=dt;e.x+=e.dx*dt;e.z+=e.dz*dt;e.y=Math.max(.03,.5+e.age*3-e.age*e.age*8);}this.particles=this.particles.filter(e=>e.age<.7);\r
  this.spawnClock-=dt;if((scene==='ring'||scene==='gate')&&this.spawnClock<=0){this.spawnClock=scene==='gate'?.8:1.7;const a=this.local*1.1;if(this.enemies.filter(e=>e.alive&&e.kind==='soldier').length<300)this.group(p.x+Math.sin(a)*13,p.z+Math.cos(a)*13,scene==='gate'?24:10,Math.floor(this.local));}\r
  if(scene==='ring'){if(!this.rings.length||this.rings[this.rings.length-1].born<this.local-.38){const a=this.local*2.5;this.rings.push({id:++this.sequence,x:p.x+Math.sin(a)*7,z:p.z+Math.cos(a)*7,born:this.local});}for(const ring of this.rings)if(!ring.done&&this.local-ring.born>1.05){ring.done=true;this.burst(ring.x,ring.z,2.4);if(dist(p,ring)<2.5)p.hp-=5;}this.rings=this.rings.filter(s=>this.local-s.born<1.2);}\r
  this.enemies=this.enemies.filter(e=>e.alive||e.deathAge<1.2);\r
  if(p.hp<=0){p.hp=0;this.state='lost';this.log('lost');}\r
 }\r
 start(mode='demo',index=0){this.mode=mode;this.clock=this.level.chapters[index].start;this.coins=0;this.kills=0;this.logs=[];this.sequence=0;this.module='cannon';this.loadout={hull:0,crew:index>=5?'heavy':'archer',top:index>=5?'cannon':'archer',mace:false,shield:false};this.enter(index);this.state='playing';}\r
 next(){if(this.index<6){this.clock=this.chapter.end;this.enter(this.index+1);this.state='playing';}}\r
 seek(time){const mode=this.mode;this.start('demo');const t=clamp(time,0,this.level.duration);while(this.clock<t-1e-7&&this.state==='playing')this.update(Math.min(1/60,t-this.clock));this.mode=mode;return this;}\r
}\r