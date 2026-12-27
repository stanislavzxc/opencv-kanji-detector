import numpy as np
import cv2


img = cv2.imread('kanji.jpg')


gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

binary = np.zeros_like(gray)
binary[gray < 180] = 255

cv2.imwrite('binary.jpg', binary)

contours, _ = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
print("обьектов", len(contours))

result = img.copy()
for obj in contours:
    if cv2.contourArea(obj) > 50:
        x,y,w,h = cv2.boundingRect(obj) 
        cv2.rectangle(
            result,
            (x, y),
            (x + w, y + h),
            (255,0,0),
            2
        )

cv2.imwrite("detected.jpg", result)
