import cv2 as cv
import numpy as np

# forskel og forhold mellem klods og reference skal være indenfor disse grænser for at klodsen er godkendt
max_forskel = 0.08
min_forhold = 0.96
max_forhold = 1.05
max_formafvigelse = 30

def formafvigelse(img, kontur, ref_kontur, drejning):
    # flyt og drej referencen så den ligger oven på klodsen
    M = cv.moments(kontur)
    R = cv.moments(ref_kontur)
    x, y = M["m10"] / M["m00"], M["m01"] / M["m00"]
    rx, ry = R["m10"] / R["m00"], R["m01"] / R["m00"]
    D = cv.getRotationMatrix2D((rx, ry), -drejning, 1)
    D[0, 2] += x - rx
    D[1, 2] += y - ry
    flyttet = cv.transform(ref_kontur.astype(np.float32), D).astype(np.int32)

    klods = np.zeros(img.shape[:2], np.uint8)
    ref = np.zeros(img.shape[:2], np.uint8)
    cv.drawContours(klods, [kontur], -1, 255, -1)
    cv.drawContours(ref, [flyttet], -1, 255, -1)

    # det der ikke overlapper, tynde striber langs kanten fjernes med erode
    forskel = cv.bitwise_xor(klods, ref)
    forskel = cv.erode(forskel, np.ones((5, 5), np.uint8))
    return cv.countNonZero(forskel)

#opretter en maske som beregner mætningen af farven i klodsen
def farve_tjek(img, kontur):
   maske = np.zeros(img.shape[:2], np.uint8)
   cv.drawContours(maske, [kontur], -1, 255, -1)
   hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
   brun = cv.inRange(hsv, (5, 30, 50), (30, 255, 255))
   brun = cv.bitwise_and(brun, maske)
   return cv.countNonZero(brun) / cv.countNonZero(maske)

# tjek klods skal definerer hvad vi kigger på
def tjek_klods(kontur, hul, ref_kontur):
    if hul is None:
        return False
    # sammenlign formen med referencen (0 = helt ens)
    forskel = cv.matchShapes(kontur, ref_kontur, cv.CONTOURS_MATCH_I3, 0)
    forhold = cv.contourArea(kontur) / cv.contourArea(ref_kontur)
    print("forskel:", round(forskel, 4), "forhold:", round(forhold, 4))
    return forskel < max_forskel and min_forhold < forhold < max_forhold 

