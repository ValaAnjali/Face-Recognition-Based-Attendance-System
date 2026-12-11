
import requests
import cv2
import numpy as np

url = "http://192.168.0.6:8080/shot.jpg"

while True:
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        imgNp = np.frombuffer(response.content, dtype=np.uint8)
        img = cv2.imdecode(imgNp, cv2.IMREAD_COLOR)

        if img is None:
            print("Camera image could not be decoded.")
            break

        cv2.imshow("IP Camera", img)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    except requests.RequestException as e:
        print("Camera connection error:", e)
        break

cv2.destroyAllWindows()
