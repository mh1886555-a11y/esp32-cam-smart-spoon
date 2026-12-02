
import asyncio

from voice import speak
from temperature import evaluate_temperature
from food_vision import analyze_food, describe_food


def main():
    print("=== Smart Food Assistant ===")
    print("1 - العربية")
    print("2 - English")

    choice = input("اختار اللغة / Choose language: ")

    language = "en" if choice == "2" else "ar"

    # رسالة الترحيب
    if language == "ar":
        welcome = "أهلاً بيك في المساعد الغذائي الذكي"
    else:
        welcome = "Welcome to the Smart Food Assistant"

    print(welcome)
    asyncio.run(speak(welcome, language))

    # اختبار درجة الحرارة
    temperature = 75
    result = evaluate_temperature(temperature)

    if result["is_hot"]:
        if language == "ar":
            message = f"تحذير! الأكل ساخن جداً، درجة حرارته {temperature} درجة. استنى لحد ما يبرد."
        else:
            message = f"Warning! The food is very hot, at {temperature} degrees. Wait until it cools down."

        print(message)
        asyncio.run(speak(message, language))

    # وصف الطعام
    food = analyze_food()
    description = describe_food(food, language)

    print(description)
    asyncio.run(speak(description, language))


if __name__ == "__main__":
    main()
