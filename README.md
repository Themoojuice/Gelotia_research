# Gelotia natural history — working drafts

Drafts of *Life at the nest: site fidelity, repeated clutches, maternal care and courtship in an Australian spider-eating jumping spider,* Gelotia *sp.* (Brendan Watts).

- **Latest draft:** [`drafts/v5.0/`](drafts/v5.0/) (HTML) and [`drafts/v5.0/Gelotia_draft_v5.0.pdf`](drafts/v5.0/Gelotia_draft_v5.0.pdf)
- **Live page:** served by GitHub Pages from the root of `main` (`index.html` lists every draft).

## Layout

| Path | What |
|---|---|
| `src/<version>/*.md` | The draft text, one file per part, concatenated in file order |
| `src/assets/` | Page template and stylesheet shared by every draft |
| `drafts/<version>/` | Built HTML, PDF and figure images for each draft |
| `data/` | Logger data and the media catalogue additions |
| `review/` | Sheets for questions that need the author’s eye |
| `tools/build.py` | `python3 tools/build.py v5.0 "6 December 2026"` rebuilds HTML and PDF (needs pandoc, Node and Playwright) |

## Privacy

Every image in this repository has had its EXIF metadata (including GPS) removed. No position at the author’s home is published; the media catalogue gives place only as “Site 1”, “Indoors” or a site code.
