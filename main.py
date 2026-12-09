"""Best Excuse Wins — writes one excuse for a missed deadline."""

import os

EXCUSE = (
    "I finished the work on time, then my phone autocorrected the deadline "
    "to next week and I believed it, because it sounded so sure of itself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
