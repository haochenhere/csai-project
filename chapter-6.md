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

### Activity 6: Audit and improve the adviser

Create four test cases: all facts present, one required fact missing, contradictory room status, and a changed status after an earlier recommendation. Write the expected result before tracing. Add one improvement, such as showing fact timestamps or asking a clearer question.

Expected outcome: Expect a recommendation only with the required support. Ask on missing status; flag contradictory status; recompute after updates. An improvement is to show when each room fact was last checked.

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
