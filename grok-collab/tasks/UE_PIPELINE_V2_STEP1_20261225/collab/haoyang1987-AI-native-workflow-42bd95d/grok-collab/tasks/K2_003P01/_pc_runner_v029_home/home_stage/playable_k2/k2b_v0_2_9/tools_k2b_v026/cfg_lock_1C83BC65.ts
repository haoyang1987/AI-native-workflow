/** Frozen values copied from docs/mechanics_report.html. Derived tuning lives below the fact table. */
export const CONFIG = Object.freeze({
  version: 'wos1_three_v1.1',
  engine: 'Three.js + TypeScript + smoud-three',
  canvas: Object.freeze({ width: 720, height: 1280, aspect: '9:16' }),
  combat: Object.freeze({
    hp_bear: 6,
    atk_bear: 1,
    atk_fuTou: 2,
    dis_atk_fuTou: 5,
    hpHero: 60,
    speed_player: 12,
    attackCooldown: 0.42,
    playerWorldSpeed: 3.45,
    attackRange: 2.35,
  }),
  inventory: Object.freeze({ max_meat_tui: 20 }),
  customer: Object.freeze({ arrGuKeNeedRou: Object.freeze([4]), guke_give_coin_num: 4 }),
  currency: Object.freeze({ iCoinMianZhi: 5, coin_init: 0 }),
  process: Object.freeze({
    speed_coin_need: Object.freeze([200, 600, 500, 500, 300, 200]),
    time_tuirou_to_chuanSong: 30,
    time_meat_to_gu_ke: 50,
  }),
  resultPanel: Object.freeze({ reviveTime: 1 }),
  applovin: Object.freeze({ firstCash: 'Pass25', sticker1: 'Pass50', sticker2: 'SOLVED', ally: 'Pass75', cta: 'CTA' }),
  theme: Object.freeze({ name: 'K2 冰原围栏据点', objective: '滑过去砍那只熊' }),
  /* ===== v1.2 additions (2026-10-20, UTC+8). Everything above this line is byte-identical to CONFIG 1be804ad.
     Source tags: [GD]=original bundle GameData.ts (ref_analysis/rea/recovered_deob/modules/bundle.js L17922-18063);
     [RT]=original runtime node probe (ref_analysis/layout_tree.txt, wos1/layout_cmp/orig_tree2.txt, wos1/_v12/orig_geom*.txt);
     [CODE:<fn>]=original bundle function; [SPEC]=WOS1_v1.2_rules_config.html; PENDING=not found, do not guess. ===== */
  v12: Object.freeze({
    release: 'wos1_three_v1.2',
    world: Object.freeze({ units: 'original Cocos world units 1:1, Three.js uses the same (x,y,z)', screenUp: '-x', screenLeft: '+z' }), // [SPEC][RT]
    camera: Object.freeze({
      projection: 'orthographic',            // [RT] Camera_3D projection=0 (ORTHO); fov=70 ignored
      orthoHeightPortrait: 18,               // [RT]+[CODE:CtlGameCamera iOrthoShu] half height -> visible 36 units
      orthoHeightLandscape: 14,              // [CODE:CtlGameCamera iOrthoHeng]
      visibleHeightPortrait: 36,             // [SPEC] gate, = 2*orthoHeightPortrait
      pitchDeg: 45,                          // [RT] eulerAngles.x=-45 (gate fixed by product)
      yawDeg: 90,                            // [RT] eulerAngles.y=90, looks toward -x
      offsetFromHero: Object.freeze([64.8, 66.5, 0.32]), // [RT] ZZZThirdFreeLookCamera positionOffset (64.802,66.497,0.321) (creative fact sheet); spec page wrote z=0
      rotationFixed: true,                   // [RT] eulerAngleOffset (-45,90,0); do NOT lookAt(hero) (offset ratio gives 45.74 deg)
      orthoHeightMoving: 17.7,               // [CODE:CtlGameCamera iMoveOrthoRan 0.3] eases toward 17.7 while hero moves, back to 18 when idle
      orthoEasePerFrame: 0.015,              // [CODE:iOrthoSpeed] per 60Hz frame
      orthoHeightSettle: 13,                 // [CODE:DoCameraChange_1717] 18-5
      t0GroundVisible_540x1170: Object.freeze([16.61, 50.91]), // [RT] creative: z +8.25..-8.36, x -15.15..35.76
      near: 5, far: 1000,                    // [RT]
      followHero: true,                      // [RT] ZZZThirdFreeLookCamera target/lookAt=player
      followSmooth: 10,                      // [RT] moveSmooth=10 -> pos += (target-pos)*min(1, 10*dt)
      camera1: Object.freeze([73.9, 65.3, 0.4]),   // [RT] camera_1 world pos (settle step 1)
      camera2: Object.freeze([58.1, 65.3, -24.1]), // [RT] camera_2 world pos (settle step 2)
      teXieDelta: -4, teXieIn: 0.4, teXieHold: 0.6, teXieOut: 0.4, // [CODE:DoJingTouTeXie]
    }),
    hero: Object.freeze({
      spawn: Object.freeze([12, -0.4]),      // [RT] player (x,z)
      speedWorld: 12,                        // [GD] speed_player -> rigidbody velocity (units/s; unit PENDING runtime check)
      speedYouJin: 14,                       // [GD] youjin_data.speed_youjin (CODE:ReSetVelocity)
      dis_fuTou: 5,                          // [GD] auto-target radius (CODE:UpdateFindBear)
      meat_get_rand: 5.5,                    // [GD] bear_data.meat_get_rand pickup radius
      max_meat_tui_tai: 20,                  // [GD] leg-meat table capacity
      bboxWorld: Object.freeze([2.99, 2.79, 2.68]), // [RT] bst (with axe) AABB w,h,d
      homeLineX: 3.7,                        // [RT] coll_inHome x; x < 3.7 = outside fence (CODE:OnContactExit)
      revertHpInHome: true,                  // [CODE:OnContactEnter RevertHp]
    }),
    bear: Object.freeze({
      count: 51,                             // [RT] CtlBear ch=51
      positions: Object.freeze([[-4.1, -0.7], [-6.6, -5.3], [-6.0, 6.3], [-7.5, 4.3], [-7.5, -8.7], [-10.7, -7.9], [-7.8, -0.4], [-9.9, 6.8], [-15.4, 1.9], [-16.7, -4.8], [-17.3, -2.6], [-14.5, 9.8], [-19.1, 5.4], [-19.1, -12.9], [-20.7, 8.1], [-24.3, 0.4], [-22.4, 10.1], [-20.2, -10.2], [-23.1, -12.7], [-25.7, -3.9], [-24.3, 14.5], [-26.4, 4.7], [-30.1, 9.8], [-30.1, 0.8], [-26.5, -6.4], [-30.1, -13.5], [-30.1, -21.6], [-30.1, 19.3], [-30.1, 16.1], [-21.4, 15.1], [-21.4, -4.9], [-15.4, -12.9], [-26.5, -16.1], [-15.4, -7.2], [-10.7, 0.1], [-25.1, 8.1], [-11.2, -3.6], [-14.2, 6.4], [-22.2, 4.2], [-31.6, -6.7], [-25.7, -11.0], [-13.2, -2.1], [-12.0, 3.1], [-17.4, 12.3], [-30.5, 4.4], [-30.5, -2.7], [-21.8, -2.7], [-19.0, 1.4], [-18.1, -8.3], [-21.1, -16.6], [-25.0, 17.9]]), // [RT] layout_tree.txt (x,z)
      num_meat: 1, dis_bear: 11, dis_atk_bear: 5, // [GD] bear_data
      respawnDelay: 3,                       // [CODE:Bear death scheduleOnce(DoFuHuo,3)] shrink 0.4s+0.3s then respawn in place
      bboxWorld: Object.freeze([5.15, 3.23, 3.71]), // [RT] bear AABB l,h,w
    }),
    fence: Object.freeze({
      yardInner_zhalan1G: Object.freeze([[3.8, 5.2, 127], [8.5, 11.1, -52], [9.6, 11.3, -138], [10.7, 10.3, -138], [9.6, -11.8, 136], [10.5, -11.0, 136], [3.4, -5.2, 91], [3.4, -4.0, 91], [3.4, 3.0, -91], [3.4, 4.2, -91], [3.7, -6.0, -134], [8.8, -11.9, 53]]), // [RT] nodeZhalan1G (x,z,rotY)
      posts_dazhuzi: Object.freeze([[3.3, 4.5, 0], [3.4, -5.6, -59], [7.9, 10.3, 135], [4.6, 6.3, 135], [4.7, -6.9, -59], [9.1, -12.2, -25], [11.3, 9.7, 135], [15.0, 5.9, 135], [9.1, 11.8, 25], [7.9, -10.8, -59]]),       // [RT] nodeDaZhuZi (x,z,rotY)
      lockedDoors_men: Object.freeze([[13.7, -8.0, 135], [12.1, -9.6, 136], [12.4, 8.6, 44], [6.9, 9.0, -52], [5.4, 7.3, -51], [7.1, -9.7, -128], [5.6, -8.0, -129], [14.0, 6.9, 45]]), // [RT] nodeMen (x,z,rotY)
      outer_zhalan3g_huntZone: Object.freeze([[-3.4, 8.1, 30], [9.2, 14.1, -90], [-7.5, 10.5, 30], [0.6, 5.7, 30], [9.2, 18.8, -90], [1.3, -6.9, -30], [-2.8, -9.3, -30], [-6.9, -11.7, -30], [-11.4, 12.8, 30], [-11.0, -14.0, -30], [9.2, 28.4, -90], [-26.9, -23.6, -34], [9.2, 23.6, -90], [-27.5, 22.1, 30], [-31.3, 24.4, 30], [-15.4, 15.2, 30], [-15.0, -16.3, -30], [9.2, -19.3, 90], [9.2, -24.1, 90], [-19.5, 17.5, 30], [-19.1, -18.7, -30], [-23.1, -21.1, -34], [-23.4, 19.8, 30], [9.2, -28.9, 90], [9.2, -33.7, 90], [9.2, 33.1, -90], [9.2, 37.9, -90], [-30.8, -26.3, -34], [9.2, -14.5, 90]]), // [RT] nodezhalan3g (x,z,rotY), segment length ~7
      outer_zhalan3g_shopZone: Object.freeze([[16.9, -8.8, 30], [16.7, 7.2, -30], [21.0, -11.1, 30], [25.1, -13.6, 30], [29.3, -13.4, 90], [29.5, 12.4, 90], [29.5, 7.7, 90], [29.3, -8.8, -90], [24.9, 12.0, -30], [20.7, 9.7, -30], [29.2, -15.8, 30], [29.0, 14.4, -30], [33.0, 16.8, -30], [41.2, 21.6, -30], [37.1, 19.2, -30], [45.3, 24.0, -30], [33.3, -18.1, 30], [41.4, -22.6, 30], [37.4, -20.4, 30], [45.5, -24.9, 30]]), // [RT] zhalan3gxinxijiedian (x,z,rotY)
      segmentStraight: Object.freeze([0.53, 1.41, 4.91]), postSize: Object.freeze([1.0, 2.86, 1.0]), gateLeafSize: Object.freeze([1.0, 2.73, 3.0]), // [RT] AABB
      gate: Object.freeze({ left: Object.freeze([3.4, 1.8]), right: Object.freeze([3.4, -2.7]), lineX: 3.4 }), // [RT] zhaLanMen left/right
      gateOpenMode: 'PENDING',               // [SPEC] waiting for creative frames
      locks: Object.freeze([[6.6, 7.9], [6.8, -8.6], [13.0, -9.1], [13.5, 8.0]]), // [RT] suo x4, visible from t0
      yardGround_nitudi: Object.freeze([1.8, -11.1, 16.4, 10.6]),  // [RT] bbox xmin,zmin,xmax,zmax
      shopGround_tudi: Object.freeze([5.9, -22.2, 34.9, 19.5]),    // [RT]
      road_lu1: Object.freeze([29.2, -6.3, 58.2, 5.1]),            // [RT]
      chuMenPoint: Object.freeze([-1.1, 0]),                         // [RT] pChuMen
    }),
    stations: Object.freeze({
      legTable_zhiwuban: Object.freeze([15.7, -0.4]),   // [RT]
      shortBelt_chuanSongDai: Object.freeze([15.8, 2.0]), // [RT] always on: table -> cutter
      shortBeltPath: Object.freeze([[15.9, 1.1], [15.9, 2.5], [15.4, 4.6]]), // [RT] pChuanSong0 p1..p3
      cutter_qierouji: Object.freeze([16.8, 4.5]),      // [RT]
      rawBoard_zhuangrouban_1: Object.freeze([19.6, 7.3]), // [RT] v1.2.7 (2026-10-20 UTC+8, product B+feed): was [18.6,6.3]; cutter fixed
      grill_kaorouji: Object.freeze([27.5, 11.2]),      // [RT] v1.2.7 (product): was [26.3,10.0]; cutter/legTable/shortBelt unchanged
      grillSlots: 14,                                   // [CODE:CtlKaoRou arrInKaoRou length], pKaoRou p1..p14 at (26.2, y0.8..3.2, 10.2)
      roastBoard_zhuangrouban_2: Object.freeze([26.5, 7.2]), // [RT]
      counter_shoumaizhuo: Object.freeze([26.5, 0.7]),  // [RT]
      cashZone_greenTie1: Object.freeze([26.5, -4.6]),  // [RT]
      zones: Object.freeze({                            // [RT] greenTie1..6 (x,z)
        g1_cash: Object.freeze([26.5, -4.6]), g2_putCounter: Object.freeze([23.5, 0.6]), g3_putLegs: Object.freeze([15.8, -2.6]),
        g4_takeRaw: Object.freeze([21.0, 8.2]), g5_putGrill: Object.freeze([25.0, 10.0]), g6_takeRoast: Object.freeze([26.5, 5.4]), // v1.2.7: feed pads with raw/grill; g4-g5 centre~4.39 (r=2.7 may soft-overlap — measure in self-test)
      }),
      zonesOnAtStart: Object.freeze(['g1_cash', 'g2_putCounter']), // [RT] greenTie1/2 on, 3..6 off; lit by guide order [SPEC]
    }),
    proc: Object.freeze({
      legsPerRaw: 3,                         // [GD] num_tuirou_to_shengrou
      beltCreateNum: 30,                     // [GD] time_tuirou_to_chuanSong (iAllCreateNum); unit PENDING
      time_tuirou_to_shengrou: 0.1,          // [GD] cutter schedule interval (s), repeat legsPerRaw-1
      time_chuansong_tuirou: 0.4,            // [GD] short belt leg travel (s)
      time_chuansong_shengrou: 0.8,          // [GD] belt1 raw travel cutter->grill (s)
      time_chuansong_shurou: 0.8,            // [GD] belt2 roast travel grill->counter (tween uses 0.4*value) (s)
      grillFlyTime: 0.3333,                  // [CODE:CtlKaoRou.DoKaoRou] bezier 20/60 s into grill slot
      depositFlyTime: 0.28,                 // v1.2.7: keep v1.2.6 creative feed arc >=0.25s
      depositStagger: 0.1,                  // v1.2.7: consecutive feeds one-by-one
      roastSwapTime: 0.1,                    // [GD] time_rou_sheng_rou_to_shu_rou: raw->roasted swap after landing (s)
      roastToPlateTime: 0.5,                 // [GD] time_rou_shu_rou_to_pan_zi: roasted leaves grill to plate (s)
      roastTotalPerPiece: 0.8333,            // = grillFlyTime + roastToPlateTime (s), up to 14 in parallel
      speed_rou_rotate: 2,                   // [GD]
      stackStepRoast: 0.3,                   // [CODE:iHighKaoRou]
    }),
    queue: Object.freeze({
      max: 5,                                // [RT] rootCustomer 5 active
      slots: Object.freeze([[33.6, 4.1], [35.6, 4.1], [37.6, 4.1], [39.6, 4.1], [41.6, 4.1]]), // [RT] npc x 33.6..41.6
      enter: Object.freeze([46.2, 4.1]),     // [RT] pEnter
      toCounterPath: Object.freeze([[32.1, 4.1], [31.2, 2.1], [30.4, 0.6]]), // [RT] pNPC p_0..p_2
      exitPath: Object.freeze([[30.8, -1.7], [31.7, -4.2], [40.1, -4.2], [48.6, -4.7]]), // [RT] pNPCE p_1..p_4
      buyPerCustomer: 4, billsPerCustomer: 4, // [GD] = existing customer.* (unchanged); 20 cash per customer
      sellNeedsHeroInZone: 'g2_putCounter',  // [CODE:NPC.onGetGoodsByStack bInDoor] customers take goods only while hero stands in greenTie2
      maxUnverified: 'code=5, frames show >=6 (UNVERIFIED, use 5)',
      firstCashUnverified: 'frame shows 240 after first pickup vs code 20/customer (UNVERIFIED, use code)',
    }),
    stickers: Object.freeze({                // costs = existing process.speed_coin_need[i-1] (unchanged) [GD]
      d1: Object.freeze({ pos: Object.freeze([8.0, 1.8]), cost: 200, effect: 'heroToYouJin', d2Delay: 4, shownAtStartOfS2: false }), // [CODE:DoDiTieOver ak==1] // K2-B v0.1 (2026-10-28 UTC+8, 浩洋批 10:18)
      d2: Object.freeze({ pos: Object.freeze([8.0, 1.8]), cost: 600, effect: 'settle', appearOn: 'milestone' }),                    // [CODE:ak==2 -> ShowGameOver] // K2-B v0.1 (2026-10-28 UTC+8, 浩洋批 10:18)
      d3: Object.freeze({ pos: Object.freeze([7.9, -7.6]), cost: 500, effect: 'displayOnly' }),              // [CODE:ak==3 empty]
      d4: Object.freeze({ pos: Object.freeze([7.8, 7.0]), cost: 500, effect: 'displayOnly' }),               // [CODE:ak==4 empty]
      d5: Object.freeze({ pos: Object.freeze([20.1, 0.8]), cost: 300, effect: 'bothBelts', shownAtStartOfS2: false }),                // [CODE:ak==5 belt1+belt2, +1 leg on table] v1.2.4 (2026-10-20 UTC+8, Jarvis): v1.2.5 (2026-10-20 19:30 UTC+8): z 1.4->0.8 (real-play hero 0.2 off centre gave 4.6% margin; now ~9% at centre), prev SHA 04cc0cdb backed up; v1.2.4b: moved from [22.0, 4.6] so the tile is fully on screen (>=5% margin) with hero at g1 centre; camera unchanged; prev SHA 830dc6ee backed up // K2-B v0.1 (2026-10-28 UTC+8, 浩洋批 10:18)
      d6: Object.freeze({ pos: Object.freeze([22.0, 4.6]), cost: 200, effect: 'unused' }),                   // [CODE] ShowDiTie(6) never called
      firstCashReveal: Object.freeze(['u_guard', 'u_cutter']), // K2-B v0.2
      u_cutter: Object.freeze({ pos: Object.freeze([16.8, 2.8]), building: 'cutter_qierouji', levels: Object.freeze([Object.freeze({ cost: 150, legsPerRaw: 2, timeMul: 0.70 }), Object.freeze({ cost: 200, legsPerRaw: 1, timeMul: 0.50 })]) }), // K2-B v0.2
      u_guard: Object.freeze({ pos: Object.freeze([21.0, -3.2]), cost: 150, effect: 'campfireDog', firePos: Object.freeze([28.4, 4.6]), guardRadius: 3.0, maxBitesInGuard: 1 }), // K2-B v0.2
      u_grill: Object.freeze({ pos: Object.freeze([24.5, 11.2]), building: 'grill_kaorouji', levels: Object.freeze([Object.freeze({ cost: 300, roastMul: 0.75 }), Object.freeze({ cost: 450, roastMul: 0.55 }), Object.freeze({ cost: 650, roastMul: 0.40 })]) }), // K2-B v0.1 (2026-10-28 UTC+8, 浩洋批 10:18)
      u_counter: Object.freeze({ pos: Object.freeze([24.0, 0.7]), building: 'counter_shoumaizhuo', levels: Object.freeze([Object.freeze({ cost: 200, revenueMul: 1.25 }), Object.freeze({ cost: 400, revenueMul: 1.50 }), Object.freeze({ cost: 600, revenueMul: 2.00 })]) }), // K2-B v0.1 (2026-10-28 UTC+8, 浩洋批 10:18)
      speed_fly_coin: 35, max_num: 20,       // [GD] area_data_arr
      payStep: 5,                            // [CODE:CtlPlayer.DoDiTie] each bill = iCoinMianZhi; stops when cash<5; progress kept; walking over also pays
      payDwell: 0.4,
    }),
    milestones: Object.freeze({ cumSpend: Object.freeze([300, 300]), effects: Object.freeze(['heroToYouJin', 'revealSettle']) }), // K2-B v0.2
    belts: Object.freeze({
      belt1_cutterToGrill: Object.freeze({ center: Object.freeze([23.55, 9.25]), rotY: 55, scale: 1.35, path: Object.freeze([[19.6, 7.3], [26.5, 10.8]]) }), // [RT] v1.2.7: path rawBoard->near grill; center mid-path
      belt2_grillToCounter: Object.freeze({ center: Object.freeze([26.5, 5.9]), rotY: 180, path: Object.freeze([[26.5, 7.3], [26.5, 4.2]]) }),          // [RT] chuanSongDai_2 / CtlKaoRou p1,p2
      dropAnim: 'scaleY 0->1 in 0.5s + yellow building_effect', // [CODE:DoShowChuanDongDai1/2] + creative frame 18
      zonesHiddenAfter: Object.freeze(['g4_takeRaw', 'g5_putGrill', 'g6_takeRoast']), // creative frame 19
      autoOn: Object.freeze({ trigger: 'firstSale', delay: 3 }), // K2-B v0.2
    }),
    thief: Object.freeze({
      route: Object.freeze({ den: Object.freeze([34.5, 11.5]), gate: Object.freeze([29.6, 5.4]), steal: Object.freeze([28.2, 2.8]), target: 'counter_shoumaizhuo', lostAt: 'den' }),
      pace: Object.freeze({ biteInterval: 0.5, maxCarry: 3, firstSniff: 1.0, speedIn: 7.0, speedCarry: 5.0, speedFlee: 9.0, shooRadius: 4.0, dropBackFly: 0.35 }),
      waves: Object.freeze({ first: Object.freeze({ afterSaleSec: 6, heroAwayFromG2: 8, minCounter: 4, fallbackSec: 20 }), gap: 12, sizeByCounter: Object.freeze({ lt12: 1, ge12: 2 }), stagger: 0.8, maxConcurrent: 2, skipIfCounterLt: 2, warnLead: 1.5, stopOnSettle: true, edgeHint: Object.freeze({ side: 'auto', inset: 48, icon: 'wolfHead' }) }),
    }),
    allies: 'none',                          // [SPEC 2026-10-20 update] v1.1.7 allies (kuangfu/naima) removed; youjin + lingNai are hero forms
    youjin: Object.freeze({                  // hero form after d1 (CODE:CtlLogicPlayer.DoShowYouJin -> DoHeroType(YOU_JIN)); YouJin.ts NPC is never spawned
      xuan_feng_range: 6, atk: 2, meat_get_rand: 6.5, ani_speed_xuanfeng: 1.3, // [GD] youjin_data
      xuan_feng_time: 720, normal_time: 360,  // [GD] ticks @60Hz -> 12s / 6s
      whirlwindOutsideFenceOnly: true,        // [CODE:OnContactExit SKILL_1/2 outside, SKILL_3 on return]
    }),
    settle: Object.freeze({                  // [CODE:ShowGameOver + DoCameraChange_1717 + CtlWoof.ShowWoof + DoShowLingNai]
      closeMove: true,
      zoomDelta: -5, zoomIn: 0.5, hold: 1, zoomOut: 0.5, // orthoHeight 18 -> 13 -> 18 while moving to camera1 (0.5s)
      toCamera2: 0.5, woofAt: 0.5, camera2Hold: 1, backToStart: 0.5,
      woof: Object.freeze({ pos: Object.freeze([-6.8, 0, -26.2]), model: 'baixiong (giant white bear) scale 6', pop: Object.freeze([0.3, 1.2, 0.3, 1]) }), // [RT] CtlWoof p_1
      showStickers: Object.freeze(['d3', 'd4']),
      heroForm: 'lingNai', lingNaiFx: 2,      // fx_shenji 2s, ATK anim then idle
      ctaAfter: 'showWin -> download(true) right after camera returns (total ~4.0s)', // [CODE:showWin]
    }),
    fail: Object.freeze({ downloadButtonFromFail: 2, forceCtaOnFail: 3 }), // [CODE:CtlFail ShowFail/OnFuHuo]
    /* ===== v1.2.1 additions (2026-10-20 UTC+8; Web explicit unfreeze, previous SHA b994372165b2a753bfce55e5edddfe5a5186e901add20a58db1b18000307948e backed up to _backup_v12_pre/config_v1.2_b9943721.ts). Lines above unchanged. ===== */
    cash: Object.freeze({
      max_coin: 100,                         // [GD] GameData max_coin=100 (bundle.js L17934; DoGreenOver SetiMax(max_coin) L11602) -> bill pile on the cash counter capped at 100 (ref_analysis/mechanics_report.html §3/§7)
      firstPickupPromptBills: 30,            // K2-B v0.2: first pickup prompt at 30 bills = $150
      stackStepMoney: 0.3,                   // [CODE] iHighMoney=0.3 (bundle.js L14454) bill pile layer height
    }),
    attack: Object.freeze({
      sector: true, radius: 5, angle_daXiong: 90, max_atk_xiong: 8, // [GD] dis_atk_fuTou 5 / angle_daXiong 90 / max_atk_xiong 8 (bundle.js L17933-17937); hero swing GetNearAllBear(node, dis_atk_fuTou, angle_daXiong, max_atk_xiong) L10650/L10669 (mechanics_report §16): up to 8 bears per swing, dmg atk_fuTou 2
    }),
    whirlwind: Object.freeze({
      range: 6, dmg: 'combat.atk_fuTou (2)',  // [GD] youjin_data.xuan_feng_range 6; [CODE] DoBeAtkLongJuanFeng(node, R.atk_fuTou) bundle.js L31822-31824 (mechanics_report §16)
      normal_ticks: 360, whirl_ticks: 720, tickHz: 60, // [GD] normal_time / xuan_feng_time; [CODE] 1 tick = 1/60 s setInterval, bundle.js L31647-31649 / L31763-31767 / L31812-31816 -> 6 s normal, 12 s whirlwind, alternating
      meat_get_rand: 6.5,                    // [GD] youjin_data.meat_get_rand (bundle.js L10788-10790)
      /* v1.2.2 (2026-10-20 UTC+8, Web explicit unfreeze; previous SHA f16e1b33997d3be480feb5d509b1fe3335bf8643cd422e15df3a14a1b2b79a87 backed up): per-tick original logic replaces the v1.2.1 0.5 s ring */
      perTick: true,                         // [CODE] UpdateAtkXuanFengZhan bundle.js L31812-31830: every 1/60 tick target = GetNearNotHurtBear(node, 9999); dist < xuan_feng_range -> DoBeAtkLongJuanFeng(atk_fuTou); else MovePos toward it
      speed_xuan_feng: 0.15,                 // [GD] youjin_data.speed_xuan_feng 0.15 (bundle.js L17983) units per 1/60 tick at 60 Hz (= 9 units/s); used by the chase step L31826-31828
      hurtCooldown: 0.1,                     // [CODE] SetHurt bHurt=true, cleared after scheduleOnce 0.1 s (bundle.js L6674-6686); GetNearNotHurtBear skips hurt bears (L7635-7654)
      control: 'joystick',                   // v1.2.3 (2026-10-20 UTC+8, product: player drives the whirlwind, no AI takeover; prev 'ai' in c6cf5be4 backed up) [PENDING creative] 'ai' = whirlwind phase takes over movement (original YouJin AI chases bears, L31826-31828); 'joystick' = player keeps control, only hits bears within range. Single switch.
    }),
    carry: Object.freeze({ stackStepLeg: 1.5, stackStepRaw: 0.3, stackStepRoast: 0.3, stackStepMoney: 0.3,
      counterStackMax: 4, counterStackRows: 4, counterStackCols: 3 }), // v1.2.5 (2026-10-20 UTC+8, creative): sale counter = 1 portion per plated layer, new stack beside when a stack holds counterStackMax; rows x cols stack slots on the counter top (values moved from chain.ts, unchanged); prev SHA 7913bf83 backed up
    // [CODE] iHighTuiRou 1.5 / iHighKaoRou 0.3 / iHighMoney 0.3 (bundle.js L14454-14457); raw uses iHighKaoRou (no separate field found)
    pending: Object.freeze(['hero.speed unit', 'proc.beltCreateNum unit', 'fence.gateOpenMode', 'queue.max (code 5 vs frames >=6)', 'first cash 240 vs 20/customer']),
  }),
});
