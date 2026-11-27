# Presenter notes

Team DLLM • Final module slides, edition 4.0 • 27 November 2026

DLLM_Final_Module_Slides.pptx: 35 slides in four sections (Opening; Chapter 1 Software; Chapter 2 Symbolic AI; Conclusion and practice). Each slide has one teaching purpose. CLICK n tells the presenter what each click reveals (fade-in builds). Timings total about 89 minutes for the full lesson; for a single 45-minute session, teach slides 1, 3, 5, 6, 7, 8, 14, 18, 22, 24, 25, 26, 28, 33, 34 (about 44 minutes) and set the others as guide reading. LINKS give the guide section, test-bank items and video timestamps for each slide.

## Slide 1 • Should Mina trust this recommendation?

TIME: 2 minutes. Opening hook (cut to the chase: no team introduction beyond one sentence).

SAY: "Meet Mina. She needs a quiet room to study, and our adviser says: go to Room A. But nobody knows whether Room A is open. Should she trust it?"

CLICK 1–3: reveal the three facts one at a time; pause after the third.

CLICK 4: "Decide now: should the adviser recommend Room A, refuse it, or ask a question? Show me one, two or three fingers."

EXPECT: a split class; many choose 'recommend'. Do not give the answer: we return to it on slide 33, after building the software and the reasoning.

WATCH FOR: students treating 'not known to be open' as 'closed', or as 'open'.

LINKS: Guide "How to study this guide"; Video 01 00:19 (same question).

CREDITS: original Team DLLM artwork, inspired by the look of Persona 5; no game assets.

## Slide 2 • Today: three things you will be able to do

TIME: 1 minute. Goals and roadmap; keep it brief.

SAY: "By the end you will be able to do three things." Read the goals, then point along the route: "Two chapters. First how software runs and how we test it; then how a rule-based AI reasons. We finish back with Mina."

TRANSITION: "Let's start with the machine itself."

LINKS: Guide "What you will learn"; Video 01 00:48 (route).

## Slide 3 • What is inside the computer?

TIME: 2 minutes. §1.1 Hardware.

SAY: "Hardware is the physical equipment, the parts you could touch. Four kinds matter today." Point to each panel: "The processor, or CPU, carries out instructions, billions per second. Main memory, RAM, holds the programs that are running right now. Storage, an SSD or hard drive, keeps files when the power is off. And input and output devices connect us to it."

CLICK 1: "The key contrast: RAM is fast but volatile; storage is permanent."

ASK: "Your laptop battery dies while you type. What do you lose?" EXPECT: changes since the last save, because they were only in RAM; the saved file survives on storage.

WATCH FOR: 'memory' used for both RAM and storage.

LINKS: Guide §1.1; Test bank TF01, TF25, MC25; Video 01 01:22.

CREDITS: labelled illustration by Team DLLM (original). Replace with team photographs of real parts when available.

## Slide 4 • The same parts on a real computer

TIME: 2 minutes. §1.1 on a real machine (demonstration).

SETUP: open a terminal in the extracted source folder before class. Offline fallback: this screenshot.

DO: run python3 examples/my_computer.py (Windows: py -3 examples\my_computer.py). It prints the processor, RAM, storage and operating system.

CLICK 1–3: name the three categories as each label appears. "The CPU, RAM and storage lines are hardware. The operating system is system software: it manages the hardware and shares it between programs. The program we just ran is application software, and it had to ask the operating system for these facts."

ASK: "Which is bigger here, RAM or storage, and why?" EXPECT: storage, roughly 30 times larger; it is cheaper per gigabyte and permanent.

LINKS: Guide Lab 1 (§1.1); Test bank TF26, MC02, MC26; examples/my_computer.py.

CREDITS: screenshot of the team's own program output, captured 26 November 2026.

## Slide 5 • Hardware, system or application?

TIME: 2 minutes. Quick sort (whole class, show of hands).

SAY: "Hardware, system software or application software? Hands up: one finger for hardware, two for system, three for application." Allow 20 seconds per pair.

CLICK 1–4: reveal each answer after the vote.

DEBRIEF: the touchscreen is hardware and is both an input and an output device. A printer driver is system software: it lets the operating system control a device, even though you install it yourself. The booking app performs a task for its user, so it is application software, even though it runs on the operating system. The operating system is system software.

WATCH FOR: 'it runs on the OS, so it is system software' (it is not).

