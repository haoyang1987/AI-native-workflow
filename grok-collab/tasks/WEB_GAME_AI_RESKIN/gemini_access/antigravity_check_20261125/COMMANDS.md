# Actual read-only probes (2026-11-25, Asia/Shanghai)
Native Shell machine: 1c4e281f-300d-4b31-ae1e-6f044a08cd59, connected=true from ListMachines.

1. Python 3 listed only immediate /Applications and ~/Applications names matching Gemini/Antigravity, read matching Contents/Info.plist keys CFBundleIdentifier/CFBundleShortVersionString/CFBundleVersion/CFBundleExecutable. It ran `/usr/bin/codesign -dv --verbose=2 /Applications/Gemini.app` (timeout 15 s, exit 0). It checked existence/realpath for six explicit paths shown in mac_metadata_raw.txt. No recursive private-directory scan.
2. Python subprocess.run, stdin=DEVNULL, capture_output=True, text=True, timeout=20 for each exact command:
   - `/Users/zhaohaoyang/.local/bin/agy --version` → exit 0.
   - `/Users/zhaohaoyang/.local/bin/agy --help` → exit 0.
Both native Shell wrappers exit 0. Output files preserve returned text; they are transcribed tool output, not fresh model output.

No `-p`, models, auth, install/update, remote-control, app launch, GUI scripting, AppleScript, internal API, debug port or credential reads were executed.
Box commands searched public task markdown/text/json for Antigravity, read historical evidence, fetched three official public HTTPS pages (HTTP 200), and wrote only this evidence directory. No browser used. No main TASK/BRIEF/ROLE edits.
