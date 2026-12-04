from pathlib import Path

# Protein estimate sums eggs, yogurt, oats, peas, cheddar and bread.
RECIPE = """Cheese-Lace Oat Fritter Melt, Garlic Yogurt, Hot Honey
Serves 1. 10 minutes, one pan. Protein: about 44g.
Ingredients: 40g oats; 2 eggs; 100g Greek yogurt; 60g frozen peas; 30g grated cheddar; 2 bread slices (60g); 1 garlic clove, grated; 1 tsp each lemon juice, oil, honey; 1/2 tsp each smoked paprika, salt; 1/4 tsp each chilli flakes, black pepper.
1. Stir 70g yogurt with garlic, lemon, 1/4 tsp salt. Rinse peas under warm tap 20 seconds; drain well.
2. Whisk eggs, rest of yogurt, oats, peas, paprika, pepper, remaining salt. Rest 2 minutes; meanwhile toast bread in dry pan, 1 minute a side, till crisp. Lift out.
3. Heat oil on medium. Spread batter into 15cm round; cook 3 minutes till edge sets, base deep gold. Flip.
4. Scatter cheddar over fritter, some onto pan; cook 90 seconds till rim is amber lace, lifting cleanly.
5. Spread yogurt on both toasts, add fritter, drizzle honey mixed with chilli, close, press 10 seconds. Cut: lace shatters, peas pop, cool yogurt meets hot honey.
"""


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe length {len(RECIPE)} outside 1..1000")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
