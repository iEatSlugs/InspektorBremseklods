def pixel_til_robot(M, x, y):
    # regner pixel om til mm for robotten med matricen fra kalibreringen
    rx = M[0, 0] * x + M[0, 1] * y + M[0, 2]
    ry = M[1, 0] * x + M[1, 1] * y + M[1, 2]
    return rx, ry


def find_drejning(retning, ref_retning):
    drejning = retning - ref_retning
    # holder den mellem -180 og 180 så robotten drejer den korteste vej
    if drejning > 180:
        drejning = drejning - 360
    if drejning < -180:
        drejning = drejning + 360
    return drejning
