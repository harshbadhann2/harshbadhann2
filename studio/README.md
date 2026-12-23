# Studio

Everything on the profile page is drawn by the scripts in this folder.

| File | Draws |
|---|---|
| `sync.py` | The daily updater: reads LeetCode, GitHub and the project repos, refreshes the text and picks scenes to render again. |
| `live.py` | The LeetCode chart. |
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

## What updates by itself

The `Refresh profile` Action runs daily. Rendered scenes live on the `media` branch.
Numbers between `<!--marks-->` in the README are filled in by `sync.py`: change the sentences around them freely, and keep the marks.
Give any public repo the topic `showcase` and it appears under "More to explore".
