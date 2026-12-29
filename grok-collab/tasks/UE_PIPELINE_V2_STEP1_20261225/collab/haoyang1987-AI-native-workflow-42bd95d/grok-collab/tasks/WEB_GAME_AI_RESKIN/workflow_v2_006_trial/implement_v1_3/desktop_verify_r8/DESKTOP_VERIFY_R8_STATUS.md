# 006 v1.3 desktop verify — round 8 status

All times below are Asia/Shanghai (UTC+8) unless an ISO timestamp ending in Z is quoted, in which case the converted Shanghai time is also given.

## Verdict (read this first)

- **PLAY_RESULT=RAN.** This only means the planned follow-the-hero flow finished without losing the verify-Chrome foreground. **It does not mean the four points passed.** It is not a claim that the pack is playable, and the pack was not handed off for real-device drag.
- Stop condition used: after switch-back the window stayed maximized, `document.hasFocus()=true`, `#game` had received in-rect `pointerdown` with target `game/CANVAS`, and a still had confirmed the person standing in front of the inner north brick wall (candidate A-front). Four strengthened smash attempts (three left flicks, one right-button hold) were then delivered at that wall. **The inner north brick wall remained intact.** No room entry through a breach. Work stopped there. No new implementation session, no resume of Codex `01a2227d` or earlier, no CONFIG / launcher / official-zip change.
- Official zip SHA256 before and after: `fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712` (6338422 bytes). Unchanged on the home PC and on the box.
- r1–r7 folders were left untouched. `desktop_verify_r7/DESKTOP_VERIFY_R7_STATUS.md` still hashes to `7bd78c323f4643fb2af276d624ae50148133bc160699a3c78c9e0415c75cb9e6`.

## Machine and idle check

- Home PC `WIN-20261115RFX`, machineId `087ab802-b470-4619-a432-169f1d9776e8`, account Administrator. Company PC was not used.
- Displays: main `DISPLAY12` 2560×1440 origin X=0; secondary `DISPLAY11` 2560×1440 origin X=-2560; scale about 150%.
- Idle check (read-only `idle_check_r8.ps1`) at **2026-11-29 03:24:35**: `LogonUI=0`, `Wow=0`, foreground Grok Bot pid 8504 on the secondary screen (rect -859,0,6,1398). Main screen showed desktop wallpaper/icons. `IDLE_RESULT=IDLE_OK`. Official zip already matched the required SHA. Ports 18066–18068 free. Chrome `158.0.8127.37`.
- End of finish at **2026-11-29 03:38:31**: `LogonUI=0`, `Wow=0`, foreground returned to Grok Bot pid 8504 (same secondary rect). Bilibili Chrome pid 7048 (`哔哩哔哩 (゜-゜)つロ 干杯~-bilibili - Google Chrome`) and Grok Bot were still open. Only this round’s verify Chrome (`chrome_profile_r8`, pid 14636 and its child processes) and the temp server (pid 28908) were closed.

## How the page was run

- Work dir on the PC: `C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\`. New this round only: `scripts_r8\`, `capture_r8\`, `chrome_profile_r8\`, `serve_tmp_r8`. Prior capture / profile / r1–r7 folders were not overwritten. Nothing was placed on the Desktop. No files were deleted.
- Temporary HTTP server: `serve_tmp_r8.ps1` (TcpListener), pid 28908, URL **http://127.0.0.1:18066/**, document root = existing work extract `work\006_v1.3_playable`. Did not write into the official zip. Did not double-click `index.html`. Did not use the pack’s LF+Python `start.cmd`. Did not open `?audit=1`. Did not change disk page source.
- Real desktop Chrome 158.0.8127.37, not headless. Independent `chrome_profile_r8`. Remote debugging port **9222**. Pid 14636. Page WebSocket `ws://127.0.0.1:9222/devtools/page/482641AE0BA8D328A9CD9FE1881EE831`. Title 「006 裂巷救援」. `dataset.ready=yes`.
- Window after maximize (SW_MAXIMIZE=3 only at first placement; never SW_RESTORE): rect **-7,-7,2568,1400**, `IsZoomed=True`. That rect held through switch-back, every probe, and the final still.
- Live CSS geometry (stable for the whole session): `#game.getBoundingClientRect()` left=912.875 top=0 right=1647.125 bottom=1305.333, width=734.25 height=1305.333; `devicePixelRatio=1.5`; `visualViewport` offset 0,0 size 2560×1305.333 scale=1. Coordinates passed to `Input.dispatchMouseEvent` were CSS / client coordinates in this space, not physical pixels divided by 150%.

## Window switch (before canvas probes)

