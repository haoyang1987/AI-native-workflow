# RG6 adapter for the existing RG2 validator interface. Capture mode only
# measures inputs. Normal mode verifies the delivery and emits a gate report.
[CmdletBinding()]
param(
    [string]$Root,
    [string]$Phase = 'RG6',
    [string]$SessionStart,
    [switch]$HasAsk,
    [ValidateSet('before','after')][string]$CaptureInputs
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version 3
if (!$Root) { $Root = Split-Path -Parent $PSScriptRoot }
$Root = (Get-Item -LiteralPath $Root).FullName
$utf8 = New-Object Text.UTF8Encoding($false, $true)
$fails = New-Object 'System.Collections.Generic.List[string]'
$evidence = @{}
$work = 'work\K2_007A01_rerender_rg6.blend'
$movie = 'out\K2_007A01_v0_rg6_S07-S10.mp4'

function Path-InRoot([string]$name) {
    $path = [IO.Path]::GetFullPath([IO.Path]::Combine($Root, $name))
    if (!$path.StartsWith($Root + '\', [StringComparison]::OrdinalIgnoreCase)) {
        throw "Evidence outside RG6 worktree: $name"
    }
    $path
}
function Read-Json([string]$name) {
    [IO.File]::ReadAllText((Path-InRoot $name), $utf8) | ConvertFrom-Json
}
function Write-Json([string]$name, $value) {
    [IO.File]::WriteAllText((Path-InRoot $name), ($value | ConvertTo-Json -Depth 12), $utf8)
}
function Digest([string]$path) {
    (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Check([bool]$ok, [string]$message) {
    if (!$ok) { $fails.Add($message) }
}
function Need-Evidence([string]$name) {
    $p = Path-InRoot $name
    if (!$evidence.ContainsKey($p)) { throw "Missing EXIT evidence: $name" }
}
function Is-True($value) { ($value -is [bool]) -and $value }
function Check-Number($value, [double]$expected, [string]$field) {
    if ($null -eq $value -or $value -is [bool] -or $value -is [string] -or [double]$value -ne $expected) {
        $fails.Add("Unexpected numeric value: $field")
    }
}
function Run-Check([string]$name, [scriptblock]$block) {
    try { & $block } catch { $fails.Add(('{0}: {1}' -f $name, $_.Exception.Message)) }
}

$locks = Read-Json 'INPUT_LOCKS_RG6.json'
$referenceRoot = [IO.Path]::GetFullPath((Join-Path $Root '..\K2_007A01_layout_l4_r3'))
$rg5Root = Split-Path (Split-Path $locks.work_rg5.path -Parent) -Parent
$reviewInstruction = 'GEMINI_REVIEW_RG5.md'
$inputPaths = @{
    gemini_review_rg5_full_reply = (Path-InRoot 'raw\gemini_review_rg5_20261127\FULL_REPLY.md')
    gemini_review_rg5_meta = (Path-InRoot 'raw\gemini_review_rg5_20261127\META.md')
    gemini_review_rg5_instruction = @(
        (Path-InRoot "raw\$reviewInstruction"), (Path-InRoot "raw\gemini_review_rg5_20261127\$reviewInstruction"),
        (Path-InRoot $reviewInstruction), "C:\workspace\tasks\K2_007A01\$reviewInstruction",
        "\\wsl.localhost\Ubuntu\workspace\tasks\K2_007A01\$reviewInstruction"
    )
    reference = (Join-Path $referenceRoot 'ref\1614_20260917-150825.mp4')
    camera_plan = (Join-Path $referenceRoot 'qa\camera_plan.json')
    'squad_timeline_26-end' = (Join-Path $referenceRoot 'qa\squad_timeline_26-end.json')
    boss_cta_plan = (Join-Path $referenceRoot 'qa\boss_cta_plan.json')
    film_0_26 = [IO.Path]::GetFullPath((Join-Path $Root '..\K2_007A01_stitch\out\K2_007A01_full_0-26.mp4'))
    rule_agents = (Path-InRoot '_rules\AGENTS.md')
    rule_k2 = (Path-InRoot '_rules\K2.md')
}
function Measure-Inputs {
    foreach ($entry in $locks.PSObject.Properties) {
        $item = $entry.Value
        if (!$item.PSObject.Properties['sha256']) { continue }
        $paths = if ($inputPaths.ContainsKey($entry.Name)) { $inputPaths[$entry.Name] }
            elseif ($item.PSObject.Properties['pc_path']) { $item.pc_path }
            elseif ($item.path -like 'C:\*') { $item.path }
            elseif ($item.path -match '/greybox_rg5/(.+)$') { Join-Path $rg5Root ($Matches[1] -replace '/', '\') }
            else { throw "Unmapped input: $($entry.Name)" }
        $path = @($paths | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } | Select-Object -First 1)
        $found = $path.Count -eq 1
        $actual = if ($found) { Digest $path[0] } else { $null }
        [pscustomobject]@{
            key=$entry.Name
            path=$(if ($found) { $path[0] } else { $null })
            expected=$item.sha256
            actual=$actual
            result=$(if (!$found) { 'MISSING' } elseif ($actual -ceq $item.sha256) { 'MATCH' } else { 'MISMATCH' })
            searched=@($paths)
        }
    }
}
if ($Phase -cne 'RG6') { throw 'RG6 only' }
if ($CaptureInputs) {
    $rows = @(Measure-Inputs)
    $session = $env:CODEX_THREAD_ID
    if (!$session) { throw 'Session identity missing' }
    $lines = [IO.File]::ReadAllLines($inputPaths.gemini_review_rg5_full_reply, $utf8).Length
    $mothers = @{}
    foreach ($row in $rows) {
        if ($row.key -in @('assembled','modules','reference')) { $mothers[$row.key] = $row.actual }
    }
    if ($CaptureInputs -eq 'before') {
        $copy = [ordered]@{path=(Path-InRoot $work); sha256=(Digest (Path-InRoot $work)); expected=$locks.work_rg5.sha256; session=$session}
        if ((Test-Path -LiteralPath (Path-InRoot 'qa\src_copy_sha_before.json')) -and $copy.sha256 -cne $copy.expected) {
            throw 'Cannot recapture a modified starting copy'
        }
        Write-Json 'qa\src_copy_sha_before.json' $copy
        Check ($copy.sha256 -ceq $copy.expected) 'Source copy mismatch'
    }
    Check ($lines -eq 186) 'Review line count differs'
    foreach ($r in $rows) { Check ($r.result -eq 'MATCH') ("{0}: {1}" -f $r.key,$r.result) }
    $receipt = [ordered]@{session=$session; measured_at=(Get-Date -Format o); lock_sha256=(Digest (Path-InRoot 'INPUT_LOCKS_RG6.json')); review_lines=$lines; inputs=$rows; failures=$fails.ToArray()}
    Write-Json "qa\base_sha_$CaptureInputs.json" $mothers
    Write-Json "qa\input_locks_$CaptureInputs.json" $receipt
    Write-Output ("Measured {0} locked inputs; {1} failures" -f $rows.Count,$fails.Count)
    if ($fails.Count) { $fails.ToArray(); exit 1 }
    exit 0
}

Run-Check 'session and evidence' {
    $start = [DateTimeOffset]::Parse($SessionStart)
    $j = Read-Json 'EXIT_RG6.json'
    $identity = Read-Json 'RUNNING.lock'
    Check (!$HasAsk -and !(Test-Path -LiteralPath (Path-InRoot 'ASK_RG6.json'))) 'Unresolved ASK'
    Check ($j.stage -ceq 'RG6' -and $j.result -ceq 'PASS') 'EXIT is not RG6 PASS'
    Check ($j.session -match '^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$' -and $j.session -eq $identity.session) 'Wrong session'
    $status = [IO.File]::ReadAllText((Path-InRoot 'STATUS.md'), $utf8)
    Check ($status -match '[\u4e00-\u9fff]') 'STATUS is missing Chinese'
    foreach ($e in $j.evidence) {
        $p = Path-InRoot $e.path
        if ($evidence.ContainsKey($p)) { throw "Duplicate evidence: $p" }
        $evidence[$p] = $e
        Check (![string]::IsNullOrWhiteSpace($e.check)) "Missing check name: $p"
        Check ((Get-Item -LiteralPath $p).LastWriteTimeUtc -gt $start.UtcDateTime) "Stale: $p"
        Check ($e.sha256 -match '^[a-fA-F0-9]{64}$' -and (Digest $p) -eq $e.sha256) "SHA mismatch: $p"
        if ($p -ine (Path-InRoot 'STATUS.md')) {
            $relative = $p.Substring($Root.Length + 1)
            $matched = @($status -split '\r?\n' | Where-Object {
                $_.Replace('/','\').IndexOf($relative,[StringComparison]::OrdinalIgnoreCase) -ge 0 -and
                $_.IndexOf($e.sha256,[StringComparison]::OrdinalIgnoreCase) -ge 0
            })
            Check ($matched.Count -gt 0) "STATUS path/hash pair missing: $relative"
        }
    }
}
$required = @($movie,$work,'STATUS.md',
    'qa\ffprobe.json','qa\src_copy_sha_before.json','qa\input_locks_before.json','qa\input_locks_after.json',
    'qa\base_sha_before.json','qa\base_sha_after.json','qa\camera_vs_l4.json','qa\squad_vs_l4.json','qa\boss_cta_vs_l4.json',
    'qa\K2_007A01_rg6_collision_summary.json','qa\horde_no_overtake_stats.json','qa\horde_encircle_review.json',
    'qa\horde_front_elim_events.json','qa\horde_rear_advance_stats.json','qa\horde_charge_toward_heroes_stats.json',
    'qa\greybox_review.json','qa\g5_playback.json','out\K2_007A01_rg6_top_overview.png')
foreach ($shot in @('S07','S08','S09','S10')) {
    $required += ('out\K2_007A01_rg6_top_{0}.png' -f $shot)
    $required += ('out\compare\K2_007A01_rg6_{0}_sidebyside.png' -f $shot)
}
foreach ($name in $required) { Run-Check $name { Need-Evidence $name } }

Run-Check 'frozen inputs' {
    $current = @(Measure-Inputs)
    $lockHash = Digest (Path-InRoot 'INPUT_LOCKS_RG6.json')
    $j = Read-Json 'EXIT_RG6.json'
    foreach ($period in @('before','after')) {
        $snapshot = Read-Json "qa\input_locks_$period.json"
        Check ($snapshot.session -eq $j.session -and $snapshot.lock_sha256 -eq $lockHash -and $snapshot.review_lines -eq 186) "Invalid lock receipt: $period"
        Check (@($snapshot.inputs).Count -eq $current.Count) "Incomplete input receipt: $period"
        foreach ($r in $current) {
            $match = @($snapshot.inputs | Where-Object {$_.key -eq $r.key -and $_.result -eq 'MATCH' -and $_.actual -ceq $r.expected -and $_.path -ieq $r.path})
            Check ($r.result -ceq 'MATCH' -and $match.Count -eq 1) "Locked input $period/$($r.key)"
        }
        $base = Read-Json "qa\base_sha_$period.json"
        foreach ($key in @('assembled','modules','reference')) { Check ($base.$key -ceq $locks.$key.sha256) "Base $period/$key" }
        foreach ($key in @('assembled','modules')) { Check ($j.base_sha.$period.$key -ceq $locks.$key.sha256) "EXIT base $period/$key" }
    }
    Check ((Read-Json 'qa\src_copy_sha_before.json').sha256 -ceq $locks.work_rg5.sha256) 'RG5 working copy'
}
function Check-Stream($s) {
    Check ($s.codec_type -ceq 'video' -and $s.codec_name -ceq 'h264' -and $s.pix_fmt -ceq 'yuv420p') 'Codec/pixel format'
    Check ($s.width -eq 720 -and $s.height -eq 900 -and [int]$s.nb_frames -eq 745) 'Frame count or dimensions'
    Check ($s.avg_frame_rate -eq '30/1' -and $s.r_frame_rate -eq '30/1') 'Frame rate'
    $tb = $s.time_base.Split('/')
    Check ([int64]$s.start_pts -eq 0 -and [int64]$s.duration_ts * [int64]$tb[0] * 30 -eq 745 * [int64]$tb[1]) 'PTS start/end'
}
Run-Check 'H.264' {
    $p = Path-InRoot $movie
    $record = Read-Json 'qa\ffprobe.json'
    $raw = & ffprobe -v error -count_frames -show_streams -show_frames -show_entries 'stream=codec_type,codec_name,pix_fmt,width,height,nb_frames,nb_read_frames,avg_frame_rate,r_frame_rate,start_pts,time_base,duration_ts:frame=pts' -of json $p
    if ($LASTEXITCODE -ne 0) { throw 'ffprobe could not decode video' }
    $probe = ($raw -join [Environment]::NewLine) | ConvertFrom-Json
    foreach ($info in @($probe,$record)) { Check (@($info.streams).Count -eq 1) 'Unexpected stream count'; Check-Stream $info.streams[0] }
    $s = $probe.streams[0]
    Check ([int]$s.nb_read_frames -eq 745 -and @($probe.frames).Count -eq 745) 'Decoded frame count'
    $t = $s.time_base.Split('/')
    for ($i = 0; $i -lt $probe.frames.Count; $i++) {
        if ([int64]$probe.frames[$i].pts * [int64]$t[0] * 30 -ne $i * [int64]$t[1]) { throw "Frame PTS differs at $i" }
    }
}
function Frame-Table([string]$name) {
    Need-Evidence $name
    $rows = @(Import-Csv -LiteralPath (Path-InRoot $name) -Encoding UTF8)
    if ($rows.Count -ne 745) { throw "Incomplete frame table: $name" }
    for ($i=0; $i -lt 745; $i++) {
        if ([int]$rows[$i].frame -ne 781+$i) { throw "Frame sequence broken in $name" }
    }
    $rows
}
Run-Check 'collision and overtake' {
    $col = Read-Json 'qa\K2_007A01_rg6_collision_summary.json'
    Check-Number $col.hits 0 'collision hits'
    Check-Number $col.horde_wall_hits 0 'horde wall hits'
    foreach ($r in (Frame-Table $col.per_frame_csv)) {
        Check ($r.hits -eq '0' -and $r.horde_wall_hits -eq '0') "Collision at $($r.frame)"
    }
    $no = Read-Json 'qa\horde_no_overtake_stats.json'
    Check-Number $no.violations 0 'overtakes'
    foreach ($r in (Frame-Table $no.per_frame_csv)) { Check ($r.violations -eq '0') "Overtake at $($r.frame)" }
    Need-Evidence $no.per_object_csv
    Need-Evidence $no.visual
    $objects = @(Import-Csv -LiteralPath (Path-InRoot $no.per_object_csv) -Encoding UTF8)
    Check ($objects.Count -gt 0) 'Missing per-actor overtake statistics'
    foreach ($o in $objects) {
        Check (!!$o.actor -and [int]$o.visible_frames -gt 0 -and $o.violations -eq '0') 'Invalid per-actor overtake statistics'
    }
}
Run-Check 'frozen content' {
    $cam = Read-Json 'qa\camera_vs_l4.json'
    Check ($cam.projection -ceq 'PERSP' -and @($cam.cut_frames).Count -eq 1 -and $cam.cut_frames[0] -eq 1455) 'Camera cuts/projection'
    foreach ($key in @('location_delta_m','rotation_delta_deg','lens_delta_mm')) { Check-Number $cam.f781.$key 0 "F781 camera $key" }
    $squad = Read-Json 'qa\squad_vs_l4.json'
    Check ((@($squad.count_sequence) -join ',') -ceq '7,5,2,0') 'Squad sequence'
    foreach ($r in @($cam,$squad,(Read-Json 'qa\boss_cta_vs_l4.json'))) {
        Check ($r.rg5_signature -match '^[a-f0-9]{64}$' -and $r.rg5_signature -ceq $r.rg6_signature) 'Frozen scene signature'
    }
    Check ($squad.f781_horde_signature -match '^[a-f0-9]{64}$' -and $squad.f781_horde_signature -ceq $squad.rg5_f781_horde_signature) 'F781 horde handoff'
    foreach ($interval in @('frames_1_780','frames_1455_1525')) {
        $pair = (Read-Json 'qa\boss_cta_vs_l4.json').$interval
        Check ($pair.rg5 -match '^[a-f0-9]{64}$' -and $pair.rg5 -ceq $pair.rg6) "Frozen interval: $interval"
    }
}
Run-Check 'attack motion and appearance' {
    $charge = Read-Json 'qa\horde_charge_toward_heroes_stats.json'
    Need-Evidence $charge.per_object_frame_csv
    $measurements = @{}
    foreach ($sector in @('front','left','right')) {
        $measurements[$sector] = @{ frames=0; projection=0.0; stopped=0; away=0; transverse=0 }
    }
    Import-Csv -LiteralPath (Path-InRoot $charge.per_object_frame_csv) -Encoding UTF8 | ForEach-Object {
        $m = $measurements[$_.sector]
        if (!$m -or [int]$_.frame -le 781 -or [int]$_.frame -gt 1454 -or !($_.actor)) { throw 'Invalid sector motion sample' }
        $m.frames++
        $projection = [double]::Parse($_.projected_displacement_m,[Globalization.CultureInfo]::InvariantCulture)
        if ([double]::IsNaN($projection) -or [double]::IsInfinity($projection)) { throw 'Invalid motion projection' }
        $m.projection += $projection
        foreach ($bin in @('stopped','away','transverse')) {
            if ($_.$bin -eq '1') { $m[$bin]++ } elseif ($_.$bin -ne '0') { throw "Missing motion classification: $bin" }
        }
    }
    foreach ($sector in @('front','left','right')) {
        $part = $charge.sectors.$sector
        $m = $measurements[$sector]
        Check ($m.frames -eq $part.object_frames) "Sector sample count: $sector"
        # Tolerance only concerns floating-point summation, never a motion pass threshold.
        Check ([math]::Abs($m.projection - [double]$part.projected_displacement_m) -le 1e-8 * [math]::Max(1,[math]::Abs($m.projection))) "Sector projection sum: $sector"
        Check ($part.object_frames -gt 0 -and $part.projected_displacement_m -gt 0) "No measured inward advance: $sector"
        foreach ($bin in @('stopped','away','transverse')) {
            $field = $bin + '_object_frames'
            Check-Number $part.$field $m[$bin] "$sector/$field"
        }
    }
    $elim = Read-Json 'qa\horde_front_elim_events.json'
    Check (@($elim.events).Count -gt 0) 'Missing front removal events'
    foreach ($event in $elim.events) { Check ($event.frame -ge 781 -and $event.frame -le 1454 -and !!$event.actor) 'Invalid removal event' }
    Need-Evidence $elim.visual
    $rear = Read-Json 'qa\horde_rear_advance_stats.json'
    Check (Is-True $rear.continuous_advance) 'Rear-rank advance'
    Need-Evidence $rear.per_frame_csv
    Need-Evidence $rear.visual
    $vis = Read-Json 'qa\horde_encircle_review.json'
    foreach ($key in @('s07_convergence','s08_wings_and_right_gap','s09_left_gap','s09_s10_crosswalk_and_arc','s09_landing','s10_exposed_wings','front_hits_and_rear_advance','heading_follows_motion','center_pressure')) {
        $item = $vis.$key
        Check ((Is-True $item.pass) -and ![string]::IsNullOrWhiteSpace($item.observation)) "Visual check: $key"
        Need-Evidence $item.comparison
    }
}
Run-Check 'G5' {
    $r = Read-Json 'qa\greybox_review.json'
    foreach ($key in @('silent','small_screen','contact_sheet','untextured_grey')) { Check (Is-True $r.$key.pass) "G5 $key" }
    Need-Evidence $r.contact_sheet.path
    $p = (Read-Json 'qa\g5_playback.json').silent_playback
    Check ($p.player -match '^(ffplay)(\.exe)?$' -and (Is-True $p.performed) -and (Is-True $p.visible) -and (Is-True $p.muted)) 'Visible silent ffplay'
    Check-Number $p.speed 1 'playback speed'
    Check ((Is-True $p.no_skip) -and $p.wall_clock_sec -ge (745/30) -and $p.exit_code -eq 0) 'Incomplete continuous playback'
    Check ($p.start_screenshot -ine $p.end_screenshot) 'Identical screenshot paths'
    Need-Evidence $p.start_screenshot
    Need-Evidence $p.end_screenshot
}
$verdict = if ($fails.Count) { 'FAIL' } else { 'PASS' }
Write-Json 'EXIT_RG6.validation.json' ([ordered]@{stage='RG6';verdict=$verdict;at=(Get-Date -Format o);session_start=$SessionStart;fails=$fails.ToArray()})
Write-Output "VALIDATION $verdict"
if ($fails.Count) { $fails.ToArray(); exit 1 }
exit 0
