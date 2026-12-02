import sqlite3
import os
import shutil

connection = sqlite3.connect("food_database.db")
cursor = connection.cursor()

cursor.execute(
    "SELECT id FROM foods WHERE name_en = ?",
    ("Vegetable Soup",)
)
food = cursor.fetchone()

if food:
    food_id = food[0]

    cursor.execute(
        "DELETE FROM food_images WHERE food_id = ?",
        (food_id,)
    )
    cursor.execute(
        "DELETE FROM foods WHERE id = ?",
        (food_id,)
    )

    folder = f"food_images/food_{food_id}_Vegetable_Soup"

    if os.path.isdir(folder):
        shutil.rmtree(folder)

connection.commit()
connection.close()

print("Vegetable Soup removed successfully!")