- Method: real `SetCursorPos` + `mouse_event` click on the secondary-screen Grok Bot title bar (about -513,18), then a real mouse click back on the game window (1920,960). No `ShowWindow(SW_RESTORE)`. Window remained maximized.
- After switch-back (03:26:32–03:26:33): still maximized, foreground still this verify Chrome, address bar still `127.0.0.1:18066` (see `02c_after_switchback_topbar.png` and `12_final_topbar.png`), CDP `hasFocus=true`, `window.focus` recorded at 03:26:31.512 after `window.blur` at 03:26:30.286. That was the only blur/focus pair.
- The real-mouse click-back landed on BODY at clientXY 1920,873, **outside** the `#game` CSS rect (`pointerdown_in_game_rect=False` after the activation click). That is expected and was used only for window activation. All walk/swing/spin/smash probes went through CDP `Input.dispatchMouseEvent`, not user32 `mouse_event`.

## Hook and pointerdown on `#game`

- Session-only hook via `Runtime.evaluate` (`window.__r8Hooked` / `window.__r8Events`). Capture-phase listeners on `#game`, `document`, and `window` for pointerdown/up, mousedown/up, touchstart/end, plus keydown/keyup. Disk page source was not changed. In-page script was not used to flip `foreground`, call game APIs, or synthesize game input.
- First in-rect `#game` `pointerdown` (walk1): **03:26:59.245** (ISO `2026-11-28T19:26:59.245Z`), target `game/CANVAS`, clientXY **1122.136, 913.733**, button=0, inside the CSS rect. Walk/swing judgments were made only after this confirmation.
- Thirteen unique `game.pointerdown` events, all target `game/CANVAS`, all inside the CSS rect:

| Shanghai time | button | clientXY | probe |
|---|---|---|---|
| 03:26:59.245 | 0 | 1122.136, 913.733 | walk1 north to paifang |
| 03:27:44.914 | 0 | 1122.136, 913.733 | walk2 north at gate |
| 03:29:26.489 | 0 | 1426.850, 861.520 | swing at paifang bars |
| 03:30:14.828 | 0 | 1122.136, 913.733 | walk3 north through gate |
| 03:30:53.018 | 0 | 1122.136, 913.733 | walk4 north toward inner wall |
| 03:32:00.088 | 0 | 1233.008, 913.733 | spin (joystick circle) near wall |
| 03:32:48.825 | 0 | 1122.136, 913.733 | east correction off left bench |
| 03:33:32.191 | 0 | 1122.136, 913.733 | west correction (overshot) |
| 03:34:15.522 | 0 | 1122.136, 913.733 | weak east nudge (recentre) |
| 03:34:49.766 | 0 | 1426.850, 861.520 | smash1 left flick |
| 03:35:47.173 | 0 | 1463.563, 913.733 | smash2 northward flick |
| 03:36:39.144 | 2 | 1426.850, 809.307 | smash3 right-button |
| 03:37:18.268 | 0 | 1412.165, 757.093 | smash4 left flick |

- Final CDP snapshot **03:38:28.564**: `hasFocus=True`, `hidden=False`, `ready=yes`, `hooked=True`, `eventCount=97`, same CSS rect / dpr / URL `http://127.0.0.1:18066/`.

## Follow-the-hero walk (what the stills actually show)

Short 0.8–1.5 s joystick segments. After each segment a still was read, then the next heading was chosen from the current position. Fixed start-of-level CSS ratios were not used as a long pre-scripted chain.

1. **walk1** north 1000 ms (03:26:59). Motion maxd=182 pct=54.039 mean=32.898. Hero walked from the south courtyard to the paifang doorway. HUD 0 / 0/8 / 0/3. Still: `03a_walk1_after.png`.
2. **walk2** north 900 ms at the gate (03:27:44). Almost no travel (maxd=103 pct=0.881 mean=0.624). Close-ups showed a metal grate/bars across the paifang; the hero was blocked. Not written as inner-court or A-front.
3. **swing at paifang bars** (right 43% flick 0.70,0.66→0.90,0.42, 1800 ms, 03:29:26). Mid HUD reached 2/8. After: bars looked open/gone, boxes in hands/on ground, HUD 2/8. This was the gate, **not** A-front. Still: `04a_paifang_bars_after_swing.png`.
4. **walk3** north 1000 ms (03:30:14). Motion maxd=176 pct=39.764 mean=26.231. Hero walked **through** the paifang into the inner courtyard and was already close to the north brick wall. First inner-court still: `05a_walk3_after.png`. HUD 0 / 2/8 / 0/3 (coins 0; chain counter 2/8).
5. **walk4** short north 800 ms (03:30:53). Almost no further travel (pct=1.332). **Confirmation still that the person is standing in front of the inner north brick wall (candidate A-front):** `05b_walk4_after.png` and crop `05b_walk4_after_mid.jpg`. Hero holds a box; ball to the right; a mummy lower right; thick tan brick wall immediately north. File names match the picture.

