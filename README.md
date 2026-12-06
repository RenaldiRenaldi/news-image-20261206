# Sunday 6 December 2026 — World News

A single, fixed 1024 × 1024 image for the make.fun news-image-20261206 competition. The composition uses one Reko Diq mine scene, three short wire reports, a prominent date, and four location stamps along the bottom edge.

## Run

The committed entry.png is the exact image the entrypoint serves. main.ts copies those bytes to MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png when the variable is unset. It makes no network requests. To redraw locally with Python 3 and Pillow, run python3 draw_news.py from this repository.

The rendering uses DejaVu Sans fonts installed at /usr/share/fonts/truetype/dejavu. The checked-in PNG is used by the entrypoint, so the runtime does not need Pillow or fonts.

## News framing

The Reko Diq assault took place Saturday 5 December. The mine panel says the siege ended Sunday and that information was announced Sunday; it does not date the assault to Sunday. The Gaza City, Schumer, and Eisenkot panels describe events or deadlines reported on Sunday 6 December. The Eisenkot panel is a deadline snapshot, not an outcome.

See SOURCES.md for dated reporting and DOSSIER.md for the image's fact and layout checks.
