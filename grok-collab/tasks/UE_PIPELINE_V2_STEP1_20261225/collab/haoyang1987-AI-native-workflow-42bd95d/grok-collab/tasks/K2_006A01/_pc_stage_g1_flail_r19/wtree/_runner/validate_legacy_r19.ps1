# K2_006A01 G1_FLAIL_r19 EXIT machine gate. Save as UTF-8 WITH BOM so Windows PowerShell 5.1 can parse Chinese literals.
# Rewrites EXIT_G1_FLAIL_r19.json to FAIL if any check fails. Never overwrite r18 EXIT_G1_FLAIL_r18.json / ASK_G1_FLAIL_r18.json / EXIT_G1_FLAIL_r18.validation.json / STATUS.md, r17 EXIT_G1_FLAIL_r17.json / ASK_G1_FLAIL_r17.json / EXIT_G1_FLAIL_r17.validation.json / STATUS.md, r16 EXIT_G1_FLAIL_r16.json / ASK_G1_FLAIL_r16.json / EXIT_G1_FLAIL_r16.validation.json / STATUS.md, r15 EXIT_G1_FLAIL_r15.json / ASK_G1_FLAIL_r15.json / EXIT_G1_FLAIL_r15.validation.json / STATUS.md, r14 EXIT_G1_FLAIL_r14.json / ASK_G1_FLAIL_r14.json / EXIT_G1_FLAIL_r14.validation.json / STATUS.md, r13 EXIT_G1_FLAIL_r13.json / ASK_G1_FLAIL_r13.json / EXIT_G1_FLAIL_r13.validation.json / STATUS.md, r12 EXIT_G1_FLAIL_r12.json / ASK_G1_FLAIL_r12.json / EXIT_G1_FLAIL_r12.validation.json / STATUS.md, r9 EXIT_G1_FLAIL_r9.json / ASK_G1_FLAIL_r9.json, r8 EXIT_G1_FLAIL_r8.json / ASK_G1_FLAIL_r8.json, r7 EXIT_G1_FLAIL_r7.json, r6 EXIT_G1_FLAIL_r6.json, r5 EXIT_G1_FLAIL_r5.json, r4 EXIT_G1_FLAIL_r4.json, r3 EXIT_G1_FLAIL_r3.json, r2 EXIT_G1_FLAIL_r2.json or r1 EXIT_G1_FLAIL.json.
# Never writes into greybox_g1 / greybox_g1_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 / r4 greybox_g1_flail_r4 / r5 greybox_g1_flail_r5 / r6 greybox_g1_flail_r6 / r10 / r11 / r12 / r13 / r14 / r15 / r16 / r17 / r18 or other old trees.
# Fresh evidence must be newer than session start.
# g5: performed=true, muted, wall>=9.0, real end.png, no -autoexit,
# script_sha256_before/after = bdd27e85c106d27ec3e324b6603f089cfd3cb3b43258f0e629c5e97f5c6281df (r7 W path only vs r6 a4e8169d0bf89d9f1c459af693d6fb0ece24d4bc067b1cad43d226115fb63d63; no -autoexit; timing unchanged). Rules AGENTS=62a20e2fb0109303223de45dca7b905c019bdee96cb6f3757e47e9ca1a3e3acd; K2=6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505.
# flail: hand_attachment=true, shot_length_changed=false, ball_location_keyframes=false; flail_bake persistent_disk_cache_verification_completed and saved_work_reopen_verified must both be true.
# furniture_break.json required; hits=0 is honest and allowed (do not fail solely for zero furniture hits).
# mp4 9.0s±0.08 / 270 / 30fps / 800x1000; hits=0; camera not ORTHO; mother SHAs frozen; r4 FAIL EXIT, r3 FAIL EXIT/film, r2 film/EXIT and r1 FAIL EXIT frozen. Host must be Blender 5.2.4.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference='Continue'
if (-not $Root) { $Root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r19' }
if (-not $Phase) { $Phase = 'G1_FLAIL_r19' }

$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expSrc='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
$expR2blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'
$expR2film='493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'
$expR2exit='e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'
$expR2val='feb9e981f64833a899ebc8fb1b5d601ece6ac44727f1ce191be114fe2247e83f'
$expR2status='9b7d86be9f6fd3c80826f5cd3cb1a42b0488f08c7db06673dfa19ebe9bd1b47c'
$expG1Pfilm='80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
$expG1Pexit='db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'
$expG1PexitG5='58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c'
$expG1Pcam='a487f6ebeaa0a58a5ad52d0a2c6f6db67d847c5c83c6189daf4109a4e084f2ca'
$expScript='ae85c7f31bfdd1df6e4c9800deb722559ab81d5d6a80b77169ff5ceefd47155e'  # r19 G5 path-only from r15 1ada70ced4cebb06a67fc28a71cd4939eff7db1b64e7b646b469144ff9469d78
$expScriptBefore=$expScript
$expScriptAfter=$expScript
$expR1exit='24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'
$expR1val='b5515af803fb53ed71ccc349c867c955c3d370044ee55f102a88975c537a0998'
$expR1status='8618c0663c93e9908ffcaaf1fb3642fa61abbbb9c94801e10dd684289108fd3e'
$expR1bak='c7b64ef289fa8b13eee40126918de2cf1d9c5b79a72eee46ab3808e293ee5f00'
$expR3exit='d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7'
$expR3film='d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578'
$expR3blend='c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'
$expR3val='94b901a2387f5111fd5eec25496e316f245dee301f238fa855b7c2d1974a5920'
$expR4exit='085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6'
$expR4val='d39e448b8bad23fc49f3a29d7a6df5c4619d850d13b13178920176ec0651e05d'
$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'
$expR5exit='fe624357adc61e5ef32c97c3d711c69f4786ba508a98ac5ae2178f33e38f7aec'
$expR5val='611ebb29c3ebde246dedceb4cf71007c59d6c8e156352577506822899ad79e02'
$expR5crash='5b8685f0adc904396e29986ff0c9cd5e63c605d38296aa260267b2785d538ca9'
$expR5blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'
$expR6exit='fde83189066359f536a37b08ce95fbe3984ca17e93cdae6feffaed5d0143c092'
$expR6val='2d6a0248ef141c4dd06ae3502f4c5fcecaca8c8524c91cde5f72769809cc88a4'
$expR6blend='c9e24c716adb8532ce81b53b30a459a81d1221a39993697183efcc21e81de466'
$expR7exit='036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce'
$expR7val='396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044'
$expR7blend='78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab'
$expR8exit='ae6f6fee89386e4397287704ca294024efc3d262401f33a7478ecea815396b94'
$expR8val='946cacbc3e7152ca11bf80e02db108efede797d4cbdd79cad1e384b332889314'
$expR8ask='09949375e7176f492c21ae2532fd232e4772dcb7899e9d3fb5321cb1f96f5399'
$expR8blend='e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68'
$expR9exit='baf6953d5b727ff729482ee56aadad9baa50e86a80ec04084c6de4c3553dd579'
$expR9val='165ea9dbf986938a197e213bda43bbb3091c35d1647be9ead90fa9a09e7db935'
$expR9ask='30e642dd014900385269692363200625e72fc071b11ec0b8894b0cb44613ed4a'
$expR9blend='517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10'
$expR10exit='d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a'
$expR10val='1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304'
$expR10ask='39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea'
$expR10blend='16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'
$expR11exit='66fd43b8b81c07e394b66d030c22b873c62536a2a435d8f31ac593a88d10c31c'
$expR11val='f35042d504b1a85dbd791bca9812fec1245c64cb96af1c958b2b25c2a305cd64'
$expR11ask='ec42130f6de288fdbbc18bc081e7fa029480eab37409bb179b20cd27a3ff5017'
$expR11backup='16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'
$expR12blend='86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb'
$expR12exit='4565b1cce5651807f40ed9e42aaf3ca7bf705f9b3cf61814d39e7e47c7a150ea'
$expR12val='eba6db8da35c25f6b3ac8c89b705d92c4f2b9bf8fd3b4146f6a9231f283062f8'
$expR12ask='82f2cb0b3f2c175420103a8ac74db89c218fe9bf0e43c191971d8742317efd05'
$expR12status='c40d061a22dffd1b5b6ecc88ca2aa1707079a8cb02a4cc1402c9ba227327fc9f'
$expR12lockbak='c07eff0fd24485a30d5c105821d53ae3056d56b7a840a10360e3a42630f42fa8'
$expR13blend='86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb'
$expR13exit='1f5a1f65a83372a6eca8b468e53d063c3df67d4e9afb5085e6975565ceb6f0da'
$expR13val='7170e8b1cba892678c6f253f9c73e966affcbfc5ef5129c1feb6c617ffd583c4'
$expR13ask='f904af5a050977c5dc9c17e3c92f0424806b6e44e37f112f51886547ab3f8664'
$expR13status='c2ec3cb42db3606221ec83ae5447ef78310f9b03bb5bc21d18b7b1ee8ee47e11'
$expR13gate='e6327edf49470405cb4890c8d628deaaad624bfd61f946c0539d3a37bac834ca'
$expR13lock='e0a20dbbdbb45623e5c33eac8c732f9976faac441e8d2d7348d14f76e2a86c96'
$expR14blend='2ca173ffe1cb24d26491506b4c0a71f3f46f1140547fbd8991d300c5ba0c01dc'
$expR14exit='e031c8dcd57661bf719f82c9db38b26e0d87bda81dd118ec7b5cb3efe5619d40'
$expR14val='a2e5ab1d8d0fb9a2706a8ea86b8eee80213cecec9de0c366a95e886c677c0e7c'
$expR14ask='7e057e6c38bb278f413bf5aac079d09616aff737c018db6050a6d2f65d9d00b0'
$expR14status='7489f1d35c3d4f614ee07314245db34c6fed72fedc1b58377c1002a32e88eb53'
$expR14gate='5c0b4c3e9b21ad09677e4bd8d7936528904d90c8340dc52c4327da9b5fdec04b'
$expR14geom='7452e25143c766cb85232baa3b6fa2bbea2a458709b1d4304732bcc373951a83'
$expR14fit='14c87e5b5d16657894567c14c55da8c6abfac473a390e4a91d8db78a697dd67d'
$expR14impact='fb272e6261a6b50c1a94a364c3614fb2602e7b6f28a49efa792d618a1a610e29'
$expR14lock='cdb5b10d8b77a305c1542882e0971095216241d9db3c967ad8eccc04b178598f'
$expR15blend='d43e611edfe26617cb717e63e413328b7eb1314b901d76257b810c9e046c6ac7'
$expR15exit='42d411364ce172c43ce96ab5eafd0c80b7f44d4a44c1a839397983ef6c7b2040'
$expR15val='afef286f42bca98ec6e1dd221c231fbc320121a77eeed7272cc9dc626726cf0b'
$expR15ask='84d0617cd0868e23170906f0a6edd5a56e8134d0228d485152d44f0eec3a0270'
$expR15status='4a88e20d684cfb0ebfec4f1a198d0d90f2820d49e43fb73d080ec9e87429c4c0'
$expR15gate='62764ce7e46ad6aaaff198303b43e1f3c4b26a9f0b0460fe47c637ad3100ac1a'
$expR15furn='e760a0d45769834264ce5682be3b0549fcf120b484989be2f3962c13b0ad7c35'
$expR15chair='f8b3d2b350cf1e2448d25fed4f6f58dfff9e6d84f85e4d51cb93a43ac28b021b'
$expR15shard='65c95d4e3631dd668345a1dc61195b8d4ebaf2f562f224fa70a8e053437edf80'
$expR15fit='11f934f66d1c051a58b23d83c1b18a861ca5cfbf0b1706ad7de69a928c379000'
$expR15impact='b9d597864391ed35c812e2d2e03fc0afa078141c3034877b4bc73b6f5724dd22'
$expR15lock='2dc05daa7deb5a0de344863fd37b36dc48eb1a6e4ddcf3fffca4cef3d61f0c8c'
$expR16blend='d43e611edfe26617cb717e63e413328b7eb1314b901d76257b810c9e046c6ac7'
$expR16exit='28ad62b9c5808269c433d7d3d48422bb9e410a85471bba86fc1e5d68455dddc9'
$expR16val='2e689bddbfbdc1c1bda1fa23fd0d90c527b60a2a9d82442de5d215f1705045c1'
$expR16ask='2d1271dc923915e4f6c4faa791aea52dcbf404b20698c9e7f3e6ae77059d424c'
$expR16status='5e4c3f4063cf09286314a61a1f6e706522de43ccc83bb5e9ede47b8d5a97bbb0'
$expR16gate='dc5e213a4d90cc78ae06dc4da055877d54fe00d13cf2f3e739e4cbfd1ca41601'
$expR16chair='4cba319755ae80331ed33e7eafad771c8c9770972306ae13a6f9f8f66ef20ea9'
$expR16land='3c103c0aff4da765542b918c1168622582a87a1cecaab4cedbbef0a2f707ce4b'
$expR16furn='aed5a25fd8db3f0a25cc5abffa76d20765eabebddc7170b0f0f9aa76d4b7be20'
$expR16prereq='f9729fa3c65783b5b63c30e7047d7560f04eed63641e5c803f9cd81597760ac8'
$expR16lock='a9934cc9ec1a145b8cbb0699c1028fbd81d43e03adfe8cfb4fb8b607924da2df'
$expR15lockPath='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\RUNNING.lock.r15_answered_20261124_183419555.bak'
$expR16lockPath='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r16\RUNNING.lock.r16_answered_20261124_212512838.bak'
$expR17blend='9e2391245935758d68f8e1358a8b073db6a9709b62578b946df0ce85d26d9f20'
$expR17exit='e5adbf3cfd0efe8477fbd1b890e071764fab8b80e920258e630feb6b132f026a'
$expR17val='111c0ea725fffac0c54ff6239bb5fb179f4844b3ed7745c8ce60e9cea66251ca'
$expR17ask='10e9648dd94a1e722cd34aba8666298b2fbeb7dddde2c9f14d60cb6231975629'
$expR17status='654b3c259b747bf2f7867a363966e5877e2b94424261dd2cd2393481f7d14e39'
$expR17gate='f3007461ff5159de40c90a7a20238930b0e406a6911d1e676bd1b27e940b2986'
$expR17end='898d9cf3b7a2bed0ef198cc7435da7fe8995178ba9d35c5b92a9ce47e4d73c60'
$expR17pose='e83c49b55356756bdd10e0388e3111f7865d4ecbdc6725bd9400d17a3dd8db2a'
$expR17chair='4bc19453bc4e10164a1267962291ee0d8a69e48d24b8054c835d7898209304f4'
$expR17land='9a87653eded59ec023ca3152984e2738cc29e4c5c23cece856251ffd77c800ba'
$expR17furn='18a6dd7bca9f803a5376b52632e672d1ebcbeb45d50770ba87bb1a4057213348'
$expR17prereq='6d112f670bae0c1d961c7bf8afc3930f4b3536a1c3e507f5e5293c5d931fd7e9'
$expR17impact='07f4dfe9e9761ffee9e04993041c9786c5a6f02e221a4be7c4cc2b5bfb2f5058'
$expR17fit='154f4fe34393beec53866f746b4aef0d6356849536ef548c18a449c679444c5c'
$expR17post='e2fcfa4a47a9d41951c5562851854e775e2197de6dec401ce70e9d4557a09f17'
$expR17lock='82a6a3faa7d923b65d4d758e0e818cbcc632bc4138c8005b0d5bc1ef4bf62197'
$expR17lockPath='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r17\RUNNING.lock.r17_answered_20261124_231843261.bak'
$expR18blend='b9f11bd39e8cea36daf0ac28137187694a279129295c8de86282fdcee2323f99'
$expR18exit='2f4e3aa9b0db2e10269a5b633bdd191331b783db60711927b73d6755af0505e4'
$expR18val='d7cd1f0a9b61cd275d6d6c06766260640ae31782c626279d8aa3c10b5ffeb042'
$expR18ask='06107192e1af3c219e0e094b852343d96c059d7d4e4a130377e18ff0785c8020'
$expR18status='592727c074db73a7ef6525cf2ad83ccf35b9085e2ab10b212b1526ffa98bbcda'
$expR18gate='ed036b3347dc5e2fdd9418045c8fe09628afadce155835d8fc2393a36276f725'
$expR18end='d6a3cefd8da935d67c973306b3ba0038c569bc4036a2084e53d3f53f4c442488'
$expR18chair='bb74d0f054b5e307395a45f686fc1262f71a838ba04a13b131e3efea46b0b68c'
$expR18land='e8e0dd33953377c5357ac657854c3fdcc9988b6f4af053141d8db1edf34e626d'
$expR18furn='90385faa4141276fd716f03921647ed036577e2ec240c9f2cb580c8aaa100547'
$expR18prereq='e1ba0a3c7fbf4cc5b6d8cab1a00089c42bfc8c93e511d1666f01b716eb87b04b'
$expR18impact='af4bd693495c45377c80d2e02aa2e9bcecb0062d8d525447ae55eb338db70577'
$expR18fit='ed96ab6294a0788062b6d5deaebb0542669ad9dbf7ea77836586cf9489d4e266'
$expR18post='b00c96dde6b2ca73fcaf7487b184706397e94a816fd56303919d72d157ac8724'
$expR18lock='0ef125f5fc908dcc60c28a32297cff7b92b8f694a1167640a85d7642d86ab245'
$expR6script='3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902'
$expProv='06d17114bca64474e2d5146339e869fbf86a4b060f6a98ebfd979adace3aa986'
$expAgents='62a20e2fb0109303223de45dca7b905c019bdee96cb6f3757e47e9ca1a3e3acd'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$r1root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
$r2root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2'
$r3root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3'
$r4root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4'
$r5root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5'
$r10root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$r11root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$r12root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12'
$r13root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r13'
$r14root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14'
$r15root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15'
$r16root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r16'
$r17root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r17'
$r18root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r18'
$r9root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
$r8root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$r7root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
$r6root='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$g1proot='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'

$ffprobeCandidates = @(
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'ffprobe'
)

$forbidSessions = @(
  'unknown',
  '01a1cd90-ea40-7052-940b-faa91d4be9e1',
  '01a1d427-6b87-7762-8011-300dd92734bc',
  '01a1d495-2825-7cf1-bef7-dd49dc2db98a',
  '01a1d4f8-7005-7180-9965-20a2f116f3bb',
  '01a1d55e-799e-7fb1-9148-0449626d62df',
  '01a1d0ab-be05-71d3-bc79-b0525fc38f0d',
  '01a1d58c-2245-7892-9d0c-7973c65159f5',
  '01a1d5f0-f940-7b82-bba3-521837043812',
  '01a1d8f4-b7e5-7a20-a735-2dbf6d04e946',
  '01a1dd77-909c-7e80-86d5-d4fd4776feae',
  '01a1ddee-e34e-7273-bcce-13f4c35cb4dc',
  '01a1e482-a9be-7673-9cde-66997152ab18',
  '01a1e415-9c29-73c0-868e-607b72f2ad3e',
  '01a1e3a6-8014-73d2-b193-fc23f65291c8',
  '01a1e336-31dd-75d0-8d4d-93a63d65a9ee',
  '01a1e788-b72c-7c91-8e29-47e7a2971d48',
  '01a1e82c-9a4d-7b83-ab48-1720486e7567',
  '01a1e8e5-aa44-7650-b61f-6355d81e7619',
  '01a1e9ba-ed8e-7c61-bb5c-7ab9152f0d58',
  '01a1f218-2d73-7ba1-b3b0-a4b07f61e3b0',
  '01a20628-2a1d-78d0-8be6-4922355980db',
  '01a206e8-6d91-7af3-acb5-dcfc974486e0',
  '01a207cd-450c-7503-a83e-2d44f98ba8f9',
  '01a20d1f-077d-72a1-a48e-5fde64955a4b',
  '01a20dbb-60c0-76a1-bc94-b785b648408c',
  '01a20e23-4bfe-7cb3-9197-77438456913e'
)

$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList; $checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
function Assert-SafeTarget([string]$p){
  $full = [IO.Path]::GetFullPath($p)
  $forbidden = @(
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r13\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r16\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r17\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r18\',
    'C:\Users\Administrator\k2_scn01\v3e_r9_build\'
  )
  foreach ($f in $forbidden) {
    if ($full.StartsWith($f, [System.StringComparison]::OrdinalIgnoreCase)) { throw "refusing to write outside W: $full" }
  }
}

function Test-RealPng([string]$p,[string]$label){
  if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("$label missing $p"); return $false }
  $fi = Get-Item -LiteralPath $p
  if ($fi.Length -lt 10240) { [void]$fails.Add("$label too small bytes=$($fi.Length)") }
  $fs = [IO.File]::OpenRead($p)
  try {
    $hdr = New-Object byte[] 8
    [void]$fs.Read($hdr,0,8)
    $sig = [byte[]](137,80,78,71,13,10,26,10)
    $ok = $true
    for ($i=0; $i -lt 8; $i++) { if ($hdr[$i] -ne $sig[$i]) { $ok = $false } }
    if (-not $ok) { [void]$fails.Add("$label is not a real PNG"); return $false }
  } finally { $fs.Close() }
  return $true
}


