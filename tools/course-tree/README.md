# Course tree

The course tree image for social media and the course pages, in Chinese and English (1080 × 1350 px).

- `course-tree-zh.png`, `course-tree-en.png`: final images for posting.
- `../../assets/course-tree-en.webp`: the English image on the Teaching page.
- The lab site uses both languages as `img/course-tree-zh.webp` and `img/course-tree-en.webp`.

## Rebuild

Python 3, Node.js and Playwright (Chromium) are needed.

```bash
cd tools/course-tree
npm install                       # fonts (Chiron GoRound TC, Nunito) and Lucide icons
python3 gen_course_tree.py        # writes course_tree_zh.html and course_tree_en.html
python3 -m http.server 8771 &     # serve the pages so the fonts load
node shot_course_tree.js "$PWD"   # writes course-tree-zh.png and course-tree-en.png
kill %1
```

The screenshot script prints a check for each image. `out`, `ov` and `crownHits` must all be empty: they list text outside the margins, overlapping text, and labels that touch the tree crown.

To make the WebP files for the websites (quality 85, about 175 KB each):

```bash
python3 -c "from PIL import Image; [Image.open(f'course-tree-{k}.png').convert('RGB').save(f'course-tree-{k}.webp', quality=85, method=6) for k in ('zh', 'en')]"
```

Course names, years and labels are in the `TEXT` dictionary near the top of `gen_course_tree.py`. Update them there when course codes are assigned.
