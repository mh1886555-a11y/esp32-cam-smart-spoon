
import sqlite3

connection = sqlite3.connect("food_database.db")
cursor = connection.cursor()

foods = [
    ("العدس", "Lentils", "بقوليات", 116, 9, 20, 0.4, "عدس مطبوخ لكل 100 جرام"),
    ("شوربة العدس", "Lentil Soup", "شوربات", 70, 3.5, 10, 2, "قيمة تقريبية لكل 100 جرام"),
    ("شوربة الخضار", "Vegetable Soup", "شوربات", 35, 1.5, 6, 0.7, "قيمة تقريبية لكل 100 جرام"),
    ("شوربة الفراخ", "Chicken Soup", "شوربات", 45, 5, 2, 2, "قيمة تقريبية لكل 100 جرام")
]

for food in foods:
    cursor.execute("""
        INSERT INTO foods
        (name_ar, name_en, category, calories, protein,
         carbohydrates, fats, description)
        SELECT ?, ?, ?, ?, ?, ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM foods WHERE name_ar = ?
        )
    """, food + (food[0],))

connection.commit()
connection.close()

print("Lentils and soups added successfully!")
