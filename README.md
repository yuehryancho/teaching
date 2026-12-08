# teaching

Course pages for Yueh (Ryan) Cho's classes at National Taiwan University, served at <https://yuehryancho.github.io/teaching/>. The look follows the lab site at <https://yuehryancho.github.io/lab/>.

## Layout

```
index.html          course list
assets/site.css     shared styles (tokens copied from the lab site)
assets/week.js      highlights the next class in each schedule
assets/course-tree-en*.webp course tree image on the course list (light and dark)
tools/course-tree/  generator and final PNGs of the course tree (zh, en)
biot7035/           Plant Physiology and Stress Responses
bfn5013/            Introduction of Protein Homeostasis
bfn5007/            Biotechnology Core Techniques (DNA lectures, all labs)
plant-biology/      Plant Biology (115-2, new)
organelle-biology/  Organelle Biology (115-2, new)
plant-lipids/       Plant Lipids (115-2, new)
```

The 115-2 courses use name-based folders, so their URLs stay the same after course codes are assigned. When a code arrives, replace "Course code pending" in the course page header and in `index.html`.

## Adding lecture slides

1. Save the slides as PDF in the course's `slides/` folder, named by week, for example `biot7035/slides/W02_water-relations.pdf`.
2. In that course's `index.html`, replace the `—` in the week's Slides cell with a link:
   `<a href="slides/W02_water-relations.pdf">PDF</a>`

GitHub rejects files over 100 MB, and a Pages site should stay under 1 GB in total, so compress large slide decks before adding them. Slides on this site are public: remove or credit third-party figures first.
