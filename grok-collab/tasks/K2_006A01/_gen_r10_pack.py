#!/usr/bin/env python3
"""Generate remaining _pc_stage_g1_flail_r10 files from r9 pack + current BRIEF/TASK/AGENTS.
Never writes into _pc_stage_g1_flail_r9 or r1-r9 trees.
Preserves official r10 playback + playback_path_diff.json already in DST.
"""
from __future__ import annotations
import pathlib, hashlib, shutil

SRC = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r9")
DST = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r10")
BRIEF_SRC = pathlib.Path("/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r10.md")
TASK_SRC = pathlib.Path("/workspace/tasks/K2_006A01/TASK.md")
AGENTS_SRC = pathlib.Path("/workspace/tasks/_rules/AGENTS.md")
K2_SRC = pathlib.Path("/workspace/tasks/_rules/K2.md")

EXP_BRIEF = "b051e72116345c3686fef0cbd4f24ec8ffd3f2a2482dfc2555b20c389755daf7"
EXP_TASK = "7179d926bcf8d0c8d5e71f16cc2fefd61c91bbafbf3923286870369aa54090a9"
EXP_AGENTS = "d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96"
EXP_K2 = "6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505"
EXP_G5 = "80383522af79042d8f4c1fec4b000f80b01ed9ae7038df4bef2f982c88211fd3"
OLD_G5 = "ac49dc6f8e6fa50dccde1c8b9dd589f86b8cd06866d14c17a01d23563419b489"
EXP_R9BLEND = "517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10"
EXP_R9EXIT = "baf6953d5b727ff729482ee56aadad9baa50e86a80ec04084c6de4c3553dd579"
EXP_R9VAL = "165ea9dbf986938a197e213bda43bbb3091c35d1647be9ead90fa9a09e7db935"
EXP_R9ASK = "30e642dd014900385269692363200625e72fc071b11ec0b8894b0cb44613ed4a"
EXP_R8BLEND = "e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68"
EXP_R8EXIT = "ae6f6fee89386e4397287704ca294024efc3d262401f33a7478ecea815396b94"
EXP_R8VAL = "946cacbc3e7152ca11bf80e02db108efede797d4cbdd79cad1e384b332889314"
EXP_R8ASK = "09949375e7176f492c21ae2532fd232e4772dcb7899e9d3fb5321cb1f96f5399"
EXP_R7BLEND = "78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab"
EXP_R7EXIT = "036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce"
EXP_R6SCRIPT = "3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902"
EXP_PROV = "06d17114bca64474e2d5146339e869fbf86a4b060f6a98ebfd979adace3aa986"
R9_SESSION = "01a1e482-a9be-7673-9cde-66997152ab18"
R8_SESSION = "01a1e415-9c29-73c0-868e-607b72f2ad3e"
OLD_BRIEF = "fa8874dc5d38abac92af67fd8814c1a4662afa286e5d73b044befd1dc819e699"
OLD_TASK = "80e3e754199c57e405bb533462559586e7671c62d5ff358c7307e1811776baac"

def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def write_bytes(p: pathlib.Path, data: bytes) -> None:
    p.write_bytes(data)

def read_text(p: pathlib.Path) -> str:
    b = p.read_bytes()
    if b.startswith(b"\xef\xbb\xbf"):
        return b.decode("utf-8-sig")
    return b.decode("utf-8")

