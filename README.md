# Gelotia natural history — working drafts

Drafts of *Life at the nest: site fidelity, repeated clutches, maternal care and courtship in an Australian spider-eating jumping spider,* Gelotia *sp.* (Brendan Watts).

- **Latest draft:** [`drafts/v6.0/`](drafts/v6.0/) (HTML) and [`drafts/v6.0/Gelotia_draft_v6.0.pdf`](drafts/v6.0/Gelotia_draft_v6.0.pdf); [what changed](review/v6.0_correction_ledger.md) and [referee-style review](review/v5.9_referee_review.md)
- **Live page:** served by GitHub Pages from the root of `main` (`index.html` lists every draft).

## Layout

| Path | What |
|---|---|
| `src/<version>/*.md` | The draft text, one file per part, concatenated in file order |
| `src/assets/` | Page template and stylesheet shared by every draft |
| `drafts/<version>/` | Built HTML, PDF and figure images for each draft |
| `data/` | Logger data, media catalogue additions, video analysis, bark matches (`bark_matches_2026-12-22.csv`) and the days behind Fig. 23 (`record_days.csv`), and the author’s iNaturalist records with positions (`inaturalist_own_records.csv`) |
| `review/` | Sheets for questions that need the author’s eye |
| `tools/build.py` | `python3 tools/build.py v6.0 "25 December 2026"` rebuilds HTML and PDF (needs pandoc, Node and Playwright) |

## Privacy

Every image in this repository has had its EXIF metadata (including GPS) removed. The paper’s text and captions give no position for the author’s home. The data files do hold full location data, GPS and home included, at the author’s direction: `data/inaturalist_own_records.csv` and the logs in `video_analysis/`.
