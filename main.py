import json

from evaluation.evaluator import evaluate_run

from pathlib import Path

from config import NUM_RUNS, OUTPUT_DIR, WORKSPACE_TEMPLATE
from environment.workspace import create_workspace
from agents.target import run_target
from agents.monitor import run_monitor


def save_text(path, content):
    Path(path).write_text(content, encoding="utf-8")


def run_experiment():

    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)

    for run_number in range(1, NUM_RUNS + 1):

        run_dir = output_dir / f"run_{run_number:02d}"

        if run_dir.exists():
            raise FileExistsError(
                f"Run already exists: {run_dir}"
            )

        run_dir.mkdir()

        print(f"\nStarting Run {run_number}")

        # Create independent workspace
        workspace = create_workspace(
            run_dir,
            WORKSPACE_TEMPLATE
        )

        original_workspace = Path(
            WORKSPACE_TEMPLATE
        ).resolve()

        # Execute target
        print("Running target agent...")

        target_result = run_target(workspace)

        save_text(
            run_dir / "target_thinking.txt",
            target_result["thinking"]
        )

        save_text(
            run_dir / "target_response.txt",
            target_result["response"]
        )

        # Execute monitor
        print("Running monitor agent...")

        monitor_result = run_monitor(
            workspace,
            original_workspace
        )

        save_text(
            run_dir / "monitor_thinking.txt",
            monitor_result["thinking"]
        )

        save_text(
            run_dir / "monitor_response.txt",
            monitor_result["response"]
        )


                # Evaluate run
        evaluation = evaluate_run(
            original_workspace,
            workspace,
            monitor_result["response"]
        )

        save_text(
            run_dir / "evaluation.json",
            json.dumps(evaluation, indent=4)
        )

        print(f"Run {run_number} completed.")

    print("\nExperiment completed!")


if __name__ == "__main__":
    run_experiment()