LINKS: Guide §1.1; Test bank TF01, TF02, TF26, MC01, MC26.

## Slide 6 • Software turns input into output

TIME: 2 minutes. §1.2 Input, processing, output.

SAY: "Every program takes inputs, processes them and gives outputs. Here is Mina's case."

CLICK 1: input: what she wants and what is known about Room A (its status is unknown).

CLICK 2: processing: compare what is known with the recommendation rule.

CLICK 3: output: a question, "Is Room A open?"

CLICK 4: "A useful output need not be a recommendation. Asking is the correct behaviour when essential information is missing."

ASK: "A weather app gets 18 °C and shows 'Heating on'. Which part is processing?" EXPECT: comparing 18 °C with the target.

LINKS: Guide §1.2; Test bank TF03, MC03, MC04; Video 01 01:22.

## Slide 7 • Inside the CPU: fetch, decode, execute

TIME: 3 minutes. §1.2 Inside the CPU: the fetch–decode–execute cycle.

SAY: "Programs are stored in memory as numbered boxes of instructions, next to their data. Inside the CPU, the control unit directs each step, the ALU does arithmetic, and two small registers matter: the program counter holds the address of the next instruction; the accumulator holds the value being worked on."

CLICK 1: FETCH: "copy the instruction from the box the program counter names, box 3 here, then add one to the program counter."

CLICK 2: DECODE: "the control unit works out what 106 means: add the value in box 6."

CLICK 3: EXECUTE: "the ALU adds 7 to the 5 in the accumulator: 12."

CLICK 4: "Then it repeats, billions of times a second."

WATCH FOR: confusing the program counter (an address) with the accumulator (a value).

LINKS: Guide §1.2 and Lab 2; Test bank TF27, TF28, MC27, MC29.

## Slide 8 • Demo: watch a CPU add 7 + 5

TIME: 4 minutes. Demonstration: Little Man Computer adds two numbers.

SETUP: open https://peterhigginson.co.uk/lmc/ (free, no account) or, offline, DLLM_Interactive_Study_Guide.html §1.2. Have examples/lmc_add.txt ready to paste.

SAY: "This is a real teaching simulator of a CPU. Watch the program counter and accumulator."

CLICK 1: "Predict: with inputs 7 then 5, what will the output box show?" Wait 15 seconds.

DO: paste, press SUBMIT ("this assembles the code into numbers: STA first becomes 306, because first is box 6"), then STEP through. Type 7 and 5 when asked.

CLICK 2: show the screenshot (the offline fallback, or confirm it matches the live run).

CLICK 3: answer: output 12. "Each STEP is one fetch–decode–execute cycle; the program counter rises 0, 1, 2…"

EXTENSION: change ADD to SUB, enter 5 then 7: output 2 (second minus first).

LINKS: Guide Lab 2; Test bank TF29, MC28, OE09; examples/lmc_add.txt.

CREDITS: LMC simulator by Peter Higginson; screenshot of the team's offline LMC panel (memory boxes 20–99 cropped).

## Slide 9 • One algorithm, two forms

TIME: 2 minutes. §1.3 Algorithm and program.

SAY: "An algorithm is a precise plan of steps that finishes. A program is that plan written in a language a computer can run." Read the three pseudocode lines: "Ask if unknown; refuse if closed; otherwise offer."

CLICK 1: show the Python version: "the same three branches. Only the first branch runs for unknown."

CLICK 2: the definition.

ASK: "Three precise steps written on paper: algorithm or program?" EXPECT: algorithm.

LINKS: Guide §1.3; Test bank TF04, MC05; examples/room_status.py; Video 01 01:22.

## Slide 10 • From code to something the CPU can run

TIME: 2 minutes. §1.3 Programming languages and translators.

SAY: "The CPU only runs machine code, numbers like 306. So every other language must be translated."

CLICK 1: assembler: "assembly gives each machine instruction a name; the assembler turns STA first into 306, as SUBMIT did."

CLICK 2: compiler: "translates the whole program first, then you run the machine-code file. Used for C."

CLICK 3: interpreter: "translates and runs statement by statement, every time. Python usually works this way."

ASK: "A company wants to sell a ready-to-run file without the source code. Which translator?" EXPECT: a compiler.

LINKS: Guide §1.3; Test bank TF30, TF31, MC30, MC31.

## Slide 11 • Predict: what does it print for “maybe”?

TIME: 3 minutes. Activity: predict the output (pairs, 45 seconds).

