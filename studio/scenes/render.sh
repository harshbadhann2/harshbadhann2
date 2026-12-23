#!/usr/bin/env bash
# Render every scene and pack it into ../../assets. About an hour on two CPU cores, no GPU needed.
#   pip install bpy opencv-python-headless pillow
set -e; cd "$(dirname "$0")"
for s in hero codf reviews screening payledger keys deck; do
  SPP=${SPP:-6} python "$s.py" "frames/$s" all
  python post.py "frames/$s" "$s" 14 "${Q:-74}" ../../assets
done
