"""J'adore inspired kitchen perfumery, 30.0 g bottle, 14-day cure."""
from pathlib import Path

TEXT = """Inspired-by blend only, not the proprietary formula. One 30.0 g bottle, 18% fragrance.
Base: musk 0.7 g, vanilla 0.5 g, cedar 0.4 g, blackberry 0.2 g.
Heart: jasmine 0.6 g, lily-of-the-valley 0.4 g, tuberose 0.3 g, freesia 0.25 g, rose 0.25 g, orchid 0.15 g, plum 0.15 g, violet 0.1 g.
Top: pear 0.3 g, magnolia 0.3 g, melon 0.2 g, peach 0.2 g, mandarin 0.2 g, bergamot 0.2 g.
Plus 95% ethanol 24.6 g. Aromatics 5.4 g; 5.4 + 24.6 = 30.0 g.
Mixing: weigh base notes into a clean amber bottle and swirl, add heart notes and swirl smooth. Add top notes, pour in ethanol, cap and shake 30 seconds; rest 10 minutes, shake again.
Maceration: capped in a cool dark cupboard 14 days, invert daily, then chill 1 hour and filter into a spray bottle.
Safety: patch test 24 hours on inner forearm first; flammable, external use only, keep from eyes, children, pets."""

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
