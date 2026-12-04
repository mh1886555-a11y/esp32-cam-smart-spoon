# مساعد الطعام الذكي — ESP32-CAM

هذا المجلد يحتوي على برنامج Arduino IDE لبوردة **AI Thinker ESP32-CAM**. تلتقط البوردة صورة JPEG وترسلها عبر الشبكة المحلية إلى تطبيق الكمبيوتر الموجود في جذر المشروع؛ لا تُشغّل البوردة Flask أو SQLite أو تحليل الصور أو نماذج الذكاء الاصطناعي.

## التجهيز

1. ثبّت دعم لوحات **esp32 by Espressif Systems** في Arduino IDE، واختر لوحة `AI Thinker ESP32-CAM`.
2. افتح `ESP32_CAM_Smart_Food_Assistant.ino`.
3. عدّل `config.h`: اسم Wi-Fi وكلمة المرور، ثم عنوان IPv4 للكمبيوتر الذي يشغّل Flask. لا تضع `localhost` أو `127.0.0.1`؛ استخدم عنوان الكمبيوتر على الشبكة نفسها.
4. شغّل خدمة المشروع من مجلده الأصلي، مثلًا في PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   python app.py
   ```

   تستمع الخدمة على المنفذ 5000 وعلى واجهة الشبكة (`0.0.0.0`). اسمح باتصالات الشبكة المحلية إلى هذا المنفذ في جدار الحماية عند الحاجة، ولا تعرضه مباشرة على الإنترنت.

5. ارفع البرنامج إلى البوردة وافتح Serial Monitor بسرعة `115200`.

## الأوامر

- `c`: التقاط صورة وإرسالها إلى `POST /api/analyze` كطلب `multipart/form-data`، مع حقلي `image` و`language`؛ هذا هو نفس المسار الذي تستخدمه واجهة الويب.
- `t`: عرض تقييم الحرارة.
- `l`: التبديل بين العربية والإنجليزية.
- `h`: عرض المساعدة.

## حدود النقل

- `temperature.py` كان يستخدم محاكاة افتراضية بقيمة 25° مئوية؛ يحافظ `temperature.cpp` على ذلك وحدّ التحذير 60°. لا توجد قراءة من حساس مادي في هذا التحويل.
- `voice.py` والنطق في صفحة الويب يعتمدان على تشغيل الصوت في الكمبيوتر/المتصفح. برنامج ESP32 يعرض الرسائل في Serial ولا يولّد صوتًا.
- `app.py` و`food_vision.py` و`image_match.py` و`food_ai_test.py` تبقى على الكمبيوتر. مسار `/api/analyze` الحالي يستخدم مطابقة الصور وقاعدة البيانات؛ اختبار Hugging Face في `food_ai_test.py` برنامج مستقل وليس موصولًا تلقائيًا بهذا المسار.
- سكربتات قاعدة البيانات وتجهيز الصور وإدارتها تبقى أدوات كمبيوتر كما اختير للتقسيم؛ لا تُشغّلها على اللوحة.

## مقابلة ملفات Python

| ملف Python | المقابل/مكان التنفيذ |
|---|---|
| `main.py` | `ESP32_CAM_Smart_Food_Assistant.ino` و`assistant.cpp` |
| `camera_test.py` | التقاط الكاميرا وإرسالها في `ESP32_CAM_Smart_Food_Assistant.ino` |
| `temperature.py` | `temperature.cpp` و`temperature.h` |
| `languages.py` | `assistant.cpp` و`assistant.h` |
| `voice.py` | يبقى على الكمبيوتر/المتصفح؛ لا يوجد خرج صوتي على إعداد ESP32-CAM الحالي |
| `app.py`, `food_vision.py`, `image_match.py`, `food_ai_test.py` | خدمة وتحليل الكمبيوتر؛ `food_ai_test.py` اختبار منفصل |
| `food_database.py`, `add_soups.py`, `update_foods.py`, `link_koshari_images.py`, `prepare_images.py`, `remove_chicken_soup.py`, `remove_vegetable.py` | أدوات إدارة قاعدة البيانات والصور على الكمبيوتر |
