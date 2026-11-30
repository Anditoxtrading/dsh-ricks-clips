#!/usr/bin/env python3
"""Medición visual fotograma por fotograma de los 20 Shorts de Ricks Clips.
Usa solo ffmpeg/ffprobe + numpy + PIL. No descarga nada.
Salida: metrics.json + frames 1fps + frames densos (primeros 5s y revelación)."""
import json, math, os, re, subprocess, sys
import numpy as np
from PIL import Image

BASE = os.path.expanduser("~/workspace/ricks-clips-3000")
OUT = os.path.expanduser("~/workspace/ricks-clips-skill/analisis-visual")
VID = os.path.join(BASE, "videos")
TR = os.path.join(BASE, "transcripciones")
FR = os.path.join(OUT, "frames")
os.makedirs(FR, exist_ok=True)

def ffprobe(path):
    r = subprocess.run(["ffprobe","-v","quiet","-print_format","json",
        "-show_format","-show_streams",path], capture_output=True, text=True)
    d = json.loads(r.stdout)
    vs = [s for s in d["streams"] if s["codec_type"]=="video"][0]
    num, den = vs["r_frame_rate"].split("/")
    return dict(duration=float(d["format"]["duration"]), width=int(vs["width"]),
                height=int(vs["height"]), fps=round(int(num)/int(den),2),
                codec=vs["codec_name"])

def revelation_time(nn):
    """Devuelve (t_first_you_see, t_last_you_see) en segundos, o (None,None)."""
    files = [f for f in os.listdir(TR) if f.startswith(nn+"_")]
    if not files: return None, None
    txt = open(os.path.join(TR, files[0]), encoding="utf-8", errors="ignore").read()
    times = []
    for m in re.finditer(r"\[\s*([\d.]+)\s*-\s*([\d.]+)\]\s*(.*?)(?=\n\[|\Z)", txt, re.S):
        seg = m.group(3).replace("\n"," ")
        if re.search(r"\byou see\b", seg, re.I):
            times.append(float(m.group(1)))
    if not times: return None, None
    return times[0], times[-1]

def extract_frames(path, outdir, fps, t0=None, t1=None, prefix="s"):
    os.makedirs(outdir, exist_ok=True)
    cmd = ["ffmpeg","-v","error","-y"]
    if t0 is not None: cmd += ["-ss", str(t0)]
    cmd += ["-i", path]
    if t1 is not None: cmd += ["-t", str(t1-t0)]
    cmd += ["-vf", f"fps={fps}", "-q:v","4",
            os.path.join(outdir, f"{prefix}_%03d.jpg")]
    subprocess.run(cmd, check=True)

