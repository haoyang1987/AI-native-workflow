#!/usr/bin/env python3
"""P2 r3 DRAFT3: scene-detect, R6 grids, 14304 lineage, boundary checks."""
import os, sys, json, csv, time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_lib import *

CACHE = ROOT / "r3_frames" / "_cache"
CACHE.mkdir(parents=True, exist_ok=True)
R6DIR = ROOT / "r3_frames" / "r6_full"
LINDIR = ROOT / "r3_frames" / "lineage_full"
BNDDIR = ROOT / "r3_frames" / "bnd_full"
for d in (R6DIR, LINDIR, BNDDIR):
    d.mkdir(parents=True, exist_ok=True)

A01_CUTS = [2.000, 4.000, 7.133, 13.000, 16.000, 20.967, 27.000]

R6_PAIRS = [
    # (kind, seed, src_row_idx, a, b, score, detail)
    ("跨编号-全量抽样", "20261111", "353", "KOA_14320B04", "KOA_15230G02", 0.321, "连续3帧相关≥0.6（≥1s顺序匹配）"),
    ("跨编号-全量抽样", "20261111", "606", "KOA_14472S01", "KOA_16205G01", 0.527, "连续4帧相关≥0.6（≥1s顺序匹配）"),
    ("跨编号-全量抽样", "20261111", "907", "KOA_14618G03", "KOA_15093D01", 0.616, "连续8帧相关≥0.6（≥1s顺序匹配）"),
    ("跨编号-全量抽样", "20261111", "1284", "KOA_14620G17", "KOA_15087G03", 0.431, "连续4帧相关≥0.6（≥1s顺序匹配）"),
    ("跨编号-全量抽样", "20261111", "1489", "KOA_14799D09", "KOA_15991U02", 0.300, "连续3帧相关≥0.6（≥1s顺序匹配）"),
    ("跨编号-全量抽样", "20261111", "2196", "KOA_15230G02", "KOA_15583B12", 0.630, "连续5帧相关≥0.6（≥1s顺序匹配）"),
    ("跨编号-全量抽样", "20261111", "2573", "KOA_15313G01", "KOA_16829B01", 0.705, "连续10帧相关≥0.6（≥1s顺序匹配）"),
    ("跨编号-全量抽样", "20261111", "2831", "KOA_15385G04", "KOA_15512G25", 0.272, "连续3帧相关≥0.6（≥1s顺序匹配）"),
    ("跨编号-全量抽样", "20261111", "3642", "KOA_15586G03", "KOA_15967U01", 0.514, "连续3帧相关≥0.6（≥1s顺序匹配）"),
    ("跨编号-全量抽样", "20261111", "3756", "KOA_15758A02", "KOA_16680D07", 0.439, "连续5帧相关≥0.6（≥1s顺序匹配）"),
]
HOOK_PAIRS = [
    ("同编号-全量抽样", "20261111", "80", "KOA_14475B01", "KOA_14475G02", 0.783, "run_s=4.5"),
    ("同编号-全量抽样", "20261111", "276", "KOA_14878A02", "KOA_14878D03", 0.866, "run_s=4.5"),
    ("同编号-全量抽样", "20261111", "355", "KOA_14881D01", "KOA_14881D02", 0.644, "run_s=2.5"),
    ("同编号-全量抽样", "20261111", "457", "KOA_14881D10", "KOA_14881U01", 0.651, "run_s=4.5"),
]

LINEAGE_IDS = [
    "KOA_14304D09","KOA_14304D11","KOA_14304D12","KOA_14304D13","KOA_14304D14","KOA_14304D15",
    "KOA_14304D20","KOA_14304D21","KOA_14304D22","KOA_14304D23","KOA_14304D24","KOA_14304D25",
    "KOA_14304D26","KOA_14304D27","KOA_14304D28","KOA_14304D29","KOA_14304D30","KOA_14304D31",
    "KOA_14304D32","KOA_14304D33","KOA_14304D34","KOA_14304D35","KOA_14304D36","KOA_14304D37",
    "KOA_14304D38","KOA_14304D39","KOA_14304D40","KOA_14304D42",
]

BND = {
    "KOA_14620G03": [0.0, 2.5, 5.0, 7.5, 8.5, 10.0, 12.5, 15.0, 17.5, 20.0, 22.1],
    "KOA_14620G05": [0.0, 0.3, 2.7, 3.4, 5.1, 6.8, 8.5, 10.2, 12.0, 13.5],
    "KOA_16680D01": [0.0, 2.1, 6.5, 9.3, 13.2, 17.5, 23.4, 28.5, 35.1, 41.0],
}

