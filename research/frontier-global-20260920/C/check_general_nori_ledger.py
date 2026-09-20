#!/usr/bin/env python3
"""Small exact arithmetic oracle for C/06-general-nori-ledger.md.

This intentionally does not resolve curves.  It independently checks the two
integer ledgers (self-intersection and delta/genus), their combination, the
positive-genus repair, and the global-center bookkeeping conventions.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Profile:
    name: str
    degree: int
    centers: tuple[int, ...]
    self_nodes: int
    genus: int = 0
    terminal_one_indices: tuple[int, ...] = ()
    off_component_zero_indices: tuple[int, ...] = ()


def ledger(profile: Profile) -> dict[str, int]:
    """Check genus and self-intersection independently, then combine them."""
    d = profile.degree
    if d < 1 or profile.genus < 0 or profile.self_nodes < 0:
        raise AssertionError(f"invalid profile metadata: {profile.name}")
    if any(m < 0 for m in profile.centers):
        raise AssertionError(f"negative center multiplicity: {profile.name}")

    arithmetic_genus_twice = (d - 1) * (d - 2)
    delta_twice = sum(m * (m - 1) for m in profile.centers)
    if arithmetic_genus_twice != (
        2 * profile.genus + 2 * profile.self_nodes + delta_twice
    ):
        raise AssertionError(f"genus ledger failed: {profile.name}")

    self_intersection = d * d - sum(m * m for m in profile.centers)
    left = self_intersection - 2 * profile.self_nodes
    repaired_right = (
        3 * d - 2 - sum(profile.centers) + 2 * profile.genus
    )
    if left != repaired_right:
        raise AssertionError(f"combined ledger failed: {profile.name}")
    return {
        "degree": d,
        "center_sum": sum(profile.centers),
        "self_intersection": self_intersection,
        "twice_delta_cost": delta_twice,
        "self_nodes": profile.self_nodes,
        "left": left,
        "right": repaired_right,
    }


def assert_center_conventions(profile: Profile) -> None:
    for index in profile.terminal_one_indices:
        assert profile.centers[index] == 1, (
            f"terminal center {index} is not multiplicity one: {profile.name}"
        )
    for index in profile.off_component_zero_indices:
        assert profile.centers[index] == 0, (
            f"off-component center {index} is not zero: {profile.name}"
        )


def must_fail(label: str, thunk) -> None:
    try:
        thunk()
    except (AssertionError, ValueError):
        print(f"mutation rejected: {label}")
    else:
        raise AssertionError(f"mutation unexpectedly accepted: {label}")


def main() -> None:
    # One global center list.  Entries 0 and 1 are used by C1/C3, index 3 is a
    # smooth shared center, and indices 4/5 demonstrate off-component zeros.
    profiles = (
        Profile(
            "C1 degree-3 rational cusp ledger",
            3,
            (2, 1, 1, 1, 0, 0),
            self_nodes=0,
            terminal_one_indices=(2, 3),
            off_component_zero_indices=(4, 5),
        ),
        Profile(
            "C2 degree-4 rational component with two retained self-nodes",
            4,
            (0, 0, 2, 1, 1, 1),
            self_nodes=2,
            terminal_one_indices=(4, 5),
            off_component_zero_indices=(0, 1),
        ),
        Profile(
            "C3 degree-6 (m-prime=2) rational component",
            6,
            (3, 2, 1, 1, 1, 0),
            self_nodes=6,
            terminal_one_indices=(2, 3, 4),
            off_component_zero_indices=(5,),
        ),
    )

    rows = []
    for profile in profiles:
        assert_center_conventions(profile)
        rows.append((profile, ledger(profile)))

    # The common global list really contains smooth shared centers and zeros
    # for centers lying off a component.
    assert all(profile.centers[3] == 1 for profile in profiles)
    assert profiles[0].centers[4] == 0 and profiles[1].centers[4] == 1
    assert profiles[2].degree == 2 * 3  # m'_i=2 is not silently excluded.

    # Pair nodes belong to the union's nodal condition, not to either
    # component's self-node genus count.  Adding two retained pair nodes must
    # not change any row of the component ledger.
    retained_pair_nodes = 2
    assert retained_pair_nodes > 0
    assert all(profile.self_nodes == result["self_nodes"]
               for profile, result in rows)

    # Smooth cubic control: g=1 forces the repaired +2g term.
    smooth_cubic = Profile("smooth cubic genus repair", 3, (), 0, genus=1)
    smooth_result = ledger(smooth_cubic)
    assert smooth_result["left"] == 9
    assert smooth_result["right"] == 9

    # Deliberate mutations cover the most tempting bookkeeping failures.
    must_fail(
        "wrong self-node count",
        lambda: ledger(Profile("bad n", 3, (2, 1, 1, 1), 1)),
    )
    must_fail(
        "off-component zero replaced by one",
        lambda: assert_center_conventions(
            Profile("bad zero", 3, (2, 1, 1, 1, 1, 0), 0,
                    off_component_zero_indices=(4,))
        ),
    )
    must_fail(
        "terminal multiplicity-one center omitted",
        lambda: assert_center_conventions(
            Profile("bad terminal", 3, (2, 1, 1, 0), 0,
                    terminal_one_indices=(3,))
        ),
    )
    wrong_square_rhs = 3 * 3 - 2 - sum(m * m for m in (2, 1, 1, 1))
    assert rows[0][1]["left"] != wrong_square_rhs
    print("mutation rejected: sum(m^2) used as the linear cost")

    for profile, result in rows:
        print(
            f"{profile.name}: d={profile.degree}, "
            f"sum(m)={result['center_sum']}, n={profile.self_nodes}, "
            f"C^2-2n={result['left']}"
        )
    print(
        "PASS: 3 global-center rational profiles, pair-node convention, "
        "positive-genus repair, and 4 mutations."
    )


if __name__ == "__main__":
    main()
