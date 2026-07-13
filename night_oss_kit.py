from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


DEFAULT_LOG = Path("maintenance-log.json")


@dataclass
class ProjectLog:
    name: str
    sessions: list[dict[str, Any]] = field(default_factory=list)
    tasks: list[dict[str, Any]] = field(default_factory=list)
    links: list[dict[str, Any]] = field(default_factory=list)


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def load_log(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"projects": {}}
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_log(path: Path, data: dict[str, Any]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def get_project(data: dict[str, Any], name: str) -> dict[str, Any]:
    projects = data.setdefault("projects", {})
    return projects.setdefault(
        name,
        {
            "name": name,
            "sessions": [],
            "tasks": [],
            "links": [],
        },
    )


def add_session(args: argparse.Namespace) -> None:
    data = load_log(args.log)
    project = get_project(data, args.project)
    project["sessions"].append(
        {
            "created_at": now_iso(),
            "focus": args.focus,
            "notes": args.notes or "",
        }
    )
    save_log(args.log, data)
    print(f"Added session for {args.project}")


def add_task(args: argparse.Namespace) -> None:
    data = load_log(args.log)
    project = get_project(data, args.project)
    project["tasks"].append(
        {
            "created_at": now_iso(),
            "text": args.text,
            "done": False,
        }
    )
    save_log(args.log, data)
    print(f"Added task for {args.project}")


def complete_task(args: argparse.Namespace) -> None:
    data = load_log(args.log)
    project = data.get("projects", {}).get(args.project)
    if not project:
        print(f"No log found for {args.project}")
        return

    open_tasks = [task for task in project.get("tasks", []) if not task.get("done")]
    if not open_tasks:
        print(f"No open tasks for {args.project}")
        return

    if args.index < 1 or args.index > len(open_tasks):
        print(f"Task index must be between 1 and {len(open_tasks)}")
        return

    task = open_tasks[args.index - 1]
    task["done"] = True
    task["completed_at"] = now_iso()
    save_log(args.log, data)
    print(f"Completed task for {args.project}: {task['text']}")


def add_link(args: argparse.Namespace) -> None:
    data = load_log(args.log)
    project = get_project(data, args.project)
    project["links"].append(
        {
            "created_at": now_iso(),
            "url": args.url,
            "label": args.label or "",
        }
    )
    save_log(args.log, data)
    print(f"Added link for {args.project}")


def print_summary(args: argparse.Namespace) -> None:
    data = load_log(args.log)
    project = data.get("projects", {}).get(args.project)
    if not project:
        print(f"No log found for {args.project}")
        return

    sessions = project.get("sessions", [])
    tasks = project.get("tasks", [])
    open_tasks = [task for task in tasks if not task.get("done")]

    print(f"Project: {project['name']}")
    print(f"Sessions: {len(sessions)}")
    print(f"Open tasks: {len(open_tasks)}")

    if sessions:
        print("\nLatest focus:")
        print(f"- {sessions[-1]['focus']}")

    if open_tasks:
        print("\nNext task:")
        print(f"- {open_tasks[0]['text']}")

    links = project.get("links", [])
    if links:
        print("\nRecent links:")
        for link in links[-3:]:
            label = f" ({link['label']})" if link.get("label") else ""
            print(f"- {link['url']}{label}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Keep small open-source maintenance sessions focused."
    )
    parser.add_argument(
        "--log",
        type=Path,
        default=DEFAULT_LOG,
        help="Path to the maintenance log JSON file.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    new_parser = subparsers.add_parser("new", help="Add a maintenance session.")
    new_parser.add_argument("--project", required=True)
    new_parser.add_argument("--focus", required=True)
    new_parser.add_argument("--notes")
    new_parser.set_defaults(func=add_session)

    task_parser = subparsers.add_parser("task", help="Add a next task.")
    task_parser.add_argument("--project", required=True)
    task_parser.add_argument("--text", required=True)
    task_parser.set_defaults(func=add_task)

    done_parser = subparsers.add_parser("done", help="Complete an open task.")
    done_parser.add_argument("--project", required=True)
    done_parser.add_argument(
        "--index",
        type=int,
        default=1,
        help="One-based index of the open task to complete.",
    )
    done_parser.set_defaults(func=complete_task)

    link_parser = subparsers.add_parser("link", help="Attach a useful URL.")
    link_parser.add_argument("--project", required=True)
    link_parser.add_argument("--url", required=True)
    link_parser.add_argument("--label")
    link_parser.set_defaults(func=add_link)

    summary_parser = subparsers.add_parser("summary", help="Print project summary.")
    summary_parser.add_argument("--project", required=True)
    summary_parser.set_defaults(func=print_summary)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
