# Precise Responder – Ollama LLM Configuration

## Overview

This project demonstrates how to configure a local Large Language Model (LLM) using Ollama to exhibit strictly constrained, rule-based behavior.

The model is intentionally limited to:
- Answering explicit mathematical questions
- Responding with a fixed output for the input "ping"
- Refusing all other inputs with a predefined message

The goal of this exercise is not model intelligence, but **behavioral correctness, determinism, and control**.

---

## Requirements

- Windows / macOS / Linux
- Python 3.10+
- Ollama (installed and running)

---

## Model Choice

The final solution uses `llama3:8b` as the base model.

Earlier lightweight models were tested, but they consistently violated strict output constraints by generating explanations or conversational content. `llama3` demonstrated reliable adherence to SYSTEM instructions when combined with:

- Temperature set to zero
- Single-shot (non-interactive) execution
- Explicit refusal rules

Model size was considered secondary to correctness for this task.

---

## Custom Model Configuration

The behavior is enforced via a custom `Modelfile` that defines:

- Exact allowed outputs
- Hard refusal rules for unsupported inputs
- Deterministic generation parameters

The model is created using:

```bash
ollama create precise-responder -f Modelfile
```

---
Once created, the model can be invoked like any other Ollama model.

## Demonstration Script

The demo.py script exercises the model against a curated set of inputs covering:

- Multiple mathematical questions

- Case-insensitive "ping" inputs

- Various non-mathematical prompts

Each request is executed in single-shot mode to avoid conversational context leakage and ensure deterministic behavior.

To run the demo:

```bash
python demo.py
```
---
The script prints the input and output for each test case.

## Notes on Execution

- Interactive ollama run chat mode is intentionally avoided.

- All tests use direct command execution (ollama run <model> "<prompt>").

- On Windows, UTF-8 decoding is explicitly specified to avoid console encoding issues.

These decisions were made to ensure clean, repeatable results.
---

## Challenges and Considerations

- Some models prioritize helpfulness over strict compliance; model selection mattered.

- Interactive chat mode can cause unintended output continuation.

- Windows console encoding required explicit handling in subprocess calls.

Each of these was addressed with minimal, targeted changes rather than overengineering.

---
## Summary

This project focuses on controlled LLM behavior, not general-purpose conversation.

The resulting model:

- Produces deterministic outputs

- Adheres strictly to defined rules

- Is easy to audit and reproduce

This aligns with real-world scenarios where predictability and safety matter more than creativity.
---