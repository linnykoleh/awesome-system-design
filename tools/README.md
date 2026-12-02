# Tools

Scripts that keep the repository consistent. They need Python 3.10 or newer and nothing outside the standard library. Run them from the repository root.

| Script | What it does |
| --- | --- |
| `build.py` | Rewrites the generated blocks: breadcrumbs, previous/next links, the solution galleries, the pattern index, the board table and the badges. `--check` changes nothing and exits with 1 when a file is out of date. |
| `check.py` | Reports broken links and anchors (with the exact letter case GitHub needs), pages that embed a figure from `images/` without a `Source:` note, affiliate `tag=` parameters, YAML front matter, images over 4 MB, thumbnails over 100 KB, pages missing from their folder index and stale generated blocks. Exits with 1 when it finds a problem. |
| `new_solution.py` | Creates a solution page for an Excalidraw board. |
| `mdlib.py` | Markdown helpers shared by the scripts: GitHub heading slugs, anchors, links, page metadata and generated blocks. |

## Add a solution

1. Save the board as `excalidraw/<board>.excalidraw` and export it to `excalidraw/images/<board>.png`, at most about 4000 px wide and under 4 MB.
2. Make a thumbnail `excalidraw/thumbnails/<slug>.jpg` (480×300 JPEG, quality 80, at most 100 KB), where `<slug>` is the board name with `_` replaced by `-`. For example, with ImageMagick:

   ```sh
   magick excalidraw/images/<board>.png -resize 480x300 -background white -gravity center -extent 480x300 -quality 80 excalidraw/thumbnails/<slug>.jpg
   ```

3. Create the page. The category is one of `infrastructure`, `analytics`, `social`, `messaging`, `collaboration`, `marketplaces`:

   ```sh
   python3 tools/new_solution.py <board> --category marketplaces --title "Design an Online Auction" --short "Online Auction"
   ```

4. Fill in `solutions/<slug>.md`: the summary, the `**Patterns:**` line with every pattern on the board separated by ` · `, the three key patterns in the `patterns:` line of the meta comment separated by `;`, and the sections from the board. If the board contains pasted third-party screenshots or illustrations, add a note that they are not covered by the repository's license.
5. Update the generated blocks, then check the repository:

   ```sh
   python3 tools/build.py
   python3 tools/check.py
   ```

The new solution then appears in the galleries of the [README](../README.MD) and the solutions index, in the pattern index, in the [board table](../excalidraw/README.md) and in the previous/next links.

## Generated blocks

Text between these markers is rewritten by `build.py`; edit the data it comes from instead (page titles, the meta comment of solution pages, the folder index tables):

```markdown
<!-- BEGIN GENERATED: nav -->
...
<!-- END GENERATED: nav -->
```

| Block | Where | Built from |
| --- | --- | --- |
| `breadcrumb` | every section page and folder index (added when missing) | the H1 of each folder `README.md` and the page title (`short` meta value or H1) |
| `nav` | the end of every section page (added when missing) | the order of the first links to the folder's pages in its `README.md`; solutions by category, then short title |
| `solutions-gallery` | `README.MD`, `solutions/README.md` | the meta comments of the solution pages |
| `patterns-index` | `README.MD`, `solutions/README.md` | the `**Patterns:**` lines of the solution pages |
| `boards` | `excalidraw/README.md` | the `.excalidraw` files, their PNG exports and the solution pages |
| `badges` | `README.MD` | the license and the number of solutions |

A solution page starts with a meta comment like this one:

```markdown
<!--
title: Design Ticketmaster
short: Ticketmaster
category: marketplaces
board: ticketmaster
patterns: distributed lock; two-phase reservation (reserve -> confirm); virtual waiting queue
-->
```

## Tests

```sh
python3 -m unittest discover -s tools/tests -v
```

The tests build their own small repositories in temporary folders. GitHub Actions runs the tests, `build.py --check` and `check.py` on every push and pull request (`.github/workflows/check.yml`).
