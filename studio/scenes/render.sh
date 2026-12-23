#!/usr/bin/env bash
# render.sh [output folder] [scene ...]   Renders scenes in Blender and packs them as WebP.
#   pip install bpy opencv-python-headless pillow
set -e; cd "$(dirname "$0")"
OUT=${1:-../../media}; shift || true
declare -A Q=([hero]=54 [keys]=86 [deck]=84)
for s in ${@:-hero codf reviews screening payledger keys deck}; do
  rm -rf "frames/$s"
  SPP=${SPP:-6} python "$s.py" "frames/$s" all
  python post.py "frames/$s" "$s" 14 "${Q[$s]:-74}" "$OUT"
done
