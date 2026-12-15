"""Kitchen Perfumery: Inspired-by La Vie Est Belle entry.

Writes one 20 g DIY recipe to /output/entry.txt. Every public note
is present in weighable grams summing to exactly 20.0 g, mixing
runs base-heart-top, maceration is timed, patch test closes it.
"""

from pathlib import Path

LINE = (
    "Inspired-by La Vie Est Belle, 20 g spray (fragrance "
    "oils/absolutes, not food flavourings): pear 0.6 g, "
    "blackcurrant 0.4 g; iris 0.8 g, jasmine 0.6 g, orange "
    "blossom 0.6 g; praline 0.7 g, vanilla 0.5 g, patchouli "
    "0.2 g, tonka bean 0.3 g; perfumer's alcohol 15.3 g. Weigh "
    "base notes into an amber bottle, stir in heart, then top; "
    "add alcohol, cap, shake 30 seconds. Macerate dark and cool "
    "14 days, shaking daily the first week; chill 24 hours, "
    "filter through coffee paper if cloudy, then decant. "
    "Patch-test first: spray inner elbow, wait 24 hours, and "
    "stop if irritation occurs."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
