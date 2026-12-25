# Studio

Everything on the profile page is drawn by the code in this folder, in the design of [my portfolio](https://portfoliobadhann.vercel.app).

| File | What it does |
|---|---|
| `film/scenes/*.js` | One file per animated panel. Each is a pure function of time: `draw(x, t)` paints second `t`. |
| `film/core.js` | Colours, type, easing and the small helpers the scenes share. |
| `film/film.py` | Steps the clock in headless Chrome and packs the frames as looping WebP, for desktop and phone. |
| `film/blip/` | Blip's recorded performances, one image per frame. |
| `svg.py` | The marquee, the skill wheel and the LeetCode year, as SVG with CSS motion. |
| `sync.py` | Runs daily: reads LeetCode and the project repos, refreshes the numbers, decides which panels to film again. |
| `data/` | What the panels draw. |

## Change something

- **Availability or email:** edit `data/profile.json`. The hero and contact panels are filmed again by themselves.
- **A skill:** edit `SKILLS` in `svg.py`.
- **The text on the page:** edit the main README freely. Numbers between `<!--marks-->` are filled in for you, so keep the marks.
- **List a new project:** give its repo the topic `showcase`.

## Look at a frame without filming

```bash
pip install playwright pillow
python studio/film/film.py /tmp/look payledger@0,3.4,6     # seconds 0, 3.4 and 6 as PNG
```

Films live on the `media` branch. Type: Syne, Space Grotesk and JetBrains Mono, all under the SIL Open Font License.
