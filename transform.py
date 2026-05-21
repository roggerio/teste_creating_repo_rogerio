abilities_names = []

for item in data["abilities"]:

    abilities_names.append(
        item["ability"]["name"]
    )

pokemon_transformado = {
    "id": data["id"],
    "name": data["name"],
    "height": data["height"],
    "weight": data["weight"],
    "ability_names": ",".join(abilities_names)
}

#print(pokemon_transformado)

