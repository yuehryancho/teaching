# Course tree

The course tree image for social media and the course pages, in Chinese and English (1080 × 1350 px).

- `course-tree-zh.png`, `course-tree-en.png`: final images for posting (light purple top, white soil).
- `course-tree-zh-dark.png`, `course-tree-en-dark.png`: dark versions for sites in dark mode (deep purple top, dark grey soil).
- `../../assets/course-tree-en.webp` and `course-tree-en-dark.webp`: the English images on the Teaching page.
- The lab site uses both languages in both modes as `img/course-tree-{zh,en}.webp` and `img/course-tree-{zh,en}-dark.webp`.

## Rebuild

Python 3, Node.js and Playwright (Chromium) are needed.

```bash
cd tools/course-tree
npm install                                         # fonts (Chiron GoRound TC, Nunito) and Lucide icons
python3 gen_course_tree.py                          # writes course_tree_zh.html and course_tree_en.html
PALETTE=dark SUFFIX=-dark python3 gen_course_tree.py  # dark versions: course_tree_zh-dark.html and course_tree_en-dark.html
python3 -m http.server 8771 &                       # serve the pages so the fonts load
node shot_course_tree.js "$PWD"                     # writes course-tree-zh.png and course-tree-en.png
node shot_course_tree.js "$PWD" -dark               # writes course-tree-zh-dark.png and course-tree-en-dark.png
kill %1
```

The screenshot script prints a check for each image. `out`, `ov` and `crownHits` must all be empty: they list text outside the margins, overlapping text, and labels that touch the tree crown.

To make the WebP files for the websites (quality 85, about 175–195 KB each):

```bash
python3 -c "from PIL import Image; [Image.open(f'course-tree-{k}{d}.png').convert('RGB').save(f'course-tree-{k}{d}.webp', quality=85, method=6) for k in ('zh', 'en') for d in ('', '-dark')]"
```

Course names, years and labels are in the `TEXT` dictionary near the top of `gen_course_tree.py`. Update them there when course codes are assigned.
