import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "night_oss_kit.py"


def run_cli(*args: str, log: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CLI), "--log", str(log), *args],
        check=True,
        capture_output=True,
        text=True,
    )


class CliTests(unittest.TestCase):
    def test_task_can_be_completed(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            log = Path(temp_dir) / "maintenance-log.json"

            run_cli(
                "task",
                "--project",
                "night-oss-kit",
                "--text",
                "Add a done command",
                log=log,
            )
            result = run_cli("done", "--project", "night-oss-kit", log=log)

            self.assertIn("Completed task", result.stdout)

            data = json.loads(log.read_text(encoding="utf-8"))
            task = data["projects"]["night-oss-kit"]["tasks"][0]
            self.assertIs(task["done"], True)
            self.assertIn("completed_at", task)


if __name__ == "__main__":
    unittest.main()
