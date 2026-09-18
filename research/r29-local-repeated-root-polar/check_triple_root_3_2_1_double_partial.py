#!/usr/bin/env python3
"""Alias checker for R29 note 19.

The exact symbolic replay lives in the previously derived companion file;
this coordinator-facing name runs that same checker without changing its
scope or adding a new computation.
"""
from __future__ import annotations

import runpy
from pathlib import Path


SOURCE = Path(__file__).with_name(
    "check_triple_root_3_2_1_double_root_partial.py"
)


if __name__ == "__main__":
    runpy.run_path(str(SOURCE), run_name="__main__")
