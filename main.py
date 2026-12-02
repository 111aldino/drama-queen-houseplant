import os

ENTRY_TEXT = "Day 12 without water. My will is final: the cactus inherits my pot, you inherit the guilt. Do not water my corpse."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
