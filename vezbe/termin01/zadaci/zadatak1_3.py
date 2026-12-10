import numpy as np
import matplotlib.pyplot as plt
from skimage import io

img_1 = io.imread('/home/luka/faks/osnovi_masinske_vizije/vezbe/termin01/rtg_1.png')
img_2 = io.imread('/home/luka/faks/osnovi_masinske_vizije/vezbe/termin01/rtg_2.png')
img_3 = io.imread('/home/luka/faks/osnovi_masinske_vizije/vezbe/termin01/rtg_3.png')

N_1, M_1 = img_1.shape
img_1_crop = img_1[round(N_1*0.1):round(N_1*0.75),
                   round(M_1*0.15):round(M_1*0.8)].copy()

N_2, M_2 = img_2.shape
img_2_crop = img_2[round(N_2*0.25):round(N_2*0.765),
                   round(M_2*0.24):round(M_2*0.75)].copy()

N_3, M_3 = img_3.shape
img_3_crop = img_3[round(N_3*0.18):round(N_3*0.82),
                   round(M_3*0.26):round(M_3*0.73)].copy()

io.imsave('../rtg_1_cropped.png', img_1_crop)
io.imsave('../rtg_2_cropped.png', img_2_crop)
io.imsave('../rtg_3_cropped.png', img_3_crop)

fig = plt.figure()

plt.subplot(1, 3, 1)
plt.imshow(img_1_crop, vmin=0, vmax=255, cmap='gray')
plt.title('rtg_1.png')

plt.subplot(1, 3, 2)
plt.imshow(img_2_crop, vmin=0, vmax=255, cmap='gray')
plt.title('rtg_2.png')

plt.subplot(1, 3, 3)
plt.imshow(img_3_crop, vmin=0, vmax=255, cmap='gray')
plt.title('rtg_3.png')

fig.subplots_adjust(wspace=0.5)

plt.show()