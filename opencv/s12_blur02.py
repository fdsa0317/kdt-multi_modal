import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("./images/cat_m.jpg")

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

# 가우시안 블러
# (0, 0): 커널의 사이즈를 자동으로 부여
# 2(Spread): 클수록 부드럽게 퍼지는 블러효과
dst1 = cv2.GaussianBlur(img, (0, 0), 2)
dst2 = cv2.blur(img, (5, 5))

cv2.imshow("img", img)
cv2.imshow("dst1", dst1)
cv2.imshow("dst2", dst2)

cv2.waitKey(0)
cv2.destroyAllWindows()