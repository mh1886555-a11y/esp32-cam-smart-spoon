
from flask import Flask, request, jsonify, render_template
from food_vision import analyze_food, describe_food
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():

    if "image" not in request.files:
        return jsonify({
            "success": False,
            "error": "لم يتم إرسال صورة"
        }), 400

    image = request.files["image"]

    if not image.filename:
        return jsonify({
            "success": False,
            "error": "اختار صورة أولاً"
        }), 400

    filename = secure_filename(image.filename)

    if not filename:
        filename = "food_image.jpg"

    path = os.path.join(UPLOAD_FOLDER, filename)
    image.save(path)

    language = request.form.get("language", "ar")

    try:
        food = analyze_food(image_path=path)
        description = describe_food(food, language)

        return jsonify({
            "success": True,
            "result": description
        })

    except Exception as error:
        app.logger.exception("Food analysis failed")

        return jsonify({
            "success": False,
            "error": str(error)
        }), 500


@app.route("/api/health")
def health():
    return jsonify({
        "status": "working",
        "app": "Smart Food Assistant"
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