# This-round rules in W must be the current official copies
$agentsFile = Join-Path $Root '_rules\AGENTS.md'
$k2file = Join-Path $Root '_rules\K2.md'
if (-not (Test-Path -LiteralPath $agentsFile)) { [void]$fails.Add('W _rules\AGENTS.md missing') }
else {
  $ag = Get-Sha256 $agentsFile
  if ($ag -ne $expAgents) { [void]$fails.Add("W _rules\AGENTS.md sha=$ag != $expAgents") }
  else { [void]$checked.Add("W AGENTS $ag") }
}
if (-not (Test-Path -LiteralPath $k2file)) { [void]$fails.Add('W _rules\K2.md missing') }
else {
  $k2s = Get-Sha256 $k2file
  if ($k2s -ne $expK2) { [void]$fails.Add("W _rules\K2.md sha=$k2s != $expK2") }
  else { [void]$checked.Add("W K2 $k2s") }
}
# Mother SHA now
$ma = Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm = Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA) { [void]$fails.Add("mother assembled changed: $ma") }
if ($mm -ne $expM) { [void]$fails.Add("mother modules changed: $mm") }

# Blender 5.2.4 host verification (cannot PASS if missing or not 5.2.4)
$expZip='bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c'
$expectBlender='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$bvfile = Join-Path $Root 'qa\blender_version.json'
if (-not (Test-Path -LiteralPath $bvfile)) { [void]$fails.Add('qa\blender_version.json missing') }
else {
  try {
    $bvj = Get-Content $bvfile -Raw -Encoding UTF8 | ConvertFrom-Json
    $bp = [string]$bvj.path
    $bver = [string]$bvj.version
    $bzs = [string]$bvj.zip_sha256
    $bu = [string]$bvj.zip_url
    if ([string]::IsNullOrWhiteSpace($bp)) { [void]$fails.Add('blender_version.json missing path') }
    elseif ($bp -like '*\Blender Foundation\Blender 5.2\blender.exe') { [void]$fails.Add("blender_version.json path is 5.2.1: $bp") }
    elseif ($bp -ne $expectBlender -and -not ($bp.StartsWith('C:\Users\Administrator\blender\blender-5.2.4-windows-x64\', [System.StringComparison]::OrdinalIgnoreCase))) { [void]$fails.Add("blender_version.json path not 5.2.4 portable: $bp") }
    if ([string]::IsNullOrWhiteSpace($bver) -or ($bver -notmatch '5\.2\.4')) { [void]$fails.Add("blender_version.json version=$bver != 5.2.4") }
    if (([string]$bzs).ToLower() -ne $expZip) { [void]$fails.Add("blender_version.json zip_sha256=$bzs") }
    if ([string]::IsNullOrWhiteSpace($bu) -or ($bu -notmatch 'blender-5\.2\.4-windows-x64\.zip')) { [void]$fails.Add("blender_version.json zip_url=$bu") }
    if ($bp -and (Test-Path -LiteralPath $bp)) {
      $verOut = & $bp --version 2>&1 | Out-String
      if ($verOut -notmatch 'Blender 5\.2\.4') { [void]$fails.Add("host --version not 5.2.4: $verOut") }
      else { [void]$checked.Add("blender --version 5.2.4 path=$bp") }
    } elseif ($bp) { [void]$fails.Add("blender path missing on disk: $bp") }
  } catch { [void]$fails.Add("blender_version.json unreadable: $_") }
}
$hr = Join-Path $Root '_mcp\state\host_ready.json'
if (Test-Path -LiteralPath $hr) {
  try {
    $hj = Get-Content $hr -Raw -Encoding UTF8 | ConvertFrom-Json
    $hv = [string]$hj.blender
    if ($hv -and ($hv -notmatch '5\.2\.4')) { [void]$fails.Add("host_ready bpy version=$hv != 5.2.4") }
    elseif ($hv) { [void]$checked.Add("host_ready bpy=$hv") }
  } catch { [void]$fails.Add("host_ready.json unreadable: $_") }
}

$required = @(
  @{check='全片视频'; path='out\K2_006A01_g1_flail_L7.mp4'},
  @{check='flail_setup'; path='qa\flail_setup.json'},
  @{check='flail_bake'; path='qa\flail_bake.json'},
  @{check='keyframe_bake'; path='qa\keyframe_bake.json'},
  @{check='wall_impact'; path='qa\wall_impact.json'},
  @{check='furniture_break'; path='qa\furniture_break.json'},
  @{check='furniture_landing_r19'; path='qa\furniture_landing_r19.json'},
  @{check='matrix_scope_r19'; path='qa\matrix_scope_r19.json'},
  @{check='r17_post_matrices'; path='qa\r17_post_keyframe_matrices.npy'},
  @{check='r18_post_matrices'; path='qa\r18_post_keyframe_matrices.npy'},
  @{check='穿插摘要'; path='qa\K2_006A01_g1_flail_collision_summary.json'},
  @{check='穿插逐帧'; path='qa\K2_006A01_g1_flail_collision_frames.csv'},
  @{check='hero_wall_mesh_overlap'; path='qa\hero_wall_mesh_overlap.json'},
  @{check='skeleton06_offset'; path='qa\skeleton06_offset.json'},
  @{check='collision_validator_manifest'; path='qa\collision_validator_manifest.json'},
  @{check='capsule_definition_provenance'; path='qa\capsule_definition_provenance.json'},
  @{check='俯视S01'; path='out\K2_006A01_g1_flail_top_S01.png'},
  @{check='俯视S02'; path='out\K2_006A01_g1_flail_top_S02.png'},
  @{check='俯视S03'; path='out\K2_006A01_g1_flail_top_S03.png'},
  @{check='俯视总览'; path='out\K2_006A01_g1_flail_top_overview.png'},
  @{check='并排S01'; path='out\compare\K2_006A01_g1_flail_S01_sidebyside.png'},
  @{check='并排S02'; path='out\compare\K2_006A01_g1_flail_S02_sidebyside.png'},
  @{check='并排S03'; path='out\compare\K2_006A01_g1_flail_S03_sidebyside.png'},
  @{check='greybox_review'; path='qa\greybox_review.json'},
  @{check='camera_vs_ref'; path='qa\camera_vs_ref.json'},
  @{check='g5_playback'; path='qa\g5_playback.json'},
  @{check='g5_start'; path='qa\g5_playback\start.png'},
  @{check='g5_end'; path='qa\g5_playback\end.png'},
  @{check='工作复制件'; path='work\K2_006A01_greybox_g1_flail.blend'},
  @{check='母文件开工前 SHA'; path='qa\base_sha_before.json'},
  @{check='母文件收尾后 SHA'; path='qa\base_sha_after.json'},
  @{check='阶段状态'; path='STATUS.md'}
)
# All of these are produced this session and must be fresh
$freshNames = @($required | ForEach-Object { $_.check })

$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') } else { try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') } }

