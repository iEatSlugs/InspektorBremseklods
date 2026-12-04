import depthai as dai


def start_kamera():
    # starter OAK-D kameraet i 1280x720
    pipeline = dai.Pipeline()
    cam = pipeline.create(dai.node.Camera).build()
    q = cam.requestOutput((1280, 720)).createOutputQueue(maxSize=1, blocking=False)
    pipeline.start()
    return pipeline, q


def tag_billede(q):
    return q.get().getCvFrame()
