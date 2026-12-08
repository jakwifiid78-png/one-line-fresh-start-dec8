"""Write one warm, actionable line of advice for a fresh start to /output/entry.txt."""

import os

ENTRY = "Let today be small on purpose: one clean corner, one honest call, one early night."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
