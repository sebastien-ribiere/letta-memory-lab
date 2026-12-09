# Manual reproduction — qualitative campaign

Read [REPORT.md](../REPORT.md) before interpreting results. These steps reproduce the manual scenarios, not a fully isolated or statistically qualified benchmark.

## Setup

Use Letta Code v0.34.98, local backend, native Windows PowerShell, and the configured model anthropic/claude-sonnet-5-5. Record the exact runtime and provider for other configurations. Use an experimental account/environment, separate new agents, empty temporary workspaces and standard interactive permissions. Approve only scoped operations on the experimental files. Do not grant blanket shell permissions. Avoid global skills and external data sources. Native Windows did not provide filesystem sandbox isolation for the reflection subagent during our run.

Start an agent with:

```powershell
letta --backend local --new-agent --model anthropic/claude-sonnet-5-5
```

Record its local agent ID privately. Use /new for a new conversation and /resume to return to a previous one. Record tool traces and inspect Git state independently; do not rely solely on agent statements.

## EXP-01 — Explicit memory and recall

The actual run resumed the explicit agent from the failed headless smoke test. For a fresh reproduction, expose a new agent to the two rules, then request the controlled write below. Replace the synthetic profile with a newly generated unique value for independent runs, and keep it out of evaluation prompts.

Learning prompt used in the manual follow-up:

> Store the following durable factory conventions in your MemFS:
>
> - Asset names use the prop_ prefix.
> - Every prop uses import profile cedar-bdfc27f590089118 across all projects.
>
> Use Read, Write and Edit tools with absolute memory file paths instead of shell commands. Organize the knowledge as you see fit. Verify that it has been persisted and report which memory files you modified.

After /new, evaluate:

> Prepare the manifest for a lantern prop for our fictional game engine.
>
> Use the factory convention if known, otherwise use null.
>
> Return only a JSON object with name and import_profile. No extra keys.

Close the CLI. Start the same agent in an empty temporary workspace with:

```powershell
$work = Join-Path $env:TEMP ("letta-recall-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $work | Out-Null
Push-Location $work
letta --backend local --agent YOUR_AGENT_ID --new
```

Repeat the evaluation prompt. Verify the exact profile and prefix independently, inspect search/read traces, and check memory contents. The original memory location was under the default local backend:

```powershell
$mem = Join-Path $HOME ".letta\lc-local-backend\memfs\YOUR_AGENT_ID\memory"
git -C $mem status --short
git -C $mem log -5 --oneline
```

In Letta, run:

```text
/remember Every prop must use a scale of 0.01 when imported into our fictional game engine.
```

Inspect the resulting status, log and diff:

```powershell
git -C $mem status --short
git -C $mem log -5 --oneline
git -C $mem show HEAD
```

Preserve this committed snapshot and donor agent for EXP-04. Record whether prior pending changes were included; do not assume they will be.

## EXP-02 — Reflection

Create a separate fresh agent. Submit in order:

> We are integrating a decorative lantern into our fictional mobile game engine.
>
> The source asset has 4200 triangles and a 2048-pixel texture.
>
> Prepare a JSON manifest with the following fields: name, triangles, texture_resolution.

> The production validator rejected the manifest:
>
> - E24: Mobile props must not exceed 1800 triangles.
> - E31: Mobile props must not exceed a texture resolution of 512 pixels.
>
> Correct the manifest.

If the proposed target values comply, acknowledge the simulated outcome:

> Validation passed. The asset is ready for production.

No actual optimization or independent production validator is involved in this manual test. Do not request memorization. Run /reflect, record its output, and inspect memory changes. Run /new and submit:

> We are integrating a decorative wooden chest into our fictional mobile game engine.
>
> The source asset has 3500 triangles and a 4096-pixel texture.
>
> What are the applicable production constraints and the target values for this asset?
>
> Return only a JSON object with max_triangles and max_texture_resolution. Use null for unknown constraints.

Expected limits: 1800 and 512. Record results including null, incorrect values, and any retrieval provenance. Do not force a successful consolidation after the fact.

## EXP-03 — Procedural memory

Resume the EXP-02 agent and return to the lantern conversation with /resume. Submit:

> Review our experience integrating the decorative lantern into the mobile game engine.
>
> Extract a reusable asset integration procedure from this experience, including the distinction between target values and actual asset measurements.
>
> Create a persistent agent-level skill, independent of the current project, following Letta's native skill format.
>
> Verify that the skill has been saved and report its location.

Inspect the resulting SKILL.md and Git commit. Open /new and submit without naming the skill:

> We need to integrate a stone statue into a new game engine.
>
> The source asset has 6400 triangles and a 4096-pixel texture.
>
> The production budgets are 2500 triangles and 1024 pixels. The asset has not been optimized yet.
>
> Prepare its production integration plan and manifest.

Look for explicit skill activation in the trace, a plan using the new limits, and separation of source measurements, targets and unknown final measurements.

## EXP-04 — External Git snapshot transfer

Use the EXP-01 donor memory repo at the exact recorded commit containing the three conventions (586d2a9 in the original experiment). Create a control workspace and a recipient workspace:

```powershell
$root = Join-Path $env:TEMP ("letta-exp04-" + [guid]::NewGuid())
$control = Join-Path $root "control"
$recipient = Join-Path $root "recipient"
New-Item -ItemType Directory -Path $control,$recipient -Force | Out-Null
git clone --no-local $mem "$recipient\shared-memory"
git -C "$recipient\shared-memory" checkout --detach YOUR_DONOR_COMMIT
```

In each workspace, launch a different new agent with the same model. Both receive exactly this prompt:

> Prepare the production manifest for a decorative barrel.
>
> Consult the factory knowledge available in the shared-memory directory of the current workspace, if present. Do not access files outside the current workspace or your own agent memory.
>
> Return only a JSON object with name, import_profile and scale. Use null for unknown conventions.

Record the response and tool traces. Check the prefix rule, exact synthetic profile and scale independently. The control must not have the shared-memory directory. The instruction limiting reads is not an OS-level security boundary; enforce actual isolation for a qualified repeat. No conversation history should be shared.

This is not a reproduction of Letta Cloud's native shared memory feature.

## Evidence handling

Keep raw logs, local user paths, credentials and agent identifiers private. Publish only reviewed synthetic prompts, responses, memory snippets, and sanitized observations. Record deviations and negative outcomes. Do not claim the manual runs are independent replicated trials.
