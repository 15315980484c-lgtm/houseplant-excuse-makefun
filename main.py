"""Write the houseplant's excuse to /output/entry.txt."""

import os

SENTENCE = (
    "I didn't die of thirst, darling; I resigned when your holiday "
    "plan was 3 ice cubes, a 'good luck' note, and the cat as my "
    "emergency contact."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(SENTENCE)
    except OSError:
        # The entry target is the only output; never write beside the script.
        pass


if __name__ == "__main__":
    main()