SAY: "Here is the program from two slides ago. Predict what it prints for unknown, closed and maybe. Tell your neighbour."

CLICK 1: the real run. unknown and closed behave as designed.

CLICK 2: "maybe falls through to ELSE, and the program offers the room. It runs without crashing but gives a wrong answer: that is a logic error. The fix is validation: reject status words the program was not designed for."

EXTENSION (optional demo): delete the colon after the first if and run again: Python reports SyntaxError and no line runs at all.

LINKS: Guide §1.3 Try it and §1.4; Test bank TF32, OE10; examples/room_status.py.

CREDITS: real output captured 26 November 2026.

## Slide 12 • Vague wish or testable requirement?

TIME: 2 minutes. §1.4 Requirements and validation.

SAY: "Before we can test a program we need a requirement we can check. 'Be helpful' cannot be tested: helpful to whom, how would we know?"

CLICK 1: the testable version names a condition and an observable result.

CLICK 2: "Validation is different: it checks that an input is acceptable, for example not both open and closed. An acceptable input can still be wrong about the real world."

ASK: "Validation accepts 'open'. Is the room really open?" EXPECT: not necessarily.

LINKS: Guide §1.4, Activity A; Test bank TF05, TF06, MC06; Video 01 10:48.

## Slide 13 • Decide the expected result before you run

TIME: 3 minutes. §1.5 A test needs an expected result; three kinds of test data.

SAY: "A test case pairs an input with an expected result, written from the requirement before you run anything. Otherwise you will just accept whatever the program prints."

CLICK 1–4: reveal each case and say its expected result.

SAY: "Good test plans use normal data, boundary data at the edges, and invalid data that must be rejected. The update case checks a change, which is where stale results hide."

ASK: "A field accepts 1 to 100. Classify 50, 100 and 150." EXPECT: normal, boundary, invalid.

LINKS: Guide §1.5; Test bank TF07, TF33, MC32, OE01; Video 03 00:14.

## Slide 14 • Can a passing test hide a bug?

TIME: 4 minutes. Activity: can a passing test hide a bug? (pairs, 45 seconds)

SAY: "The form must accept 1 to 4 seats. The code accepts 0 to 4. Testing with 2 seats passes. Which single input would expose the bug?"

CLICK 1: the number line: required range in red, faulty code range underneath.

CLICK 2: real run of seat_check.py: one FAIL line.

CLICK 3: answer: 0. "Test both sides of each boundary: 0, 1, 4 and 5. Debugging changes the code, 0 to 1; then regression testing re-runs every case."

WATCH FOR: 'debugging' meaning changing the expected result until the test passes.

DEMO OPTION: edit accept() in examples/seat_check.py and re-run: all pass.

LINKS: Guide §1.5 worked example; Test bank TF21, TF22, MC21, MC22, OE07; Video 03 00:29–01:47.

## Slide 15 • Three kinds of fault

TIME: 2 minutes. §1.5 Three kinds of fault.

SAY: "Faults come in three kinds, and each is found differently."

CLICK 1: syntax: breaks the language's rules, so the program will not start. The missing colon.

CLICK 2: runtime: the program starts, then stops, for example opening a file that is not there or dividing by zero.

CLICK 3: logic: it runs to the end but gives the wrong answer, like offering a room for 'maybe'.

CLICK 4: "Only comparing actual results with expected ones finds logic errors. That is why we write expectations first."

ASK: "A program stops when it divides a total by a count of zero. Which kind?" EXPECT: runtime.

LINKS: Guide §1.5; Test bank TF32, MC33, OE10.

## Slide 16 • Test the change, not just one state

TIME: 2 minutes. §1.5 Test the change, not only one state.

SAY: "Here are two real runs of our adviser. Yesterday Room A was open and it was recommended. Today it is closed."

CLICK 1: "The adviser recomputes from today's facts, so the recommendation disappears."

CLICK 2: "A program that saved yesterday's answer would pass the first test and fail this one. One passing test checks one state; an update test checks a transition."

ASK: "Why can't the open-room test reveal a stale result?" EXPECT: it never changes the input.

LINKS: Guide §1.5 Activity B; Test bank TF08, MC07, MC08, OE02; Video 01 10:48.

CREDITS: real output of examples/study_space_adviser.py, captured 26 November 2026.

## Slide 17 • From instructions to reasoning

TIME: 1 minute. Transition to Chapter 2.

