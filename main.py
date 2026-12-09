import os
from pathlib import Path

RECIPE = (
    "Madam Moiselle DIY (15ml 95% ethanol, drops):\n"
    "Top: 4 orange, 3 mandarin, 5 FCF bergamot, 2 orange blossom\n"
    "Heart: 5 Turkish rose, 2 jasmine, 2 ylang ylang, 2 mimosa\n"
    "Base: 5 patchouli, 3 white musk, 3 vanilla, 2 vetiver, 1 tonka, 1 opoponax\n"
    "Macerate 4wk dark. Patch-test; flammable."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
