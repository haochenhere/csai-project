# Software and Symbolic AI Test Bank

Team DLLM • Final learning edition 4.0 • 26 November 2026

## Instructions

40 true/false, 40 single-answer multiple-choice and 12 extended-response questions. Every question is self-contained: all rules, graphs, programs and definitions it needs are given in the question, so any item can be used on its own in a quiz or examination. Section numbers (§) show where the topic is taught in the study guide.

True/false: mark T or F; for every false statement, write a corrected version. Multiple choice: choose the one best answer. Extended responses: the marks show the expected depth; write about 100–200 words, or an equivalent labelled trace, table or diagram, and justify each step. Suggested timing: about 1 minute per true/false or multiple-choice item and 10–15 minutes per extended response.

All questions come first. The answer key, with explanations, corrections of false statements and marking schemes, starts after OE12 under the heading “Answer key”.

## Coverage

Software (§§1.1–1.5): 19 true/false, 19 multiple-choice and 5 extended responses. Symbolic AI (§§2.1–2.8): 21 true/false, 21 multiple-choice and 7 extended responses. Every guide section is tested by at least one true/false item, one multiple-choice item and four items in total; the per-section counts are in DLLM_Coverage_Map.pdf. Items 01–24 keep the topics used in the slides and videos; items 25–40 and OE09–OE12 cover hardware, the CPU, programming languages, error types, test data, Prolog, informed search, expert-system limits and ELIZA.

<!--page-->

## True or false 1 to 10

Mark T or F and correct false statements.

**TF01 · §1.1** A smartphone touchscreen is a hardware device that acts as both an input device and an output device.

**TF02 · §1.1** A room-booking app is system software because it runs on top of the operating system and uses the computer’s memory.

**TF03 · §1.2** A program’s output does not have to be a final answer: a message asking the user for missing information is also an output.

**TF04 · §1.3** A set of steps only counts as an algorithm once it has been written in a programming language such as Python.

**TF05 · §1.4** The requirement “When a room’s availability is unknown, the adviser must ask whether it is open before recommending it” is testable because it states a condition and an observable response.

**TF06 · §1.4** If a booking system’s input validation accepts the status “open” for Room A, this proves that Room A is actually open.

**TF07 · §1.5** The expected result of a test case should be decided from the requirement before the program is run, so that the actual result can be judged independently.

**TF08 · §1.5** An adviser that passes a test in which Room A is open has thereby been shown to withdraw its recommendation correctly when Room A later closes.

**TF09 · §2.1** Using the predicate Enrolled(person, course), the statements Enrolled(Mina, AI101) and Enrolled(AI101, Mina) make the same claim.

**TF10 · §2.2** If OR means inclusive OR, then A OR B is true when A is true and B is also true.

<!--page-->

## True or false 11 to 20

**TF11 · §2.2** Given the rule IF student THEN library_access and the fact that Lee has library access, it is logically valid to conclude that Lee is a student.

**TF12 · §2.3** Forward chaining begins with the known facts and repeatedly applies rules whose conditions are all satisfied, adding their conclusions until no new fact can be added.

**TF13 · §2.3** In backward chaining, the goal is assumed to be true at the start, and the rules are then used only to check that the facts do not contradict it.

**TF14 · §2.3** A rule-based adviser that treats missing facts as unknown has been told that a learner wants quiet and studies alone, but nothing about whether the room is open. It can therefore conclude that the room is closed.

**TF15 · §2.4** In the directed graph with edges S→A, S→B, A→G, B→C and C→G, breadth-first search (A before B) removes states in the order S, A, B, G. This removal order is a valid path from S to G.

**TF16 · §2.4** When every action has the same cost, a path with the fewest actions, as found by breadth-first search, is also a least-cost path.

**TF17 · §2.5** In a planning model where an action may run only when all its preconditions hold, an action with one missing precondition cannot run even if all its other preconditions hold.

**TF18 · §2.6** An expert system keeps a learner’s needs (such as quiet) separate from room properties (such as quiet_A). In this system, the fact that a learner wants quiet is enough to establish that Room A is quiet.

**TF19 · §2.6** In an expert system, the inference engine applies the general rules in the knowledge base to the case facts held in working memory.

**TF20 · §2.7** A rule trace can be logically correct even if one of the facts it used, such as “Room A is open”, was recorded yesterday and is now out of date.

<!--page-->

## True or false 21 to 30

**TF21 · §1.5** A form must accept whole numbers of seats from 1 to 4 inclusive, but its condition is 0 ≤ seats ≤ 4. A single test with seats = 2 cannot reveal this fault.

**TF22 · §1.5** When a test fails, debugging means changing the expected result in the test plan so that it matches what the program produced.

**TF23 · §2.5** The start state is at_entrance, desk_free and socket_working. The action Walk adds at_desk and removes at_entrance. In a model where facts not mentioned by an action stay unchanged, socket_working still holds after Walk.

**TF24 · §2.3** In a rule base whose rules are labelled R1 and R2, R2 always fires after R1 because its label has a larger number.

**TF25 · §1.1** If a laptop suddenly loses power, an essay that was saved to its SSD an hour earlier is lost together with the contents of RAM.

**TF26 · §1.1** A printer’s device driver is application software, because the user installs it to complete a task.

**TF27 · §1.2** During the fetch step of the fetch–decode–execute cycle, the program counter is increased by one so that it holds the address of the next instruction.

**TF28 · §1.2** Inside a CPU, the control unit performs arithmetic such as addition, while the arithmetic logic unit (ALU) decides which instruction to fetch next.

**TF29 · §1.2** On the Little Man Computer, the instruction STA 6 copies the value in memory box 6 into the accumulator.

**TF30 · §1.3** A compiler translates a whole high-level program into machine code before the program runs, whereas an interpreter translates and executes it statement by statement as it runs.

<!--page-->

## True or false 31 to 40

**TF31 · §1.3** A CPU can execute a Python program directly, without any translation, because Python is a high-level language that is close to English.

**TF32 · §1.5** A program that runs to completion without crashing but prints the wrong total contains a logic error.

**TF33 · §1.5** A field must accept whole numbers from 1 to 100 inclusive. The value 150 is an example of boundary test data for this field.

