age = 5
species = "dog"

if species == "cat":
    if age >= 5:
        food = "Senior Cat Food"
    else:
        food = "Adult Cat Food"

elif species == "dog":
    if age < 2:
        food = "Puppy Food"
    else:
        food = "Adult Dog Food"

print(f"AI has recommended the {species} to eat {food}")
