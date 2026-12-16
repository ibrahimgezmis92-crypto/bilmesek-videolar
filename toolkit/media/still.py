"""Fotoğraftan sira.py için dikey sabit klip üretir (zoom/pan'i sira.py yapar).
python still.py CANDDIR RAWDIR c01:0.5 c03:0.3 ...   (sayı = yatay odak 0..1)
"""
import os, subprocess, sys
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
CW, CH = 1254, 2228  # sira.py Clip tuvali (1080x1920 * 1.16)
for a in sys.argv[3:]:
    i, fx = (a.split(":") + ["0.5"])[:2]
    fx = float(fx)
    vf = (f"scale={CW}:{CH}:force_original_aspect_ratio=increase:flags=lanczos,"
          f"crop={CW}:{CH}:(iw-{CW})*{fx}:(ih-{CH})/2,format=yuv420p")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", os.path.join(src, i + ".jpg"),
                    "-t", "9", "-r", "30", "-vf", vf, "-c:v", "libx264", "-crf", "14", "-preset", "fast",
                    os.path.join(dst, i + ".mp4")], check=True)
    print(i, "ok")
