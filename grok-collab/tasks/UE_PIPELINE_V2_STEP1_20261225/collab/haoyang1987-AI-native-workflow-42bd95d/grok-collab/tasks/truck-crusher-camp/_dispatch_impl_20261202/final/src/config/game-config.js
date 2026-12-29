export const CONFIG = {
  saveKey: 'crusher-camp-v1',
  trucks: [
    {name:'液压铁爪车', capacity:25, width:2.65, speed:10, damage:4, maxHp:100},
    {name:'双臂滚筒车', capacity:55, width:3.8425, speed:11.5, damage:11, maxHp:180, base:2, cost:[45,0]},
    {name:'金锋巨爪车', capacity:95, width:4.6, speed:13, damage:24, maxHp:300, base:3, cost:[60,40]}
  ],
  heroes: [
    {name:'突击步枪', range:16, fireRate:.42, damage:2.2, pellets:1, spread:0, speed:34, knock:1.6},
    {name:'双联重机枪', range:18.5, fireRate:.22, damage:3.6, pellets:2, spread:.07, speed:38, knock:2.2, cost:[30,6]},
    {name:'爆裂散弹炮', range:20.5, fireRate:.48, damage:8.5, pellets:3, spread:.24, speed:36, knock:4.2, cost:[55,28]}
  ],
  bases:[
    {name:'临时营地'}, {name:'蓝顶聚落',cost:[35,0]},
    {name:'扩展小镇',cost:[70,30]}, {name:'城墙要塞',cost:[100,70]}
  ],
  auxiliary:{cargo:{step:15,cost:[[12,0],[22,4],[32,10]]},engine:{step:.12,cost:[[12,0],[22,4],[32,10]]}},
  zones:{
    a:{x:0,z:0,r:22}, b:{bounds:[-35,45,-45,-18],wing:[22,45,-18,17],level:1},
    c:{bounds:[-68,-28,-55,25],level:2,gate:[-28,0]},
    d:{bounds:[-25,30,-85,-52],level:3,gate:[0,-52]}
  },
  world:[-68,45,-85,24], wall:19, opening:14,
  pads:{
    depot:{pos:[-5,-12],color:0x1ca49e,name:'仓库卸货',short:'卸',radius:2.65},
    base:{pos:[-9,2],color:0xb07823,name:'基地建造',short:'建',radius:2.65},
    truck:{pos:[8,-6],color:0x367ab5,name:'卡车改装',short:'改',radius:2.65},
    hero:{pos:[6,-13.5],color:0xc95542,name:'英雄武装',short:'枪',radius:2.65},
    cargo:{pos:[3,9],color:0x8a65b1,name:'车斗扩容',short:'容',radius:2.65},
    engine:{pos:[11,7],color:0xbe7549,name:'引擎提速',short:'速',radius:2.65}
  },
  targets:{
    zombie:{tier:1,hp:6,yield:{iron:3,alloy:0},alert:14,chaseSpeed:3,atk:8,reach:.65,respawn:8},
    crate:{tier:1,hp:10,yield:{iron:4,alloy:0},fixed:true,barY:2.2,barW:2.0,reach:1,respawn:10},
    pickup:{tier:1,hp:22,yield:{iron:7,alloy:0},fixed:true,barY:2.7,barW:2.6,reach:1.45,respawn:12},
    elite:{tier:2,hp:28,yield:{iron:2,alloy:5},alert:18,chaseSpeed:2.6,atk:16,barY:4.0,barW:2.2,reach:1.05,respawn:12},
    ruin:{tier:2,hp:48,yield:{iron:2,alloy:7},fixed:true,barY:3.1,barW:2.8,reach:1.5,respawn:12},
    tanker:{tier:2,hp:66,yield:{iron:3,alloy:9},fixed:true,barY:3.4,barW:3.1,reach:1.6,respawn:14},
    wreck:{tier:2,hp:80,yield:{iron:3,alloy:10},fixed:true,barY:3.6,barW:3.2,reach:1.5,respawn:14},
    boss:{tier:3,hp:480,yield:{iron:15,alloy:32},alert:26,chaseSpeed:2,atk:30,reach:2.55,respawn:45}
  },
  populations:{b:{zombie:32,crate:10,pickup:6},c:{elite:17,tanker:5,ruin:5,wreck:4},d:{boss:1,elite:7,tanker:3}},
  motion:{accel:5,turn:9,hitInterval:.3,bounce:.65,unload:.095,feed:.075,pickup:3,flight:.44,hurtCd:.55,repairRate:.55,deathLoss:.4},
  spawn:[1,-7], mapSize:128
};