if ($j) {
  if ($HasAsk) {
    [void]$checked.Add('HAS_ASK present; will not promote to PASS')
    if ([string]$j.result -eq 'PASS') { [void]$fails.Add('ASK session cannot be PASS') }
  }
  if (-not $j.stage -or ([string]$j.stage -ne 'G1_FLAIL_r19')) { [void]$fails.Add("EXIT stage=$($j.stage) != G1_FLAIL_r19") }
  if (-not $j.session) { [void]$fails.Add('EXIT session missing') }
  elseif ($forbidSessions -contains ([string]$j.session).ToLower() -or $forbidSessions -contains [string]$j.session) { [void]$fails.Add("forbidden session $($j.session)") }
  # Do not fail just because Codex left result=FAIL for an honest incomplete; runner will keep/override based on evidence.
  # If evidence is complete and checks pass, verdict=PASS even if we don't require Codex result=PASS first? Precedent: if Codex result != PASS, add fail.
  if (-not $HasAsk -and $j.result -ne 'PASS') { [void]$fails.Add("codex result=$($j.result)") }

  $paths = @(); $checks = @()
  if ($j.evidence) {
    foreach ($e in @($j.evidence)) {
      $p = [string]$e.path
      if ($p -and -not [IO.Path]::IsPathRooted($p)) { $p = Join-Path $Root $p }
      $ck = [string]$e.check
      $row = [ordered]@{ check=$ck; path=$p; claimed=$e.sha256; actual=$null; fresh=$null; ok=$false }
      $isFresh = $freshNames -contains $ck
      if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("missing $p") }
      else {
        $row.actual = Get-Sha256 $p
        $row.fresh = ((Get-Item -LiteralPath $p).LastWriteTime -gt $start)
        $claimed = $null; if ($e.sha256) { $claimed = ([string]$e.sha256).ToLower() }
        if (-not $claimed) { [void]$fails.Add("evidence $($e.check) missing sha256") }
        elseif ($row.actual -ne $claimed) { [void]$fails.Add("sha mismatch $p") }
        elseif ($isFresh -and -not $row.fresh) { [void]$fails.Add("stale (older than session) $p") }
        else { $row.ok = $true }
      }
      $paths += $p
      $checks += $ck
      [void]$checked.Add($row)
    }
  } else { [void]$fails.Add('EXIT evidence missing') }

  foreach ($r in $required) {
    $full = Join-Path $Root $r.path
    if (-not (Test-Path -LiteralPath $full)) { [void]$fails.Add("required file missing: $($r.path)") }
    if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $($r.path)") }
    if (-not ($checks | Where-Object { $_ -eq $r.check })) { [void]$fails.Add("required evidence check missing: $($r.check)") }
  }

  # base_sha mother values
  foreach ($bp in @((Join-Path $Root 'qa\base_sha_before.json'), (Join-Path $Root 'qa\base_sha_after.json'))) {
    if (Test-Path $bp) {
      $txt = Get-Content $bp -Raw -Encoding UTF8
      if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") }
      if ($txt -notmatch $expM) { [void]$fails.Add("$bp lacks mother modules sha") }
    }
  }

  # EXIT base_sha_before/after objects if present
  foreach ($prop in @('base_sha_before','base_sha_after')) {
    if ($j.PSObject.Properties.Name -contains $prop -and $j.$prop) {
      $b = $j.$prop
      $a = $null; $m = $null
      if ($b.assembled) { $a = ([string]$b.assembled).ToLower() }
      if ($b.modules) { $m = ([string]$b.modules).ToLower() }
      if ($a -and $a -ne $expA) { [void]$fails.Add("EXIT $prop assembled=$a") }
      if ($m -and $m -ne $expM) { [void]$fails.Add("EXIT $prop modules=$m") }
    }
  }
}

