from sounddevice import InputStream
from pygame import *

fs = 44100
chunk = 1024
width, height = 800, 400

init()
screen = display.set_mode((width, height))
display.set_caption("Visual Sound")
clock = time.Clock()

data = [0.0] * chunk

def audio_callback(indata, frames, time_info, status):
    global data
    if status:
        print(status)
    data = [s * (height // 2) for s in indata[:, 0].tolist()]

stream = InputStream(
    callback=audio_callback,
    channels=1,
    samplerate=fs,
    blocksize=chunk,
    dtype="float32"
)
stream.start()

run = True
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False

    screen.fill((0, 0, 0))
    points = []

    for i, s in enumerate(data):
        x = int(i * width / chunk)
        y = int(height // 2 + s)
        points.append((x, y))

    if len(points) > 1:
        draw.lines(screen, (0, 255, 255), False, points, 2)

    display.flip()
    clock.tick(60)

stream.stop()
quit()