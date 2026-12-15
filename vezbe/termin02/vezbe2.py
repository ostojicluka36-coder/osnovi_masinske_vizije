import numpy as np
import matplotlib.pyplot as plt
from skimage import io
from skimage.transform import rescale, resize


img = io.imread('lena.png')

y = np.arange(img.shape[0]).reshape(-1, 1) - np.floor(img.shape[0]/2)
x = np.arange(img.shape[1]) - np.floor(img.shape[1]/2)
De = np.sqrt((x - 0)**2 + (y - 0)**2)

M = De < np.floor(img.shape[0]/2)

img_masked1 = img * M

img_masked2 = img.copy()
img_masked2[~M] = 0

plt.figure(figsize=(14,10))
plt.subplot(1,4,1)
plt.imshow(img, cmap='gray')
plt.title('Originalna slika')

plt.subplot(1,4,2)
plt.imshow(M, cmap='gray')
plt.title('Slika maske')

plt.subplot(1,4,3)
plt.imshow(img_masked1, cmap='gray')
plt.title('Slika maskirana množenjem')

plt.subplot(1,4,4)
plt.imshow(img_masked2, cmap='gray')
plt.title('Slika maskirana indeksiranjem')
plt.show()