# Frozen old G1_PHYS tree
function Check-Frozen([string]$p, [string]$exp, [string]$label) {
  if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("$label missing $p"); return }
  $got = Get-Sha256 $p
  if ($got -ne $exp.ToLower()) { [void]$fails.Add("$label mutated sha=$got != lock=$exp") }
  else { [void]$checked.Add("$label frozen ok") }
}
Check-Frozen (Join-Path $g1proot 'work\K2_006A01_greybox_g1_phys.blend') $expSrc 'G1_PHYS blend'
Check-Frozen (Join-Path $g1proot 'out\K2_006A01_g1_phys_L7.mp4') $expG1Pfilm 'G1_PHYS film'
Check-Frozen (Join-Path $g1proot 'EXIT_G1_PHYS.json') $expG1Pexit 'G1_PHYS EXIT'
Check-Frozen (Join-Path $g1proot 'EXIT_G1_PHYS_G5.json') $expG1PexitG5 'G1_PHYS EXIT_G5'
Check-Frozen (Join-Path $g1proot 'qa\camera_vs_ref.json') $expG1Pcam 'G1_PHYS camera_vs_ref'
Check-Frozen (Join-Path $r1root 'EXIT_G1_FLAIL.json') $expR1exit 'r1 FAIL EXIT'
Check-Frozen (Join-Path $r1root 'EXIT_G1_FLAIL.validation.json') $expR1val 'r1 validation'
Check-Frozen (Join-Path $r1root 'STATUS.md') $expR1status 'r1 STATUS'
Check-Frozen (Join-Path $r1root 'EXIT_G1_FLAIL.json.bak_20261113_234157') $expR1bak 'r1 EXIT bak'
Check-Frozen (Join-Path $r2root 'work\K2_006A01_greybox_g1_flail.blend') $expR2blend 'r2 work blend'
Check-Frozen (Join-Path $r2root 'out\K2_006A01_g1_flail_L7.mp4') $expR2film 'r2 film'
Check-Frozen (Join-Path $r2root 'EXIT_G1_FLAIL_r2.json') $expR2exit 'r2 EXIT'
Check-Frozen (Join-Path $r2root 'EXIT_G1_FLAIL_r2.validation.json') $expR2val 'r2 validation'
Check-Frozen (Join-Path $r2root 'STATUS.md') $expR2status 'r2 STATUS'
Check-Frozen (Join-Path $r3root 'EXIT_G1_FLAIL_r3.json') $expR3exit 'r3 FAIL EXIT'
Check-Frozen (Join-Path $r3root 'out\K2_006A01_g1_flail_L7.mp4') $expR3film 'r3 film'
Check-Frozen (Join-Path $r3root 'work\K2_006A01_greybox_g1_flail.blend') $expR3blend 'r3 work blend'
Check-Frozen (Join-Path $r3root 'EXIT_G1_FLAIL_r3.validation.json') $expR3val 'r3 validation'
Check-Frozen (Join-Path $r4root 'EXIT_G1_FLAIL_r4.json') $expR4exit 'r4 FAIL EXIT'
Check-Frozen (Join-Path $r4root 'EXIT_G1_FLAIL_r4.validation.json') $expR4val 'r4 validation'
Check-Frozen (Join-Path $r4root 'work\K2_006A01_greybox_g1_flail.blend') $expR4blend 'r4 work blend'
Check-Frozen (Join-Path $r5root 'EXIT_G1_FLAIL_r5.json') $expR5exit 'r5 FAIL EXIT'
Check-Frozen (Join-Path $r5root 'EXIT_G1_FLAIL_r5.validation.json') $expR5val 'r5 validation'
Check-Frozen (Join-Path $r5root 'logs\blender_5.2.4_r5_access_violation.crash.txt') $expR5crash 'r5 crash log'
Check-Frozen (Join-Path $r5root 'work\K2_006A01_greybox_g1_flail.blend') $expR5blend 'r5 work blend'
Check-Frozen (Join-Path $r6root 'EXIT_G1_FLAIL_r6.json') $expR6exit 'r6 FAIL EXIT'
Check-Frozen (Join-Path $r6root 'EXIT_G1_FLAIL_r6.validation.json') $expR6val 'r6 validation'
Check-Frozen (Join-Path $r6root 'work\K2_006A01_greybox_g1_flail.blend') $expR6blend 'r6 work blend'
Check-Frozen (Join-Path $r7root 'EXIT_G1_FLAIL_r7.json') $expR7exit 'r7 FAIL EXIT'
Check-Frozen (Join-Path $r7root 'EXIT_G1_FLAIL_r7.validation.json') $expR7val 'r7 validation'
Check-Frozen (Join-Path $r7root 'work\K2_006A01_greybox_g1_flail.blend') $expR7blend 'r7 work blend'
Check-Frozen (Join-Path $r8root 'EXIT_G1_FLAIL_r8.json') $expR8exit 'r8 ASK EXIT'
Check-Frozen (Join-Path $r8root 'EXIT_G1_FLAIL_r8.validation.json') $expR8val 'r8 validation'
Check-Frozen (Join-Path $r8root 'ASK_G1_FLAIL_r8.json') $expR8ask 'r8 ASK'
Check-Frozen (Join-Path $r8root 'work\K2_006A01_greybox_g1_flail.blend') $expR8blend 'r8 work blend'
Check-Frozen (Join-Path $r9root 'EXIT_G1_FLAIL_r9.json') $expR9exit 'r9 ASK EXIT'
Check-Frozen (Join-Path $r9root 'EXIT_G1_FLAIL_r9.validation.json') $expR9val 'r9 validation'
Check-Frozen (Join-Path $r9root 'ASK_G1_FLAIL_r9.json') $expR9ask 'r9 ASK'
Check-Frozen (Join-Path $r9root 'work\K2_006A01_greybox_g1_flail.blend') $expR9blend 'r9 work blend'
Check-Frozen (Join-Path $r10root 'EXIT_G1_FLAIL_r10.json') $expR10exit 'r10 ASK EXIT'
Check-Frozen (Join-Path $r10root 'EXIT_G1_FLAIL_r10.validation.json') $expR10val 'r10 validation'
Check-Frozen (Join-Path $r10root 'ASK_G1_FLAIL_r10.json') $expR10ask 'r10 ASK'
Check-Frozen (Join-Path $r10root 'work\K2_006A01_greybox_g1_flail.blend') $expR10blend 'r10 work blend'
if (Test-Path -LiteralPath (Join-Path $r10root 'RUNNING.lock')) { [void]$fails.Add('r10 live RUNNING.lock reappeared') }
Check-Frozen (Join-Path $r11root 'EXIT_G1_FLAIL_r11.json') $expR11exit 'r11 ASK EXIT'
Check-Frozen (Join-Path $r11root 'EXIT_G1_FLAIL_r11.validation.json') $expR11val 'r11 validation'
Check-Frozen (Join-Path $r11root 'ASK_G1_FLAIL_r11.json') $expR11ask 'r11 ASK'
Check-Frozen (Join-Path $r11root 'backups\20261117_214548\work\K2_006A01_greybox_g1_flail.blend') $expR11backup 'r11 preconversion backup'
if (Test-Path -LiteralPath (Join-Path $r11root 'RUNNING.lock')) { [void]$fails.Add('r11 live RUNNING.lock reappeared') }
Check-Frozen (Join-Path $r12root 'work\K2_006A01_greybox_g1_flail.blend') $expR12blend 'r12 work blend'
Check-Frozen (Join-Path $r12root 'EXIT_G1_FLAIL_r12.json') $expR12exit 'r12 ASK EXIT'
Check-Frozen (Join-Path $r12root 'EXIT_G1_FLAIL_r12.validation.json') $expR12val 'r12 validation'
Check-Frozen (Join-Path $r12root 'ASK_G1_FLAIL_r12.json') $expR12ask 'r12 ASK'
Check-Frozen (Join-Path $r12root 'STATUS.md') $expR12status 'r12 STATUS'
Check-Frozen (Join-Path $r12root 'RUNNING.lock.r12_closed_frozen_20261119_142011926.bak') $expR12lockbak 'r12 frozen lock archive'
if (Test-Path -LiteralPath (Join-Path $r12root 'RUNNING.lock')) { [void]$fails.Add('r12 live RUNNING.lock reappeared') }
Check-Frozen (Join-Path $r13root 'work\K2_006A01_greybox_g1_flail.blend') $expR13blend 'r13 work blend'
Check-Frozen (Join-Path $r13root 'EXIT_G1_FLAIL_r13.json') $expR13exit 'r13 ASK EXIT'
Check-Frozen (Join-Path $r13root 'EXIT_G1_FLAIL_r13.validation.json') $expR13val 'r13 validation'
Check-Frozen (Join-Path $r13root 'ASK_G1_FLAIL_r13.json') $expR13ask 'r13 ASK'
Check-Frozen (Join-Path $r13root 'STATUS.md') $expR13status 'r13 STATUS'
Check-Frozen (Join-Path $r13root 'EXIT_G1_FLAIL_r13.runner_gate.json') $expR13gate 'r13 runner_gate'
if (Test-Path -LiteralPath (Join-Path $r13root 'RUNNING.lock')) { [void]$fails.Add('r13 live RUNNING.lock reappeared') }
$arch = Join-Path $Root 'logs\r13_lock_archive.txt'
if (Test-Path -LiteralPath $arch) {
  $bakPath = ([IO.File]::ReadAllText($arch)).Trim()
  if (-not (Test-Path -LiteralPath $bakPath)) { [void]$fails.Add("r13 lock archive missing $bakPath") }
  else {
    $got = Get-Sha256 $bakPath
    if ($got -ne $expR13lock) { [void]$fails.Add("r13 lock archive mutated sha=$got") }
    else { [void]$checked.Add('r13 waiting_ask lock rename-only archive frozen ok') }
  }
} else { [void]$fails.Add('r13 lock archive path file missing') }

