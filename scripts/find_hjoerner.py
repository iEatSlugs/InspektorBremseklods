import cv2 as cv
import numpy as np
from kamera import start_kamera, tag_billede

# antal indre hjørner på checkerboardet og de 6 hjørner vi bruger
MOENSTER = (10, 3)
VALGTE = [0, 4, 9, 20, 24, 29]

pipeline, q = start_kamera()
while True:
    img = tag_billede(q)
    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    fundet, hjoerner = cv.findChessboardCorners(gray, MOENSTER)
    if fundet:
        hjoerner = hjoerner.reshape(-1, 2)
        # tegner de 6 punkter med nummer, så robotten kan køres hen til dem i samme rækkefølge
        for i in range(6):
            x, y = hjoerner[VALGTE[i]]
            cv.circle(img, (int(x), int(y)), 8, (0, 0, 255), 2)
            cv.putText(img, str(i + 1), (int(x) + 10, int(y) - 10), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    cv.imshow("Hjoerner", img)
    tast = cv.waitKey(1)
    if tast == 13 and fundet:
        np.save("pixel_punkter.npy", hjoerner[VALGTE])
        cv.imwrite("hjoerner.jpg", img)
        break
    if tast == ord("q"):
        break

cv.destroyAllWindows()
