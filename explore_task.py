import requests,json

url = "https://pokeapi.co/api/v2/pokemon/1"

response = requests.get(url)

data = response.json()
#print(data)

#print(data.keys())

#print(data["id"])
#print(data["name"])
#print(data["height"])
#print(data["weight"])
#print(data["abilities"][0]["ability"]["url"])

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

import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="estudos_teste_dados_pokemon",
    user="postgres",
    password="12345"
)

cursor = conn.cursor()

create_table_query = """

CREATE TABLE IF NOT EXISTS raw_data_pokemon (

    id INTEGER PRIMARY KEY,
    name VARCHAR(100),
    height INTEGER,
    weight INTEGER,
    ability_names TEXT

);

"""

cursor.execute(create_table_query)

insert_query = """

INSERT INTO raw_data_pokemon (
    id,
    name,
    height,
    weight,
    ability_names
)

VALUES (%s, %s, %s, %s, %s)

"""

values = (
    pokemon_transformado["id"],
    pokemon_transformado["name"],
    pokemon_transformado["height"],
    pokemon_transformado["weight"],
    pokemon_transformado["ability_names"]
)

cursor.execute(insert_query, values)

conn.commit()

print("Dados inseridos com sucesso!")

cursor.close()
conn.close()