import os

ENTRY = 'Black Opium-inspired kitchen blend, 100g total: ground coffee 14g, cocoa nibs 4g, vanilla extract 9g, jasmine tea 5g, orange peel 6g, pear peel 4g, cinnamon stick 2g, pink peppercorns 1g, neutral vodka 55g. Bruise peel and spices, add everything to a clean sealed jar, macerate in the dark 14 days, shaking daily. Strain through a coffee filter, rest 48 hours, dilute with vodka to taste. Inspired-by only, not the original scent. Patch-test first; stop if irritated.'


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