## Spin and smash (only after the A-front still)

- **Spin** (joystick circle, 2 turns, 2500 ms, 03:32:00), in the open area near that wall. Mid: walked into the left bench. After (`07_spin_near_inner_wall_after.png`): jammed into the left wall/corner; ball not clearly visible. This is “started hitting scenery.” **Stills do not show a full chain-circle.** The file is not named `spin_complete`. Motion maxd=194 pct=5.684 mean=6.942.
- Corrections: east 800 ms overshot to the right wall/post/mummy (`08a`); west 500 ms overshot back to the left bench (`08b`); weak east nudge fx 0.285→0.34, hold 300 ms recentered cleanly. **`08c_nudge_east_after.png` / `08c_nudge_east_after_midcrop.jpg`:** hero again clearly in front of the inner north wall, slightly left of center, chain visible to the ball on the left. This was the smash stance.
- **smash1** left flick 1800 ms (03:34:49). Mid: swing pose, chain and ball extended, flying boxes/debris, gold coins on the floor, the inner-court mummy gone. After: boxes and coins on the floor; **north brick wall still intact**. Motion maxd=168 pct=7.273 mean=4.454.
- **smash2** northward flick 2000 ms (03:35:47). Mid: swing pose, box in the air. After: hero facing somewhat south; **wall still intact**. Motion pct=2.547 mean=1.738.
- **smash3** right-button hold, CSS 1426.85,809.307, button=2 (03:36:39). Motion very low (pct=0.819 mean=0.543). After (`09c_smash3_rbutton_after.png`): **wall still fully intact**; hero still in front of it; boxes and coins on the floor.
- **smash4** left flick 0.68,0.58→0.92,0.36, 2200 ms (03:37:18). Mid: swing pose with a box. After (`09d_smash4_inner_wall_after.png`): **wall still intact**. HUD now **4/8** and 0/3 (hits registered since the 2/8 after the paifang swing). Motion pct=1.131 mean=0.878.
- **12_final.png** at 03:38:28: same scene — hero in the inner courtyard in front of the intact north brick wall, woman and skeleton still visible in the north room, boxes and coins on the floor, HUD 4/8 / 0/3, address bar still `127.0.0.1:18066`, window still maximized. Not named `inside_room` or `at_afront` as a smash-success still; the confirmation of standing *in front of* that wall remains `05b` / `08c`.

Approved dual smash gates (4 m/s and 1.15 Ns) were not changed. These probes are a desktop test of those already-approved gates, not a CONFIG edit.

## Four points (only what was seen)

1. **Person turning with the chain a full circle:** not seen in stills. The spin walked the body into the left bench/wall; no complete chain arc is claimed. Video `desktop_play_r8.mp4` covers the same interval and may be reviewed, but stills do not support a pass.
2. **Swing hitting A-front:** swings at the inner north wall produced swing poses. Smash1 created debris/coins and removed the inner-court mummy. The wall itself was **not** seen broken after smash1–4. HUD 2/8 → 4/8 shows hits registered on *something*.
3. **Walk to A-front, smash the wall, enter the room:** walked to the paifang, opened/passed the bars, entered the inner court, and stood in front of the inner north brick wall (`05b`, later `08c`). The wall was not smashed open. There is no still of entering a room through a breach. `12_final` still shows the hero outside that wall.
4. **K2 look:** visible from ready onward (red plaid shirt, chain/ball, paifang, courtyards, inner rooms).

## Capture

- Home PC has no ffmpeg.exe. GDI recorder (`record_frames_r8.ps1`) at 12 fps, 1280×720 JPEG, started about **03:26:28**, stopped by `STOP_RECORD_R8.txt` at finish (~**03:38:30**). Frames in `capture_r8\frames_run2` on the PC: **8646** files (`frame_0000.jpg` … `frame_8645.jpg`), 644,982,308 bytes raw.
- Copied to the box as 10 parts under 95 MiB (`from_pc/frames_gdi_r8_part01.zip` … `part10.zip`), SHAs verified after copy, then reassembled. Encoded on the box with **ffmpeg 7.1.5**, libx264, yuv420p, crf 18, 12 fps: `desktop_play_r8.mp4` — **8646 frames / 720.500 s**, 1280×720, 23,600,550 bytes. Full frame set zipped as `frames_gdi_r8.zip` — 8646 JPEGs, 524,752,845 bytes.
- Key stills + logs from the PC: `from_pc/capture_r8_key_shots.zip` (147 files, 100,943,855 bytes). Scripts for this round: `desktop_verify_r8/scripts/` (not overwritten in r7).
- There was no failed formal pass that needed a `capture_r8_pass1` copy. An earlier generator typo in `setup_play_r8.ps1` (unclosed brace) was left on disk; the session was started with `setup_play_r8b.ps1` after `start_r8.ps1` had already launched Chrome and the temp server. Nothing from that parse error was deleted.

