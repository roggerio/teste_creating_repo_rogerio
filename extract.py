import requests,json

url = "https://pokeapi.co/api/v2/pokemon/1"

response = requests.get(url)

data = response.json()

def extract(url):
    response = requests.get(url)

    data = response.json()

    return data


    