**TF34 · §2.1** In Prolog, the clause can_read_notes(X) :- enrolled(X, ai101). means “if X is enrolled in ai101, then X can read the notes”.

**TF35 · §2.1** A Prolog program contains no fact about open(room_b). The query open(room_b). returns false, which shows that room_b is known to be closed.

**TF36 · §2.3** Prolog answers a query such as recommend(mina, Room). by working backward from the goal to the rules and facts that could prove it.

**TF37 · §2.4** A* search is an uninformed search, because it always explores states in the order in which they were added to the frontier.

**TF38 · §2.6** Expert systems such as MYCIN work best in narrow domains where experts can state their knowledge as explicit rules.

**TF39 · §2.8** ELIZA (1966) produced its replies by matching keyword patterns in the user’s sentence and filling in reply templates, without representing what the words meant.

**TF40 · §2.8** If a chatbot gives a reply that sounds sympathetic and appropriate, this proves that it has understood the user’s feelings.

<!--page-->

## Multiple choice 1 to 5

Choose one answer.

**MC01 · §1.1** Which of these is application software?

A. A printer device driver

B. A spreadsheet program used to plan a budget

C. The processor’s control unit

D. The operating system’s memory manager

**MC02 · §1.1** Which job is carried out by the operating system rather than by an application program?

A. Recommending a study room to a learner

B. Checking the spelling in an essay

C. Sharing processor time and memory between the programs that are running

D. Storing the rules of a study-space adviser

**MC03 · §1.2** A learner types “I need quiet” into an adviser. The adviser compares this with the room data and displays “Is Room A open?” Which labelling is correct?

A. Input: “I need quiet”; processing: comparing it with the room data; output: “Is Room A open?”

B. Input: the room data; processing: “I need quiet”; output: the comparison

C. Input: “Is Room A open?”; processing: the room data; output: “I need quiet”

D. Input: the comparison; processing: “Is Room A open?”; output: the room data

**MC04 · §1.2** A thermostat app receives the temperature 18 °C and displays “Heating on”. Which part of this is processing?

A. The sensor sending 18 °C to the app

B. The screen showing “Heating on”

C. The user opening the app

D. The app comparing 18 °C with the target temperature

**MC05 · §1.3** A student writes three numbered steps on paper for deciding whether to recommend a room. The steps are precise and always finish, but they have not been typed into any programming language. What are they best described as?

A. A program

B. An algorithm

C. Machine code

D. A test case

<!--page-->

## Multiple choice 6 to 10

**MC06 · §1.4** Which requirement for a room adviser can be tested most directly?

A. The adviser should be helpful to students.

B. The adviser should give good recommendations.

C. When Room A is known to be closed, the adviser must not recommend it and must display that it is closed.

D. The adviser should be easy to use.

**MC07 · §1.5** Yesterday an adviser recommended Room A, which was open. Today Room A’s status is changed to closed and the adviser is run again with otherwise identical inputs. What is the correct expected result?

A. Room A is still recommended, because yesterday’s conclusion was correct.

B. The adviser asks whether Room A is open.

C. The adviser rejects the input as contradictory.

D. The recommendation for Room A is no longer given, because its support has gone.

**MC08 · §1.5** A developer fixes a bug, then re-runs a saved set of earlier test cases to check that nothing that previously worked has broken. What is this called?

A. Regression testing

B. Input validation

C. Debugging

D. Boundary analysis

**MC09 · §2.1** The predicate TaughtIn(course, room) means that a course is taught in a room. Which statement correctly reads the fact TaughtIn(AI101, Room2)?

A. Room2 teaches AI101.

B. The course AI101 is taught in Room2.

C. AI101 is a room and Room2 is a course.

D. Every course is taught in Room2.

**MC10 · §2.2** A is true and B is false. What are the values of A AND B, A OR B (inclusive) and NOT B?

A. True, true, false

B. False, false, true

C. False, true, true

D. True, false, false

<!--page-->

## Multiple choice 11 to 15

**MC11 · §2.2** The rule is IF student THEN library_access. You are told only that Lee has library access. Which conclusion is justified?

A. Lee is a student.

B. Lee is not a student.

C. Lee is a visitor.

D. Nothing follows about whether Lee is a student.

**MC12 · §2.3** R1: quiet AND solo → suitable. R2: suitable AND open → recommend. The only given facts are quiet and solo. Which facts are known when forward chaining stops?

A. quiet, solo and suitable

B. quiet, solo, suitable and recommend

C. suitable and recommend only

D. quiet and solo only

**MC13 · §2.3** R1: quiet AND solo → suitable. R2: suitable AND open → recommend. Backward chaining is asked to support the goal recommend. Which subgoals does it set first?

A. quiet and solo

B. suitable and open

C. recommend and open

D. quiet, solo and open, all at once, with no rule

**MC14 · §2.4** A directed graph has edges S→A, S→B, A→G, B→C and C→G, each with equal cost. Breadth-first search starts at S, adds A before B, marks states when they are added and tests for the goal when a state is removed. Which path does it return?

A. S → B → C → G

B. S → A → B → G

C. S → A → G

D. S → G

**MC15 · §2.4** Using the same graph (S→A, S→B, A→G, B→C, C→G), depth-first search starts at S and explores B before A. Which path does it find?

A. S → A → G

B. S → A → B → C → G

C. S → C → G

D. S → B → C → G

<!--page-->

## Multiple choice 16 to 20

**MC16 · §2.5** The action Plug requires at_desk and socket_working. The current state is at_entrance, desk_free and socket_working. Why can Plug not run yet?

A. at_desk does not hold.

B. socket_working does not hold.

C. desk_free does not hold.

D. Plug is not the goal.

**MC17 · §2.6** In a rule-based expert system, where are the facts about the current case, and the conclusions derived from them, kept?

A. In the knowledge base

B. In working memory

C. In the user interface

D. In the inference engine’s rules

**MC18 · §2.6** R5: needs_quiet_power AND open_A AND quiet_A AND power_A → recommend_A. The case facts are needs_quiet_power, open_A and power_A. Which missing fact blocks R5?

A. needs_quiet_power

B. open_A

C. quiet_A

D. power_A

**MC19 · §2.6** An adviser’s validation policy is that a room cannot be both open and closed. A user supplies both open_A and closed_A. What should the adviser do?

A. Use open_A, because it appears first

