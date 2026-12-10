#!/usr/bin/env python3
"""Write a workable yeasted donut recipe to /output/entry.txt."""
import os

RECIPE = """Classic Yeasted Donuts with Vanilla Glaze — makes 12

DOUGH: 500 g bread flour, 60 g sugar, 7 g instant yeast, 10 g salt, 2 eggs (100 g), 240 ml warm milk (40 C), 60 g soft butter, 1 tsp vanilla extract.

1. Whisk flour, sugar, yeast and salt in a bowl. Add eggs, milk and vanilla; knead 8 min until smooth. Add butter; knead 5 min more until the dough stretches thin without tearing.
2. Cover and rise 60-90 min until doubled in size.
3. Roll dough 1.5 cm thick on a floured surface. Cut 12 rings with a 9 cm cutter and 3 cm hole. Rest 30 min until puffy.
4. Heat 5 cm of oil in a deep pot to 175 C (use a thermometer). Fry 3-4 at a time, 60-75 seconds per side, until golden; let the oil return to 175 C between batches. Drain on a rack.
5. GLAZE: whisk 150 g powdered sugar, 2 tbsp milk, 1 tsp vanilla and a pinch of salt. Dip warm donuts, top side down; set 10 min before serving.

Tip: if the dough is sticky, add flour 1 tbsp at a time, no more than 2 tbsp total."""

def main():
    assert 1 <= len(RECIPE.strip()) <= 1000, "recipe must be 1-1000 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
