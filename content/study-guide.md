# Software and Symbolic AI

Team DLLM • Final learning edition 4.0 • 26 November 2026

## How to study this guide

Mina needs somewhere quiet to study. Her adviser program receives information about her needs and the rooms.

The question running through this guide: **what should it say if nobody knows whether a room is open?**

You will answer it twice: first as the person designing the software (Chapter 1), then as the person writing its reasoning rules (Chapter 2). On the way you will look inside a real processor, run small programs, question a Prolog knowledge base and try to fool a 1960s chatbot.

**Prerequisites:** everyday computer use. No programming or formal logic is assumed; every term is explained before it is used.

**You need:** a computer with a web browser. Python 3 (free from [python.org](https://www.python.org/downloads/)) lets you run the example programs; Labs 2–4 also offer free websites that need no account. Every activity has a **No computer?** route, so a pen and paper are always enough.

**How each section works:**

- Read the explanation and the worked example.
- **Activities A–F** are reasoning tasks: predict, run or trace, then explain.
- **Labs 1–4** are guided explorations of a real program or platform.
- **Quick checks** and **Try it** boxes are short practice.
- Answers are at the back, in [Answers and feedback](#answers). Every task ends with a **Check your work** link, and every answer links back. Try first, then check.

**Companion files:**

- **DLLM_Interactive_Study_Guide.html:** this guide as an offline web page with live simulators for most activities (open it in any browser, no internet needed).
- examples/: the Python programs, the Little Man Computer program and the Prolog file used in the activities, with captured outputs.
- DLLM_Final_Test_Bank.docx: exam-style questions first, answer key after.
- DLLM_Recall_Sheet.pdf and DLLM_Coverage_Map.pdf: one-page revision and, for each section, the matching questions, slides and video timestamps.
- DLLM_Final_Module_Slides.pptx and DLLM_Stage3_FinalVideoGuide.pdf: the slides and the three videos’ timestamps and scripts.

### What you will learn

**Chapter 1 • Software.** By the end, you can:

- name the main parts of a computer and what they do (§1.1);
- trace a tiny machine-level program inside the CPU (§1.2);
- describe how a program is written and translated (§1.3);
- write testable requirements and design tests with expected results (§1.4–1.5).

**Chapter 2 • Symbolic AI.** By the end, you can:

- trace a conclusion from facts and rules, in logic and in Prolog (§2.1–2.3);
- identify missing evidence (§2.2–2.3);
- follow a search (§2.4) and check a plan (§2.5);
- explain what a rule-based system, from expert systems to ELIZA, can and cannot establish (§2.6–2.8).

**Learning route:** read Chapter 1, then Chapter 2.

Section numbers (§1.1–§2.8), activity labels (A–F, Labs 1–4) and question IDs (TF, MC, OE) are the same in every DLLM resource. You can move between the guide, slides, videos and test bank without losing your place.

### Contents

<!--toc-->

<!--page-->

# Chapter 1 • Software

## 1.1 Hardware and software

**Hardware** is the physical equipment of a computer: the parts you could touch.

**Software** is the programs, and the data they use, that tell the hardware what to do. Every task you do on a computer needs both.

![Illustration of the main hardware parts: the processor (CPU) carries out instructions, main memory (RAM) holds running programs and their data, and storage keeps files when the power is off.](../assets/photos/hardware-parts.png)

| Part | What it does | Remember |
|---|---|---|
| Processor (CPU) | Carries out program instructions, billions of times per second. | Speed is given in gigahertz (GHz); a multi-core CPU has several processing units on one chip. |
| Main memory (RAM) | Holds the programs that are running and the data they are using right now. | Fast but **volatile**: its contents are lost when the power goes off. |
| Storage (SSD or hard drive) | Keeps programs and files permanently. | **Non-volatile** and much larger than RAM, but slower. |
| Input and output devices | Input devices (keyboard, touchscreen, microphone) send data in; output devices (screen, speaker, printer) present results. | A touchscreen is both. |

Software comes in two main kinds:

- **System software** runs the computer itself.
- **Application software** does a task for its user: a browser, a game, or Mina’s study-space adviser.

The **operating system** (OS) is the main system software. Windows, macOS, Android and Linux are examples. The OS:

- shares the CPU between programs;
- manages memory;
- organises files in storage;
- controls devices through small programs called **device drivers**;
- provides the user interface and user accounts.

**Utility programs**, such as backup or antivirus tools, are also system software: they help to maintain the computer.

![Layers: the adviser (application software) uses operating-system services, which run on the physical hardware.](../assets/software-layers.png)

### Lab 1 • Find the parts inside your own computer {#lab-1}

**Goal:** Connect the categories above to a real machine. **You need:** a computer with Python 3, or the settings screen of any computer or phone.

**Steps:**

1. Open a terminal (Windows: Command Prompt or PowerShell; macOS: Terminal) in the extracted source folder.
2. Type `python3 examples/my_computer.py` (Windows: `py -3 examples\my_computer.py`) and press Enter.
3. Copy the processor, RAM, storage and operating-system lines into a three-column table: part, value on your computer, hardware or software.

![Output of examples/my_computer.py on the computer used to prepare this guide (captured 26 November 2026). Your values will differ.](../assets/screens/lab1-my-computer.png)

**Predict first:** before running, guess which is larger on your computer, RAM or storage, and by roughly how much.

**Reflect:** (a) Why does a computer need both RAM and storage? (b) Which line describes system software? (c) The program you ran is application software. What did it need from the operating system to find your RAM size?

**No computer?** Use a phone: Settings → About phone (Android) or Settings → General → About (iPhone) shows the processor or model, storage and system version. On Windows, Settings → System → About; on a Mac, Apple menu → About This Mac.

**Check your work:** [Answer to Lab 1](#ans-lab-1)

## 1.2 Inputs, processing and outputs

- An **input** is information supplied to a program.
- **Processing** is what the program does with it.
- An **output** is the result it gives back.

![Input, process and output for Mina’s request: her need and the unknown status go in, the program compares them with the rule, and a question comes out. Storage keeps room facts for later.](../assets/ipo-mina.png)

**Worked example:** Mina asks for quiet. The room’s status is unknown. The inputs are her need and the available room information. Processing checks what is known against the recommendation rule. The output is a question: “Is the room open?” A useful output need not be a recommendation.

**Quick check:** A weather app receives a temperature and displays “Below freezing.” Which is the input, which is the processing, and which is the output? **Check your work:** [Answer to the §1.2 quick check](#ans-q12)

### Where processing happens: inside the CPU

A program is stored in memory as a list of **instructions**, next to the data it works on. This **stored-program** idea is used by almost every computer.

Inside the CPU:

- the **control unit** directs each step;
- the **arithmetic logic unit** (ALU) does calculations and comparisons;
- **registers** are tiny, very fast storage places.

Two registers matter here:

- the **program counter** holds the memory address of the next instruction;
- the **accumulator** holds the value currently being worked on.

The CPU repeats the **fetch–decode–execute cycle**:

1. **Fetch:** copy the instruction at the address in the program counter from memory, then add 1 to the program counter.
2. **Decode:** the control unit works out what the instruction means.
3. **Execute:** carry it out, for example by adding a number with the ALU or copying a value to memory.

![The fetch–decode–execute cycle: the program counter points to the next instruction in memory; the CPU fetches it, decodes it and executes it, then repeats.](../assets/fde-cycle.png)

### Lab 2 • Watch a processor add two numbers {#lab-2}

**About the platform:** the **Little Man Computer** (LMC) is a teaching model of a CPU. It has 100 numbered memory boxes, an accumulator, a program counter, an input box and an output box.

Peter Higginson’s free LMC simulator runs in a browser with no account: [peterhigginson.co.uk/lmc](https://peterhigginson.co.uk/lmc/). Offline, use the LMC panel in DLLM_Interactive_Study_Guide.html (§1.2). It uses the same instructions and box names, with a simpler layout.

**Goal:** See the fetch–decode–execute cycle happen one instruction at a time. **You need:** a browser, and the program below (also in examples/lmc_add.txt).

~~~text
        INP          // read a number into the accumulator
        STA first    // store it in the memory box labelled first
        INP          // read a second number
        ADD first    // accumulator = second number + first number
        OUT          // copy the accumulator to the output box
        HLT          // stop
first   DAT          // one memory box for data
~~~

**Steps:**

1. Paste the program into the assembly-language box and press **SUBMIT**. The simulator translates each line into a three-digit number and loads it into memory boxes 0–6.
2. Press **STEP** (not RUN) so the program runs one instruction at a time. When it asks for input, type 7 and press Enter; for the second input type 5.
3. After each step, write down the program counter and the accumulator.

![The offline LMC panel in DLLM_Interactive_Study_Guide.html after running the program with inputs 7 and 5 (screenshot, 26 November 2026; memory boxes 20–99 cropped).](../assets/screens/lab2-lmc-guide.png)

**Predict first:** what will the output box show? Which memory box will the label first refer to?

**Observe:** (a) Which number does STA first become in memory box 1 after SUBMIT? (b) How does the program counter change at each step? **Modify:** change ADD to SUB, press SUBMIT again and enter 5 then 7. Predict the output before you run it.

**No computer?** Trace the program on paper with columns for step, program counter, instruction, accumulator, memory box 6 and output.

**Check your work:** [Answer to Lab 2](#ans-lab-2)

## 1.3 Algorithms and programs

An **algorithm** is a precise procedure for solving a specified problem. In our examples it is a finite sequence of steps that stops for every permitted input.

- A **program** carries out the steps in a language a computer can execute.
- **Pseudocode** writes the steps without exact programming syntax.

**Worked example:** For this simplified exercise, the room already meets Mina’s needs. Only its availability remains to be checked.

~~~text
IF the status is unknown: ask whether the room is open.
ELSE IF the room is closed: do not recommend it.
ELSE: offer the open room as a candidate.
~~~

![The same algorithm as a flowchart. Diamonds are decisions and boxes are actions; each input follows exactly one path.](../assets/room-status-flowchart.png)

Trace the first input, “unknown.” Only the first branch runs. This stops the program treating missing information as evidence that a room is open.

The full model in §2.6 also checks room properties. Here is the same algorithm as a real Python program, examples/room_status.py:

~~~text
if status == "unknown":
    print("Is the room open?")
elif status == "closed":
    print("Do not recommend this room.")
else:
    print("Offer the open room as a candidate.")
~~~

### Programming languages and translators

A CPU can only execute **machine code**: instructions written as numbers, like the 901 and 306 you saw in Lab 2. Code written in any other language must be translated first.

- **Assembly language** gives each machine instruction a short name (INP, STA, ADD). An **assembler** translates it into machine code, as SUBMIT did.
- **High-level languages** such as Python are closer to English and work the same on different kinds of CPU.
- A **compiler** translates a whole high-level program into machine code before it runs.
- An **interpreter** translates and runs the program statement by statement, each time it is run. Python is usually run by an interpreter.

![Three routes from code to execution: an assembler for assembly language, a compiler that translates the whole program first, and an interpreter that translates while running.](../assets/translators.png)

**Try it:** Predict the message for each input, then run `python3 examples/room_status.py unknown`, then closed, open and maybe. Which input reveals a weakness? Finally, save a copy of the file with the colon removed after `if status == "unknown"` and run it: what happens, and does any line run? **Check your work:** [Answer to the §1.3 Try it](#ans-try13)

## 1.4 Requirements and validation

- A **requirement** describes what a program should do.
- **Validation** checks whether supplied inputs are acceptable.

An input can pass validation and still be wrong about the real world.

**Example:** “Help the student” is difficult to test. “When availability is unknown, ask for the status before recommending the room” gives a clear condition and a result you can observe.

Validation protects the program from inputs it was not designed for. If one room is marked both open and closed, our adviser rejects the conflicting input. The “maybe” input in §1.3 shows the risk: a program should reject an unexpected status instead of treating it as “open”.

![Left: a vague requirement becomes testable once it states a condition and a result you can see. Right: validation accepts the three expected status words and rejects anything else.](../assets/requirement-validation.png)

### Activity A • Write a testable instruction {#act-a}

**Goal:** Turn a vague wish into a requirement and test it against a real program. **You need:** paper or a text editor; Python 3 for step 3.

**Steps:**

1. Rewrite “be helpful” as one IF–THEN requirement for a room that is known to be closed.
2. Underline the input condition once and the expected output twice.
3. Run `python3 examples/study_space_adviser.py quiet power closed_A quiet_A power_A` and compare the message with your expected output.

![Output of the adviser for a room known to be closed (captured 26 November 2026).](../assets/screens/actA-adviser-closed.png)

**Reflect:** Could a classmate tell, just by reading your requirement, whether the program met it? **No computer?** Use the captured output above for step 3.

**Check your work:** [Answer to Activity A](#ans-act-a)

## 1.5 Testing, errors and updates

A **test case** pairs inputs with an expected result. Write the expectation from the requirement before running the program, then compare it with the **actual result**.

Good test plans use three kinds of test data:

- **normal** data that the program should accept;
- **boundary** data at the edges of what is allowed;
- **invalid** (erroneous) data that it should reject.

A **regression test** repeats an earlier check after a change, to catch a fault that returns.

| Case | Input | Expected result in this model |
|---|---|---|
| Normal | Suitable room, known open | Offer a candidate. |
| Missing | Suitable room, status unknown | Ask whether it is open. |
| Invalid | Both open and closed | Reject the inconsistent status. |
| Update | Previously open, now closed | Recompute; remove the old recommendation. |

Faults come in three kinds:

- A **syntax error** breaks the rules of the language, so the program will not start (the missing colon in §1.3).
- A **runtime error** stops a program while it runs, for example when it tries to open a file that does not exist.
- A **logic error** lets the program run but gives the wrong result, like treating “maybe” as open.

Logic errors are only found by comparing actual results with expected ones.

![Three kinds of error, each with a tiny example and what you actually see. The real Python messages were captured on 27 November 2026.](../assets/error-types.png)

### Activity B • Catch a stale result {#act-b}

**Goal:** Test a change of input, not just a single state. **You need:** Python 3, or the captured output below.

**Steps:**

1. Write the expected message for yesterday’s case (Room A open) and for today’s (Room A closed) before running anything.
2. Run `python3 examples/study_space_adviser.py quiet power open_A quiet_A power_A`, then the same command with closed_A in place of open_A.
3. Record expected and actual results side by side. Would a program that stored yesterday’s answer pass step 2?

![Two runs of the adviser: yesterday’s inputs (open) and today’s (closed). Each run starts from the current facts (captured 26 November 2026).](../assets/screens/actB-update.png)

**Reflect:** Why might a single successful test with an open room miss a stale-result fault? **Check your work:** [Answer to Activity B](#ans-act-b)

### Worked example • A passing test can miss a bug {#we-boundary}

A booking form accepts a whole number of seats from 1 to 4 inclusive. The requirement is precise: 1, 2, 3 and 4 are accepted; every other integer is rejected. Here we study integers only; text-input validation is a separate test.

The buggy condition is **0 ≤ seats ≤ 4**. Testing 2 seats passes, but that one test does not check the lower boundary. A **boundary** is an edge where the required behaviour changes.

| Seats | Expected | Buggy result | Meaning |
|---|---|---|---|
| 0 | Reject | Accept | Lower-bound bug revealed. |
| 1 | Accept | Accept | First permitted value. |
| 4 | Accept | Accept | Last permitted value. |
| 5 | Reject | Reject | Just above the allowed range. |

- **Testing** compares expected and actual behaviour.
- **Debugging** finds and fixes the cause: here, change 0 to 1 in the lower-bound check.
- **Regression testing** repeats these cases after the repair. It checks that the failure is fixed and that previously correct cases still work.

Passing these tests supports confidence for these cases. It does not prove that every possible behaviour of the program is correct.

**Run it:** `python3 examples/seat_check.py` runs the four tests against the buggy code and prints one FAIL line. Open the file, change `0 <= seats` to `1 <= seats` in accept(), save and run it again: all four tests should pass.

![examples/seat_check.py before the repair: the boundary test at 0 fails (captured 26 November 2026).](../assets/screens/seat-check.png)

**Try it:** A revised rule allows 2–6 seats inclusive. Write four boundary inputs and expected outcomes, then edit seat_check.py to check your answer. **Check your work:** [Answer to the §1.5 Try it](#ans-try15)

### Chapter 1 quick check {#qc-1}

1. Is a room-booking app hardware, system software or application software? Why?
2. A laptop has 16 GB of RAM and 512 GB of storage. Why does it need both, and what happens to unsaved work in RAM when the battery dies?
3. What does the program counter hold, and what happens to it during a fetch?
4. Give one difference between a compiler and an interpreter.
5. What is the difference between a requirement and a test case?
6. A program passes an open-room test. Does that establish correct handling of unknown status?

**Check your work:** [Answers to the Chapter 1 quick check](#ans-ch1)

<!--page-->

# Chapter 2 • Symbolic AI

## 2.1 Symbols, facts and predicates

**Symbolic AI** represents knowledge explicitly, then solves problems with operations such as applying rules or searching.

- A **symbol** names something in the model.
- A **fact** is a statement accepted for this case.
- A **rule** says what may follow if its conditions hold.
- A **knowledge base** stores the represented knowledge.

A **predicate** names a property or relationship. Its argument positions have meanings.

In Enrolled(person, course), Enrolled(Mina, AI101) says Mina is enrolled in AI101. Swapping the arguments changes the claim. A **variable**, such as x, is a placeholder.

![Mina is enrolled in AI101; AI101 is taught in Room2.](../assets/knowledge-relations.png)

**Worked example:** Fact: Enrolled(Mina, AI101). Rule: IF Enrolled(x, AI101), THEN CanReadNotes(x). Substitute Mina for x. The condition now matches the fact, so the rule supports CanReadNotes(Mina). It says nothing about whether Mina teaches the course.

**Recall test:** Is Enrolled(Mina, AI101) a rule? Explain in one sentence. **Check your work:** [Answer to the §2.1 recall test](#ans-rec21)

### Facts and rules in Prolog

**Prolog** is a programming language built on facts, rules and questions.

- Names of things start with a lower-case letter; variables start with a capital letter.
- A fact ends with a full stop: `enrolled(mina, ai101).`
- A rule is written conclusion first. Read `:-` as “if” and a comma as “and”: `can_read_notes(X) :- enrolled(X, ai101).`
- You then ask a **query**, and Prolog searches its facts and rules for an answer.

![How to read the parts of a Prolog fact, rule and query.](../assets/prolog-anatomy.png)

### Lab 3 • Ask a Prolog knowledge base {#lab-3}

**About the platform:** **SWISH** is a free web version of SWI-Prolog provided by the SWI-Prolog project: [swish.swi-prolog.org](https://swish.swi-prolog.org/). Running a program needs no account; signing in is only for saving. If the site is unavailable, use the expected results in the answer section to check your predictions.

**Goal:** Use a real reasoning system and explain each answer it gives. **You need:** a browser and examples/room_rules.pl.

![Where to type in SWISH (layout sketch): the program goes in the left pane, the query in the bottom-right box, and answers appear above it.](../assets/swish-layout.png)

**Steps:**

1. Open SWISH and choose **Program**. Paste the whole of examples/room_rules.pl into the left pane.
2. Type the first query below into the query box at the bottom right, including the final full stop, and press **Run!**. If an answer has a variable, press **Next** to ask for another answer.
3. Before each query, write your prediction: true, false, or the value of the variable.

~~~text
enrolled(mina, ai101).
enrolled(ai101, mina).
can_read_notes(Who).
can_read_notes(sam).
recommend(mina, Room).
open(room_b).
~~~

**Reflect:** (a) Why does the second query fail? (b) Prolog answers false to open(room_b). Does that mean Room B is known to be closed? (c) To answer recommend(mina, Room), Prolog starts from the goal and looks for rules that could prove it. Which method from §2.3 is that?

**Check your work:** [Answer to Lab 3](#ans-lab-3)

## 2.2 Logic and IF–THEN rules

- **AND** requires both inputs.
- Inclusive **OR** requires at least one, including both.
- **NOT** reverses a known Boolean truth value.

An implication, “IF A THEN B,” lets you infer B when A is established. B alone does not establish A.

| A | B | A AND B | A OR B | NOT A |
|---|---|---|---|---|
| True | True | True | True | False |
| True | False | False | True | False |
| False | True | False | True | True |
| False | False | False | False | True |

**Worked example:** IF student THEN library access. Mina has access. Does that prove she is a student? No: a visitor might also have access. But if you know Mina is a student, the rule supports access.

![Every student is inside the set of people with access, but not everyone with access is a student.](../assets/implication-sets.png)

**Common exam mistake:** An absent fact and a false fact differ. If the file does not say “open,” this adviser cannot conclude “closed.” The truth table above describes known True/False values; missing information describes what the adviser knows.

### Activity C • Read a rule in the correct direction {#act-c}

**Goal:** Apply a rule without reversing it. **You need:** the truth-table simulator in DLLM_Interactive_Study_Guide.html (§2.2), or paper.

**Steps:**

1. Write the rule “ticket AND gate open → may enter.”
2. In the simulator, let A stand for ticket and B for gate open. Set A and B for each case and read the A AND B line: (a) ticket and gate open; (b) ticket only. On paper, use the AND column of the table.
3. Now suppose you only know (c) that someone may enter. Record what is supported and what remains unknown in each case.
4. Run `python3 examples/truth_table.py`. Its last column shows IF A THEN B. In which single row is the implication false?

![The truth-table simulator in DLLM_Interactive_Study_Guide.html (screenshot, 26 November 2026).](../assets/screens/actC-truth.png)

**Reflect:** Could a staff pass also permit entry? What does that tell you about case (c)? **Check your work:** [Answer to Activity C](#ans-act-c)

## 2.3 Forward and backward chaining

Use this small model of a quiet-room type:

- **quiet**: Mina wants quiet;
- **solo**: she studies alone;
- **open**: the room is known open;
- **suitable**: her needs fit the assumed room type;
- **recommend**: the rules support a candidate.

~~~text
R1: quiet AND solo → suitable
R2: suitable AND open → recommend
~~~

**Forward chaining** starts with facts. Begin with quiet, solo and open:

1. Both R1 conditions hold: add suitable.
2. R2 now has suitable and open: add recommend.
3. No rule adds a new fact: stop.

Keep the input facts, and do not add a conclusion that is already present. R1 and R2 are labels, not priorities.

![Forward reasoning: the first rule adds suitable; the second uses it with open.](../assets/forward-chain.png)

**Backward chaining** starts with a goal and looks for support:

1. To support recommend, R2 needs suitable and open.
2. To support suitable, R1 needs quiet and solo.
3. Check the three input facts.

It never grants the goal just because we want it. Prolog (Lab 3) answers queries this way. In larger searches, keep track of goals already being explored to avoid going round in circles.

![Backward reasoning: the goal recommend needs R2, R2 needs suitable and open, and suitable needs R1’s two input facts.](../assets/backward-chain.png)

### Activity D • Be the inference engine {#act-d}

**Goal:** Identify the first unsupported step. **You need:** the forward-chaining simulator in DLLM_Interactive_Study_Guide.html (§2.3), or paper with R1 and R2 copied.

**Steps:**

1. Predict, for each case, which new facts will be added and in what order: A: quiet, solo, open; B: quiet, solo; C: solo, open.
2. In the simulator, set each fact to given or unknown for case A and press **Forward chaining**. Note each rule that fires and the fact it adds. Repeat for B and C, starting fresh each time.
3. Compare your predictions with the simulator’s trace.

![The forward-chaining simulator part-way through a case (screenshot, 26 November 2026).](../assets/screens/actD-chain.png)

**Reflect:** What should the adviser ask in case B? **Transfer:** R3 says group AND group_room_open → recommend_group_room. With only group, what is missing?

**Check your work:** [Answer to Activity D](#ans-act-d)

## 2.4 Search: visited order versus solution path

- A **state** is a situation.
- An **action** moves between states.
- A **goal** is what you want to reach.
- The **frontier** holds states waiting to be explored.

Two ways to choose the next state:

- Breadth-first search (**BFS**) uses a queue: the first state added is the first removed.
- Depth-first search (**DFS**) follows one branch deeply, using a stack or recursion.

![Directed graph: S leads to A and B; A leads to G; B leads to C; C leads to G.](../assets/state-search.png)

**Worked BFS:** Start at S. Choose A before B, mark states when queued, and check for the goal on removal. Record a parent the first time a state is discovered.

| Remove | Queue after removal and expansion | What changed? |
|---|---|---|
| S | A, B | Both have parent S. |
| A | B, G | G has parent A. |
| B | G, C | C has parent B. |
| G | Stop | Follow parents back to S. |

**Result:** the removal order is S, A, B, G, but the path is S → A → G. There is no edge A → B, so the removal order is not a path. DFS choosing B first can find S → B → C → G instead.

BFS gives a fewest-action path here. When every action costs the same, that is also a least-cost path. It need not be the fastest route when travel times differ.

- BFS and DFS are **uninformed**: they ignore how close a state seems to the goal.
- **Informed** (heuristic) searches, such as A* search, use an estimate of the remaining distance to choose which state to explore next.

**Run it:** `python3 examples/search_demo.py` prints the BFS frontier after every removal; add `dfs` for depth-first search.

![examples/search_demo.py running breadth-first search (captured 26 November 2026).](../assets/screens/search-bfs.png)

**Try it:** (a) If the two edges on the A route take ten minutes each and the three edges on the B route take one minute each, which route is faster? (b) Open search_demo.py, change `"B": ["C"]` to `"B": ["C", "G"]`, and predict the BFS and DFS paths before running both. **Check your work:** [Answer to the §2.4 Try it](#ans-try24)

## 2.5 Planning: can the next action run?

- A **plan** is an ordered sequence of actions.
- A **precondition** must hold before an action can run.
- An **effect** changes the state.

In our example, a fact that an action does not change stays as it was.

| Action | Must already hold | Change |
|---|---|---|
| Walk to desk | At entrance; desk free | Add at desk; remove at entrance. |
| Plug in | At desk; socket working | Add laptop plugged. |

![Starting at the entrance, walk to the desk before plugging in the laptop.](../assets/action-plan.png)

**Worked example:** Start with at entrance, desk free, socket working. Walk is allowed; now at desk holds and at entrance no longer holds. The socket fact remains. Plug is now allowed, so laptop plugged follows. Reversing the order fails: at desk is missing at the start.

### Activity E • Remove one precondition {#act-e}

**Goal:** Identify precisely where a plan fails. **You need:** Python 3 and examples/plan_checker.py, or paper with both actions copied.

**Steps:**

1. Predict what happens if the starting state lacks socket working and the plan is Walk, then Plug. After each step, list the facts that hold.
2. Run `python3 examples/plan_checker.py --without socket_working walk plug`.
3. Then run `python3 examples/plan_checker.py plug walk`. Which precondition does the checker report as missing?

![examples/plan_checker.py without socket_working (captured 26 November 2026).](../assets/screens/actE-plan.png)

**Reflect:** Does being at the desk establish that its socket works? **Check your work:** [Answer to Activity E](#ans-act-e)

## 2.6 An expert system checks Room A

An **expert system** applies represented domain knowledge to a case. It has four parts:

- the **knowledge base** stores general rules;
- **working memory** holds the current case facts and derived facts;
- the **inference engine** matches rules and adds conclusions;
- the **interface** collects inputs and presents the result.

![General rules and current facts feed the inference engine, which produces a conclusion and explanation.](../assets/expert-system.png)

**In the real world:** MYCIN, built at Stanford University in the 1970s, used about 600 IF–THEN rules to identify bacteria causing blood infections and to suggest antibiotics. It could explain which rules it had used. In tests its advice compared well with specialists, but it was not used in routine hospital care.

Strengths and limits of expert systems:

- They work well in narrow, stable domains whose rules experts can state.
- Collecting those rules is slow: the **knowledge-acquisition bottleneck**.
- They cannot reason about cases their rules do not cover.

Now drop the quiet-room assumption from §2.3. Distinguish Mina’s needs, quiet and power, from room properties, open_A, quiet_A and power_A. The suffix A refers to Room A.

~~~text
R4: quiet AND power → needs_quiet_power
R5: needs_quiet_power AND open_A AND quiet_A AND power_A → recommend_A
~~~

**Worked trace:** With all five inputs, R4 adds needs_quiet_power. R5 then has all its conditions and adds recommend_A. Remove quiet_A and start fresh. R4 still fires, but R5 cannot. A learner wanting quiet does not prove a room is quiet.

### Activity F • Predict before running {#act-f}

**Goal:** Explain a changed result. **You need:** the adviser simulator in DLLM_Interactive_Study_Guide.html (§2.6) or examples/study_space_adviser.py.

**Steps:**

1. Predict the last rule that fires and the message for three cases: the full case (all five inputs); the full case without open_A; and the full case with both open_A and closed_A.
2. Set Mina’s needs, Room A’s properties and its status in the simulator (or run `python3 examples/study_space_adviser.py` followed by the input names) and record the result of each case.
3. Explain any difference between your prediction and the result.

![The expert-system simulator for the case missing open_A (screenshot, 26 November 2026).](../assets/screens/actF-adviser.png)

**Reflect:** Why reject contradictory status instead of choosing one? **Check your work:** [Answer to Activity F](#ans-act-f)

## 2.7 What an explanation can and cannot show

A **reasoning trace** names the facts and rules supporting a conclusion. That makes a recommendation inspectable.

The trace cannot check whether a room is really open, or whether the rules cover every learner’s needs. A supported candidate is not a booking.

![A reasoning trace lists the facts and rules behind recommend_A, but it cannot check the real world. When an input changes, recompute.](../assets/explanation-trace.png)

**Worked example:** Yesterday’s open_A produced recommend_A. Today, remove open_A, add closed_A, and recompute from the current inputs. R4 may still fire, but R5 lacks open_A. Keeping yesterday’s recommendation would be a software fault (§1.5).

A **learned model** fits its behaviour from data. A symbolic rule states an explicit condition.

The two can cooperate: a model estimates noise from a microphone, then explicit rules check room constraints. The estimate can be uncertain.

A useful improvement: show when a room fact was last checked, and ask for confirmation if it is old.

## 2.8 ELIZA: conversation from pattern rules

In 1966 Joseph Weizenbaum at MIT wrote **ELIZA**, one of the first chatbots. Its best-known script, DOCTOR, imitated a therapist who turns statements back into questions.

ELIZA is symbolic. For each sentence it:

1. looks for a **keyword pattern**;
2. picks the matching reply template;
3. swaps pronouns (“my” becomes “your”) before echoing words back.

If nothing matches, it gives a general reply such as “Please go on.”

ELIZA has no model of meaning, yet many users felt it understood them. This tendency to read understanding into a program is now called the **ELIZA effect**.

Modern chatbots learn their behaviour from huge amounts of text instead of hand-written patterns. That makes them far more fluent, but much harder to explain rule by rule (§2.7).

~~~text
Pattern: I need (something)   →  Reply: Why do you need (something)?
Pattern: I am (something)     →  Reply: How long have you been (something)?
No pattern matches            →  Reply: Please go on.
~~~

![ELIZA’s four steps: match a pattern, capture the rest of the sentence, swap pronouns, fill a reply template. With no match it uses a stock reply.](../assets/eliza-pipeline.png)

### Lab 4 • Find the limits of ELIZA {#lab-4}

**About the platform:** a free JavaScript version of ELIZA (written by Michael Wallace and enhanced by George Dunlop) runs at [web.njit.edu/~ronkowit/eliza.html](https://web.njit.edu/~ronkowit/eliza.html), with no account.

Offline, use the ELIZA panel in DLLM_Interactive_Study_Guide.html (§2.8) or `python3 examples/eliza_mini.py`. Both use the four rules in examples/eliza_mini.py, so their replies are fully predictable.

**Goal:** Explain a chatbot’s replies in terms of rules, not understanding. **You need:** a browser or Python 3.

**Steps:**

1. In the offline panel or eliza_mini.py, predict ELIZA’s reply to each sentence, then type it: “I need a quiet room”; “I am tired because of exams”; “My mother says I work too hard”; “The library is busy.”
2. The second sentence contains both “I am” and “because”. Which rule won, and why?
3. Find a sentence that makes the mini ELIZA reply with broken grammar or nonsense. Explain which rule fired.
4. Spend two minutes with the online ELIZA. Write down one reply that seems understanding and one that gives the trick away.

![The offline ELIZA panel in DLLM_Interactive_Study_Guide.html (screenshot, 26 November 2026).](../assets/screens/lab4-eliza.png)

**Reflect:** Does an appropriate reply prove that a program understands? **Check your work:** [Answer to Lab 4](#ans-lab-4)

<!--page-->

### Chapter 2 quick check {#qc-2}

1. What does Enrolled(Mina, AI101) mean? What would swapping the arguments change?
2. With quiet and solo but no open, what does R1 add? What blocks R2?
3. Why is S, A, B, G not a valid path in the graph in §2.4?
4. Why can R4 fire without quiet_A while R5 cannot?
5. Can a correct trace establish that a room’s status is current?
6. In Prolog, a query about a fact that is not in the program returns false. What does false mean there?
7. Give one reason why ELIZA’s replies do not show understanding.

**Check your work:** [Answers to the Chapter 2 quick check](#ans-ch2)

## Recall sheet and glossary

Cover the right column. Explain each distinction out loud, then give an example.

| Prompt | What a complete short answer says |
|---|---|
| Hardware / software | Physical equipment / programs and supporting instructions or data. |
| CPU / RAM / storage | Executes instructions / holds running programs and data, volatile / keeps files, non-volatile. |
| System / application software | Runs the computer (OS, drivers, utilities) / performs a user task. |
| Input / process / output | Given data / operations on it / resulting message or action. |
| Fetch–decode–execute | Copy the next instruction (program counter + 1) / work out its meaning / carry it out. |
| Program counter / accumulator | Address of the next instruction / value being worked on. |
| Algorithm / program | Plan of steps / implementation in a programming language. |
| Machine code / assembly / high-level | Numbers the CPU runs / named instructions / English-like and portable. |
| Compiler / interpreter / assembler | Translate whole program first / translate while running / assembly to machine code. |
| Requirement / test | Desired behaviour / specific input and expected result. |
| Normal / boundary / invalid data | Should be accepted / at the edge of the range / should be rejected. |
| Syntax / runtime / logic error | Will not start / stops while running / runs but gives a wrong result. |
| Testing / debugging | Compare outputs with expectations / locate and repair the cause of a fault. |
| Validation / regression test | Check that an input is acceptable / repeat earlier tests after a change. |
| Fact / rule | Statement about a case / condition that supports a conclusion. |
| Predicate / argument / variable | Property or relation / the entity in a defined position / a placeholder such as x. |
| Prolog false | Cannot be proved from the program (closed world), not “known false”. |
| AND / inclusive OR | All conditions / at least one condition. |
| IF A THEN B | A supports B; B alone does not establish A. |
| Unknown / false | Not established / known not to hold. State the model’s policy. |
| Forward / backward | Start with facts and add conclusions / start with a goal and seek support. |
| BFS / DFS | Queue, shallow states first / pursue one branch deeply. |
| Uninformed / informed search | Ignores distance to goal / uses a heuristic estimate (e.g. A*). |
| Search order / path | States examined / connected steps from start to goal. |
| Precondition / effect | Needed before an action / changed by the action. |
| Rule base / working memory / engine | General rules / case facts / procedure applying rules. |
| Trace / reality | Explains support inside the model / still check input accuracy. |
| Symbolic AI / learned model | Explicit knowledge and rules / behaviour fitted from data. |
| ELIZA effect | Reading understanding into a program that only matches patterns. |

**Answer patterns:** Definition: name the term and its distinguishing feature. Rule trace: list inputs → name the rule → give the new fact → state what is blocked. Test: input → expected result → reason. Search: write the queue and path separately. CPU trace: step → program counter → instruction → accumulator.

<!--page-->

## Answers and feedback {#answers}

Use this section after you have tried a task. Each answer explains why, and links back to its task. A different wording earns credit when its reasoning is valid.

### Lab 1 • Parts of your own computer {#ans-lab-1}

Sample result from the computer used to prepare this guide: an Intel Xeon processor with 2 logical processors, 7.8 GiB of RAM and 252 GiB of storage, running Linux. Your values will differ. (a) Storage is usually many times larger than RAM. RAM is fast but volatile and holds only what is running now; storage is slower and cheaper per gigabyte and keeps files when the power is off, so a computer needs both. (b) The operating-system line describes system software. (c) The program asked the operating system for the information (on Linux by reading a system file; on Windows through an operating-system function); applications reach hardware through the OS. [Back to Lab 1](#lab-1)

### Quick check • §1.2 {#ans-q12}

The temperature is the input; comparing it with the freezing threshold is processing; the displayed message is the output. [Back to §1.2](#s1-2)

### Lab 2 • Little Man Computer {#ans-lab-2}

With inputs 7 and 5 the output is **12**. The label first refers to memory box 6, the box after the six instructions, so STA first becomes **306** (3 means store, 06 is the address). Program counter and accumulator after each step: INP: 1, 7; STA: 2, 7 (box 6 now holds 7); INP: 3, 5; ADD: 4, 12; OUT: 5, 12 (output shows 12); HLT: the program stops. Each step is one fetch–decode–execute cycle: the program counter rises by 1 on every fetch. With SUB and inputs 5 then 7, the output is **2**: the accumulator holds the second number, 7, and SUB takes away the stored first number, 5. Order matters. [Back to Lab 2](#lab-2)

### Try it • §1.3 {#ans-try13}

unknown → “Is the room open?”; closed → “Do not recommend this room.”; open → “Offer the open room as a candidate.” The weakness is **maybe**: it falls through to the ELSE branch and the program offers the room, a logic error. Validation (§1.4) should reject unexpected status words. Without the colon, Python reports `SyntaxError: expected ':'` and **no line runs**, not even the lines before the mistake, because Python checks the whole file before executing it.

![Real output of room_status.py for unknown, closed and maybe (27 November 2026).](../assets/screens/room-status.png)

[Back to §1.3](#s1-3)

### Activity A • Write a testable instruction {#ans-act-a}

Example requirement: “If the room is known closed, do not recommend it and tell the learner it is closed.” The input condition is “known closed”; the expected output is “no recommendation, plus a closed-status message.” The adviser printed “Room A is known closed; these rules do not support recommending it,” which meets the requirement. A classmate can judge this because the condition and the observable result are both stated. [Back to Activity A](#act-a)

### Activity B • Catch a stale result {#ans-act-b}

Expected: yesterday, Room A supported; today, Room A known closed and not recommended. The adviser recomputes from the current facts on each run, so the second run prints the closed message. A program that saved yesterday’s recommendation would still show Room A: expected and actual would differ, and the test would fail. A single successful test checks one state; the update test checks a **transition**, which is where stale results hide. [Back to Activity B](#act-b)

### Try it • §1.5 {#ans-try15}

1 rejects, 2 accepts, 6 accepts, 7 rejects. Also test a middle value such as 4. In seat_check.py, change the condition to `2 <= seats <= 6` and the test list to these values; after the change, run every test again (a regression check). [Back to the worked example](#we-boundary)

### Chapter 1 quick check {#ans-ch1}

1. Application software: it performs a task for its user. 2. RAM holds the programs and data in use and is fast; storage keeps files permanently and is larger. RAM is volatile, so unsaved work is lost when power fails. 3. The address of the next instruction; during a fetch the instruction at that address is copied and the program counter increases by 1. 4. A compiler translates the whole program before it runs; an interpreter translates and runs it statement by statement. 5. A requirement states the desired behaviour; a test case supplies specific inputs and an expected result to check it. 6. No. Run a separate unknown-status case with an independently predicted answer. [Back to the quick check](#qc-1)

### Recall test • §2.1 {#ans-rec21}

No. Enrolled(Mina, AI101) is a fact: it states one case. A rule has a condition and a conclusion, such as IF Enrolled(x, AI101) THEN CanReadNotes(x), and can apply to many students. [Back to §2.1](#s2-1)

### Lab 3 • Prolog knowledge base {#ans-lab-3}

Results (checked with examples/room_rules.pl): enrolled(mina, ai101) → **true**. enrolled(ai101, mina) → **false**. can_read_notes(Who) → **Who = mina**, then Next gives **Who = lee**. can_read_notes(sam) → **false** (Sam is enrolled in bio200). recommend(mina, Room) → **Room = room_a**. open(room_b) → **false**. (a) The argument order is person, course; no fact has a course first. (b) No. Prolog uses the **closed-world assumption**: false means “cannot be proved from this program”, not “known to be false”. Our adviser makes the opposite policy choice and asks when status is unknown (§2.2). (c) Backward chaining: Prolog starts from the goal, finds the recommend rule, then tries to prove suitable(mina) and open(Room). [Back to Lab 3](#lab-3)

### Activity C • Rule direction {#ans-act-c}

(a) The rule supports entry. (b) The gate condition is missing, so the rule does not support entry; nothing is proved either way. (c) “May enter” alone proves neither a ticket nor an open gate: a staff pass might be another route to the same result. The truth table’s IF A THEN B column is false in one row only: A true and B false. [Back to Activity C](#act-c)

### Activity D • Be the inference engine {#ans-act-d}

A: R1 adds suitable, then R2 adds recommend; then nothing changes. B: R1 adds suitable only; R2 lacks open, so ask “Is the room open?” C: R1 lacks quiet, so neither conclusion follows. Missing support for a recommendation does not establish its opposite. Transfer: group_room_open is missing. A rule label identifies a rule; it does not give it priority. [Back to Activity D](#act-d)

### Try it • §2.4 {#ans-try24}

(a) The B route takes 3 × 1 = 3 minutes; the A route takes 2 × 10 = 20 minutes. “Fewest edges” and “least time” are different questions. (b) BFS still removes S, A, B, G and finds S → A → G, because A’s branch is explored first and G is already queued when B is expanded. DFS now removes S, B, G and finds S → B → G, the new direct edge. [Back to §2.4](#s2-4)

### Activity E • Remove one precondition {#ans-act-e}

Walk runs: at desk is added and at entrance removed. Plug cannot run: socket working is missing, as the checker reports. The plan has not reached its goal. The missing fact does not prove the socket is broken: ask for that information. With Plug first, the checker reports that at_desk is missing. [Back to Activity E](#act-e)

### Activity F • Predict before running {#ans-act-f}

Full case: R4, then R5; Room A is supported. Without open_A: R4 only; the adviser asks whether Room A is open. Both open_A and closed_A: validation rejects the input before any rule runs. Choosing one status silently could recommend a closed room; rejecting the conflict asks for correct information. [Back to Activity F](#act-f)

### Lab 4 • ELIZA {#ans-lab-4}

Mini ELIZA replies: “Why do you need a quiet room?”; “How long have you been tired because of exams?”; “Tell me more about your family.”; “Please go on.” In the second sentence the “I am” rule is listed before the “because” rule, and the first matching rule wins. A nonsense example: “I need you to listen” gives “Why do you need I to listen?”, because the pronoun swap turns “you” into “I” without knowing grammar. The online ELIZA has many more rules, so its replies vary, but the same giveaways appear: echoed words, and general replies when no keyword matches. An appropriate reply does not prove understanding; it shows that a pattern matched. [Back to Lab 4](#lab-4)

### Chapter 2 quick check {#ans-ch2}

1. Mina is enrolled in AI101. The first argument is the person, the second the course; swapping them changes the claim. 2. R1 adds suitable; R2 lacks open. 3. No edge connects A to B. 4. R4 uses learner needs; R5 also needs actual room properties. 5. No. The trace establishes support inside the model; the input still needs verification. 6. It cannot be proved from the program’s facts and rules (closed-world assumption); it is not a statement that the fact is known to be false. 7. It matches keywords and fills templates; it has no representation of what the words mean, as its grammatical mistakes and general replies show. [Back to the quick check](#qc-2)

<!--page-->

## References and learning resources

Access note: every link below was opened and its named section confirmed on 25–26 November 2026. Public pages normally open without an account. Course pages can move; the section and heading identify the intended reading. The printed worked examples and captured outputs are the offline fallback for every resource.

These selected resources are for clarification and practice, not extra material to memorise. All diagrams and fictional cases are carried forward from the DLLM source, prepared with AI assistance.

**Little Man Computer (Lab 2, §1.2):** Peter Higginson’s browser simulator of a simple CPU. Use it to watch the program counter and accumulator change as you STEP through a program. Free, no account; works on desktop browsers. Offline alternative: the LMC panel in the interactive guide. [peterhigginson.co.uk/lmc](https://peterhigginson.co.uk/lmc/)

**SWISH (Lab 3, §§2.1–2.3):** the SWI-Prolog project’s web environment. Paste examples/room_rules.pl, run the six queries, and explain each answer. No account needed to run code. Offline alternative: the expected results in the Lab 3 answer. [swish.swi-prolog.org](https://swish.swi-prolog.org/)

**ELIZA (Lab 4, §2.8):** a JavaScript version of Weizenbaum’s 1966 chatbot hosted at NJIT. Try to make it reveal that it only matches patterns. No account. Offline alternative: examples/eliza_mini.py or the interactive guide’s ELIZA panel. [web.njit.edu/~ronkowit/eliza.html](https://web.njit.edu/~ronkowit/eliza.html)

**Software:** Harvard CS50x 2025, Lecture 0 notes, “Algorithms” and “Pseudocode.” Use the examples to distinguish a plan from its implementation; write your own three-line room-status algorithm. The longer notes go beyond this module. Offline alternative: §1.3. [cs50.harvard.edu/x/2025/notes/0](https://cs50.harvard.edu/x/2025/notes/0/)

**Rules and logic:** UC Berkeley CS188 online textbook, §10.3 “Propositional Logic” and §10.6 “Forward Chaining.” Compare one truth-table row and one rule application with §§2.2–2.3. The textbook uses more formal notation. Offline alternative: Activity D. [Propositional logic](https://inst.eecs.berkeley.edu/~cs188/textbook/logic/propositional.html) and [Forward chaining](https://inst.eecs.berkeley.edu/~cs188/textbook/logic/forward.html)

**Search:** UC Berkeley CS188 online textbook, §1.3 “Uninformed Search” (§1.3.1 DFS, §1.3.2 BFS). Identify the frontier rule for BFS and DFS, then explain the two paths in §2.4. Skip the complexity analysis. Offline alternative: the printed queue trace and examples/search_demo.py. [Uninformed search](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html)

**Planning:** Poole and Mackworth, Artificial Intelligence: Foundations of Computational Agents, first edition, §8.2 “Forward Planning.” Use it to check preconditions and effects in §2.5. [artint.info §8.2](https://artint.info/html1e/ArtInt_206.html)

**Expert systems:** CLIPS 6.4 User’s Guide, Chapter 1 “Just the Facts” and Chapter 2 “Following the Rules.” Our model illustrates the concepts; no CLIPS installation is needed. [CLIPS User’s Guide (PDF)](https://www.clipsrules.net/documentation/v642/ug642.pdf)

<!--page-->

## Video practice and offline alternatives

The three DLLM MP4 files are separate assignment attachments. Open them in an ordinary local media player; no account or internet connection is needed after download. DLLM_Stage3_FinalVideoGuide.pdf gives their complete scripts and actual timestamps. These are original AI-assisted teaching adaptations of the guide’s concepts. The videos cover §§1.4–2.7; §1.1–§1.3 hardware and languages, Prolog and §2.8 ELIZA are practised in this guide and the test bank only.

**Video 01 — Software and Symbolic AI, 13:15.** Watch the essential module route, then pause at the three-case inference task at 05:57; the debrief starts at 06:45. Offline: Activity D. Answer with the first missing condition, not just yes or no.

**Video 02 — Facts Rules Inference, 5:20.** Watch Jonathan’s doors for §§2.2–2.3 and §2.7. At 04:18, pause and predict which rule is blocked before the explanation at 04:26. Notice the difference between a given fact and a derived permission. The controller opening the gate is an action after inference. Offline: trace R1 and R2 in Activity D.

![Video 02 at 01:50: Rule 2 uses the derived fact verified and the reading door_powered; inference is shown step by step.](../assets/video02-example.png)

**Video 03 — Tests and Valid Plans, 3:22.** At 00:43, pause and identify an input exposing the booking-range bug. At 02:19, pause as soon as the prompt starts (the answer follows straight away) and predict whether Plug can run first. Offline: the boundary table in §1.5 and Activity E in §2.5.

![Video 03 at 01:20: expected and faulty results for 0, 1, 4 and 5 on the number line.](../assets/video03-example.png)

**Running the examples:** Python 3 only, with no additional packages. From the extracted source folder run any command shown in the activities, for example `python3 examples/study_space_adviser.py`; Windows may use `py -3`. Captured outputs are in examples/outputs/. Change current input facts and predict the next message before running; do not inject yesterday’s derived recommendation as a new input.
