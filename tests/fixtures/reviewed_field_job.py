"""Seed or refresh the workspace shipment report."""

import argparse
import json
import sys
from pathlib import Path


def render(report: dict[str, int | str]) -> str:
    return json.dumps(report, indent=2) + "\n"


def update(workspace: Path, operation: str) -> None:
    incoming = json.loads((workspace / "incoming.json").read_text(encoding="utf-8"))
    if incoming["format"] != 1:
        raise ValueError("Unsupported incoming format")
    shipments = incoming["shipments"]
    if type(shipments) is not int or shipments < 0:
        raise ValueError("Expected a nonnegative shipment count")

    report_path = workspace / "report.json"
    if operation == "seed":
        report = {"shipments": shipments, "reviewed": "Pending review"}
        # Exclusive creation refuses an existing destination without opening it for write.
        with report_path.open("x", encoding="utf-8") as destination:
            destination.write(render(report))
        return

    report = json.loads(report_path.read_text(encoding="utf-8"))
    if not isinstance(report["reviewed"], str):
        raise ValueError("Expected the existing human-reviewed field")
    report["shipments"] = shipments
    report_path.write_text(render(report), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("seed", "refresh"))
    operation = parser.parse_args().operation
    workspace = Path(__file__).resolve().parent.parent
    try:
        update(workspace, operation)
    except FileExistsError:
        print("Seed refused: report.json already exists.", file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Update failed: {error}", file=sys.stderr)
        return 1
    print(f"{operation} completed for report.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
