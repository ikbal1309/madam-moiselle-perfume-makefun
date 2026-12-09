from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

RECIPE = (
    "Madam Moiselle DIY: mix 15ml 95% ethanol+drops "
    "T:5 orange,4 mandarin,5 FCF bergamot,3 orange blossom;"
    "H:5 Turkish rose,4 jasmine,3 ylang ylang,2 mimosa;"
    "B:6 patchouli,5 white musk,3 vanilla,2 vetiver,2 tonka,1 opoponax. "
    "Age 4w dark, shake daily for warm amber. Patch-test; flammable"
)


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 280, f"Recipe length out of bounds: {len(text)}"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
