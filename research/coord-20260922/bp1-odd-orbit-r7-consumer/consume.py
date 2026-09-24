#!/usr/bin/env python3
"""Apply the reviewed odd-orbit parity formula to frozen census witnesses.

This consumer has no imports from the odd-orbit packet.  It independently
computes the central h-block quotient and compares the cycle-count defect
with the binary rank of the lifted knot relator plus the actual a-cycle
meridian fillings.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

Perm = tuple[int, ...]


def compose(p: Perm, q: Perm) -> Perm:
    """Apply p first, then q, matching the item-2 census convention."""
    return tuple(q[p[i]] for i in range(len(p)))


def inverse(p: Perm) -> Perm:
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def power(p: Perm, n: int) -> Perm:
    if n < 0:
        return power(inverse(p), -n)
    r = tuple(range(len(p)))
    while n:
        if n & 1:
            r = compose(r, p)
        p = compose(p, p)
        n >>= 1
    return r


def cycles(p: Perm) -> list[list[int]]:
    unseen = set(range(len(p)))
    out = []
    while unseen:
        start = min(unseen)
        cur, block = start, []
        while cur in unseen:
            unseen.remove(cur)
            block.append(cur)
            cur = p[cur]
        out.append(block)
    return out


def cycle_type(p: Perm) -> list[int]:
    """Return the central block permutation's cycle lengths."""
    return sorted((len(block) for block in cycles(p)), reverse=True)


def components(a: Perm, b: Perm) -> list[list[int]]:
    unseen = set(range(len(a)))
    out = []
    while unseen:
        seed = min(unseen)
        seen, todo = {seed}, [seed]
        while todo:
            v = todo.pop()
            for p in (a, b, inverse(a), inverse(b)):
                w = p[v]
                if w not in seen:
                    seen.add(w)
                    todo.append(w)
        unseen -= seen
        out.append(sorted(seen))
    return out


def restrict(p: Perm, block: list[int]) -> Perm:
    pos = {v: i for i, v in enumerate(block)}
    return tuple(pos[p[v]] for v in block)


def quotient(p: Perm, hblocks: list[list[int]]) -> Perm:
    owner = {v: j for j, block in enumerate(hblocks) for v in block}
    out = []
    for block in hblocks:
        image = {owner[p[v]] for v in block}
        if len(image) != 1:
            raise ValueError("central h-block not preserved")
        out.append(image.pop())
    return tuple(out)


def rank_binary(columns: list[list[int]]) -> int:
    basis: dict[int, int] = {}
    for col in columns:
        word = 0
        for i, x in enumerate(col):
            word |= (x & 1) << i
        while word:
            pivot = word.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = word
                break
            word ^= basis[pivot]
    return len(basis)


def cellular_columns(a: Perm, b: Perm, n: int) -> list[list[int]]:
    """Independent binary chain model with actual a-cycle fillings."""
    N = len(a)
    perms = (a, b)
    invs = (inverse(a), inverse(b))
    word = [(i % 2, 1) for i in range(n)]
    word += [((i + 1) % 2, -1) for i in reversed(range(n))]
    cols: list[list[int]] = []
    for start in range(N):
        col = [0] * (2 * N)
        cur = start
        for g, sign in word:
            if sign > 0:
                col[g * N + cur] += 1
                cur = perms[g][cur]
            else:
                cur = invs[g][cur]
                col[g * N + cur] -= 1
        if cur != start:
            raise ValueError("lifted relator does not close")
        cols.append(col)
    for block in cycles(a):
        col = [0] * (2 * N)
        for i in block:
            col[i] = 1
        cols.append(col)
    return cols


def one_component(a: Perm, b: Perm, n: int) -> dict:
    N = len(a)
    if N % 2 == 0 or n % 2 == 0:
        return {"N": N, "n": n, "eligible": False, "reason": "even local degree or exponent"}
    c = compose(a, b)
    k = (n - 1) // 2
    if compose(power(c, k), a) != compose(b, power(c, k)):
        raise ValueError("witness fails T(2,n) relation")
    x, h = compose(power(c, k), a), power(c, n)
    if power(x, 2) != h or compose(h, a) != compose(a, h):
        raise ValueError("central identity failed")
    hblocks = cycles(h)
    d = len(hblocks[0])
    if any(len(block) != d for block in hblocks) or d % 2 == 0:
        raise ValueError("central blocks do not have a common odd length")
    a0, c0, x0 = (quotient(p, hblocks) for p in (a, c, x))
    if power(x0, 2) != tuple(range(len(hblocks))):
        raise ValueError("quotient half twist is not an involution")
    za, zc, zx = (len(cycles(p)) for p in (a0, c0, x0))
    r = sum(i == x0[i] for i in range(len(x0)))
    defect = zx + 1 - za - zc
    twice_g = 2 - za - zx - zc + len(hblocks)
    if twice_g < 0 or twice_g % 2:
        raise ValueError("invalid quotient base genus")
    g = twice_g // 2
    observed = N + 1 - rank_binary(cellular_columns(a, b, n))
    if observed != defect:
        raise ValueError(f"formula/check mismatch: {defect} != {observed}")
    return {"N": N, "n": n, "eligible": True, "fibre_order": d,
            "base_degree": len(hblocks), "z_a0": za, "z_c0": zc,
            "z_x0": zx, "fixed_x0": r, "base_genus": g,
            "block_permutations": {"a0": list(a0), "c0": list(c0),
                                   "x0": list(x0)},
            "block_cycle_types": {"a0": cycle_type(a0),
                                   "c0": cycle_type(c0),
                                   "x0": cycle_type(x0)},
            "defect": defect, "cellular_b1": observed,
            "status": "REJECT-POSITIVE" if defect > 0 else "ZERO-SURVIVOR"}


def parse_witness(path: Path) -> list[dict]:
    out = []
    for line in path.read_text().splitlines():
        if not line.startswith("W "):
            continue
        fields = dict(part.split("=", 1) for part in line.split()[1:] if "=" in part)
        a = tuple(map(int, fields.pop("A").split(",")))
        b = tuple(map(int, fields.pop("B").split(",")))
        fields["A"] = a; fields["B"] = b
        for key in ("root", "class", "slot", "U", "o", "n"):
            fields[key] = int(fields[key])
        out.append(fields)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("witness", type=Path, nargs="+")
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()
    rows = []
    for path in args.witness:
        for row in parse_witness(path):
            a, b = row.pop("A"), row.pop("B")
            comps = components(a, b)
            row["components"] = [len(block) for block in comps]
            row["odd_components"] = []
            for block in comps:
                aa, bb = restrict(a, block), restrict(b, block)
                if len(block) % 2:
                    info = one_component(aa, bb, row["n"])
                    row["odd_components"].append(info)
            row["pair_status"] = (
                "POSITIVE" if any(x.get("defect", 0) > 0 for x in row["odd_components"])
                else "ZERO/EVEN"
            )
            rows.append(row)
    result = {"status": "PASS", "rows": rows,
              "positive": sum(x["pair_status"] == "POSITIVE" for x in rows),
              "zero_or_even": sum(x["pair_status"] == "ZERO/EVEN" for x in rows)}
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
