# Writing one ELIOS Guide with Claude (publish-on-merge flow)

This is the brief for the Claude session that writes the day's guide. The rules for the content are in
[GEMINI.md](../GEMINI.md) (the name is historical; every rule in it applies to Claude too, except "Budget",
which was for Gemini's free quota), [schema/limits.json](../schema/limits.json) (character limits per key),
[schema/formulas.json](../schema/formulas.json) (the equation bank), and the complete valid example
[schema/example.en.json](../schema/example.en.json) + [schema/example.calc.py](../schema/example.calc.py).
Read those files from `main` every run; do not work from memory.

## The flow
1. Claude writes `issues/<date>/` on a new branch `guide/<date>` made from `main`, and opens a pull request
   into `main` titled `ELIOS Guide <date> · ready to merge`.
2. `guide-check.yml` runs on the pull request: calc.py, photo download and checks, `validate.py
   --check-sources`, and a render of both PDFs (artifact `guide-preview` on the run). A red check means
   NEEDS FIX: fix the files on the same branch and push again; the check runs again.
3. The owner merges the pull request. Only then does `publish.yml` render, validate again, add the issue
   to the `published` branch and deploy GitHub Pages. Pushing a branch publishes nothing.
Claude never merges a guide pull request; merging is the owner's approval to publish.

## Date and number
- `<date>` is the issue's date in Asia/Jakarta (YYYY-MM-DD). One issue per date; skip a date whose folder
  is already on `main` or that has an open guide pull request.
- `_issue` (two digits) = one more than the highest issue number in the published catalogue
  (`git show origin/published:manifest.json`, field `guides[].issue`) **and** in every open guide pull
  request into main. Two open pull requests must never share a number or a slug.
- `_date` = `<date>`; `guide.issue_date` like `#21 · 17 DEC 2026` (EN) / `#21 · 17 DES 2026` (ID).

## Research (GEMINI.md "Topic", "Facts", "Remedial mode")
- One real environmental news event from the 7 days up to `<date>`, with a clear physics angle; prefer
  Indonesia and Southeast Asia. Good news feeds: Mongabay (ID/EN), ANTARA (warta bumi, EN news), UN News
  climate, ScienceDaily earth & climate, NASA Earth Observatory (science.nasa.gov/earth/earth-observatory),
  NASA, NOAA.
- Not a repeat: its main article was never source 1 of an issue in the last 60 catalogue entries, it shares
  at most one source with any of them, its title/topic/slug/place/keywords overlap under 40%, and its slug and
  topic are not among the last 14. `_formula` not used in the last 30 issues; never two stretch formulas in a
  row. The catalogue entries list `sources`, `terms`, `slug`, `topic`, `formula`.
- At least 2 sources: the news article (source 1, the event) and at least one primary source (BMKG, BNPB,
  NASA, NOAA, WMO, WHO, UNEP, UNFCCC, Copernicus, CREA, a university, a journal). Each `_sources` entry is
  `{"n", "publisher", "title", "date", "url", "primary"}`, with the exact article url you opened (never a
  homepage) and the title and date copied from the page. Every source is cited with `[n]` and its page text
  names at least 2 topic keywords (words of `_slug`, `cover.place`, `_keywords`).
- Every number in `stat.*.value`, `story.*` and `cover.*` must appear in a source page's text or be a value
  calc.py prints (±2%). Paraphrase; no quote over 10 words.
- Remedial days (even date ordinal) only matter when the Supabase brief exists; Claude has no access to it,
  so write a normal news guide and no `_remedial` key.

## Files to commit in `issues/<date>/`
| File | Written by | Notes |
|---|---|---|
| `en.json`, `id.json` | Claude | same keys as schema/example.en.json (without `_example`); id.json rules in GEMINI.md "## id.json" |
| `calc.py` | Claude | standard library only, no network or files, prints one JSON object with every computed value |
| `sources.md` | Claude | one line per source: number, publisher, title, date, url |
| `check.json` | Claude, as a separate fact-check pass | see below |
| `calc.out.json`, photos, PDFs, PNGs | the workflows | optional to commit; guide-check and publish make them again |

## check.json (the independent fact-check)
After the issue is written, do a separate pass that re-opens every source page and checks every number,
date, place, name, physics claim, calculation, quiz answer and wrong-option explanation, and EN/ID
agreement, using only what the pages and calc.py say. Write a JSON list (at least one entry per stat, story
number, worked-example value, quiz question and source; usually 8-20 entries):
`[{"item": "stat.1.value", "claim": "...", "source": "1" | "calc" | "bilingual", "pass": true, "note": "..."}]`.
Any entry with `"pass": false` fails validation, so fix the content and re-check rather than shipping a
failed claim. A source that could not be opened confirms nothing.

## Images (GEMINI.md "Images")
- Hosts allowed: nasa.gov, noaa.gov, usgs.gov, esa.int, copernicus.eu, wikimedia.org, bmkg.go.id. Licences:
  NASA/NOAA/USGS public domain; ESA/Copernicus with credit; Wikimedia Commons CC0/PD/CC BY/CC BY-SA with
  author and licence. Never news-site photos, children or identifiable private people.
- `_images`: `{"cover.image": {...} | null, "story.image": {...} | null, "physics.diagram": null}`, each
  `{"file": "cover.jpg", "source_url": <direct original image file, https, JPEG/PNG, under 30 MB, Wikimedia
  upload.wikimedia.org original without /thumb/>, "license": ..., "credit": ...}`.
- The cover needs a long side of at least 1600 px, the story photo 1200 px, sharp, JPEG quality 70+.
  guide-check downloads and measures them; a rejected photo fails the check: pick another or set it to null
  (story: credit "Illustration by ELIOS"; cover null = the PDF draws an ELIOS cover from the equation).

## PDF design
The 4-page A4 layout is fixed: `render/guide.html`, `render/base.css`, `render/fill.js`. Each text slot has
a `data-key` equal to its JSON key. Rendering fails if text overflows a page, a key has no slot, the
equation is wider than its card or an image does not load, so keep to schema/limits.json and keep the
Indonesian short. A design change is a separate pull request to `render/`, never part of a daily guide.

## Push for review
```
git fetch --depth=1 origin main && git switch -c guide/<date> origin/main
# write issues/<date>/{en.json,id.json,calc.py,sources.md,check.json}
python scripts/run_calc.py issues/<date>          # makes calc.out.json; must succeed
python scripts/validate.py issues/<date> --manifest <published manifest without <date>>   # offline checks
git add issues/<date> && git commit -m "guide: <date>" && git push -u origin guide/<date>
gh api repos/PhysicsEDU-Boris/elios-guides/pulls -f title="ELIOS Guide <date> · ready to merge" \
  -f head=guide/<date> -f base=main -F body=@body.md
```
The body: topic and place in one line, the sources, the formula, and the image credits. Then wait for the
guide-check run on the pull request; if it fails, read its log (`gh api .../actions/jobs/<id>/logs`), fix,
push again. Network note: a cloud session's shell may not reach news or image hosts; research with web
search and fetch tools and let guide-check do the downloads and source checks.

## Old Gemini pieces
`daily-research.yml` no longer runs on a schedule. Run by hand, it still uses Gemini and opens the same
kind of pull request, which also goes live only when merged.
