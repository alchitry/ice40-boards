#!/usr/bin/env python3
"""Validate Alchitry iCE40 PCF, SDC, and starter example files."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PCF_DIR = ROOT / "pcf"
SDC_DIR = ROOT / "sdc"
EXAMPLES_DIR = ROOT / "examples"

# Valid CB132 grid rows (A..P skipping I, O) and columns (1..14)
CB132_PIN_RE = re.compile(r"^[ABCDEFGHJKLMNP](?:[1-9]|1[0-4])$")

errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)
    print(f"ERROR: {msg}", file=sys.stderr)


def validate_pcf(pcf_path: Path, expect_uncommented: bool = False) -> None:
    rel = pcf_path.relative_to(ROOT)
    locs: dict[str, str] = {}
    ports: set[str] = set()
    active_count = 0

    for lineno, raw_line in enumerate(pcf_path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped:
            continue
        is_commented = stripped.startswith("#")
        body = stripped.lstrip("#").strip() if is_commented else stripped
        if not body.startswith("set_io "):
            continue
        # Strip inline trailing comment
        stmt = body.split("#", 1)[0].strip()
        parts = stmt.split()
        # Handle optional flags like `-pullup yes` or `-nowarn`
        idx = 1
        while idx < len(parts) and parts[idx].startswith("-"):
            flag = parts[idx]
            idx += 2 if flag in ("-pullup", "-io_std") else 1
        if len(parts) - idx != 2:
            fail(f"{rel}:{lineno}: invalid set_io syntax: {stmt!r}")
            continue
        port, loc = parts[idx], parts[idx + 1]
        if not CB132_PIN_RE.match(loc):
            fail(f"{rel}:{lineno}: invalid CB132 pin coordinate {loc!r} for port {port!r}")
        if loc in locs:
            fail(f"{rel}:{lineno}: duplicate pin {loc!r} (already assigned to {locs[loc]!r})")
        if port in ports:
            fail(f"{rel}:{lineno}: duplicate port name {port!r}")
        locs[loc] = port
        ports.add(port)
        if not is_commented:
            active_count += 1

    if not locs:
        fail(f"{rel}: no set_io constraints found")
    if expect_uncommented and active_count == 0:
        fail(f"{rel}: expected active (uncommented) set_io lines in example PCF")


def validate_sdc(sdc_path: Path) -> None:
    rel = sdc_path.relative_to(ROOT)
    text = sdc_path.read_text(encoding="utf-8")
    if "create_clock" not in text:
        fail(f"{rel}: missing create_clock constraint")


def main() -> int:
    pcf_files = sorted(PCF_DIR.rglob("*.pcf"))
    if not pcf_files:
        fail("No .pcf files found under pcf/")
    for pcf in pcf_files:
        validate_pcf(pcf, expect_uncommented=False)

    example_pcfs = sorted(EXAMPLES_DIR.rglob("*.pcf"))
    if not example_pcfs:
        fail("No example .pcf files found under examples/")
    for pcf in example_pcfs:
        validate_pcf(pcf, expect_uncommented=True)
        ex_dir = pcf.parent
        for req in ("top.v", "Makefile"):
            if not (ex_dir / req).is_file():
                fail(f"{ex_dir.relative_to(ROOT)}: missing {req}")

    sdc_files = sorted(SDC_DIR.rglob("*.sdc"))
    if not sdc_files:
        fail("No .sdc files found under sdc/")
    for sdc in sdc_files:
        validate_sdc(sdc)

    if errors:
        print(f"\nValidation FAILED with {len(errors)} error(s).", file=sys.stderr)
        return 1

    print(
        f"Validation PASSED: {len(pcf_files)} PCF files, {len(example_pcfs)} examples, "
        f"and {len(sdc_files)} SDC files verified."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