def gray_pipe(path, fps=2, w=160, h=90):
    """Devuelve array (N, h, w) uint8 en escala de grises."""
    cmd = ["ffmpeg","-v","error","-i",path,"-vf",
           f"fps={fps},scale={w}:{h},format=gray",
           "-f","rawvideo","-pix_fmt","gray","-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    n = len(raw)//(w*h)
    return np.frombuffer(raw[:n*w*h], dtype=np.uint8).reshape(n,h,w)

def phase_shift(a, b):
    """Desplazamiento global (dx,dy) en px entre dos grises, por correlación de fase."""
    fa = np.fft.fft2(a.astype(np.float32))
    fb = np.fft.fft2(b.astype(np.float32))
    r = fa*np.conj(fb)
    r /= (np.abs(r)+1e-9)
    cc = np.fft.ifft2(r).real
    y, x = np.unravel_index(np.argmax(cc), cc.shape)
    h, w = a.shape
    if y > h//2: y -= h
    if x > w//2: x -= w
    return float(x), float(y)

def palette(jpg_paths):
    """Top 3 colores dominantes (cuantizados a 32 niveles) de una muestra de frames."""
    from collections import Counter
    c = Counter()
    for p in jpg_paths[::max(1, len(jpg_paths)//6)][:6]:
        im = Image.open(p).convert("RGB").resize((80,142))
        arr = np.asarray(im)//32
        px = (arr[:,:,0]*32*32 + arr[:,:,1]*32 + arr[:,:,2]).ravel()
        c.update(px.tolist())
    out = []
    for code, n in c.most_common(3):
        r = (code//1024)*32+16; g = ((code//32)%32)*32+16; b = (code%32)*32+16
        out.append("#%02x%02x%02x" % (r,g,b))
    return out

def main():
    vids = sorted(f for f in os.listdir(VID) if f.endswith(".mp4"))
    results = {}
    for vf in vids:
        nn = vf[:2]
        path = os.path.join(VID, vf)
        info = ffprobe(path)
        outdir = os.path.join(FR, nn)
        extract_frames(path, outdir, fps=1, prefix="s")
        t_first, t_last = revelation_time(nn)
        rev = t_last if t_last is not None else None
        # densos: primeros 5 s a 4 fps
        extract_frames(path, outdir, fps=4, t0=0, t1=5, prefix="d0")
        if rev is not None:
            t0 = max(0, rev-3); t1 = min(info["duration"], rev+3)
            extract_frames(path, outdir, fps=4, t0=t0, t1=t1, prefix="dR")
        # métricas en gris 2 fps
        g = gray_pipe(path, fps=2)
        n = len(g)
        diffs = np.abs(g[1:].astype(np.int16)-g[:-1].astype(np.int16)).mean(axis=(1,2))/255.0
        # cortes: picos de diferencia
        thr = float(np.mean(diffs) + 2.5*np.std(diffs))
        cuts = [i for i,d in enumerate(diffs) if d > max(thr, 0.10)]
        # movimiento global por correlación de fase (saltando cortes)
        shifts, resid, char_diff, bg_diff = [], [], [], []
        h, w = g.shape[1], g.shape[2]
        cy0, cy1, cx0, cx1 = int(h*0.2), int(h*0.9), int(w*0.25), int(w*0.75)
        for i in range(n-1):
            if i in cuts: continue
            dx, dy = phase_shift(g[i], g[i+1])
            mag = math.hypot(dx, dy)
            shifts.append(mag)
            # residuo tras compensar traslación (zoom + personaje + fondo)
            sh = np.roll(np.roll(g[i+1].astype(np.int16), -int(round(dy)), axis=0),
                         -int(round(dx)), axis=1)
            r = np.abs(sh - g[i].astype(np.int16)).mean()/255.0
            resid.append(float(r))
            cd = np.abs(g[i+1][cy0:cy1, cx0:cx1].astype(np.int16)
                        - g[i][cy0:cy1, cx0:cx1].astype(np.int16)).mean()/255.0
            char_diff.append(float(cd))
            bg = np.abs(g[i+1][0:int(h*0.15), :].astype(np.int16)
                        - g[i][0:int(h*0.15), :].astype(np.int16)).mean()/255.0
            bg_diff.append(float(bg))
        shifts = np.array(shifts); resid = np.array(resid)
        char_diff = np.array(char_diff); bg_diff = np.array(bg_diff)
        # brillo/saturación en frames 1fps (PIL)
        jpgs = sorted(os.path.join(outdir,f) for f in os.listdir(outdir)
                      if f.startswith("s_"))
        brights, sats = [], []
        for p in jpgs:
            im = Image.open(p).convert("HSV").resize((80,142))
            a = np.asarray(im, dtype=np.float32)
            brights.append(a[:,:,2].mean()/255.0)
            sats.append(a[:,:,1].mean()/255.0)
        # % intervalos con cámara casi fija (<0.5 px en 160w ~ <2 px a 608w)
        static_pct = float((shifts < 0.5).mean()*100) if len(shifts) else 0
        results[nn] = dict(
            file=vf, duration=info["duration"], width=info["width"],
            height=info["height"], fps=info["fps"], codec=info["codec"],
            revelation_first=t_first, revelation_last=rev,
            n_frames_1fps=len(jpgs), n_cuts=len(cuts),
            shot_len_median=(info["duration"]/(len(cuts)+1)),
            mean_diff=float(np.mean(diffs)),
            camera_static_pct=round(static_pct,1),
            camera_shift_mean_px160=float(np.mean(shifts)) if len(shifts) else 0,
            camera_shift_p90_px160=float(np.percentile(shifts,90)) if len(shifts) else 0,
            residual_motion_mean=float(np.mean(resid)) if len(resid) else 0,
            char_zone_diff=float(np.mean(char_diff)) if len(char_diff) else 0,
            bg_top_diff=float(np.mean(bg_diff)) if len(bg_diff) else 0,
            brightness_mean=round(float(np.mean(brights)),3),
            brightness_std=round(float(np.std(brights)),3),
            saturation_mean=round(float(np.mean(sats)),3),
            palette=palette(jpgs),
        )
        print(nn, "dur", round(info["duration"],1), "cuts", len(cuts),
              "static%", round(static_pct,1), "rev", rev, flush=True)
    json.dump(results, open(os.path.join(OUT,"metrics.json"),"w"), indent=1)
    print("OK metrics.json")

if __name__ == "__main__":
    main()
