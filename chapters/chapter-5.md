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

### Activity 5: Build the adviser with cards

Make five fact cards: quiet, power, open_A, quiet_A, power_A. Write R4 and R5 from this chapter on separate cards. Apply them and draw the explanation chain. Remove open_A and rerun from the original remaining inputs. Write the next question the app should ask.

Expected outcome: All five inputs support R4 then R5. Without open_A, only needs_quiet_power is added. Ask “Is room A open?” Recompute from current inputs rather than retaining an outdated recommendation.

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