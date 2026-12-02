
import sqlite3

connection = sqlite3.connect("food_database.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS foods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name_ar TEXT NOT NULL,
    name_en TEXT NOT NULL,
    category TEXT,
    calories REAL,
    protein REAL,
    carbohydrates REAL,
    fats REAL,
    description TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS food_images (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    food_id INTEGER,
    image_path TEXT NOT NULL,
    FOREIGN KEY (food_id) REFERENCES foods(id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS ingredients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name_ar TEXT NOT NULL,
    name_en TEXT NOT NULL
)
""")

connection.commit()
connection.close()

print("Food database created successfully!")

import sqlite3

connection = sqlite3.connect("food_database.db")
cursor = connection.cursor()

foods = [
    ("الأرز", "Rice", "حبوب", 130, 2.7, 28, 0.3, "أرز مطبوخ لكل 100 جرام"),
    ("الدجاج", "Chicken", "لحوم", 165, 31, 0, 3.6, "صدر دجاج مطبوخ لكل 100 جرام"),
    ("البيض", "Egg", "بروتين", 155, 13, 1.1, 11, "بيض كامل لكل 100 جرام"),
    ("البطاطس", "Potato", "خضروات", 87, 1.9, 20, 0.1, "بطاطس مسلوقة لكل 100 جرام"),
    ("الجزر", "Carrot", "خضروات", 41, 0.9, 9.6, 0.2, "جزر نيء لكل 100 جرام")
]

cursor.executemany("""
INSERT INTO foods
(name_ar, name_en, category, calories, protein,
 carbohydrates, fats, description)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", foods)

connection.commit()
connection.close()

print("5 foods added successfully!")
