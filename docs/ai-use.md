# AI assistance record
Date: 21 November 2026. Requesting team member: Content Lead in this project conversation. Tool: ChatGPT Codex, with local Python, JavaScript and FFmpeg; Piper synthetic narration for the additional tutorial and showcase.
User instruction: “Following the requirements, help me complete all of these, make no mistakes and make sure it follows the requirements strictly.” Six final assignment PDFs were supplied.
Work: compared briefs with existing source, reorganized the final package, revised explanations and distractors, created a boundary example, synchronized section mapping, revised slides, prepared supporting reports and video materials.
Verification: source cross-checks, executable adviser tests, expected-versus-actual boundary output, file render inspection and media checks are recorded with the package. AI verification does not count as an independent team member or non-author learner review.
Team judgment still required: confirm accuracy against course teaching, actual records and authorship; do not treat draft contribution statements as verified facts. No personal work log is included in public learning materials.

## Self-check revision — 25 November 2026
Tool: Claude (Anthropic), with local Python, ReportLab, python-docx and python-pptx. Requesting team member: to be confirmed by the team.
User instruction: “Help me perform a self check for accuracy and usability for this stage 3 project, edit the files to make it easy for readers to study and learn from this while following the requirements and the requirements only.”
Checks performed: compared every deliverable with its brief; reran the examples and tests against captured output; checked all question references, slide cross-references and video timestamps against the caption files; opened all six external links.
Changes made in this edition: guide contents page and bookmarks; explicit corrections for false T/F answers; slide-specific presenter notes with video timestamps; 28 pt captions; video guide pause table and tabular improvement summary; corrected Start Here filename; embedded CJK font so member names display in every PDF viewer. Full diff: docs/selfcheck-change-25nov.diff.
Team judgment still required: a team member must review these changes before submission. This AI check is not a teammate review or learner trial.

## Restyle of slides and videos — 25 November 2026
Tool: Claude (Anthropic) with pptxgenjs, Python (Pillow) and FFmpeg. Instruction: “could you make me the video tutorial and ppt slides following the requirements, make the ppt slides follow the style of the game persona 5 ... make it stand out and engaging for the audience, use transitions and animations ...”.
Output: DLLM_Final_Module_Slides.pptx rebuilt (same 26 slides, notes and numbering) and three MP4 tutorials rebuilt from the existing scripts and caption timings. The style is original and only inspired by the game’s red-and-black look; no logos, characters, fonts, screens, catchphrases or music were copied.
Verification: slides rendered and validated; videos decoded in full; durations unchanged; frames inspected. Limitation: no speech synthesis was available, so narration must be recorded by a team member.

## Smoother animation and music — 26 November 2026
Tool: Claude (Anthropic) with Python (Pillow, numpy, scipy) and FFmpeg. Requests: “the video tutorial should have smoother animation like in the persona 5 game” and “add music of similar style to persona 5”.
Output: all three videos re-rendered at 60 fps with continuous motion; an original acid-jazz/funk music bed and chapter stingers synthesised in code (no music from the game or elsewhere). Timings unchanged.
Verification: full decode; durations unchanged; frames inspected; audio checked for clipping and level; narration-ducking command tested with a stand-in voice. The music was checked by measurement and spectrogram, not by listening; a team member should listen before submission.

## Narration — 26 November 2026
Tool: Claude (Anthropic) with Flite (CMU “slt” voice) through FFmpeg. Request: “Now add the narration into the videos”.
Output: narration synthesised from the caption script, sentence by sentence, with pronunciation rules; mixed over the music with ducking. One Video 03 caption moved by 2.4 seconds to match.
Verification: speech present at every caption cue and none outside captions; loudness about −16 LUFS; full decode. The voice was checked by measurement, not by listening; a team member should watch and listen to each video before submission.

