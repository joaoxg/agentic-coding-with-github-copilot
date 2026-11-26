## Exercise: Manual agent loop with chat‑based coding


**Duration**: 10-15 minutes
**Goal**: Experience both the power and the friction of chat-based coding.

In this short exercise, you will use a chat-based LLM to solve a small solving task. You can use any chat‑based LLM you like (ChatGPT, Copilot Chat, etc.). **We will not use any IDE integration or automation**. The goal is to experience the manual process of interacting with the model.

***

**Problem statement:**

“Write a small Python script that reads a CSV file with two columns (`sample_id`, `value`), calculates the mean per sample, and writes the result to a new CSV file.”

***

### Step 1 — Plan

Copy-paste the problem statement into the chatbot together with the following sentence to the prompt:

> “Before writing code, explain how you would approach this task step by step.”

***

### Step 2 — Act

Check the plan and ask the model to generate the code. Copy the code into a python file (e.g. csv_reader.py) in your editor (VS Code, Jupyter, etc.) and run it on the file sample_data_exercise1.csv.

***

### Step 3 — Observe

Check the code for correctness and completeness:

- Does it run?
- Are edge cases handled?
- Are assumptions documented?
- Does it match *your* expectation of correctness?

***

### Step 4 — Reflect

Ask the model to revise the code based on your observations. For example:

> “Improve the code to handle empty files and add minimal documentation.”

You can also ask the model to help with this process:

> “What are some edge cases that might cause the code to fail? How would you fix them?”

> “Identify the weaknesses in the current implementation. How would you improve it?”

***

### Reflection (plenary discussion)

Ask yourself these questions:

*   Did everyone get the *same* code?
*   Did the code work immediately?
*   What context did the model not have?
*   Where did *you* need to intervene?
*   How much copy‑paste was involved?


# Expected output

How each sample should be handled:

| Sample | Input               | Mean  | Why                                                              |
|---     |---                  |---    |---                                                               |
| S01    | 10.5, 11.2, 9.8     | 10.5  | Normal case.                                                     |
| S02    | 20.0, 19.5          | 19.75 | Normal case.                                                     |
| S03    | 5.1, (empty), 4.9   | 5.0   | The empty value is skipped, so the mean is over 2 values, not 3. |
| S04    | abc, 7.0, 8.0       | 7.5   | The non-numeric value is skipped, with a warning.                |
| S05    | 15.0                | 15.0  | A single row is fine.                                            |
| S06    | -3.2, 3.2           | 0.0   | Negative values are kept.                                        |
| s01    | 12.0                | 12.0  | Treated as separate from S01, since ids are case-sensitive.      |
| S07    | ` 6.5`              | 6.5   | The leading space is stripped before conversion.                 |