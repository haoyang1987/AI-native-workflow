#!/usr/bin/env python3
"""Generate remaining _pc_stage_g1_flail_r9 files from r8 pack + current BRIEF/TASK/AGENTS.
Never writes into _pc_stage_g1_flail_r8 or r1-r8 trees.
Preserves official r9 playback + playback_path_diff.json already in DST.
"""
from __future__ import annotations
import pathlib, hashlib

SRC = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r8")
DST = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r9")
BRIEF_SRC = pathlib.Path("/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r9.md")
TASK_SRC = pathlib.Path("/workspace/tasks/K2_006A01/TASK.md")
AGENTS_SRC = pathlib.Path("/workspace/tasks/_rules/AGENTS.md")
K2_SRC = pathlib.Path("/workspace/tasks/_rules/K2.md")

EXP_BRIEF = "fa8874dc5d38abac92af67fd8814c1a4662afa286e5d73b044befd1dc819e699"
EXP_TASK = "80e3e754199c57e405bb533462559586e7671c62d5ff358c7307e1811776baac"
EXP_AGENTS = "d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96"
EXP_K2 = "6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505"
EXP_G5 = "ac49dc6f8e6fa50dccde1c8b9dd589f86b8cd06866d14c17a01d23563419b489"
OLD_G5 = "bdd27e85c106d27ec3e324b6603f089cfd3cb3b43258f0e629c5e97f5c6281df"
EXP_R8BLEND = "e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68"
EXP_R8EXIT = "ae6f6fee89386e4397287704ca294024efc3d262401f33a7478ecea815396b94"
EXP_R8VAL = "946cacbc3e7152ca11bf80e02db108efede797d4cbdd79cad1e384b332889314"
EXP_R8ASK = "09949375e7176f492c21ae2532fd232e4772dcb7899e9d3fb5321cb1f96f5399"
EXP_R7BLEND = "78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab"
EXP_R7EXIT = "036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce"
EXP_R7VAL = "396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044"
R8_SESSION = "01a1e415-9c29-73c0-868e-607b72f2ad3e"
R7_SESSION = "01a1e3a6-8014-73d2-b193-fc23f65291c8"
OLD_BRIEF = "0619fc06ed0852532b66dd891b7a77cc6413b172aae1968783e5db0b8f57a5c7"
OLD_TASK = "266948220b27598ebd0a6cd6edd7ff6cd69c61a8ed32ebf7c144e2e332ed1d08"

def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def write_bytes(p: pathlib.Path, data: bytes) -> None:
    p.write_bytes(data)

def read_text(p: pathlib.Path) -> str:
    b = p.read_bytes()
    if b.startswith(b"\xef\xbb\xbf"):
        return b.decode("utf-8-sig")
    return b.decode("utf-8")

