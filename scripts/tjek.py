import cv2 as cv

max_forskel = 0.06
min_forhold = 0.92
max_forhold = 1.08


def tjek_klods(kontur, hul, ref_kontur):
    if hul is None:
        return False
    # sammenlign formen med referencen (0 = helt ens)
    forskel = cv.matchShapes(kontur, ref_kontur, cv.CONTOURS_MATCH_I3, 0)
    forhold = cv.contourArea(kontur) / cv.contourArea(ref_kontur)
    return forskel < max_forskel and min_forhold < forhold < max_forhold
