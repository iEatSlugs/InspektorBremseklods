import cv2 as cv
from roi import tegn_roi
from find_klods import zone_X

# linjer til illustarationer af ROI, kontur og midtpunkt, samt linje for zone_X
def tegn(img, klodser):
    tegn_roi(img)
    cv.line(img, (zone_X, 0), (zone_X, 720), (255, 0, 0), 2)
    for kontur, x, y, hul in klodser:
        cv.drawContours(img, [kontur], 0, (0, 255, 0), 2)
        cv.circle(img, (x, y), 6, (0, 0, 255), -1)
        if hul is not None:
            cv.circle(img, hul, 8, (255, 0, 0), 2)
            cv.line(img, (x, y), hul, (255, 0, 0), 2)
        cv.putText(img, f"x={x} y={y}", (x - 60, y - 15), cv.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
