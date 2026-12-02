
import sqlite3
import os

DB_NAME = "food_database.db"
KOSHARI_ID = 10

connection = sqlite3.connect(DB_NAME)
cursor = connection.cursor()

base_folder = os.path.join(
    "food_images",
    "food_10_Egyptian_Koshari"
)

# تسجيل صورة طبق الكشري
dish_folder = os.path.join(base_folder, "dish_photos")

# تسجيل صور المكونات
ingredients_folder = os.path.join(base_folder, "ingredients")

cursor.execute("""
SELECT id, name_en FROM ingredients
WHERE name_en IN (
    'Rice', 'Pasta', 'Black Lentils', 'Chickpeas',
    'Fried Onions', 'Tomato Sauce', 'Koshari Sauce', 'Chili'
)
""")

ingredient_names = {
    "Rice": "ingredient_1_Rice",
    "Pasta": "ingredient_2_Pasta",
    "Black Lentils": "ingredient_3_Black_Lentils",
    "Chickpeas": "ingredient_4_Chickpeas",
    "Fried Onions": "ingredient_5_Fried_Onions",
    "Tomato Sauce": "ingredient_6_Tomato_Sauce",
    "Koshari Sauce": "ingredient_7_Dukkah",
    "Chili": "ingredient_8_Chili"
}

count = 0

for ingredient_id, name_en in cursor.fetchall():
    folder_name = ingredient_names[name_en]
    folder_path = os.path.join(ingredients_folder, folder_name)

    if not os.path.isdir(folder_path):
        continue

    for filename in os.listdir(folder_path):
        if filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            image_path = os.path.join(folder_path, filename).replace("\\", "/")

            cursor.execute("""
                INSERT INTO food_images (food_id, image_path)
                SELECT ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM food_images
                    WHERE food_id = ? AND image_path = ?
                )
            """, (
                KOSHARI_ID, image_path,
                KOSHARI_ID, image_path
            ))

            count += cursor.rowcount
dish_folder = "food_images/food_10_Egyptian_Koshari/dish_photos"

for filename in os.listdir(dish_folder):
    if filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        image_path = os.path.join(dish_folder, filename).replace("\\", "/")

        cursor.execute("""
            INSERT INTO food_images (food_id, image_path)
            SELECT ?, ?
            WHERE NOT EXISTS (
                SELECT 1 FROM food_images
                WHERE food_id = ? AND image_path = ?
            )
        """, (KOSHARI_ID, image_path, KOSHARI_ID, image_path))
connection.commit()
connection.close()
import sqlite3

connection = sqlite3.connect("food_database.db")
cursor = connection.cursor()

cursor.execute("""
SELECT image_path
FROM food_images
WHERE food_id = 10
""")

for image in cursor.fetchall():
    print(image[0])

connection.close()
print("Koshari images linked successfully!")
print("New images registered:", count)
