"""Compare observed traffic in CI. Read an API comparison payload from stdin."""
import json
import sys

from pydantic import ValidationError

from comparison import Comparison


def main():
    try:
        payload = Comparison.model_validate_json(sys.stdin.buffer.read())
    except ValidationError as error:
        print(error, file=sys.stderr)
        return 2
    report = payload.report()
    print(json.dumps(report, indent=2))
    return 1 if report["verdict"] == "Review" else 0


if __name__ == "__main__":
    sys.exit(main())