## Narration quality — 26 November 2026
Feedback from the requesting member: “the audio narration isn't really good”. Done: Flite driven directly for slower pacing; voice processing chain added; make_narration.py written so a neural voice (Piper) or any engine can replace the narration. Verified by measurement and an end-to-end script test; still needs listening by a team member.

## Interactive study guide — 26 November 2026
Tool: Claude (Anthropic) with Python, ReportLab and a headless browser for testing. Request: “For the study guide, is it possible to make it interactive for the users?”
Output: DLLM_Interactive_Study_Guide.html, generated from study-guide.md and practice-bank.md, so its text matches the required guide and Test Bank. A fillable PDF was also built, then withdrawn at the member’s request (“the study guide pdf doesn't need to be interactive”).
Verification: page tested in a headless browser (reveals, storage, simulators, practice marking, phone width). No learner has used it yet; a team member should try it before submission.

## Study guide leftover-space art — 26 November 2026
Request: “make the design more cohesive, the designs on the blank spaces look too blocky and awkward, make it more detailed, similar to how it is in persona 5”. Done: the starburst stamps were replaced with original collage vignettes (torn slab, sunburst, halftone, tape, cut-out-letter slogan, section-matched drawing). The style is inspired by the game only: no logos, characters, fonts or artwork from it. Guide text unchanged; checked against the Markdown and every page rendered.

## Videos: narration removed, steady music — 26 November 2026
Request: “For the videos, just remove the narration but keep the music in, for the music, keep it the same throughout the video, no need for sudden bursts”. Done: synthetic narration removed; music regenerated as one steady loop with no breakdown, brass stabs or chapter sound effects. Verified by level measurement (about 2 dB variation across 2-second windows), full decode and unchanged durations; not checked by listening. The brief still expects narration, which the team must add.

## Videos: page-tear transitions — 26 November 2026
Feedback: “The video has too many jump cuts that are too quick … make it a slower more gradual transition like tearing a comic book page … smoother and less jittery”. Done: all three videos re-rendered with 1.25-second torn-page chapter transitions and gentle fades and glides in place of slams, shakes, flashes and fast wipes. Original artwork; the page-tear idea is inspired by the game, nothing is copied. Verified by inspecting frames and decoding in full; not yet watched by a team member.

## Teacher feedback revision — 27 November 2026
Tool: Claude (Anthropic) with Python, ReportLab, pptxgenjs, matplotlib, ffmpeg and a headless browser. Request: “Following this feedback, can you update the affected components accordingly and follow the requirements for stage 3 material” (teacher feedback photo).
Output: study guide edition 4.0 (41 pages; §2.8 ELIZA; Labs 1–4; Activities A–F on screen with steps, screenshots and links; answers moved to the back); test bank rewritten to 92 self-contained exam-style items with marking schemes; deck rebuilt as 35 slides with real program screenshots, 97 click builds, references and a full presenter script; videos re-encoded at 1920×1080 with a subtitle track; report progress charts; new example programs my_computer.py and room_status.py.
Verification: 18 unit tests pass; every Prolog answer checked with tests/mini_prolog.py; every PDF page and every slide rendered and inspected; each video decoded end to end. No teacher, teammate or learner has reviewed edition 4.0; no photographs of real hardware were available, so a labelled illustration stands in and is disclosed. Narration stays off at the Content Lead's choice.

Later on 27 November (request: “can you make the markdown content have more visual aids like pictures”): nine diagrams added to the guide sections that had none, drawn with scripts/new_diagrams.py (Authoring_Source); every label checked against the guide text and the real program output. The guide grew from 32 to 41 pages; the interactive page was rebuilt from the same Markdown.

Readability pass, 27 November (request: “the text for the study guide is too cluttered with the visual aids, make the text easier on the eyes and not very big paragraphs for concepts”): concept paragraphs split into short paragraphs and term lists with no content removed; larger body text and line spacing; pictures that do not fit move to the next page while text fills the gap. Guide now 41 pages.
