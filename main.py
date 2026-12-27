line = "Simmer 1L water, 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil and grated ginger 5 min; cook fresh ramen 2 min, top with 6-min soft egg, scallions, corn; trick: pre-warm bowl so broth stays hot."
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
except OSError:
    pass
print(line)