B. Use closed_A, because it is the safer choice

C. Run the rules twice and show both results

D. Reject the input as contradictory before running any rule

**MC20 · §2.7** Which design combines a learned model with symbolic rules?

A. A model estimates the noise level from a microphone; explicit rules then check that the room is quiet, open and has power.

B. A fixed list of rules is checked by hand on paper.

C. A truth table is printed for AND and OR.

D. A queue is used to run breadth-first search.

<!--page-->

## Multiple choice 21 to 25

**MC21 · §1.5** The requirement is to accept whole numbers from 1 to 4 inclusive, but the code accepts 0 to 4. Which single test input directly exposes this fault?

A. 0

B. 1

C. 3

D. 5

**MC22 · §1.5** A form’s accepted range changes to whole numbers from 2 to 6 inclusive. Which set tests both boundaries and the values just outside them?

A. 2, 3, 4, 5

B. 1, 2, 6, 7

C. 0, 4, 8, 10

D. 3, 4, 5, 6

**MC23 · §2.5** The start state is at_entrance, desk_free and socket_working. Walk adds at_desk and removes at_entrance; facts not mentioned stay unchanged. What is the state after Walk?

A. at_desk only

B. at_entrance, at_desk, desk_free and socket_working

C. at_desk, desk_free and socket_working

D. desk_free and socket_working only

**MC24 · §2.7** An adviser’s reasoning trace is logically correct, but the open_A fact it used was observed yesterday. What is the best next step before relying on the recommendation?

A. Accept it, because the trace is correct

B. Add closed_A as well, to be safe

C. Delete the trace

D. Check Room A’s current status and recompute

**MC25 · §1.1** A student is typing an essay. She saved it 20 minutes ago; then the laptop battery dies. What happens to her work?

A. Everything is lost, including the saved version, because storage is volatile.

B. Nothing is lost, because RAM keeps its contents without power.

C. The version saved to storage remains; the changes held only in RAM are lost.

D. The changes in RAM are copied to storage automatically by the CPU as the power fails.

<!--page-->

## Multiple choice 26 to 30

**MC26 · §1.1** Which of these is system software?

A. A device driver that lets the operating system control a new graphics card

B. A photo-editing program

C. A web browser used to read the news

D. A game

**MC27 · §1.2** Which sequence correctly describes one cycle of a processor?

A. Execute the instruction, then fetch it, then decode it

B. Decode the program counter, then fetch the accumulator, then execute memory

C. Fetch all instructions at once, then execute them together

D. Fetch the instruction at the address in the program counter and add 1 to the program counter; decode it; execute it

**MC28 · §1.2** An LMC program is loaded into boxes 0–6 as follows: 0 INP; 1 STA 6; 2 INP; 3 SUB 6; 4 OUT; 5 HLT; 6 DAT (data). INP reads the next input into the accumulator, STA stores the accumulator in a box, SUB subtracts a box’s value from the accumulator and OUT outputs the accumulator. The inputs are 4, then 10. What is output?

A. 14

B. 6

C. −6

D. 4

**MC29 · §1.2** In a simple processor such as the Little Man Computer, what does the accumulator hold?

A. The value currently being worked on

B. The address of the next instruction

C. The whole program

D. The list of inputs not yet read

**MC30 · §1.3** Which translator converts assembly-language instructions such as STA first into machine code?

A. A compiler

B. An interpreter

C. An assembler

D. A device driver

<!--page-->

## Multiple choice 31 to 35

**MC31 · §1.3** A company wants to give customers a ready-to-run program file, translated once into machine code, without giving them the source code. Which approach fits best?

A. Give customers the source code and an interpreter

B. Translate the program with a compiler and distribute the machine-code file

C. Write the program in pseudocode

D. Distribute the assembly language and ask customers to assemble it by hand

**MC32 · §1.5** A field must accept whole numbers from 1 to 100 inclusive. Which set contains one normal, one boundary and one invalid value, in that order?

A. 1, 50, 100

B. 0, 101, 150

C. 100, 50, −5

D. 50, 100, 150

**MC33 · §1.5** A program starts correctly, but stops with an error message when it tries to divide a total by a count of zero. What kind of error is this?

A. Syntax error

B. Logic error

C. Runtime error

D. Boundary error

**MC34 · §2.1** A Prolog program contains enrolled(mina, ai101). enrolled(lee, ai101). enrolled(sam, bio200). and can_read_notes(X) :- enrolled(X, ai101). Which answers does the query can_read_notes(Who). give, including those obtained with Next?

A. Who = mina; Who = lee

B. Who = mina only

C. Who = mina; Who = lee; Who = sam

D. false

**MC35 · §2.1** Which Prolog clause correctly states “P is suitable if P wants quiet and P studies solo”?

A. wants(P, quiet), studies(P, solo) :- suitable(P).

B. suitable(P) = wants(P, quiet) + studies(P, solo).

C. Suitable(p) :- Wants(p, Quiet) ; Studies(p, Solo).

D. suitable(P) :- wants(P, quiet), studies(P, solo).

<!--page-->

## Multiple choice 36 to 40

**MC36 · §2.1** A Prolog program contains open(room_a). but nothing about room_b. The query open(room_b). returns false. What does false mean here?

A. room_b is known to be closed.

B. open(room_b) cannot be proved from the program’s facts and rules.

C. The query has a syntax error.

D. room_b does not exist anywhere.

**MC37 · §2.4** What distinguishes A* search from breadth-first search?

A. A* uses a queue; breadth-first search uses a stack.

B. A* never finds a path; breadth-first search always does.

C. A* uses an estimate of the remaining distance to the goal to choose which state to explore next.

D. A* explores states in the order they were added, ignoring the goal.

**MC38 · §2.6** Which is a well-known limitation of rule-based expert systems such as MYCIN?

A. Collecting and writing down experts’ rules is slow, and the system cannot handle cases its rules do not cover.

B. They cannot explain which rules led to a conclusion.

C. They can only be used for arithmetic.

D. They learn new rules automatically from any data they see.

**MC39 · §2.8** A mini ELIZA tries its rules in order and uses the first that matches. Rule 1: “I need (X)” → “Why do you need X?”. Rule 2: “I am (X)” → “How long have you been X?”. Rule 3: “because” → “Is that the real reason?”. Before echoing, it swaps “my” for “your”. What does it reply to “I am worried because of my exam”?

