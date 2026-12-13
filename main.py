import os

TEXT = """Parisian Dawn — a Coco Mademoiselle-inspired perfume (30 ml)
You need: a 30 ml spray bottle, dropper, small funnel, perfumer's alcohol, and skin-safe fragrance/essential oils.
Build it upside down, so the sparkle goes in last:
1. Base: 8 drops patchouli, 3 vetiver, 10 vanilla, 8 white musk.
2. Heart: 12 drops May rose, 8 jasmine, 14 lychee — the lychee bridges citrus to rose.
3. Top: 10 drops Sicilian orange, 12 bergamot (bergapten-free).
4. Add 25 ml perfumer's alcohol, cap and shake 30 seconds. Rest overnight in a dark cupboard, shake again, then top up to 30 ml. Wear next day; it rounds out over 3 days.
Label it, patch-test first, keep from flame/eyes, spray wrists and neck. Twist: base first, citrus last, so the opening stays bright without weeks of waiting.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
