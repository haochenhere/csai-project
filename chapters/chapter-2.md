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

- A: T; B: T; A AND B: T; A OR B: T; NOT A: F
- A: T; B: F; A AND B: F; A OR B: T; NOT A: F
- A: F; B: T; A AND B: F; A OR B: T; NOT A: T
- A: F; B: F; A AND B: F; A OR B: F; NOT A: T


### 2.5 IF points in a direction

A → B reads “IF A THEN B”. If A is established and the rule is accepted, infer B. From “enrolled learners can read the notes”, knowing someone can read them does not alone prove enrolment; another rule might also grant access.

Useful example / All required conditions must hold

```text
IF needs_quiet AND room_A_quiet AND room_A_open
THEN room_A_is_a_candidate
```

Worked check: suppose `needs_quiet = true`, `room_A_quiet = true`, and `room_A_open = false`. The three-part AND is false, so the rule does not support a candidate. If all three are true, it supports a candidate. If availability has not been supplied, ask about it before making an availability-dependent recommendation.

Missing is not automatically false. This truth table evaluates fully specified T/F inputs. If room_A_open is absent from our knowledge, it is unknown to us. That is a knowledge gap, not a third value in this table. Do not infer “closed” without a stated policy or evidence.

### Activity 2: Translate and evaluate

Write three clear facts about a fictional learner and room. Create a rule joining two facts with AND. Evaluate it when A is true and B is false, then when both are true. Explain what you can say if B has not been supplied at all.

Expected outcome: Example: quiet_needed, room_A_quiet, room_A_open. An AND condition is false for T/F and true for T/T. If an input is missing, obtain it rather than silently replacing it with false.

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
