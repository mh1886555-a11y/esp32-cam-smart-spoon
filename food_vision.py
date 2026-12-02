
import sqlite3
import os
from PIL import Image
from image_match import find_best_match


def analyze_food(image_path="phone_photo.jpg"):
    match, score = find_best_match(image_path, "food_images")

    if match is None:
        return {"food": None, "ingredients": []}

    folder_name = os.path.basename(os.path.dirname(match))

    try:
        food_id = int(folder_name.split("_")[1])
    except (IndexError, ValueError):
        return {"food": None, "ingredients": []}

    connection = sqlite3.connect("food_database.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT name_ar, name_en, description FROM foods WHERE id = ?",
        (food_id,)
    )
    food = cursor.fetchone()

    if food is None:
        connection.close()
        return {"food": None, "ingredients": []}

    cursor.execute("""
        SELECT i.name_ar, i.name_en
        FROM food_ingredients fi
        JOIN ingredients i ON fi.ingredient_id = i.id
        WHERE fi.food_id = ?
    """, (food_id,))

    ingredients = [
        {"name_ar": row[0], "name_en": row[1]}
        for row in cursor.fetchall()
    ]

    connection.close()

    return {
        "food": {
            "name_ar": food[0],
            "name_en": food[1],
            "description": food[2]
        },
        "ingredients": ingredients,
        "matched_image": match,
        "difference": score
    }


def describe_food(food_data, language="ar"):
    food = food_data["food"]

    if food is None:
        return "مش قادر أتعرف على الأكلة."

    if language == "en":
        names = [item["name_en"] for item in food_data["ingredients"]]
        return "This is " + food["name_en"] + ". It contains: " + ", ".join(names)

    names = [item["name_ar"] for item in food_data["ingredients"]]
    return "ده طبق " + food["name_ar"] + ". ومكوناته: " + "، ".join(names)


def get_food_position(image_path):
    image = Image.open(image_path).convert("RGB")
    width, height = image.size

    regions = {
        "الشمال": image.crop((0, 0, width // 2, height)),
        "اليمين": image.crop((width // 2, 0, width, height)),
        "فوق": image.crop((0, 0, width, height // 2)),
        "تحت": image.crop((0, height // 2, width, height))
    }

    return regions


def analyze_region_colors(image_path):
    regions = get_food_position(image_path)

    for name, region in regions.items():
        small_image = region.resize((1, 1))
        average_color = small_image.getpixel((0, 0))

        print(name, "متوسط اللون:", average_color)


if __name__ == "__main__":
    analyze_region_colors("phone_photo.jpg")
