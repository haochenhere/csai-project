 # Software + Symbolic AI
Version 1.0 - substantive Markdown learning module

**Audience:** beginners who can follow ordinary IF/THEN instructions. No programming language is required. A **Boolean** value means true or false. **Pseudocode** is a readable plan for a program, rather than code in one particular language.

**Topic in one sentence:** software is the program and supporting instructions/data used to perform a task; symbolic AI represents knowledge explicitly and reasons over that representation.

**Status:** AI-assisted draft for the project team to review, personalise, and be ready to explain. The content checks are recorded separately; the required review by another team member is still pending. The package addresses the visible C and D instructions in the supplied screenshots, not any assignment sections that were not shown.
 
 ## Learning outcomes
O
By the end, a learner should be able to:

1. Distinguish an application, system software, and hardware; specify an input, output, and test.
2. Define the symbols used in a small knowledge base and correctly evaluate AND, OR, NOT, and implication direction.
3. Trace forward and backward reasoning, identify missing support, and explain why a conclusion was reached.
4. Distinguish exploration order from a returned path and check the preconditions of a simple plan.
5. Separate general rules, case facts, and the inference engine in a small expert-system design.
6. Design normal, missing-information, inconsistent-input, and update tests; explain the limits of a reasoning trace.
Study guide draft
Beginner level. Six chapters covering software, knowledge representation, rule-based reasoning, search, expert systems, and testing. The examples use a simple study-space adviser.
 ## Contents
- [Chapter 1: Software foundations](#chapter-1-software-foundations)
- [Chapter 2: Symbols, facts, and logic](#chapter-2-symbols-facts-and-logic)
- [Chapter 3: Reasoning with rules](#chapter-3-reasoning-with-rules)
- [Chapter 4: Search and planning](#chapter-4-search-and-planning)
- [Chapter 5: Build a small expert system](#chapter-5-build-a-small-expert-system)
- [Chapter 6: Test, explain, and improve](#chapter-6-test-explain-and-improve)
- [Quiz answers and explanations](#quiz-answers-and-explanations)
- [Glossary](#glossary)
- [References](#references)

## How to use this module

Read the short explanation, inspect the visual, and predict the worked example before checking it. Complete the activity with paper or cards. Attempt the quiz before reading its answer explanations.

Chapter 3 is the fully developed demonstration topic: its definitions, forward and backward worked examples, visual traces, transfer activity, expected outcomes, and misconception checks form one connected lesson. The other five chapters also contain substantive explanations, worked applications, activities, and answered quizzes.

All learner facts and room names below are fictional. A recommendation means “supported by this small model”, not a verified booking or a guarantee about an actual room.

## Chapter 1: Software foundations

**Outcome:** Distinguish an application, system software, and hardware; specify an input, output, and test.

**Vocabulary before you start.** A **requirement** states expected behaviour or a constraint. **Validation** checks whether inputs meet the stated rules for acceptable data.

**Goal: connect the program you use to the task it performs and the hardware underneath.**

### 1.1 Software and hardware

**Software** includes programs and supporting instructions and data. **Hardware** is the physical equipment that executes instructions. A study-space adviser is software; the phone running it is hardware.

```mermaid
flowchart TD
    app["Application software: browser, game, adviser"]
    system["System software: operating system and device support"]
    hardware["Hardware: processor, memory, storage, devices"]
    app -->|uses support from| system
    system -->|manages and uses| hardware
```

Application software uses system-software support and physical hardware.

*Figure: Application software uses system-software support and physical hardware. Original diagram.*

### 1.2 Inputs become useful outputs

An application accepts input, processes it, and produces output. The operating system supports tasks such as managing files, memory, and devices. Keeping these roles separate makes a system easier to describe.

| Stage | Study-space adviser example |
| --- | --- |
| Input | “I need quiet and a power socket.” |
| Processing | Check the request against room facts and rules. |
| Output | A suggested room and an explanation. |

**Try explaining it.** Point to an app on your device. Name its input, one processing step, and its output. Then name one piece of hardware it uses.

**Goal: distinguish an algorithm from a program, and describe success before building.**

## 1.3 A plan and its implementation

An **algorithm** is a clear plan. A **program** implements it in a programming language. “Collect needs, check facts, suggest a room” describes steps; code implements them.

| Stage | What the learner designs |
| --- | --- |
| Define need | State the expected behaviour. |
| Design | Plan inputs, rules, and outputs. |
| Implement | Express the design in code. |
| Test and improve | Compare expected and actual results, then revise. |

**Software meets symbolic AI.** Symbolic AI represents knowledge explicitly and reasons over it. An if-statement alone does not automatically make an application AI.



### 1.4 Define and test the requirement

A **requirement** describes expected behaviour or a constraint. Example: “When room availability is unknown, ask for its status rather than assuming it is open.” A test gives specific inputs and the expected result.  
 
### Activity 1: Design an app on paper

Sketch a study-space adviser screen. Label two inputs and one output. Write a requirement for missing room-status information. Invent a test: give the input values and predict the exact message or action. Explain your design aloud.

**Expected outcome:** Example inputs: quiet needed and room status. Output: recommendation with reasons. If status is missing, ask “Is room A open?” before issuing an availability-dependent recommendation.

### Chapter 1 quiz

Attempt these before reading the answer key. Give reasons where requested.

1. Classify a study-space app, an operating system, and a physical screen as application software, system software, or hardware.
2. What is the difference between an algorithm and a program? Use the room-adviser task as your example.
3. Name one input, one processing step, and one output for the adviser.
4. Write an expected result for a test in which room availability is unknown. Why should you decide it before running the program?

**Concept sources:** [R1], [R2]. The learner/room examples and diagrams are original teaching models.
   
   [R3] Brookshear, J. G., & Brylow, D. (2020). *Computer science: An overview* (13th ed.). Pearson.
|> **Used in 1.1, 1.2, 1.3**.|
> 1.1: Distinction of hardware, system software, application software; layered computing system model.
> 1.2: Difference between abstract algorithm and concrete implemented program; pseudocode concept.
> 1.3: Input‑process‑output model, requirements, basic software‑testing ideas for simple programs.
















