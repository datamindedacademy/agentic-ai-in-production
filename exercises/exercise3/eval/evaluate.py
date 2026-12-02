"""Run every question a few times, grade every answer with code, and work out the monthly bill.

Every attempt ends as one of three outcomes:
- pass:  the grader accepts the answer
- fail:  the grader rejects it, or the assistant itself broke (a crash in its code,
         too many steps, a prompt too long for the model)
- error: something outside the assistant went wrong (network, rate limit, the
         provider being down). Errors are not counted: they say nothing about
         the assistant, only about the room it ran in.

The bill: for every kind of question, the mean cost of one question x how many of
them the franchise gets per day x 30 days.
"""

import json
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

import yaml
from frituur import config, tracing
from frituur.agent import AgentResult
from frituur.assistant import answer

from eval.annotations import annotate
from eval.graders import grade

# Questions per day, for the franchise of 50 shops.
PER_DAY = {"lookup": 10000, "lookalike": 2000, "allergens": 2500, "rules": 500, "complaint": 3000, "rita": 750}
# A bill only counts if every job still passes this share of its answers,
# and every allergen answer is right.
BAR = 0.9

# Errors caused by the agent itself (its prompt grew too long), so they count
# as a fail, not as an error.
AGENT_FAULTS = ("context length", "maximum context", "prompt is too long")
CRASHED = "the assistant crashed"


def load_questions(path: Path) -> list[dict]:
    return yaml.safe_load(Path(path).read_text())


def load_run(path: Path) -> dict:
    return json.loads(Path(path).read_text())


def outcome_of(grading: dict, answer: str, error: str | None) -> tuple[str, str]:
    """Turn one answer (or crash) into (outcome, reason): pass, fail or error."""
    if error:
        if any(fault in error.lower() for fault in AGENT_FAULTS):
            return "fail", "prompt too long for the model"
        return "error", error[:200]
    if answer.startswith("(the agent stopped"):
        return "fail", "too many steps"
    g = grade(grading, answer)
    return ("pass" if g.passed else "fail"), g.reason


def _attempt(q: dict, attempt: int, label: str, run_id: str) -> dict:
    trace = {"metadata": {"run_label": label, "question_id": q["id"], "attempt": attempt}, "session_id": run_id}
    try:
        # One trace per question: every agent run inside answer() lands under this span.
        with tracing.agent_span(q["question"], name="question", kind="CHAIN", **trace) as span:
            result = answer(q["question"], q["job"], **trace)
            span.set_output(result.answer or result.error or "")
            result.trace_id, result.span_id = span.trace_id, span.span_id
        outcome, reason = outcome_of(q["grading"], result.answer, result.error)
    except Exception as exc:  # a bug in the assistant's own code is the assistant's fault
        result = AgentResult(q["question"], "")
        outcome, reason = "fail", f"{CRASHED}: {type(exc).__name__}: {exc}"[:200]
    return {"id": q["id"], "kind": q["kind"], "job": q["job"], "attempt": attempt,
            "outcome": outcome, "reason": reason, **asdict(result)}


def run_eval(
    questions: list[dict], label: str, repeats: int, parallel: int, on_done: Callable[[dict], None] | None = None
) -> dict:
    """Ask every question `repeats` times, grade every answer, save the run."""
    started = datetime.now()
    run_id = f"{started:%Y%m%d-%H%M%S}-eval-{label}"
    attempts = []
    with ThreadPoolExecutor(max_workers=parallel) as pool:
        futures = [pool.submit(_attempt, q, n, label, run_id) for q in questions for n in range(1, repeats + 1)]
        for future in as_completed(futures):
            attempts.append(future.result())
            if on_done:
                on_done(attempts[-1])
    attempts.sort(key=lambda a: (a["id"], a["attempt"]))
    run = {
        "label": label,
        "model": config.MODEL,
        "provider": config.PROVIDER,
        "repeats": repeats,
        "started_at": started.isoformat(timespec="seconds"),
        "run_seconds": round((datetime.now() - started).total_seconds(), 1),
        "phoenix_session": tracing.session_url(run_id) if any(a["trace_id"] for a in attempts) else None,
        "questions": {q["id"]: q["question"] for q in questions},
        "attempts": attempts,
    }
    run["summary"] = summarise(run)
    config.RUNS_DIR.mkdir(exist_ok=True)
    path = config.RUNS_DIR / f"{run_id}.json"
    run["path"] = str(path)
    path.write_text(json.dumps(run, indent=2, ensure_ascii=False))
    # Saved first: a Phoenix problem must never cost you the run.
    try:
        annotate(attempts)
    except Exception as exc:
        run["phoenix_warning"] = f"Could not attach the grades to the traces in Phoenix: {exc}"
    return run


