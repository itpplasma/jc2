#!/bin/sh
set -eu
python3 search.py | sed '/^sha256 /d' > receipt.json
python3 independent_oracle.py < receipt.json
python3 check_controls.py
