"""Command line for the bill and the quality of the assistant.

    uv run eval run --label baseline            # every question 3 times: graded, with the monthly bill
    uv run eval run --label desk --kind complaint --repeats 1    # one kind only: quick, no monthly bill
    uv run eval compare                         # the last two runs on the same questions, side by side
"""

import argparse
from pathlib import Path

from rich.console import Console
from rich.table import Table

from eval import evaluate, stats
from frituur import config, tracing

console = Console()
OUTCOME_MARK = {"pass": "[green]✓[/]", "fail": "[red]✗[/]", "error": "[yellow]![/]"}
CHANGE_MARK = {
    "better": "[green]better[/]",
    "worse": "[red]WORSE[/]",
    "better?": "[dim green]better? (wobbles)[/]",
    "worse?": "[dim red]worse? (wobbles)[/]",
}


def _short(text: str, limit: int) -> str:
    text = text.replace("\n", " ")
    return text if len(text) <= limit else f"{text[:limit]}..."


def _verdict(s: dict) -> str:
    """The last line of a report: the monthly bill, and whether it counts."""
    if s["missing"]:
        return f"[dim]Not a monthly bill: no questions of kind {', '.join(s['missing'])} in this run.[/]"
    bill = f"Projected monthly bill: [bold]${s['bill']:,.2f}[/]"
    if s["problems"]:
        return f"{bill}  [bold red]does not count[/]: {'; '.join(s['problems'])}"
    return f"{bill}  [bold green]counts[/]: every job is over the bar and every allergen answer is right"


def _print_run(run: dict) -> None:
    table = Table("question", "kind", "attempts", "$ per question", "model calls", "why it failed (first reason)", "checker said NOT OK")
    for qid, row in evaluate.per_question(run).items():
        mine = [a for a in run["attempts"] if a["id"] == qid]
        not_ok = sum(a["checker"].upper().startswith("NOT OK") for a in mine)
        table.add_row(
            qid, row["kind"], "".join(OUTCOME_MARK[o] for o in row["outcomes"]),
            f"{sum(a['cost'] for a in mine) / len(mine):.5f}", f"{sum(a['model_calls'] for a in mine) / len(mine):.1f}",
            _short(row["reasons"][0], 50) if row["reasons"] else "", f"{not_ok}x" if not_ok else "",
        )
    console.print(table)
    s = run["summary"]
    bill = Table("kind", "per day", "passed", "model calls", "thinking tokens", "$ per question", "$ per month")
    for kind, row in s["by_kind"].items():
        bill.add_row(kind, f"{evaluate.PER_DAY[kind]:,}", f"{row['passes']}/{row['graded']}", f"{row['calls']:.1f}",
                     f"{row['thinking']:,.0f}", f"{row['cost']:.5f}", f"{row['per_month']:,.2f}")
    console.print(bill)
    for job, row in s["by_job"].items():
        asked = row["graded"] + row["errors"]
        colour = "green" if row["passes"] / asked >= evaluate.BAR else "red"
        console.print(f"{job:>10}: [{colour}]{row['passes'] / asked:.0%}[/] passed ({row['passes']}/{asked}), the bar is {evaluate.BAR:.0%}")
    console.print(_verdict(s))
    console.print(f"[dim]{s['seconds']}s, {s['errors']} errors.  ✓ pass  ✗ fail  "
                  "! error (network, rate limit, provider): not on the bill, and not a pass[/]")


