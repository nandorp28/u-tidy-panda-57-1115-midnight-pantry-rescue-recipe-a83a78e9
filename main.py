#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

Assembles one recipe card from structured parts (title, ingredients with
exact ratios, numbered method, pro tip), checks its length, and writes it
to /output/entry.txt.
"""

import os

TITLE = "Midnight Egg Fried Rice - 1 bowl, 8 minutes"

INGREDIENTS = [
    "200g cold cooked rice (1.5 cups)",
    "2 eggs",
    "80g frozen peas",
    "2 spring onions, sliced",
    "1 tbsp oil",
    "2 tsp soy sauce",
    "0.5 tsp sugar",
    "0.25 tsp salt",
    "0.25 tsp pepper",
]

STEPS = [
    "Min 0: beat eggs with the salt; break up rice clumps with wet fingers.",
    "Min 1: heat a wok or large pan on high 1 minute; add 2 tsp oil, swirl.",
    "Min 2: add eggs, stir 20 seconds to soft ribbons, tip onto a plate.",
    "Min 3: add last 1 tsp oil and the rice in one flat layer; leave 90 seconds so the base crisps.",
    "Min 5: stir-fry 1 minute, add peas, cook 1 minute until hot through.",
    "Min 7: return egg; add soy, sugar, pepper; toss 30 seconds, scatter spring onion, eat. Still bland? Add soy 0.5 tsp at a time.",
]

TIP = (
    "Pro tip: drizzle soy around the hot edge of the pan, not over the rice - "
    "it caramelises there instead of steaming the grains soggy."
)


def build_card():
    lines = [TITLE, "You need: " + ", ".join(INGREDIENTS) + "."]
    lines.extend(f"{i}. {step}" for i, step in enumerate(STEPS, start=1))
    lines.append(TIP)
    return "\n".join(lines) + "\n"


def main():
    card = build_card()
    assert 600 <= len(card) <= 950, f"card is {len(card)} chars, want 600-950"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(card)
    print(card)
    print(f"({len(card)} characters)")


if __name__ == "__main__":
    main()
