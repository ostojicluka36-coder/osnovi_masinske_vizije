import numpy as np
import matplotlib.pyplot as plt
from skimage import io

def normalizeImRange(img: np.ndarray) -> np.ndarray:
    img = (img - img.min()) / (img.max() - img.min())
    return img

def setRange(min_intensity: int, max_intensity: int, img: np.ndarray) -> np.ndarray:
    img_custom_range = normalizeImRange(img)

    img_custom_range = (max_intensity - min_intensity) * img_custom_range + min_intensity

    return img_custom_range

img = io.imread('/home/luka/faks/osnovi_masinske_vizije/vezbe/termin01/zelda.png')

img_2 = setRange(30, 200, img)

print(f"min = {img_2.min()}, max = {img_2.max()}\n")

fig = plt.figure()
plt.imshow(img_2, cmap='gray')
plt.show()