A. Is that the real reason?

B. Why do you need worried because of my exam?

C. Please go on.

D. How long have you been worried because of your exam?

**MC40 · §2.8** Many users of ELIZA in the 1960s felt that it understood them. Which conclusion is best supported?

A. ELIZA had a detailed model of each user’s feelings.

B. People tend to read understanding into a program that only matches patterns (the ELIZA effect).

C. ELIZA learned from large amounts of text, like modern chatbots.

D. Pattern matching is enough for a program to understand language.

<!--page-->

## Extended response 1 to 4

**OE01 · §1.2–1.4 [10 marks]** An adviser checks one study room that is already known to suit the learner; only its availability is uncertain. The status may be open, closed or unknown. (a) Identify one input, one processing step and one output of the adviser. (b) Write the steps as a three-branch algorithm. (c) Write a testable requirement for the unknown case. (d) Give two test cases, each with an input and an expected result, and explain why the expected results must be written before the program is run.

**OE02 · §1.4–1.5 [10 marks]** A room adviser still displays yesterday’s recommendation for Room A after Room A has closed. (a) Design three test cases (normal, update, and contradictory input), giving the input and the expected result for each. (b) Explain why a single successful test with an open room could not reveal this fault. (c) After the fault is fixed, explain how you would check that the fix works and that nothing else has broken.

**OE03 · §2.1–2.2 [8 marks]** The predicate Enrolled(person, course) means that a person is enrolled in a course. The fact Enrolled(Mina, AI101) and the rule IF Enrolled(x, AI101) THEN CanReadNotes(x) are given. (a) Explain what each argument position means and what would change if the arguments were swapped. (b) Show the substitution and the inference that follow from the fact and the rule. (c) Suppose you are told only that CanReadNotes(Lee) holds. Can you conclude that Lee is enrolled in AI101? Justify your answer.

**OE04 · §2.3 [10 marks]** R1: quiet AND solo → suitable. R2: suitable AND open → recommend. (a) Starting from the facts quiet, solo and open, trace forward chaining step by step, naming each rule as it fires and stating when the process stops. (b) Trace backward chaining for the goal recommend with the same facts. (c) Start again with only quiet and solo. State what each method concludes and what the adviser should ask.

<!--page-->

## Extended response 5 to 8

**OE05 · §2.4–2.5 [12 marks]** A directed graph has edges S→A, S→B, A→G, B→C and C→G, each of equal cost. (a) Trace breadth-first search from S to G, adding A before B, marking states when they are added and testing for the goal when a state is removed. Show the queue after each removal, the removal order and the path. (b) Compare this with depth-first search that explores B first. (c) Explain the difference between the removal order and the solution path. (d) In a separate planning problem, Plug requires at_desk and socket_working, and Walk adds at_desk. Explain why the plan “Plug, then Walk” fails from a start state containing at_entrance, desk_free and socket_working.

**OE06 · §2.6–2.7 [12 marks]** An adviser has two rules. R4: quiet AND power → needs_quiet_power. R5: needs_quiet_power AND open_A AND quiet_A AND power_A → recommend_A. (a) Trace the case where all five inputs quiet, power, open_A, quiet_A and power_A are given. (b) Trace the case with quiet_A removed, starting fresh. (c) Name the four components of an expert system and say what each does in this adviser. (d) State one thing the reasoning trace can show and one thing it cannot show.

**OE07 · §1.5 [10 marks]** A form must accept whole-number seat requests from 1 to 4 inclusive, but its condition is 0 ≤ seats ≤ 4. (a) Explain why a test with seats = 2 passes. (b) Give four boundary tests in a table with the input, the expected result and the actual result of the faulty code. (c) Identify the repair. (d) Explain what regression testing means for this repair, and why passing the tests does not prove that the program is correct for every input.

**OE08 · §2.5–2.7 [10 marks]** A learner starts at the entrance; desk_free holds, but nothing is known about whether the socket works. Walk requires at_entrance and desk_free, adds at_desk and removes at_entrance. Plug requires at_desk and socket_working, and adds laptop_plugged. (a) Trace the plan Walk, then Plug, listing the state after each step. (b) Identify the missing information and the first step that fails. (c) Explain why the goal laptop_plugged cannot be assumed, and why the missing fact does not prove that the socket is broken.

<!--page-->

## Extended response 9 to 12

**OE09 · §1.1–1.2 [12 marks]** The Little Man Computer (LMC) has 100 memory boxes, an accumulator and a program counter. Its instructions include: INP (read the next input into the accumulator), STA n (store the accumulator in box n), LDA n (load box n into the accumulator), SUB n (subtract box n from the accumulator), BRP n (jump to box n if the accumulator is zero or positive), BRA n (always jump to box n), OUT (output the accumulator) and HLT (stop). A program is loaded as follows: 0 INP; 1 STA 11; 2 INP; 3 STA 12; 4 SUB 11; 5 BRP 8; 6 LDA 11; 7 BRA 9; 8 LDA 12; 9 OUT; 10 HLT; boxes 11 and 12 hold data. (a) Trace the program for the inputs 9 and then 4, giving the program counter after each fetch and the accumulator after each instruction, and state the output. (b) State the output for the inputs 3 and then 8. (c) Describe what the program does in one sentence. (d) Explain how the fetch–decode–execute cycle and the program counter make the program run one instruction after another.

**OE10 · §1.3–1.5 [10 marks]** A team writes a Python program that reads an exam percentage (a whole number from 0 to 100 inclusive) and prints a grade. (a) Explain the difference between running this program with an interpreter and translating it with a compiler. (b) Classify each fault as a syntax, runtime or logic error, with a reason: (i) a missing colon after an if condition; (ii) the program prints “pass” for 39 when the pass mark is 40; (iii) the program stops when a file of marks it tries to open does not exist. (c) Design a test plan with at least two normal, four boundary and two invalid inputs, each with its expected result.

