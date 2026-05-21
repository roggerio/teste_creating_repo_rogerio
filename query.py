import psycopg2,requests

conn = psycopg2.connect(
    host="localhost",
    database="estudos_teste_dados_pokemon",
    user="postgres",
    password="12345"
)

cursor = conn.cursor()
cursor.execute("SELECT * FROM raw_data_pokemon")

print(cursor.fetchall())

cursor.close()
conn.close()