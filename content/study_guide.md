# Study Space Detectives

Team DLLM · Software and Symbolic AI

Stage 2 resource draft - version 2.0, 30 October 2026

Mina needs a place to study. Join the Study Space Detectives: inspect the clues, make a prediction, test it, and explain your decision. Our recurring rule is simple: every conclusion needs support.

This guide uses seven original diagrams in the accompanying `assets/` folder. Keep the folders together when uploading or downloading. Each chapter includes a paper activity, a quiz, and explained answers. On GitHub, click “Reveal quiz answers” after attempting the questions.

Audience: beginners who can follow ordinary IF/THEN instructions. No programming language is required. A Boolean value means true or false. Pseudocode is a readable plan for a program, rather than code in one particular language.

Topic in one sentence: software is the program and supporting instructions/data used to perform a task; symbolic AI represents knowledge explicitly and reasons over that representation.

Status: AI-assisted draft for the project team to review, personalise, and be ready to explain. All six chapters below are drafted. The required review by another team member remains pending. See the [module outline and development status](module-outline.md) and [review record](../docs/review-and-use.md). This resource revision was prepared on 30 October 2026. It does not establish submission, peer review, or learner-trial completion.

## Learning outcomes

By the end, a learner should be able to:

1. Distinguish an application, system software, and hardware; specify an input, output, and test.
2. Define the symbols used in a small knowledge base and correctly evaluate AND, OR, NOT, and implication direction.
3. Trace forward and backward reasoning, identify missing support, and explain why a conclusion was reached.
4. Distinguish exploration order from a returned path and check the preconditions of a simple plan.
5. Separate general rules, case facts, and the inference engine in a small expert-system design.
6. Design normal, missing-information, inconsistent-input, and update tests; explain the limits of a reasoning trace.

## Contents

