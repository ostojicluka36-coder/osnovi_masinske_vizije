import numpy as np
import matplotlib.pyplot as plt
from skimage import io

img = io.imread('cat.png')

img_flipud = np.flipud(img).copy()
img_fliplr = np.fliplr(img).copy()

fig = plt.figure()

plt.subplot(2, 2, 1)
plt.imshow(img_flipud, cmap='gray')
plt.title('Flipovana up down')

plt.subplot(2, 2, 2)
plt.imshow(img_fliplr, cmap='gray')
plt.title('Flipovana left right')

plt.subplot(2, 2, 3)
plt.imshow(img, cmap='gray')
plt.title('Originalna slika')

fig.subplots_adjust(hspace=0.5)

plt.show()
