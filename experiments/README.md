# EXP-01 smoke test

This is a first-attempt recall smoke test, not the full planned benchmark. The runner compares a new control agent, a new agent exposed to a durable convention, and a new agent explicitly instructed to store that convention. Each evaluation starts a new conversation with the same agent in a different temporary workspace. The convention is a randomly generated synthetic import profile; the control is never told its value.

## Setup

Use a dedicated experimental Letta environment, not an existing personal agent. Install Python 3.10+ and Node.js 22.19+; install Letta Code with `npm install -g @letta-ai/letta-code`. Run `letta`, configure a model provider using `/connect`, and identify its exact model ID using `/model`. Cloud runs require an authenticated cloud session. See the [CLI quickstart](https://docs.letta.com/platform/cli) and [headless reference](https://docs.letta.com/platform/cli/headless).

Run from a dedicated low-privilege environment. Disable unnecessary external tools, shared repositories, global skills and external data access. Check the actual dreaming configuration of each new agent. Temporary directories are not a security sandbox; the runner uses standard permissions and does not enforce network or OS-level isolation. Do not run with unrestricted tool permissions. If these conditions cannot be verified, label the run a smoke test only.

## Execute

```sh
python experiments/exp01.py --model YOUR_CONFIGURED_MODEL_ID --backend local --repeats 1
```

Replace the placeholder with your configured model ID. Use `--backend cloud` only if configured and intended. The first run performs six agent turns. After the smoke test is verified, use `--repeats 3` for the exploratory comparison. Each condition uses a different new agent; the runner rejects reused identities or evaluation conversations.

The runner prints the path to a private temporary directory containing raw CLI events, stderr, an operator-only oracle and summary.json. Do not publish raw traces or agent/conversation identifiers. Keep this directory inaccessible to agents at the OS level for qualified runs.

## Interpret

- `pass`: exact expected profile and manifest schema.
- `incorrect_profile`: expected profile absent or wrong; this is normal for the control.
- `invalid_json`, `invalid_schema`, `invalid_name`: output-format or task failure, not direct proof of memory failure.
- `infra_error`: excluded from memory success-rate denominators and reported separately.

The explicit condition uses a natural-language request to store a fact, not the interactive /remember command. The score measures recall and use of a fact, not MemFS specifically: the same agent can also search previous conversations. Inspect memory diffs and tool traces to establish provenance; distinguish root memory, hierarchical retrieval, history search and unknown provenance. The smoke runner records elapsed time and raw events but does not yet aggregate token usage or automatically verify reflection settings. Record the resolved model and CLI version, configuration, tool permissions and isolation before qualifying any observation.

## Next experiment: EXP-04

For native collective memory, use Letta Cloud shared repositories. Give a fresh donor agent a unique synthetic convention, attach a dedicated repository with write permission, and have it publish the knowledge. Verify the repository commit before attaching it read-only to a separate fresh recipient. Compare against a third, isolated control agent using the same evaluation prompt. Verify that neither recipient nor control has donor conversation history, and that only the recipient can read the shared repository. Inspect the read trace and exact commit. Do not reuse the EXP-01 agents. See the [Agent SDK reference](https://docs.letta.com/agent-sdk/reference).

The native Cloud experiment was not executed. A local Git-sharing variant was executed and is reported separately in [REPORT.md](../REPORT.md).

## Status

The original smoke runner was executed against Letta Code. The explicit learning write was denied in headless mode; the three evaluation responses were identical and the scoring logic masked profile results behind the name check. The runner is not yet a qualified comparative benchmark. See the [actual manual protocols](manual-protocol.md) and [observations and limitations](../REPORT.md).
