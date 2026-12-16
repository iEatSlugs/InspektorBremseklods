import cv2 as cv
import numpy as np

BILLEDE = r"C:\Users\PC User\Pictures\testbilleder\billede_31.jpg"
MØNSTER = (9, 6)
VALGTE = [0, 4, 8, 45, 49, 53]


img = cv.imread(BILLEDE)
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

fundet, hjørner = cv.findChessboardCorners(gray, MØNSTER)
# finde hjørnerne med subpixel nøjagtighed
if fundet:
    kriterier = (cv.TERM_CRITERIA_EPS + cv.TERM_CRITERIA_MAX_ITER, 30, 0.001)
    hjørner = cv.cornerSubPix(gray, hjørner, (11, 11), (-1, -1), kriterier)
    hjørner = hjørner.reshape(-1, 2)

    for nr, i in enumerate(VALGTE, start=1):
        x, y = hjørner[i]
        print(f"Punkt {nr}: pixel = ({x:.1f}, {y:.1f})")
        cv.circle(img, (int(x), int(y)), 8, (0, 0, 255), 2)
        cv.putText(img, str(nr), (int(x) + 10, int(y) - 10),
                   cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # gemmer de 6 punkter til kalibrering.py
    np.save("pixel_punkter.npy", hjørner[VALGTE])

cv.imshow("Hjørner", img)
cv.waitKey(0)
cv.destroyAllWindows()