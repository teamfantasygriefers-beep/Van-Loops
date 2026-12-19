"""Adds what the kit builder and the shopping lists need to recipes.json, and a few recipes that use more gear.

Per recipe:
  gear  gear ids the recipe needs; "a|b" means either one (ids are the kit builder's, in views_snippet.html KIT)
  sv    servings the quantities make (3: two adults and a toddler, with a little to spare)
  q     [amount, unit] for each ingredient in ing, in order ("" unit = a count)
  k     how each ingredient keeps: "p" pantry (shelf-stable), "c" cold (cooler or fridge), "f" fresh (produce and bread: buy close to use)
Run: python3 recipes_kit.py   (rewrites recipes.json; build_page.py puts it in the page as D.RC)
"""
import json

KIT = {
    # id: (gear, [(amount, unit, keep), ...]) for the existing recipes, same order as their "ing"
    "oats": (["jars", "cooler|fridge"], [(1.5, "cup", "p"), (1.5, "cup", "c"), (2, "tbsp", "p"), (3, "tbsp", "p"), (1.5, "cup", "f"), (2, "tbsp", "p")]),
    "pancakes": (["stove", "skillet", "spatula", "jars"], [(2, "cup", "p"), (1.5, "cup", "p"), (2, "tbsp", "p"), (1, "cup", "f"), (0.25, "cup", "p")]),
    "burritos": (["stove", "skillet|foil"], [(6, "", "f"), (8, "", "c"), (1, "can", "p"), (1.5, "cup", "c"), (2, "cup", "c"), (0.5, "cup", "c")]),
    "eggtacos": (["stove", "skillet", "spatula"], [(6, "", "c"), (8, "", "f"), (2, "", "f"), (0.75, "cup", "c"), (0.5, "cup", "c")]),
    "frenchtoast": (["stove", "skillet", "spatula", "bowl"], [(8, "slices", "f"), (5, "", "c"), (0.5, "cup", "c"), (1, "tsp", "p"), (2, "tbsp", "c"), (0.25, "cup", "p"), (2, "cup", "f")]),
    "yogurt": (["cooler|fridge"], [(32, "oz", "c"), (1.5, "cup", "p"), (2, "cup", "f"), (2, "tbsp", "p")]),
    "hashbrown": (["stove", "skillet", "lid", "spatula", "knife", "board"], [(1.5, "lb", "f"), (1, "", "f"), (1, "", "f"), (6, "", "c"), (0.75, "cup", "c"), (2, "tbsp", "p"), (1, "pinch", "p")]),
    "wraps": (["knife", "board"], [(6, "", "f"), (10, "oz", "c"), (1, "", "f"), (1, "cup", "f"), (2, "cup", "f"), (4, "oz", "c")]),
    "pbj": (["knife"], [(6, "", "f"), (0.5, "cup", "p"), (0.33, "cup", "p"), (2, "", "f"), (4, "", "c"), (1, "box", "p")]),
    "caprese": (["knife", "board"], [(1, "loaf", "f"), (8, "oz", "c"), (3, "", "f"), (1, "bunch", "f"), (0.33, "cup", "c"), (2, "tbsp", "p")]),
    "quesadilla": (["stove", "skillet", "spatula", "opener"], [(6, "", "f"), (2, "cup", "c"), (1, "can", "p"), (0.5, "cup", "c"), (0.5, "cup", "c")]),
    "pastasalad": (["jars", "cooler|fridge"], [(12, "oz", "p"), (1.5, "cup", "f"), (1, "", "f"), (0.5, "cup", "p"), (8, "oz", "c"), (0.5, "cup", "p"), (1, "can", "p")]),
    "ramen": (["stove", "pot"], [(3, "packs", "p"), (1.5, "cup", "c"), (3, "", "c"), (3, "", "f"), (1, "tbsp", "p"), (1, "tsp", "p")]),
    "chili": (["stove", "pot", "opener"], [(1, "can", "p"), (1, "can", "p"), (1, "can", "p"), (1, "can", "p"), (1, "", "f"), (1, "packet", "p"), (1, "cup", "c"), (1, "bag", "p")]),
    "foil": (["fire", "foil", "tongs", "knife", "board"], [(1.5, "lb", "f"), (2, "", "f"), (1, "", "f"), (1, "", "f"), (2, "tbsp", "p"), (1, "tsp", "p"), (1, "tsp", "p"), (1, "roll", "p"), (4, "", "c")]),
    "tacos": (["stove", "pot|skillet", "opener", "knife", "board"], [(2, "cans", "p"), (1, "packet", "p"), (8, "", "f"), (2, "cup", "f"), (2, "", "f"), (1, "cup", "c"), (2, "", "f"), (0.5, "cup", "c"), (1, "", "f")]),
    "pesto": (["stove", "pot", "colander"], [(12, "oz", "p"), (6, "oz", "c"), (1, "cup", "c"), (0.5, "cup", "c"), (1, "cup", "f")]),
    "curry": (["stove", "pot", "opener"], [(2, "cans", "p"), (1, "can", "p"), (2, "tbsp", "p"), (4, "cup", "f"), (1, "", "f"), (2, "pouches", "p"), (4, "", "f")]),
    "pizza": (["stove", "skillet", "lid"], [(4, "", "f"), (0.75, "cup", "p"), (8, "oz", "c"), (1.5, "cup", "f")]),
    "burgers": (["stove|grate", "skillet|grate", "spatula"], [(4, "", "c"), (4, "", "f"), (4, "slices", "c"), (4, "leaves", "f"), (1, "", "f"), (8, "", "p"), (1, "set", "p")]),
    "grilledcheese": (["stove", "skillet", "pot", "spatula"], [(8, "slices", "f"), (6, "oz", "c"), (2, "tbsp", "c"), (1, "carton", "p")]),
    "stirfry": (["stove", "skillet", "pot", "spatula"], [(14, "oz", "c"), (16, "oz", "c"), (0.5, "cup", "p"), (2, "pouches", "p"), (1, "tbsp", "p"), (1, "tbsp", "p")]),
    "mac": (["stove", "pot", "colander"], [(2, "boxes", "p"), (0.5, "cup", "c"), (2, "tbsp", "c"), (2, "cup", "c")]),
    "smores": (["fire", "sticks", "foil"], [(1, "box", "p"), (3, "", "p"), (1, "bag", "p"), (3, "", "f"), (0.5, "cup", "p"), (1, "roll", "p")]),
}

