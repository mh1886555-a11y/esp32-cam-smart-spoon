
SUPPORTED_LANGUAGES = {
    "ar": {
        "name": "العربية",
        "voice_language": "ar",
        "messages": {
            "hot": "تحذير! الطعام ساخن جداً. انتظر حتى يبرد.",
            "safe": "درجة حرارة الطعام مناسبة.",
            "welcome": "مرحباً بك في المساعد الغذائي الذكي.",
            "goodbye": "إلى اللقاء."
        }
    },

    "en": {
        "name": "English",
        "voice_language": "en",
        "messages": {
            "hot": "Warning! The food is very hot. Wait until it cools down.",
            "safe": "The food temperature is suitable.",
            "welcome": "Welcome to the Smart Food Assistant.",
            "goodbye": "Goodbye."
        }
    }
}


def get_language(language_code):
    return SUPPORTED_LANGUAGES.get(
        language_code,
        SUPPORTED_LANGUAGES["ar"]
    )


def get_message(language_code, message_key):
    language = get_language(language_code)

    return language["messages"].get(
        message_key,
        "Message not available."
    )


def get_available_languages():
    return {
        code: data["name"]
        for code, data in SUPPORTED_LANGUAGES.items()
    }
