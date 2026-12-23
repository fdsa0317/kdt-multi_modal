import cv2
import numpy as np

pts = []

def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN and len(pts) < 4:
        pts.append([x, y])
        print(f"점 {len(pts)}: ({x}, {y})")

        cv2.circle(param, (x, y), 6, (0, 0, 255), -1)
        cv2.imshow("pick", param)

        if len(pts) == 4:
            print("\nsrcQuad =", pts)

img = cv2.imread("./images/person.jpg")

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

canvas = img.copy()

cv2.imshow("pick", canvas)
cv2.setMouseCallback("pick", on_mouse, canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 블러를 처리할 영역
srcQuad = np.array(pts, np.int32)

# 전체 이미지에 가우시안 블러
blurred = cv2.GaussianBlur(img, (31, 31), 15)

# 마스크를 넣고 싶은 영역만 흰색으로 칠하는 마스크를 생성
mask = np.zeros(img.shape[:2], dtype=np.uint8)
cv2.fillPoly(mask, [srcQuad], 255)

# 마스크영역은 블러이미지로 들어가고, 나머지는 원본 이미지를 사용
result = np.where(mask[:, :, None] == 255, blurred, img)

# 결과 저장
cv2.imwrite("./images/blurred_face.jpg", result)