**OE11 · §2.1–2.3 [12 marks]** A Prolog program contains: enrolled(mina, ai101). enrolled(lee, ai101). wants(mina, quiet). studies(mina, solo). open(room_a). can_read_notes(X) :- enrolled(X, ai101). suitable(P) :- wants(P, quiet), studies(P, solo). recommend(P, R) :- suitable(P), open(R). (a) Explain the difference between the facts and the rules in this program, using one example of each. (b) Give Prolog’s answers to the queries enrolled(ai101, mina)., can_read_notes(Who)., recommend(mina, Room). and open(room_b)., and explain each one. (c) Explain how Prolog uses backward chaining to answer recommend(mina, Room). (d) Prolog treats open(room_b) as false, but a room adviser in this module treats a missing status as unknown and asks. Compare the two policies and say when each is appropriate.

**OE12 · §2.7–2.8 [10 marks]** A mini ELIZA has these rules, tried in order: (1) “I need (X)” → “Why do you need X?”; (2) “I am (X)” → “How long have you been X?”; (3) “because” → “Is that the real reason?”; (4) “mother”, “father” or “family” → “Tell me more about your family.”; otherwise “Please go on.” Before echoing, it swaps the pronouns I↔you and my↔your. (a) Predict its replies to “I need you to listen”, “My father works late because of his job” and “The library is busy”, naming the rule used each time. (b) Using your answers, explain why appropriate-sounding replies do not show that ELIZA understands language. (c) Compare ELIZA with (i) an expert system that can show its reasoning trace and (ii) a modern chatbot that learned from large amounts of text, in terms of how each produces its output and how easily that output can be explained.

<!--page-->

## Answer key True or false 1 to 20

**TF01 · True** A touchscreen is a physical part; it receives touches (input) and displays images (output).

**TF02 · False** Running on the operating system does not make a program system software; the app performs a task for its user. **Corrected:** A room-booking app is application software because it performs a task for its user.

**TF03 · True** A question such as “Is the room open?” is a result returned to the user, so it is an output.

**TF04 · False** An algorithm is a precise, finite procedure and can be written in plain language, pseudocode or a flowchart. **Corrected:** A precise, finite set of steps is an algorithm in any form; writing it in a programming language produces a program.

**TF05 · True** It states the input condition (availability unknown) and an observable response (asking before recommending).

**TF06 · False** Validation only checks that an input is acceptable in form; the input itself may be wrong or out of date. **Corrected:** Passing validation shows that “open” is an acceptable input, not that Room A is really open.

**TF07 · True** An expectation taken from the requirement can reveal a wrong actual result; an expectation copied from the output cannot.

**TF08 · False** An open-room test checks one state; withdrawing a recommendation is a change between states and needs its own test. **Corrected:** A separate update test, open then closed, is needed to show that the recommendation is withdrawn.

**TF09 · False** The first position is the person and the second the course, so swapping the arguments changes the claim. **Corrected:** Enrolled(AI101, Mina) does not make the same claim as Enrolled(Mina, AI101); in this predicate it puts a course where a person belongs.

**TF10 · True** Inclusive OR is true when at least one input is true, including when both are.

**TF11 · False** The rule gives one sufficient route to access; a visitor or staff pass might also give access. **Corrected:** From IF student THEN library_access and “Lee is a student”, access follows; access alone does not establish that Lee is a student.

**TF12 · True** This is the definition of data-driven (forward) reasoning: start from facts and add supported conclusions until nothing changes.

**TF13 · False** Backward chaining treats the goal as a question and looks for rules and facts that would support it; the goal is not assumed. **Corrected:** Backward chaining starts from the goal and searches for support for it; the goal is established only if that support is found.

**TF14 · False** With missing facts treated as unknown, no status was given, so availability is unknown, not closed. **Corrected:** The adviser cannot conclude that the room is closed; it should ask whether the room is open.

**TF15 · False** There is no edge from A to B, so S, A, B, G is not a connected path; it records the order of exploration. **Corrected:** The removal order is S, A, B, G, but the path, rebuilt from parent links, is S → A → G.

**TF16 · True** With equal costs, total cost is proportional to the number of actions, so fewest actions means least cost.

**TF17 · True** Every precondition must hold; one missing condition blocks the action.

**TF18 · False** A need describes the learner; quiet_A describes the room. One cannot supply the other. **Corrected:** Room A’s quietness must be supplied separately as the fact quiet_A.

**TF19 · True** The knowledge base holds general rules, working memory holds the case, and the inference engine applies one to the other.

**TF20 · True** A trace shows logical support from the facts it was given; it cannot check whether those facts are still accurate.

<!--page-->

## Answer key True or false 21 to 40

**TF21 · True** Both the faulty condition and the correct one accept 2, so this test cannot tell them apart; only 0 does.

**TF22 · False** The expected result comes from the requirement; debugging finds and fixes the cause in the program. **Corrected:** Debugging means locating and repairing the fault in the program; the expected result stays as the requirement defines it.

**TF23 · True** Walk changes only at_desk and at_entrance; in this model all other facts persist.

**TF24 · False** Rule labels are names. A rule fires when its conditions hold; R2 fires after R1 here only because it needs R1’s conclusion. **Corrected:** R1 and R2 are labels, not priorities; R2 fires whenever its conditions are supported.

**TF25 · False** Storage (an SSD) is non-volatile, so saved files survive a power cut; only the unsaved work in volatile RAM is lost. **Corrected:** The saved essay remains on the SSD; only changes held in RAM since the last save are lost.

**TF26 · False** A device driver is system software: it lets the operating system control a hardware device. **Corrected:** A printer driver is system software, even though the user may install it.

**TF27 · True** After copying the instruction at the address in the program counter, the CPU adds 1 so that the next fetch takes the next instruction (unless a jump changes it).

**TF28 · False** The roles are swapped. **Corrected:** The control unit directs the fetch–decode–execute cycle, including which instruction comes next, and the ALU performs arithmetic and comparisons.

**TF29 · False** STA stores; LDA loads. **Corrected:** STA 6 copies the accumulator into memory box 6; LDA 6 copies box 6 into the accumulator.

**TF30 · True** This is the key difference between the two kinds of translator.

**TF31 · False** A CPU executes only machine code; a Python program must be translated, usually by an interpreter. **Corrected:** A Python program needs translation, normally by the Python interpreter, before the CPU can run it.

**TF32 · True** A logic error lets a program run but produces wrong results; it is found by comparing actual results with expected ones.