def simple_r8_to_r9(text: str) -> str:
    text = text.replace("K2_006A01_greybox_g1_flail_r8", "K2_006A01_greybox_g1_flail_r9")
    text = text.replace("run_codex_g1_flail_r8", "run_codex_g1_flail_r9")
    text = text.replace("prompt_G1_FLAIL_r8", "prompt_G1_FLAIL_r9")
    text = text.replace("HEADER_G1_FLAIL_r8", "HEADER_G1_FLAIL_r9")
    text = text.replace("setup_g1_flail_r8", "setup_g1_flail_r9")
    text = text.replace("_g1_flail_r8_stage", "_g1_flail_r9_stage")
    text = text.replace("G1_FLAIL_r8", "G1_FLAIL_r9")
    text = text.replace("ASK_G1_FLAIL_r8", "ASK_G1_FLAIL_r9")
    text = text.replace("EXIT_G1_FLAIL_r8", "EXIT_G1_FLAIL_r9")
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
    must_sha(SRC / "run_live_playback.py", OLD_G5, "R8_PLAYBACK")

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
        ("run_codex_g1_flail_r8.ps1", "run_codex_g1_flail_r9.ps1"),
    ]
    for src_name, dst_name in simple:
        copy_named(SRC / src_name, dst_name, simple_r8_to_r9)

    # --- runner ---
    rn_path = DST / "run_codex_g1_flail_r9.ps1"
    rn = read_text(rn_path)
    old = "do not resume r7 01a1e3a6-8014-73d2-b193-fc23f65291c8, r6"
    new = f"do not resume r8 {R8_SESSION}, r7 {R7_SESSION}, r6"
    if old in rn:
        rn = rn.replace(old, new, 1)
    elif f"do not resume r8 {R8_SESSION}" not in rn:
        raise SystemExit("runner comment resume needle missing")
    if R8_SESSION not in rn:
        raise SystemExit("runner missing r8 session ban")
    if "Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r9'" not in rn:
        raise SystemExit("runner Root not r9")
    write_bytes(rn_path, rn.encode("utf-8"))

    # --- setup ---
    st = simple_r8_to_r9(read_text(SRC / "setup_g1_flail_r8.ps1"))
    wline = "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r9'\n"
    r8line = "$R8='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'\n"
    if wline not in st:
        raise SystemExit("setup missing r9 W")
    if r8line not in st:
        st = st.replace(wline, wline + r8line, 1)
    st = st.replace(f"$expBrief='{OLD_BRIEF}'", f"$expBrief='{EXP_BRIEF}'")
    # TASK sha in r8 pack may still be old; current TASK is newer
    if f"$expTask='{OLD_TASK}'" in st:
        st = st.replace(f"$expTask='{OLD_TASK}'", f"$expTask='{EXP_TASK}'")
    elif f"$expTask='{EXP_TASK}'" not in st:
        raise SystemExit("setup expTask needle missing")
    st = st.replace(f"$expScript='{OLD_G5}'", f"$expScript='{EXP_G5}'")
    r7b = f"$expR7blend='{EXP_R7BLEND}'\n"
    r8vars = (
        f"$expR8exit='{EXP_R8EXIT}'\n"
        f"$expR8val='{EXP_R8VAL}'\n"
        f"$expR8ask='{EXP_R8ASK}'\n"
        f"$expR8blend='{EXP_R8BLEND}'\n"
    )
    if "$expR8exit=" not in st:
        if r7b not in st:
            raise SystemExit("setup missing expR7blend")
        st = st.replace(r7b, r7b + r8vars, 1)
    old_ref = "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $R7 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }"
    new_ref = "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $R7 -or $W -eq $R8 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }"
    if old_ref not in st:
        raise SystemExit("setup refuse needle missing")
    st = st.replace(old_ref, new_ref, 1)
    if "if (Test-Path \"$R8\\RUNNING.lock\")" not in st:
        st = st.replace(
            "if (Test-Path \"$R7\\RUNNING.lock\") { Write-Output 'R7_LOCK_EXISTS'; exit 2 }\n",
            "if (Test-Path \"$R8\\RUNNING.lock\") { Write-Output 'R8_LOCK_EXISTS'; exit 2 }\n"
            "if (Test-Path \"$R7\\RUNNING.lock\") { Write-Output 'R7_LOCK_EXISTS'; exit 2 }\n",
            1,
        )
    r7_triple = (
        '  @("$R7\\EXIT_G1_FLAIL_r7.json",$expR7exit,\'R7_EXIT\'),\n'
        '  @("$R7\\EXIT_G1_FLAIL_r7.validation.json",$expR7val,\'R7_VAL\'),\n'
        '  @("$R7\\work\\K2_006A01_greybox_g1_flail.blend",$expR7blend,\'R7_BLEND\'),'
    )
    r8_triple = (
        r7_triple + "\n"
        '  @("$R8\\EXIT_G1_FLAIL_r8.json",$expR8exit,\'R8_EXIT\'),\n'
        '  @("$R8\\EXIT_G1_FLAIL_r8.validation.json",$expR8val,\'R8_VAL\'),\n'
        '  @("$R8\\ASK_G1_FLAIL_r8.json",$expR8ask,\'R8_ASK\'),\n'
        '  @("$R8\\work\\K2_006A01_greybox_g1_flail.blend",$expR8blend,\'R8_BLEND\'),'
    )
    if r7_triple not in st:
        raise SystemExit("setup r7 freeze triple missing")
    if "@(\"$R8\\EXIT_G1_FLAIL_r8.json\"" not in st:
        st = st.replace(r7_triple, r8_triple, 1)
    if "R8_EXIT_MUTATED_DURING_SETUP" not in st:
        anchor = 'if ($r7bNow -ne $expR7blend) { Write-Output "R7_BLEND_MUTATED_DURING_SETUP $r7bNow"; exit 2 }\n'
        if anchor not in st:
            raise SystemExit("setup r7 end mutation needle missing")
        inject = (
            anchor
            + '$r8eNow=Get-Sha256 "$R8\\EXIT_G1_FLAIL_r8.json"; if ($r8eNow -ne $expR8exit) { Write-Output "R8_EXIT_MUTATED_DURING_SETUP $r8eNow"; exit 2 }\n'
            + '$r8vNow=Get-Sha256 "$R8\\EXIT_G1_FLAIL_r8.validation.json"; if ($r8vNow -ne $expR8val) { Write-Output "R8_VAL_MUTATED_DURING_SETUP $r8vNow"; exit 2 }\n'
            + '$r8aNow=Get-Sha256 "$R8\\ASK_G1_FLAIL_r8.json"; if ($r8aNow -ne $expR8ask) { Write-Output "R8_ASK_MUTATED_DURING_SETUP $r8aNow"; exit 2 }\n'
            + '$r8bNow=Get-Sha256 "$R8\\work\\K2_006A01_greybox_g1_flail.blend"; if ($r8bNow -ne $expR8blend) { Write-Output "R8_BLEND_MUTATED_DURING_SETUP $r8bNow"; exit 2 }\n'
        )
        st = st.replace(anchor, inject, 1)
    if EXP_BRIEF not in st or EXP_G5 not in st or EXP_R8BLEND not in st or EXP_TASK not in st:
        raise SystemExit("setup missing new SHAs")
    write_bytes(DST / "setup_g1_flail_r9.ps1", st.encode("utf-8"))

    # --- pre.ps1 ---
    pr = simple_r8_to_r9(read_text(SRC / "pre.ps1"))
    wline = "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r9'\n"
    r7line = "$R7='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7'\n"
    r8line = "$R8='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'\n"
    if wline not in pr:
        raise SystemExit("pre missing r9 W")
    if r8line not in pr:
        if r7line in pr:
            pr = pr.replace(r7line, r8line + r7line, 1)
        else:
            pr = pr.replace(wline, wline + r8line, 1)
    # start blend is r8
    if f"$expSrc='{EXP_R7BLEND}'" in pr:
        pr = pr.replace(f"$expSrc='{EXP_R7BLEND}'", f"$expSrc='{EXP_R8BLEND}'", 1)
    elif f"$expSrc='{EXP_R8BLEND}'" not in pr:
        raise SystemExit("pre expSrc not r7 start as expected")
    if "$expR8blend=" not in pr:
        r7b = f"$expR7blend='{EXP_R7BLEND}'\n"
        if r7b not in pr:
            raise SystemExit("pre missing expR7blend")
        pr = pr.replace(
            r7b,
            r7b
            + f"$expR8exit='{EXP_R8EXIT}'\n"
            + f"$expR8val='{EXP_R8VAL}'\n"
            + f"$expR8ask='{EXP_R8ASK}'\n"
            + f"$expR8blend='{EXP_R8BLEND}'\n",
            1,
        )
    if '$src="$R7\\work\\K2_006A01_greybox_g1_flail.blend"' in pr:
        pr = pr.replace(
            '$src="$R7\\work\\K2_006A01_greybox_g1_flail.blend"',
            '$src="$R8\\work\\K2_006A01_greybox_g1_flail.blend"',
            1,
        )
    elif '$src="$R8\\work\\K2_006A01_greybox_g1_flail.blend"' not in pr:
        raise SystemExit("pre $src needle missing")
    # start-source labels only (do not rewrite r7 freeze messages)
    pr = pr.replace("R7_SRC_MISSING", "R8_SRC_MISSING")
    pr = pr.replace("R7_SRC_SHA_MISMATCH", "R8_SRC_SHA_MISMATCH")
    pr = pr.replace("R7_SRC_MUTATED", "R8_SRC_MUTATED")
    pr = pr.replace("G1_FLAIL_R9_COPY_SHA_MISMATCH", "G1_FLAIL_R9_COPY_SHA_MISMATCH")
    pr = pr.replace("G1_FLAIL_R8_COPY_SHA_MISMATCH", "G1_FLAIL_R9_COPY_SHA_MISMATCH")
    pr = pr.replace("C18_MISSING_FROM_R7", "C18_MISSING_FROM_R8")
    pr = pr.replace("R7_BLENDCACHE_MISSING", "R8_BLENDCACHE_MISSING")
    pr = pr.replace(
        '$c18Cands=@("$R7\\work\\assets\\C18","$R7\\work\\assets\\assets\\C18")',
        '$c18Cands=@("$R8\\work\\assets\\C18","$R8\\work\\assets\\assets\\C18")',
    )
    pr = pr.replace(
        '$cacheSrc="$R7\\work\\blendcache_K2_006A01_greybox_g1_flail"',
        '$cacheSrc="$R8\\work\\blendcache_K2_006A01_greybox_g1_flail"',
    )
    # modules candidate: r8 first if present
    pr = pr.replace('$r6mod="$R7\\work\\K2_SCN01_modules_v3e_r9.blend"', '$r6mod="$R8\\work\\K2_SCN01_modules_v3e_r9.blend"')
    r7_before_end = 'if ($r7b0 -ne $expR7blend) { Write-Output "R7_BLEND_MUTATED_BEFORE_PRE $r7b0"; exit 2 }'
    if "R8_EXIT_MUTATED_BEFORE_PRE" not in pr:
        if r7_before_end not in pr:
            raise SystemExit("pre r7 before needle missing")
        block = (
            r7_before_end + "\n"
            + '$r8e=Get-Sha256 "$R8\\EXIT_G1_FLAIL_r8.json"; if ($r8e -ne $expR8exit) { Write-Output "R8_EXIT_MUTATED_BEFORE_PRE $r8e"; exit 2 }\n'
            + '$r8v=Get-Sha256 "$R8\\EXIT_G1_FLAIL_r8.validation.json"; if ($r8v -ne $expR8val) { Write-Output "R8_VAL_MUTATED_BEFORE_PRE $r8v"; exit 2 }\n'
            + '$r8a=Get-Sha256 "$R8\\ASK_G1_FLAIL_r8.json"; if ($r8a -ne $expR8ask) { Write-Output "R8_ASK_MUTATED_BEFORE_PRE $r8a"; exit 2 }\n'
            + '$r8b0=Get-Sha256 "$R8\\work\\K2_006A01_greybox_g1_flail.blend"; if ($r8b0 -ne $expR8blend) { Write-Output "R8_BLEND_MUTATED_BEFORE_PRE $r8b0"; exit 2 }'
        )
        pr = pr.replace(r7_before_end, block, 1)
    if "R8_EXIT_MUTATED_DURING_PRE" not in pr:
        r7d = 'if ($r7b2 -ne $expR7blend) { Write-Output "R7_BLEND_MUTATED_DURING_PRE $r7b2"; exit 2 }'
        if r7d not in pr:
            raise SystemExit("pre r7 during needle missing")
        block = (
            r7d + "\n"
            + '$r8e2=Get-Sha256 "$R8\\EXIT_G1_FLAIL_r8.json"; if ($r8e2 -ne $expR8exit) { Write-Output "R8_EXIT_MUTATED_DURING_PRE $r8e2"; exit 2 }\n'
            + '$r8v2=Get-Sha256 "$R8\\EXIT_G1_FLAIL_r8.validation.json"; if ($r8v2 -ne $expR8val) { Write-Output "R8_VAL_MUTATED_DURING_PRE $r8v2"; exit 2 }\n'
            + '$r8a2=Get-Sha256 "$R8\\ASK_G1_FLAIL_r8.json"; if ($r8a2 -ne $expR8ask) { Write-Output "R8_ASK_MUTATED_DURING_PRE $r8a2"; exit 2 }\n'
            + '$r8b2=Get-Sha256 "$R8\\work\\K2_006A01_greybox_g1_flail.blend"; if ($r8b2 -ne $expR8blend) { Write-Output "R8_BLEND_MUTATED_DURING_PRE $r8b2"; exit 2 }'
        )
        pr = pr.replace(r7d, block, 1)
    pr = pr.replace("r7_src=$src; r7_src_sha=$srcSha; r7_untouched=$true;", "r8_src=$src; r8_src_sha=$srcSha; r8_untouched=$true;")
    pr = pr.replace("MOTHER_OK R7_COPY_OK", "MOTHER_OK R8_COPY_OK")
    if EXP_R8BLEND not in pr or '$src="$R8\\work' not in pr:
        raise SystemExit("pre missing r8 start SHA/path")
    if "$R7=" not in pr or EXP_R7BLEND not in pr:
        raise SystemExit("pre dropped r7 freeze")
    write_bytes(DST / "pre.ps1", pr.encode("utf-8"))

    # --- validate_exit.ps1 UTF-8 BOM ---
    va = simple_r8_to_r9(read_text(SRC / "validate_exit.ps1"))
    va = va.replace(f"$expScript='{OLD_G5}'", f"$expScript='{EXP_G5}'")
    if R8_SESSION not in va:
        if f"'{R7_SESSION}'" not in va:
            raise SystemExit("validate missing r7 session")
        va = va.replace(f"'{R7_SESSION}'", f"'{R8_SESSION}',\n  '{R7_SESSION}'", 1)
    if "$r8root=" not in va:
        if "$r7root=" not in va:
            raise SystemExit("validate missing r7root")
        va = va.replace(
            "$r7root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7'\n",
            "$r8root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r8'\n"
            "$r7root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7'\n",
            1,
        )
    if "$expR8exit=" not in va:
        va = va.replace(
            f"$expR7blend='{EXP_R7BLEND}'\n",
            f"$expR7blend='{EXP_R7BLEND}'\n"
            f"$expR8exit='{EXP_R8EXIT}'\n"
            f"$expR8val='{EXP_R8VAL}'\n"
            f"$expR8ask='{EXP_R8ASK}'\n"
            f"$expR8blend='{EXP_R8BLEND}'\n",
            1,
        )
    if "r8 ASK EXIT" not in va:
        va = va.replace(
            "Check-Frozen (Join-Path $r7root 'work\\K2_006A01_greybox_g1_flail.blend') $expR7blend 'r7 work blend'\n",
            "Check-Frozen (Join-Path $r7root 'work\\K2_006A01_greybox_g1_flail.blend') $expR7blend 'r7 work blend'\n"
            "Check-Frozen (Join-Path $r8root 'EXIT_G1_FLAIL_r8.json') $expR8exit 'r8 ASK EXIT'\n"
            "Check-Frozen (Join-Path $r8root 'EXIT_G1_FLAIL_r8.validation.json') $expR8val 'r8 validation'\n"
            "Check-Frozen (Join-Path $r8root 'ASK_G1_FLAIL_r8.json') $expR8ask 'r8 ASK'\n"
            "Check-Frozen (Join-Path $r8root 'work\\K2_006A01_greybox_g1_flail.blend') $expR8blend 'r8 work blend'\n",
            1,
        )
    if "skeleton06_offset" not in va:
        va = va.replace(
            "  @{check='hero_wall_mesh_overlap'; path='qa\\hero_wall_mesh_overlap.json'},\n",
            "  @{check='hero_wall_mesh_overlap'; path='qa\\hero_wall_mesh_overlap.json'},\n"
            "  @{check='skeleton06_offset'; path='qa\\skeleton06_offset.json'},\n",
            1,
        )
    if "20.393" not in va:
        # after collision hits block, check approved offset
        needle = "    else { [void]$checked.Add('collision revalidation_completed=true') }\n"
        extra = (
            needle
            + "    $offp = Join-Path $Root 'qa\\skeleton06_offset.json'\n"
            + "    if (Test-Path $offp) {\n"
            + "      try {\n"
            + "        $oj = Get-Content $offp -Raw -Encoding UTF8 | ConvertFrom-Json\n"
            + "        $xb = $null; $xa = $null\n"
            + "        if ($null -ne $oj.x_before) { $xb = [double]$oj.x_before } elseif ($null -ne $oj.before_x) { $xb = [double]$oj.before_x }\n"
            + "        if ($null -ne $oj.x_after) { $xa = [double]$oj.x_after } elseif ($null -ne $oj.after_x) { $xa = [double]$oj.after_x }\n"
            + "        if ($null -eq $xb -or $null -eq $xa) { [void]$fails.Add('skeleton06_offset missing x_before/x_after') }\n"
            + "        else {\n"
            + "          if ([math]::Abs($xb - 20.400) -gt 0.0005) { [void]$fails.Add(\"skeleton06 x_before=$xb (expected 20.400)\") }\n"
            + "          if ([math]::Abs($xa - 20.393) -gt 0.0005) { [void]$fails.Add(\"skeleton06 x_after=$xa (must be 20.393; unapproved values forbidden)\") }\n"
            + "          else { [void]$checked.Add('skeleton06 X 20.400->20.393') }\n"
            + "        }\n"
            + "        foreach ($pair in @(@('y_before','y_after'),@('z_before','z_after'))) {\n"
            + "          $pb=$pair[0]; $pa=$pair[1]\n"
            + "          if (($oj.PSObject.Properties.Name -contains $pb) -and ($oj.PSObject.Properties.Name -contains $pa) -and $null -ne $oj.$pb -and $null -ne $oj.$pa) {\n"
            + "            if ([math]::Abs([double]$oj.$pb - [double]$oj.$pa) -gt 1e-6) { [void]$fails.Add(\"skeleton06 $($pb)/$($pa) changed\") }\n"
            + "          }\n"
            + "        }\n"
            + "      } catch { [void]$fails.Add('skeleton06_offset unreadable') }\n"
            + "    }\n"
        )
        if needle not in va:
            raise SystemExit("validate revalidation needle missing")
        va = va.replace(needle, extra, 1)
    if "Never overwrite r7 EXIT_G1_FLAIL_r7.json" in va or "Never overwrite r8" in va:
        va = va.replace(
            "Never overwrite r7 EXIT_G1_FLAIL_r7.json, r6 EXIT_G1_FLAIL_r6.json, r5",
            "Never overwrite r8 EXIT_G1_FLAIL_r8.json / ASK_G1_FLAIL_r8.json, r7 EXIT_G1_FLAIL_r7.json, r6 EXIT_G1_FLAIL_r6.json, r5",
        )
    if EXP_G5 not in va or EXP_R8EXIT not in va or R8_SESSION not in va or EXP_R8ASK not in va:
        raise SystemExit("validate missing new script SHA / r8 freeze / r8 session")
    if "if (-not $Root) { $Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r9' }" not in va:
        raise SystemExit("validate Root not r9")
    if "if (-not $Phase) { $Phase = 'G1_FLAIL_r9' }" not in va:
        raise SystemExit("validate Phase not r9")
    write_bytes(DST / "validate_exit.ps1", b"\xef\xbb\xbf" + va.encode("utf-8"))
    print("PACK_CORE_OK")

if __name__ == "__main__":
    main()
