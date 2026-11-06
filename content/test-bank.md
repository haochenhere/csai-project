# Study Space Detectives: Test Bank V1.0

Team DLLM · Software and Symbolic AI · 30 October 2026

20 True/False, 20 single-answer multiple-choice and 6 extended-response questions. Questions come first; explained answers follow. Topic labels refer to the six chapters of the guide. Suggested scoring: 1 mark per TF, 2 per MC and 8 per open response (108 total). Scoring is a team teaching choice.

## Common information

R1: quiet AND solo -> suitable. R2: suitable AND open -> recommend. quiet describes a learner need, solo describes studying alone, open means the modelled quiet room is known open. The model assumes a quiet-room type. Missing facts are not automatically false.

## A. True/False

TF01 · Chapter 1. An operating system is system software.

True / False: __________

TF02 · Chapter 1. An algorithm and a program are always the same artifact.

True / False: __________

TF03 · Chapter 1. A test should have an expected outcome before the program is run.

True / False: __________

TF04 · Chapter 2. Enrolled(Mina, AI101) and Enrolled(AI101, Mina) have the same meaning under Enrolled(person, course).

True / False: __________

TF05 · Chapter 2. True OR True is true when OR is inclusive.

True / False: __________

TF06 · Chapter 2. A AND B is true whenever either A or B is true.

True / False: __________

TF07 · Chapter 2. From only A implies B and B, we may conclude A.

True / False: __________

TF08 · Chapter 3. Forward chaining begins with available facts and adds supported consequences.

True / False: __________

TF09 · Chapter 3. With quiet and solo only, R1 can derive suitable but R2 lacks open.

True / False: __________

TF10 · Chapter 3. In this module, missing open proves closed.

True / False: __________

TF11 · Chapter 3. Backward chaining begins by assuming its target conclusion is already a fact.

True / False: __________

TF12 · Chapter 4. A search removal order is always a valid path through the graph.

True / False: __________

TF13 · Chapter 4. BFS can return a fewest-action path when all actions have equal cost.

True / False: __________

TF14 · Chapter 4. DFS always returns a fewest-action solution.

True / False: __________

TF15 · Chapter 4. An action can be applied in our planning model only when all its preconditions are established.

True / False: __________

TF16 · Chapter 5. Working memory contains the current-case facts.

True / False: __________

TF17 · Chapter 5. The learner fact quiet automatically proves the room property quiet_A.

True / False: __________

TF18 · Chapter 5. Our positive-rule engine avoids re-adding a conclusion that is already known.

True / False: __________

TF19 · Chapter 6. A valid reasoning trace guarantees that every real-world input was accurate.

True / False: __________

TF20 · Chapter 6. After open_A changes to closed_A, the adviser should recompute from current inputs.

True / False: __________

## B. Multiple choice

Select exactly one answer for each question.

MC01 · Chapter 1. Which item is hardware?

A. The study-space application

B. The operating system

C. The physical screen

D. The rule file

MC02 · Chapter 1. Which requirement handles unknown room availability?

A. Always recommend the first room

B. Ask whether the room is open

C. Treat every missing fact as true

D. Keep the last recommendation

MC03 · Chapter 1. Which sequence describes the adviser?

A. Output, input, guessing

B. Input needs and room facts, apply rules, show candidate and reasons

C. Hardware, software, no output

D. Recommendation, invent facts, display rules

MC04 · Chapter 2. What does Enrolled(Mina, AI101) express under Enrolled(person, course)?

A. AI101 is a person

B. Mina teaches every course

C. Mina is enrolled in AI101

D. Mina is the name of a room

MC05 · Chapter 2. For A=true and B=false, which triple is A AND B, A OR B, NOT A?

A. True, True, False

B. False, True, False

C. False, False, True

D. True, False, True

MC06 · Chapter 2. A implies B. A is established. Which step is supported?

A. Infer B

B. Infer NOT B

C. Infer that B implies A

D. Infer every other statement

MC07 · Chapter 2. Which statement best describes a knowledge base?

A. A monitor displaying results

B. Stored represented knowledge such as facts and rules

C. Only the current user interface

D. A guarantee that all inputs are true

