import glob
import json
import os
import subprocess
import sys

try:
    from PIL import Image, ImageChops, ImageStat
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

# Chunks exactos de 1 a 3 palabras del guion aprobado
CHUNKS_DEFAULT = [
    ("En 1963,", 0.00, 0.72),
    ("Erasto Mpemba", 0.72, 1.50),
    ("dijo que", 1.50, 2.05),
    ("la mezcla", 2.05, 2.65),
    ("a 100 grados", 2.65, 3.45),
    ("se congela antes,", 3.45, 4.45),
    ("y su clase", 4.45, 5.05),
    ("se rio.", 5.05, 5.60),
    ("Su rival", 5.60, 6.20),
    ("metió la suya", 6.20, 7.00),
    ("a 35 grados;", 7.00, 7.85),
    ("Erasto metió", 7.85, 8.65),
    ("la suya hirviendo", 8.65, 9.65),
    ("y ganó", 9.65, 10.30),
    ("por minutos.", 10.30, 11.20),
    ("Verás,", 11.20, 11.75),
    ("la evaporación", 11.75, 12.50),
    ("y la convección", 12.50, 13.25),
    ("aceleran", 13.25, 13.80),
    ("el enfriamiento:", 13.80, 14.40),
    ("es el efecto", 14.40, 14.72),
    ("Mpemba.", 14.72, 15.00),
]


def fmt_ass_time(sec):
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def build_chunks_from_words(words_path="words.json"):
    if not os.path.exists(words_path):
        return CHUNKS_DEFAULT

    with open(words_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    words = data if isinstance(data, list) else data.get("words", [])
    if not words:
        return CHUNKS_DEFAULT

    chunks = []
    buf = []
    for w in words:
        buf.append(w)
        txt = w["word"].strip()
        # Cortar cada 2-3 palabras o tras signo de puntuación
        if len(buf) >= 3 or (len(buf) >= 2 and txt[-1:] in ".,;:!?"):
            label = " ".join(x["word"].strip() for x in buf)
            chunks.append((label, float(buf[0]["start"]), float(buf[-1]["end"])))
            buf = []
    if buf:
        label = " ".join(x["word"].strip() for x in buf)
        chunks.append((label, float(buf[0]["start"]), float(buf[-1]["end"])))

    # Asegurar presencia 100% continua sin huecos entre chunks
    continuous = []
    for i, (txt, st, en) in enumerate(chunks):
        next_st = chunks[i + 1][1] if i + 1 < len(chunks) else en
        continuous.append((txt, st, max(en, next_st)))
    return continuous


def write_ass(chunks, ass_path="subtitulos.ass"):
    # Resolución 608x1080. Borde superior del texto a ~68% de altura -> MarginV ≈ 295 px
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 608
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Ricks,Arial,44,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,0,2,28,28,295,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]
    for txt, st, en in chunks:
        lines.append(f"Dialogue: 0,{fmt_ass_time(st)},{fmt_ass_time(en)},Ricks,,0,0,0,,{txt}\n")

    with open(ass_path, "w", encoding="utf-8") as f:
        f.writelines(lines)


def run_qa(frames_dir, chunks):
    print("\n=== QA AUTOMÁTICO (Sección 7) ===")
    # 1. Chunks <= 3 palabras
    bad_chunks = [c[0] for c in chunks if len(c[0].split()) > 3]
    print(f"[{'OK' if not bad_chunks else 'FALLO'}] Chunks máx. 3 palabras: {len(bad_chunks)} excesos")

    # 2. Posición de "Verás," entre 62% y 88%
    total_dur = chunks[-1][2]
    veras = [c[1] / total_dur for c in chunks if "verás" in c[0].lower()]
    if veras:
        pct = veras[0] * 100
        ok_v = 62.0 <= pct <= 88.0
        print(f"[{'OK' if ok_v else 'FALLO'}] 'Verás,' al {pct:.1f}% de la voz (rango 62%-88%)")

    # 3. 0 cortes duros (diferencia máxima entre fotogramas consecutivos < 0.30)
    frames = sorted(glob.glob(os.path.join(frames_dir, "frame_*.png")))
    if HAS_PIL and len(frames) > 1:
        max_diff = 0.0
        prev = Image.open(frames[0]).convert("RGB").resize((152, 270))
        for fp in frames[1:]:
            curr = Image.open(fp).convert("RGB").resize((152, 270))
            diff = ImageChops.difference(prev, curr)
            mean_diff = sum(ImageStat.Stat(diff).mean) / (3.0 * 255.0)
            if mean_diff > max_diff:
                max_diff = mean_diff
            prev = curr
        print(f"[{'OK' if max_diff < 0.30 else 'FALLO'}] 0 cortes duros (dif. máx. consecutiva = {max_diff:.3f} < 0.30)")
    else:
        print("[INFO] Instala Pillow (pip install pillow) para medir diferencia fotograma a fotograma.")


def assemble(audio_path=None, out_mp4="demo_mpemba_608x1080.mp4"):
    chunks = build_chunks_from_words("words.json")
    write_ass(chunks, "subtitulos.ass")
    run_qa("render_frames", chunks)

    cmd = [
        "ffmpeg", "-y",
        "-framerate", "30",
        "-i", "render_frames/frame_%04d.png",
    ]
    if audio_path and os.path.exists(audio_path):
        cmd += ["-i", audio_path]

    cmd += [
        "-vf", "ass=subtitulos.ass",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "18",
    ]
    if audio_path and os.path.exists(audio_path):
        cmd += ["-c:a", "aac", "-b:a", "160k", "-shortest"]

    cmd.append(out_mp4)
    subprocess.run(cmd, check=True)
    print(f"\nVideo final generado: {out_mp4}")


if __name__ == "__main__":
    audio = sys.argv[1] if len(sys.argv) > 1 else ("voz.wav" if os.path.exists("voz.wav") else None)
    assemble(audio)
