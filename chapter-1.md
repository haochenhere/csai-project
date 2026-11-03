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