**TF33 · False** 150 is far outside the range, so it is invalid (erroneous) data. **Corrected:** 150 is invalid test data; boundary data would be 0, 1, 100 and 101.

**TF34 · True** In Prolog, :- is read “if”: the head can_read_notes(X) holds if the body enrolled(X, ai101) can be proved.

**TF35 · False** Prolog uses the closed-world assumption: false means only that the query could not be proved. **Corrected:** The answer false means that open(room_b) cannot be proved from the program; nothing says room_b is closed.

**TF36 · True** Prolog starts from the query (the goal), finds a rule whose head matches and tries to prove that rule’s conditions: backward chaining.

**TF37 · False** A* is an informed (heuristic) search: it uses an estimate of the remaining distance to the goal to choose the next state. **Corrected:** A* is an informed search; breadth-first search is uninformed and explores states in the order they were added.

**TF38 · True** Expert systems need knowledge that can be written as rules; they are reliable in narrow, stable domains and brittle outside them.

**TF39 · True** ELIZA’s DOCTOR script matched keywords, applied reply templates and swapped pronouns; it had no model of meaning.

**TF40 · False** A fitting reply can come from pattern matching alone, as ELIZA showed; reading understanding into it is the ELIZA effect. **Corrected:** An appropriate-sounding reply does not prove understanding; it may only show that a pattern matched.

<!--page-->

## Answer key Multiple choice 1 to 20

**MC01 · B** A spreadsheet performs a task for its user. A driver and the memory manager are system software; the control unit is hardware.

**MC02 · C** Sharing processor time and memory between programs is an operating-system job. Recommending a room, spell-checking and storing adviser rules are done by applications.

**MC03 · A** The learner’s statement is supplied to the program, comparing it with room data transforms it, and the displayed question is the result.

**MC04 · D** Processing is the operation performed on the input. The sensor’s reading is input, the message is output, and opening the app is not part of the data flow.

**MC05 · B** Precise steps that always finish form an algorithm whatever language they are written in. A program implements an algorithm in a programming language; machine code is what the CPU executes; a test case checks behaviour.

**MC06 · C** It names a specific condition (known closed) and an observable response (no recommendation and a closed message). The others have no checkable condition or response.

**MC07 · D** The recommendation depended on open_A; when that fact is replaced by closed_A the conclusion loses its support and must disappear. Asking applies only when status is unknown, and rejection only when both statuses are given.

**MC08 · A** Re-running earlier tests after a change is regression testing. Validation checks inputs; debugging finds and fixes the cause; boundary analysis chooses edge values.

**MC09 · B** The first argument is the course and the second is the room. Option A reverses the relation, C swaps the types, and D overgeneralises one fact.

**MC10 · C** AND needs both true (false); inclusive OR needs at least one (true); NOT reverses false to true.

**MC11 · D** IF student THEN access cannot be run backwards: access might come from another route, so Lee may or may not be a student. Options A–C all claim more than the facts support.

**MC12 · A** R1 fires and adds suitable; R2 still lacks open, so recommend is not added. The input facts are kept.

**MC13 · B** Backward chaining finds a rule that concludes the goal (R2) and makes its conditions, suitable and open, the first subgoals. quiet and solo become subgoals only when suitable is pursued through R1.

**MC14 · C** G is first discovered from A, so its parent is A; following parents back gives S → A → G. B is not a path (no edge A→B), and there is no edge S→G.

**MC15 · D** Exploring B first leads to C and then G. A → B is not an edge, and S → C does not exist.

**MC16 · A** Both preconditions must hold. socket_working holds already; at_desk does not, because the learner is still at the entrance. desk_free is not a precondition of Plug.

**MC17 · B** Working memory holds the current case facts and derived facts. The knowledge base holds general rules; the interface collects inputs and shows results.

**MC18 · C** The three other conditions are present; only quiet_A is missing. A learner’s need for quiet cannot supply a property of the room.

**MC19 · D** Under this policy the input is inconsistent, so it is rejected before reasoning. Choosing either status silently could recommend a closed room.

**MC20 · A** The microphone model is learned from data and its estimate feeds explicit rules. The other options use no learned model.

<!--page-->

## Answer key Multiple choice 21 to 40

**MC21 · A** 0 must be rejected by the requirement but is accepted by the faulty code. 1 and 3 are accepted by both versions; 5 is rejected by both.

**MC22 · B** 2 and 6 are the boundaries; 1 and 7 are just outside them. The other sets miss at least one edge.

**MC23 · C** Walk adds at_desk and removes at_entrance; desk_free and socket_working are unchanged.

**MC24 · D** Correct reasoning cannot make an old observation current; check the input and recompute. Adding closed_A would create a contradiction.

**MC25 · C** Storage is non-volatile, so the saved version survives; RAM is volatile, so unsaved changes are lost. The CPU does not save work automatically when power fails.

**MC26 · A** A device driver lets the operating system control hardware, so it is system software. The other three perform tasks for the user.

**MC27 · D** Fetch (using and then incrementing the program counter), decode, execute, repeated for each instruction.

**MC28 · B** The first input 4 is stored in box 6; the second input 10 is loaded; SUB 6 gives 10 − 4 = 6, which is output. 14 would need ADD; −6 reverses the order.

**MC29 · A** The accumulator holds the value being worked on; the program counter holds the address of the next instruction.

**MC30 · C** An assembler translates assembly language into machine code. Compilers and interpreters translate high-level languages; a driver controls a device.

**MC31 · B** A compiler translates the whole program once into a machine-code file that can be distributed without the source. An interpreter needs the source each time it runs.

**MC32 · D** 50 is normal, 100 is a boundary, 150 is invalid. Option A has no invalid value; B has no normal value; C has the right types in the wrong order.

**MC33 · C** The program started (so not a syntax error) and stopped while running (so not just a wrong result): a runtime error.

**MC34 · A** Mina and Lee are enrolled in ai101, so both satisfy the rule; Sam is enrolled in bio200 and does not.

**MC35 · D** In Prolog the conclusion comes first, :- means “if”, a comma means “and”, and variables start with a capital letter. A reverses the rule, B is not Prolog, and C uses “;” (or) and wrong capitalisation.

**MC36 · B** Under the closed-world assumption, false means “cannot be proved from this program”, not “known to be false”.

