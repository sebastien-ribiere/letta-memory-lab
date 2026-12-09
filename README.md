# Letta Memory Lab

A small, reproducible experimental study of agent memory and collective learning with [Letta Code](https://github.com/letta-ai/letta-code).

## Motivation

An agentic software factory produces more than software. Its agents acquire technical knowledge, discover effective procedures, and learn from mistakes. How can these experiences improve subsequent projects and benefit other agents?

This lab explores Letta in a controlled software engineering scenario. It is not a comparative framework benchmark or a production-ready memory system.

## Experiments

| ID | Topic | Research question |
| --- | --- | --- |
| EXP-01 | Persistence and recall | Can an agent apply knowledge acquired in a previous conversation? |
| EXP-02 | Reflection and consolidation | Does explicit reflection reduce recurring errors on a new task? |
| EXP-03 | Procedural memory | Can a learned skill improve performance on a different task? |
| EXP-04 | Collective memory | Can a new agent apply knowledge acquired by another agent without access to its conversation history? |

## Method

The lab simulates a game asset integration pipeline using synthetic JSON manifests and a deterministic Python validator. Random engine-specific conventions prevent the model from relying on pretrained knowledge. Expected answers stay outside the agent workspace. Learning and evaluation use separate fixtures.

Use isolated agents and workspaces, consistent model/runtime versions, fixed evaluation budgets and three independent repetitions per condition. This exploratory sample does not support statistical generalization.

Record first-attempt and final success, correction counts, token usage and execution time where available, memory changes, retrieval provenance and skill activation. Report negative and inconclusive results as well as successes.

## Planned layout

```text
fixtures/       Synthetic assets
validator/      Independent evaluation oracle
experiments/    Experimental protocols
prompts/        Versioned prompts
runner/         Execution and evidence collection
results/        Experimental results
evidence/       Sanitized traces and memory diffs
REPORT.md       Findings and limitations
```

## Reproducibility and publication

Record the exact Letta version, model, configuration and seeds. Publish only synthetic inputs and sanitized evidence. Never commit secrets, credentials, personal conversation histories or sensitive identifiers.

This repository is intended to accompany a forthcoming technical article on the WeScale blog about designing a learning software factory.

## Status

Four qualitative experiments were conducted on 2026-12-09 with Letta Code v0.34.98, local backend, and Claude Sonnet 5.5. See [the report](REPORT.md) and [manual reproduction instructions](experiments/manual-protocol.md). The automated runner remains a diagnostic smoke test, not a qualified comparative benchmark. No statistical generalization is claimed.

## References

- [Letta documentation](https://docs.letta.com/)
- [Letta Code source](https://github.com/letta-ai/letta-code)
