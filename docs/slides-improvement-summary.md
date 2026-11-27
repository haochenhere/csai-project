# Improvement Summary: Final PPT Slides

Team DLLM • DLLM_Final_Module_Slides.pptx (35 slides) • Edition 4.0, rebuilt 27 November 2026 after teacher feedback

## Basis for the revision

Sources: the teacher’s written feedback on the slides (received 26 November 2026), the Final PPT Slides brief, the revised study guide and test bank (edition 4.0), and earlier Content Lead requests recorded in docs/ai-use.md. The deck was rebuilt with AI assistance from a script (Authoring_Source/Restyle_25Nov/build_deck4.js). No rehearsal result or classmate response has been invented; the rehearsal by another member is still required (see “Not yet evidenced”). The PPT rubric file was not available to the production team, so its listed learning resources could not be checked one by one; the resources slide uses the references in the study guide.

## Teacher feedback and what changed

| Feedback | What changed and why | Location and verification |
|---|---|---|
| Content not complete enough; did not effectively cover the core content of one or more topics. | Rebuilt around the full module: hardware and the CPU (slides 3–5, 7), a Little Man Computer demonstration (8), languages and translators (9–10), validation and error types (11–12, 15), test data (13), Prolog (19), informed search (27), expert-system limits with MYCIN (29) and ELIZA (32) were added to the existing topics. 26 slides became 35, each with one teaching purpose. | Slides 3–32. Every slide names its guide section, test-bank items and video timestamps in the notes; checked against the edition 4.0 guide and bank. |
| Design not visual enough; lacked real images (most were AI-generated illustrative diagrams). | Real screenshots replace text-only slides: the team’s own programs running (slides 4, 11, 14, 16, 28), the team’s simulators (8, 24, 30, 32) and stills from the team’s videos (27). Diagrams are now native, editable PowerPoint shapes (6, 7, 10, 18, 20, 22, 23, 26), not pasted images, so they can be built step by step. | Slides listed; image sources in assets/README.md. Not done: photographs of real hardware (slide 3 uses a labelled illustration until the team adds photos). |
| Did not follow PPT design principles. | One idea per slide; main text 24–32 pt (code 22–26 pt, captions 14–18 pt); white cards on dark backgrounds for contrast; labels placed next to what they describe; overcrowded slides split rather than shrunk (for example, the CPU cycle and the LMC demonstration are separate slides). | Every slide rendered and checked; text-overflow and contrast problems found in the first render (slides 1, 8, 11, 14, 18, 22, 32) were fixed and re-rendered. |
| Did not reasonably use animation to control the presentation pace. | 97 click-triggered fade-in builds across 30 slides reveal one step at a time: predictions before answers (slides 5, 8, 11, 14, 19, 28, 32), one search removal per click (26), one rule firing per click (22, 23), one part per click (29). Slide transitions are consistent: push for teaching slides, wipe for activities, fade for opening and closing. | Animations added to the PowerPoint file and validated; the notes give the number of clicks per slide (“CLICK 1 … CLICK n”). |
| AI templating was severe; lacked a personalised style. | Varied slide layouts instead of one repeated card list: comic title tiles, split screenshot/explanation, native diagrams, prediction bursts with answer tabs, voting grid, number line, goal tree, search graph with queue, before/after trace. Mina’s question opens the deck (slide 1), returns at the end (33) and connects the chapters; the team’s red-and-black comic identity matches the guide and videos. | Slide overview below; compare with the before images. |
| Did not refer to the learning resources listed in the rubrics. | A resources slide (35) lists the platforms used in the demonstrations (Little Man Computer, SWISH, ELIZA) and the readings used in the guide (CS50x, UC Berkeley CS188, Poole and Mackworth, CLIPS), with the section each supports. Demonstration slides name their platform and offline fallback in the notes. | Slide 35 and the notes of slides 8, 19, 32. The rubric’s own resource list should be checked against slide 35 when the rubric is available. |
| Presentation script inappropriate or missing. | Every slide’s notes now hold a presenter script: TIME, what to SAY, what each CLICK reveals, questions to ASK with the EXPECTed answers, misconceptions to WATCH FOR, demonstration SETUP and offline fallbacks, LINKS to guide, test bank and videos, and CREDITS. Total about 89 minutes; a verified 44-minute subset is given for one class period. | DLLM_Presenter_Notes.pdf (from presenter-notes.md); notes inside the .pptx. |

**Code on screen instead of text cards:**

![Before: slide 4 explained algorithm and program in text cards. After: slide 9 shows the same algorithm as pseudocode and as real Python, revealed in two clicks.](../assets/evidence/slides-code-before-after.png)

**Search built step by step:**

![Before: slide 17 listed the BFS queue as text. After: slide 26 shows the graph and reveals one removal per click before the path.](../assets/evidence/slides-search-before-after.png)

**Real program output instead of a generic image:**

![Before: slide 3 had no real image. After: slide 4 shows the real output of examples/my_computer.py beside the three software categories.](../assets/evidence/slides-image-before-after.png)

**Expert system with a real example:**

![Before: slide 21 named the parts in text. After: slide 29 builds the four parts one by one and adds MYCIN as a real example.](../assets/evidence/slides-expert-before-after.png)

## Earlier revisions (21–25 November)

| Feedback or problem | What changed and why | Location and verification |
|---|---|---|
| Stage 2 slide “Search order and action order” combined DFS, BFS and planning. | Split into separate slides; kept in edition 4.0 as slides 26–28. | Slides 26–28. |
| No worked example showing why one passing test is not enough. | Boundary example with 0 ≤ seats ≤ 4; kept and extended with the real seat_check.py output. | Slide 14. |
| Stage 2 conclusion pointed to “Guide Activities 3–6”, which no longer exist. | All references use Activities A–F, Labs 1–4 and current question IDs. | Slides 33–35 and notes. |

## Suggestions not adopted

No embedded video clips: the three tutorial videos are separate submissions, and embedding them would push the deck over the upload limit; the notes give exact timestamps instead.

## Not yet evidenced

Another member must rehearse representative slides (at least 7–8, 14, 19, 26 and 32) using only the notes, run the three demonstrations once on a classroom computer, and record findings and fixes in the project log. Real hardware photographs should replace the illustration on slide 3.
