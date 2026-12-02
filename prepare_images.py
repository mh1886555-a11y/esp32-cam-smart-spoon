
import sqlite3
import os

connection = sqlite3.connect("food_database.db")
cursor = connection.cursor()

cursor.execute("SELECT id, name_en FROM foods")
foods = cursor.fetchall()

for food_id, name in foods:
    folder = f"food_images/food_{food_id}_{name.replace(' ', '_')}"
    os.makedirs(folder, exist_ok=True)
    print("Ready:", folder)

connection.close()

print("All food image folders are ready!")