def cmd_run(args: argparse.Namespace) -> None:
    questions = evaluate.load_questions(args.questions)
    if args.only:
        questions = [q for q in questions if q["id"] in args.only]
    if args.kind:
        questions = [q for q in questions if q["kind"] in args.kind]
    if tracing.setup():
        console.print(f"[dim]Tracing to Phoenix at {config.PHOENIX_URL}[/]")
    elif config.TRACING:
        console.print(f"[yellow]No traces: Phoenix does not answer at {config.PHOENIX_URL}. Start it with: uv run phoenix serve[/]")
    total = len(questions) * args.repeats
    console.print(f"Asking {len(questions)} questions x {args.repeats} to [bold]{config.MODEL}[/] ({total} runs)...")
    done = []

    def progress(item: dict) -> None:
        done.append(item)
        console.print(f"  {len(done):>3}/{total}  {item['id']} #{item['attempt']}  {OUTCOME_MARK[item['outcome']]}")

    run = evaluate.run_eval(questions, args.label, args.repeats, args.parallel, on_done=progress)
    _print_run(run)
    console.print(f"Saved to [bold]{Path(run['path']).relative_to(config.LAB_DIR)}[/]")
    if run["phoenix_session"]:
        console.print(f"All traces of this run: {run['phoenix_session']}")
    if run.get("phoenix_warning"):
        console.print(f"[yellow]{run['phoenix_warning']}[/]")


def cmd_compare(args: argparse.Namespace) -> None:
    after_path = Path(args.after) if args.after else evaluate.latest_eval()
    before_path = Path(args.before) if args.before else evaluate.previous_eval(after_path)
    before, after = evaluate.load_run(before_path), evaluate.load_run(after_path)
    rows_b, rows_a = evaluate.per_question(before), evaluate.per_question(after)
    changed = Table("question", "kind", before["label"], after["label"], "")
    for qid in sorted(set(rows_b) & set(rows_a)):
        b, a = rows_b[qid], rows_a[qid]
        change = stats.question_change(b, a)
        if change:
            changed.add_row(qid, a["kind"], f"{b['passes']}/{b['graded']}", f"{a['passes']}/{a['graded']}", CHANGE_MARK[change])
    if changed.row_count:
        console.print(changed)
    sb, sa = before["summary"], after["summary"]
    bill = Table("kind", f"passed: {before['label']}", after["label"], f"$ per month: {before['label']}", after["label"], "")
    for kind in sa["by_kind"]:
        b, a = sb["by_kind"].get(kind), sa["by_kind"][kind]
        if b:
            bill.add_row(kind, f"{b['passes']}/{b['graded']}", f"{a['passes']}/{a['graded']}", f"{b['per_month']:,.2f}",
                         f"{a['per_month']:,.2f}", f"{a['per_month'] - b['per_month']:+,.2f}")
    console.print(bill)
    console.print(f"{before['label']:>12}: {_verdict(sb)}")
    console.print(f"{after['label']:>12}: {_verdict(sa)}")
    console.print("[dim]better/WORSE: a clear flip, every attempt on both sides. better?/worse?: the question wobbles, so this can be luck.[/]")
    console.print("[dim]The bill wobbles too: run the same assistant twice to see by how much, before you believe a small saving.[/]")


def main() -> None:
    parser = argparse.ArgumentParser(prog="eval", description="Measure the bill and the quality of the frituur's assistant.")
    sub = parser.add_subparsers(required=True)

    run = sub.add_parser("run", help="Ask every question a few times, grade the answers, work out the monthly bill.")
    run.add_argument("--label", default="eval", help="A short name, e.g. baseline or no-checker.")
    run.add_argument("--repeats", type=int, default=3, help="How often to ask every question.")
    run.add_argument("--questions", default=str(config.QUESTIONS_PATH))
    run.add_argument("--only", nargs="*", help="Only these question ids, e.g. --only c01 k07")
    run.add_argument("--kind", nargs="*", choices=list(evaluate.PER_DAY), help="Only these kinds, e.g. --kind complaint")
    run.add_argument("--parallel", type=int, default=16)
    run.set_defaults(func=cmd_run)

    compare = sub.add_parser("compare", help="Compare two runs (default: the latest with the one before it on the same questions).")
    compare.add_argument("before", nargs="?")
    compare.add_argument("after", nargs="?")
    compare.set_defaults(func=cmd_compare)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
