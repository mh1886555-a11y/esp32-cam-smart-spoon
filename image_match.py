import os
from PIL import Image, ImageChops

def compare_images(image1, image2):
    img1 = Image.open(image1).convert("RGB").resize((100, 100))
    img2 = Image.open(image2).convert("RGB").resize((100, 100))

    difference = ImageChops.difference(img1, img2)
    pixels = list(difference.get_flattened_data())

    score = sum(sum(pixel) for pixel in pixels)
    return score / (100 * 100 * 3 * 255)


def find_best_match(target_image, database_folder):
    best_match = None
    best_score = float("inf")

    for root, dirs, files in os.walk(database_folder):
        for file in files:
            if file.lower().endswith((".jpg", ".jpeg", ".png")):
                path = os.path.join(root, file)

                try:
                    score = compare_images(target_image, path)

                    if score < best_score:
                        best_score = score
                        best_match = path

                except Exception:
                    continue

    return best_match, best_score


if __name__ == "__main__":
    match, score = find_best_match(
        "phone_photo.jpg",
        "food_images"
    )

    if match:
        print("Best match:", match)
        print("Difference:", round(score, 4))
    else:
        print("No images found!")