#!/usr/bin/env python3
"""Independent libgap replay for the R1-no-fixed-sheet packet.

Run with ``sage -python check_independent.py``.  This intentionally rebuilds
the presentations and the K38 subgroup from the frozen ``*_data.g`` records;
it does not import the packet's GAP procedures.
"""

from pathlib import Path

from sage.all import libgap


ROOT = Path(__file__).resolve().parents[1]


def presentation(name):
    libgap.Read(str(ROOT / name))
    n = int(libgap.eval("n"))
    rels = libgap.eval("rels")
    free = libgap.FreeGroup(n)
    family = libgap.FamilyObj(free.One())

    def word(letters):
        return libgap.AssocWordByLetterRep(family, letters)

    nonempty = [word(r) for r in rels if len(r)]
    return free / nonempty


def simplify_report(name):
    group = presentation(name)
    iso = libgap.IsomorphismSimplifiedFpGroup(group)
    target = libgap.Range(iso)
    images = [libgap.Image(iso, g) for g in group.GeneratorsOfGroup()]
    return len(target.GeneratorsOfGroup()), len(libgap.RelatorsOfFpGroup(target)), images


def k38_index():
    libgap.Read(str(ROOT / "K38n_data.g"))
    n = int(libgap.eval("n"))
    rels = libgap.eval("rels")
    pieces = libgap.eval("pieces")
    free = libgap.FreeGroup(n)
    family = libgap.FamilyObj(free.One())

    def word(letters):
        return libgap.AssocWordByLetterRep(family, letters)

    group = free / [word(r) for r in rels if len(r)]
    free_generators = group.GeneratorsOfGroup()
    bad = [
        p for p in pieces
        if int(p["m"]) == 2 and int(p["expsum"]) in (3, 9)
    ]
    assert len(bad) == 2
    common = set(int(x) for x in bad[0]["S"]).intersection(
        int(x) for x in bad[1]["S"]
    )
    base_sheet = min(common)
    subgroup_words = []
    for piece in bad:
        sheets = [int(x) for x in piece["S"]]
        pos = sheets.index(base_sheet)
        conjugator = piece["v"][pos]
        for local_word in piece["X"]:
            conjugated = word(conjugator) ** (-1) * word(local_word) * word(conjugator)
            image = group.One()
            for letter in conjugated.LetterRepAssocWord():
                index = abs(int(letter)) - 1
                image *= free_generators[index] ** (1 if int(letter) > 0 else -1)
            subgroup_words.append(image)
    return base_sheet, subgroup_words, int(libgap.Index(group, libgap.Subgroup(group, subgroup_words)))


def main():
    for name in ("A6_data.g", "A6swap_data.g", "A6p_data.g", "C295_data.g"):
        gens, relators, images = simplify_report(name)
        print(name, "simplified_gens=", gens, "relators=", relators, "meridian_images=", images)
    base, words, index = k38_index()
    print("K38n base_sheet=", base, "subgroup_words=", words, "index=", index)
    assert simplify_report("A6_data.g")[:2] == (1, 0)
    assert simplify_report("A6swap_data.g")[:2] == (1, 0)
    assert simplify_report("A6p_data.g")[:2] == (1, 0)
    assert simplify_report("C295_data.g")[:2] == (4, 6)
    assert index == 1
    print("PASS: independent libgap replay")


if __name__ == "__main__":
    main()
