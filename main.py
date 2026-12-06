import os

TEXT = """Nasi Goreng - 15-Minute Indonesian Fried Rice

Ingredients: 2 cups cold day-old jasmine rice; 2 eggs; 2 tbsp kecap manis; 1 tbsp soy sauce; 1 tsp shrimp paste (terasi); 3 shallots, 2 garlic cloves, 1 red chilli, finely chopped; 2 spring onions, sliced; 100 g chicken or prawns; 2 tbsp oil; salt.

Heat a wok on high until smoking; add oil and fry 1 egg sunny-side up 2 minutes until the edges crisp; set aside. Fry shallots, garlic, chilli and shrimp paste 30 seconds until fragrant. Add the chicken; cook 2 minutes. Add the rice, kecap manis and soy sauce; break up any clumps, then toss on high heat for 3-4 minutes until grains separate and glisten. Season and serve hot, topped with the egg and spring onions.

Smoky, sweet-salty and glossy, crisp at the edges, the runny yolk melting through every spoonful."""

out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
