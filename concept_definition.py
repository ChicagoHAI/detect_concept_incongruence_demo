DEFINITION = """
Here’s a concise summary of the definition of **“concept incongruence”** as presented in the paper *“Concept Incongruence: An Exploration of Time and Death in Role Playing”* (Bai et al., 2025). 

---

### Definition

* Concept incongruence occurs when **two or more concept boundaries** (either in the prompt or the model’s internal representations) are **incompatible or in conflict**. 
* It covers cases where concepts in the prompt clash (e.g., “Draw a unicorn with two horns”). 
* It also includes conflicts between what the user’s prompt implies and the model’s internal knowledge/representations (e.g., role-play of a person who died in 1962 being asked about 2000). 
* Further, it can include clashes purely in the model’s internal representations even if the prompt doesn’t explicitly show them (e.g., conflicting internal concepts of “harmless” versus “helpful” when asked to bypass website restrictions). 

---

### Key Characteristics & Types

The paper outlines **three levels** of concept incongruence: 

* **I-A**: Between human concepts in the prompt (visible from the user’s instructions) — mis-specification.
* **I-B**: Between human concepts in the prompt *and* the model’s internal representations — under-specification or ambiguity.
* **I-C**: Between the model’s internal representations themselves — harder to trace and specify.

---

### Implication & Use-Case in the Paper

* The authors apply this to the setting of **role-play** — e.g., assigning the model a persona (a character who died in a certain year) and then asking questions about events after their death. That creates an incongruence between the persona’s knowledge boundary and the question’s time. 
* The model behaviour under concept incongruence is then evaluated by metrics such as *abstention rate*, *answer rate*, and *conditional accuracy*. 

"""