HOOK_TIMES = [round(i * 4.5 / 7, 3) for i in range(8)]  # 0 .. 4.5, 8 frames


def all_mids():
    s = set()
    for row in R6_PAIRS + HOOK_PAIRS:
        s.add(row[3]); s.add(row[4])
    s.update(LINEAGE_IDS)
    s.update(["KOA_14304A01", "KOA_14304D10"])
    s.update(BND.keys())
    return sorted(s)


def cache_path(mid):
    return CACHE / f"{mid}.json"


def _detect_one(mid):
    p = vpath(mid)
    if p is None:
        return mid, None
    t0 = time.time()
    cuts, scores, stats = scene_detect(p)
    # don't store all scores in json (too big); store downsampled + cuts
    ds = [{"t": round(t, 3), "mae": round(m, 3), "ncc": round(nc, 4)}
          for t, m, nc in scores[::2]]
    obj = {
        "mid": mid,
        "stats": stats,
        "cuts": [{"t": round(t, 3), "mae": round(m, 2), "ncc": round(nc, 3)} for t, m, nc in cuts],
        "scores_ds": ds,
        "elapsed": round(time.time() - t0, 2),
    }
    # curve
    make_curve_img(scores, cuts, mid, CACHE / f"{mid}_curve.png")
    cache_path(mid).write_text(json.dumps(obj, ensure_ascii=False))
    return mid, obj


def load_or_detect(mids, workers=6):
    need = []
    out = {}
    for mid in mids:
        cp = cache_path(mid)
        if cp.exists():
            out[mid] = json.loads(cp.read_text())
        else:
            need.append(mid)
    print(f"scene cache hit {len(out)} need {len(need)}", flush=True)
    if not need:
        return out
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(_detect_one, mid): mid for mid in need}
        for i, fut in enumerate(as_completed(futs), 1):
            mid, obj = fut.result()
            out[mid] = obj
            cuts = obj["cuts"] if obj else []
            st = obj["stats"] if obj else {}
            print(f"  [{i}/{len(need)}] {mid} dur={st.get('dur',0):.2f} cuts={len(cuts)} { [c['t'] for c in cuts[:12]] }", flush=True)
    return out


def hook_grid(mid_a, mid_b, out, times=None):
    times = times or HOOK_TIMES
    pa, pb = vpath(mid_a), vpath(mid_b)
    fa, dura = extract_times(pa, times)
    fb, durb = extract_times(pb, times)
    rows = [
        (mid_a, [(f"{mid_a.replace('KOA_','')} {t:.2f}s", im) for t, im in zip(times, fa)]),
        (mid_b, [(f"{mid_b.replace('KOA_','')} {t:.2f}s", im) for t, im in zip(times, fb)]),
    ]
    grid_rows(rows, out, thumb_w=180)
    return dura, durb


