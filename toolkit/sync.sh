#!/bin/bash
# Her videodan sonra: kayıtları ve kodu depoya geri yazar, commit + push.
set -e
T=$(cd "$(dirname "$0")" && pwd)
cp /home/claude/r/{konular.txt,used_media.json,used_slugs.json} "$T/r/"
cp /home/claude/r/ab_test_*.json "$T/r/" 2>/dev/null || true
cp /home/claude/biliyor/bdo/*.py "$T/biliyor/bdo/"
cd "$T/.."
git add toolkit CLAUDE.md
git commit -qm "${1:-Kayıt güncelle}" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || echo "değişiklik yok"
git -c push.negotiate=true push -q origin HEAD:main && echo "push ok"
