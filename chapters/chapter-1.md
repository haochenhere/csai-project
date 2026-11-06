# Software + Symbolic AI

Version 1.0 - substantive Markdown learning module

This draft uses seven original diagrams in the accompanying `assets/` folder. Keep the folders together when uploading or downloading. Each chapter includes a paper activity, a quiz, and explained answers. On GitHub, click “Reveal quiz answers” after attempting the questions.

Audience: beginners who can follow ordinary IF/THEN instructions. No programming language is required. A Boolean value means true or false. Pseudocode is a readable plan for a program, rather than code in one particular language.

Topic in one sentence: software is the program and supporting instructions/data used to perform a task; symbolic AI represents knowledge explicitly and reasons over that representation.

Status: AI-assisted draft for the project team to review, personalise, and be ready to explain. All six chapters below are drafted. The required review by another team member remains pending. See the [module outline and development status](module-outline.md) and [review record](../docs/review-and-use.md). This revision was prepared on 29 October 2026; it does not establish what was submitted by the 24 October deadline.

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

### Activity 1: Design an app on paper

Sketch a study-space adviser screen. Label two inputs and one output. Write a requirement for missing room-status information. Invent a test: give the input values and predict the exact message or action. Explain your design aloud.

Expected outcome: Example inputs: quiet needed and room status. Output: recommendation with reasons. If status is missing, ask “Is room A open?” before issuing an availability-dependent recommendation.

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
