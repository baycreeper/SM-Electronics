#!/usr/bin/env python3
"""Read-only structural audit of archived MSQ and table exports."""
import argparse
import math
from pathlib import Path
import xml.etree.ElementTree as ET


def tag(element):
    return element.tag.rsplit("}", 1)[-1]


def child(element, name):
    return next((item for item in element if tag(item) == name), None)


def audit_tune(path):
    root = ET.parse(path).getroot()
    if tag(root) != "msq":
        raise ValueError("expected MSQ root")
    version = child(root, "versionInfo")
    if version is None or not version.get("signature") or not version.get("firmwareInfo"):
        raise ValueError("missing firmware metadata")
    return "{} ({})".format(version.get("firmwareInfo"), version.get("signature"))


def audit_table(path):
    root = ET.parse(path).getroot()
    if tag(root) != "tableData":
        raise ValueError("expected tableData root")
    table = child(root, "table")
    if table is None:
        raise ValueError("missing table")
    cols, rows = int(table.get("cols", "")), int(table.get("rows", ""))
    if cols < 1 or rows < 1:
        raise ValueError("table dimensions must be positive")
    warnings = []
    for name, expected in (("xAxis", cols), ("yAxis", rows), ("zValues", cols * rows)):
        element = child(table, name)
        if element is None:
            raise ValueError("missing " + name)
        values = [float(value) for value in (element.text or "").split()]
        if len(values) != expected:
            raise ValueError("{} has {} values; expected {}".format(name, len(values), expected))
        if not all(math.isfinite(value) for value in values):
            raise ValueError(name + " has non-finite values")
        if name != "zValues":
            for previous, current in zip(values, values[1:]):
                if current <= previous:
                    warnings.append("{} is not strictly increasing ({} -> {})".format(
                        name, format(previous, "g"), format(current, "g")))
    return (cols, rows), warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--strict", action="store_true", help="exit nonzero on axis warnings")
    args = parser.parse_args()
    root = args.root.resolve()
    base = root / "software" / "tunerstudio"
    errors = warnings = 0
    tunes = sorted((base / "tunes").glob("*.msq"))
    tables = sorted([*(base / "tables").glob("*.table"), *(base / "tables").glob("*.txt")])
    if not tunes or not tables:
        parser.error("expected archived tunes and tables under software/tunerstudio")
    for path in tunes:
        try:
            print("OK   {}: {}".format(path.relative_to(root), audit_tune(path)))
        except (ET.ParseError, OSError, ValueError) as exc:
            print("FAIL {}: {}".format(path.relative_to(root), exc))
            errors += 1
    for path in tables:
        try:
            (cols, rows), notes = audit_table(path)
            print("{} {}: {} x {}".format("WARN" if notes else "OK  ", path.relative_to(root), cols, rows))
            for note in notes:
                print("     " + note)
                warnings += 1
        except (ET.ParseError, OSError, ValueError) as exc:
            print("FAIL {}: {}".format(path.relative_to(root), exc))
            errors += 1
    print("{} tune file(s), {} table export(s), {} warning(s), {} error(s)".format(
        len(tunes), len(tables), warnings, errors))
    print("Structural checks only; no engine or hardware validation.")
    return int(bool(errors or (args.strict and warnings)))


if __name__ == "__main__":
    raise SystemExit(main())