MC08 · Chapter 3. R1: quiet AND solo -> suitable. R2: suitable AND open -> recommend. Starting with quiet, solo, open, what follows?

A. recommend only, with no support

B. suitable, then recommend

C. closed, then recommend

D. No new facts

MC09 · Chapter 3. With only solo and open, which missing condition blocks the first rule?

A. recommend

B. open

C. quiet

D. solo

MC10 · Chapter 3. To prove recommend by backward chaining, which subgoals does R2 create?

A. quiet and closed

B. suitable and open

C. recommend and recommend

D. power and quiet_A

MC11 · Chapter 4. Graph edges are S->A, S->B, A->G, B->C, C->G. BFS chooses A before B and tests on removal. What path is returned?

A. S-A-G

B. S-A-B-G

C. S-B-G

D. S-C-G

MC12 · Chapter 4. Using the same graph, after removing S then A, what is the BFS queue?

A. [G, B]

B. [A, G]

C. [B, G]

D. [C, G]

MC13 · Chapter 4. What first path may DFS find if it chooses B before A?

A. S-B-C-G

B. S-A-G only

C. S-G

D. S-A-B-C-G

MC14 · Chapter 4. Walk requires at_entrance and desk_free. Plug requires at_desk and socket_working. What prevents Plug as the first action from the entrance?

A. The goal has been reached

B. at_desk is not yet established

C. Every action must be repeated

D. BFS always forbids plugging in

MC15 · Chapter 5. Which component applies the general rules to case facts?

A. The hardware label

B. The inference engine

C. The reference list

D. The student name

MC16 · Chapter 5. R4: quiet AND power -> needs_quiet_power. Which inputs can trigger R4?

A. quiet_A and power_A

B. open_A and power

C. quiet and power

D. recommend_A only

MC17 · Chapter 5. R5 also requires open_A, quiet_A and power_A. If quiet_A is missing, what is justified?

A. recommend_A because the learner wants quiet

B. No R5 recommendation until the missing support is established

C. The room is definitely noisy

D. Delete R4

MC18 · Chapter 6. Our validation policy receives both open_A and closed_A. What should happen?

A. Choose whichever was typed first

B. Ignore both and recommend

C. Reject or flag the conflicting case

D. Treat it as a new kind of room

MC19 · Chapter 6. Which is a regression test?

A. Repeating a useful changed-status case after a code revision

B. Counting file names

C. Always using only the easiest case

D. Copying actual output as the expected answer

MC20 · Chapter 6. Which design combines learned and symbolic methods sensibly?

A. Treat every sensor estimate as infallible

B. Estimate noise from data, then apply explicit constraints while handling uncertainty

C. Replace all facts with random labels

D. Use a rule trace as proof that the microphone is accurate

## C. Extended response

Write more than 100 words per response, or equivalent reasoning through labelled diagrams, calculations or worked steps. Use additional paper if needed.

OE01 · Chapter 1. Design Mina’s study-space adviser on paper. Specify two inputs, processing, an output, an unknown-availability requirement, and two tests with expected results. Explain why an algorithm and its implementation are different. Use more than 100 words or equivalent annotated design and worked test steps.

OE02 · Chapter 2. Mina writes Enrolled(person, course), the fact Enrolled(Mina, AI101), and the rule Enrolled(x, AI101) -> CanReadNotes(x). Explain the derivation, argument order, and why CanReadNotes(Mina) alone would not prove enrolment. Give a new example of an AND condition. Use more than 100 words or equivalent worked reasoning.

OE03 · Chapter 3. Use R1: quiet AND solo -> suitable and R2: suitable AND open -> recommend. Compare forward and backward reasoning for initial facts quiet, solo, open. Then remove open and explain exactly what changes. Discuss what the trace does and does not establish. Use more than 100 words or equivalent labelled traces.

OE04 · Chapter 4. Use directed edges S->A, S->B, A->G, B->C, C->G with equal costs. Trace BFS with A before B, discovery on enqueue and goal test on removal. Compare DFS choosing B first. Explain why exploration order differs from a path. Then evaluate Walk followed by Plug using the preconditions in Chapter 4. Use more than 100 words or equivalent queues and state transitions.

