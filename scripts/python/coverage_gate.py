import json
import os
from pathlib import Path


def append_line(env_var: str, content: str) -> None:
    target = os.environ.get(env_var)
    if not target:
        return
    with open(target, "a", encoding="utf-8") as handle:
        handle.write(content)


def main() -> None:
    summary_path = Path(os.environ.get("SUMMARY_PATH", "coverage/coverage-summary.json"))
    threshold = float(os.environ.get("MIN_LINES_PCT", "80"))
    cov_outcome = os.environ.get("COV_OUTCOME", "failure")

    lines_pct = 0.0
    has_summary = summary_path.exists()

    if has_summary:
        data = json.loads(summary_path.read_text(encoding="utf-8"))
        total = data["total"]
        lines_pct = float(total["lines"]["pct"])

        append_line(
            "GITHUB_STEP_SUMMARY",
            "## Test Coverage Summary\n\n"
            "| Metric | Coverage |\n"
            "| --- | --- |\n"
            f"| Lines | {total['lines']['pct']}% |\n"
            f"| Statements | {total['statements']['pct']}% |\n"
            f"| Functions | {total['functions']['pct']}% |\n"
            f"| Branches | {total['branches']['pct']}% |\n",
        )
    else:
        append_line(
            "GITHUB_STEP_SUMMARY",
            "## Test Coverage Summary\n\nKeine `coverage-summary.json` gefunden.\n",
        )

    should_build = cov_outcome == "success" and has_summary and lines_pct >= threshold
    decision_label = "RUN BUILD" if should_build else "SKIP BUILD"

    append_line(
        "GITHUB_STEP_SUMMARY",
        f"\n- Threshold (Lines): **{threshold}%**\n- Build decision: **{decision_label}**\n",
    )
    append_line("GITHUB_OUTPUT", f"should_build={'true' if should_build else 'false'}\n")


if __name__ == "__main__":
    main()