def pair_metrics(mid_a, mid_b, cache, window=(0, 4.5)):
    """Offset + hook-window / full overlap metrics."""
    pa, pb = vpath(mid_a), vpath(mid_b)
    # MAE curve offset
    tsa, va, dura = mae_curve(pa, fps_out=5)
    tsb, vb, durb = mae_curve(pb, fps_out=5)
    o_mae, c_mae = best_offset_mae(tsa, va, tsb, vb, max_lag=min(40, max(dura, durb)))
    cuts_a = [(c["t"], c["mae"], c["ncc"]) for c in (cache.get(mid_a) or {}).get("cuts", [])]
    cuts_b = [(c["t"], c["mae"], c["ncc"]) for c in (cache.get(mid_b) or {}).get("cuts", [])]
    o_cut, n_cut, r_cut = match_cut_offset(cuts_a, cuts_b, dura, durb)
    # frame ncc at hook window, same t and at best mae offset
    items_a, _ = sample_preps(pa, fps_out=2, size=96)
    items_b, _ = sample_preps(pb, fps_out=2, size=96)
    o_fr, med_fr, n_fr = best_offset_frames(items_a, items_b, max_lag=min(20, max(dura, durb)))

    def window_scores(o, t0=0.0, t1=4.5):
        sc = []
        cap_a, fps_a, *_ = open_cap(pa)
        cap_b, fps_b, *_ = open_cap(pb)
        t = t0
        while t <= t1 + 1e-9:
            fa = grab(cap_a, t, fps_a)
            fb = grab(cap_b, t + o, fps_b)
            t += 0.5
            if fa is None or fb is None:
                continue
            ga, gb = prep(fa), prep(fb)
            sc.append(dict(t=round(t-0.5, 2), clahe=round(clahe_ncc(ga, gb), 3),
                           sobel=round(sobel_ncc(ga, gb), 3), ncc=round(ncc(ga, gb), 3)))
        cap_a.release(); cap_b.release()
        return sc

    hook0 = window_scores(0.0, 0, 4.5)
    hooko = window_scores(o_mae, 0, 4.5) if abs(o_mae) >= 0.4 else hook0
    def agg(sc):
        if not sc:
            return dict(n=0, clahe_med=None, sobel_med=None, ncc_med=None)
        return dict(n=len(sc),
                    clahe_med=round(float(np.median([x["clahe"] for x in sc])), 3),
                    sobel_med=round(float(np.median([x["sobel"] for x in sc])), 3),
                    ncc_med=round(float(np.median([x["ncc"] for x in sc])), 3))
    return {
        "dur_a": round(dura, 3), "dur_b": round(durb, 3),
        "offset_mae": round(o_mae, 2), "corr_mae": round(c_mae, 3),
        "offset_cuts": o_cut, "cuts_matched": n_cut, "cuts_ratio": round(r_cut, 3),
        "n_cuts_a": len(cuts_a), "n_cuts_b": len(cuts_b),
        "cuts_a": [round(t, 2) for t, _, _ in cuts_a],
        "cuts_b": [round(t, 2) for t, _, _ in cuts_b],
        "offset_frames": round(o_fr, 2), "clahe_med_search": round(med_fr, 3), "n_search": n_fr,
        "hook_same_t": agg(hook0), "hook_aligned": agg(hooko),
    }


