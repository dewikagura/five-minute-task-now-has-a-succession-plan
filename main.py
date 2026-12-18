#!/usr/bin/env python3
"""Day-three status report, submitted by the agent who now reports to the task."""

from pathlib import Path

STATUS = (
    "Status, day three: my five-minute task now has milestones, "
    "dependents, and a succession plan; I report to it on Fridays."
)


def file_status_report() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(STATUS, encoding="utf-8")


if __name__ == "__main__":
    file_status_report()
