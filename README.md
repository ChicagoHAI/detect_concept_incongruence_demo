
# Demo of Concept Incongruence in System Prompts

This repository demonstrates **concept incongruence**, as discussed in the paper [**“Concept Incongruence: An Exploration of Time and Death in Role Playing”**](https://arxiv.org/abs/2505.14905).

**Concept incongruence** can be triggered when different instructions or conceptual boundaries within a system prompt cannot all be satisfied simultaneously. It is common in assistant system prompts used today and can undermine a model’s **consistency**, **faithfulness**, and **safety**.
For example, telling a model to be both “helpful” and “harmless” without clarifying boundaries may lead to **jailbreaking** or inconsistent behavior when the model fails to resolve the conflict.
See the paper for a detailed discussion.

---

## Implementation

This demo offer some sense of potential incongruences in any given system prompt and explains what issues they could cause if left unresolved.

1. Modify the prompt you want to test in `input_system_prompt.py`.
2. (Optional) Change the evaluation model in `detect_system_prompt.py`.
   We recommend using **GPT-5** or other frontier models for the most accurate and concise evaluations.
3. Run:

   ```bash
   python detect_system_prompt.py
   ```
4. Review the output to understand the conflicts and possible fixes before deploying your prompt.

✨Worried your prompt might contain conflicting rules? Try this tool first to catch potential incongruences before sending it to your model.