OE05 · Chapter 5. Design an expert-system explanation using R4: quiet AND power -> needs_quiet_power and R5: needs_quiet_power AND open_A AND quiet_A AND power_A -> recommend_A. Separate the knowledge base, working memory, engine and interface. Compare the full case with missing quiet_A. Explain how your design prevents stale conclusions. Use more than 100 words or equivalent architecture and traces.

OE06 · Chapter 6. Audit the adviser using normal, missing-information, conflicting-status and updated-status cases. For each, state an expected outcome before running. Explain one strength, two limitations and a realistic improvement. Use more than 100 words or equivalent test table plus justified analysis.

# Answer key

Accept equivalent valid reasoning. The key below is an AI-assisted checked draft; the required review by another team member remains pending.

## True/False answers

TF01: True. It manages resources and supports applications.

TF02: False. An algorithm describes steps; a program implements a design in a language.

TF03: True. The expectation comes from the requirement, so it can reveal a faulty result.

TF04: False. Argument positions have defined roles; reversing them changes the statement.

TF05: True. Inclusive OR requires at least one true input and permits both.

TF06: False. Both conditions must be true.

TF07: False. The implication supplies a direction from A to B, not its converse.

TF08: True. It applies rules whose conditions have been established.

TF09: True. R1 needs quiet and solo; R2 also needs open.

TF10: False. Absence of support is not an explicit statement of the opposite.

TF11: False. It seeks supporting rules and facts for that goal.

TF12: False. Exploration may move between alternative branches; reconstruct the returned path through parent links.

TF13: True. Its breadth-first order reaches a shallowest goal under the stated search conditions.

TF14: False. It can reach a longer solution on the first branch it explores.

TF15: True. The action model specifies the required starting conditions.

TF16: True. The knowledge base contains general rules; the engine applies them.

TF17: False. A learner need and a room property refer to different things.

TF18: True. The set of facts contains no duplicates; avoiding repeated additions prevents useless work.

TF19: False. A derivation can correctly use stale or mistaken premises.

TF20: True. Otherwise an unsupported old recommendation could remain.

## Multiple-choice answers

MC01: C. The screen is physical equipment; the other options describe software or stored knowledge.

MC02: B. Ask for the missing condition before relying on it.

MC03: B. The processing step connects supplied inputs to an explained result.

MC04: C. The predicate has a learner argument followed by a course argument.

MC05: B. AND needs both, inclusive OR needs at least one, and NOT reverses A.

MC06: A. The rule supports its conclusion when its premise is established.

MC07: B. It stores knowledge in a representation the system can use.

MC08: B. R1 supplies suitable, allowing R2 to use it with open.

MC09: C. R1 requires quiet as well as solo; R2 then lacks suitable.

MC10: B. Those are exactly the conditions of R2.

MC11: A. G is first discovered from A; S-A-B-G is not even a path because A->B is absent.

MC12: C. Removing S enqueues A,B. Removing A leaves B and appends G.

MC13: A. It can follow the B branch deeply before considering A.

MC14: B. Walk first establishes at_desk when its own preconditions hold.

MC15: B. The inference engine performs the reasoning procedure.

MC16: C. These are the learner-need conditions actually named by R4.

MC17: B. The rule requires the room property. Missing quiet_A does not prove its opposite.

MC18: C. The stated program policy rejects inconsistent status before reasoning.

MC19: A. A retained case can detect a defect returning after a change.

MC20: B. A learned estimate may inform a symbolic decision, but its uncertainty and meaning still matter.

## Extended-response sample answers

### OE01 · Chapter 1

Mina supplies whether she needs quiet and power. The application also obtains current room status and properties; it should not infer these from her wishes. Processing checks the accepted inputs against explicit room rules. The output is a candidate with its supporting facts, or a question identifying missing information. A requirement is that unknown availability must lead to a request for status before any availability-dependent recommendation. In one test, all required learner needs and room properties are supplied and the room is open, so the expected result is a supported candidate with its trace. In a second test, availability is absent, so the expected result is a question rather than a guessed status. An algorithm describes these steps independently of a language. A program implements them and must still be tested against the requirements.

Suggested marking: 2 marks for coherent inputs/process/output; 2 for the missing-data requirement; 2 for distinct tests and expectations; 2 for algorithm/program reasoning.