## What was not done

- Official zip, launcher, freeze docs, CONFIG, and work-copy source were not modified.
- No new pack was built. Even though the planned flow finished, the launcher was not changed and no formal pack was prepared for HaoYang.
- Jarvis and HaoYang were not messaged by this executor.
- No Node fixed-timestep was used as a substitute for the desktop wall smash.

## Key evidence SHA256

| SHA256 | bytes | file |
|---|---:|---|
| 9be133e1e31d43eeeb5eee970012fd0bac46b23c84ec89e3ef6eaf0826e25fcb | 23600550 | desktop_play_r8.mp4 |
| ab39f67cb3c94032921211d96a67a87dd1b7ccbcaebedf23c797e413b306e1fa | 524752845 | frames_gdi_r8.zip |
| 8ec0fbb66dc4bb2c8be3d25fed515a92c65a32c75ded064bfbced71c1dcda8fc | 100943855 | from_pc/capture_r8_key_shots.zip |
| 671817e1384814ea937489ddc8a9a4a29193376a7041df2812f0b81c060f7f95 | 466901 | page_events.log |
| 8cefdcac6170983247edfe66acc39c3ba98478ab38209a6c5e556d808ee3e0f5 | 2106468 | cdp_focus.json |
| 7a232905f5da5a6d0b4e853c2b8ac02ea97efda855c1637a2cfb8de94dd6c476 | 122228 | play.log |
| ae92cfeee17139760f14958a85883f212ff018c6deaa5fb8647150b591c0b4b1 | 1209021 | 05b_walk4_after.png (first inner-wall-front confirmation) |
| 23e829edfaa5601d0b7db3b16dfcb2a0c98ff589a4c35571d5b81b01421f8f63 | 1205289 | 08c_nudge_east_after.png (recentred smash stance) |
| 577ae4d453f758b85bf826def260121e58dfe6fc9546e09ee06178e53b64be22 | 1192103 | 09a_smash1_inner_wall_after.png (debris; wall intact) |
| 730ea8ccad4c0c11c39d6a18d2f26e02de4904091a738995957bc999d0704366 | 1181520 | 09d_smash4_inner_wall_after.png (wall still intact, HUD 4/8) |
| fc22439a50f2663746047c73961d05c321eba4b9183f67b4f6994ff4a519b010 | 1189457 | 12_final.png |
| caa422da96c3f72aa66a733c939f07b669d1dfe4c77cf309df8bbfb711ea3076 | 18136 | 12_final_topbar.png (address still 127.0.0.1:18066) |
| dc10c05090401466893e54eb3a3afc88107bd0e55b48e6eee0c1fa3b166e6b77 | 1242612 | 02c_after_switchback.png |
| a69e63e247e5a4678edb3f4b739161df42e0ad12ff7b57859d9fd13381f776a0 | 15685 | 02c_after_switchback_topbar.png |
| 01011919e6249d6f61b1ce5729bf8426b7965361aef84f98eb9fa7300c229cf2 | 1262820 | 03a_walk1_after.png |
| db92ae411b3ba7d2ad4178c62cccad3c1a87da3fe3c47eace357db7feba68d7a | 1250119 | 04a_paifang_bars_after_swing.png |
| 7c129e31af4031924d07de11e9987ac55f4cc785e255fd14b13ce6468df4b28a | 1213764 | 05a_walk3_after.png (first inner-court still) |
| b36b21d188a4708723668e2bcbe4bfcfdc8004eb38838bf0566ff9972ac3d4a4 | 1186647 | 07_spin_near_inner_wall_after.png (hit scenery; not a full circle) |
| 11bc4c8948595a9ca2662adec6e95e560e68e84cfd7cf310b97772bfbc2b91ce | 1180835 | 09c_smash3_rbutton_after.png |
| fd75cc15661b6bbf68a3b0f4ca173ebc5295dde9ab278c6a178509506500ea9d | 47165 | css_geometry.json |

Frame-part SHAs (verified after CopyToBox) are in `from_pc/parts_sha256.txt`. A full file list is in `EVIDENCE_SHA256.txt` (written after this STATUS). Extracted raw JPEGs used for the encode live in `frames_raw_r8/` (8646 files, not individually listed). Official zip on the box remains `implement_v1_3/006_v1.3_playable.zip`, SHA `fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`.

STATUS written 2026-11-29 03:54 Asia/Shanghai.
