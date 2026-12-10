import cv2 as cv

# området på båndet vi kigger i (ROI)
x_start, y_start, x_end, y_end = 0, 280, 1020, 445


def klip_roi(img):
    return img[y_start:y_end, x_start:x_end]


def tegn_roi(img):
    cv.rectangle(img, (x_start, y_start), (x_end, y_end), (0, 0, 255), 2)