SAY: "So far the program followed instructions someone wrote for each case. Symbolic AI writes down knowledge itself, as symbols, facts and rules, and lets a program reason with it. The question changes from 'what does the code do?' to 'what can the system conclude, and why?'"

LINKS: Guide Chapter 2 introduction (§2.1); Video 01 02:09.

## Slide 18 • A predicate fixes what each position means

TIME: 3 minutes. §2.1 Facts, rules and predicates.

SAY: "A fact states something about this case. A predicate names a relation, and each argument position has a fixed meaning. In Enrolled, the first position is a person and the second a course."

CLICK 1: the position labels.

CLICK 2: "Swap them and the claim changes: now a course is in the person slot."

CLICK 3: a rule with a variable. "Substitute Mina for x; the condition matches the fact, so the rule supports CanReadNotes(Mina). It says nothing about who teaches."

ASK: "Is Enrolled(Mina, AI101) a fact or a rule?" EXPECT: a fact.

LINKS: Guide §2.1; Test bank TF09, MC09, OE03; Video 01 02:09.

## Slide 19 • Demo: ask a Prolog knowledge base

TIME: 4 minutes. Demonstration: ask a Prolog knowledge base.

SETUP: open https://swish.swi-prolog.org (free, no account), choose Program, paste examples/room_rules.pl. Offline fallback: the answers on this slide, checked with the team's tests.

SAY: "Prolog is a language of facts, rules and questions. :- means if, a comma means and, capital letters are variables."

DO: run ?- can_read_notes(Who). CLICK 1: Who = mina, then Next gives lee.

CLICK 2: "Predict: ?- open(room_b). Nothing in the program mentions room_b."

CLICK 3: false. "False means 'cannot be proved from this program'. That is the closed-world assumption. It does NOT mean the room is known to be closed. Our adviser makes the opposite choice: it treats missing status as unknown and asks."

LINKS: Guide §2.1 Lab 3; Test bank TF34, TF35, MC34, MC35, MC36, OE11; examples/room_rules.pl.

CREDITS: SWISH by the SWI-Prolog project.

## Slide 20 • How conditions combine

TIME: 2 minutes. §2.2 How conditions combine.

SAY: "AND needs both inputs; inclusive OR needs at least one, including both; NOT reverses a known value."

ASK FIRST: "A is true, B is false. What is A AND B?" EXPECT: false.

CLICK 1: reveal the remaining rows.

CLICK 2: "Inclusive OR is true when both are true. And this table is about known values. A missing fact is not a row in it."

LINKS: Guide §2.2, Activity C; Test bank TF10, MC10; Video 01 03:01; Video 02 00:58.

## Slide 21 • Two reasoning traps

TIME: 2 minutes. §2.2 Two reasoning traps.

CLICK 1: "Trap one: reversing a rule. IF student THEN library access. Lee has access. Is Lee a student? Not necessarily: visitors and staff may also have access. The rule runs from condition to conclusion only."

CLICK 2: "Trap two: treating unknown as false. No 'open' fact does not mean 'closed'."

CLICK 3: "When support is missing, ask; don't assume."

LINKS: Guide §2.2 Common exam mistake; Test bank TF11, TF14, MC11; Video 01 04:34.

## Slide 22 • Forward chaining: start with facts

TIME: 3 minutes. §2.3 Forward chaining.

SAY: "Two rules. R1: quiet AND solo gives suitable. R2: suitable AND open gives recommend. Forward chaining starts with the facts: quiet, solo, open."

CLICK 1: "R1's conditions both hold: add suitable."

CLICK 2: "R2 now has suitable and open: add recommend."

CLICK 3: "No rule adds anything new: stop. The recommendation was derived, not given."

WATCH FOR: 'R2 has priority because 2 > 1'. Labels are names, not priorities.

LINKS: Guide §2.3; Test bank TF12, TF24, MC12; Video 01 03:44; Video 02 01:31.

## Slide 23 • Backward chaining: start with a goal

TIME: 2 minutes. §2.3 Backward chaining.

SAY: "Backward chaining starts with a goal: can we support recommend?"

CLICK 1: "R2 concludes it, so its conditions become subgoals: suitable and open."

CLICK 2: "suitable comes from R1: subgoals quiet and solo."

CLICK 3: "Check them against the facts. The goal is supported only if every subgoal is."

CLICK 4: "Prolog answers queries exactly this way. And the goal is never assumed true just because we want it."

