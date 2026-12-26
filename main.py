"""Write the one-line pancake recipe to /output/entry.txt."""

import os

LINE = (
    "Mix 2c flour, 2tsp baking powder, ½tsp soda, 2tbsp sugar, ½tsp salt "
    "with 1¾c buttermilk, 2 eggs, 3tbsp butter, lumpy; rest 10min, fry "
    "medium-low lidded 30sec to steam-dome, flip when bubbles pop open."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
