# @k2/playable-core v1

在仓库根目录运行 `npm ci`。构建 007 只需执行下列命令。006 先按 `tools/packages/asset-pack/README.md` 编译本机获授权的两个角色，再将示例目录换成 `tools/examples/006-rift-alley-rescue`。直接打开产出的 `dist/index.html` 即可试玩。

```sh
node tools/packages/playable-core/build.mjs tools/examples/k2-007p01
playable-verify tools/examples/k2-007p01
```

规则导出 `createState(spec,seed)`、`update(state,input,api,spec)`、`bot(state,spec)` 和 `scene(state,spec)`。仿真只接收 60 Hz 整数输入行 `[tick, ix, iy, flags]`，两轴范围为 −127 到 127。默认自主演示，指针或键盘接管同一局。录入的轨迹、随机数状态和离散事件可直接重放。状态包含项目与模拟配置。对象键排序后对紧凑 UTF-8 JSON 求 SHA-256。画幅、皮肤及墙钟在模拟外。

`physics.d.ts` 定义 ISimPhysics 的查询形状与单位。射线和扫掠返回该段位移中首次接触的比例与法线。Tier-0 直接用 JS；已有 Rapier 项目可以通过 `mountRapier({world,queries})` 挂载对应版本的查询适配。项目负责初始化其 WASM 世界、碰撞组和固定步更新。本次两例都使用 Tier-0。

单页默认只依赖内嵌资源。MRAID 容器在加载阶段等待 ready 并响应可见性变化。用户点击结算按钮触发宿主桥。Meta 使用 FbPlayableAd，ironSource 支持 DAPI，AppLovin 支持 MRAID。MRAID 的目标链接由 `game.spec.json.clickUrl` 或容器提供的 `window.K2_CLICK_URL` 指定；本地缺省点击后重开。

文件 URL 加 `?studio=1&seed=7001` 即由虚拟时钟接管。等待 `window.__STUDIO__` 就绪后调用 `setViewport(w,h,rig)` 与 `stepFixed(1/60)`。可读取 `getMetrics()`、`exportAudioEvents()` 与异步 `getStateSha()`。布景、角色、字形、阴影和动效都在同一 WebGL2 画布内。录制器使用 CDP 管道逐帧读取；手玩不需要读回画布。声效在首个手势解锁。离线导出按每 tick 800 个采样将同一音色库的事件与伴奏混为 48 kHz 双声道 WAV。

构建器的第二、三参数可覆盖 spec 和 HTML 输出位置。`node tools/packages/playable-verify/variant.mjs` 写出 007 换肤单页、源 spec 和同一步的两张实际截图。`node tools/packages/playable-verify/browser.mjs tools/examples/006-rift-alley-rescue` 测量本机 1080×1920 帧耗时。`node tools/packages/playable-verify/takeover.mjs` 通过 Chromium 的真实指针事件入口执行并复核接管轨迹。
