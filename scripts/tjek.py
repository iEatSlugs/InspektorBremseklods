import cv2 as cv
import numpy as np

max_forskel = 0.04
min_forhold = 0.96
max_forhold = 1.04

def brun_andel(img, kontur):
    maske = np.zeros(img.shape[:2], np.uint8)
    cv.drawContours(maske, [kontur], -1, 255, -1)
    hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
    brun = cv.inRange(hsv, (5, 60, 50), (30, 255, 255))
    brun = cv.bitwise_and(brun, maske)
    return cv.countNonZero(brun) / cv.countNonZero(maske)

def tjek_klods(kontur, hul, ref_kontur):
    if hul is None:
        return False
    # sammenlign formen med referencen (0 = helt ens)
    forskel = cv.matchShapes(kontur, ref_kontur, cv.CONTOURS_MATCH_I3, 0)
    forhold = cv.contourArea(kontur) / cv.contourArea(ref_kontur)
    print("forskel:", round(forskel, 4), "forhold:", round(forhold, 4))
    return forskel < max_forskel and min_forhold < forhold < max_forhold 

