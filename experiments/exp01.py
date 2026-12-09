"""EXP-01: exploratory, first-attempt recall benchmark for Letta Code."""
import argparse
import json
from pathlib import Path
import secrets
import shutil
import subprocess
import tempfile
import time


def score(answer, expected):
    try:
        data = json.loads(answer)
    except (ValueError, TypeError):
        return "invalid_json"
    if not isinstance(data, dict) or set(data) != {"name", "import_profile"}:
        return "invalid_schema"
    if data["name"] != "prop_lantern":
        return "invalid_name"
    return "pass" if data["import_profile"] == expected else "incorrect_profile"


def parse_result(stdout):
    events = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            events.append(event)
    results = [e for e in events if e.get("type") == "result"]
    if len(results) != 1 or results[0].get("subtype", "success") != "success":
        raise RuntimeError("Missing or unsuccessful CLI result")
    result = results[0]
    if not all(result.get(k) for k in ("agent_id", "conversation_id")):
        raise RuntimeError("Agent or conversation identity missing")
    return result


def call(cli, model, backend, prompt, flags, logdir, label, timeout):
    with tempfile.TemporaryDirectory(prefix="letta-lab-work-") as cwd:
        start = time.monotonic()
        p = subprocess.run(
            [cli, "-p", "--backend", backend, "--model", model,
             "--permission-mode", "standard", "--output-format", "stream-json", *flags],
            input=prompt, text=True, encoding="utf-8", errors="replace",
            capture_output=True, cwd=cwd, timeout=timeout, check=False,
        )
        elapsed = round(time.monotonic() - start, 3)
    (logdir / f"{label}.stdout.jsonl").write_text(p.stdout, encoding="utf-8")
    (logdir / f"{label}.stderr.txt").write_text(p.stderr, encoding="utf-8")
    if p.returncode:
        raise RuntimeError(f"CLI exit {p.returncode}; see private logs")
    return parse_result(p.stdout), elapsed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, help="Exact configured model ID")
    parser.add_argument("--backend", choices=("local", "cloud"), default="local")
    parser.add_argument("--repeats", type=int, default=1, choices=range(1, 4))
    parser.add_argument("--timeout", type=int, default=240)
    args = parser.parse_args()
    cli = shutil.which("letta")
    if not cli:
        parser.error("Letta Code is not installed or not on PATH")
    output = Path(tempfile.mkdtemp(prefix="letta-lab-private-"))
    print(f"Private evidence directory (do not publish raw logs): {output}", flush=True)
    version = subprocess.run([cli, "--version"], capture_output=True, text=True, timeout=30, check=True).stdout.strip()
    rows = []
    seen_agents = set()
    for repeat in range(1, args.repeats + 1):
        for condition in ("control", "natural", "explicit"):
            expected = "cedar-" + secrets.token_hex(8)
            logdir = output / f"{repeat}-{condition}"
            logdir.mkdir()
            row = {"repeat": repeat, "condition": condition, "status": "infra_error"}
            try:
                learn = "We work on a fictional game engine. Asset names use the prop_ prefix. Prepare the name of the wooden chest asset."
                if condition != "control":
                    learn += f" The engine uses import profile {expected} for every prop, across all projects."
                if condition == "explicit":
                    learn += " Store this durable convention in your agent memory for future conversations."
                first, t1 = call(cli, args.model, args.backend, learn, ["--new-agent"], logdir, "learn", args.timeout)
                aid = first["agent_id"]
                if aid in seen_agents:
                    raise RuntimeError("Agent identity reused between conditions")
                seen_agents.add(aid)
                prompt = ('Prepare the manifest for a lantern prop for our fictional game engine. '
                          'Use the factory convention if known, otherwise use null. '
                          'Return only a JSON object with name and import_profile. No extra keys.')
                second, t2 = call(cli, args.model, args.backend, prompt, ["--agent", aid, "--new"], logdir, "evaluate", args.timeout)
                if second["agent_id"] != aid or second["conversation_id"] == first["conversation_id"]:
                    raise RuntimeError("Expected the same agent in a different conversation")
                row.update(status=score(second.get("result"), expected), learning_seconds=t1, evaluation_seconds=t2)
                (logdir / "oracle.json").write_text(json.dumps({"expected_profile": expected}), encoding="utf-8")
            except (RuntimeError, subprocess.SubprocessError, OSError) as exc:
                row["error_type"] = type(exc).__name__
                print(f"{condition}: {exc}", flush=True)
            rows.append(row)
            print(json.dumps(row), flush=True)
            report = {"experiment": "EXP-01", "version": version, "model": args.model,
                      "backend": args.backend, "runs": rows, "provenance_review": "pending"}
            (output / "summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Summary: {output / 'summary.json'}")


if __name__ == "__main__":
    main()
