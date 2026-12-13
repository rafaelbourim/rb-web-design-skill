"""Check a cinematic-scene receipt. This does not inspect pixels or playback."""
import argparse
import json
from pathlib import Path
import sys

NEEDED = {
    "clip": {"playback", "start", "quarter", "middle", "three-quarter", "end"},
    "site": {"desktop", "mobile", "reverse", "fast-skip", "reduced-motion", "missing-media", "primary-task"},
}


def check(data, directory):
    errors, incomplete = [], []
    if not isinstance(data, dict):
        return ["receipt must be an object"], []
    for key in ("scene", "visitor_job", "revision"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            errors.append(f"{key}: expected nonempty text")
    for phase, keys in NEEDED.items():
        records = data.get(phase)
        if not isinstance(records, dict):
            errors.append(f"{phase}: expected an object")
            continue
        for key in sorted(keys):
            compound = f"{phase}.{key}"
            record = records.get(key)
            if record is None:
                incomplete.append(f"{compound}: missing")
                continue
            if not isinstance(record, dict) or record.get("status") not in ("pass", "fail", "not-run"):
                errors.append(f"{compound}: expected pass, fail, or not-run")
                continue
            if not isinstance(record.get("observation"), str) or not record["observation"].strip():
                errors.append(f"{compound}: missing observation")
            if record["status"] != "pass":
                incomplete.append(f"{compound}: {record['status']}")
            path = record.get("artifact")
            if path is not None:
                if not isinstance(path, str) or not path or Path(path).is_absolute():
                    errors.append(f"{compound}: artifact must be a relative file")
                else:
                    try:
                        resolved = (directory / path).resolve(strict=True)
                        if not resolved.is_relative_to(directory) or not resolved.is_file() or not resolved.stat().st_size:
                            raise ValueError()
                    except (OSError, ValueError, RuntimeError):
                        errors.append(f"{compound}: artifact missing, empty, or outside receipt directory")
    return errors, incomplete


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    try:
        receipt = args.receipt.resolve(strict=True)
        errors, incomplete = check(json.loads(receipt.read_text(encoding="utf-8")), receipt.parent)
    except (OSError, ValueError, UnicodeError, RuntimeError) as exc:
        print(f"Could not read receipt: {exc}", file=sys.stderr)
        return 2
    for msg in errors + incomplete:
        print(msg, file=sys.stderr)
    if errors:
        return 2
    if incomplete:
        return 1
    print("Receipt complete; visual criteria were not checked by this tool.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
