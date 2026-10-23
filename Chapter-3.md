## Chapter 3: Reasoning with rules

**Outcome:** Trace forward and backward reasoning, identify missing support, and explain why a conclusion was reached.

### 3.1 The reasoning task and vocabulary

We want a study-space adviser to decide whether the rules support a recommendation. A **fact** is a statement accepted for this case. A **rule** relates conditions to a conclusion. **Inference** means deriving a conclusion by an accepted reasoning step. A **premise** is a supporting condition; a **conclusion** is what follows when the rule is applied.

Here is the complete vocabulary for this example. Nothing else is needed to complete the activity.

| Symbol | Meaning in this lesson |
| --- | --- |
| `quiet` | The learner needs a quiet place. |
| `solo` | The learner will study alone. |
| `open` | The modelled quiet room is known to be open. |
| `suitable` | The needs fit the type of quiet room under R1. |
| `recommend` | The recommendation is supported under R2. |

The distinction matters: `quiet` describes a learner's need; it does not itself establish that any real room is quiet. These are deliberately simplified room-selection rules.

```text
R1: IF quiet AND solo THEN suitable
R2: IF suitable AND open THEN recommend
```

The general reasoning pattern is: if a rule's conditions are established, its conclusion may be added. For `A → B`, knowing A supports B. Knowing B alone does not establish A. [R3] [R4]

### 3.2 Worked example: forward chaining

**Forward chaining** begins with available facts and derives supported consequences. Start with exactly these inputs:

```text
quiet, solo, open
```

1. Check R1. Both `quiet` and `solo` are known, so add `suitable`.
2. Keep the original facts. The known facts are now `quiet`, `solo`, `open`, and `suitable`.
3. Check R2. Both `suitable` and `open` are now known, so add `recommend`.
4. Check whether anything else can be added. No new conclusion remains in this two-rule example, so stop.

```mermaid
flowchart TD
    quiet["Known: quiet"] --> r1["R1: quiet AND solo imply suitable"]
    solo["Known: solo"] --> r1
    r1 --> suitable["Derived: suitable"]
    suitable --> r2["R2: suitable AND open imply recommend"]
    openRoom["Known: open"] --> r2
    r2 --> result["Derived: recommend"]
```

| Step | Rule checked | Conditions established? | New fact | Why? |
| --- | --- | --- | --- | --- |
| Start | None | Initial inputs supplied | None | No rule has fired yet. |
| 1 | R1 | `quiet`: yes; `solo`: yes | `suitable` | Both required inputs hold. |
| 2 | R2 | `suitable`: yes; `open`: yes | `recommend` | R1 supplied the intermediate fact. |
| 3 | R1 and R2 | No new conclusion | None | Re-adding known facts is unnecessary. |

The **proof trace** is the recorded chain of supporting facts and rules: `quiet` and `solo` support `suitable` via R1; `suitable` and `open` support `recommend` via R2. This is an explanation of the model's derivation. It is not evidence that every input fact is true in the real world.

### 3.3 Change one input: what if open is missing?

Restart from the current inputs `quiet` and `solo`; do not keep a recommendation from an earlier case.

| Check | Outcome |
| --- | --- |
| R1 needs quiet and solo. | Both are known: add `suitable`. |
| R2 needs suitable and open. | `open` is missing: R2 cannot add `recommend`. |
| Can we say the room is closed? | No. The missing statement does not establish its opposite. |
| What should the interface do? | Ask “Is the quiet room open?” or report missing support. |

In this lesson, **unknown** means that the knowledge base does not establish the needed statement or its opposite. It describes our information, not a third truth value in the earlier Boolean truth table. We do not adopt an unstated “anything unproved is false” policy.

### 3.4 Worked example: backward chaining

**Backward chaining** begins with a goal and looks for support. The goal is `recommend`.

1. Find a rule that concludes `recommend`: R2.
2. R2 requires both `suitable` and `open`; these become **subgoals**, meaning smaller goals needed to support the main goal.
3. To support `suitable`, find R1. It requires `quiet` and `solo`.
4. Check whether `quiet` and `solo` are input facts. If they are, R1 supports `suitable`.
5. Check `open`. If it is supplied, R2 supports the main goal. If it is missing, obtain that information or report the proof gap.

```mermaid
flowchart TD
    goal["Goal: recommend"] --> r2["Use R2: establish BOTH conditions"]
    r2 --> suitable["Subgoal: suitable"]
    r2 --> openRoom["Subgoal: open; check fact or ask"]
    suitable --> r1["Use R1: establish BOTH conditions"]
    r1 --> quiet["Check fact: quiet"]
    r1 --> solo["Check fact: solo"]
```

Forward and backward chaining describe different directions of reasoning, not different meanings of these two rules. Backward reasoning is useful when one particular question is the focus. [R5]

### 3.5 Common mistakes and how to detect them

| Mistake | Counterexample or correction |
| --- | --- |
| Apply an AND rule when only one condition is known. | `quiet` alone does not satisfy R1. `solo` is also required. |
| Treat the conclusion as proof of its premise. | `A → B` and B do not establish A; another rule could also support B. |
| Treat a missing fact as its opposite. | Missing `open` is not a fact `closed`. |
| Keep conclusions after changing the original inputs. | For this simple design, clear derived facts and recompute from current inputs. |
| Trust a result because its explanation is neat. | A valid derivation can still start from a false room-status fact. |

### 3.6 Learner activity: become the inference engine

**Materials:** five labelled cards (`quiet`, `solo`, `open`, `suitable`, `recommend`), two rule cards, and paper.

1. Write R1 and R2 exactly as above. Place only `quiet`, `solo`, and `open` in the initial-facts area.
2. Apply supported rules. For each new card, write the rule ID and the facts that allowed it.
3. Start a fresh case with `quiet` and `solo`, leaving out `open`. Record what follows and the next question the software should ask.
4. Start another fresh case with `solo` and `open`, leaving out `quiet`. Identify the earliest blocked rule.
5. Explain the goal `recommend` backwards, identifying every required input.
6. **Transfer:** add R3: `group AND group_room_open → recommend_group_room`. With only `group`, explain what is missing.

**Expected outcomes and reasoning:**

- Case 1: R1 adds `suitable`, then R2 adds `recommend`; every step has both required conditions.
- Case 2: R1 adds `suitable`; R2 lacks `open`. Ask about room status. Do not label the room closed.
- Case 3: R1 lacks `quiet`, so it cannot add `suitable`; R2 consequently lacks that intermediate support. `solo` and `open` alone are insufficient under these rules.
- Backward explanation: `recommend` needs `suitable` and `open`; `suitable` needs `quiet` and `solo`.
- Transfer: `group_room_open` is required for R3. `group` alone does not support `recommend_group_room`.

**Understanding check:** change the words while keeping the logical structure. Explain why “has a ticket AND gate is open → may enter” still requires both conditions.

### Chapter 3 quiz

Attempt these before reading the answer key. Give reasons where requested.

1. With facts quiet, solo, open and the two displayed rules, which new facts follow, and in what dependency order?
2. How does backward chaining begin differently from forward chaining?
3. If open is missing, which rule is blocked? Does this prove that the room is closed?
4. What should a useful explanation record, and why does an explanation not by itself guarantee a true real-world conclusion?

**Concept sources:** [R4], [R5]. The learner/room examples and diagrams are original teaching models.
