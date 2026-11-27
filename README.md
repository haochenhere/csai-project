# DLLM: Software and Symbolic AI

Team DLLM • Final learning edition 4.0 • Prepared 21 November 2026 • Revised after teacher feedback 26–27 November 2026

## About this module

**Software and Symbolic AI** is a beginner's study module made by Team DLLM. It follows one small story: Mina needs a quiet room to study, and a study-space adviser program has to decide what to tell her, even when nobody knows whether a room is open.

Chapter 1 looks at that adviser as **software**: the computer it runs on, how a program is written, translated and tested, and why it must not treat missing information as a "yes". Chapter 2 looks at it as **symbolic AI**: facts and rules, logic, forward and backward reasoning, search, planning, expert systems, explanations, and the ELIZA chatbot.

**Intended learners:** first-year university students who are new to computing. **Prerequisites:** everyday computer use only. No programming or formal logic is assumed; every term is explained before it is used.

**Learning goals.** By the end of the module, learners can:

- name the main parts of a computer (CPU, RAM, storage, input and output) and the main kinds of software, and say what each does (§1.1);
- trace a tiny machine-level program through the fetch–decode–execute cycle in the Little Man Computer (§1.2);
- explain the difference between an algorithm, pseudocode and a program, and how assemblers, compilers and interpreters translate code (§1.3);
- write a testable requirement and design tests with normal, boundary and invalid data; tell syntax, runtime and logic errors apart (§§1.4–1.5);
- read and query facts and rules, including in Prolog, and apply IF–THEN rules without reversing them (§§2.1–2.2);
- trace forward and backward chaining, and find the first missing piece of evidence (§2.3);
- follow breadth-first and depth-first search and tell the order states are visited from the solution path (§2.4);
- check whether each step of a plan can run (§2.5);
- explain how an expert system reaches a conclusion, what its trace shows and what it cannot show (§§2.6–2.7);
- explain why a pattern-matching chatbot like ELIZA can seem to understand without understanding (§2.8).

## Start here

1. Open [the study guide](content/study-guide.md) and read "How to study this guide" (a few minutes).
2. Do **Lab 1** in §1.1: run `python3 examples/my_computer.py` to see your own computer's processor, memory and storage. No computer? The lab gives a phone or paper route.
3. Work through Chapter 1, then Chapter 2, in order. In each section, read the explanation and worked example, then do the activity or lab. Predict first, then follow the **Check your work** link to the answers at the back of the guide.
4. Practise with [the test bank](content/practice-bank.md): 40 true/false, 40 multiple-choice and 12 extended-response questions, all self-contained, with the answer key after the questions.
5. Use [the coverage map](docs/coverage-map.md) to jump from any guide section to its slides, test-bank questions and video timestamps.
6. Before an exam, use the recall sheet and glossary at the end of the guide.

Section numbers (§1.1–§2.8), Activities A–F, Labs 1–4 and question IDs (TF, MC, OE) are the same in every DLLM resource, so learners can move between the guide, test bank, slides and videos without losing their place.

## What the module covers

| Section | Topic | Hands-on practice |
|---|---|---|
| §1.1 | Hardware and software: CPU, RAM, storage, input/output; operating system, drivers, utilities, applications | Lab 1: find the parts inside your own computer |
| §1.2 | Input, processing and output; inside the CPU; the fetch–decode–execute cycle | Lab 2: watch a processor add two numbers (Little Man Computer) |
| §1.3 | Algorithms, pseudocode and programs; programming languages and translators | Try it: predict and run room_status.py |
| §1.4 | Requirements and validation | Activity A: write a testable instruction |
| §1.5 | Testing, test data, error types and updates; a passing test can miss a bug | Activity B: catch a stale result; boundary worked example |
| §2.1 | Symbols, facts, predicates and rules; Prolog | Lab 3: ask a Prolog knowledge base (SWISH) |
| §2.2 | AND, OR, NOT and IF–THEN rules; unknown is not false | Activity C: read a rule in the correct direction |
| §2.3 | Forward and backward chaining | Activity D: be the inference engine |
| §2.4 | Search: breadth-first, depth-first and informed search | Try it: change the graph and predict the paths |
| §2.5 | Planning: preconditions and effects | Activity E: remove one precondition |
| §2.6 | Expert systems, including MYCIN, and their limits | Activity F: predict before running |
| §2.7 | What an explanation can and cannot show; symbolic rules and learned models | Chapter 2 quick check |
| §2.8 | ELIZA and pattern-matching chatbots | Lab 4: find the limits of ELIZA |

