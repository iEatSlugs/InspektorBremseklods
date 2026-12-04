import cv2 as cv
import math
from roi import klip_roi, x_start, y_start

grænse = 170
min_areal = 10000
max_areal = 30000
min_hul = 50
max_hul = 1500

# klodsen skal være til venstre for den her linje før robotten tager den
zone_X = 280


def find_midtpunkt(kontur):
    # moments giver areal (m00) og summen af x og y, så midten er sum / areal
    M = cv.moments(kontur)
    return int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"])


def find_klodser(img):
    roi = klip_roi(img)
    gray = cv.cvtColor(roi, cv.COLOR_BGR2GRAY)
    _, bw = cv.threshold(gray, grænse, 255, cv.THRESH_BINARY_INV)

    konturer, _ = cv.findContours(bw, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE, offset=(x_start, y_start))

    store = []
    huller = []
    for kontur in konturer:
        areal = cv.contourArea(kontur)
        if min_areal < areal < max_areal:
            store.append(kontur)
        if min_hul < areal < max_hul:
            huller.append(find_midtpunkt(kontur))

    klodser = []
    for kontur in store:
        x, y = find_midtpunkt(kontur)
        hul = None
        for hx, hy in huller:
            # tjekker om hullet ligger inde i klodsen, så pletter på båndet ikke tæller
            if cv.pointPolygonTest(kontur, (hx, hy), False) > 0:
                hul = (hx, hy)
        klodser.append((kontur, x, y, hul))
    return klodser


def find_deriction(x, y, hul):
    # vinklen fra midten af klodsen hen til hullet i grader
    hx, hy = hul
    return math.degrees(math.atan2(hy - y, hx - x))