Check-Frozen (Join-Path $r14root 'work\K2_006A01_greybox_g1_flail.blend') $expR14blend 'r14 work blend'
Check-Frozen (Join-Path $r14root 'EXIT_G1_FLAIL_r14.json') $expR14exit 'r14 ASK EXIT'
Check-Frozen (Join-Path $r14root 'EXIT_G1_FLAIL_r14.validation.json') $expR14val 'r14 validation'
Check-Frozen (Join-Path $r14root 'ASK_G1_FLAIL_r14.json') $expR14ask 'r14 ASK'
Check-Frozen (Join-Path $r14root 'STATUS.md') $expR14status 'r14 STATUS'
Check-Frozen (Join-Path $r14root 'EXIT_G1_FLAIL_r14.runner_gate.json') $expR14gate 'r14 runner_gate'
Check-Frozen (Join-Path $r14root 'qa\wall_geometry_r14.json') $expR14geom 'r14 wall geometry'
Check-Frozen (Join-Path $r14root 'qa\wall_fragment_fit.json') $expR14fit 'r14 fragment fit'
Check-Frozen (Join-Path $r14root 'qa\wall_impact.json') $expR14impact 'r14 wall impact'
if (Test-Path -LiteralPath (Join-Path $r14root 'RUNNING.lock')) { [void]$fails.Add('r14 live RUNNING.lock reappeared') }
$arch14 = Join-Path $Root 'logs\r14_lock_archive.txt'
if (Test-Path -LiteralPath $arch14) {
  $bakPath14 = ([IO.File]::ReadAllText($arch14)).Trim()
  if (-not (Test-Path -LiteralPath $bakPath14)) { [void]$fails.Add("r14 lock archive missing $bakPath14") }
  else {
    $got14 = Get-Sha256 $bakPath14
    if ($got14 -ne $expR14lock) { [void]$fails.Add("r14 lock archive mutated sha=$got14") }
    else { [void]$checked.Add('r14 waiting_ask lock rename-only archive frozen ok') }
  }
} else { [void]$fails.Add('r14 lock archive path file missing') }

Check-Frozen (Join-Path $r15root 'work\K2_006A01_greybox_g1_flail.blend') $expR15blend 'r15 work blend'
Check-Frozen (Join-Path $r15root 'EXIT_G1_FLAIL_r15.json') $expR15exit 'r15 ASK EXIT'
Check-Frozen (Join-Path $r15root 'EXIT_G1_FLAIL_r15.validation.json') $expR15val 'r15 validation'
Check-Frozen (Join-Path $r15root 'ASK_G1_FLAIL_r15.json') $expR15ask 'r15 ASK'
Check-Frozen (Join-Path $r15root 'STATUS.md') $expR15status 'r15 STATUS'
Check-Frozen (Join-Path $r15root 'EXIT_G1_FLAIL_r15.runner_gate.json') $expR15gate 'r15 runner_gate'
Check-Frozen (Join-Path $r15root 'qa\furniture_break.json') $expR15furn 'r15 furniture break'
Check-Frozen (Join-Path $r15root 'qa\chair_contact_witness_r15.json') $expR15chair 'r15 chair witness'
Check-Frozen (Join-Path $r15root 'qa\wall_shard_front_r15.json') $expR15shard 'r15 wall shard front'
Check-Frozen (Join-Path $r15root 'qa\wall_fragment_fit.json') $expR15fit 'r15 fragment fit'
Check-Frozen (Join-Path $r15root 'qa\wall_impact.json') $expR15impact 'r15 wall impact'
if (Test-Path -LiteralPath (Join-Path $r15root 'RUNNING.lock')) { [void]$fails.Add('r15 live RUNNING.lock reappeared') }
$arch15 = Join-Path $Root 'logs\r15_lock_archive.txt'
if (Test-Path -LiteralPath $arch15) {
  $bakPath15 = ([IO.File]::ReadAllText($arch15)).Trim()
  if (-not (Test-Path -LiteralPath $bakPath15)) { [void]$fails.Add("r15 lock archive missing $bakPath15") }
  else {
    $got15 = Get-Sha256 $bakPath15
    if ($got15 -ne $expR15lock) { [void]$fails.Add("r15 lock archive mutated sha=$got15") }
    else { [void]$checked.Add('r15 waiting_ask lock rename-only archive frozen ok') }
  }
} else {
  # new W may not carry r16's log pointer; fall back to the known rename-only path
  if (Test-Path -LiteralPath $expR15lockPath) {
    $got15 = Get-Sha256 $expR15lockPath
    if ($got15 -ne $expR15lock) { [void]$fails.Add("r15 lock archive mutated sha=$got15") }
    else { [void]$checked.Add('r15 waiting_ask lock rename-only archive frozen ok (known path)') }
  } else { [void]$fails.Add('r15 lock archive path file missing') }
}

Check-Frozen (Join-Path $r16root 'work\K2_006A01_greybox_g1_flail.blend') $expR16blend 'r16 work blend'
Check-Frozen (Join-Path $r16root 'EXIT_G1_FLAIL_r16.json') $expR16exit 'r16 ASK EXIT'
Check-Frozen (Join-Path $r16root 'EXIT_G1_FLAIL_r16.validation.json') $expR16val 'r16 validation'
Check-Frozen (Join-Path $r16root 'ASK_G1_FLAIL_r16.json') $expR16ask 'r16 ASK'
Check-Frozen (Join-Path $r16root 'STATUS.md') $expR16status 'r16 STATUS'
Check-Frozen (Join-Path $r16root 'EXIT_G1_FLAIL_r16.runner_gate.json') $expR16gate 'r16 runner_gate'
Check-Frozen (Join-Path $r16root 'qa\chair_release_r16.json') $expR16chair 'r16 chair release'
Check-Frozen (Join-Path $r16root 'qa\furniture_landing_r16.json') $expR16land 'r16 furniture landing'
Check-Frozen (Join-Path $r16root 'qa\furniture_break.json') $expR16furn 'r16 furniture break'
Check-Frozen (Join-Path $r16root 'qa\prerequisite_verdict_r16.json') $expR16prereq 'r16 prerequisite verdict'
if (Test-Path -LiteralPath (Join-Path $r16root 'RUNNING.lock')) { [void]$fails.Add('r16 live RUNNING.lock reappeared') }
$arch16 = Join-Path $Root 'logs\r16_lock_archive.txt'
if (Test-Path -LiteralPath $arch16) {
  $bakPath16 = ([IO.File]::ReadAllText($arch16)).Trim()
  if (-not (Test-Path -LiteralPath $bakPath16)) { [void]$fails.Add("r16 lock archive missing $bakPath16") }
  else {
    $got16 = Get-Sha256 $bakPath16
    if ($got16 -ne $expR16lock) { [void]$fails.Add("r16 lock archive mutated sha=$got16") }
    else { [void]$checked.Add('r16 waiting_ask lock rename-only archive frozen ok') }
  }
} else {
  if (Test-Path -LiteralPath $expR16lockPath) {
    $got16 = Get-Sha256 $expR16lockPath
    if ($got16 -ne $expR16lock) { [void]$fails.Add("r16 lock archive mutated sha=$got16") }
    else { [void]$checked.Add('r16 waiting_ask lock rename-only archive frozen ok (known path)') }
  } else { [void]$fails.Add('r16 lock archive path file missing') }
}

