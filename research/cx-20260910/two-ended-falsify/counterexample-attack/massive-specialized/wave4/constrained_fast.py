"""Fast exact lifting for restored constrained lines.

The original solver factors the first two-minor resultant before using the
remaining tail minors.  On repeated high-degree resultants this can dominate
the run.  This variant performs a small deterministic prefilter: it takes
gcds with two additional exact minor resultants before factorisation.  The
prefilter is an exact projection refinement; stopping early only leaves more
work for the existing lifting stage and cannot discard a locus.
"""
import argparse
import hashlib
import itertools
import json
import signal
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import constrained as base
import slice_v2 as s


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def atomic(path, data):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n")
    temporary.replace(path)


def run(case, output, prefilter_minors=2):
    started = time.monotonic()

    def save():
        state["seconds"] = time.monotonic() - started
        atomic(output, state)

    state = {
        "schema": "jc2-restored-constrained-line-fast/1",
        "case": case,
        "source_sha256": sha(__file__),
        "dependencies": {
            "constrained.py": sha(base.__file__),
            "slice_v2.py": sha(s.__file__),
        },
        "status": "BUILDING",
        "factors": [],
        "projection_refinement": [],
        "scope": (
            "Entire complex high-parameter line and terminal coefficient for "
            "fixed restored monomials. Necessary slice at z=1; no full source "
            "Keller candidate is asserted."
        ),
    }
    save()

    rows, cols, matrix, delta, degree = base.build(case)
    width = len(cols)
    if len(rows) < width:
        state["status"] = "UNRESOLVED_TOO_FEW_PRELIMINARY_ROWS"
        save()
        return

    first = tuple(range(width))
    second = tuple(range(width - 1)) + (len(rows) - 1,)
    cache = {
        first: base.minor(matrix, delta, first, degree),
        second: base.minor(matrix, delta, second, degree),
    }
    first_minor, second_minor = cache[first], cache[second]
    state.update(
        rows=rows,
        columns=cols,
        terminal_degree_bound=degree,
        first=[s.enc(x) for x in first_minor],
        second=[s.enc(x) for x in second_minor],
        status="ELIMINATING",
    )
    save()

    projected = s.sylvester(first_minor, second_minor)
    state["projected_gcd"] = s.enc(projected)
    state["status"] = "PROJECTION_READY"
    save()
    if not projected:
        state["status"] = "UNRESOLVED_IDENTICALLY_ZERO_PROJECTION"
        save()
        return
    if projected.degree() == 0:
        state["status"] = "ALL_COMPLEX_LINE_EXCLUDED"
        save()
        return

    # Refine before factorisation.  These are exact resultants and gcds over
    # QQ, so every common zero of all minors remains in the refined polynomial.
    candidates = itertools.combinations(range(len(rows)), width)
    used = 0
    for indices in candidates:
        if indices in (first, second):
            continue
        extra = base.minor(matrix, delta, indices, degree)
        eliminant = s.sylvester(first_minor, extra)
        before = projected.degree()
        projected = base.s.monic(projected.gcd(eliminant))
        state["projection_refinement"].append(
            {
                "rows": [rows[i] for i in indices],
                "eliminant_degree": eliminant.degree(),
                "degree_before": before,
                "degree_after": projected.degree(),
            }
        )
        used += 1
        state["projected_gcd"] = s.enc(projected)
        save()
        if projected.degree() == 0 or used >= prefilter_minors:
            break
    if projected.degree() == 0:
        state["status"] = "ALL_COMPLEX_LINE_EXCLUDED"
        save()
        return

    _, factors = projected.factor_squarefree()
    pending = [(base.s.monic(value), multiplicity)
               for value, multiplicity in factors]
    while pending:
        modulus, multiplicity = pending.pop()
        try:
            common = base.s.ygcd(first_minor, second_minor, modulus)
            if len(common) > 1:
                for indices in itertools.combinations(range(len(rows)), width):
                    if indices in (first, second):
                        continue
                    if indices not in cache:
                        cache[indices] = base.minor(matrix, delta, indices, degree)
                    common = base.s.ygcd(common, cache[indices], modulus)
                    if len(common) == 1:
                        break
            factor = {
                "factor": s.enc(modulus),
                "multiplicity": multiplicity,
                "common_polynomial_y": [s.enc(value) for value in common],
                "remaining_common_degree": len(common) - 1,
            }
            if not common and modulus.degree() == 1:
                factor["terminal_free"] = base.free_terminal(
                    case, -modulus[0] / modulus[1]
                )
                factor["status"] = factor["terminal_free"]["status"]
            elif len(common) == 1:
                factor["status"] = "EXCLUDED_BY_PRELIMINARY_EQUATIONS"
            elif len(common) == 2:
                try:
                    factor["full_tail"] = base.rank_certificate(case, factor)
                    factor["status"] = factor["full_tail"]["status"]
                except (ValueError, StopIteration):
                    factor["status"] = "UNRESOLVED_FULL_TAIL_NONUNIT"
            else:
                factor["status"] = "UNRESOLVED_NONLINEAR_TERMINAL_LOCUS"
            state["factors"].append(factor)
            state["status"] = "LIFTING"
            save()
        except s.SplitLocus as split:
            divisor = split.args[0]
            quotient, remainder = divmod(modulus, divisor)
            assert not remainder and min(divisor.degree(), quotient.degree()) > 0
            pending.extend(
                (base.s.monic(value), multiplicity)
                for value in (divisor, quotient)
            )

    excluded = {
        "EXCLUDED_BY_PRELIMINARY_EQUATIONS",
        "FULL_TAIL_EXCLUDED_BY_UNIT_MINOR",
        "FULL_TERMINAL_LINE_EXCLUDED",
    }
    state["status"] = (
        "ALL_COMPLEX_LINE_EXCLUDED"
        if all(factor["status"] in excluded for factor in state["factors"])
        else "NECESSARY_LOCUS_REMAINS"
    )
    save()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("case", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seconds", type=int, default=3600)
    parser.add_argument("--prefilter-minors", type=int, default=2)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.output.exists():
        raise ValueError("preserve existing output; use explicit new attempt path")
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("task budget")))
    signal.alarm(args.seconds)
    try:
        run(json.loads(args.case.read_text()), args.output, args.prefilter_minors)
    except Exception as error:
        state = json.loads(args.output.read_text()) if args.output.exists() else {}
        state.update(status="UNRESOLVED", error=repr(error))
        atomic(args.output, state)
    signal.alarm(0)
    result = json.loads(args.output.read_text())
    receipt = {
        "status": result["status"],
        "output_sha256": sha(args.output),
        "source_sha256": sha(__file__),
        "case_sha256": sha(args.case),
    }
    atomic(args.output.with_suffix(".receipt.json"), receipt)
    print(json.dumps(receipt), flush=True)


if __name__ == "__main__":
    main()
