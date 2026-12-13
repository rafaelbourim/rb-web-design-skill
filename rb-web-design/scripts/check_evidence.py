"""Validate a local review receipt. It does not certify design or accessibility."""
import argparse
import json
from pathlib import Path
import struct
import sys
import zlib

STATUSES = {"passed", "failed", "not-run"}
MODES = {"new", "refine", "audit"}

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_ARTIFACT_BYTES = 20 * 1024 * 1024


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def png_dimensions(path):
    if path.stat().st_size > MAX_ARTIFACT_BYTES:
        raise ValueError("PNG exceeds the 20 MiB review limit")
    width = height = 0
    seen_data = False
    with path.open("rb") as handle:
        if handle.read(8) != PNG_SIGNATURE:
            raise ValueError("not a PNG")
        while header := handle.read(8):
            if len(header) != 8:
                raise ValueError("truncated PNG chunk")
            length, kind = struct.unpack(">I4s", header)
            if length > MAX_ARTIFACT_BYTES:
                raise ValueError("PNG chunk exceeds review limit")
            payload = handle.read(length)
            checksum = handle.read(4)
            if len(payload) != length or len(checksum) != 4:
                raise ValueError("truncated PNG")
            if zlib.crc32(kind + payload) != struct.unpack(">I", checksum)[0]:
                raise ValueError("PNG checksum mismatch")
            if not width:
                if kind != b"IHDR" or length != 13:
                    raise ValueError("PNG must start with IHDR")
                width, height = struct.unpack(">II", payload[:8])
                if not width or not height:
                    raise ValueError("invalid PNG dimensions")
            elif kind == b"IDAT" and payload:
                seen_data = True
            elif kind == b"IEND" and length == 0:
                if not seen_data or handle.read(1):
                    raise ValueError("PNG has no image data or has trailing bytes")
                return width, height
    raise ValueError("missing PNG end marker")


def check(data, root):
    errors, pending = [], []
    if not isinstance(data, dict) or not isinstance(data.get("mode"), str) or data["mode"] not in MODES:
        return ["mode must be new, refine, or audit"], []
    if "responsive" in data and type(data["responsive"]) is not bool:
        errors.append("responsive must be boolean")
    for key in ["task", "entrypoint"]:
        if not nonblank(data.get(key)):
            errors.append(f"missing {key}")
    if data["mode"] == "refine" and not nonblank(data.get("baseline")):
        errors.append("refine requires a named baseline")
    rows = data.get("checks")
    if not isinstance(rows, list) or not rows:
        return errors + ["checks must be a non-empty list"], pending
    ids, widths, primary = set(), set(), False
    for row in rows:
        if not isinstance(row, dict):
            errors.append("each check must be an object")
            continue
        title = row.get("id")
        if not isinstance(title, str) or not title or title in ids:
            errors.append("missing or duplicate check ID")
            continue
        ids.add(title)
        status = row.get("status")
        if not isinstance(status, str) or status not in STATUSES or not nonblank(row.get("observation")):
            errors.append(f"{title}: need status and a specific observation")
            continue
        if status != "passed":
            pending.append(f"{title}: {status}: {row['observation']}")
            continue
        if title == "primary-path":
            primary = True
        if row.get("kind") != "viewport":
            continue
        width, relative = row.get("width"), row.get("artifact")
        if type(width) is not int or width < 200 or not isinstance(relative, str) or not relative:
            errors.append(f"{title}: need viewport width and relative PNG path")
            continue
        try:
            p = (root / relative).resolve()
            if Path(relative).is_absolute() or not p.is_relative_to(root):
                raise ValueError("artifact path escapes review folder")
            image_width, _ = png_dimensions(p)
            ratio = row.get("dpr", 1)
            if type(ratio) not in (int, float) or not 0.5 <= ratio <= 8 or abs(image_width - round(width*ratio)) > 2:
                raise ValueError("image width disagrees with claimed viewport and DPR")
            widths.add(width)
        except (OSError, ValueError, RuntimeError) as err:
            errors.append(f"{title}: {err}")
    if not primary:
        pending.append("No passed primary-path check")
    if data.get("responsive") is True:
        if len(widths) < 3 or not any(w <= 480 for w in widths) or not any(w >= 1000 for w in widths):
            pending.append("Responsive claim needs three verified widths, including phone and desktop")
    return errors, pending

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    try:
        root = args.receipt.resolve().parent
        data = json.loads(args.receipt.read_text(encoding="utf-8"))
        errors, pending = check(data, root)
    except (OSError, ValueError, RuntimeError) as err:
        print(f"INVALID: {err}", file=sys.stderr)
        return 2
    for line in errors:
        print(f"INVALID: {line}")
    for line in pending:
        print(f"PENDING: {line}")
    if errors:
        return 2
    if pending:
        return 1
    print("Receipt is consistent. Manual visual and functional review still required.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
