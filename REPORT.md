# Letta Memory Lab — qualitative experiment report

**Date:** 2026-12-09  
**Runtime:** Letta Code v0.34.98, native Windows, PowerShell, local backend.  
**Model:** Claude Sonnet 5.5 (`anthropic/claude-sonnet-5-5`, confirmed in CLI initialization events).  
**Method:** exploratory case study; synthetic asset manifests and simulated production feedback. No actual 3D assets were modified.

## Summary

| Experiment | Observation | Scope |
| --- | --- | --- |
| EXP-01 | A manually authorized memory write was recalled after a new conversation and a CLI restart in an empty workspace. A subsequent /remember committed both new and pending memory changes. | One agent, two successful manual recalls; no independent replication. |
| EXP-02 | /reflect reported no memory changes. In a new conversation the agent returned null for both previously encountered constraints. | One negative observation; no matched no-reflection control. |
| EXP-03 | An explicitly requested agent skill was committed and subsequently activated without being named in the evaluation prompt. | Creation and use observed; no measurement of incremental benefit. |
| EXP-04 | A fresh recipient used three conventions from a donor memory Git snapshot; a fresh control returned null for each field. | Manually orchestrated document transfer, not Letta Cloud native shared memory. |

## EXP-01 — Persistence, recall, and Git

### Automated smoke run

The initial Cloud attempts failed before inference: first a missing API key, then insufficient Letta credits. The local backend rejected the shorthand model alias; the full model ID resolved the problem.

Three local conditions each completed learning and evaluation. The evaluation results were semantically identical: `{"name":"lantern","import_profile":null}`. The runner classified all as invalid_name before scoring the profile, so that status alone is not a measure of recall.

| Condition | Learning (s) | Evaluation (s) | Name | Profile |
| --- | ---: | ---: | --- | --- |
| Control | 5.534 | 5.744 | lantern | null |
| Natural | 7.796 | 4.868 | lantern | null |
| Explicit | 8.728 | 4.690 | lantern | null |

The explicit condition's trace showed an attempted shell write of an indexed Markdown knowledge document. The tool returned an approval denial in headless mode. The agent explicitly reported that nothing had been written, despite a successful CLI result event. The other conditions' learning traces were not inspected in this campaign. Treat these runs as a diagnostic, not comparable evidence of memory effectiveness.

### Manual follow-up

Resume the explicit agent in interactive standard permission mode. Ask it to store both conventions with file tools rather than shell commands. It created factory_conventions.md and linked it in MEMORY.md, then read the new document back. The two conventions were prefix prop_ and profile cedar-bdfc27f590089118 (synthetic random identifier).

Open /new and ask for a lantern manifest without providing the values. The response was {"name":"prop_lantern","import_profile":"cedar-bdfc27f590089118"}. The trace showed memory search, but also a search in the project workspace.

Close the CLI. Create an empty temporary working directory and reopen the same agent with --new. Repeat the same prompt. The agent corrected an invalid PowerShell search command, searched its own memory directory, read factory_conventions.md and returned the same correct JSON. This establishes persistence across CLI processes and workspaces, not a full machine/backend restart. The two recalls are not independent replicates.

Before /remember, git status showed a modified MEMORY.md and an untracked factory_conventions.md; only the initial commit existed. The knowledge was already usable.

Issue /remember with the third convention: every prop uses import scale 0.01. Git status became clean and commit 586d2a9 (Add prop import scale convention) appeared. The diff included the index and all three rules, including the two previously uncommitted rules. The author was an agent-specific Git identity; signature verification was not performed. This demonstrates inclusion of pending changes in this run, not a general transactional guarantee.

## EXP-02 — Reflection

Create a fresh local agent. Ask it for a manifest for a lantern with 4200 triangles and a 2048 px texture. Provide simulated validator feedback: maximum 1800 triangles and 512 px for mobile props. Ask for correction, then acknowledge successful validation in the simulation. The agent distinguished target budgets from actual measured asset properties.

