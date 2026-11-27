#!/usr/bin/env python3
"""Shared frame/scene tools for K1 P2 r3 DRAFT3 checks."""
import os, json, csv, math
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/tasks/K1_CLIP_WINRATE/p2_r3/creative_review")
V540 = ROOT / "vids_540"
FONT = FONTB = None
try:
    FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    FONTB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
except Exception:
    FONT = FONTB = ImageFont.load_default()

def vpath(mid):
    p = V540 / f"{mid}_540.mp4"
    return p if p.exists() else None

def open_cap(path):
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    dur = (n / fps) if fps else 0.0
    return cap, fps, n, w, h, dur

def probe(path):
    cap, fps, n, w, h, dur = open_cap(path)
    cap.release()
    return dict(fps=fps, n=n, w=w, h=h, dur=dur)

def grab(cap, t, fps):
    cap.set(cv2.CAP_PROP_POS_MSEC, max(0, t) * 1000.0)
    ok, frame = cap.read()
    if not ok:
        cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, int(round(t * fps))))
        ok, frame = cap.read()
    return frame if ok else None

def to_gray(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def crop_center(img, frac=0.72, bottom_cut=0.12):
    """Drop borders + lower caption band."""
    h, w = img.shape[:2]
    y0 = int(h * (1 - frac) / 2)
    y1 = int(h * (1 - bottom_cut))
    x0 = int(w * (1 - frac) / 2)
    x1 = w - x0
    if y1 <= y0 + 8:
        y1 = h - y0
    return img[y0:y1, x0:x1]

def mae(a, b):
    return float(np.mean(np.abs(a.astype(np.float32) - b.astype(np.float32))))

def ncc(a, b):
    a = a.astype(np.float32).ravel()
    b = b.astype(np.float32).ravel()
    a = a - a.mean()
    b = b - b.mean()
    denom = (np.linalg.norm(a) * np.linalg.norm(b))
    if denom < 1e-6:
        return 0.0
    return float(np.dot(a, b) / denom)

def sobel_ncc(a, b):
    sa = cv2.Sobel(a, cv2.CV_32F, 1, 1, ksize=3)
    sb = cv2.Sobel(b, cv2.CV_32F, 1, 1, ksize=3)
    return ncc(sa, sb)

def clahe_ncc(a, b):
    c = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return ncc(c.apply(a), c.apply(b))

def prep(img, size=96):
    g = crop_center(to_gray(img))
    g = cv2.resize(g, (size, size), interpolation=cv2.INTER_AREA)
    return g

def scene_detect(path, thresh_ratio=4.0, min_mae=18.0, cluster=0.25):
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    prev = None
    scores = []
    idx = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        g = crop_center(to_gray(fr))
        t = idx / fps
        if prev is not None:
            scores.append((round(t, 4), mae(g, prev), ncc(g, prev)))
        prev = g
        idx += 1
    cap.release()
    if not scores:
        return [], scores, {}
    maes = np.array([s[1] for s in scores])
    med = float(np.median(maes))
    p95 = float(np.percentile(maes, 95))
    p99 = float(np.percentile(maes, 99))
    mean = float(maes.mean())
    thr = max(min_mae, med * thresh_ratio, p95 * 1.2)
    raw = [(t, m, nc) for t, m, nc in scores if m >= thr and nc < 0.85]
    clustered = []
    for t, m, nc in raw:
        if clustered and t - clustered[-1][0] < cluster:
            if m > clustered[-1][1]:
                clustered[-1] = (t, m, nc)
        else:
            clustered.append((t, m, nc))
    stats = dict(frames=idx, fps=fps, mean=mean, med=med, p95=p95, p99=p99, thr=thr,
                 n_raw=len(raw), n_cuts=len(clustered), dur=idx/fps if fps else 0)
    return clustered, scores, stats

def mae_curve(path, fps_out=5, size=64):
    """Downsampled adjacent-MAE curve for offset matching."""
    cap, fps, n, w, h, dur = open_cap(path)
    # sequential read, sample every k frames
    step = max(1, int(round(fps / fps_out)))
    prev = None
    ts, vals = [], []
    idx = 0
    kept = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if idx % step == 0:
            g = cv2.resize(crop_center(to_gray(fr)), (size, size), interpolation=cv2.INTER_AREA)
            t = idx / fps
            if prev is not None:
                ts.append(t)
                vals.append(mae(g, prev))
            prev = g
            kept += 1
        idx += 1
    cap.release()
    return np.array(ts), np.array(vals), dur

def best_offset_mae(ts_a, va, ts_b, vb, max_lag=40.0):
    """Cross-correlate MAE curves. offset = t_b - t_a, i.e. B[t] aligns with A[t-offset].
    If B has a 10s intro then body=A, offset=+10 (B[t+10] == A[t]).
    """
    if len(va) < 8 or len(vb) < 8:
        return 0.0, 0.0
    # interpolate to 5 Hz common grid
    fa = 5.0
    ta = np.arange(ts_a[0], ts_a[-1] + 1e-9, 1.0 / fa)
    tb = np.arange(ts_b[0], ts_b[-1] + 1e-9, 1.0 / fa)
    ya = np.interp(ta, ts_a, va)
    yb = np.interp(tb, ts_b, vb)
    ya = (ya - ya.mean()) / (ya.std() + 1e-6)
    yb = (yb - yb.mean()) / (yb.std() + 1e-6)
    # lags in samples: B shifted left by k means B starts later in A's timeline? 
    # corr[k] with np.correlate(ya, yb, 'full'): k=0 is yb aligned to end...
    # Use explicit lag search
    max_k = int(max_lag * fa)
    best = (0.0, -1.0)
    # offset o means B[t] <-> A[t-o]; if o>0, B is delayed (has intro)
    for k in range(-max_k, max_k + 1):
        o = k / fa
        # overlap in A time: [max(ta0, tb0-o), min(ta1, tb1-o)]
        a0 = max(ta[0], tb[0] - o)
        a1 = min(ta[-1], tb[-1] - o)
        if a1 - a0 < 4.0:
            continue
        t = np.arange(a0, a1, 1.0 / fa)
        aa = np.interp(t, ta, ya)
        bb = np.interp(t + o, tb, yb)
        aa = (aa - aa.mean()) / (aa.std() + 1e-6)
        bb = (bb - bb.mean()) / (bb.std() + 1e-6)
        c = float(np.dot(aa, bb) / len(aa))
        if c > best[1]:
            best = (o, c)
    return best  # (offset, corr)

def sample_preps(path, fps_out=2, size=96):
    cap, fps, n, w, h, dur = open_cap(path)
    step = max(1, int(round(fps / fps_out)))
    items = []  # (t, prep)
    idx = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if idx % step == 0:
            items.append((idx / fps, prep(fr, size)))
        idx += 1
    cap.release()
    return items, dur

def best_offset_frames(items_a, items_b, max_lag=40.0, metric="clahe"):
    """Search offset so B[t] ~ A[t-offset]. Use median metric on overlap."""
    if not items_a or not items_b:
        return 0.0, 0.0, 0
    ta = np.array([t for t, _ in items_a])
    tb = np.array([t for t, _ in items_b])
    fa = {round(t, 3): im for t, im in items_a}
    # 0.5s grid search
    best = (0.0, -1.0, 0)
    for o in np.arange(-max_lag, max_lag + 0.01, 0.5):
        scores = []
        for t, imb in items_b:
            ta_ = t - o
            if ta_ < ta[0] - 0.01 or ta_ > ta[-1] + 0.01:
                continue
            # nearest A
            j = int(np.argmin(np.abs(ta - ta_)))
            if abs(ta[j] - ta_) > 0.35:
                continue
            ima = items_a[j][1]
            if imb.shape != ima.shape:
                imb2 = cv2.resize(imb, (ima.shape[1], ima.shape[0]))
            else:
                imb2 = imb
            if metric == "clahe":
                scores.append(clahe_ncc(ima, imb2))
            else:
                scores.append(sobel_ncc(ima, imb2))
        if len(scores) < 6:
            continue
        med = float(np.median(scores))
        if med > best[1]:
            best = (float(o), med, len(scores))
    return best

def match_cut_offset(cuts_a, cuts_b, dur_a, dur_b, tol=0.35, max_lag=40.0):
    """Find offset maximizing number of A cuts matched by B cuts.
    offset o: B cut at (a_cut + o).
    """
    ca = [t for t, _, _ in cuts_a] if cuts_a and not isinstance(cuts_a[0], (int, float)) else list(cuts_a)
    cb = [t for t, _, _ in cuts_b] if cuts_b and not isinstance(cuts_b[0], (int, float)) else list(cuts_b)
    if not ca or not cb:
        return 0.0, 0, 0.0
    best = (0.0, 0, 0.0)
    # candidate offsets from cut pairs
    cands = set([0.0])
    for a in ca:
        for b in cb:
            o = round(b - a, 2)
            if abs(o) <= max_lag:
                cands.add(o)
    for o in cands:
        n = 0
        for a in ca:
            b_expect = a + o
            if any(abs(b - b_expect) <= tol for b in cb):
                n += 1
        ratio = n / max(len(ca), 1)
        # prefer more matches, then closer to 0
        if (n, ratio, -abs(o)) > (best[1], best[2], -abs(best[0])):
            best = (o, n, ratio)
    return best

def label_bgr(img, text, color=(0, 255, 255)):
    h, w = img.shape[:2]
    cv2.rectangle(img, (0, 0), (w, 22), (0, 0, 0), -1)
    cv2.putText(img, text, (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, color, 1, cv2.LINE_AA)
    return img

def grid_rows(rows, out, thumb_w=200):
    """rows: list of (rowlabel, list of (label, bgr_image or None))"""
    thumbs = []
    max_h = 0
    for rlab, cells in rows:
        row = []
        for lab, im in cells:
            if im is None:
                im = np.full((thumb_w, thumb_w, 3), 40, dtype=np.uint8)
            h, w = im.shape[:2]
            nh = int(round(h * thumb_w / w))
            im2 = cv2.resize(im, (thumb_w, nh), interpolation=cv2.INTER_AREA)
            im2 = label_bgr(im2, lab)
            row.append(im2)
            max_h = max(max_h, im2.shape[0])
        thumbs.append((rlab, row))
    cols = max(len(r) for _, r in thumbs)
    pad = 4
    lab_w = 8  # we bake labels into cells
    W = cols * (thumb_w + pad) + pad
    H = len(thumbs) * (max_h + pad) + pad
    canvas = np.full((H, W, 3), 24, dtype=np.uint8)
    for yi, (rlab, row) in enumerate(thumbs):
        for xi, im in enumerate(row):
            x = pad + xi * (thumb_w + pad)
            y = pad + yi * (max_h + pad)
            canvas[y:y+im.shape[0], x:x+im.shape[1]] = im
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out), canvas)
    return str(out)

