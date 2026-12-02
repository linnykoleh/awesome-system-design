# Contributing

Thanks for helping improve this repository.

- **Issues** are welcome for errors, broken links, missing or wrong sources, and suggestions.
- **Pull requests** are welcome for fixes. To add a solution, follow [tools/README.md](tools/README.md).

## Rules

- **Sources.** A page that uses material from a book, course, article, video or infographic starts with a `> [!NOTE]` alert whose text begins with `Source:` and names the author and the work. Add the source to [CREDITS.md](CREDITS.md) too.
- **Images.** No file over 4 MB; thumbnails up to 100 KB; Excalidraw PNG exports at most about 4000 px wide.
- **Links.** No promotional, referral or affiliate links, and no tracking parameters.
- **Generated blocks.** Do not edit the text between the `BEGIN GENERATED` and `END GENERATED` markers by hand; `tools/build.py` rewrites it.

Before you open a pull request, run:

```sh
python3 tools/build.py
python3 tools/check.py
```

By contributing, you agree that your own text and diagrams are published under [CC BY 4.0](LICENSE).