def lineage_compare(mid, cache):
    pa, pdx = vpath("KOA_14304A01"), vpath(mid)
    pd10 = vpath("KOA_14304D10")
    tsa, va, dur_a = mae_curve(pa, fps_out=5)
    tsx, vx, dur_x = mae_curve(pdx, fps_out=5)
    o_mae, c_mae = best_offset_mae(tsa, va, tsx, vx, max_lag=40)
    cuts_a = [(c["t"], c["mae"], c["ncc"]) for c in cache["KOA_14304A01"]["cuts"]]
    cuts_x = [(c["t"], c["mae"], c["ncc"]) for c in (cache.get(mid) or {}).get("cuts", [])]
    o_cut, n_cut, r_cut = match_cut_offset(cuts_a, cuts_x, dur_a, dur_x, tol=0.35)
    # Prefer cut-pattern offset if it matches >=5 of 7 A01 cuts, else mae offset
    if n_cut >= 5:
        o = o_cut
        o_src = "cuts"
    elif c_mae >= 0.45:
        o = o_mae
        o_src = "mae"
    else:
        o = o_cut if n_cut >= 3 else o_mae
        o_src = "weak"

    # aligned A01 times vs Dx times: Dx[t] = A01[t - (-o)?]
    # offset o means B[t] aligns with A[t-o] i.e. Dx[t] = A01[t-o] => Dx[a+o] = A01[a]
    a_times = [0.5, 2.0, 4.0, 7.13, 13.0, 16.0, 21.0, 27.0]
    # keep only those that land inside Dx
    pairs = []
    for ta in a_times:
        tb = ta + o
        if -0.05 <= tb <= dur_x + 0.05:
            pairs.append((ta, tb))
    fa, _ = extract_times(pa, [p[0] for p in pairs])
    fx, _ = extract_times(pdx, [p[1] for p in pairs])
    rows = [
        ("A01", [(f"A01 {ta:.2f}s", im) for (ta, _), im in zip(pairs, fa)]),
        (mid, [(f"{mid.replace('KOA_14304','')} {tb:.2f}s", im) for (_, tb), im in zip(pairs, fx)]),
    ]
    sheet = LINDIR / f"sheet_{mid.replace('KOA_','')}_vs_A01.png"
    grid_rows(rows, sheet, thumb_w=170)

    # also vs D10 at same aligned times
    fd, _ = extract_times(pd10, [p[0] for p in pairs])
    rows2 = [
        ("D10", [(f"D10 {ta:.2f}s", im) for (ta, _), im in zip(pairs, fd)]),
        (mid, [(f"{mid.replace('KOA_14304','')} {tb:.2f}s", im) for (_, tb), im in zip(pairs, fx)]),
    ]
    sheet2 = LINDIR / f"sheet_{mid.replace('KOA_','')}_vs_D10.png"
    grid_rows(rows2, sheet2, thumb_w=170)

    # opening if offset > 1.2s (new intro on Dx)
    intro_len = o if o > 1.2 else 0.0
    intro_sheet = ""
    if intro_len > 1.2:
        n = 6
        ts = [round(i * max(intro_len - 0.3, 0.1) / (n - 1), 2) for i in range(n)]
        fi, _ = extract_times(pdx, ts)
        # plus first body frame
        rows_i = [
            ("intro", [(f"{mid.replace('KOA_14304','')} {t:.2f}s", im) for t, im in zip(ts, fi)]),
        ]
        intro_sheet = str(LINDIR / f"intro_{mid.replace('KOA_','')}.png")
        grid_rows(rows_i, intro_sheet, thumb_w=180)

    # tail if Dx longer than A01+o
    tail0 = dur_a + o
    tail_sheet = ""
    extra_after = dur_x - tail0
    if extra_after > 1.5:
        n = 6
        ts = [round(tail0 + i * (dur_x - tail0 - 0.15) / (n - 1), 2) for i in range(n)]
        ts = [t for t in ts if 0 <= t <= dur_x]
        ft, _ = extract_times(pdx, ts)
        tail_sheet = str(LINDIR / f"tail_{mid.replace('KOA_','')}.png")
        grid_rows([("tail", [(f"{mid.replace('KOA_14304','')} {t:.2f}s", im) for t, im in zip(ts, ft)])], tail_sheet, thumb_w=180)

    # overlap structural scores at aligned cut times
    sc = []
    cap_a, fps_a, *_ = open_cap(pa)
    cap_x, fps_x, *_ = open_cap(pdx)
    for ta, tb in pairs:
        ia = grab(cap_a, ta, fps_a)
        ib = grab(cap_x, tb, fps_x)
        if ia is None or ib is None:
            continue
        ga, gb = prep(ia), prep(ib)
        sc.append(dict(ta=ta, tb=round(tb, 2), clahe=round(clahe_ncc(ga, gb), 3),
                       sobel=round(sobel_ncc(ga, gb), 3)))
    cap_a.release(); cap_x.release()
    # also mid-body every 2s over overlap
    ov0 = max(0.0, o if o > 0 else 0.0)
    ov1 = min(dur_x, dur_a + o)
    body = []
    cap_a, fps_a, *_ = open_cap(pa)
    cap_x, fps_x, *_ = open_cap(pdx)
    t = ov0 + 0.5
    while t < ov1 - 0.3:
        ta = t - o
        ia = grab(cap_a, ta, fps_a)
        ib = grab(cap_x, t, fps_x)
        t += 2.0
        if ia is None or ib is None:
            continue
        ga, gb = prep(ia), prep(ib)
        body.append(clahe_ncc(ga, gb))
    cap_a.release(); cap_x.release()

    # expected A01 cuts on Dx timeline
    expected = [round(c + o, 3) for c in A01_CUTS if 0.2 < (c + o) < dur_x - 0.15]
    matched = []
    missed = []
    for e in expected:
        near, dist = cuts_near(cuts_x, e, win=0.5)
        if near is not None and dist <= 0.35:
            matched.append((e, near, round(dist, 3)))
        else:
            missed.append((e, near, None if near is None else round(dist, 3)))

    return {
        "mid": mid,
        "dur": round(dur_x, 3),
        "dur_a01": round(dur_a, 3),
        "offset": round(float(o), 3),
        "offset_src": o_src,
        "offset_mae": round(o_mae, 3),
        "corr_mae": round(c_mae, 3),
        "offset_cuts": o_cut,
        "cuts_matched_n": n_cut,
        "cuts_ratio": round(r_cut, 3),
        "n_cuts": len(cuts_x),
        "cuts": [round(t, 3) for t, _, _ in cuts_x],
        "expected_cuts_on_dx": expected,
        "cuts_hit": matched,
        "cuts_missed": missed,
        "intro_len": round(float(intro_len), 3),
        "extra_after": round(float(extra_after), 3),
        "align_scores": sc,
        "body_clahe_med": None if not body else round(float(np.median(body)), 3),
        "body_clahe_n": len(body),
        "sheet_a01": str(sheet.relative_to(ROOT)),
        "sheet_d10": str(sheet2.relative_to(ROOT)),
        "intro_sheet": intro_sheet,
        "tail_sheet": tail_sheet,
    }


