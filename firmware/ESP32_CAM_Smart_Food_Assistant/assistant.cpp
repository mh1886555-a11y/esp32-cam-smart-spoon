#include "assistant.h"

String getMessage(const char* languageCode, const char* messageKey) {
  const bool english = languageCode != nullptr &&
                       String(languageCode) == "en";
  const String key = messageKey == nullptr ? "" : String(messageKey);

  if (key == "welcome") {
    return english ? "Welcome to the Smart Food Assistant."
                   : "مرحباً بك في المساعد الغذائي الذكي.";
  }
  if (key == "hot") {
    return english ? "Warning! The food is very hot. Wait until it cools down."
                   : "تحذير! الطعام ساخن جداً. انتظر حتى يبرد.";
  }
  if (key == "safe") {
    return english ? "The food temperature is suitable."
                   : "درجة حرارة الطعام مناسبة.";
  }
  if (key == "goodbye") {
    return english ? "Goodbye." : "إلى اللقاء.";
  }

  return "Message not available.";
}
