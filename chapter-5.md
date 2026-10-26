# Chapter 5: Building a Small Expert System

An expert system applies represented domain knowledge to a bounded task. To understand how these systems work, we need to look at how their underlying architecture is structured, how they process rules, and how they handle missing information.[^1]

---

## 1. The Core Architecture

A classic rule-based expert system separates its components into distinct layers rather than mixing everything into a single script.[^1]

- **Knowledge Base:** Stores general, represented domain knowledge—such as rules, axioms, and hierarchies of relations.

- **Working Memory:** Stores current-case facts for a specific session.

- **Inference Engine:** The procedure or reasoning core that applies the rules to the working memory.

- **User Interface:** The mechanism through which a person interacts with the system, collecting user needs and feeding facts into working memory.

Separating knowledge and reasoning makes inspection much easier. For example, changing a room rule in the knowledge base does not require redesigning the user interface. This separation also allows the same inference engine to be reused with different knowledge bases.[^1][^2] However, changes to rules still require rigorous testing.

---

## 2. A Concrete Rule-Based Example: The Study-Space Adviser

To see how an inference engine chains logic together, let's look at a simplified study-space adviser.

Suppose our working memory contains five initial case facts:

- `quiet` (learner need)
- `power` (learner need)
- `open_A` (room property)
- `quiet_A` (room property)
- `power_A` (room property)

*(Note on naming: `quiet` and `power` represent learner needs, while `quiet_A` and `power_A` represent specific room properties. Never substitute one for the other.)*

### The Rules

- **R1:** `quiet AND power -> needs_quiet_power`
- **R2:** `needs_quiet_power AND open_A AND quiet_A AND power_A -> recommend_A`

### Step-by-Step Evaluation

1. **Executing R1:** The engine evaluates the first rule. Because both `quiet` and `power` are present in working memory, R1 fires and adds the intermediate fact `needs_quiet_power`.

2. **Executing R2:** With `needs_quiet_power` now established alongside `open_A`, `quiet_A`, and `power_A`, R2 fires, leading to the final conclusion: `recommend_A`.

3. **The Explanation:** Why was room A recommended? Because room A meets all the known requirements established by the rules and case facts.

This process illustrates **forward chaining**: the inference engine begins with known facts, applies rules whose conditions are satisfied, and derives additional facts until it reaches a conclusion or can derive nothing further.[^2][^3]

---

## 3. The Execution Loop & Handling Knowledge Gaps

### Repeating Until No New Fact Is Added

A simple forward-chaining engine scans the rules, adds supported conclusions, and repeats the loop if any new fact appeared during the previous pass. To keep things efficient, store facts as a set (a collection without duplicates) and record each derivation.

For positive rules over a finite set of facts, ignoring duplicate conclusions ensures the process eventually stops, provided that rule evaluation and fact insertion are implemented correctly.[^3]

### Handling Gaps Instead of Guessing

What happens if there is a knowledge gap—for instance, if `open_A` is not known?

- R1 can still fire because its inputs (`quiet` and `power`) are present.
- R2 cannot fire because a required input (`open_A`) is missing.

Instead of guessing or hallucinating an answer, the system must recognize the gap and prompt the user with a targeted question (e.g., *"Is room A open?"*).

Furthermore, if two different rooms qualify based on the rules, the rules alone do not automatically choose a unique winner. In that scenario, a separate ranking policy or tie-breaker is needed.

Recompute from current inputs rather than retaining outdated recommendations, especially since facts like room availability can become stale over time. A clear explanation mechanism should always reveal which facts were used and when they were obtained.[^1][^2]

---

## 4. Practical Application: "The Logic Forge" Interactive App

To demonstrate these concepts hands-on, developers can build a visual, browser-based app called **The Logic Forge**.

### What the App Does

The Logic Forge is a drag-and-drop sandbox designed to show that an inference engine is entirely **domain-agnostic**—meaning the core logic processor remains identical regardless of the topic.

This design follows the separation between general reasoning mechanisms and domain-specific knowledge found in rule-based expert-system architectures.[^1][^2]

### App Features

- **Theme Selector (Skin Swap):** Users can switch between different knowledge pack themes (such as a Fantasy setting with dragons and castles, a Cyberpunk setting with servers and firewalls, or a School Cafeteria setting with lines and pizza).

- **The Visual Workbench:** Users drag and drop fact nodes (e.g., working memory inputs) onto a canvas and wire them together using logical relationship icons like `AND`, `OR`, and `IMPLIES` arrows.

- **The Engine Test:** Clicking "Run Inference Engine" triggers a forward-chaining loop that visually animates the rule evaluation—pulsing wires as facts derive new conclusions.

- **The Domain-Agnostic Reveal:** With a single click, users can swap the visual skin of the entire flowchart to a completely different theme while keeping the underlying node IDs and wires identical. The engine evaluates successfully under the new domain, proving that the reasoning core does not care about the topic it is processing.

---

# Appendix A: References

[^1]: Lucas, P. (n.d.). *Expert Systems*. Radboud University. This academic overview discusses expert-system architecture, the separation of the knowledge base from problem-solving methods, and explanation facilities.

    https://www.cs.ru.nl/P.Lucas/eolss.pdf

[^2]: NASA Johnson Space Center. (n.d.). *CLIPS: A Tool for Building Expert Systems*. CLIPS is a rule-based programming language designed for developing expert systems. Its official website provides programming guides and documentation.

    https://www.clipsrules.net/

    Documentation: https://www.clipsrules.net/Documentation.html

[^3]: National Institute of Standards and Technology (NIST). (1989). *Guide to Expert System Building Tools for Microcomputers*. NIST Special Publication 500-188. This publication discusses inference engines, production rules, and forward- and backward-chaining inference strategies.

    https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication500-188.pdf