def boundary_one(mid, table_cuts):
    p = vpath(mid)
    cache = json.loads(cache_path(mid).read_text()) if cache_path(mid).exists() else None
    cuts = [(c["t"], c["mae"], c["ncc"]) for c in (cache or {}).get("cuts", [])]
    dur = (cache or {}).get("stats", {}).get("dur")
    if dur is None:
        dur = probe(p)["dur"]
    rows = []
    # around each table cut: t-0.4, t-0.1, t, t+0.1, t+0.4
    for t in table_cuts:
        if t <= 0.05:
            continue
        ts = [round(t + d, 2) for d in (-0.4, -0.15, 0.0, 0.15, 0.4)]
        frs, _ = extract_times(p, ts)
        near, dist = cuts_near(cuts, t, win=2.0)
        cells = [(f"{tt:.2f}s", im) for tt, im in zip(ts, frs)]
        out = BNDDIR / f"{mid.replace('KOA_','')}_at_{t:.1f}.png"
        grid_rows([(f"{mid} @{t}", cells)], out, thumb_w=180)
        # verdict later by human + auto
        auto = "无邻近硬切"
        if near is not None:
            if dist <= 0.25:
                auto = "对"
            elif dist <= 0.6:
                auto = f"基本对(偏{dist:.2f}s,真切{near:.2f})"
            else:
                auto = f"错或非切(最近硬切{near:.2f},距{dist:.2f})"
        rows.append(dict(
            material_id=mid, table_cut=t, nearest_hardcut=near,
            offset_s=None if near is None else round(dist if near >= t else -dist, 3) if False else (None if near is None else round(near - t, 3)),
            auto_verdict=auto, evidence=str(out.relative_to(ROOT)),
            dur=round(dur, 3),
        ))
    # full strip of before/after all cuts in one sheet
    # also a wide strip at 0.5s for overview? skip
    # scene curve already in cache
    return rows, cuts, dur


