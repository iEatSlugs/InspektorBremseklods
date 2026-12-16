import socket
import cv2 as cv
import numpy as np
from camera import start_kamera, tag_billede
from find_klods import find_klodser, find_direction, zone_X
from tjek import tjek_klods, farve_tjek, formafvigelse, max_formafvigelse
from robotdata import pixel_til_robot, find_drejning
from tegn import tegn

#relevante filer til at finde klodserne og tjekke dem mod referencerne
ref_countur_a = np.load("ref_countur_a.npy")
ref_direction_a = np.load("ref_direction_a.npy")
ref_direction_b = np.load("ref_direction_b.npy")
ref_countur_b = np.load("ref_countur_b.npy")
M = np.load("kalibrering.npy")

# PCen er server og venter på robotten på port 30000
server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("192.168.137.2", 30000))
server.listen(1)

pipeline, q = start_kamera()
while True:
    # venter her til robotten spørger, og tager så et nyt billede
    forbindelse, adresse = server.accept()
    img = tag_billede(q)
    klodser = find_klodser(img)
    
    status = 0
    rx = 0
    ry = 0
    drejning = 0
    if len(klodser) > 0:
        # tag klodsen længst til venstre, den er tættest på zonen
        kontur, x, y, hul = klodser[0]
        for klods in klodser:
            if klods[1] < x:
                kontur, x, y, hul = klods
        print("A:", round(cv.matchShapes(kontur, ref_countur_a, cv.CONTOURS_MATCH_I3, 0), 3),
              "B:", round(cv.matchShapes(kontur, ref_countur_b, cv.CONTOURS_MATCH_I3, 0), 3),
              "brun:", round(farve_tjek(img, kontur), 3))
        if hul is not None:
               print("formafvigelse A:", formafvigelse(img, kontur, ref_countur_a, find_drejning(find_direction(x, y, hul), ref_direction_a)),
                  "formafvigelse B:", formafvigelse(img, kontur, ref_countur_b, find_drejning(find_direction(x, y, hul), ref_direction_b)))
        # definationerne af statemachine og relevante tjek: 1 = på vej, 2 = Klods A OK, Klods B OK 4 = fejl
        if x > zone_X:
            status = 1
        elif tjek_klods(kontur, hul, ref_countur_a) and farve_tjek(img, kontur) < 0.05 and formafvigelse(img, kontur, ref_countur_a, find_drejning(find_direction(x, y, hul), ref_direction_a)) < max_formafvigelse:
            status = 2
            rx, ry = pixel_til_robot(M, x, y)
            drejning = find_drejning(find_direction(x, y, hul), ref_direction_a)
        elif tjek_klods(kontur, hul, ref_countur_b) and farve_tjek(img, kontur) < 0.05 and formafvigelse(img, kontur, ref_countur_b, find_drejning(find_direction(x, y, hul), ref_direction_b)) < max_formafvigelse:
            status = 3
            rx, ry = pixel_til_robot(M, x, y)
            drejning = find_drejning(find_direction(x, y, hul), ref_direction_b)
        else:
            status = 4

    # sender(status,x,y,drejning) så roboten kan læse det med socket_read_ascii_float
    forbindelse.sendall(f"({status},{rx:.1f},{ry:.1f},{drejning:.1f})\n".encode())
    forbindelse.close()
    print(status, round(rx, 1), round(ry, 1), round(drejning))

    tegn(img, klodser)
    cv.imshow("Visio", img)
    cv.waitKey(1)
