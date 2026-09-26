"""Exact deterministic probes of the 12 free lower-jet coefficients.

Each execution solves every required Jacobian and power-support row, retains
literal membership via the same c=s+s^3*t representation, and computes the
unrestricted order-six repair ranks. This is a sample control, not an
exhaustive classification of the 12-parameter family.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
source = (HERE / "verify_repair.py").read_text()
source = source.replace(
    "free = set().union(*(z.free_symbols for z in values)) & set(variables)\n"
    "    return dict(zip(variables, (z.subs({x: 0 for x in free}) for z in values)))",
    "free = set().union(*(z.free_symbols for z in values)) & set(variables)\n"
    "    assignment = {x: lower_parameters.get(str(x), 0) for x in free}\n"
    "    return dict(zip(variables, (z.subs(assignment) for z in values)))")
source = source.replace(
    "assert (rank, augmented_rank) == (27, 28)\n"
    "print('PASS: order-six repair obstruction, exact matrix ranks:', rank, augmented_rank)",
    "print('RANKS', rank, augmented_rank)")
assert "lower_parameters" in source and "assert (rank, augmented_rank)" not in source

samples = [
    {},
    *[{name: value} for name in ("v5", "v6", "v7", "b5", "b6", "b7",
                                  "h5", "h6", "h7", "f5", "f6", "f7")
      for value in (1,)],
    {"v5": 1, "v6": 2, "v7": 3, "b5": 2, "b6": 3, "b7": 4,
     "h5": 3, "h6": 4, "h7": 5, "f5": 4, "f6": 5, "f7": 6},
    {"v5": -1, "v6": 2, "v7": -2, "b5": 3, "b6": -1, "b7": 2,
     "h5": -3, "h6": 1, "h7": 2, "f5": 2, "f6": -2, "f7": 1},
]
for i, params in enumerate(samples):
    output = StringIO()
    with redirect_stdout(output):
        exec(compile(source, "verify_repair.py", "exec"),
             {"lower_parameters": params})
    lines = output.getvalue().splitlines()
    ranks = next(line for line in lines if line.startswith("RANKS "))
    assert lines[0].startswith("PASS: collision endpoints")
    print(f"sample={i} free={params or 'all zero'} {ranks}")