**MC37 · C** A* is informed: it uses a heuristic estimate of the remaining distance. Breadth-first search uses a queue and ignores distance to the goal.

**MC38 · A** This is the knowledge-acquisition bottleneck and the brittleness of rule-based systems. MYCIN could explain its rules; expert systems did not learn rules automatically.

**MC39 · D** “I am” (rule 2) is tried before “because” (rule 3), so rule 2 wins; the captured words “worried because of my exam” are echoed with “my” swapped to “your”.

**MC40 · B** Users attributed understanding to a pattern-matching program; this is the ELIZA effect. ELIZA had no model of feelings and did not learn from text.

<!--page-->

## Worked response OE01

(a) Input: the room’s availability status (or the learner’s request). Processing: comparing the status with the three cases. Output: a candidate recommendation, a refusal, or the question “Is the room open?”
(b) IF the status is unknown: ask whether the room is open. ELSE IF the status is closed: do not recommend it. ELSE (open): offer the room as a candidate. (A version that also rejects unexpected status words is better and earns full credit.)
(c) “When the room’s availability is unknown, the adviser must ask whether the room is open and must not recommend it yet.”
(d) Test 1: status open → expected: the room is offered. Test 2: status unknown → expected: the question is asked and no recommendation is given. Expected results come from the requirement before running, so that a wrong actual result is noticed rather than accepted.

**Marking scheme (10):** (a) 3 × 1 mark; (b) 2 marks for three correct branches in order; (c) 2 marks for a condition plus an observable response; (d) 2 marks for two input–expected pairs, 1 mark for the reason.

**Study check:** §§1.2–1.4. Equivalent wording, pseudocode or a flowchart earns full credit.

<!--page-->

## Worked response OE02

(a) Normal: suitable room, known open → expected: the room is recommended. Update: change open to closed, other facts unchanged → expected: the old recommendation disappears and Room A is reported closed. Contradictory: open and closed together → expected: the input is rejected before reasoning.
(b) An open-room test checks one state. The fault appears only when the state changes, so only a test of the transition (open, then closed) can expose it.
(c) After the fix, run the update test again to confirm that the failure is gone, then re-run the normal and contradictory tests (and any earlier saved tests): regression testing checks that the fix has not broken anything that previously worked.

**Marking scheme (10):** (a) 2 marks per test (input and expected result); (b) 2 marks; (c) 1 mark for re-running the failed test, 1 mark for re-running earlier tests and naming regression testing.

**Study check:** §§1.4–1.5.

<!--page-->

## Worked response OE03

(a) The first position identifies a person and the second a course. Enrolled(AI101, Mina) would put a course in the person position, so it would not say that Mina is enrolled in AI101.
(b) Substitute Mina for x. The rule’s condition becomes Enrolled(Mina, AI101), which matches the given fact exactly, so the rule supports CanReadNotes(Mina).
(c) No. The rule says that enrolment is sufficient for reading the notes, not that it is the only route; a guest or staff rule could also grant access. Concluding enrolment from access would run the rule backwards. Equally, nothing shows that Lee is not enrolled: the answer is “not established”.

**Marking scheme (8):** (a) 2 marks; (b) 1 mark for the substitution, 2 marks for the inference; (c) 1 mark for “no”, 2 marks for the reason (sufficient, not necessary; no reverse inference).

**Study check:** §§2.1–2.2.

<!--page-->

## Worked response OE04

(a) Facts: quiet, solo, open. R1’s conditions hold, so add suitable. R2 now has suitable and open, so add recommend. No rule can add a new fact, so stop. Working memory: quiet, solo, open, suitable, recommend.
(b) Goal recommend. R2 concludes it; subgoals suitable and open. open is a given fact. suitable: R1 concludes it; subgoals quiet and solo, both given. All subgoals are supported, so recommend is supported.
(c) With only quiet and solo: forward chaining adds suitable and stops, because R2 lacks open. Backward chaining supports suitable but fails on the subgoal open. Neither method concludes that the room is closed; the adviser should ask “Is the room open?”

**Marking scheme (10):** (a) 3 marks (two firings in order, stopping condition); (b) 3 marks (correct subgoals, checked against facts); (c) 2 marks for both results, 2 marks for asking rather than concluding closed.

**Study check:** §2.3.

<!--page-->

## Worked response OE05

(a) Queue [S]. Remove S → add A, B (parents S); queue [A, B]. Remove A → add G (parent A); queue [B, G]. Remove B → add C (parent B); queue [G, C]. Remove G: goal. Removal order S, A, B, G; path from parents S → A → G (2 actions).
(b) Depth-first search exploring B first goes S, B, C, G and returns S → B → C → G (3 actions): it finds a path, but not the shortest here.
(c) The removal order lists states examined, which can lie on different branches; S, A, B, G is not connected because there is no edge A→B. The path is rebuilt from parent links.
(d) At the start at_desk does not hold, so Plug’s precondition fails; the plan stops at its first step. Walk must come first to add at_desk.

**Marking scheme (12):** (a) 4 marks (queue states, order, path); (b) 2 marks; (c) 3 marks; (d) 3 marks.

**Study check:** §§2.4–2.5.

<!--page-->

## Worked response OE06

(a) R4: quiet and power hold → add needs_quiet_power. R5: needs_quiet_power, open_A, quiet_A and power_A all hold → add recommend_A.
(b) Fresh start without quiet_A: R4 still fires (it uses only the learner’s needs). R5 is blocked because quiet_A is missing; no recommendation. Wanting quiet does not make the room quiet.
(c) Knowledge base: R4 and R5. Working memory: the input facts and derived facts such as needs_quiet_power. Inference engine: matches rules against working memory and adds conclusions. Interface: collects the inputs and presents the result and explanation.
(d) It can show which facts and rules support the conclusion, making it inspectable. It cannot show that the inputs are true or current, or that the rules cover every learner’s needs; a supported candidate is not a booking.

**Marking scheme (12):** (a) 2 marks; (b) 3 marks; (c) 4 × 1 mark; (d) 3 marks.

**Study check:** §§2.6–2.7.

<!--page-->

## Worked response OE07

(a) 2 is inside both the required range (1–4) and the faulty range (0–4), so both versions accept it; the test cannot tell them apart.

(b) Boundary tests:

