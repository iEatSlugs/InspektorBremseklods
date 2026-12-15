import cv2 as cv
import math
import numpy as np
from roi import klip_roi, x_start, y_start

#grænse = 170
min_areal = 10000
max_areal = 40000
min_hul = 50
max_hul = 1500

# klodsen skal være til venstre for den blå linje, defineret i X pxixelkooardinater
zone_X = 300



#finder klodsen i sort og hvidt billede:
def find_klodser(img):
    roi = klip_roi(img)
    gray = cv.cvtColor(roi, cv.COLOR_BGR2GRAY)
    gray = cv.GaussianBlur(gray, (5, 5), 0)
    grænse,bw = cv.threshold(gray,0, 255, cv.THRESH_BINARY_INV + cv.THRESH_OTSU)
    print("grænse",grænse)
    konturer, _ = cv.findContours(bw, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE, offset=(x_start, y_start))
    cv.imshow("bw", bw)
    store = []
    huller = []

#finder kontur til liste
    for kontur in konturer:
        areal = cv.contourArea(kontur)
        if areal > 10:
            print("areal:", int(areal))
        if min_areal < areal < max_areal:
            store.append(kontur)
        if min_hul < areal < max_hul:
            huller.append(find_midtpunkt(kontur))

        klodser = []
    for kontur in store:
        x, y = find_midtpunkt(kontur)
        hul = None
        antal_huller = 0
        for hx, hy in huller:
            # tjekker om hullet ligger inde i klodsen, så pletter på båndet ikke tæller
            if cv.pointPolygonTest(kontur, (hx, hy), False) > 0:
                hul = (hx, hy)
                antal_huller = antal_huller + 1
        # en godkendt klods har kun et hul
        if antal_huller > 1:
            hul = None
        klodser.append((kontur, x, y, hul))
    return klodser


def find_direction(x, y, hul):
    # vinklen fra midten af klodsen hen til hullet i grader
    hx, hy = hul
    return math.degrees(math.atan2(hy - y, hx - x))

def find_midtpunkt(kontur):
   
    M = cv.moments(kontur)
    return int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"])