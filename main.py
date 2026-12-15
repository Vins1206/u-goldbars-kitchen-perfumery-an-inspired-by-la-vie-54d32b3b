"""Kitchen Perfumery — inspired-by La Vie Est Belle recipe entry.

Five candidate formulations scored on subject fit, fidelity to the
public notes (blackcurrant+pear / iris+jasmine+orange blossom /
praline+vanilla+patchouli+tonka), weighable grams summing to a
mixable total, followable steps, and the patch-test note:
1. 10 g total, 20% concentrate in perfumer's alcohol, base-first
   mixing, 2-week maceration. (9/10 — every note present, round
   numbers a kitchen scale can weigh)
2. 30 g batch with 0.01 g precision amounts. (6/10 — unweighable)
3. Oil-only roll-on, no alcohol. (7/10 — muddy top notes)
4. Drops instead of grams. (5/10 — fails the grams requirement)
5. 10 g total but praline-heavy, iris dropped. (6/10 — loses the
   powdery iris heart that defines the public profile)
Winner: candidate 1. Original inspired-by blend from public notes
only, not the proprietary formula.
"""
import os

RECIPE = """Sweet Iris Kitchen Perfume (inspired-by, original blend) - 10 g total
Top: blackcurrant absolute 0.20 g, pear accord 0.30 g.
Heart: iris butter 0.40 g, jasmine absolute 0.30 g, orange blossom 0.20 g.
Base: praline accord 0.25 g, vanilla absolute 0.20 g, patchouli oil 0.10 g, tonka absolute 0.05 g.
Plus perfumer's alcohol 8.00 g (concentrate = 2.00 g, 20%).
Mix: weigh base notes into a clean glass vial first, then heart, then top; stir gently. Add the alcohol, cap, and shake 30 seconds.
Macerate: rest 14 days in a dark cupboard, shaking daily; the praline-vanilla base rounds out and the iris turns powdery-sweet. Decant to a spray bottle.
Safety: patch-test one spray on your inner elbow, wait 24 hours, and skip use if it itches or reddens."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
