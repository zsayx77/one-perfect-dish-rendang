"""One Perfect Dish: Rendang Daging Sapi Padang.

Writes one concrete, cookable Indonesian recipe to /output/entry.txt.
"""
import os

RECIPE = """RENDANG DAGING SAPI - Padang slow-braised beef, serves 6, about 4 hours.

Blend: 10 red chillies, 8 shallots, 5 garlic cloves, 3 cm ginger, 3 cm galangal, 2 cm turmeric, 1 tsp coriander, 1/2 tsp cumin. Fry in 3 tbsp oil over medium heat until fragrant and the oil separates, about 5 minutes.

Add 1 kg beef chuck cut into 4 cm cubes, 2 bruised lemongrass stalks, 3 kaffir lime leaves, 2 turmeric leaves, 1 bay leaf, 1 tbsp asam kandis. Stir 5 minutes until the beef browns on the outside.

Pour in 1.5 litres thick coconut milk from 2 coconuts and 1 tsp salt. Simmer on low heat for 3.5 hours, stirring every 15 minutes so the milk never splits. When the sauce thickens and oils out, keep stirring 30 minutes more over the lowest heat until the beef turns dark brown, fork-tender, and the sauce clings as a dry, oily glaze.

Serve with warm rice. The beef is meltingly tender, rich with coconut, warmly spiced and lemongrass-bright - better the next day."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
