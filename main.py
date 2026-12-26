"""One-line pancake recipe: tall, tender, golden, cookable tonight."""
import os
from pathlib import Path

LINE = (
    "Whisk 1 cup flour, 2 tsp baking powder, ½ tsp salt, "
    "¾ cup buttermilk, 1 egg and 2 tbsp melted butter until just "
    "lumpy; rest 10 minutes, cook medium-low, flip when bubbles pop, "
    "finish with flaky salt."
)
LIMIT = 200


def validate(text):
    """One sentence, inside the character gate, nothing after it."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("recipe outside the character gate")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence")
    return text


def main():
    dest = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(validate(LINE), encoding="utf-8")
    print(dest.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
