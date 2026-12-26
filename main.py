"""One-Line Recipe for the Perfect Pancakes: tall, tender, golden."""

import os

LINE = (
    "Whisk 250g flour, 2 tsp baking powder, 1/2 tsp soda, 1 tbsp sugar, "
    "salt into 300ml buttermilk, 1 egg, 30g browned butter; rest lumpy "
    "10 min, fry on medium-low, flip when bubbles pop, never press."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
