"""Write one Yelp-style review from a pack of instant noodles."""

import os
import sys

REVIEW = (
    "★★☆☆☆ Third packet this week, served at 2:07 a.m. in yesterday's "
    "unwashed tea mug over an essay due at nine — he calls me dinner, but I'm "
    "really his snooze button with seasoning."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
