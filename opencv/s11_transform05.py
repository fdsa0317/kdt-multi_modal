# 점 1: (197, 150)
# 점 2: (381, 181)
# 점 3: (322, 352)
# 점 4: (123, 310)

# srcQuad = [[197, 150], [381, 181], [322, 352], [123, 310]]

# 비스듬한 카드를 정면으로 세우기


import cv2
import numpy as np

img = cv2.imread("./images/card_m.jpg")
if img is None:
    raise FileNotFoundError("파일을 찾을 수 없습니다.")

w, h = 400, 560
srcQuad = np.array([
    [197, 150], # 좌상단
    [381, 181], # 우상단
    [322, 352], # 우하단
    [123, 310], # 좌하단
], dtype=np.float32)

dstQuad = np.array([
    [0, 0],
    [w, 0],
    [w, h],
    [0, h],
], dtype=np.float32)

pers = cv2.getPerspectiveTransform(srcQuad, dstQuad)
dst = cv2.warpPerspective(img, pers, (w, h))
cv2.imshow("img", img)
cv2.imshow("dst", dst)
cv2.waitKey(0)
cv2.destroyAllWindows()