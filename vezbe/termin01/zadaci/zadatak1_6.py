import numpy as np
import matplotlib.pyplot as plt
from skimage import io

img = io.imread('/home/luka/faks/osnovi_masinske_vizije/vezbe/termin01/boat.png')

N, M = img.shape
img_crop = img[round(N*0.15):round(N*0.85),
               round(M*0.15):round(M*0.85)]

img_crop[:] = np.clip(img_crop.astype(float)*2, 0, 255)

fig = plt.figure()
plt.imshow(img, cmap='gray')
plt.show()