import cv2 as cv
import numpy as np
from camera import start_kamera, tag_billede
from find_klods import find_klodser, find_direction
from tegn import tegn


#proces ved at tage reference billeder af klodserne, som gemmes i .npy filer
pipeline, q = start_kamera()
while True:
    img = tag_billede(q)
    klodser = find_klodser(img)
    tegn(img, klodser)
    cv.imshow("Reference", img)
    tast = cv.waitKey(1)

    # enter gemmer a or b, (hvis der en klods og hul)
    if tast == ord("a") or tast == ord("b") and len(klodser) == 1 and klodser[0][3] is not None:
      
      if tast == ord("a"):
        kontur, x, y, hul = klodser[0]
        np.save("ref_countur_a.npy", kontur)
        np.save("ref_direction_a.npy", find_direction(x, y, hul))
      if tast == ord("b"):
        kontur, x, y, hul = klodser[0]
        np.save("ref_countur_b.npy", kontur)
        np.save("ref_direction_b.npy", find_direction(x, y, hul))
        break
    if tast == ord("o"):
        break

cv.destroyAllWindows()
