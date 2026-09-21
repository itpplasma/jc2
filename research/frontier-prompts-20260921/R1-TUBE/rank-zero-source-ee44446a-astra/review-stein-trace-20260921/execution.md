# Review execution receipt

Date: 2026-09-21 (Europe/Vienna)

```text
python3 --version
Python 3.14.6

python3 independent_oracle.py
PASS checks=1651 mutation=none

python3 independent_oracle.py --mutation mirror
PASS checks=1651 mutation=mirror

python3 independent_oracle.py --mutation drop-pairing
PASS checks=1651 mutation=drop-pairing

independent_oracle.py SHA-256
ca61e68389c355e7ff8c4efebaf6fe4cf54d10fd0bae90e13e81e5ce4010b0a0
```

The oracle is an exact arithmetic/control check only. It does not certify the
common-resolution diffeomorphism, marked torus, Stein exhaustion, or Floer
map.
