#!/usr/bin/env python3
"""Generate remaining _pc_stage_g1_flail_r8 files from r7 pack + current BRIEF/TASK/AGENTS.
Never writes into _pc_stage_g1_flail_r7 or r1-r7 trees.
Preserves official r8 playback + playback_path_diff.json already in DST.
"""
from __future__ import annotations
import pathlib, hashlib, shutil, re

SRC = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r7")
DST = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r8")
BRIEF_SRC = pathlib.Path("/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r8.md")
TASK_SRC = pathlib.Path("/workspace/tasks/K2_006A01/TASK.md")
AGENTS_SRC = pathlib.Path("/workspace/tasks/_rules/AGENTS.md")
K2_SRC = pathlib.Path("/workspace/tasks/_rules/K2.md")

EXP_BRIEF = "0619fc06ed0852532b66dd891b7a77cc6413b172aae1968783e5db0b8f57a5c7"
EXP_TASK = "266948220b27598ebd0a6cd6edd7ff6cd69c61a8ed32ebf7c144e2e332ed1d08"
EXP_AGENTS = "d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96"
EXP_K2 = "6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505"
EXP_G5 = "bdd27e85c106d27ec3e324b6603f089cfd3cb3b43258f0e629c5e97f5c6281df"
OLD_G5 = "e044c58fab514d34fcbe4f6d020d93edfc758444dfe2533bb0b3909bc3b9221c"
EXP_R7BLEND = "78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab"
EXP_R7EXIT = "036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce"
EXP_R7VAL = "396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044"
EXP_R6BLEND = "c9e24c716adb8532ce81b53b30a459a81d1221a39993697183efcc21e81de466"
EXP_R6EXIT = "fde83189066359f536a37b08ce95fbe3984ca17e93cdae6feffaed5d0143c092"
EXP_R6VAL = "2d6a0248ef141c4dd06ae3502f4c5fcecaca8c8524c91cde5f72769809cc88a4"
R7_SESSION = "01a1e3a6-8014-73d2-b193-fc23f65291c8"
R6_SESSION = "01a1e336-31dd-75d0-8d4d-93a63d65a9ee"

# official playback already in DST
KEEP = {"run_live_playback.py", "playback_path_diff.json"}

def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def write_bytes(p: pathlib.Path, data: bytes) -> None:
    p.write_bytes(data)

def read_text(p: pathlib.Path) -> str:
    b = p.read_bytes()
    if b.startswith(b"\xef\xbb\xbf"):
        return b.decode("utf-8-sig")
    return b.decode("utf-8")

def simple_r7_to_r8(text: str) -> str:
    text = text.replace("K2_006A01_greybox_g1_flail_r7", "K2_006A01_greybox_g1_flail_r8")
    text = text.replace("run_codex_g1_flail_r7", "run_codex_g1_flail_r8")
    text = text.replace("prompt_G1_FLAIL_r7", "prompt_G1_FLAIL_r8")
    text = text.replace("HEADER_G1_FLAIL_r7", "HEADER_G1_FLAIL_r8")
    text = text.replace("setup_g1_flail_r7", "setup_g1_flail_r8")
    text = text.replace("_g1_flail_r7_stage", "_g1_flail_r8_stage")
    text = text.replace("G1_FLAIL_r7", "G1_FLAIL_r8")
    text = text.replace("ASK_G1_FLAIL_r7", "ASK_G1_FLAIL_r8")
    text = text.replace("EXIT_G1_FLAIL_r7", "EXIT_G1_FLAIL_r8")
    return text

def must_sha(p: pathlib.Path, exp: str, label: str) -> None:
    got = sha256(p)
    if got != exp:
        raise SystemExit(f"{label}_SHA {got} != {exp}")

def copy_named(src: pathlib.Path, dst_name: str, transform=None, bom=False) -> pathlib.Path:
    text = read_text(src)
    if transform:
        text = transform(text)
    data = text.encode("utf-8")
    if bom:
        data = b"\xef\xbb\xbf" + data
    out = DST / dst_name
    write_bytes(out, data)
    return out

