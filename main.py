from pathlib import Path

RULE = (
    "With deepest affection, please cover your splatter, answer the beep, "
    "and spare us fish; may your lunch be warm and your Tupperware stay found."
)

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(RULE + "\n", encoding="ascii")
print(RULE)
