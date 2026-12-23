import os

ENTRY = """Santal 33, kitchen-table version — 100g batch
Use ready-to-pour fragrance accords/oils. Weigh on a 0.1g scale into a clean glass jar, in this order:
sandalwood accord 7.0g, cedarwood oil 3.0g, iris accord 2.4g, ambrox accord 2.0g, leather accord 1.8g, papyrus accord 1.6g, cardamom oil 1.2g, violet accord 1.0g, perfumer's alcohol 79.5g, distilled water 0.5g. Total: 100.0g.
1) Swirl the accords and oils 1 minute so iris and leather melt into the sandalwood.
2) Add the alcohol, then the water; cap, shake 30 seconds, label with the date.
3) Macerate in a dark cupboard for 4 weeks (the curing time): shake daily in week 1, then twice a week, so cardamom and violet soften into the woody-leather base.
4) Rest 2 days; if cloudy, pour through a coffee filter into a spray bottle.
Patch test first: spray a small patch on your inner elbow and wait 24 hours — do not wear it wider if skin turns red, itchy or burning. Keep away from eyes and flames; the alcohol is flammable.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
