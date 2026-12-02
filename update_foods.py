
import sqlite3
import os
import shutil

connection = sqlite3.connect("food_database.db")
cursor = connection.cursor()

# حذف البيض والبطاطس والجزر
for food_id in [3, 4, 5]:
    cursor.execute(
        "DELETE FROM food_images WHERE food_id = ?",
        (food_id,)
    )
    cursor.execute(
        "DELETE FROM foods WHERE id = ?",
        (food_id,)
    )

# إضافة الكشري
cursor.execute("""
INSERT INTO foods
(name_ar, name_en, category, calories, protein,
 carbohydrates, fats, description)
SELECT ?, ?, ?, ?, ?, ?, ?, ?
WHERE NOT EXISTS (
    SELECT 1 FROM foods WHERE name_en = ?
)
""", (
    "كشري مصري", "Egyptian Koshari", "أكلات مصرية",
    160, 5.5, 28, 3, "قيم تقريبية لكل 100 جرام",
    "Egyptian Koshari"
))

# إنشاء جدول يربط الأكلات بمكوناتها
cursor.execute("""
CREATE TABLE IF NOT EXISTS food_ingredients (
    food_id INTEGER,
    ingredient_id INTEGER,
    FOREIGN KEY (food_id) REFERENCES foods(id),
    FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
)
""")

# مكونات الكشري
ingredients = [
    ("الأرز", "Rice"),
    ("المكرونة", "Pasta"),
    ("العدس الأسود", "Black Lentils"),
    ("الحمص", "Chickpeas"),
    ("البصل المحمر", "Fried Onions"),
    ("صلصة الطماطم", "Tomato Sauce"),
    ("الدقة", "Koshari Sauce"),
    ("الشطة", "Chili")
]

for name_ar, name_en in ingredients:
    cursor.execute("""
        INSERT INTO ingredients (name_ar, name_en)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM ingredients WHERE name_en = ?
        )
    """, (name_ar, name_en, name_en))

# ربط المكونات بالكشري
cursor.execute(
    "SELECT id FROM foods WHERE name_en = ?",
    ("Egyptian Koshari",)
)
koshari_id = cursor.fetchone()[0]

for name_ar, name_en in ingredients:
    cursor.execute(
        "SELECT id FROM ingredients WHERE name_en = ?",
        (name_en,)
    )
    ingredient_id = cursor.fetchone()[0]

    cursor.execute("""
        INSERT INTO food_ingredients (food_id, ingredient_id)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM food_ingredients
            WHERE food_id = ? AND ingredient_id = ?
        )
    """, (koshari_id, ingredient_id, koshari_id, ingredient_id))

connection.commit()
connection.close()

# حذف مجلدات الأكلات القديمة
for folder in [
    "food_images/food_3_Egg",
    "food_images/food_4_Potato",
    "food_images/food_5_Carrot"
]:
    if os.path.isdir(folder):
        shutil.rmtree(folder)

# إنشاء مجلد الكشري
os.makedirs(
    f"food_images/food_{koshari_id}_Egyptian_Koshari",
    exist_ok=True
)

print("Koshari and its ingredients added successfully!")