NEW = [
    dict(id="oatmeal", n="Hot oatmeal bar", m=["b"], t=8, how="stove", veg=1, kid=1, gear=["stove", "kettle|pot"],
         ing=["Quick oats", "Milk", "Brown sugar", "Raisins", "Walnuts or almonds", "Bananas"],
         q=[[2, "cup"], [0.5, "cup"], [3, "tbsp"], [0.33, "cup"], [0.33, "cup"], [2, ""]], k=["p", "c", "p", "p", "p", "f"],
         steps=["Boil about 4 cups of water.", "Stir it into the oats in bowls, about 1 part oats to 2 parts water, and let them sit 2 minutes.", "Add a splash of milk and let everyone top their own."],
         tip="Warms everyone up on a cold morning; the same kettle makes the coffee."),
    dict(id="bagels", n="Bagel egg sandwiches", m=["b"], t=12, how="stove", veg=1, kid=1, gear=["stove", "skillet", "spatula"],
         ing=["Bagels", "Eggs", "Cheese slices", "Spinach", "Butter"],
         q=[[3, ""], [4, ""], [3, "slices"], [1, "cup"], [1, "tbsp"]], k=["f", "c", "c", "f", "c"],
         steps=["Toast the cut bagels face-down in the buttered pan.", "Fry or scramble the eggs and melt the cheese on top.", "Stack with spinach and close them up."]),
    dict(id="shakshuka", n="One-pan shakshuka", m=["b", "d"], t=25, how="stove", veg=1, kid=0, gear=["stove", "skillet", "lid", "opener", "knife", "board"],
         ing=["Eggs", "Crushed tomatoes (28 oz can)", "Onion", "Bell pepper", "Garlic", "Cumin and paprika", "Feta", "Crusty bread"],
         q=[[6, ""], [1, "can"], [1, ""], [1, ""], [2, "cloves"], [2, "tsp"], [3, "oz"], [1, "loaf"]], k=["c", "p", "f", "f", "f", "p", "c", "f"],
         steps=["Soften the onion and pepper in oil, then add the garlic and spices.", "Pour in the tomatoes and simmer 10 minutes.", "Make wells, crack in the eggs, cover and cook until the whites set.", "Crumble feta over the top and scoop it up with bread."],
         tip="Keep the toddler's portion mild: take some sauce out before the spices go in."),
    dict(id="lentil", n="One-pot red lentil soup", m=["d"], t=30, how="stove", veg=1, kid=1, gear=["stove", "pot", "opener", "knife", "board"],
         ing=["Red lentils", "Carrots", "Onion", "Canned diced tomatoes", "Veggie broth (carton)", "Cumin", "Lemon", "Bread"],
         q=[[1.5, "cup"], [2, ""], [1, ""], [1, "can"], [1, "carton"], [1, "tsp"], [1, ""], [1, "loaf"]], k=["p", "f", "f", "p", "p", "p", "f", "f"],
         steps=["Soften the onion and carrots in oil.", "Add the lentils, tomatoes, broth and cumin.", "Simmer about 20 minutes until the lentils fall apart; squeeze in lemon."],
         tip="Mostly pantry food, so it's a good night three or four into a stretch without a store."),
    dict(id="nachos", n="Skillet campfire nachos", m=["d"], t=15, how="fire", veg=1, kid=1, gear=["fire|stove", "skillet|dutch", "lid|foil", "opener"],
         ing=["Tortilla chips", "Black beans", "Shredded cheese", "Salsa", "Jalapeños (optional)", "Sour cream", "Avocado"],
         q=[[1, "bag"], [1, "can"], [2, "cup"], [0.5, "cup"], [0.25, "cup"], [0.5, "cup"], [1, ""]], k=["p", "p", "c", "c", "p", "c", "f"],
         steps=["Layer chips, beans and cheese in the skillet or Dutch oven.", "Cover and set it over the coals or on low on the stove for 5–8 minutes until the cheese melts.", "Top with salsa, sour cream and avocado."]),
    dict(id="potatoes", n="Campfire baked potatoes", m=["d"], t=50, how="fire", veg=1, kid=1, gear=["fire", "foil", "tongs"],
         ing=["Russet potatoes", "Butter", "Sour cream", "Shredded cheese", "Chives or green onions", "Steamed broccoli (optional)"],
         q=[[3, ""], [2, "tbsp"], [0.5, "cup"], [1, "cup"], [1, "bunch"], [2, "cup"]], k=["f", "c", "c", "c", "f", "f"],
         steps=["Poke the potatoes, rub with oil and salt, and wrap each twice in foil.", "Nestle them in hot coals (not flames) for 45–60 minutes, turning with tongs now and then.", "Split them open and load them up."],
         tip="Start them as soon as the fire has coals; they take a while."),
    dict(id="kebabs", n="Veggie and halloumi kebabs", m=["d"], t=25, how="fire", veg=1, kid=1, gear=["grate", "sticks", "tongs", "knife", "board"],
         ing=["Halloumi or extra-firm tofu", "Zucchini", "Bell peppers", "Red onion", "Cherry tomatoes", "Olive oil", "Lemon", "Pita"],
         q=[[8, "oz"], [2, ""], [2, ""], [1, ""], [1, "cup"], [3, "tbsp"], [1, ""], [4, ""]], k=["c", "f", "f", "f", "f", "p", "f", "f"],
         steps=["Cut everything into big chunks and thread onto skewers.", "Brush with oil and lemon and grill over the fire ring's grate, turning, for 10–12 minutes.", "Slide off into warm pita."],
         tip="Soak wooden skewers for 20 minutes first so they don't burn."),
    dict(id="cornbowls", n="Grilled corn and black bean bowls", m=["d"], t=20, how="fire", veg=1, kid=1, gear=["grate|stove", "tongs", "opener", "knife", "board"],
         ing=["Corn on the cob", "Black beans", "Instant or pre-cooked rice", "Avocado", "Lime", "Cotija or feta", "Salsa"],
         q=[[3, "ears"], [1, "can"], [2, "pouches"], [2, ""], [1, ""], [3, "oz"], [0.5, "cup"]], k=["f", "p", "p", "f", "f", "c", "c"],
         steps=["Grill the corn over the fire (or char it in a dry pan) and cut it off the cob.", "Warm the rice and beans.", "Build bowls with corn, beans, avocado, cheese, salsa and a squeeze of lime."]),
    dict(id="cobbler", n="Dutch-oven peach cobbler (dessert)", m=["d"], t=45, how="fire", veg=1, kid=1, gear=["dutch", "fire", "tongs"],
         ing=["Canned peaches (2 large cans)", "Yellow cake mix", "Butter", "Cinnamon"],
         q=[[2, "cans"], [1, "box"], [0.5, "cup"], [1, "tsp"]], k=["p", "p", "c", "p"],
         steps=["Pour the peaches and their juice into the Dutch oven.", "Sprinkle the dry cake mix over the top, dot with butter and add cinnamon.", "Put on the lid and set it on a bed of coals with more coals on the lid; bake 35–45 minutes."],
         tip="About 8 coals under and 16 on top for a 12-inch oven."),
]

R = json.load(open("recipes.json"))
have = {r["id"] for r in R}
for r in R:
    if r["id"] in KIT:
        gear, qq = KIT[r["id"]]
        assert len(qq) == len(r["ing"]), r["id"]
        r["gear"], r["sv"] = gear, 3
        r["q"] = [[a, u] for a, u, _ in qq]
        r["k"] = [k for _, _, k in qq]
for x in NEW:
    if x["id"] not in have:
        x["sv"] = 3; assert len(x["q"]) == len(x["ing"]) == len(x["k"]), x["id"]
        R.append(x)
missing = [r["id"] for r in R if "gear" not in r]
assert not missing, missing
json.dump(R, open("recipes.json", "w"), ensure_ascii=False, indent=0)
print(len(R), "recipes")