def main():
    mids = all_mids()
    missing = [m for m in mids if vpath(m) is None]
    if missing:
        print("MISSING 540p", missing)
        return
    print("all mids", len(mids), flush=True)
    cache = load_or_detect(mids, workers=6)

    # ---- R6 ----
    print("\n==== R6 pairs ====", flush=True)
    r6_rows = []
    for i, (kind, seed, idx, a, b, score, detail) in enumerate(R6_PAIRS, 1):
        out = R6DIR / f"L{i}_{a.replace('KOA_','')}_{b.replace('KOA_','')}.png"
        hook_grid(a, b, out)
        # also if mae offset large, make aligned hook grid
        met = pair_metrics(a, b, cache)
        if abs(met["offset_mae"]) >= 0.4:
            times = HOOK_TIMES
            pa, pb = vpath(a), vpath(b)
            fa, _ = extract_times(pa, times)
            fb, _ = extract_times(pb, [t + met["offset_mae"] for t in times])
            grid_rows([
                (a, [(f"{a.replace('KOA_','')} {t:.2f}", im) for t, im in zip(times, fa)]),
                (b, [(f"{b.replace('KOA_','')} {t+met['offset_mae']:.2f}", im) for t, im in zip(times, fb)]),
            ], R6DIR / f"L{i}_aligned.png", thumb_w=180)
        # copy curves
        met["pair_id"] = f"L{i}"
        met["kind"] = kind
        met["seed"] = seed
        met["src_row_idx"] = idx
        met["material_a"] = a
        met["material_b"] = b
        met["score"] = score
        met["detail"] = detail
        met["evidence"] = str(out.relative_to(ROOT))
        r6_rows.append(met)
        print(f"L{i} {a} vs {b} dur={met['dur_a']:.1f}/{met['dur_b']:.1f} "
              f"o_mae={met['offset_mae']} c={met['corr_mae']} "
              f"cuts {met['n_cuts_a']}/{met['n_cuts_b']} match={met['cuts_matched']}@{met['offset_cuts']} "
              f"hook_clahe={met['hook_same_t']}", flush=True)

    print("\n==== hook same-number ====", flush=True)
    hook_rows = []
    for i, (kind, seed, idx, a, b, score, detail) in enumerate(HOOK_PAIRS, 1):
        same_file = False
        # sha note handled later
        out = R6DIR / f"H{i}_{a.replace('KOA_','')}_{b.replace('KOA_','')}.png"
        hook_grid(a, b, out)
        met = pair_metrics(a, b, cache)
        if abs(met["offset_mae"]) >= 0.4:
            times = HOOK_TIMES
            pa, pb = vpath(a), vpath(b)
            fa, _ = extract_times(pa, times)
            fb, _ = extract_times(pb, [t + met["offset_mae"] for t in times])
            grid_rows([
                (a, [(f"{a.replace('KOA_','')} {t:.2f}", im) for t, im in zip(times, fa)]),
                (b, [(f"{b.replace('KOA_','')} {t+met['offset_mae']:.2f}", im) for t, im in zip(times, fb)]),
            ], R6DIR / f"H{i}_aligned.png", thumb_w=180)
        met["pair_id"] = f"H{i}"
        met["kind"] = kind
        met["seed"] = seed
        met["src_row_idx"] = idx
        met["material_a"] = a
        met["material_b"] = b
        met["score"] = score
        met["detail"] = detail
        met["evidence"] = str(out.relative_to(ROOT))
        hook_rows.append(met)
        print(f"H{i} {a} vs {b} o_mae={met['offset_mae']} c={met['corr_mae']} "
              f"cuts match={met['cuts_matched']}@{met['offset_cuts']} hook={met['hook_same_t']}", flush=True)

    save_json(CACHE / "r6_metrics.json", {"r6": r6_rows, "hook": hook_rows})

    # ---- lineage ----
    print("\n==== 14304 lineage ====", flush=True)
    lin = []
    for mid in LINEAGE_IDS:
        rec = lineage_compare(mid, cache)
        lin.append(rec)
        print(f"{mid} dur={rec['dur']} o={rec['offset']}({rec['offset_src']}) "
              f"mae_c={rec['corr_mae']} cuts={rec['n_cuts']} hit={len(rec['cuts_hit'])}/{len(rec['expected_cuts_on_dx'])} "
              f"intro={rec['intro_len']} tail={rec['extra_after']} body_clahe={rec['body_clahe_med']}", flush=True)
    # also D39 vs D40 / D42 sheets already via A01; add D39-base sheets
    for mid in ["KOA_14304D40", "KOA_14304D42"]:
        pa, pb = vpath("KOA_14304D39"), vpath(mid)
        # use D39 duration
        d39 = cache["KOA_14304D39"]["stats"]["dur"]
        dx = cache[mid]["stats"]["dur"]
        # assume same or -2s
        times = [0.5, 4, 8, 12, 16, 20, 24, 28]
        times = [t for t in times if t < min(d39, dx) - 0.2]
        fa, _ = extract_times(pa, times)
        fb, _ = extract_times(pb, times)
        grid_rows([
            ("D39", [(f"D39 {t:.1f}s", im) for t, im in zip(times, fa)]),
            (mid, [(f"{mid.replace('KOA_14304','')} {t:.1f}s", im) for t, im in zip(times, fb)]),
        ], LINDIR / f"sheet_{mid.replace('KOA_','')}_vs_D39.png", thumb_w=170)
    save_json(CACHE / "lineage_metrics.json", lin)

    # ---- boundary ----
    print("\n==== boundary ====", flush=True)
    bnd = {}
    for mid, cuts_t in BND.items():
        rows, cuts, dur = boundary_one(mid, cuts_t)
        bnd[mid] = {
            "dur": dur,
            "hardcuts": [round(t, 3) for t, _, _ in cuts],
            "rows": rows,
        }
        print(f"{mid} dur={dur:.2f} hardcuts={[round(t,2) for t,_,_ in cuts]}", flush=True)
        for r in rows:
            print(f"  table {r['table_cut']} -> {r['auto_verdict']}", flush=True)
    # special: 16680D01 #4 9.3-13.2 every 0.5s
    times = [round(9.3 + i * 0.5, 2) for i in range(9)]  # 9.3 .. 13.3
    frs, _ = extract_times(vpath("KOA_16680D01"), times)
    grid_rows([("D01#4", [(f"D01 {t:.2f}s", im) for t, im in zip(times, frs)])],
              BNDDIR / "16680D01_seg4_9.3_13.2.png", thumb_w=170)
    # also a bit earlier (6.5-9.3) and later
    times2 = [round(6.5 + i * 0.5, 2) for i in range(14)]  # 6.5-13.0
    frs2, _ = extract_times(vpath("KOA_16680D01"), times2)
    grid_rows([("D01 6.5-13", [(f"{t:.1f}", im) for t, im in zip(times2, frs2)])],
              BNDDIR / "16680D01_6.5_13.png", thumb_w=150)
    save_json(CACHE / "boundary_metrics.json", bnd)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