Check-Frozen (Join-Path $r17root 'work\K2_006A01_greybox_g1_flail.blend') $expR17blend 'r17 work blend'
Check-Frozen (Join-Path $r17root 'EXIT_G1_FLAIL_r17.json') $expR17exit 'r17 ASK EXIT'
Check-Frozen (Join-Path $r17root 'EXIT_G1_FLAIL_r17.validation.json') $expR17val 'r17 validation'
Check-Frozen (Join-Path $r17root 'ASK_G1_FLAIL_r17.json') $expR17ask 'r17 ASK'
Check-Frozen (Join-Path $r17root 'STATUS.md') $expR17status 'r17 STATUS'
Check-Frozen (Join-Path $r17root 'EXIT_G1_FLAIL_r17.runner_gate.json') $expR17gate 'r17 runner_gate'
Check-Frozen (Join-Path $r17root 'qa\end_support_r17.json') $expR17end 'r17 end support'
Check-Frozen (Join-Path $r17root 'qa\chair_pose_r17.json') $expR17pose 'r17 chair pose'
Check-Frozen (Join-Path $r17root 'qa\chair_release_r17.json') $expR17chair 'r17 chair release'
Check-Frozen (Join-Path $r17root 'qa\furniture_landing_r17.json') $expR17land 'r17 furniture landing'
Check-Frozen (Join-Path $r17root 'qa\furniture_break.json') $expR17furn 'r17 furniture break'
Check-Frozen (Join-Path $r17root 'qa\prerequisite_verdict_r17.json') $expR17prereq 'r17 prerequisite verdict'
Check-Frozen (Join-Path $r17root 'qa\wall_impact.json') $expR17impact 'r17 wall impact'
Check-Frozen (Join-Path $r17root 'qa\wall_fragment_fit.json') $expR17fit 'r17 fragment fit'
Check-Frozen (Join-Path $r17root 'qa\post_keyframe_matrices.npy') $expR17post 'r17 post matrices'
$r17postCopy = Join-Path $Root 'qa\r17_post_keyframe_matrices.npy'
if (Test-Path -LiteralPath $r17postCopy) {
  $gotPost = Get-Sha256 $r17postCopy
  if ($gotPost -ne $expR17post) { [void]$fails.Add("r19 copy of r17 post matrices mutated sha=$gotPost") }
  else { [void]$checked.Add('r19 qa/r17_post_keyframe_matrices.npy matches frozen r17 post') }
}
if (Test-Path -LiteralPath (Join-Path $r17root 'RUNNING.lock')) { [void]$fails.Add('r17 live RUNNING.lock reappeared') }
$arch17 = Join-Path $Root 'logs\r17_lock_archive.txt'
if (Test-Path -LiteralPath $arch17) {
  $bakPath17 = ([IO.File]::ReadAllText($arch17)).Trim()
  if (-not (Test-Path -LiteralPath $bakPath17)) { [void]$fails.Add("r17 lock archive missing $bakPath17") }
  else {
    $got17 = Get-Sha256 $bakPath17
    if ($got17 -ne $expR17lock) { [void]$fails.Add("r17 lock archive mutated sha=$got17") }
    else { [void]$checked.Add('r17 waiting_ask lock rename-only archive frozen ok') }
  }
} else {
  if (Test-Path -LiteralPath $expR17lockPath) {
    $got17 = Get-Sha256 $expR17lockPath
    if ($got17 -ne $expR17lock) { [void]$fails.Add("r17 lock archive mutated sha=$got17") }
    else { [void]$checked.Add('r17 waiting_ask lock rename-only archive frozen ok (known path)') }
  } else { [void]$fails.Add('r17 lock archive path file missing') }
}

Check-Frozen (Join-Path $r18root 'work\K2_006A01_greybox_g1_flail.blend') $expR18blend 'r18 work blend'
Check-Frozen (Join-Path $r18root 'EXIT_G1_FLAIL_r18.json') $expR18exit 'r18 ASK EXIT'
Check-Frozen (Join-Path $r18root 'EXIT_G1_FLAIL_r18.validation.json') $expR18val 'r18 validation'
Check-Frozen (Join-Path $r18root 'ASK_G1_FLAIL_r18.json') $expR18ask 'r18 ASK'
Check-Frozen (Join-Path $r18root 'STATUS.md') $expR18status 'r18 STATUS'
Check-Frozen (Join-Path $r18root 'EXIT_G1_FLAIL_r18.runner_gate.json') $expR18gate 'r18 runner_gate'
Check-Frozen (Join-Path $r18root 'qa\end_support_r18.json') $expR18end 'r18 end support'
Check-Frozen (Join-Path $r18root 'qa\chair_release_r18.json') $expR18chair 'r18 chair release'
Check-Frozen (Join-Path $r18root 'qa\furniture_landing_r18.json') $expR18land 'r18 furniture landing'
Check-Frozen (Join-Path $r18root 'qa\furniture_break.json') $expR18furn 'r18 furniture break'
Check-Frozen (Join-Path $r18root 'qa\prerequisite_verdict_r18.json') $expR18prereq 'r18 prerequisite verdict'
Check-Frozen (Join-Path $r18root 'qa\wall_impact.json') $expR18impact 'r18 wall impact'
Check-Frozen (Join-Path $r18root 'qa\wall_fragment_fit.json') $expR18fit 'r18 fragment fit'
Check-Frozen (Join-Path $r18root 'qa\post_keyframe_matrices.npy') $expR18post 'r18 post matrices'
$r18postCopy = Join-Path $Root 'qa\r18_post_keyframe_matrices.npy'
if (Test-Path -LiteralPath $r18postCopy) {
  $gotR18Post = Get-Sha256 $r18postCopy
  if ($gotR18Post -ne $expR18post) { [void]$fails.Add("r19 copy of r18 post matrices mutated sha=$gotR18Post") }
  else { [void]$checked.Add('r19 qa/r18_post_keyframe_matrices.npy matches frozen r18 post') }
} else { [void]$fails.Add('r19 qa/r18_post_keyframe_matrices.npy missing') }
if (Test-Path -LiteralPath (Join-Path $r18root 'RUNNING.lock')) { [void]$fails.Add('r18 live RUNNING.lock reappeared') }
$arch18 = Join-Path $Root 'logs\r18_lock_archive.txt'
if (Test-Path -LiteralPath $arch18) {
  $bakPath18 = ([IO.File]::ReadAllText($arch18)).Trim()
  if (-not (Test-Path -LiteralPath $bakPath18)) { [void]$fails.Add("r18 lock archive missing $bakPath18") }
  else {
    $got18 = Get-Sha256 $bakPath18
    if ($got18 -ne $expR18lock) { [void]$fails.Add("r18 lock archive mutated sha=$got18") }
    else { [void]$checked.Add('r18 waiting_ask lock rename-only archive frozen ok') }
  }
} else { [void]$fails.Add('r18 lock archive path file missing') }

# collision hits=0
$col = Join-Path $Root 'qa\K2_006A01_g1_flail_collision_summary.json'
if (Test-Path $col) {
  try {
    $cj = Get-Content $col -Raw -Encoding UTF8 | ConvertFrom-Json
    $hits = $null
    if ($null -ne $cj.hits) { $hits = [int]$cj.hits }
    elseif ($null -ne $cj.hit_count) { $hits = [int]$cj.hit_count }
    elseif ($null -ne $cj.illegal_total) { $hits = [int]$cj.illegal_total }
    if ($null -eq $hits) { [void]$fails.Add('collision summary hits is null (null is not 0)') }
    elseif ($hits -ne 0) { [void]$fails.Add("collision hits=$hits") }
    else { [void]$checked.Add('collision hits=0') }
    $rev = $cj.revalidation_completed
    if ($null -eq $rev) { [void]$fails.Add('collision summary missing revalidation_completed') }
    elseif (-not ([bool]$rev -or [string]$rev -eq 'true')) { [void]$fails.Add("revalidation_completed=$rev (must be true; null is not 0)") }
    else { [void]$checked.Add('collision revalidation_completed=true') }
    $cands = @(Get-ChildItem -LiteralPath (Join-Path $Root 'ref\collision_validator') -Filter 'r6_collision.py' -Recurse -ErrorAction SilentlyContinue)
    if ($cands) {
      $cs = Get-FileHash $cands[0].FullName -Algorithm SHA256
      if ($cs.Hash.ToLower() -ne $expR6script) { [void]$fails.Add("r6_collision.py copy sha=$($cs.Hash.ToLower()) != $expR6script") }
      else { [void]$checked.Add('r6_collision.py copy SHA matches frozen source') }
    }
    $offp = Join-Path $Root 'qa\skeleton06_offset.json'
    if (Test-Path $offp) {
      try {
        $oj = Get-Content $offp -Raw -Encoding UTF8 | ConvertFrom-Json
        $xb = $null; $xa = $null
        if ($null -ne $oj.x_before) { $xb = [double]$oj.x_before } elseif ($null -ne $oj.before_x) { $xb = [double]$oj.before_x }
        if ($null -ne $oj.x_after) { $xa = [double]$oj.x_after } elseif ($null -ne $oj.after_x) { $xa = [double]$oj.after_x }
        if ($null -eq $xb -or $null -eq $xa) { [void]$fails.Add('skeleton06_offset missing x_before/x_after') }
        else {
          if (([math]::Abs($xb - 20.393) -gt 0.0005) -and ([math]::Abs($xb - 20.39299964904785) -gt 0.0005)) { [void]$fails.Add("skeleton06 x_before=$xb (must remain 20.393; no further retreat)") }
          if (([math]::Abs($xa - 20.393) -gt 0.0005) -and ([math]::Abs($xa - 20.39299964904785) -gt 0.0005)) { [void]$fails.Add("skeleton06 x_after=$xa (must remain 20.393; no further retreat)") }
          else { [void]$checked.Add('skeleton06 X remains 20.393') }
        }
        foreach ($pair in @(@('y_before','y_after'),@('z_before','z_after'))) {
          $pb=$pair[0]; $pa=$pair[1]
          if (($oj.PSObject.Properties.Name -contains $pb) -and ($oj.PSObject.Properties.Name -contains $pa) -and $null -ne $oj.$pb -and $null -ne $oj.$pa) {
            if ([math]::Abs([double]$oj.$pb - [double]$oj.$pa) -gt 1e-6) { [void]$fails.Add("skeleton06 $($pb)/$($pa) changed") }
          }
        }
      } catch { [void]$fails.Add('skeleton06_offset unreadable') }
    }
  } catch { [void]$fails.Add('collision summary unreadable') }
}

