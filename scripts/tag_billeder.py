import cv2 as cv

BILLEDE = r"C:\Users\PC User\Pictures\testbilleder\billede_31.jpg"
MOENSTER = (9, 6)
VALGTE = [0, 4, 8, 45, 49, 53]
kamera = cv.VideoCapture(0)
img = cv.imread(BILLEDE)
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

fundet, hjoerner = cv.findChessboardCorners(gray, MOENSTER)

if fundet:
    kriterier = (cv.TERM_CRITERIA_EPS + cv.TERM_CRITERIA_MAX_ITER, 30, 0.001)
    hjoerner = cv.cornerSubPix(gray, hjoerner, (11, 11), (-1, -1), kriterier)
    hjoerner = hjoerner.reshape(-1, 2)

    for nr, i in enumerate(VALGTE, start=1):
        x, y = hjoerner[i]
        print(f"Punkt {nr}: pixel = ({x:.1f}, {y:.1f})")
        cv.circle(img, (int(x), int(y)), 8, (0, 0, 255), 2)
        cv.putText(img, str(nr), (int(x) + 10, int(y) - 10),
                   cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

cv.imshow("Hjoerner", img)
cv.waitKey(0)
cv.destroyAllWindows()