Each chapter ends with a quick check, and every task has an explained answer in the guide's "Answers and feedback" section.

## The learning resources and where to find them

| Resource | Where | Use it for |
|---|---|---|
| Study guide (Markdown) | [content/study-guide.md](content/study-guide.md) | The complete module: explanations, worked examples, labs, activities, answers, glossary, references |
| Study guide (PDF) | DLLM_Final_Markdown_Content.pdf, next to this source folder | Reading or printing the rendered guide, with clickable contents and links |
| Test bank | [content/practice-bank.md](content/practice-bank.md) | Exam-style practice; the Word version is in the Study Guide and Test Bank submission |
| Module outline | [content/module-outline.md](content/module-outline.md) | The learning sequence, prior knowledge and outcomes per chapter |
| Coverage map | [docs/coverage-map.md](docs/coverage-map.md) | Which slides, questions and video segments go with each section |
| Example programs | [examples/](examples/README.md) | The programs and files the labs and activities use, with captured output |
| Slides | DLLM_Final_Module_Slides.pptx (Final PPT submission) | Classroom teaching: 35 slides with click-by-click builds and a presenter script in the notes; the script is also in [docs/presenter-notes.md](docs/presenter-notes.md) |
| Videos | DLLM_Video01_Software_and_Symbolic_AI.mp4 (13:15), DLLM_Video02_Facts_Rules_Inference.mp4 (5:20), DLLM_Video03_Tests_and_Valid_Plans.mp4 (3:22) (Final Video Tutorials submission) | Watching the main processes unfold; the scripts and timestamps are in [docs/video-guide.md](docs/video-guide.md) |
| Interactive study guide | DLLM_Interactive_Study_Guide.html (Study Guide and Test Bank submission) | The same guide as an offline web page with eight simulators (Little Man Computer, boundary test, truth table, chaining, search, planning, expert system, ELIZA) and a marked practice arena |

The videos are not stored in this repository because of their size; they are submitted separately and shared in the class sharing post.

## Folder structure

~~~text
source/
├── README.md              this file: start point, contents, folders, how to run, version, limits
├── content/
│   ├── study-guide.md     the complete two-chapter guide (§§1.1–2.8)
│   ├── practice-bank.md   92 questions, then the answer key and marking schemes
│   └── module-outline.md  learning sequence and outcomes
├── assets/                every image, indexed with its source in assets/README.md
│   ├── *.png, *.svg       teaching diagrams (PNG to view, SVG to edit)
│   ├── screens/           screenshots of the team's programs and simulators used in the activities
│   ├── photos/            labelled hardware illustration (§1.1)
│   ├── slides/            slide backgrounds
│   ├── video/             stills from the videos
│   └── evidence/          before-and-after images and progress charts for the improvement summaries and report
├── examples/              programs and files for the labs and activities; outputs/ holds captured output
├── tests/                 18 automated checks that the examples still match the guide and test bank
└── docs/                  coverage map, improvement summaries, presenter notes, video guide,
                           submission report, change diffs, AI-use record, release checklist
~~~

All images and files are linked with relative paths, so the folder works wherever it is extracted.

## Running the activities

