"""Texts From Your Future Self — make.fun entry.

Writes one funny text message from the writer's future self to
/output/entry.txt. Standard library only.
"""

import os

LINE = (
    "Hey, it's you from 2036. The plant is dead. "
    "It was dead in 2026 too — please stop watering the plastic one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