def main() -> None:
    DST.mkdir(parents=True, exist_ok=True)
    must_sha(BRIEF_SRC, EXP_BRIEF, "BRIEF")
    must_sha(TASK_SRC, EXP_TASK, "TASK")
    must_sha(AGENTS_SRC, EXP_AGENTS, "AGENTS")
    must_sha(K2_SRC, EXP_K2, "K2")
    pb = DST / "run_live_playback.py"
    if not pb.exists():
        raise SystemExit("OFFICIAL_PLAYBACK_MISSING")
    must_sha(pb, EXP_G5, "OFFICIAL_PLAYBACK")
    # r7 official playback must remain untouched
    r7pb = SRC / "run_live_playback.py"
    must_sha(r7pb, OLD_G5, "R7_PLAYBACK")

    # copy current rules/brief/task into stage (utf-8 no bom)
    for src, name, exp in [
        (BRIEF_SRC, "BRIEF.md", EXP_BRIEF),
        (TASK_SRC, "TASK.md", EXP_TASK),
        (AGENTS_SRC, "AGENTS.md", EXP_AGENTS),
        (K2_SRC, "K2.md", EXP_K2),
    ]:
        write_bytes(DST / name, src.read_bytes())
        must_sha(DST / name, exp, f"DST_{name}")

    # simple helper copies
    simple = [
        ("check_header.ps1", "check_header.ps1", False),
        ("launch.ps1", "launch.ps1", False),
        ("launch_if_free.ps1", "launch_if_free.ps1", False),
        ("mcp_bg_host.py", "mcp_bg_host.py", False),
        ("mcp_blender.cmd", "mcp_blender.cmd", False),
        ("post.ps1", "post.ps1", False),
        ("start_host.ps1", "start_host.ps1", False),
        ("stop_host.ps1", "stop_host.ps1", False),
        ("wait_header.ps1", "wait_header.ps1", False),
        ("run_codex_g1_flail_r7.ps1", "run_codex_g1_flail_r8.ps1", False),
    ]
    for src_name, dst_name, bom in simple:
        copy_named(SRC / src_name, dst_name, simple_r7_to_r8, bom=bom)

    # --- runner: ban r7 session in comment ---
    rn_path = DST / "run_codex_g1_flail_r8.ps1"
    rn = read_text(rn_path)
    old_cmt = "do not resume r6 01a1e336-31dd-75d0-8d4d-93a63d65a9ee, r5"
    new_cmt = f"do not resume r7 {R7_SESSION}, r6 {R6_SESSION}, r5"
    if old_cmt not in rn:
        # after simple replace, r6 comment might still be there if it wasn't G1_FLAIL_r7-only
        if f"do not resume r7 {R7_SESSION}" not in rn:
            # try original leftover
            if "do not resume r6" in rn:
                rn = rn.replace("do not resume r6", f"do not resume r7 {R7_SESSION}, r6", 1)
            else:
                raise SystemExit("runner comment resume needle missing")
    else:
        rn = rn.replace(old_cmt, new_cmt, 1)
    if R7_SESSION not in rn:
        raise SystemExit("runner missing r7 session ban")
    # after simple replace, Root default should be r8
    if "K2_006A01_greybox_g1_flail_r8" not in rn or "greybox_g1_flail_r7'" in rn:
        # default Root should be r8 only
        if "Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'" not in rn:
            raise SystemExit("runner Root not r8")
    write_bytes(rn_path, rn.encode("utf-8"))

    # --- setup ---
    st = simple_r7_to_r8(read_text(SRC / "setup_g1_flail_r7.ps1"))
    # simple replace also changed R7 path variable if any "flail_r7" inside $R6? No.
    # But "$R6=...flail_r6" stays. Need to ADD $R7 pointing at r7 tree (not r8).
    if "$R7=" in st:
        raise SystemExit("setup already has $R7 unexpectedly after simple replace")
    needle = "$R6='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'\n"
    # After simple replace, r7 W is r8, r6 stays r6. Insert R7 after W or after R6.
    # Careful: simple_r7_to_r8 would have changed a line "$R7=...r7" if it existed. It didn't.
    # W is now r8. Insert $R7= r7 path after $W or before $R6.
    wline = "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'\n"
    r7line = "$R7='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7'\n"
    if wline not in st:
        raise SystemExit("setup missing r8 W")
    if r7line not in st:
        st = st.replace(wline, wline + r7line, 1)
    # SHAs
    st = st.replace(
        "$expBrief='8e132d823cdb7d67c67601e69478968c6a80a769d61ff7e11e98e466ba4c17b5'",
        f"$expBrief='{EXP_BRIEF}'",
    )
    st = st.replace(
        "$expTask='515ec9274d06d92736e7402e9f0c79ff6cc766f143052c8d19cd3587a421cb08'",
        f"$expTask='{EXP_TASK}'",
    )
    st = st.replace(
        "$expScript='e044c58fab514d34fcbe4f6d020d93edfc758444dfe2533bb0b3909bc3b9221c'",
        f"$expScript='{EXP_G5}'",
    )
    # add expR7 after expR6blend
    r6b = f"$expR6blend='{EXP_R6BLEND}'\n"
    r7vars = (
        f"$expR7exit='{EXP_R7EXIT}'\n"
        f"$expR7val='{EXP_R7VAL}'\n"
        f"$expR7blend='{EXP_R7BLEND}'\n"
    )
    if "$expR7exit=" not in st:
        if r6b not in st:
            raise SystemExit("setup missing expR6blend")
        st = st.replace(r6b, r6b + r7vars, 1)
    # refuse old W includes R7
    old_ref = "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }"
    new_ref = "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $R7 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }"
    if old_ref not in st:
        raise SystemExit("setup refuse needle missing")
    st = st.replace(old_ref, new_ref, 1)
    if "if (Test-Path \"$R7\\RUNNING.lock\")" not in st:
        st = st.replace(
            "if (Test-Path \"$R6\\RUNNING.lock\") { Write-Output 'R6_LOCK_EXISTS'; exit 2 }\n",
            "if (Test-Path \"$R7\\RUNNING.lock\") { Write-Output 'R7_LOCK_EXISTS'; exit 2 }\n"
            "if (Test-Path \"$R6\\RUNNING.lock\") { Write-Output 'R6_LOCK_EXISTS'; exit 2 }\n",
            1,
        )
    # freeze list in setup pre-sha
    r6_triple = (
        '  @("$R6\\EXIT_G1_FLAIL_r6.json",$expR6exit,\'R6_EXIT\'),\n'
        '  @("$R6\\EXIT_G1_FLAIL_r6.validation.json",$expR6val,\'R6_VAL\'),\n'
        '  @("$R6\\work\\K2_006A01_greybox_g1_flail.blend",$expR6blend,\'R6_BLEND\'),'
    )
    r7_triple = (
        r6_triple + "\n"
        '  @("$R7\\EXIT_G1_FLAIL_r7.json",$expR7exit,\'R7_EXIT\'),\n'
        '  @("$R7\\EXIT_G1_FLAIL_r7.validation.json",$expR7val,\'R7_VAL\'),\n'
        '  @("$R7\\work\\K2_006A01_greybox_g1_flail.blend",$expR7blend,\'R7_BLEND\'),'
    )
    # After simple replace, EXIT_G1_FLAIL_r7 in r6 lines would NOT have changed because those are r6.
    # But wait: simple_r7_to_r8 replaces EXIT_G1_FLAIL_r7 -> r8. The r6 lines use r6. Good.
    # Any mention of EXIT_G1_FLAIL_r7 in comments about not writing r7? "Never writes r6 ... r5" comments may have become r8 for "r7" words in "flail_r7".
    # Comment like "Never writes r6 K2_006A01_greybox_g1_flail_r6, ... r5" - r7 W in comment "Does not write r6 ... r7 tree" would have become r8, which we need to fix by adding r7 as protected.
    if r6_triple not in st:
        raise SystemExit("setup r6 freeze triple missing")
    if "$expR7exit" not in st.split("R7_EXIT")[0] or "@(\"$R7\\EXIT_G1_FLAIL_r7.json\"" not in st:
        st = st.replace(r6_triple, r7_triple, 1)
    # during-setup mutation checks
    r6_end = (
        'if ($r6eNow -ne $expR6exit) { Write-Output "R6_EXIT_MUTATED_DURING_SETUP $r6eNow"; exit 2 }\n'
        "\n"
        'if ($r6vNow -ne $expR6val) { Write-Output "R6_VAL_MUTATED_DURING_SETUP $r6vNow"; exit 2 }\n'
        "\n"
        'if ($r6bNow -ne $expR6blend) { Write-Output "R6_BLEND_MUTATED_DURING_SETUP $r6bNow"; exit 2 }\n'
    )
    # The actual file may not have blank lines. Use looser inject after last r6bNow check.
    if "R7_EXIT_MUTATED_DURING_SETUP" not in st:
        anchor = 'if ($r6bNow -ne $expR6blend) { Write-Output "R6_BLEND_MUTATED_DURING_SETUP $r6bNow"; exit 2 }\n'
        if anchor not in st:
            raise SystemExit("setup r6 end mutation needle missing")
        inject = (
            anchor
            + '$r7eNow=Get-Sha256 "$R7\\EXIT_G1_FLAIL_r7.json"; if ($r7eNow -ne $expR7exit) { Write-Output "R7_EXIT_MUTATED_DURING_SETUP $r7eNow"; exit 2 }\n'
            + '$r7vNow=Get-Sha256 "$R7\\EXIT_G1_FLAIL_r7.validation.json"; if ($r7vNow -ne $expR7val) { Write-Output "R7_VAL_MUTATED_DURING_SETUP $r7vNow"; exit 2 }\n'
            + '$r7bNow=Get-Sha256 "$R7\\work\\K2_006A01_greybox_g1_flail.blend"; if ($r7bNow -ne $expR7blend) { Write-Output "R7_BLEND_MUTATED_DURING_SETUP $r7bNow"; exit 2 }\n'
        )
        st = st.replace(anchor, inject, 1)
    # comment shouldn't suggest writing r7; mention r7 read-only
    if "setup missing new SHAs" and EXP_BRIEF not in st:
        raise SystemExit("setup brief sha not updated")
    if EXP_G5 not in st or EXP_R7BLEND not in st or EXP_TASK not in st:
        raise SystemExit("setup missing new SHAs")
    write_bytes(DST / "setup_g1_flail_r8.ps1", st.encode("utf-8"))

    # --- pre.ps1 ---
    pr = simple_r7_to_r8(read_text(SRC / "pre.ps1"))
    # After simple replace: W is r8, but "$R6=...r6" stays. Source was $R6. We need $R7 as source.
    # simple replace would have changed "r7" in comments "from accepted r6" - not path.
    # Insert $R7 and retarget $src / $expSrc from r6 to r7 saved work.
    wline = "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'\n"
    r6line = "$R6='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'\n"
    r7line = "$R7='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7'\n"
    if wline not in pr:
        raise SystemExit("pre missing r8 W")
    if r7line not in pr:
        if r6line in pr:
            pr = pr.replace(r6line, r7line + r6line, 1)
        else:
            pr = pr.replace(wline, wline + r7line, 1)
    # expSrc is start blend = r7
    # In r7 pre, $expSrc is already c9e24c71 (r6). Change to r7 blend.
    if f"$expSrc='{EXP_R6BLEND}'" in pr:
        pr = pr.replace(f"$expSrc='{EXP_R6BLEND}'", f"$expSrc='{EXP_R7BLEND}'", 1)
    elif f"$expSrc='{EXP_R7BLEND}'" not in pr:
        raise SystemExit("pre expSrc not r6 start as expected")
    # Keep $expR6blend as r6 freeze; add expR7*
    if "$expR7blend=" not in pr:
        r6b = f"$expR6blend='{EXP_R6BLEND}'\n"
        if r6b not in pr:
            raise SystemExit("pre missing expR6blend")
        pr = pr.replace(
            r6b,
            r6b
            + f"$expR7exit='{EXP_R7EXIT}'\n"
            + f"$expR7val='{EXP_R7VAL}'\n"
            + f"$expR7blend='{EXP_R7BLEND}'\n",
            1,
        )
    # change $src from R6 to R7
    if '$src="$R6\\work\\K2_006A01_greybox_g1_flail.blend"' in pr:
        pr = pr.replace(
            '$src="$R6\\work\\K2_006A01_greybox_g1_flail.blend"',
            '$src="$R7\\work\\K2_006A01_greybox_g1_flail.blend"',
            1,
        )
    elif '$src="$R7\\work\\K2_006A01_greybox_g1_flail.blend"' not in pr:
        raise SystemExit("pre $src needle missing")
    pr = pr.replace("R6_SRC_MISSING", "R7_SRC_MISSING")
    pr = pr.replace("R6_SRC_SHA_MISMATCH", "R7_SRC_SHA_MISMATCH")
    pr = pr.replace("R6_SRC_MUTATED", "R7_SRC_MUTATED")
    pr = pr.replace("G1_FLAIL_R8_COPY_SHA_MISMATCH", "G1_FLAIL_R8_COPY_SHA_MISMATCH")  # noop if already
    pr = pr.replace("G1_FLAIL_R7_COPY_SHA_MISMATCH", "G1_FLAIL_R8_COPY_SHA_MISMATCH")
    pr = pr.replace("C18_MISSING_FROM_R6", "C18_MISSING_FROM_R7")
    pr = pr.replace("R6_BLENDCACHE_MISSING", "R7_BLENDCACHE_MISSING")
    # C18/cache candidates from R7 first
    pr = pr.replace(
        '$c18Cands=@("$R6\\work\\assets\\C18","$R6\\work\\assets\\assets\\C18")',
        '$c18Cands=@("$R7\\work\\assets\\C18","$R7\\work\\assets\\assets\\C18")',
    )
    pr = pr.replace(
        '$cacheSrc="$R6\\work\\blendcache_K2_006A01_greybox_g1_flail"',
        '$cacheSrc="$R7\\work\\blendcache_K2_006A01_greybox_g1_flail"',
    )
    pr = pr.replace('$r6mod="$R6\\work\\K2_SCN01_modules_v3e_r9.blend"', '$r6mod="$R7\\work\\K2_SCN01_modules_v3e_r9.blend"')
    # r7 freeze checks: clone r6 freeze pattern with r7, keep r6
    # Add BEFORE_PRE and DURING_PRE and END checks
    r6_before = 'if ($r6b -ne $expR6blend) { Write-Output "R6_BLEND_MUTATED_BEFORE_PRE $r6b"; exit 2 }'
    if "R7_EXIT_MUTATED_BEFORE_PRE" not in pr:
        if r6_before not in pr:
            raise SystemExit("pre r6 before needle missing")
        block = (
            r6_before + "\n"
            + '$r7e=Get-Sha256 "$R7\\EXIT_G1_FLAIL_r7.json"; if ($r7e -ne $expR7exit) { Write-Output "R7_EXIT_MUTATED_BEFORE_PRE $r7e"; exit 2 }\n'
            + '$r7v=Get-Sha256 "$R7\\EXIT_G1_FLAIL_r7.validation.json"; if ($r7v -ne $expR7val) { Write-Output "R7_VAL_MUTATED_BEFORE_PRE $r7v"; exit 2 }\n'
            + '$r7b0=Get-Sha256 "$R7\\work\\K2_006A01_greybox_g1_flail.blend"; if ($r7b0 -ne $expR7blend) { Write-Output "R7_BLEND_MUTATED_BEFORE_PRE $r7b0"; exit 2 }'
        )
        pr = pr.replace(r6_before, block, 1)
    if "R7_EXIT_MUTATED_DURING_PRE" not in pr:
        r6d = 'if ($r6b2 -ne $expR6blend) { Write-Output "R6_BLEND_MUTATED_DURING_PRE $r6b2"; exit 2 }'
        if r6d not in pr:
            raise SystemExit("pre r6 during needle missing")
        block = (
            r6d + "\n"
            + '$r7e2=Get-Sha256 "$R7\\EXIT_G1_FLAIL_r7.json"; if ($r7e2 -ne $expR7exit) { Write-Output "R7_EXIT_MUTATED_DURING_PRE $r7e2"; exit 2 }\n'
            + '$r7v2=Get-Sha256 "$R7\\EXIT_G1_FLAIL_r7.validation.json"; if ($r7v2 -ne $expR7val) { Write-Output "R7_VAL_MUTATED_DURING_PRE $r7v2"; exit 2 }\n'
            + '$r7b2=Get-Sha256 "$R7\\work\\K2_006A01_greybox_g1_flail.blend"; if ($r7b2 -ne $expR7blend) { Write-Output "R7_BLEND_MUTATED_DURING_PRE $r7b2"; exit 2 }'
        )
        pr = pr.replace(r6d, block, 1)
    # json report keys
    pr = pr.replace("r6_src=$src; r6_src_sha=$srcSha; r6_untouched=$true;", "r7_src=$src; r7_src_sha=$srcSha; r7_untouched=$true;")
    if "R6_COPY_OK" in pr:
        pr = pr.replace("MOTHER_OK R6_COPY_OK", "MOTHER_OK R7_COPY_OK")
    # comment first line
    if "r6 saved" in pr[:500].lower() or "from r6" in pr[:800].lower():
        pr = pr.replace("r6 saved", "r7 saved", 1)
        pr = pr.replace("from r6", "from r7", 1)
    if EXP_R7BLEND not in pr or '$src="$R7\\work' not in pr:
        raise SystemExit("pre missing r7 start SHA/path")
    if "$R6=" not in pr or EXP_R6BLEND not in pr:
        raise SystemExit("pre dropped r6 freeze")
    write_bytes(DST / "pre.ps1", pr.encode("utf-8"))

    # --- validate_exit.ps1 (UTF-8 BOM) ---
    va = simple_r7_to_r8(read_text(SRC / "validate_exit.ps1"))
    # simple replace changed G1_FLAIL_r7 -> r8 (good), EXIT_G1_FLAIL_r7 -> r8. PROBLEM:
    # if validate had Check-Frozen r6 only, fine.
    # Comments "Never overwrite r6 EXIT... r7 EXIT" became "Never overwrite r6 ... r8 EXIT" — we need to mention not overwrite r7 EXIT.
    va = va.replace(
        f"# script_sha256_before/after = {OLD_G5}",
        f"# script_sha256_before/after = {EXP_G5}",
    )
    # After simple replace, expScript became? Only if it contained r7 path not the sha. SHA was e044c58f, still there.
    va = va.replace(
        f"$expScript='{OLD_G5}'",
        f"$expScript='{EXP_G5}'",
    )
    # forbid r7 session (simple replace wouldn't touch it; r7 session wasn't in r7 validator)
    if R7_SESSION not in va:
        if f"'{R6_SESSION}'" not in va:
            raise SystemExit("validate missing r6 session")
        va = va.replace(
            f"'{R6_SESSION}'",
            f"'{R7_SESSION}',\n  '{R6_SESSION}'",
            1,
        )
    # add r7 root + shas + freeze checks
    if "$r7root=" not in va:
        if "$r6root=" not in va:
            raise SystemExit("validate missing r6root")
        va = va.replace(
            "$r6root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'\n",
            "$r7root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7'\n"
            "$r6root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'\n",
            1,
        )
    if "$expR7exit=" not in va:
        va = va.replace(
            f"$expR6blend='{EXP_R6BLEND}'\n",
            f"$expR6blend='{EXP_R6BLEND}'\n"
            f"$expR7exit='{EXP_R7EXIT}'\n"
            f"$expR7val='{EXP_R7VAL}'\n"
            f"$expR7blend='{EXP_R7BLEND}'\n",
            1,
        )
    if "r7 FAIL EXIT" not in va:
        va = va.replace(
            "Check-Frozen (Join-Path $r6root 'work\\K2_006A01_greybox_g1_flail.blend') $expR6blend 'r6 work blend'\n",
            "Check-Frozen (Join-Path $r6root 'work\\K2_006A01_greybox_g1_flail.blend') $expR6blend 'r6 work blend'\n"
            "Check-Frozen (Join-Path $r7root 'EXIT_G1_FLAIL_r7.json') $expR7exit 'r7 FAIL EXIT'\n"
            "Check-Frozen (Join-Path $r7root 'EXIT_G1_FLAIL_r7.validation.json') $expR7val 'r7 validation'\n"
            "Check-Frozen (Join-Path $r7root 'work\\K2_006A01_greybox_g1_flail.blend') $expR7blend 'r7 work blend'\n",
            1,
        )
    # add hero overlap required evidence
    if "hero_wall_mesh_overlap" not in va:
        va = va.replace(
            "  @{check='穿插逐帧'; path='qa\\K2_006A01_g1_flail_collision_frames.csv'},\n",
            "  @{check='穿插逐帧'; path='qa\\K2_006A01_g1_flail_collision_frames.csv'},\n"
            "  @{check='hero_wall_mesh_overlap'; path='qa\\hero_wall_mesh_overlap.json'},\n",
            1,
        )
    # hits: keep null != 0; add revalidation_completed must be true (PASS path)
    if "revalidation_completed" not in va:
        va = va.replace(
            "    if ($null -eq $hits) { [void]$fails.Add('collision summary missing hits') }\n"
            "    elseif ($hits -ne 0) { [void]$fails.Add(\"collision hits=$hits\") }\n"
            "    else { [void]$checked.Add('collision hits=0') }\n",
            "    if ($null -eq $hits) { [void]$fails.Add('collision summary hits is null (null is not 0)') }\n"
            "    elseif ($hits -ne 0) { [void]$fails.Add(\"collision hits=$hits\") }\n"
            "    else { [void]$checked.Add('collision hits=0') }\n"
            "    $rev = $cj.revalidation_completed\n"
            "    if ($null -eq $rev) { [void]$fails.Add('collision summary missing revalidation_completed') }\n"
            "    elseif (-not ([bool]$rev -or [string]$rev -eq 'true')) { [void]$fails.Add(\"revalidation_completed=$rev (must be true; null is not 0)\") }\n"
            "    else { [void]$checked.Add('collision revalidation_completed=true') }\n",
            1,
        )
    # HasAsk: do not promote to PASS; do not rewrite a legitimate ASK into FAIL for missing later evidence
    old_ask = "  if ($HasAsk) { [void]$fails.Add('open ASK in this session') }\n"
    new_ask = (
        "  if ($HasAsk) {\n"
        "    [void]$checked.Add('HAS_ASK present; will not promote to PASS')\n"
        "    if ([string]$j.result -eq 'PASS') { [void]$fails.Add('ASK session cannot be PASS') }\n"
        "  }\n"
    )
    if old_ask not in va:
        raise SystemExit("validate HasAsk needle missing")
    va = va.replace(old_ask, new_ask, 1)
    # wrap "if ($j.result -ne 'PASS')" so ASK is allowed
    old_res = "  if ($j.result -ne 'PASS') { [void]$fails.Add(\"codex result=$($j.result)\") }\n"
    new_res = "  if (-not $HasAsk -and $j.result -ne 'PASS') { [void]$fails.Add(\"codex result=$($j.result)\") }\n"
    if old_res not in va:
        raise SystemExit("validate result!=PASS needle missing")
    va = va.replace(old_res, new_res, 1)
    # At the end, if HasAsk: drop incomplete-evidence fails, keep frozen/PASS-forbidden, verdict ASK, do not rewrite EXIT unless it was PASS
    old_end = (
        "if ($fails.Count -gt 0) {\n"
        "  if (Test-Path $ex) {\n"
        "    Assert-SafeTarget $ex\n"
        "    $bak = $ex + '.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss')\n"
        "    Assert-SafeTarget $bak\n"
        "    Copy-Item -LiteralPath $ex -Destination $bak -Force\n"
        "    Write-Output (\"BACKED_UP_EXIT $bak\")\n"
        "  }\n"
        "  if ($j) { $j.result = 'FAIL'; $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue @($fails) -Force; $out = $j }\n"
        "  else { $out = [ordered]@{ result='FAIL'; stage=$Phase; runner_fail_reasons=@($fails) } }\n"
        "  Assert-SafeTarget $ex\n"
        "  [IO.File]::WriteAllText($ex, ($out | ConvertTo-Json -Depth 8), (New-Object Text.UTF8Encoding $false))\n"
        "  Write-Output (\"VALIDATION FAIL: \" + ($fails -join ' | '))\n"
        "} else { Write-Output 'VALIDATION PASS' }\n"
    )
    new_end = (
        "if ($HasAsk) {\n"
        "  $keep = New-Object System.Collections.Generic.List[string]\n"
        "  foreach ($f in @($fails)) {\n"
        "    $keepIt = $false\n"
        "    if ($f -match 'mutated' -or $f -match 'forbidden session' -or $f -match 'ASK session cannot be PASS' -or $f -match 'REFUSING' -or $f -match 'wrote ' -or $f -match 'old tree') { $keepIt = $true }\n"
        "    if ($keepIt) { [void]$keep.Add($f) }\n"
        "  }\n"
        "  $fails = $keep\n"
        "}\n"
        "if ($HasAsk -and $fails.Count -eq 0) {\n"
        "  $res.verdict = 'ASK'\n"
        "  $res.fails = @()\n"
        "  [IO.File]::WriteAllText($valPath, ($res | ConvertTo-Json -Depth 8), (New-Object Text.UTF8Encoding $false))\n"
        "  if ($j -and [string]$j.result -eq 'PASS') {\n"
        "    Assert-SafeTarget $ex\n"
        "    $j.result = 'ASK'\n"
        "    [IO.File]::WriteAllText($ex, ($j | ConvertTo-Json -Depth 8), (New-Object Text.UTF8Encoding $false))\n"
        "  }\n"
        "  Write-Output 'VALIDATION ASK'\n"
        "} elseif ($fails.Count -gt 0) {\n"
        "  if (Test-Path $ex) {\n"
        "    Assert-SafeTarget $ex\n"
        "    $bak = $ex + '.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss')\n"
        "    Assert-SafeTarget $bak\n"
        "    Copy-Item -LiteralPath $ex -Destination $bak -Force\n"
        "    Write-Output (\"BACKED_UP_EXIT $bak\")\n"
        "  }\n"
        "  if ($HasAsk) {\n"
        "    $newRes = 'ASK'\n"
        "    if ($fails | Where-Object { $_ -match 'mutated' -or $_ -match 'forbidden session' }) { $newRes = 'FAIL' }\n"
        "  } else { $newRes = 'FAIL' }\n"
        "  if ($j) { $j.result = $newRes; $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue @($fails) -Force; $out = $j }\n"
        "  else { $out = [ordered]@{ result=$newRes; stage=$Phase; runner_fail_reasons=@($fails) } }\n"
        "  Assert-SafeTarget $ex\n"
        "  [IO.File]::WriteAllText($ex, ($out | ConvertTo-Json -Depth 8), (New-Object Text.UTF8Encoding $false))\n"
        "  Write-Output ((\"VALIDATION {0}: \" -f $newRes) + ($fails -join ' | '))\n"
        "} else { Write-Output 'VALIDATION PASS' }\n"
    )
    if old_end not in va:
        raise SystemExit("validate end needle missing")
    # $res is created just before old_end; new_end references $res — OK
    va = va.replace(old_end, new_end, 1)
    # header comment
    va = va.replace("Never overwrite r6 EXIT_G1_FLAIL_r6.json, r5", "Never overwrite r7 EXIT_G1_FLAIL_r7.json, r6 EXIT_G1_FLAIL_r6.json, r5")
    if EXP_G5 not in va or EXP_R7EXIT not in va or R7_SESSION not in va:
        raise SystemExit("validate missing new script SHA / r7 freeze / r7 session")
    if "if (-not $Root) { $Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8' }" not in va:
        raise SystemExit("validate Root not r8")
    if "if (-not $Phase) { $Phase = 'G1_FLAIL_r8' }" not in va:
        raise SystemExit("validate Phase not r8")
    write_bytes(DST / "validate_exit.ps1", b"\xef\xbb\xbf" + va.encode("utf-8"))
    print("PACK_CORE_OK")

if __name__ == "__main__":
    main()
