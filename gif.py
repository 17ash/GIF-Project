
import imageio.v3 as iio
from pathlib import Path

input_frames = ["f1-1.png", "f1-2.png"]

frames = [iio.imread(Path(frame)) for frame in input_frames]
iio.imwrite("F1-GIF.gif", frames, duration=500, loop=0)
print("GIF created successfully.")

