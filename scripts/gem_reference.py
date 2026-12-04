import cv2 as cv
import numpy as np
from kamera import start_kamera, tag_billede
from find_klods import find_klodser, find_deriction
from tegn import tegn

# læg en god klods der hvor båndet stopper den og tryk enter

pipeline, o = start_kamera()
while True:
    img = tag_billede(o)
    klodser = find_klodser(img)
    tegn(img, klodser)
    cv.imshow("Reference", img)
    tast = cv.waitKey(1)

    # enter gemmer, men kun hvis der er én klods og den har et hul
    if tast == 13 and len(klodser) == 1 and klodser[0][3] is not None:
        kontur, x, y, hul = klodser[0]
        np.save("ref_countur.npy", kontur)
        np.save("ref_deriction.npy", find_deriction(x, y, hul))
        break

    if tast == ord("o"):
        break

cv.destroyAllWindows()