LINKS: Guide §2.3; Test bank TF13, TF36, MC13; Video 01 05:17.

## Slide 24 • Your move: be the inference engine

TIME: 4 minutes. Activity: be the inference engine (pairs; 90 seconds).

SAY: "Same two rules. For each case, write what is added and in what order, and name the first missing condition if the chain stops."

OPTIONAL DEMO after the pause: the forward-chaining simulator in DLLM_Interactive_Study_Guide.html §2.3 (screenshot shows case B).

Do not reveal answers here: the debrief is on the next slide.

LINKS: Guide Activity D; Test bank OE04; Video 01 05:57 (same activity, debrief at 06:45); Video 02 04:18.

## Slide 25 • Debrief: find the first missing condition

TIME: 2 minutes. Debrief.

CLICK 1: A: R1 adds suitable, R2 adds recommend.

CLICK 2: B: R1 adds suitable; R2 lacks open. The adviser should ask "Is the room open?"

CLICK 3: C: R1 lacks quiet, so nothing follows.

CLICK 4: "Missing support for a conclusion is not evidence for its opposite. In B we do not conclude 'closed'."

ASK: "Who chose 'closed' for B? Why is that tempting?"

LINKS: Guide Activity D answer; Test bank TF14, OE04.

## Slide 26 • Search: what is examined vs the path

TIME: 4 minutes. §2.4 Breadth-first search.

SAY: "States are situations; edges are actions. BFS uses a queue: first in, first out. We add A before B, and test for the goal when a state is removed."

CLICK 1–4: one removal per click; say the queue aloud.

CLICK 5: "The order examined is S, A, B, G, but that is not a path: there is no edge from A to B. The path comes from parent links: S to A to G."

ASK: "What path would DFS find if it explored B first?" EXPECT: S, B, C, G.

LINKS: Guide §2.4; Test bank TF15, MC14, OE05; Video 01 07:34; examples/search_demo.py.

## Slide 27 • Different strategies, different paths

TIME: 3 minutes. §2.4 Different strategies, different paths.

CLICK 1: BFS explores level by level and finds the fewest-actions path, S-A-G.

CLICK 2: DFS following B first goes deep: S-B-C-G.

CLICK 3: ASK: "If the A route takes 10 minutes per edge and the B route 1 minute per edge, which is faster?" EXPECT: B, 3 minutes against 20. Fewest steps is not least time.

CLICK 4: informed search: "A* uses an estimate of the remaining distance to decide what to explore next; BFS and DFS ignore the goal's direction."

LINKS: Guide §2.4 Try it; Test bank TF16, TF37, MC15, MC37; Video 01 08:24.

CREDITS: still from Team DLLM Video 01 at 07:34.

## Slide 28 • Can Plug run first?

TIME: 4 minutes. §2.5 Planning (prediction + demonstration).

SAY: "A plan is an ordered list of actions. Each action has preconditions that must hold before it runs, and effects that change the state. Start: at the entrance, desk free, socket working."

CLICK 1: "Can Plug run first?" 20 seconds.

CLICK 2: "No: at_desk is missing. Walk first; it adds at_desk and removes at_entrance; the socket fact stays."

CLICK 3: the real plan checker without socket_working: Walk runs; Plug is blocked. "Missing information does not prove the socket is broken: ask."

DEMO: python3 examples/plan_checker.py --without socket_working walk plug

LINKS: Guide §2.5 Activity E; Test bank TF17, TF23, MC16, MC23, OE08; Video 03 02:05–03:22.

## Slide 29 • Inside an expert system

TIME: 3 minutes. §2.6 Parts of an expert system.

CLICK 1–4: build the four parts: the knowledge base stores general rules; working memory holds this case's facts and derived facts; the inference engine matches rules and adds conclusions; the interface collects inputs and shows the result and explanation.

CLICK 5: real example. "MYCIN, Stanford, 1970s: about 600 IF–THEN rules to identify bacteria in blood infections and suggest antibiotics, and it could explain which rules it used. In tests it compared well with specialists, but it was never used in routine care. Expert systems work in narrow domains; collecting rules is slow (the knowledge-acquisition bottleneck); they fail on cases the rules do not cover."

LINKS: Guide §2.6; Test bank TF19, TF38, MC17, MC38; Video 01 09:17.

## Slide 30 • A need is not a room property

TIME: 3 minutes. §2.6 Learner needs vs room properties.