| Seats | Expected | Faulty code |
|---|---|---|
| 0 | Reject | Accept (fault revealed) |
| 1 | Accept | Accept |
| 4 | Accept | Accept |
| 5 | Reject | Reject |

(c) Change the lower bound from 0 to 1: 1 ≤ seats ≤ 4.
(d) After the repair, re-run all four tests (and earlier saved tests) to confirm that 0 is now rejected and the other cases still behave correctly. Passing tests gives confidence for the inputs tested; it is not a proof for every possible input.

**Marking scheme (10):** (a) 2 marks; (b) 4 marks (one per correct row); (c) 1 mark; (d) 2 marks for regression testing, 1 mark for the limit of testing.

**Study check:** §1.5.

<!--page-->

## Worked response OE08

(a) Start: at_entrance, desk_free (socket unknown). Walk: preconditions hold → at_desk, desk_free. Plug: needs at_desk (holds) and socket_working (not established).
(b) The missing information is socket_working; the first failing step is Plug.
(c) A plan reaches its goal only if every action’s preconditions hold, so laptop_plugged cannot be added. The socket’s status is unknown, not false: the right action is to check or ask, not to conclude that the socket is broken.

**Marking scheme (10):** (a) 4 marks (state after each step); (b) 2 marks; (c) 2 marks for the goal, 2 marks for unknown versus broken.

**Study check:** §§2.5–2.7.

<!--page-->

## Worked response OE09

(a) Trace for inputs 9, then 4:

| Fetch from box | Instruction | PC after fetch | Accumulator after | Effect |
|---|---|---|---|---|
| 0 | INP | 1 | 9 | first input |
| 1 | STA 11 | 2 | 9 | box 11 = 9 |
| 2 | INP | 3 | 4 | second input |
| 3 | STA 12 | 4 | 4 | box 12 = 4 |
| 4 | SUB 11 | 5 | −5 | 4 − 9 |
| 5 | BRP 8 | 6 | −5 | negative: no jump |
| 6 | LDA 11 | 7 | 9 | load first |
| 7 | BRA 9 | 9 (jump) | 9 | always jump |
| 9 | OUT | 10 | 9 | output 9 |
| 10 | HLT | 11 | 9 | stop |

(b) Inputs 3, 8: 8 − 3 = 5 is positive, so BRP jumps to box 8, loads 8 and outputs **8**.
(c) It outputs the larger of the two inputs.
(d) Each cycle fetches the instruction at the address in the program counter and adds 1 to it, decodes it and executes it, so instructions run in order; BRP and BRA change the program counter to make the program jump.

**Marking scheme (12):** (a) 5 marks (program counter and accumulator values, including the jump decisions) and 1 mark for output 9; (b) 2 marks; (c) 1 mark; (d) 3 marks.

**Study check:** §§1.1–1.2. The trace can be checked in the LMC panel of the interactive guide or at peterhigginson.co.uk/lmc.

<!--page-->

## Worked response OE10

(a) An interpreter translates and runs the program statement by statement each time it is run, so the source is needed every time. A compiler translates the whole program into machine code first, producing a file that can then be run without retranslation.
(b) (i) Syntax error: it breaks the language’s rules, so the program does not start. (ii) Logic error: the program runs but uses the wrong condition (for example ≥ 39 instead of ≥ 40). (iii) Runtime error: the program starts but stops while running when the file is missing.
(c) Example plan: normal 55 → valid grade; normal 72 → valid grade; boundary −1 → reject; 0 → accept; 100 → accept; 101 → reject; also 39 → fail and 40 → pass at the pass mark; invalid “abc” → reject; invalid 250 → reject.

**Marking scheme (10):** (a) 2 marks; (b) 3 × 1 mark, with reasons; (c) 5 marks (normal 1, boundary 2, invalid 1, expected results 1). Credit any valid boundaries the student justifies.

**Study check:** §§1.3–1.5.

<!--page-->

## Worked response OE11

(a) Facts state single cases, such as enrolled(mina, ai101). Rules state general conditions with variables, such as can_read_notes(X) :- enrolled(X, ai101)., read as “X can read the notes if X is enrolled in ai101”.
(b) enrolled(ai101, mina). → false: no fact has a course first. can_read_notes(Who). → Who = mina, then Who = lee: both are enrolled in ai101. recommend(mina, Room). → Room = room_a: Mina is suitable and room_a is open. open(room_b). → false: it cannot be proved.
(c) Prolog takes the goal recommend(mina, Room), finds the rule with that head and sets the subgoals suitable(mina) and open(Room). suitable(mina) becomes wants(mina, quiet) and studies(mina, solo), both facts; open(Room) matches open(room_a), binding Room = room_a.
(d) Prolog’s closed-world assumption treats anything not provable as false: suitable when the program holds complete information (a full timetable, for example). The adviser treats missing status as unknown and asks: suitable when information may be incomplete and a wrong “no” matters. Treating unknown as closed could hide an open room; treating unknown as open could recommend a closed one.

**Marking scheme (12):** (a) 2 marks; (b) 4 × 1 mark, with explanations; (c) 3 marks; (d) 3 marks.

**Study check:** §§2.1–2.3. Answers can be checked by running examples/room_rules.pl in SWISH.

<!--page-->

## Worked response OE12

(a) “I need you to listen” → rule 1 → “Why do you need I to listen?” (the swap turns “you” into “I”). “My father works late because of his job” → rule 3 (“because” is tried before rule 4) → “Is that the real reason?” “The library is busy” → no rule → “Please go on.”
(b) Each reply comes from a matched pattern and a template; the broken grammar of the first reply and the general reply to the third show that no meaning is represented. Users who feel understood are showing the ELIZA effect.
(c) (i) An expert system also uses explicit symbols and rules, but over a represented domain, and it can list the facts and rules behind each conclusion. (ii) A modern chatbot produces text from patterns learned from large amounts of data: much more fluent, but its output cannot be traced to a short list of explicit rules, so it is harder to explain, and fluency still does not prove understanding.

**Marking scheme (10):** (a) 3 × 1 mark for reply and rule (rule order matters in the second); (b) 3 marks; (c) 2 marks for each comparison.

**Study check:** §§2.7–2.8. Replies can be checked with examples/eliza_mini.py or the interactive guide’s ELIZA panel.