Python 3 is the only requirement (free from [python.org](https://www.python.org/downloads/)). No packages, accounts or internet connection are needed. Run commands from this folder; on Windows type `py -3` instead of `python3`.

| Activity | Command or file |
|---|---|
| Lab 1, §1.1 | `python3 examples/my_computer.py` |
| Lab 2, §1.2 | examples/lmc_add.txt in the [Little Man Computer](https://peterhigginson.co.uk/lmc/) |
| Try it, §1.3 | `python3 examples/room_status.py unknown` (then closed, open, maybe) |
| Activities A, B, F | `python3 examples/study_space_adviser.py` followed by input names, as shown in each activity |
| Worked example, §1.5 | `python3 examples/seat_check.py` |
| Lab 3, §2.1 | examples/room_rules.pl in [SWISH](https://swish.swi-prolog.org/) |
| Activity C, §2.2 | `python3 examples/truth_table.py` |
| Try it, §2.4 | `python3 examples/search_demo.py` (add `dfs` for depth-first) |
| Activity E, §2.5 | `python3 examples/plan_checker.py --without socket_working walk plug` |
| Lab 4, §2.8 | `python3 examples/eliza_mini.py`, or the [online ELIZA](https://web.njit.edu/~ronkowit/eliza.html) |

The three websites are free and need no account. If one is unavailable, use the matching panel in the interactive study guide, or the expected results in the guide's answers section. Every activity also has a paper route, and examples/outputs/ holds the captured output of every program. To check that all programs still give the results printed in the guide and test bank: `python3 -m unittest discover -s tests -v`.

## Team

| Member | Role | Responsibilities as recorded in V1 | GitHub identity |
|---|---|---|---|
| 陈奕凯 | CEO | Coordination of the team and schedule | TANYIKAI-07 |
| LIM HAO CHEN | CIO | Research and repository organisation | haochenhere |
| CHELIBONI SARASWATHIBAVANI SRIKAR | Content Lead | Learning content and Chapter 2 drafting | Cheliboni-Srikar |
| 乔尔 | Quality Lead | Quality review | joelnkrumah-jn |
| 张朝瞳 | Video and visual lead | Diagrams and video planning | EeXuannnnn |

Recorded roles do not prove final contributions. Member identities, independent reviews and final contribution scores need team confirmation and are reported in the final project report. Personal logs and student IDs are kept out of this public repository.

## Version history

| Version | Date | What changed |
|---|---|---|
| V1.0 (Stage 1) | October 2026 | First draft in six chapters |
| Revision 2.0 | 3 November 2026 | Reorganised into two chapters (Software; Symbolic AI); optional adviser program and tests; first repository uploads |
| Stage 2 package | 7 November 2026 | 24-page guide, 46 questions, 18 slides |
| Edition 3.0 | 21 November 2026 | 56 questions, 26 slides, three videos; one numbering scheme across all resources (AI-assisted) |
| Self-check and restyle | 25–26 November 2026 | Corrections, contents page, presenter notes; slides and videos restyled; interactive study guide (AI-assisted) |
| Edition 4.0 | 26–27 November 2026 | After teacher feedback: new topics (hardware and the CPU cycle, translators, error types, Prolog, informed search, MYCIN, ELIZA); four labs; answers moved to the back; 92-question test bank; 35-slide deck; 1080p videos with subtitles; 33 images in the guide; shorter paragraphs (AI-assisted) |

What changed and why is explained in [docs/improvement-summary.md](docs/improvement-summary.md) (guide and test bank) and [docs/slides-improvement-summary.md](docs/slides-improvement-summary.md) (slides); the content changes themselves are in docs/guide-change.diff and docs/selfcheck-change-25nov.diff.


## Known limitations and checks

- This is an introductory model of rule-based reasoning, not a full theorem prover. Unknown is not automatically false, inputs can be stale, and changed cases are recomputed rather than handled by automatic truth maintenance.
- The test bank is written to examination standard for this module; no official exam blueprint was supplied.
- §1.1 uses a labelled illustration until the team adds photographs of real hardware.
- The slides and videos cover §§1.1–2.7; topics they do not include are marked in the coverage map. The videos carry captions and music but no narration.
- The adviser and the mini ELIZA are fictional teaching models: the adviser books nothing, and the mini ELIZA has only four rules.

Human checks still needed before submission are listed in [docs/release-checklist.md](docs/release-checklist.md). AI assistance used to produce this edition is disclosed in [docs/ai-use.md](docs/ai-use.md).
