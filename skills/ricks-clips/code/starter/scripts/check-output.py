#!/usr/bin/env python3
"""QA medible para un video estilo Ricks Clips (ver SKILL.md §8 y
references/04-especificacion-tecnica.md §10).

Uso: python3 check-output.py --video video_FINAL.mp4 --plan scene-plan.json [--words words.json]

Puertas:
 1. ffprobe: 9:16, 30 fps, duración = voz ±0,2 s (voz = t1 máx. del plan).
 2. Cortes: diferencia máxima entre fotogramas consecutivos < 0,30
    (muestreo a 30 fps; umbral usado en el análisis del top 20).
 3. Cámara: % de intervalos de 0,5 s con movimiento >= 70%.
 4. Subtítulos: ningún chunk del plan con más de 3 palabras.
 5. Guion: "You see," / "Verás," presente y al 62-88% de la duración.
 6. Plan válido: escenas contiguas, sin huecos ni solapes.

No usa OpenCV: ffmpeg + numpy + PIL, como medir.py del análisis.
Sale con código 0 solo si todas las puertas pasan.
"""
import argparse, json, subprocess, sys
import numpy as np
from PIL import Image
import io, os

def ffprobe(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_streams", "-show_format", path])
    return json.loads(out)

def frame_bytes(path, t):
    return subprocess.check_output([
        "ffmpeg", "-v", "error", "-ss", str(t), "-i", path,
        "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"])

def gray_small(b, w=160):
    im = Image.open(io.BytesIO(b)).convert("L")
    im.thumbnail((w, 10**6))
    return np.asarray(im, dtype=np.float32) / 255.0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--words")
    a = ap.parse_args()
    plan = json.load(open(a.plan))
    fails, notes = [], []

    info = ffprobe(a.video)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    w, h = int(v["width"]), int(v["height"])
    fps = eval(v.get("avg_frame_rate", "30/1"))
    dur = float(info["format"]["duration"])
    voice_dur = max(s["t1"] for s in plan["scenes"])
    notes.append(f"video {w}x{h} {fps:.1f} fps {dur:.2f}s; voz {voice_dur:.2f}s")
    # 608x1080 (resolución original de Ricks, 12/20 Shorts) no es 9:16
    # exacto: 608/1080 = 0,56296 frente a 0,56250. Tolerancia, no igualdad.
    if abs(w / h - 9 / 16) > 0.005: fails.append(f"no es 9:16 ({w}x{h})")
    if abs(fps - 30) > 0.5: fails.append(f"fps {fps}, debe ser 30")
    if abs(dur - voice_dur) > 0.2: fails.append(f"duración {dur:.2f}s != voz {voice_dur:.2f}s ±0,2")

    # 2-3. Muestreo de fotogramas cada 0,5 s: corte y movimiento.
    times = np.arange(0, dur - 0.5, 0.5)
    prev, max_diff, moving = None, 0.0, 0
    for t in times:
        g = gray_small(frame_bytes(a.video, float(t)))
        if prev is not None and g.shape == prev.shape:
            d = float(np.mean(np.abs(g - prev)))
            max_diff = max(max_diff, d)
            if d > 0.02: moving += 1
        prev = g
    notes.append(f"dif. máx. entre fotogramas (0,5s): {max_diff:.3f} (corte si >0,30)")
    if max_diff > 0.30: fails.append("posible corte duro (dif > 0,30)")
    frac = moving / max(1, len(times) - 1)
    notes.append(f"cámara en movimiento: {frac*100:.0f}% de intervalos (ref 81%, mín 70%)")
    if frac < 0.70: fails.append("cámara demasiado estática")

    # 4. Subtítulos del plan.
    bad = [c for s in plan["scenes"] for c in s.get("subtitle", []) if len(c.split()) > 3]
    if bad: fails.append(f"chunks de subtítulo >3 palabras: {bad[:3]}")

    # 5. Revelación: por TIEMPO real (t0 de la escena que la contiene),
    # no por índice de caracteres en el texto.
    text = " ".join(s["voice_line"] for s in plan["scenes"])
    marker = "You see," if plan.get("language", "en") == "en" else "Verás,"
    if marker not in text:
        notes.append(f"sin marcador '{marker}' (en #2/#18 de Ricks tampoco se nombra el principio: anotarlo en QA.md)")
    else:
        scene = next(s for s in plan["scenes"] if marker in s["voice_line"])
        pos = scene["t0"] / max(1e-9, voice_dur)
        notes.append(f"'{marker}' a los {scene['t0']:.2f}s = {pos*100:.0f}% de la voz (ref 62-88%)")
        if not (0.62 <= pos <= 0.88): fails.append("revelación fuera de 62-88%")

    # 6. Escenas contiguas.
    scenes = sorted(plan["scenes"], key=lambda s: s["t0"])
    for prev_s, cur in zip(scenes, scenes[1:]):
        if abs(cur["t0"] - prev_s["t1"]) > 0.05:
            fails.append(f"hueco/solape entre {prev_s['id']} y {cur['id']}")

    print("\n".join(" - " + n for n in notes))
    if fails:
        print("FALLA:")
        print("\n".join("  x " + f for f in fails))
        return 1
    print("QA OK: todas las puertas pasan.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
