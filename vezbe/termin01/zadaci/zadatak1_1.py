import numpy as np
import matplotlib.pyplot as plt
from skimage import io

img = io.imread('/home/luka/faks/osnovi_masinske_vizije/vezbe/termin01/ct_1.png')

fig = plt.figure()

plt.subplot(1, 2, 1)
plt.imshow(img, vmin=3000, vmax=4000, cmap='gray')
plt.title('Kostano tkivo')

plt.subplot(1, 2, 2)
plt.imshow(img, vmin=2800, vmax=3150, cmap='gray')
plt.title('Meko tkivo')

plt.show()