def make_curve_img(scores, cuts, label, path, w=1300, h=260):
    if not scores:
        return
    maes = np.array([s[1] for s in scores])
    ts = np.array([s[0] for s in scores])
    img = np.full((h, w, 3), 18, dtype=np.uint8)
    tmax = max(float(ts[-1]), 1.0)
    mmax = max(float(np.percentile(maes, 99.5)) * 1.15, 1.0)
    for sec in range(0, int(tmax) + 1, 2 if tmax < 80 else 5):
        x = int(sec / tmax * (w - 40) + 30)
        cv2.line(img, (x, 20), (x, h - 30), (40, 40, 40), 1)
        cv2.putText(img, f"{sec}s", (x - 10, h - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (180, 180, 180), 1, cv2.LINE_AA)
    pts = []
    for t, m, _ in scores:
        x = int(t / tmax * (w - 40) + 30)
        y = int((h - 30) - (m / mmax) * (h - 60))
        y = max(20, min(h - 30, y))
        pts.append((x, y))
    for i in range(1, len(pts)):
        cv2.line(img, pts[i - 1], pts[i], (80, 200, 255), 1, cv2.LINE_AA)
    for item in cuts:
        t = item[0] if not isinstance(item, (int, float)) else item
        x = int(t / tmax * (w - 40) + 30)
        cv2.line(img, (x, 20), (x, h - 30), (40, 40, 255), 1)
        cv2.putText(img, f"{t:.1f}", (x - 12, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.32, (80, 80, 255), 1, cv2.LINE_AA)
    cv2.putText(img, f"{label} adj-MAE (red=cuts)", (30, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (220, 220, 220), 1, cv2.LINE_AA)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(path), img)

def extract_times(path, times, thumb_w=None):
    cap, fps, n, w, h, dur = open_cap(path)
    out = []
    for t in times:
        if t < -0.05 or t > dur + 0.15:
            out.append(None)
            continue
        fr = grab(cap, max(0, min(t, max(dur - 1.0 / fps, 0))), fps)
        out.append(fr)
    cap.release()
    return out, dur

def cuts_near(cuts, t, win=1.5):
    """Return nearest cut and distance."""
    if not cuts:
        return None, None
    times = [c[0] if not isinstance(c, (int, float)) else c for c in cuts]
    j = int(np.argmin([abs(x - t) for x in times]))
    return times[j], abs(times[j] - t)

def save_json(path, obj):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2))
