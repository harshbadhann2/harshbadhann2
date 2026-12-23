# Studio

Everything on the profile page is drawn by the scripts in this folder.

| File | Draws |
|---|---|
| `live.py` | The LeetCode chart. Standard library only. A GitHub Action runs it every day. |
| `scenes/engine.py` | The block engine: one mesh of rounded blocks, rewritten each frame, rendered in Blender. |
| `scenes/hero.py` | The name that turns into 58 weeks of activity (`data/activity.json`). |
| `scenes/codf.py` | Code → PDF → Word → Markdown. |
| `scenes/reviews.py` | 300 held-out reviews placed by the shipped model's score (`data/reviews.json`, made by `data/project_reviews.py`). |
| `scenes/screening.py` | 20 test applicants, my verdict against the AI's. |
| `scenes/payledger.py` | The 100-request test: 66 pass, 34 refused. |
| `scenes/keys.py`, `scenes/deck.py` | The tool keyboard and the four link keys. |
| `scenes/post.py` | Puts the frames on GitHub's dark and light page colours and packs them as WebP. |

Render everything again (about an hour on two CPU cores, no GPU):

```bash
pip install bpy opencv-python-headless pillow
studio/scenes/render.sh
```

Try one frame at half size:

```bash
K=.5 python studio/scenes/hero.py /tmp/hero 0,60
```

Lettering: [Martian Mono](https://github.com/evilmartians/mono), SIL Open Font License 1.1.