- [Chapter 1: Software foundations](#chapter-1-software-foundations)
- [Chapter 2: Symbols, facts, and logic](#chapter-2-symbols-facts-and-logic)
- [Chapter 3: Reasoning with rules](#chapter-3-reasoning-with-rules)
- [Chapter 4: Search and planning](#chapter-4-search-and-planning)
- [Chapter 5: Build a small expert system](#chapter-5-build-a-small-expert-system)
- [Chapter 6: Test, explain, and improve](#chapter-6-test-explain-and-improve)
- [Glossary](#glossary)
- [References](#references)

## How to use this module

Suggested route: allow 15-25 minutes per chapter. Attempt the prediction first, study the worked example, complete the activity, then check the feedback and chapter quiz. Use the separate 46-question test bank for broader review. These study times are suggestions, not assessment limits.

The shared identity is Study Space Detectives. Mina is a fictional beginner; the adviser is a deliberately small model. We use navy for explanations and teal for learning prompts. Humor calls attention to a misconception rather than replacing the technical explanation.


Read the short explanation, inspect the visual, and predict the worked example before checking it. Complete the activity with paper or cards. Attempt the quiz before opening its answers. No programming is required; Chapter 5 also provides an optional runnable demonstration.

Notation: `R1`, `R2`, and `R3` identify the Chapter 3 reasoning rules. `R4` and `R5` identify the Chapter 5 rules. These are names, not priorities or steps. References use `Source 1`, `Source 2`, and so on. The relationship diagram uses `Room2` for a room, avoiding another use of `R2`.

Chapter 3 is the fully developed demonstration topic: its definitions, forward and backward worked examples, visual traces, transfer activity, expected outcomes, and misconception checks form one connected lesson. The other five chapters also contain substantive explanations, worked applications, activities, and answered quizzes.

All learner facts and room names below are fictional. A recommendation means “supported by this small model”, not a verified booking or a guarantee about an actual room.

## Chapter 1: Software foundations

Outcome: Distinguish an application, system software, and hardware; specify an input, output, and test.

Vocabulary before you start. A requirement states expected behaviour or a constraint. Validation checks whether inputs meet the stated rules for acceptable data.

Goal: connect the program you use to the task it performs and the hardware underneath.

### 1.1 Software and hardware

Software includes programs and supporting instructions and data. Hardware is the physical equipment that executes instructions. A study-space adviser is software; the phone running it is hardware.

![Application software uses system software, which manages hardware.](../assets/software-layers.png)

Application software uses system-software support and physical hardware.

*Figure: Application software uses system-software support and physical hardware. Original diagram.*

### 1.2 Inputs become useful outputs

An application accepts input, processes it, and produces output. The operating system supports tasks such as managing files, memory, and devices. Keeping these roles separate makes a system easier to describe.

- Input: “I need quiet and a power socket.”
- Processing: Check the request against room facts and rules.
- Output: A suggested room and an explanation.


Try explaining it. Point to an app on your device. Name its input, one processing step, and its output. Then name one piece of hardware it uses.

Goal: distinguish an algorithm from a program, and describe success before building.

### 1.3 A plan and its implementation

An algorithm is a precise sequence of steps for completing a task; for the finite tasks here, the steps reach a stopping point. A program implements it in a programming language. “Collect needs, check facts, suggest a room” describes steps; code implements them.

- Define need: State the expected behaviour.
- Design: Plan inputs, rules, and outputs.
- Implement: Express the design in code.
- Test and improve: Compare expected and actual results, then revise.


Worked plan / A very small adviser

```text
Input: needs_quiet, room_A_quiet, room_A_open
If any required input is unknown:
    ask for the missing information
Otherwise if needs_quiet AND room_A_quiet AND room_A_open:
    display "Room A is a candidate"
Otherwise:
    display "This rule does not support room A"
```

### 1.4 Define and test the requirement

A requirement describes expected behaviour or a constraint. Example: “When room availability is unknown, ask for its status rather than assuming it is open.” A test gives specific inputs and the expected result.

- Need: Avoid missing information; Design choice: Validate required inputs; Concrete check: Unknown status → ask
- Need: Keep reasoning inspectable; Design choice: Record rules used; Concrete check: Show rule IDs in explanation
- Need: Allow corrections; Design choice: Edit facts, then recompute; Concrete check: Changed status → rerun


Software meets symbolic AI. Symbolic AI represents knowledge explicitly and reasons over it. An if-statement alone does not automatically make an application AI.

### Activity 1: The adviser’s first day

Goal: connect software inputs, processing, outputs and testable requirements.

Preparation: paper and a pen. Read sections 1.1-1.4. Mina needs quiet and power, but room availability has not been supplied.

Task: sketch three labelled areas: inputs, processing and output. Write a missing-availability requirement. Predict the output for an open room and for unknown availability before checking the example.

Observation: record each input set beside the expected action. Compare a rule-based response with “recommend the first room.”

Reflection: which requirement prevents the adviser from confidently recommending a room whose status it does not know? Why would copying a program’s output into the expected-answer column hide errors?

Hint: unknown information calls for a question, not a guess.

Feedback: learner needs and room facts are inputs; applying rules is processing; a supported candidate with reasons or a missing-information question is output. Unknown availability should produce “Is room A open?” before an availability-dependent recommendation. A test needs an independent expectation.

Case note: Mina says, “A confident answer is lovely. An open door is better.” The joke points to a real limit: software needs accurate inputs.

Review: Test Bank TF01-TF03, MC01-MC03 and OE01.

### Explore a curated resource

Harvard CS50x 2025, David J. Malan, Lecture 0 notes: https://cs50.harvard.edu/x/2025/notes/0/ . Read “Computer Science and Problem Solving,” “Algorithms” and “Pseudocode.” Use this to compare a problem’s inputs and outputs with its implementation. Task: write the adviser’s input, processing and output before looking at code. This is an older English-language course edition; the full lecture includes material beyond our scope. No account is needed for the notes. If access is blocked, sections 1.2-1.4 and Activity 1 provide the complete local task. The named sections were inspected by the assistant on 30 October 2026; team access checking remains pending.

### Chapter 1 quiz

Attempt these before opening the answers below. Give reasons where requested.

1. Classify a study-space app, an operating system, and a physical screen as application software, system software, or hardware.
2. What is the difference between an algorithm and a program? Use the room-adviser task as your example.
3. Name one input, one processing step, and one output for the adviser.
4. Write an expected result for a test in which room availability is unknown. Why should you decide it before running the program?

Concept sources: [Source 1][Source1], [Source 2][Source2]. The learner/room examples and diagrams are original teaching models.


<details>
<summary>Reveal quiz answers</summary>

1. App: application software. Operating system: system software. Physical screen: hardware.
2. The algorithm is the plan, such as collect needs and apply room rules. A program implements that plan in a language.
3. Example: input “needs quiet”; process checks room facts; output suggests a suitable room with reasons.
4. Example: ask for availability. Expected behaviour comes from the requirement, not from copying the program’s output.

</details>

## Chapter 2: Symbols, facts, and logic

Outcome: Define the symbols used in a small knowledge base and correctly evaluate AND, OR, NOT, and implication direction.

Vocabulary before you start. A symbol is a defined representation. A Boolean condition evaluates to true or false when its inputs are specified. A predicate’s arguments are the values inside its parentheses, in a meaningful order.

Goal: turn everyday statements into symbols whose meanings are clear.

### 2.1 What is symbolic AI?

Symbolic AI represents relevant things, relationships, and rules explicitly, then manipulates that representation through reasoning or search. The symbols are a model of a situation. Define meanings such as “quiet” precisely.

- Represent: Define symbols and facts; Reason: Apply rules or search procedures; Explain: Show the conclusion and its support.


### 2.2 Facts can describe relationships

A fact is a statement accepted for the current case. A predicate names a property or relationship. Enrolled(Mina, AI101) says that Mina is enrolled in AI101; argument order is part of its meaning.

![Mina is enrolled in AI101; AI101 is taught in Room2.](../assets/knowledge-relations.png)

Mina is enrolled in AI101; AI101 is taught in Room2.

*Figure: Mina is enrolled in AI101; AI101 is taught in Room2. Original diagram.*

### 2.3 Use a small knowledge base

A knowledge base stores represented knowledge such as facts and rules. A rule with a variable can apply to several individuals: Enrolled(x, AI101) → CanReadNotes(x). Here, `x` stands for any learner. With Mina’s enrolment fact, substitute Mina for `x`.

Worked example:

1. Define `Enrolled(person, course)` and `CanReadNotes(person)`.
2. Record the case fact `Enrolled(Mina, AI101)`.
3. Read the rule as “For any learner x, if x is enrolled in AI101, x may read the notes.”
4. Replace `x` with `Mina`: `Enrolled(Mina, AI101) → CanReadNotes(Mina)`.
5. The condition is supported, so derive `CanReadNotes(Mina)`.

A fact describes this case; the rule describes a reusable relationship. Reversing the argument order changes the meaning. This is a small introduction to predicates, not a full first-order logic course.

Goal: read Boolean conditions and avoid reversing an implication.

### 2.4 AND, OR, and NOT

A proposition is a statement with a truth value. AND requires both statements. OR means at least one is true, including both. NOT reverses a truth value. Symbols: ∧, ∨, and ¬.

| A | B | A AND B | A OR B | NOT A |
|---|---|---|---|---|
| T | T | T | T | F |
| T | F | F | T | F |
| F | T | F | T | T |
| F | F | F | F | T |


### 2.5 IF points in a direction

A → B reads “IF A THEN B”. If A is established and the rule is accepted, infer B. From “enrolled learners can read the notes”, knowing someone can read them does not alone prove enrolment; another rule might also grant access.

Useful example / All required conditions must hold

```text
IF needs_quiet AND room_A_quiet AND room_A_open
THEN room_A_is_a_candidate
```

Worked check: suppose `needs_quiet = true`, `room_A_quiet = true`, and `room_A_open = false`. The three-part AND is false, so the rule does not support a candidate. If all three are true, it supports a candidate. If availability has not been supplied, ask about it before making an availability-dependent recommendation.

Missing is not automatically false. This truth table evaluates fully specified T/F inputs. If room_A_open is absent from our knowledge, it is unknown to us. That is a knowledge gap, not a third value in this table. Do not infer “closed” without a stated policy or evidence.

### Activity 2: The mixed-up fact cards

Goal: interpret predicate arguments, evaluate connectives and avoid reversing implication.

Preparation: paper; sections 2.1-2.5. Define Enrolled(person, course). Cards: Enrolled(Mina, AI101), Enrolled(AI101, Mina), CanReadNotes(Mina). Rule: Enrolled(x, AI101) -> CanReadNotes(x).

Task: identify the intended enrolment card. Substitute Mina for x and record the derived fact. Now suppose only CanReadNotes(Mina) is known: decide whether enrolment follows. Finally evaluate A AND B, A OR B and NOT A for A=true, B=false.

Observation: write the argument roles and each supported step. Circle any conclusion you cannot justify.

Reflection: how can swapping two names change a fact? Why does knowing an effect not automatically identify its cause?

Hint: a one-way arrow is not a two-way agreement.

Feedback: Enrolled(Mina, AI101) has the intended person/course order. It supports CanReadNotes(Mina) through substitution. CanReadNotes(Mina) alone does not prove enrolment. The Boolean results are false, true, false. Missing room_A_open is unknown under this guide’s policy; it does not prove closed.

Review: Test Bank TF04-TF07, MC04-MC07 and OE02.

### Chapter 2 quiz

Attempt these before opening the answers below. Give reasons where requested.

1. Translate Enrolled(Mina, AI101) into an ordinary sentence. What does the argument order tell you?
2. For A = true and B = false, give A AND B, A OR B, and NOT A.
3. Given only A → B and B, can you conclude A? Explain briefly.
4. If room_A_open is missing, does our guide assume the room is closed? What should the application do if availability is required?

Concept sources: [Source 3][Source3], [Source 7][Source7], [Source 8][Source8]. The learner/room examples and diagrams are original teaching models.


<details>
<summary>Reveal quiz answers</summary>

1. Mina is enrolled in AI101. The first argument is the learner and the second is the course under this definition.
2. False, true, and false. AND needs both; inclusive OR needs at least one; NOT reverses A.
3. No. The rule provides a direction from A to B; B can hold for another reason.
4. No. The status is unknown in this case. Ask for or obtain the required availability fact.

</details>

## Chapter 3: Reasoning with rules

Outcome: Trace forward and backward reasoning, identify missing support, and explain why a conclusion was reached.

### 3.1 The reasoning task and vocabulary

We want a study-space adviser to decide whether the rules support a recommendation. A fact is a statement accepted for this case. A rule relates conditions to a conclusion. Inference means deriving a conclusion by an accepted reasoning step. A premise is a supporting condition; a conclusion is what follows when the rule is applied.

Here is the complete vocabulary for this example. Nothing else is needed to complete the activity.

- `quiet`: The learner needs a quiet place.
- `solo`: The learner will study alone.
- `open`: The modelled quiet room is known to be open.
- `suitable`: The needs fit the type of quiet room under R1.
- `recommend`: The recommendation is supported under R2.


The distinction matters: `quiet` describes a learner's need; it does not itself establish that any real room is quiet. These are deliberately simplified room-selection rules. This Chapter 3 model assumes the room is a quiet-room type; it does not infer room quietness from a learner need. Chapter 5 checks quiet_A explicitly.

```text
R1: IF quiet AND solo THEN suitable
R2: IF suitable AND open THEN recommend
```

The general reasoning pattern is: if a rule's conditions are established, its conclusion may be added. For `A → B`, knowing A supports B. Knowing B alone does not establish A. [Source 3][Source3] [Source 4][Source4]

### 3.2 Worked example: forward chaining

Forward chaining begins with available facts and derives supported consequences. Start with exactly these inputs:

```text
quiet, solo, open
```

1. Check R1. Both `quiet` and `solo` are known, so add `suitable`.
2. Keep the original facts. The known facts are now `quiet`, `solo`, `open`, and `suitable`.
3. Check R2. Both `suitable` and `open` are now known, so add `recommend`.
4. Check whether anything else can be added. No new conclusion remains in this two-rule example, so stop.

![R1 uses quiet and solo to derive suitable; R2 uses suitable and open to derive recommend.](../assets/forward-chain.png)

Forward reasoning from quiet, solo, and open through R1 to suitable and R2 to recommend.

- Step: Start; Rule checked: None; Conditions established? Initial inputs supplied; New fact: None; Why? No rule has fired yet.
- Step: 1; Rule checked: R1; Conditions established? `quiet`: yes; `solo`: yes; New fact: `suitable`; Why? Both required inputs hold.
- Step: 2; Rule checked: R2; Conditions established? `suitable`: yes; `open`: yes; New fact: `recommend`; Why? R1 supplied the intermediate fact.
- Step: 3; Rule checked: R1 and R2; Conditions established? No new conclusion; New fact: None; Why? Re-adding known facts is unnecessary.


The proof trace is the recorded chain of supporting facts and rules: `quiet` and `solo` support `suitable` via R1; `suitable` and `open` support `recommend` via R2. This is an explanation of the model's derivation. It is not evidence that every input fact is true in the real world.

### 3.3 Change one input: what if open is missing?

Restart from the current inputs `quiet` and `solo`; do not keep a recommendation from an earlier case.

- R1 needs quiet and solo: Both are known: add `suitable`.
- R2 needs suitable and open: `open` is missing: R2 cannot add `recommend`.
- Can we say the room is closed? No. The missing statement does not establish its opposite.
- What should the interface do? Ask “Is the quiet room open?” or report missing support.


In this lesson, unknown means that the knowledge base does not establish the needed statement or its opposite. It describes our information, not a third truth value in the earlier Boolean truth table. We do not adopt an unstated “anything unproved is false” policy.

### 3.4 Worked example: backward chaining

Backward chaining begins with a goal and looks for support. The goal is `recommend`.

1. Find a rule that concludes `recommend`: R2.
2. R2 requires both `suitable` and `open`; these become subgoals, meaning smaller goals needed to support the main goal.
3. To support `suitable`, find R1. It requires `quiet` and `solo`.
4. Check whether `quiet` and `solo` are input facts. If they are, R1 supports `suitable`.
5. Check `open`. If it is supplied, R2 supports the main goal. If it is missing, obtain that information or report the proof gap.

![To prove recommend, R2 requires suitable and open; R1 supports suitable from quiet and solo.](../assets/backward-chain.png)

Backward proof tree: recommend requires suitable and open; suitable requires quiet and solo.

Forward and backward chaining describe different directions of reasoning, not different meanings of these two rules. In larger systems, a procedure must also track repeated facts or repeated goals to avoid cycling. A loop such as “X implies Y; Y implies X” supplies no starting evidence for either statement. Backward reasoning is useful when one particular question is the focus. [Source 5][Source5]

### 3.5 Common mistakes and how to detect them

- Apply an AND rule when only one condition is known: `quiet` alone does not satisfy R1. `solo` is also required.
- Treat the conclusion as proof of its premise: `A → B` and B do not establish A; another rule could also support B.
- Treat a missing fact as its opposite: Missing `open` is not a fact `closed`.
- Keep conclusions after changing the original inputs: For this simple design, clear derived facts and recompute from current inputs.
- Trust a result because its explanation is neat: A valid derivation can still start from a false room-status fact.


### Activity 3: Become the inference engine

Goal: trace forward and backward reasoning and identify missing support.

Preparation: five paper cards labelled quiet, solo, open, suitable, recommend; two rule cards. R1: quiet AND solo -> suitable. R2: suitable AND open -> recommend. The model assumes a quiet-room type.

Task: start case A with quiet, solo, open. Add supported conclusions one at a time and write the rule ID. Restart case B with quiet, solo. Restart case C with solo, open. Then work backward from recommend. Allow 2-3 minutes for the three cases.

Observation: record each new fact, its supporting conditions and the first missing condition. Do not carry conclusions between cases.

Reflection: why does case B fail to support recommend even though the learner’s needs still fit? Does an unsupported recommendation establish that the room is closed?

Hint: check both conditions before adding a card. A desired goal is not an initial fact.

Feedback: A adds suitable through R1, then recommend through R2. B adds suitable only; R2 needs open. C lacks quiet for R1, so suitable and recommend remain unsupported. Backward reasoning needs suitable and open, then quiet and solo for suitable. Missing open does not establish closed.

Transfer challenge: ticket AND gate_open -> may_enter. Knowing may_enter alone does not prove ticket. Explain an alternative way permission could be granted.

Review: Test Bank TF08-TF11, MC08-MC10 and OE03. Video 01 explains the same rule trace.

### Explore a curated resource

UC Berkeley CS188, “10.6 Forward Chaining”: https://inst.eecs.berkeley.edu/~cs188/textbook/logic/forward.html . Inspect the opening definition and the worked example, not the entire course. Predict which conditions must be available before each conclusion is added. Compare this with our two-rule card activity. The page uses a more detailed bookkeeping algorithm; its internal flags should not be confused with proof that an absent real-world fact is false. The English text needs no account. Our sections 3.1-3.4 and diagrams are a complete offline alternative. Inspected by the assistant on 30 October 2026; another-device/network access test remains pending.

### Chapter 3 quiz

Attempt these before opening the answers below. Give reasons where requested.

1. With facts quiet, solo, open and the two displayed rules, which new facts follow, and in what dependency order?
2. How does backward chaining begin differently from forward chaining?
3. If open is missing, which rule is blocked? Does this prove that the room is closed?
4. What should a useful explanation record, and why does an explanation not by itself guarantee a true real-world conclusion?

Concept sources: [Source 4][Source4], [Source 5][Source5]. The learner/room examples and diagrams are original teaching models.


<details>
<summary>Reveal quiz answers</summary>

1. R1 derives suitable; then R2 derives recommend. suitable is the intermediate supporting fact.
2. Backward chaining begins with a goal and seeks support. Forward chaining begins with known facts and derives consequences.
3. R2 lacks open, so recommend is not supported by it. Missing open does not establish closed.
4. Record rules used and their supporting facts. A valid trace can still depend on false or outdated premises.

</details>

## Chapter 4: Search and planning

Outcome: Distinguish exploration order from a returned path and check the preconditions of a simple plan.

Vocabulary before you start. A state describes the relevant situation. A queue removes the earliest-added item first; a stack removes the latest-added item first. Recursion is a procedure calling itself on another instance. A precondition must hold before an action; an effect describes what the action changes.

Goal: separate the order of exploration from the final solution path.

### 4.1 Represent a search problem

A state describes the relevant situation. Actions lead to successor states. A goal test says whether the target has been reached. The frontier is the collection of states or partial paths still waiting to be explored.

![Directed edges: S to A and B; A to G; B to C; C to G. S is the start and G the goal.](../assets/state-search.png)

Directed graph: S to A and B; A to G; B to C; C to G.

*Figure: Directed graph: S to A and B; A to G; B to C; C to G. Original diagram.*

### 4.2 Breadth-first search uses a queue

BFS explores shallower possibilities first. Here, expand A before B when both are available, mark states when queued, and test the goal when removing a state. The returned path is S → A → G. Marking discovered states prevents repeated exploration when another route reaches the same state; on a graph with cycles, this also avoids repeatedly following the cycle.

- Remove: S; Queue afterwards: [A, B]; Meaning: Discover the two next states.
- Remove: A; Queue afterwards: [B, G]; Meaning: G is reached through A.
- Remove: B; Queue afterwards: [G, C]; Meaning: C is reached through B.
- Remove: G; Queue afterwards: Stop; Meaning: Return path S → A → G.


Exploration order is not the plan. S, A, B, G is the removal order, but S → A → B → G is not a path in this diagram. Reconstruct the solution through the recorded parent links.

Goal: connect a symbolic action description to a valid sequence of steps.

### 4.3 Compare BFS with depth-first search

DFS follows a branch deeply before backing up; a stack or recursion can manage its frontier. If it explores B first here, it may return S → B → C → G. BFS returns a fewest-action path when actions have equal cost; DFS does not generally guarantee that.

![Walking replaces at entrance with at desk; plugging in requires at desk and socket working.](../assets/action-plan.png)

Walk changes at_entrance to at_desk; plugging in then establishes laptop_plugged when socket_working holds.

*Figure: Walk changes at_entrance to at_desk; plugging in then establishes laptop_plugged when socket_working holds. Original diagram.*

- Action: Walk to desk; Preconditions: at entrance AND desk free; Effects in this toy model: Add at_desk; remove at_entrance.
- Action: Plug in laptop; Preconditions: at desk AND socket working; Effects in this toy model: Add laptop_plugged.


### 4.4 Check the whole sequence

A precondition must hold before an action; an effect is the change the action models. A plan is a sequence of actions intended to reach a goal. “Plug in, then walk” fails because the first action needs at_desk. “Walk, then plug in” reaches at_desk AND laptop_plugged when the listed starting facts hold.

Reasoning and action are different. A rule can derive knowledge without moving anything. A planning action changes a modelled world state. The plan is only as useful as its action model and current facts; a blocked desk can invalidate an earlier plan.

### Activity 4: The shortest route is not the visit list

Goal: distinguish search exploration from a returned path and check action preconditions.

Preparation: paper and five node labels. Draw directed edges S->A, S->B, A->G, B->C, C->G. All edges cost one action. BFS chooses A before B, marks discovery on enqueue and tests the goal on removal.

Task: write the queue after each removal. Reconstruct the solution from parent links. Compare DFS choosing B first. For planning, start with at_entrance, desk_free, socket_working. Apply Walk, which requires at_entrance and desk_free, adds at_desk and removes at_entrance. Apply Plug, which requires at_desk and socket_working, and adds laptop_plugged. Repeat without socket_working.

Observation: keep removal order and returned path in separate columns. After each action, cross out removed facts and write added facts; retain unchanged facts.

Reflection: why is S-A-B-G not a valid route? Why can a valid walk still fail to achieve a plugged-in laptop?

Hint: a path needs an edge between every consecutive pair. An action needs all of its preconditions.

Feedback: BFS queues are [A,B], [B,G], [G,C], then stop on G. Removal order is S,A,B,G; path is S-A-G with two actions. DFS via B may return S-B-C-G with three actions. Walk then Plug succeeds with the stated initial facts. Without socket_working, Plug is blocked.

Review: Test Bank TF12-TF15, MC11-MC14 and OE04.

### Explore a curated resource

UC Berkeley CS188, “1.3 Uninformed Search”: https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html . Compare the Depth-First Search and Breadth-First Search sections. Task: identify the frontier discipline of each, then explain why equal costs matter for a fewest-action BFS result. The page also covers complexity notation and tree-search limitations beyond this activity. The English text needs no login. Our graph, queue trace and Activity 4 provide a local fallback. Inspected by the assistant on 30 October 2026; team access checking remains pending.

### Chapter 4 quiz

Attempt these before opening the answers below. Give reasons where requested.

1. What path does the displayed BFS return from S to G, and how many actions does that path contain?
2. Why is the removal order S, A, B, G different from the returned path?
3. If DFS explores B before A, what first solution path may it find? Is it a fewest-action path here?
4. Why is “plug in, then walk” invalid from the given starting state? What fact blocks plugging in if socket_working is unknown?

Concept sources: [Source 6][Source6], [Source 9][Source9]. The learner/room examples and diagrams are original teaching models.


<details>
<summary>Reveal quiz answers</summary>

1. S → A → G, containing two actions (two arrows).
2. Search explores alternative branches. The final path follows parent links; there is no A → B arrow.
3. S → B → C → G, with three actions. It is longer than the two-action path in this example.
4. Plugging in requires at_desk before the walk. If socket_working is unknown, that required precondition is not established.

</details>

## Chapter 5: Build a small expert system

Outcome: Separate general rules, case facts, and the inference engine in a small expert-system design.

Vocabulary before you start. The user interface is the part a person interacts with. The knowledge base stores general represented knowledge; working memory stores current-case facts; the inference engine is the procedure applying the rules.

Goal: identify the pieces of a rule-based expert system.

### 5.1 Put domain knowledge in a usable form

An expert system applies represented domain knowledge to a bounded task. A classic rule-based design separates general rules, current-case facts, and a reasoning procedure. Our study-space adviser is a simplified learning example, not a substitute for a complete room-booking service.

![General rules and current-case facts feed the inference engine; it produces a conclusion and explanation.](../assets/expert-system.png)

A knowledge base and current facts feed an inference engine, which returns a conclusion and explanation.

*Figure: A knowledge base and current facts feed an inference engine, which returns a conclusion and explanation. Original diagram.*

### 5.2 Make the interface gather the right facts

A user interface collects the learner’s needs and obtains room information. Working memory holds those current-case facts. The inference engine matches them against rules in the knowledge base and records conclusions.

### 5.3 Keep updating the knowledge

Rules might come from policy documents or people who understand the domain. Check their meaning with examples. Room facts can become stale; a clear explanation should reveal which facts were used and when they were obtained.

Useful separation. Changing a room rule need not mean redesigning the user interface. Separating knowledge and reasoning makes inspection easier, but changes still need tests.

Goal: connect collected inputs, a rule chain, and an explainable result.

Case facts: `quiet`, `power`, `open_A`, `quiet_A`, `power_A`.

The two rules / Positive conditions only

```text
R4: quiet AND power -> needs_quiet_power
R5: needs_quiet_power AND open_A AND quiet_A
    AND power_A -> recommend_A
```

- What does R4 add? needs_quiet_power
- What does R5 add? recommend_A
- Why recommend A? A meets the known requirements.


### 5.4 Repeat until no new fact is added

A simple engine scans the rules, adds supported conclusions, and repeats if anything new appeared. Store facts as a set (a collection without duplicates) and record each derivation. For these positive rules over finitely many possible facts, ignoring duplicate conclusions allows the process to stop.

### 5.5 Handle gaps instead of guessing

If open_A is not known, R4 can still fire but R5 cannot. Ask for A’s status. If two rooms qualify, a separate policy can rank candidates or show both; the rules have not automatically chosen a unique winner.

Naming matters. quiet and power are learner needs; quiet_A and power_A are room properties. Never substitute one for the other.

### Optional demonstration: run the same rules

If you have Python 3 installed, run this command from the repository folder:

```bash
python3 examples/study_space_adviser.py
```

The [example source](../examples/study_space_adviser.py) runs four labelled cases: all facts, missing availability, known closed, and contradictory status. It prints which rules fired and why. No packages or network connection are needed. A new call starts with fresh case facts, so old conclusions do not leak into another case.

Expected full-case trace: `R4` derives `needs_quiet_power`; `R5` derives `recommend_A`. When `open_A` is unknown, the program asks for status. When `closed_A` is known, it reports the room as closed. The invalid combination `open_A` plus `closed_A` is rejected before reasoning. These are policies of our teaching example, not automatic properties of every symbolic AI system.

### Activity 5: Run the adviser, then remove one fact

Goal: distinguish learner needs from room properties and inspect an expert-system trace.

Preparation: read the five symbols and R4/R5 above. Paper works for the whole activity. Optional computer route: Python 3, the supplied examples/study_space_adviser.py, and a terminal. No packages, login or internet are needed after Python is available.

Task: predict the output with quiet, power, open_A, quiet_A, power_A. Apply R4 and R5 on paper. Optionally run `python3 examples/study_space_adviser.py` from the package folder and compare its four labelled cases. Remove quiet_A from your full input set and predict again. For a meaningful code change, add a labelled missing-quietness case to the cases list and run it; preserve the original file as a comparison.

Observation: record the rules fired, new facts, missing conditions and displayed status. In the missing-quietness case, distinguish an unknown property from a claim that the room is noisy.

Reflection: why can the learner fact quiet not replace quiet_A? Which component stores R5, and which applies it?

Hint: needs_quiet_power comes from learner needs, while R5 also requires the room’s three properties.

Feedback: all five inputs support R4 then R5. Without quiet_A, only needs_quiet_power follows and recommend_A is unsupported. R5 belongs to the knowledge base; the inference engine applies it to working memory. The optional program’s generic missing-property message asks the user to check remaining needs/properties; it does not infer noisy.

Offline fallback: use the exact rules and expected trace in this chapter. The program output capture below shows the assistant-run demonstration, not a teammate review.

Review: Test Bank TF16-TF18, MC15-MC17 and OE05.

### Captured demonstration output

The following excerpt comes from executing the supplied Python program on 30 October 2026. It is a reproducible assistant check.

```text
All five facts
Inputs: open_A, power, power_A, quiet, quiet_A
R4: power AND quiet -> needs_quiet_power
R5: needs_quiet_power AND open_A AND power_A AND quiet_A -> recommend_A
Room A is supported by the current facts and rules.

Missing availability
Inputs: power, power_A, quiet, quiet_A
R4: power AND quiet -> needs_quiet_power
Availability is unknown. Ask: Is room A open?

Known closed
Inputs: closed_A, power, power_A, quiet, quiet_A
R4: power AND quiet -> needs_quiet_power
Room A is known closed; these rules do not support recommending it.

Conflicting status
Inputs: closed_A, open_A, power, power_A, quiet, quiet_A
Validation: Conflicting status: room A cannot be open and closed in this model.
```

### Chapter 5 quiz

Attempt these before opening the answers below. Give reasons where requested.

1. What is the difference between the knowledge base, working memory, and inference engine?
2. With the five shown input facts, which intermediate fact and final recommendation are derived?
3. If open_A is absent, what can R4 still derive, and why can R5 not produce recommend_A?
4. Why should an engine avoid repeatedly adding an already-known fact? What extra policy is needed if several rooms qualify?

Concept sources: [Source 7][Source7], [Source 4][Source4], [Source 10][Source10]. The learner/room examples and diagrams are original teaching models.


<details>
<summary>Reveal quiz answers</summary>

1. The knowledge base holds general knowledge such as rules; working memory holds case facts; the engine applies the rules.
2. R4 derives needs_quiet_power. With all A properties established, R5 derives recommend_A.
3. R4 derives needs_quiet_power. R5 lacks its required open_A condition, so its conclusion is unsupported.
4. Duplicate handling avoids useless repeated work. Ranking or presenting multiple candidates needs an explicit selection policy.

</details>

## Chapter 6: Test, explain, and improve

Outcome: Design normal, missing-information, inconsistent-input, and update tests; explain the limits of a reasoning trace.

Vocabulary before you start. A test case specifies starting inputs and an expected result. An explanation trace records the supporting facts and reasoning steps; coverage describes which situations the model or tests address.

Goal: compare actual results with expectations and look for missing cases.

### 6.1 Start with a concrete expected result

A test specifies the initial facts, rules or policy, and expected output. Decide the expectation independently of the program’s output. Test rule logic as well as input validation and the displayed explanation.

- All five case-study facts: Derive needs_quiet_power and recommend_A.
- No open_A fact: Do not derive recommend_A through R5; ask for status.
- Both open_A and closed_A: Flag the inconsistent input under our validation policy.
- Replace open_A with closed_A: Recompute; do not retain the old R5 recommendation.


### 6.2 Keep rules and inputs consistent

Contradictory room-status inputs should be noticed rather than silently resolved. This adviser uses a validation rule that rejects “open” and “closed” together. If multiple valid recommendations remain, decide how to show or rank them.

Save the case that exposed the bug. A regression test reruns a useful case after later changes. Example: when availability changes, confirm that a recommendation derived from old facts disappears after recomputation.

Goal: explain where symbolic methods help, and what their explanations cannot guarantee.

- Explicit rules are inspectable: Writing and maintaining enough rules takes effort.
- Reasoning can show a clear trace: A clear trace can still use mistaken premises.
- Domain constraints are expressible: Unrepresented situations may fall outside coverage.
- Rules can be edited directly: Changes can interact with other rules unexpectedly.


### 6.3 Symbols need a connection to the world

A symbol such as quiet_A means little without a way to establish what counts as quiet and whether room A meets it now. Ambiguous meanings and stale facts can defeat a technically correct rule chain. The application should show missing support and accept corrections.

- Specify: Write the expected result.; Run: Obtain the actual result.; Compare: Explain a match or investigate a difference.


### 6.4 Symbolic and learned methods can cooperate

A learned component is a model whose behaviour is fitted from data. As an original design extension, a symbolic component could check policy rules while a learned component estimates a property from data. These approaches are not mutually exclusive. If a sensor model estimates room noise, treat the estimate and its uncertainty appropriately rather than pretending it is an infallible logical fact.

Final self-check. Can you state the software’s purpose, define its symbols, trace a rule, name a missing fact, and design a test that could reveal an error? If so, you can explain the core of this module.

### Activity 6: Catch the stale recommendation

Goal: design tests that reveal missing support, conflicts and stale conclusions.

Preparation: R4/R5, the five full-case input facts, paper, and optionally the supplied Python example.

Task: write expected outcomes for four cases before running: all five facts; remove open_A; supply open_A and closed_A together; and replace open_A with closed_A after an earlier successful case. Trace or run them. Propose one improvement and a test that would check it.

Observation: compare actual and expected outcomes. Keep the before/after input sets and note whether recommend_A remains after support changes.

Reflection: what does a passing logic test establish, and what must still be checked about the real room? How could timestamps help?

Hint: clear derived facts and recompute each fresh case. The explicit validation policy rejects contradictory room status.

Feedback: the full case supports recommend_A; missing availability prompts a question; contradictory status is rejected; known closed must not retain the previous recommendation. A plausible improvement displays when room facts were last checked and requests confirmation when they are stale. A clear trace alone does not verify the world.

Review: Test Bank TF19-TF20, MC18-MC20 and OE06.

### Chapter 6 quiz

Attempt these before opening the answers below. Give reasons where requested.

1. For the case-study rules, what should happen when open_A is missing? How is this different from known closed_A?
2. Under the stated validation policy, what should happen if both open_A and closed_A are supplied?
3. Why does an explanation trace not guarantee that the suggested room is actually suitable now?
4. Name one strength and one limitation of symbolic AI. Give one sensible role for a learned component alongside rules.

Concept sources: [Source 1][Source1], [Source 7][Source7]. The learner/room examples and diagrams are original teaching models.


<details>
<summary>Reveal quiz answers</summary>

1. Missing status calls for more information. Known closed_A supplies negative availability information; R5 still lacks open_A.
2. Flag or reject the inconsistent case before presenting a status-dependent recommendation.
3. The premises may be wrong, stale, or poorly defined even if the derivation follows its rules correctly.
4. Example: inspectable rules, but costly maintenance. A learned model could estimate noise while rules check stated constraints.

</details>

## Glossary

- Software: Programs and supporting instructions/data that perform tasks.
- Algorithm: Clear steps for solving a specified task.
- Symbol: A defined representation of an entity, property, or idea.
- Fact: A statement accepted for the current reasoning case.
- Predicate: A named property or relationship with arguments.
- Knowledge base: Stored represented knowledge, including rules or facts.
- Inference: Deriving a conclusion using supported reasoning steps.
- Rule: An explicit relationship between conditions and a conclusion.
- Forward chaining: Starting with facts and deriving their consequences.
- Backward chaining: Starting with a goal and seeking its required support.
- Working memory: The facts held for the current case.
- Inference engine: The procedure that applies knowledge to case facts.
- State: A description of the relevant situation in a search model.
- Goal test: A check that a target condition has been reached.
- Precondition: A condition that must hold before an action is applied.
- Effect: A modelled change caused by an action.
- Expert system: A system applying domain knowledge to a bounded task.
- Regression test: A retained test used to detect a returning defect.
- Premise: A condition used to support an inference.
- Subgoal: A smaller goal that supports another goal.
- Frontier: Search states or partial paths still waiting to be explored.
- Boolean: A true-or-false value.
- Pseudocode: A readable algorithm description independent of one programming language.


## References

These sources support the underlying concepts. The worked room examples, activities, lists of expected outcomes, and diagrams were written for this module; no source illustrations or textbook passages were copied. Sources reopened and checked for the relevant concepts on 29 October 2026. Older course editions are identified deliberately. References explain the concepts; the room rules and validation policies are original, simplified teaching choices.

- Source 1. Quiroz-Vázquez, Camilo. IBM Think, *What is software development?* Software types, user needs, development stages, and testing. https://www.ibm.com/think/topics/software-development
- Source 2. Malan, David J. Harvard CS50x 2025, *Lecture 0*, sections on inputs/outputs, algorithms, pseudocode, and Boolean expressions. https://cs50.harvard.edu/x/2025/notes/0/
- Source 3. UC Berkeley CS 188, *10.3 Propositional Logic*. Propositions, truth assignments, and logical connectives. https://inst.eecs.berkeley.edu/~cs188/textbook/logic/propositional.html
- Source 4. UC Berkeley CS 188, *10.6 Forward Chaining*. Applying supported implication rules to add conclusions. https://inst.eecs.berkeley.edu/~cs188/textbook/logic/forward.html
- Source 5. Harvey, Brian. UC Berkeley, *Reasoning with Computers*, section “Forward and Backward Chaining”. Directions of reasoning and the need to state an inference system's limits. https://people.eecs.berkeley.edu/~bh/logic.html
- Source 6. UC Berkeley CS 188, *1.3 Uninformed Search*. Frontiers, breadth-first and depth-first exploration, and equal-cost conditions for BFS optimality. https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html
- Source 7. UC Berkeley CS 188, *10.1 A Knowledge Based Agent*. Knowledge bases and drawing conclusions from represented knowledge. https://inst.eecs.berkeley.edu/~cs188/textbook/logic/knowledge.html

- Source 8. UC Berkeley CS 188, *10.7 First Order Logic*. Objects, predicates, arguments, and variables. https://inst.eecs.berkeley.edu/~cs188/textbook/logic/first-order-logic.html
- Source 9. Poole, David, and Alan Mackworth. *Artificial Intelligence: Foundations of Computational Agents*, first edition, section 8.2, “Forward Planning”. States, action preconditions/effects, and plans. https://artint.info/html1e/ArtInt_206.html
- Source 10. Giarratano, Joseph C. *CLIPS 6.4 User’s Guide*, “Just the Facts” and “Following the Rules”. Rule-based expert systems, facts, and inference engines. https://www.clipsrules.net/documentation/v642/ug642.pdf

[Source1]: https://www.ibm.com/think/topics/software-development
[Source2]: https://cs50.harvard.edu/x/2025/notes/0/
[Source3]: https://inst.eecs.berkeley.edu/~cs188/textbook/logic/propositional.html
[Source4]: https://inst.eecs.berkeley.edu/~cs188/textbook/logic/forward.html
[Source5]: https://people.eecs.berkeley.edu/~bh/logic.html
[Source6]: https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html
[Source7]: https://inst.eecs.berkeley.edu/~cs188/textbook/logic/knowledge.html

[Source8]: https://inst.eecs.berkeley.edu/~cs188/textbook/logic/first-order-logic.html
[Source9]: https://artint.info/html1e/ArtInt_206.html
[Source10]: https://www.clipsrules.net/documentation/v642/ug642.pdf
