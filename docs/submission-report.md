# Final Markdown Content and Repository: Submission Report

Team DLLM • Software and Symbolic AI • Edition 4.0 • 21 November 2026, self-check revision 25 November 2026, teacher-feedback revision 27 November 2026

## Team, module and repository

**Team:** DLLM. **Module:** Software and Symbolic AI (two chapters: Software §§1.1–1.5; Symbolic AI §§2.1–2.8). **Intended learners:** first-year beginners; no programming or formal logic assumed.

**Repository:** https://github.com/Cheliboni-Srikar/Version-2.0 (default branch main).

**Latest verified remote commit:** 7a72cc6f8f6697b5defc894df46b9133d74ecae4, 3 November 2026, GitHub account Cheliboni-Srikar, message “Add files via upload”. Earlier commit: 86af509f6d08d203782ed2d0495a015196b9f852, also 3 November.

**Snapshot status — publication pending:** edition 4.0 is not yet in the remote repository. The write connection returned “Resource not accessible by integration” and the browser fallback was signed out. This package is the complete local source. Before submission, publish it (see “Integrating without losing earlier work”) and replace the commit above with the new commit identifier and date.

| Member (as in README) | Recorded role | GitHub username |
|---|---|---|
| 陈奕凯 | CEO and coordination | To be confirmed by member |
| LIM HAO CHEN | CIO and resources | To be confirmed by member |
| CHELIBONI SARASWATHIBAVANI SRIKAR | Content Lead | Cheliboni-Srikar (confirmation needed) |
| 乔尔 | Quality Lead | To be confirmed by member |
| 张朝瞳 | Video and visual lead | To be confirmed by member |

## What the source snapshot contains

README.md (start point, reading order, folder guide, run instructions, version and limits); content/study-guide.md (complete two-chapter guide), content/module-outline.md, content/practice-bank.md (92 questions: 40 true/false, 40 multiple-choice, 12 extended responses, with answer key and marking schemes); assets/ (diagram PNGs with editable SVG originals, evidence images); examples/ and tests/ (optional Python adviser, boundary demo, 7 tests, captured output); docs/ (coverage map, improvement summaries, presenter notes, slide data, change diffs, AI-use record, release checklist). DLLM_Final_Markdown_Content.pdf is the complete rendered guide.

## Final Revision Summary

| Feedback or problem | Revision and reason | Location and verification |
|---|---|---|
| Brief requires meaningful checks; the 3 November §1.5 had no example of a test that passes while a bug remains. | Added a 1–4 booking-range example with buggy condition 0 ≤ seats ≤ 4, expected versus actual results, repair and regression testing. | content/study-guide.md “Worked example • A passing test can miss a bug”; examples/boundary_demo.py. Output reproduced on 25 November (below). |
| MC18 distractors were implausible (app name, day of week, booking receipt). | Replaced with quiet, power, quiet_A, open_A, which reflect the real need-versus-property confusion. | content/practice-bank.md MC18. Checked against §2.6 and the adviser code. |
| Old “Activities 3–6” and chapter numbers conflicted with the two-chapter guide. | One scheme everywhere: §1.1–§2.7, Activities A–F, TF/MC/OE IDs. | docs/coverage-map.md. All 56 questions appear exactly once in the map. |
| Search and planning combined in one explanation (Stage 2 deck review). | Separate §2.4 and §2.5 with their own traces and questions (TF23, MC23, OE08). | content/study-guide.md §2.4, §2.5. BFS trace rechecked by hand. |
| Self-check 25 Nov (AI-assisted): no contents page with page numbers; false T/F answers lacked explicit corrected statements; resource introductions lacked section numbers; Video 03 answer at 02:19 follows the prompt immediately. | Added contents page and bookmarks; “Corrected:” line on all 12 false items; exact section numbers and new check date; pause instruction. Four glossary rows added. | content/study-guide.md “Contents”, “References”, “Video practice”; content/practice-bank.md answer key. Diff: docs/selfcheck-change-25nov.diff. |
| Self-check 25 Nov: coverage map said only “02” for Video 02 rows. | Added exact Video 02 timestamps. | docs/coverage-map.md rows 2.2, 2.3, 2.7, checked against DLLM_Video02_Captions.srt. |

**Before (3 November §1.3):** “An algorithm is a precise sequence of steps.” **After:** “An algorithm is a precise procedure for solving a specified problem. In our examples, it consists of a finite sequence of steps that terminates for the permitted inputs.” Full comparison: docs/guide-change.diff.

