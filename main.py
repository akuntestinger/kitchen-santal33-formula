"""Kitchen Perfumery: The Inspired-by Santal 33 Formula.

Writes the perfume formula entry text to /output/entry.txt.
Falls back to ./entry.txt when /output cannot be written (local runs).
Deterministic: the same entry text is written on every run.
"""

import os

ENTRY = """Kitchen Santal 33 - 10.00g concentrate
TOP: 0.40g cardamom oil.
HEART: 0.80g alpha-ionone (violet-iris), 1.10g Atlas cedarwood oil, 0.10g cypriol oil (dry papyrus).
BASE: 3.40g Iso E Super, 2.40g Polysantol, 0.40g Javanol, 0.70g ambroxan crystals, 0.50g amyris oil, 0.20g Suederal LT leather accord.
All sold in 10-30ml bottles by DIY perfumery shops; use a 0.01g scale, amber glass. Dissolve ambroxan in 5g of the alcohol first, then combine; mix base, heart, cardamom last; warm sealed bottle in hand-hot water (never flame), stir clear. Rest 7 days dark. Bottle 9g concentrate + 41g perfumer's alcohol = 50g at 18% EDP; keep spare 1g to adjust after testing. Macerate 14 more days, shake gently daily in week one. Expect creamy sandalwood, cardamom sparkle, violet powder, dry cedar-leather, musky ambrox trail.
Safety: stay under each supplier's IFRA leave-on limit; patch-test final 18% spray on inner elbow 24h, never on broken skin/near eyes; stop if red/itchy. Ethanol is flammable."""


def write_entry():
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = os.path.join("/output", "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    os.chmod(output_path, 0o644)
    return output_path


def main():
    output_path = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