def per_question(run: dict) -> dict[str, dict]:
    """For every question: its outcomes in attempt order, its pass counts and pass rate."""
    table: dict[str, dict] = {}
    for a in run["attempts"]:
        row = table.setdefault(a["id"], {"kind": a["kind"], "outcomes": [], "reasons": []})
        row["outcomes"].append(a["outcome"])
        if a["outcome"] != "pass":
            row["reasons"].append(a["reason"])
    for row in table.values():
        graded = [o for o in row["outcomes"] if o != "error"]
        row["graded"] = len(graded)
        row["passes"] = graded.count("pass")
        row["rate"] = row["passes"] / row["graded"] if row["graded"] else None
    return table


def _group(attempts: list[dict], field: str) -> dict[str, dict]:
    """Per kind or per job: passes, graded attempts, and the mean cost, model calls and
    thinking tokens of one question. Errors are left out of all of them."""
    groups: dict[str, dict] = {}
    for name in dict.fromkeys(a[field] for a in attempts):
        rows = [a for a in attempts if a[field] == name and a["outcome"] != "error"]
        n = len(rows) or 1
        groups[name] = {
            "passes": sum(a["outcome"] == "pass" for a in rows),
            "graded": len(rows),
            "errors": sum(a[field] == name and a["outcome"] == "error" for a in attempts),
            "cost": sum(a["cost"] for a in rows) / n,
            "calls": sum(a["model_calls"] for a in rows) / n,
            "thinking": sum(a["reasoning_tokens"] for a in rows) / n,
        }
    return groups


def summarise(run: dict) -> dict:
    """The bill per kind of question, the pass rate per job, and whether the bill counts."""
    attempts = run["attempts"]
    by_kind = {k: v for k, v in _group(attempts, "kind").items() if v["graded"]}
    for kind, row in by_kind.items():
        row["per_month"] = row["cost"] * PER_DAY[kind] * 30
    by_job = {j: v for j, v in _group(attempts, "job").items() if v["graded"]}
    # An attempt that errored is not on the bill, but it is not a pass either.
    problems = [f"{job} passes {row['passes']}/{row['graded'] + row['errors']}, under the bar of {BAR:.0%}"
                for job, row in by_job.items() if row["passes"] / (row["graded"] + row["errors"]) < BAR]
    allergens = by_kind.get("allergens")
    if allergens and allergens["passes"] < allergens["graded"]:
        problems.append(f"{allergens['graded'] - allergens['passes']} allergen answer(s) wrong: every one must be right")
    crashes = sum(a["reason"].startswith(CRASHED) for a in attempts)
    if crashes:
        problems.append(f"the assistant crashed {crashes}x, and what a crashed attempt cost is not on the bill")
    return {
        "by_kind": by_kind,
        "by_job": by_job,
        "bill": sum(row["per_month"] for row in by_kind.values()),
        # Without every kind of question there is no monthly bill, only the cost of a part.
        "missing": [kind for kind in PER_DAY if kind not in by_kind],
        "problems": problems,
        "errors": sum(a["outcome"] == "error" for a in attempts),
        "seconds": run["run_seconds"],
    }


def latest_eval() -> Path:
    runs = sorted(config.RUNS_DIR.glob("*-eval-*.json"))
    if not runs:
        raise SystemExit("No eval runs yet. Start with: uv run eval run --label baseline")
    return runs[-1]


def previous_eval(after: Path) -> Path:
    """The most recent run before `after` that asked the same questions, so a run on
    a part of the questions is never compared with a run on all of them."""
    same = sorted(set(load_run(after)["questions"]))
    earlier = [p for p in sorted(config.RUNS_DIR.glob("*-eval-*.json")) if p.name < Path(after).name]
    for path in reversed(earlier):
        if sorted(set(load_run(path)["questions"])) == same:
            return path
    raise SystemExit(f"No earlier run with the same questions as {Path(after).name} to compare with.")
