#!/bin/bash
# Yeni oturumda: toolkit'i çalışma yollarına kopyalar.
set -e
T=$(cd "$(dirname "$0")" && pwd)
mkdir -p /home/claude/r /home/claude/biliyor
cp -rn "$T/r/." /home/claude/r/
cp -rn "$T/biliyor/." /home/claude/biliyor/
cp -n "$T/unpack9.py" /home/claude/
FD=/mnt/skills/examples/canvas-design/canvas-fonts
if [ ! -f "$FD/Lora-Bold.ttf" ]; then mkdir -p "$FD" 2>/dev/null && cp "$T"/fonts/*.ttf "$FD"/ || echo "UYARI: fontlar $FD'ye kopyalanamadı; sira.py FD yolunu $T/fonts/ yap"; fi
echo "Kurulum tamam."
