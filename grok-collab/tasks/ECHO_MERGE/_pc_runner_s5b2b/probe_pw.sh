export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/usr/bin:$PATH"
cd /c/Users/Admin/Documents/Codex/echo_s5b2a/out_S5b_2a
cat > ../_pw_probe.mjs <<'JS'
import { launchChromium } from './out_S5b_2a/scripts/playwright_runtime.mjs';
import { pathToFileURL } from 'node:url'; import path from 'node:path';
const b = await launchChromium(); const c = await b.newContext({ viewport:{width:1440,height:900}, deviceScaleFactor:1 });
const p = await c.newPage(); await p.goto(pathToFileURL(path.resolve('out_S5b_2a/dist/ECHO_MERGE_S5b2a_v0.1.html')).href);
await p.screenshot({ path: '_pw_probe.png' }); console.log('PW_OK'); await b.close();
JS
cd ..; codex sandbox -c sandbox_mode=workspace-write -- 'C:\Program Files\nodejs\node.exe' _pw_probe.mjs 2>&1 | tail -4
ls -la _pw_probe.png 2>&1; rm -f _pw_probe.png _pw_probe.mjs