# camera not ORTHO
$cam = Join-Path $Root 'qa\camera_vs_ref.json'
if (Test-Path $cam) {
  try {
    $cv = Get-Content $cam -Raw -Encoding UTF8 | ConvertFrom-Json
    $cls = [string]$cv.film_camera_class
    $ortho = $cv.is_straight_down_ortho
    if ([string]::IsNullOrWhiteSpace($cls)) { [void]$fails.Add('camera_vs_ref missing film_camera_class') }
    elseif ($cls -match '(?i)ortho') { [void]$fails.Add("film_camera_class=$cls is ortho") }
    if ($null -eq $ortho) { [void]$fails.Add('camera_vs_ref missing is_straight_down_ortho') }
    elseif ([bool]$ortho) { [void]$fails.Add('camera_vs_ref is_straight_down_ortho=true') }
    if ($cv.shots) {
      foreach ($sh in @($cv.shots)) {
        $sc = [string]$sh.film_camera_class
        if ($sc -and ($sc -match '(?i)ortho')) { [void]$fails.Add("shot $($sh.id) film_camera_class=$sc is ortho") }
        if ($null -ne $sh.is_straight_down_ortho -and [bool]$sh.is_straight_down_ortho) { [void]$fails.Add("shot $($sh.id) is_straight_down_ortho=true") }
      }
    }
    [void]$checked.Add("camera class=$cls ortho=$ortho")
  } catch { [void]$fails.Add('camera_vs_ref unreadable') }
}

# flail_setup flags
$fs = Join-Path $Root 'qa\flail_setup.json'
if (Test-Path $fs) {
  try {
    $fj = Get-Content $fs -Raw -Encoding UTF8 | ConvertFrom-Json
    $sl = $fj.shot_length_changed
    $bk = $fj.ball_location_keyframes
    $ha = $fj.hand_attachment
    $gp = [string]$fj.grip_parent
    $gh = $fj.grip_world_height_m
    if ($null -eq $sl) { [void]$fails.Add('flail_setup missing shot_length_changed') }
    elseif ([bool]$sl -or [string]$sl -eq 'true') { [void]$fails.Add("shot_length_changed=$sl (must be false)") }
    if ($null -eq $bk) { [void]$fails.Add('flail_setup missing ball_location_keyframes') }
    # r11: Bake to Keyframes is required; true is expected. Old false-only ban was against hand-keying, not this conversion.
    if ($null -eq $ha) { [void]$fails.Add('flail_setup missing hand_attachment') }
    elseif (-not ([bool]$ha -or [string]$ha -eq 'true')) { [void]$fails.Add("hand_attachment=$ha (must be true)") }
    if ([string]::IsNullOrWhiteSpace($gp)) { [void]$fails.Add('flail_setup missing grip_parent') }
    if ($null -eq $gh) { [void]$fails.Add('flail_setup missing grip_world_height_m') }
    [void]$checked.Add("flail_setup hand_attachment=$ha grip_parent=$gp shot_length_changed=$sl ball_location_keyframes=$bk")
  } catch { [void]$fails.Add('flail_setup unreadable') }
}


# r11: is_outdated / saved-work reopen is NOT a PASS/FAIL hard gate. Record only if present.
$fbake = Join-Path $Root 'qa\flail_bake.json'
if (Test-Path $fbake) {
  try {
    $bj = Get-Content $fbake -Raw -Encoding UTF8 | ConvertFrom-Json
    [void]$checked.Add(("flail_bake recorded is_outdated/reopen fields present={0}" -f [bool]$bj))
  } catch { [void]$fails.Add('flail_bake unreadable') }
}
# keyframe bake conversion (r11 hard gate for a full PASS)
$kb = Join-Path $Root 'qa\keyframe_bake.json'
if (Test-Path $kb) {
  try {
    $kj = Get-Content $kb -Raw -Encoding UTF8 | ConvertFrom-Json
    $okm = $kj.matrices_match
    if ($null -eq $okm) { $okm = $kj.pre_post_matrices_consistent }
    if ($null -eq $okm) { [void]$fails.Add('keyframe_bake missing matrices_match / pre_post_matrices_consistent') }
    elseif (-not ([bool]$okm -or [string]$okm -eq 'true')) { [void]$fails.Add("keyframe_bake matrices_match=$okm") }
    else { [void]$checked.Add('keyframe_bake matrices consistent') }
    if ($kj.resimulated -eq $true -or [string]$kj.resimulated -eq 'true') { [void]$fails.Add('keyframe_bake resimulated=true not allowed') }
    if ($kj.hand_keyed -eq $true -or [string]$kj.hand_keyed -eq 'true') { [void]$fails.Add('keyframe_bake hand_keyed=true not allowed') }
  } catch { [void]$fails.Add('keyframe_bake unreadable') }
}


# furniture_break: required file already listed; hits=0 is allowed and must not be failed solely for that
$fb = Join-Path $Root 'qa\furniture_break.json'
if (Test-Path $fb) {
  try {
    $fbj = Get-Content $fb -Raw -Encoding UTF8 | ConvertFrom-Json
    $fhits = $null
    if ($null -ne $fbj.hits) { $fhits = [int]$fbj.hits }
    elseif ($null -ne $fbj.hit_count) { $fhits = [int]$fbj.hit_count }
    if ($null -eq $fhits) { [void]$fails.Add('furniture_break missing hits') }
    elseif ($fhits -lt 0) { [void]$fails.Add("furniture_break hits=$fhits") }
    elseif ($fhits -gt 0) {
      $objs = @()
      if ($fbj.objects) { $objs = @($fbj.objects) }
      elseif ($fbj.items) { $objs = @($fbj.items) }
      elseif ($fbj.hits_detail) { $objs = @($fbj.hits_detail) }
      if ($objs.Count -lt 1) { [void]$fails.Add('furniture_break hits>0 but no object list') }
    }
    [void]$checked.Add("furniture_break hits=$fhits")

    $vvis = $fbj.visual_verification_completed
    $vland = $fbj.all_fragments_landed_verified
    if ($null -eq $vvis) { [void]$fails.Add('furniture_break missing visual_verification_completed') }
    elseif (-not ([bool]$vvis -or [string]$vvis -eq 'true')) { [void]$fails.Add("visual_verification_completed=$vvis (must be true)") }
    if ($null -eq $vland) { [void]$fails.Add('furniture_break missing all_fragments_landed_verified') }
    elseif (-not ([bool]$vland -or [string]$vland -eq 'true')) { [void]$fails.Add("all_fragments_landed_verified=$vland (must be true)") }
    [void]$checked.Add("furniture_break visual_verification_completed=$vvis all_fragments_landed_verified=$vland")
  } catch { [void]$fails.Add('furniture_break unreadable') }
}

# mp4 specs
$mp4 = Join-Path $Root 'out\K2_006A01_g1_flail_L7.mp4'
if (Test-Path $mp4) {
  $ffprobe = $null
  foreach ($c in $ffprobeCandidates) { if ($c -eq 'ffprobe') { $cmd = Get-Command ffprobe -ErrorAction SilentlyContinue; if ($cmd) { $ffprobe = $cmd.Source; break } } elseif (Test-Path $c) { $ffprobe = $c; break } }
  if (-not $ffprobe) { [void]$fails.Add('ffprobe not found') }
  else {
    $raw = & $ffprobe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames,r_frame_rate,avg_frame_rate,codec_name -show_entries format=duration -of json $mp4 2>&1 | Out-String
    $araw = & $ffprobe -v error -select_streams a -show_entries stream=codec_type -of json $mp4 2>&1 | Out-String
    try {
      $pj = $raw | ConvertFrom-Json
      $st = $pj.streams[0]
      $dur = [double]$pj.format.duration
      $w = [int]$st.width; $h = [int]$st.height
      $nf = 0; if ($st.nb_frames) { $nf = [int]$st.nb_frames }
      if ($w -ne 800 -or $h -ne 1000) { [void]$fails.Add("mp4 size ${w}x${h} != 800x1000") }
      if ($nf -ne 270) { [void]$fails.Add("mp4 frames=$nf != 270") }
      if ([math]::Abs($dur - 9.0) -gt 0.08) { [void]$fails.Add("mp4 duration=$dur != 9.0s") }
      $rate = [string]$st.r_frame_rate
      if ($rate -ne '30/1' -and $rate -ne '30') {
        $avg = [string]$st.avg_frame_rate
        if ($avg -ne '30/1' -and $avg -ne '30') { [void]$fails.Add("mp4 fps=$rate avg=$avg != 30") }
      }
      $codec = [string]$st.codec_name
      if ($codec -and ($codec -ne 'h264')) { [void]$fails.Add("mp4 codec=$codec != h264") }
      [void]$checked.Add("mp4 ${w}x${h} frames=$nf dur=$dur fps=$rate")
    } catch { [void]$fails.Add('ffprobe parse failed') }
    try {
      $aj = $araw | ConvertFrom-Json
      if ($aj.streams -and @($aj.streams).Count -gt 0) { [void]$fails.Add('mp4 has an audio track (must be none)') }
    } catch { }
  }
}

