import requests,json

url = "https://pokeapi.co/api/v2/pokemon/1"

response = requests.get(url)

data = response.json()

#print(json.dumps(data, indent = 4))

print(data.keys())