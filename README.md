# Pearson Edexcel A-level Chinese (9CN0) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_edexcel.py                # papers, mark schemes, reports, transcripts, speaking booklets (June 2018 – June 2025); MP3s are linked, not copied
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
python tools/context.py                   # after build.py: re-cut the questions in data/context.json so each shows its own scenario / insert page
```

Preview: the `edxspan-site` launch configuration (port 8804).

## What is where

- `bank/topics.py` – 42 topics: the four themes (12 sub-themes), translation and grammar, all 13 literary texts and 12 films, speaking (Task 1, IRP).
- `bank/q_paper1.py` – listening (`audio=` transcript, read aloud on the site by the browser's Mandarin voice; printed in the mark scheme), reading, translation into English (`TR`, one mark per section).
- `bank/q_paper2.py` – translation into Chinese and two essay titles per set work (50 marks, combined three-grid bands + AO4 content).
- `bank/q_speaking.py` – a stimulus card per sub-theme (A/B statements, teacher-examiner questions, indicative content) and IRP prompts.
- `bank/notes_chinese.py` – theme facts and vocabulary, grammar, notes per set work, quick checks.
- `gen/mocks.py` – Paper 1 = listening exactly 30 + reading exactly 30 + translation 20; Paper 2 = translation + an EITHER/OR pair for every work; Paper 3 = card + IRP.

Real Pearson papers, mark schemes and reports are © Pearson and linked for private revision; everything else is original.

## Old-specification papers

Questions from the Edexcel GCE Chinese 2008 specification (6CN02 reading, 2017-2019) that still test the current specification sit beside the current ones:
on the topic pages, in an "Older specification papers" section of past.html with one page per paper in `site/old/`,
and in the paper builder (its old-specification select: current papers first, old ones fill gaps, by default).
The old PDFs are linked at their source, not copied. Pearson no longer hosts these question papers, so they come from the exampaperspractice.co.uk mirror. Listening (no recordings), stimulus writing and the free essays are left out (DROP_Q).

```
python tools/fetch_legacy.py              # download the old papers + mark schemes listed in bank/legacy_spec.py (official-papers/legacy/)
python tools/legacy.py                    # split them into questions -> data/legacy_raw.json
python tools/legacy.py --crops --pdfdata  # question / mark-scheme crops + print data
python build.py                           # gen/legacy.py matches each question to the current topics
```

`bank/legacy_spec.py` holds the sources, OFFSPEC patterns (content no longer on the specification, always left out),
UNIT_TOPICS (the current topics each old unit fed) and keyword tweaks; a question is kept only when most of its marks
match a current topic. Papers whose marks do not add up, or whose mark scheme cannot be matched, are skipped.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