# G5
$pb = Join-Path $Root 'qa\g5_playback.json'
$performed = $false
$wall = 0.0
if (Test-Path $pb) {
  try {
    $pj2 = Get-Content $pb -Raw -Encoding UTF8 | ConvertFrom-Json
    $sp = $pj2.silent_playback
    if (-not $sp) { $sp = $pj2 }
    if ($sp.performed -eq $true -or [string]$sp.performed -eq 'true') { $performed = $true }
    $wallField = $null
    foreach ($n in @('wall_clock_sec','wall_clock_seconds','duration_sec','elapsed_sec','wallclock_sec')) {
      if ($sp.PSObject.Properties.Name -contains $n) { $wallField = $sp.$n; break }
      if ($pj2.PSObject.Properties.Name -contains $n) { $wallField = $pj2.$n; break }
    }
    if ($null -eq $wallField) { [void]$fails.Add('g5_playback missing wall_clock_sec') }
    else { $wall = [double]$wallField }
    $player = $null
    foreach ($n in @('player','player_name','app')) {
      if ($sp.PSObject.Properties.Name -contains $n -and $sp.$n) { $player = [string]$sp.$n; break }
      if ($pj2.PSObject.Properties.Name -contains $n -and $pj2.$n) { $player = [string]$pj2.$n; break }
    }
    $cmd = $null
    foreach ($n in @('command','player_command','cmdline')) {
      if ($sp.PSObject.Properties.Name -contains $n -and $sp.$n) { $cmd = [string]$sp.$n; break }
      if ($pj2.PSObject.Properties.Name -contains $n -and $pj2.$n) { $cmd = [string]$pj2.$n; break }
    }
    $argvBlob = ''
    if ($pj2.argv) { $argvBlob = (@($pj2.argv) -join ' ') }
    $blob = ((([string]$player) + ' ' + ([string]$cmd) + ' ' + $argvBlob).ToLower())
    if (-not $player -and -not $cmd) { [void]$fails.Add('g5_playback missing player name/command') }
    elseif ($blob -notmatch 'ffplay') { [void]$fails.Add('g5_playback player is not ffplay') }
    if ($blob -match '-autoexit') { [void]$fails.Add('g5 command still contains -autoexit') }
    if ($blob -notmatch '-an' -or $blob -notmatch '-volume\s+0' -or $blob -notmatch '-sync\s+video' -or $blob -notmatch '-noframedrop') {
      [void]$fails.Add('g5 command missing required mute/sync flags')
    }
    $muted = $false
    foreach ($n in @('muted','silent','mute')) {
      if ($sp.PSObject.Properties.Name -contains $n -and ($sp.$n -eq $true -or [string]$sp.$n -eq 'true')) { $muted = $true }
      if ($pj2.PSObject.Properties.Name -contains $n -and ($pj2.$n -eq $true -or [string]$pj2.$n -eq 'true')) { $muted = $true }
    }
    if (-not $muted) { [void]$fails.Add('g5_playback muted/silent not true') }
    $sb = $null; $sa = $null
    if ($pj2.PSObject.Properties.Name -contains 'script_sha256_before') { $sb = ([string]$pj2.script_sha256_before).ToLower() }
    if ($pj2.PSObject.Properties.Name -contains 'script_sha256_after') { $sa = ([string]$pj2.script_sha256_after).ToLower() }
    if ($sb -ne $expScriptBefore) { [void]$fails.Add("g5_playback script_sha256_before=$sb != $expScriptBefore") }
    if ($sa -ne $expScriptAfter) { [void]$fails.Add("g5_playback script_sha256_after=$sa != $expScriptAfter") }
    $scriptNow = Get-Sha256 (Join-Path $Root 'ref\run_live_playback.py')
    if ($scriptNow -ne $expScriptAfter) { [void]$fails.Add("live script sha=$scriptNow != after lock $expScriptAfter") }
    $g5bytes = [IO.File]::ReadAllBytes((Join-Path $Root 'ref\run_live_playback.py'))
    $g5ascii = [Text.Encoding]::UTF8.GetString($g5bytes)
    $revTxt = $g5ascii.Replace('greybox_g1_flail_r19','greybox_g1_flail_r15')
    $revSha = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($revTxt))).Replace('-','').ToLower()
    if ($revSha -ne '1ada70ced4cebb06a67fc28a71cd4939eff7db1b64e7b646b469144ff9469d78') { [void]$fails.Add("g5 reverse-replace sha=$revSha != r15 script 1ada70ced4cebb06a67fc28a71cd4939eff7db1b64e7b646b469144ff9469d78") }
    else { [void]$checked.Add('g5 path-only reverse-replace equals r15 script bytes') }
    # script file CMD must not contain -autoexit
    $scriptTxt = Get-Content (Join-Path $Root 'ref\run_live_playback.py') -Raw -Encoding UTF8
    $cmdMatch = [regex]::Match($scriptTxt, 'CMD\s*=\s*\[(.*?)\]', [Text.RegularExpressions.RegexOptions]::Singleline)
    if ($cmdMatch.Success -and ($cmdMatch.Groups[1].Value -match '-autoexit')) { [void]$fails.Add('live script CMD still contains -autoexit') }
    $ss = $null; $es = $null
    foreach ($n in @('start_screenshot','screenshot_start','start_image')) {
      $v = $null
      if ($sp.PSObject.Properties.Name -contains $n) { $v = $sp.$n }
      elseif ($pj2.PSObject.Properties.Name -contains $n) { $v = $pj2.$n }
      if ($v -is [string] -and $v) { $ss = [string]$v; break }
      elseif ($v -and $v.path) { $ss = [string]$v.path; break }
    }
    foreach ($n in @('end_screenshot','screenshot_end','end_image')) {
      $v = $null
      if ($sp.PSObject.Properties.Name -contains $n) { $v = $sp.$n }
      elseif ($pj2.PSObject.Properties.Name -contains $n) { $v = $pj2.$n }
      if ($v -is [string] -and $v) { $es = [string]$v; break }
      elseif ($v -and $v.path) { $es = [string]$v.path; break }
    }
    if ($pj2.start_capture -and $pj2.start_capture.path -and -not $ss) { $ss = [string]$pj2.start_capture.path }
    if ($pj2.end_capture -and $pj2.end_capture.path -and -not $es) { $es = [string]$pj2.end_capture.path }
    if (-not $ss -or -not $es) { [void]$fails.Add('g5_playback needs start and end screenshots') }
    else {
      if (-not [IO.Path]::IsPathRooted($ss)) { $ss = Join-Path $Root $ss }
      if (-not [IO.Path]::IsPathRooted($es)) { $es = Join-Path $Root $es }
      if ((Test-Path -LiteralPath $ss) -and ((Get-Item -LiteralPath $ss).LastWriteTime -le $start)) { [void]$fails.Add("stale screenshot $ss") }
      if ((Test-Path -LiteralPath $es) -and ((Get-Item -LiteralPath $es).LastWriteTime -le $start)) { [void]$fails.Add("stale screenshot $es") }
      [void](Test-RealPng $ss 'g5_start')
      [void](Test-RealPng $es 'g5_end')
      if ((Test-Path -LiteralPath $ss) -and (Test-Path -LiteralPath $es)) {
        $hs = Get-Sha256 $ss; $he = Get-Sha256 $es
        if ($hs -eq $he) { [void]$fails.Add('start and end screenshots have the same SHA (not a real end capture)') }
        [void]$checked.Add("start_shot $hs")
        [void]$checked.Add("end_shot $he")
      }
    }
    if (-not $performed) { [void]$fails.Add('g5 silent_playback.performed is not true') }
    if ($wall -lt 9.0) { [void]$fails.Add("wall_clock_sec=$wall < 9.0") }
    [void]$checked.Add("g5 performed=$performed muted=$muted wall=$wall")
  } catch { [void]$fails.Add("g5_playback unreadable: $_") }
} else { [void]$fails.Add('qa\g5_playback.json missing') }

$stfile = Join-Path $Root 'STATUS.md'
if (Test-Path $stfile) {
  $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8)
  if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }
  if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') }
} else { [void]$fails.Add('STATUS.md missing') }

$valPath = Join-Path $Root ("EXIT_{0}.validation.json" -f $Phase)
Assert-SafeTarget $valPath
Assert-SafeTarget $ex
$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; g1_phys_blend=$expSrc; g1_phys_film=$expG1Pfilm; script_before=$expScriptBefore; script_after=$expScriptAfter; checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
[IO.File]::WriteAllText($valPath, (($res | ConvertTo-Json -Depth 8) -replace "`r`n", "`n"), (New-Object Text.UTF8Encoding $false))
if ($HasAsk) {
  $keep = New-Object System.Collections.Generic.List[string]
  foreach ($f in @($fails)) {
    $keepIt = $false
    if ($f -match 'mutated' -or $f -match 'forbidden session' -or $f -match 'ASK session cannot be PASS' -or $f -match 'REFUSING' -or $f -match 'wrote ' -or $f -match 'old tree') { $keepIt = $true }
    if ($keepIt) { [void]$keep.Add($f) }
  }
  $fails = $keep
}
if ($HasAsk -and $fails.Count -eq 0) {
  $res.verdict = 'ASK'
  $res.fails = @()
  [IO.File]::WriteAllText($valPath, (($res | ConvertTo-Json -Depth 8) -replace "`r`n", "`n"), (New-Object Text.UTF8Encoding $false))
  if ($j -and [string]$j.result -eq 'PASS') {
    Assert-SafeTarget $ex
    $j.result = 'ASK'
    [IO.File]::WriteAllText($ex, (($j | ConvertTo-Json -Depth 8) -replace "`r`n", "`n"), (New-Object Text.UTF8Encoding $false))
  }
  Write-Output 'VALIDATION ASK'
} elseif ($fails.Count -gt 0) {
  if (Test-Path $ex) {
    Assert-SafeTarget $ex
    $bak = $ex + '.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss')
    Assert-SafeTarget $bak
    Copy-Item -LiteralPath $ex -Destination $bak -Force
    Write-Output ("BACKED_UP_EXIT $bak")
  }
  if ($HasAsk) {
    $newRes = 'ASK'
    if ($fails | Where-Object { $_ -match 'mutated' -or $_ -match 'forbidden session' }) { $newRes = 'FAIL' }
  } else { $newRes = 'FAIL' }
  if ($j) { $j.result = $newRes; $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue @($fails) -Force; $out = $j }
  else { $out = [ordered]@{ result=$newRes; stage=$Phase; runner_fail_reasons=@($fails) } }
  Assert-SafeTarget $ex
  [IO.File]::WriteAllText($ex, (($out | ConvertTo-Json -Depth 8) -replace "`r`n", "`n"), (New-Object Text.UTF8Encoding $false))
  Write-Output (("VALIDATION {0}: " -f $newRes) + ($fails -join ' | '))
} else { Write-Output 'VALIDATION PASS' }