~~~text
seats | expected | faulty | repaired
    0 | False    | True   | False
    1 | True     | True   | True
    4 | True     | True   | True
    5 | False    | False  | False
The zero-seat test reveals the bug. All four repaired checks pass.
~~~

**Not adopted:** optional online platforms named in the brief (for example Prolog). All activities work offline on paper; the team should confirm this choice.

<!--page-->

## Updated resource mapping

Slides are in DLLM_Final_Module_Slides.pptx (Final PPT submission). Videos are the three DLLM_Video01/02/03 MP4 files (Final Video Tutorials submission). Video times are minutes:seconds; per-slide video times are in the presenter notes.

| Guide | Test bank | Slides | Video selection |
|---|---|---|---|
| 1.1–1.2 Software and IPO | TF01–03; MC01–04; OE01 | 3 | 01 01:22 |
| 1.3 Algorithm and program | TF04; MC05; OE01 | 4 | 01 01:22 |
| 1.4 Requirements and validation | TF05–06; MC06; OE01–02 | 5 | 01 10:48 |
| 1.5 Tests and updates | TF07–08,21–22; MC07–08,21–22; OE02,07 | 6–8,24 | 01 10:48; 03 00:14–02:05 |
| 2.1 Representation | TF09; MC09; OE03 | 9 | 01 02:09; predicate example not selected |
| 2.2 Logic | TF10–11; MC10–11; OE03 | 10–11 | 01 03:01; 02 00:58–01:31 |
| 2.3 Chaining | TF12–14,24; MC12–13; OE04 | 12–15 | 01 03:44–07:34; 02 01:31–02:07, 04:18 |
| 2.4 Search | TF15–16; MC14–15; OE05 | 16–18 | 01 07:34–09:17 |
| 2.5 Planning | TF17,23; MC16,23; OE05,08 | 19–20 | 01 08:24; 03 02:05–03:22 |
| 2.6 Expert systems | TF18–19; MC17–19; OE06 | 21–23 | 01 09:17–10:48 |
| 2.7 Explanation and limits | TF20; MC20,24; OE06,08 | 24–26 | 01 10:48–12:38; 02 02:36, 04:39 |

## Repository evidence

![Remote repository observed on 21 November 2026: the latest upload and the readable source directory. These two 3 November commits document earlier uploads, not new Stage 3 revisions.](../assets/evidence/repository-before.jpg)

**Development history:** the two commits above show the upload account and dates only; they do not show each member’s contribution. **Actual revisions:** docs/guide-change.diff (3 → 21 November) and docs/selfcheck-change-25nov.diff (21 → 25 November) contain the real content changes. **Collaboration and review:** no pull requests or review comments exist yet. **Author versus uploader:** the Content Lead’s account uploaded the files; authorship of each section must be confirmed by members.

## Contribution summary

| Member | Main final-stage contribution | Evidence |
|---|---|---|
| CHELIBONI SARASWATHIBAVANI SRIKAR | Stage 2 report records original Chapter 2 drafting and Chapter 6 research; requested and checked the AI-assisted Stage 3 revision. | Stage 2 report; docs/ai-use.md. Member to confirm. |
| 陈奕凯, LIM HAO CHEN, 乔尔, 张朝瞳 | Not yet recorded for Stage 3. | To be supplied by each member with evidence. |

Detailed contribution scores are in the cumulative project report.

## Verification results and known limitations

**Checked on 25 November 2026 (AI-assisted, not a teammate review):** all three example commands and the 7 tests run from a freshly extracted copy and match the captured output; every relative image and file link in the Markdown resolves; the rendered PDF was regenerated from the Markdown source; all 56 questions precede the answer key; all six external links open.

**Not yet done:** cross-member review of every section and question; learner trial; GitHub publication and matching snapshot. **Content limits:** introductory positive-rule model, not a theorem prover; unknown is not treated as false; inputs can be stale; changed cases are recomputed rather than handled by automatic truth maintenance.

## Integrating without losing earlier work

Extract this package. Add source/ to a new stage3/ directory in the existing repository on a new branch. Keep the earlier repository/ content as the historical edition. Add a top-level README link to stage3/README.md. Run the tests, commit with a meaningful message and merge. Record the final commit identifier and capture readable history and diff evidence. Do not describe this package as matching GitHub until that is done.
