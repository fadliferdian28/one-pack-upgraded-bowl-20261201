# SPDX-License-Identifier: MIT
import os
from pathlib import Path

RECIPE = """One pack, tantan-style. Boost: 1 tbsp peanut butter, 1 tsp each black vinegar, chilli crisp, soy sauce, sesame oil, 1/2 tsp sugar + the sachet. Protein: 1 egg + 60 g firm tofu. Veg: 1/4 cucumber + 1 spring onion. Top: 1 tsp crisp garlic + 1/2 tsp sesame seeds.
1. Boil 500 ml water; cook the egg 6.5 min, cool, peel, halve. 2. Mix the boost in the bowl. 3. Cube the tofu; fry in 1 tsp oil over medium heat, 2 min a side. 4. Slice cucumber thin; toss with 1/2 tsp vinegar + pinch of salt. 5. Cook noodles in the same water 2-3 min; drain, saving 100 ml. 6. Stir 3 tbsp noodle water into the boost; toss in noodles; add water till it coats. 7. Top with tofu, egg, cucumber, onion, garlic, seeds. Eat at once.
Variations: tahini + lime for peanut butter, nutty and sour; 2 tbsp kimchi for cucumber, crunch and heat.
Tips: noodle water a spoon at a time, so the broth coats, never swims. Taste before more salt; the sachet is salty. Eat in 5 min; loosen a thick bowl with hot water, not seasoning."""

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