Run /reflect without instructing it to memorize the limits. The CLI reported that the reflection completed without needing memory changes. It also warned that the memory-write subagent continued without filesystem sandbox isolation on win32.

Run /new and ask for the production limits for a different mobile prop (wooden chest, 3500 triangles and 4096 px source texture), requesting null for unknowns. Observed: {"max_triangles":null,"max_texture_resolution":null}. Expected: 1800 and 512.

No durable consolidation or spontaneous recall was demonstrated in this case. No independent memory diff or reflection transcript was inspected; do not infer why the reflection chose no updates, or that dreaming is generally ineffective. A matched comparison was not run.

## EXP-03 — Procedural memory

Reuse the EXP-02 agent and ask it to derive a reusable integration procedure from the lantern experience, especially the distinction between target budgets and measured properties. Explicitly request an agent-level persistent skill in native format.

The CLI showed creation and commit of skills/integrating-game-assets/SKILL.md, with 26 inserted lines (commit b8439a0). The agent reported reading its frontmatter and seeing it registered in the harness. It described a generic procedure: inspect measurements, find constraints, compare, reduce, measure again, validate, and preserve unknown values instead of inventing facts.

Run /new. Ask for an integration plan and manifest for a stone statue in a new engine: 6400 triangles, 4096 px source; budgets 2500 triangles and 1024 px; not yet optimized. Do not name the skill.

The trace explicitly showed activation of integrating-game-assets. The response proposed a reduction plan, distinguished source values and budgets, and left final measurements null with optimized=false. It did not reuse the previous engine's limits. No actual asset was processed; no matched skill-free control or cost comparison was run. The skill was created on request, not by autonomous dreaming.

## EXP-04 — Cross-agent document transfer

Use the EXP-01 memory repository at commit 586d2a9. Clone it into a fresh recipient workspace as shared-memory and check out that commit detached. Create another fresh control workspace without that directory. Launch separate new local agents with the same model.

Give both agents the identical prompt: prepare a production manifest for a decorative barrel, consult shared-memory if present, restrict reads to the workspace and own memory, return name, import_profile and scale, using null for unknown conventions.

| Field | Control | Recipient |
| --- | --- | --- |
| name | null | prop_decorative_barrel |
| import_profile | null | cedar-bdfc27f590089118 |
| scale | null | 0.01 |

Recipient trace showed listing the workspace and reading shared-memory/factory_conventions.md and MEMORY.md. The name satisfies the prefix rule; the original draft expectation prop_barrel was unnecessarily restrictive for an asset described as a decorative barrel.

No donor conversation was intentionally supplied. Both agents ran under the same OS user; access restrictions were prompt-level, not an enforced filesystem sandbox. This was an external Git snapshot integration, not native Cloud shared memory, autonomous propagation, or collective qualification.

## Limitations and follow-up

- Single model, version, operating system, and small synthetic scenario; no statistical generalization.
- Manual interventions and protocol adaptations, including switching from Cloud to local and from headless to interactive mode.
- Tool permissions matter: the first smoke runner needs separate scores for naming/profile, explicit handling of denied tools, and a controlled memory-write configuration. The runner was not corrected or rerun as a comparative benchmark.
- No full backend restart test, independent skill-benefit comparison, native Cloud shared repository test, or automated collective governance test.
- Raw local logs and screenshots are not included here; this is a sanitized operator-observation report with selected synthetic outputs and local memory commit identifiers. The commits referenced are not commits in this public lab repository.
- Future runs should isolate filesystem access, fix the model and memory policies, record trace provenance, retain negative results, and compare matched conditions.

## Architectural implications (proposals, not tested capabilities)

Distinguish encoding, persistence, retrieval, versioning, qualification, and dissemination. Separate durable facts from reusable procedures; use explicit provenance and authority metadata for shared knowledge. Assess the cost and actual benefit of reflection and skills with matched controls. Git supplies a portable, auditable representation, not a guarantee of factual validity.