### OE02 · Chapter 2

The predicate Enrolled represents a relationship with a person in the first argument and a course in the second. The fact therefore says that Mina is enrolled in AI101. The variable x in the rule can be replaced by Mina. The instantiated condition Enrolled(Mina, AI101) is supported by the fact, so the rule derives CanReadNotes(Mina). Reversing the arguments would change their roles and would not express the same enrolment fact under this definition. If we know only that Mina can read the notes, enrolment does not follow: a separate rule might grant access to a guest. The implication gives one sufficient route, not an equivalence. An AND example is ticket AND gate_open -> may_enter. Both conditions must be established; possessing a ticket alone does not satisfy that rule.

Suggested marking: 2 for predicate roles; 2 for substitution and derivation; 2 for implication direction; 2 for a correct AND example and explanation.

### OE03 · Chapter 3

Forward chaining starts with quiet, solo and open. R1 has both conditions and adds suitable. R2 then has suitable and open, so it adds recommend. Backward chaining starts with the goal recommend, finds R2 and creates the subgoals suitable and open. R1 can support suitable from quiet and solo, while open is checked directly against the initial facts. Both procedures use the same meaning of the two rules. After open is removed, the case must restart from the remaining inputs. R1 still adds suitable, but R2 lacks open and cannot support recommend. The adviser should ask about availability. It should neither retain the previous recommendation nor claim the room is closed. The trace explains support within this simplified quiet-room model; it does not verify the real-world truth or freshness of the initial facts.

Suggested marking: 2 for forward trace; 2 for backward subgoals; 2 for missing-input behaviour; 2 for limits and fresh-case reasoning.

### OE04 · Chapter 4

BFS begins with S in the queue. Removing S enqueues A and B. Removing A leaves B and appends G, so the queue is B,G. Removing B appends C, giving G,C. Removing G satisfies the goal. The removal order is S,A,B,G, while the reconstructed path is S,A,G with two actions. The removal order visits alternatives and is not itself a path because the graph has no A-to-B edge. DFS choosing B first can return S,B,C,G with three actions. BFS finds a fewest-action solution here because all costs are equal. For the desk plan, initial facts at_entrance, desk_free and socket_working support Walk. Walk replaces at_entrance with at_desk; then Plug can add laptop_plugged. Removing socket_working blocks Plug even after a successful walk.

Suggested marking: 2 for BFS queue and path; 2 for exploration/path distinction; 2 for DFS/equal-cost comparison; 2 for planning state changes and missing precondition.

### OE05 · Chapter 5

The knowledge base stores R4 and R5 as general rules. Working memory begins with the current learner needs and room facts. The inference engine checks each rule against those facts, adds new conclusions and records the rules and premises used. The interface collects inputs and presents a candidate with reasons or requests missing information. With quiet, power, open_A, quiet_A and power_A, R4 adds needs_quiet_power and R5 adds recommend_A. If quiet_A is missing, R4 can still fire but R5 cannot. Quiet means the learner wants quiet; it does not supply evidence about the room. The interface should identify the missing property instead of treating the room as quiet or definitely noisy. Each new calculation starts from current input facts and recomputes derived facts. That separation prevents an earlier recommendation from surviving after its supporting facts change.

Suggested marking: 2 for architecture; 2 for full trace; 2 for missing-room-property distinction; 2 for explicit update/recomputation policy.

### OE06 · Chapter 6

In the normal case, all five required facts are present, so the expected trace is R4 followed by R5 and the output supports room A. When open_A is missing, R4 may still fire, but the program should ask about availability and withhold the R5 recommendation. When open_A and closed_A are both present, the stated validation policy should reject the case. For an update, first obtain a recommendation, then replace open_A with closed_A and recompute. The new result must not retain recommend_A. Inspectable rules and traces are a strength because a reviewer can locate the support for a result. Limitations include stale premises and incomplete rules that fail to represent important needs. An improvement is to display when room facts were checked and request confirmation when they are old. Tests of the reasoning cannot alone prove that a physical room is currently suitable.

Suggested marking: 4 for four distinct cases with expectations; 2 for justified strength and limitations; 2 for an improvement tied to the risks.
