## Chapter 2: Symbols, facts, and logic

**Outcome:** Define the symbols used in a small knowledge base and correctly evaluate AND, OR, NOT, and implication direction.

**Vocabulary before you start.** A **symbol** is a defined representation. A **Boolean** condition evaluates to true or false when its inputs are specified. A predicate’s **arguments** are the values inside its parentheses, in a meaningful order.

**Goal: turn everyday statements into symbols whose meanings are clear.**

### 2.1 What is symbolic AI?

Symbolic AI represents relevant things, relationships, and rules explicitly, then manipulates that representation through reasoning or search. The symbols are a model of a situation. Define meanings such as “quiet” precisely.

| Represent | Reason | Explain |
| --- | --- | --- |
| Define symbols and facts. | Apply rules or search procedures. | Show the conclusion and its support. |

### 2.2 Facts can describe relationships

A **fact** is a statement accepted for the current case. A **predicate** names a property or relationship. Enrolled(Mina, AI101) says that Mina is enrolled in AI101; argument order is part of its meaning.

```mermaid
flowchart LR
    mina["Mina: learner"]
    course["AI101: course"]
    room["R2: room"]
    mina -->|enrolled in| course
    course -->|taught in| room
```

Mina is enrolled in AI101; AI101 is taught in room R2.

*Figure: Mina is enrolled in AI101; AI101 is taught in room R2. Original diagram.*

### 2.3 Use a small knowledge base

A **knowledge base** stores represented knowledge such as facts and rules. A rule with a variable can apply to several individuals: Enrolled(x, AI101) → CanReadNotes(x). With Mina’s enrolment fact, substitute Mina for x.

**Goal: read Boolean conditions and avoid reversing an implication.**

**Concept sources:** [R3][R3], [R7][R7].