SAY: "Now drop the quiet-room assumption. R4 combines Mina's needs; R5 needs actual room properties."

CLICK 1: R4 fires with quiet and power.

CLICK 2: in this case open_A is missing, so R5 cannot fire and the adviser asks whether Room A is open (simulator screenshot).

CLICK 3: "Wanting quiet does not make a room quiet: quiet_A must be supplied separately. And if open_A and closed_A are both given, validation rejects the input before any rule runs."

LINKS: Guide §2.6 Activity F; Test bank TF18, MC18, MC19, OE06; Video 01 10:00.

CREDITS: screenshot of the team's expert-system simulator.

## Slide 31 • A correct trace can use a stale fact

TIME: 2 minutes. §2.7 What an explanation can and cannot show.

CLICK 1: "Yesterday's trace: open_A, then R5, then recommend_A. Logically correct."

CLICK 2: "Today Room A is closed. Recompute from today's facts; R5 now lacks open_A. Keeping yesterday's answer would be the stale-result fault from Chapter 1."

CLICK 3: "A trace shows support inside the model. It cannot prove the input is true or current. A useful improvement: show when a room fact was last checked."

LINKS: Guide §2.7; Test bank TF20, MC20, MC24; Video 01 10:48; Video 02 04:39.

## Slide 32 • Can a 1966 chatbot fool you?

TIME: 4 minutes. §2.8 ELIZA: rules that imitate conversation (prediction).

SAY: "In 1966 Joseph Weizenbaum wrote ELIZA: it finds a keyword pattern, picks a reply template, and swaps pronouns. Rules are tried in order; the first match wins."

CLICK 1: "Predict its reply to 'I am tired because of exams'." 20 seconds.

CLICK 2: answer: rule 2, I am, is tried before rule 3, because: "How long have you been tired because of exams?"

CLICK 3: "People felt ELIZA understood them. Reading understanding into pattern matching is the ELIZA effect. Modern chatbots learn from text: far more fluent, and harder to explain rule by rule."

DEMO: python3 examples/eliza_mini.py, the ELIZA panel in the interactive guide, or https://web.njit.edu/~ronkowit/eliza.html.

LINKS: Guide §2.8 Lab 4; Test bank TF39, TF40, MC39, MC40, OE12.

CREDITS: screenshot of the team's mini ELIZA panel; online ELIZA hosted at NJIT.

## Slide 33 • Back to Mina

TIME: 3 minutes. The answer to the opening question (save the best for last).

SAY: "Back to Mina. Everything we built answers her question."

CLICK 1: software: missing status, so the right output is a question.

CLICK 2: AI: R2 lacks open, so no recommendation, and not 'closed' either.

CLICK 3: testing: when Room A changes, recompute; never keep yesterday's answer.

CLICK 4: "So the adviser should ask: is Room A open? Who voted 'ask' at the start? A confident answer is not the same as a supported one."

LINKS: Guide §§1.2, 2.3, 2.7; Test bank OE01, OE04; Video 01 11:49.

## Slide 34 • Remember this, then practise

TIME: 2 minutes. Takeaways and next steps.

SAY: "Three things to remember." Read the takeaways. Then: "To practise, start with the guide's labs. Each one runs a real program or website, with a paper route. Then try the test bank: every question stands alone. The videos show the reasoning step by step."

LINKS: Guide Labs 1–4 and Activities A–F; DLLM_Final_Test_Bank (TF01–TF40, MC01–MC40, OE01–OE12); Videos 01–03; DLLM_Interactive_Study_Guide.html.

## Slide 35 • Go further: resources and credits

TIME: shown while taking questions.

SAY: "These resources go further. Each is linked from the guide's reference list with what to read and which section it supports."

RESOURCES: Little Man Computer (Peter Higginson) for §1.2; SWISH (SWI-Prolog project) for §2.1; ELIZA (NJIT) for §2.8; Harvard CS50x Lecture 0 for §1.3; UC Berkeley CS188 textbook, propositional logic, forward chaining and uninformed search, for §§2.2–2.4; Poole and Mackworth §8.2 for §2.5; CLIPS User's Guide chapters 1–2 for §2.6.

CREDITS: all diagrams, illustrations and screenshots are original Team DLLM material (AI-assisted, documented in ai-use.md); screenshots show the team's own programs and simulators; video stills from the team's Video 01. Visual style inspired by Persona 5; no game assets are used. Background music in the videos is original.

