from pathlib import Path

RECIPE = """Scallion-Cheddar Omelette | Serves 1
2 large eggs, 1 tsp water, 1/8 tsp fine salt, 1 tsp unsalted butter, 1 tbsp sliced scallion, 2 tbsp grated sharp cheddar.
1. Whisk eggs, water and salt for 20 sec.
2. Melt butter in an 8-inch nonstick pan on medium-low, about 30 sec; stir in scallion for 30 sec.
3. Add eggs. For 30 sec, pull set edges inward and tilt the pan to fill gaps. Cook on medium-low until the top barely moves, about 1-2 min.
4. Scatter cheddar on one half and fold. Cook on medium-low, about 30-60 sec more, until no liquid egg remains and the center reaches 160 F (71 C).
Variations (swap scallion and cheddar):
A. 1 tbsp drained chopped sun-dried tomato + 2 tbsp crumbled feta.
B. 2 tbsp finely diced ripe pear + 2 tbsp grated Gruyere.
Tips: (1) Pour eggs before butter browns. (2) Grate cheese before heating the pan. (3) Slide onto a plate as soon as cooked."""


def main():
    if not 1 <= len(RECIPE) <= 1000 or len(RECIPE.splitlines()) != 10:
        raise ValueError('Expected the full recipe in ten lines and at most 1000 characters.')
    output = Path('/output/entry.txt')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(RECIPE.encode('utf-8'))


if __name__ == '__main__':
    main()
