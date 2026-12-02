import urllib.request
from PIL import Image
from io import BytesIO
import time

url = "http://192.168.1.7:8080/shot.jpg"

try:
    time.sleep(2)

    request = urllib.request.Request(
        url,
        headers={"Cache-Control": "no-cache"}
    )

    data = urllib.request.urlopen(request, timeout=10).read()

    image = Image.open(BytesIO(data))
    image.save("phone_photo.jpg")

    print("New photo captured!")
    print("Image size:", image.size)

    image.show()

except Exception as error:
    print("Error:", error)