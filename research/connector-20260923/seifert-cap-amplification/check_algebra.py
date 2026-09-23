"""Exact arithmetic sanity checks for proof.md; NOT a topology certificate."""
from fractions import Fraction
from itertools import combinations, product


def main() -> None:
    # Recover both regular framings from the slope h=m-lambda and the
    # homology of an oriented two-component link exterior.
    regular = 0
    for linking in range(-100, 101):
        ni = nj = linking + 1
        assert ni + nj - 2 * linking == 2
        # Mutation: changing the cap slope to h=m+lambda reverses this test.
        assert (linking - 1) * 2 - 2 * linking == -2
        regular += 1

    exceptional = 0
    for a, b in product(range(2, 102), repeat=2):
        # Positive Hopf orientation: an integral exceptional framing is >0.
        np = (Fraction(1 + b, a), Fraction(1 + a, b))
        assert all(n > 0 for n in np)
        # Negative Hopf orientation: at least one framing is nonintegral.
        nm = (Fraction(1 - b, a), Fraction(1 - a, b))
        assert any(n.denominator != 1 for n in nm)
        exceptional += 1

    patterns = 0
    for number in range(3, 9):
        for nex in range(3):
            for positions in combinations(range(number), nex):
                for orders in product(range(2, 12), repeat=nex):
                    caps = [1] * number
                    for position, order in zip(positions, orders):
                        caps[position] = order
                    nregular = caps.count(1)
                    assert nregular >= 2 or (number == 3 and nex == 2)
                    patterns += 1

    # A determinant-only/homology-sphere control: three exceptional orders
    # can make all diagonal numbers integral. This does NOT give an S^3
    # Seifert fibration or an actual source.
    caps = (2, 3, 5)
    determinant_factor = 30
    diag = [Fraction(1, a) - Fraction(determinant_factor, a * a) for a in caps]
    assert diag == [-7, -3, -1]
    assert sum(a > 1 for a in caps) == 3  # violates the S^3 condition

    print(f"PASS {regular} regular-link framings and their sign mutations")
    print(f"PASS {exceptional} exceptional-order pairs in both Hopf orientations")
    print(f"PASS {patterns} cap patterns, 3 <= h <= 8, exceptional orders <= 11")
    print("PASS (2,3,5) control: integral diagonal does not certify source S^3")
    print("No CAS test certifies the source adapter, cap orientation, or embedded sphere.")


if __name__ == "__main__":
    main()