def simple_r9_to_r10(text: str) -> str:
    text = text.replace("K2_006A01_greybox_g1_flail_r9", "K2_006A01_greybox_g1_flail_r10")
    text = text.replace("run_codex_g1_flail_r9", "run_codex_g1_flail_r10")
    text = text.replace("prompt_G1_FLAIL_r9", "prompt_G1_FLAIL_r10")
    text = text.replace("HEADER_G1_FLAIL_r9", "HEADER_G1_FLAIL_r10")
    text = text.replace("setup_g1_flail_r9", "setup_g1_flail_r10")
    text = text.replace("_g1_flail_r9_stage", "_g1_flail_r10_stage")
    text = text.replace("G1_FLAIL_r9", "G1_FLAIL_r10")
    text = text.replace("ASK_G1_FLAIL_r9", "ASK_G1_FLAIL_r10")
    text = text.replace("EXIT_G1_FLAIL_r9", "EXIT_G1_FLAIL_r10")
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
    must_sha(SRC / "run_live_playback.py", OLD_G5, "R9_PLAYBACK")
    must_sha(DST / "capsule_definition_provenance_r8.json", EXP_PROV, "PROV")

    for src, name, exp in [
        (BRIEF_SRC, "BRIEF.md", EXP_BRIEF),
        (TASK_SRC, "TASK.md", EXP_TASK),
        (AGENTS_SRC, "AGENTS.md", EXP_AGENTS),
        (K2_SRC, "K2.md", EXP_K2),
    ]:
        write_bytes(DST / name, src.read_bytes())
        must_sha(DST / name, exp, f"DST_{name}")

    simple = [
        ("check_header.ps1", "check_header.ps1"),
        ("launch.ps1", "launch.ps1"),
        ("launch_if_free.ps1", "launch_if_free.ps1"),
        ("mcp_bg_host.py", "mcp_bg_host.py"),
        ("mcp_blender.cmd", "mcp_blender.cmd"),
        ("post.ps1", "post.ps1"),
        ("start_host.ps1", "start_host.ps1"),
        ("stop_host.ps1", "stop_host.ps1"),
        ("wait_header.ps1", "wait_header.ps1"),
        ("run_codex_g1_flail_r9.ps1", "run_codex_g1_flail_r10.ps1"),
    ]
    for src_name, dst_name in simple:
        copy_named(SRC / src_name, dst_name, simple_r9_to_r10)

    rn_path = DST / "run_codex_g1_flail_r10.ps1"
    rn = read_text(rn_path)
    old = f"do not resume r8 {R8_SESSION}, r7"
    new = f"do not resume r9 {R9_SESSION}, r8 {R8_SESSION}, r7"
    if old in rn:
        rn = rn.replace(old, new, 1)
    elif f"do not resume r9 {R9_SESSION}" not in rn:
        raise SystemExit("runner comment resume needle missing")
    if R9_SESSION not in rn:
        raise SystemExit("runner missing r9 session ban")
    if "Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r10'" not in rn:
        raise SystemExit("runner Root not r10")
    write_bytes(rn_path, rn.encode("utf-8"))

    # --- setup ---
    st = simple_r9_to_r10(read_text(SRC / "setup_g1_flail_r9.ps1"))
    wline = "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r10'\n"
    r9line = "$R9='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r9'\n"
    r8line = "$R8='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'\n"
    if wline not in st:
        raise SystemExit("setup missing r10 W")
    if r9line not in st:
        if r8line in st:
            st = st.replace(r8line, r9line + r8line, 1)
        else:
            st = st.replace(wline, wline + r9line, 1)
    st = st.replace(f"$expBrief='{OLD_BRIEF}'", f"$expBrief='{EXP_BRIEF}'")
    if f"$expTask='{OLD_TASK}'" in st:
        st = st.replace(f"$expTask='{OLD_TASK}'", f"$expTask='{EXP_TASK}'")
    elif f"$expTask='{EXP_TASK}'" not in st:
        raise SystemExit("setup expTask needle missing")
    st = st.replace(f"$expScript='{OLD_G5}'", f"$expScript='{EXP_G5}'")
    r8b = f"$expR8blend='{EXP_R8BLEND}'\n"
    r9vars = (
        f"$expR9exit='{EXP_R9EXIT}'\n"
        f"$expR9val='{EXP_R9VAL}'\n"
        f"$expR9ask='{EXP_R9ASK}'\n"
        f"$expR9blend='{EXP_R9BLEND}'\n"
        f"$expR6script='{EXP_R6SCRIPT}'\n"
        f"$expProv='{EXP_PROV}'\n"
    )
    if "$expR9exit=" not in st:
        if r8b not in st:
            raise SystemExit("setup missing expR8blend")
        st = st.replace(r8b, r8b + r9vars, 1)
    old_ref = "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $R7 -or $W -eq $R8 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }"
    new_ref = "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $R7 -or $W -eq $R8 -or $W -eq $R9 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }"
    if old_ref not in st:
        raise SystemExit("setup refuse needle missing")
    st = st.replace(old_ref, new_ref, 1)
    if "if (Test-Path \"$R9\\RUNNING.lock\")" not in st:
        st = st.replace(
            "if (Test-Path \"$R8\\RUNNING.lock\") { Write-Output 'R8_LOCK_EXISTS'; exit 2 }\n",
            "if (Test-Path \"$R9\\RUNNING.lock\") { Write-Output 'R9_LOCK_EXISTS'; exit 2 }\n"
            "if (Test-Path \"$R8\\RUNNING.lock\") { Write-Output 'R8_LOCK_EXISTS'; exit 2 }\n",
            1,
        )
    r8_triple = (
        '  @("$R8\\EXIT_G1_FLAIL_r8.json",$expR8exit,\'R8_EXIT\'),\n'
        '  @("$R8\\EXIT_G1_FLAIL_r8.validation.json",$expR8val,\'R8_VAL\'),\n'
        '  @("$R8\\ASK_G1_FLAIL_r8.json",$expR8ask,\'R8_ASK\'),\n'
        '  @("$R8\\work\\K2_006A01_greybox_g1_flail.blend",$expR8blend,\'R8_BLEND\'),'
    )
    r9_triple = (
        r8_triple + "\n"
        '  @("$R9\\EXIT_G1_FLAIL_r9.json",$expR9exit,\'R9_EXIT\'),\n'
        '  @("$R9\\EXIT_G1_FLAIL_r9.validation.json",$expR9val,\'R9_VAL\'),\n'
        '  @("$R9\\ASK_G1_FLAIL_r9.json",$expR9ask,\'R9_ASK\'),\n'
        '  @("$R9\\work\\K2_006A01_greybox_g1_flail.blend",$expR9blend,\'R9_BLEND\'),'
    )
    if r8_triple not in st:
        raise SystemExit("setup r8 freeze triple missing")
    if "@(\"$R9\\EXIT_G1_FLAIL_r9.json\"" not in st:
        st = st.replace(r8_triple, r9_triple, 1)
    if "R9_EXIT_MUTATED_DURING_SETUP" not in st:
        anchor = 'if ($r8bNow -ne $expR8blend) { Write-Output "R8_BLEND_MUTATED_DURING_SETUP $r8bNow"; exit 2 }\n'
        if anchor not in st:
            raise SystemExit("setup r8 end mutation needle missing")
        inject = (
            anchor
            + '$r9eNow=Get-Sha256 "$R9\\EXIT_G1_FLAIL_r9.json"; if ($r9eNow -ne $expR9exit) { Write-Output "R9_EXIT_MUTATED_DURING_SETUP $r9eNow"; exit 2 }\n'
            + '$r9vNow=Get-Sha256 "$R9\\EXIT_G1_FLAIL_r9.validation.json"; if ($r9vNow -ne $expR9val) { Write-Output "R9_VAL_MUTATED_DURING_SETUP $r9vNow"; exit 2 }\n'
            + '$r9aNow=Get-Sha256 "$R9\\ASK_G1_FLAIL_r9.json"; if ($r9aNow -ne $expR9ask) { Write-Output "R9_ASK_MUTATED_DURING_SETUP $r9aNow"; exit 2 }\n'
            + '$r9bNow=Get-Sha256 "$R9\\work\\K2_006A01_greybox_g1_flail.blend"; if ($r9bNow -ne $expR9blend) { Write-Output "R9_BLEND_MUTATED_DURING_SETUP $r9bNow"; exit 2 }\n'
        )
        st = st.replace(anchor, inject, 1)
    # copy known provenance sidecar (do not invent other dep SHAs)
    if "capsule_definition_provenance_r8.json" not in st:
        st = st.replace(
            "Copy-Stage 'run_live_playback.py' \"$W\\ref\\run_live_playback.py\" $expScript\n",
            "Copy-Stage 'run_live_playback.py' \"$W\\ref\\run_live_playback.py\" $expScript\n"
            "Copy-Stage 'capsule_definition_provenance_r8.json' \"$W\\ref\\capsule_definition_provenance_r8.json\" $expProv\n",
            1,
        )
    if EXP_BRIEF not in st or EXP_G5 not in st or EXP_R9BLEND not in st or EXP_TASK not in st:
        raise SystemExit("setup missing new SHAs")
    write_bytes(DST / "setup_g1_flail_r10.ps1", st.encode("utf-8"))

    # --- pre.ps1 ---
    pr = simple_r9_to_r10(read_text(SRC / "pre.ps1"))
    wline = "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r10'\n"
    r8line = "$R8='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'\n"
    r9line = "$R9='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r9'\n"
    if wline not in pr:
        raise SystemExit("pre missing r10 W")
    if r9line not in pr:
        if r8line in pr:
            pr = pr.replace(r8line, r9line + r8line, 1)
        else:
            pr = pr.replace(wline, wline + r9line, 1)
    if f"$expSrc='{EXP_R8BLEND}'" in pr:
        pr = pr.replace(f"$expSrc='{EXP_R8BLEND}'", f"$expSrc='{EXP_R9BLEND}'", 1)
    elif f"$expSrc='{EXP_R9BLEND}'" not in pr:
        raise SystemExit("pre expSrc not r8 start as expected")
    if "$expR9blend=" not in pr:
        r8b = f"$expR8blend='{EXP_R8BLEND}'\n"
        if r8b not in pr:
            raise SystemExit("pre missing expR8blend")
        pr = pr.replace(
            r8b,
            r8b
            + f"$expR9exit='{EXP_R9EXIT}'\n"
            + f"$expR9val='{EXP_R9VAL}'\n"
            + f"$expR9ask='{EXP_R9ASK}'\n"
            + f"$expR9blend='{EXP_R9BLEND}'\n",
            1,
        )
    if '$src="$R8\\work\\K2_006A01_greybox_g1_flail.blend"' in pr:
        pr = pr.replace(
            '$src="$R8\\work\\K2_006A01_greybox_g1_flail.blend"',
            '$src="$R9\\work\\K2_006A01_greybox_g1_flail.blend"',
            1,
        )
    elif '$src="$R9\\work\\K2_006A01_greybox_g1_flail.blend"' not in pr:
        raise SystemExit("pre $src needle missing")
    pr = pr.replace("R8_SRC_MISSING", "R9_SRC_MISSING")
    pr = pr.replace("R8_SRC_SHA_MISMATCH", "R9_SRC_SHA_MISMATCH")
    pr = pr.replace("R8_SRC_MUTATED", "R9_SRC_MUTATED")
    pr = pr.replace("G1_FLAIL_R9_COPY_SHA_MISMATCH", "G1_FLAIL_R10_COPY_SHA_MISMATCH")
    pr = pr.replace("G1_FLAIL_R10_COPY_SHA_MISMATCH", "G1_FLAIL_R10_COPY_SHA_MISMATCH")
    pr = pr.replace("C18_MISSING_FROM_R8", "C18_MISSING_FROM_R9")
    pr = pr.replace("R8_BLENDCACHE_MISSING", "R9_BLENDCACHE_MISSING")
    pr = pr.replace(
        '$c18Cands=@("$R8\\work\\assets\\C18","$R8\\work\\assets\\assets\\C18")',
        '$c18Cands=@("$R9\\work\\assets\\C18","$R9\\work\\assets\\assets\\C18")',
    )
    pr = pr.replace(
        '$cacheSrc="$R8\\work\\blendcache_K2_006A01_greybox_g1_flail"',
        '$cacheSrc="$R9\\work\\blendcache_K2_006A01_greybox_g1_flail"',
    )
    pr = pr.replace('$r6mod="$R8\\work\\K2_SCN01_modules_v3e_r9.blend"', '$r6mod="$R9\\work\\K2_SCN01_modules_v3e_r9.blend"')
    r8_before_end = 'if ($r8b0 -ne $expR8blend) { Write-Output "R8_BLEND_MUTATED_BEFORE_PRE $r8b0"; exit 2 }'
    if "R9_EXIT_MUTATED_BEFORE_PRE" not in pr:
        if r8_before_end not in pr:
            raise SystemExit("pre r8 before needle missing")
        block = (
            r8_before_end + "\n"
            + '$r9e=Get-Sha256 "$R9\\EXIT_G1_FLAIL_r9.json"; if ($r9e -ne $expR9exit) { Write-Output "R9_EXIT_MUTATED_BEFORE_PRE $r9e"; exit 2 }\n'
            + '$r9v=Get-Sha256 "$R9\\EXIT_G1_FLAIL_r9.validation.json"; if ($r9v -ne $expR9val) { Write-Output "R9_VAL_MUTATED_BEFORE_PRE $r9v"; exit 2 }\n'
            + '$r9a=Get-Sha256 "$R9\\ASK_G1_FLAIL_r9.json"; if ($r9a -ne $expR9ask) { Write-Output "R9_ASK_MUTATED_BEFORE_PRE $r9a"; exit 2 }\n'
            + '$r9b0=Get-Sha256 "$R9\\work\\K2_006A01_greybox_g1_flail.blend"; if ($r9b0 -ne $expR9blend) { Write-Output "R9_BLEND_MUTATED_BEFORE_PRE $r9b0"; exit 2 }'
        )
        pr = pr.replace(r8_before_end, block, 1)
    if "R9_EXIT_MUTATED_DURING_PRE" not in pr:
        r8d = 'if ($r8b2 -ne $expR8blend) { Write-Output "R8_BLEND_MUTATED_DURING_PRE $r8b2"; exit 2 }'
        if r8d not in pr:
            raise SystemExit("pre r8 during needle missing")
        block = (
            r8d + "\n"
            + '$r9e2=Get-Sha256 "$R9\\EXIT_G1_FLAIL_r9.json"; if ($r9e2 -ne $expR9exit) { Write-Output "R9_EXIT_MUTATED_DURING_PRE $r9e2"; exit 2 }\n'
            + '$r9v2=Get-Sha256 "$R9\\EXIT_G1_FLAIL_r9.validation.json"; if ($r9v2 -ne $expR9val) { Write-Output "R9_VAL_MUTATED_DURING_PRE $r9v2"; exit 2 }\n'
            + '$r9a2=Get-Sha256 "$R9\\ASK_G1_FLAIL_r9.json"; if ($r9a2 -ne $expR9ask) { Write-Output "R9_ASK_MUTATED_DURING_PRE $r9a2"; exit 2 }\n'
            + '$r9b2=Get-Sha256 "$R9\\work\\K2_006A01_greybox_g1_flail.blend"; if ($r9b2 -ne $expR9blend) { Write-Output "R9_BLEND_MUTATED_DURING_PRE $r9b2"; exit 2 }'
        )
        pr = pr.replace(r8d, block, 1)
    pr = pr.replace("r8_src=$src; r8_src_sha=$srcSha; r8_untouched=$true;", "r9_src=$src; r9_src_sha=$srcSha; r9_untouched=$true;")
    pr = pr.replace("MOTHER_OK R8_COPY_OK", "MOTHER_OK R9_COPY_OK")
    if EXP_R9BLEND not in pr or '$src="$R9\\work' not in pr:
        raise SystemExit("pre missing r9 start SHA/path")
    if "$R8=" not in pr or EXP_R8BLEND not in pr:
        raise SystemExit("pre dropped r8 freeze")
    write_bytes(DST / "pre.ps1", pr.encode("utf-8"))

    # --- validate_exit.ps1 UTF-8 BOM ---
    va = simple_r9_to_r10(read_text(SRC / "validate_exit.ps1"))
    va = va.replace(f"$expScript='{OLD_G5}'", f"$expScript='{EXP_G5}'")
    if R9_SESSION not in va:
        if f"'{R8_SESSION}'" not in va:
            raise SystemExit("validate missing r8 session")
        va = va.replace(f"'{R8_SESSION}'", f"'{R9_SESSION}',\n  '{R8_SESSION}'", 1)
    if "$r9root=" not in va:
        if "$r8root=" not in va:
            raise SystemExit("validate missing r8root")
        va = va.replace(
            "$r8root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'\n",
            "$r9root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r9'\n"
            "$r8root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'\n",
            1,
        )
    if "$expR9exit=" not in va:
        va = va.replace(
            f"$expR8blend='{EXP_R8BLEND}'\n",
            f"$expR8blend='{EXP_R8BLEND}'\n"
            f"$expR9exit='{EXP_R9EXIT}'\n"
            f"$expR9val='{EXP_R9VAL}'\n"
            f"$expR9ask='{EXP_R9ASK}'\n"
            f"$expR9blend='{EXP_R9BLEND}'\n"
            f"$expR6script='{EXP_R6SCRIPT}'\n"
            f"$expProv='{EXP_PROV}'\n",
            1,
        )
    if "r9 ASK EXIT" not in va:
        va = va.replace(
            "Check-Frozen (Join-Path $r8root 'work\\K2_006A01_greybox_g1_flail.blend') $expR8blend 'r8 work blend'\n",
            "Check-Frozen (Join-Path $r8root 'work\\K2_006A01_greybox_g1_flail.blend') $expR8blend 'r8 work blend'\n"
            "Check-Frozen (Join-Path $r9root 'EXIT_G1_FLAIL_r9.json') $expR9exit 'r9 ASK EXIT'\n"
            "Check-Frozen (Join-Path $r9root 'EXIT_G1_FLAIL_r9.validation.json') $expR9val 'r9 validation'\n"
            "Check-Frozen (Join-Path $r9root 'ASK_G1_FLAIL_r9.json') $expR9ask 'r9 ASK'\n"
            "Check-Frozen (Join-Path $r9root 'work\\K2_006A01_greybox_g1_flail.blend') $expR9blend 'r9 work blend'\n",
            1,
        )
    if "collision_validator_manifest" not in va:
        va = va.replace(
            "  @{check='skeleton06_offset'; path='qa\\skeleton06_offset.json'},\n",
            "  @{check='skeleton06_offset'; path='qa\\skeleton06_offset.json'},\n"
            "  @{check='collision_validator_manifest'; path='qa\\collision_validator_manifest.json'},\n"
            "  @{check='capsule_definition_provenance'; path='qa\\capsule_definition_provenance.json'},\n",
            1,
        )
    # keep X at 20.393; do not require another 20.400->20.393 write
    old_sk = 'if ([math]::Abs($xb - 20.400) -gt 0.0005) { [void]$fails.Add("skeleton06 x_before=$xb (expected 20.400)") }\n'
    old_sk2 = '          if ([math]::Abs($xa - 20.393) -gt 0.0005) { [void]$fails.Add("skeleton06 x_after=$xa (must be 20.393; unapproved values forbidden)") }\n'
    old_sk3 = '          else { [void]$checked.Add(\'skeleton06 X 20.400->20.393\') }\n'
    if old_sk in va:
        va = va.replace(
            old_sk + '        ' + old_sk2 + '          ' + old_sk3 if False else old_sk,
            'if (([math]::Abs($xb - 20.393) -gt 0.0005) -and ([math]::Abs($xb - 20.39299964904785) -gt 0.0005)) { [void]$fails.Add("skeleton06 x_before=$xb (must remain 20.393; no further retreat)") }\n',
            1,
        )
    if 'must be 20.393; unapproved values forbidden' in va:
        va = va.replace(
            'if ([math]::Abs($xa - 20.393) -gt 0.0005) { [void]$fails.Add("skeleton06 x_after=$xa (must be 20.393; unapproved values forbidden)") }\n',
            'if (([math]::Abs($xa - 20.393) -gt 0.0005) -and ([math]::Abs($xa - 20.39299964904785) -gt 0.0005)) { [void]$fails.Add("skeleton06 x_after=$xa (must remain 20.393; no further retreat)") }\n',
            1,
        )
        va = va.replace(
            "else { [void]$checked.Add('skeleton06 X 20.400->20.393') }\n",
            "else { [void]$checked.Add('skeleton06 X remains 20.393') }\n",
            1,
        )
    # if copied r6 script exists under W/ref/collision_validator, check known SHA only (no invented deps)
    if "expR6script" in va and "R6_SCRIPT_COPY_SHA" not in va:
        needle = "    $offp = Join-Path $Root 'qa\\skeleton06_offset.json'\n"
        extra = (
            "    $cands = @(Get-ChildItem -LiteralPath (Join-Path $Root 'ref\\collision_validator') -Filter 'r6_collision.py' -Recurse -ErrorAction SilentlyContinue)\n"
            "    if ($cands) {\n"
            "      $cs = Get-FileHash $cands[0].FullName -Algorithm SHA256\n"
            "      if ($cs.Hash.ToLower() -ne $expR6script) { [void]$fails.Add(\"r6_collision.py copy sha=$($cs.Hash.ToLower()) != $expR6script\") }\n"
            "      else { [void]$checked.Add('r6_collision.py copy SHA matches frozen source') }\n"
            "    }\n"
            + needle
        )
        if needle not in va:
            raise SystemExit("validate offset needle missing")
        va = va.replace(needle, extra, 1)
    if "Never overwrite r8 EXIT_G1_FLAIL_r8.json / ASK_G1_FLAIL_r8.json" in va:
        va = va.replace(
            "Never overwrite r8 EXIT_G1_FLAIL_r8.json / ASK_G1_FLAIL_r8.json, r7 EXIT_G1_FLAIL_r7.json, r6",
            "Never overwrite r9 EXIT_G1_FLAIL_r9.json / ASK_G1_FLAIL_r9.json, r8 EXIT_G1_FLAIL_r8.json / ASK_G1_FLAIL_r8.json, r7 EXIT_G1_FLAIL_r7.json, r6",
        )
    if EXP_G5 not in va or EXP_R9EXIT not in va or R9_SESSION not in va or EXP_R9ASK not in va:
        raise SystemExit("validate missing new script SHA / r9 freeze / r9 session")
    if "if (-not $Root) { $Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r10' }" not in va:
        raise SystemExit("validate Root not r10")
    if "if (-not $Phase) { $Phase = 'G1_FLAIL_r10' }" not in va:
        raise SystemExit("validate Phase not r10")
    write_bytes(DST / "validate_exit.ps1", b"\xef\xbb\xbf" + va.encode("utf-8"))
    print("PACK_CORE_OK")

if __name__ == "__main__":
    main()
