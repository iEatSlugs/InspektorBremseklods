import cv2 as cv
import numpy as np
from robotdata import pixel_til_robot

# robottens x og y i mm for punkt 1 til 6 (aflæst på pendanten)
ROBOT = np.array([
    [-363.0, -224.2],
    [-361.0, -186.3],
    [-361.9, -136.4],
    [-340.6, -226.4],
    [-340.9, -189.1],
    [-342.0, -137.7],
], dtype=np.float32)

PIXEL = np.load("pixel_punkter.npy").astype(np.float32)

# finder matricen der regner pixel om til mm
M, _ = cv.estimateAffine2D(PIXEL, ROBOT)
np.save("kalibrering.npy", M)

# tjekker hvor langt hvert punkt rammer ved siden af
for i in range(6):
    rx, ry = pixel_til_robot(M, PIXEL[i][0], PIXEL[i][1])
    fejl = np.hypot(rx - ROBOT[i][0], ry - ROBOT[i][1])
    print("punkt", i + 1, "fejl:", round(fejl, 2), "mm")
