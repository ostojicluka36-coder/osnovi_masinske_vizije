import numpy as np
import matplotlib.pyplot as plt
from skimage import io

img = np.zeros((80, 80))
img[40-4:40+4,40-8:40+8] = 1

IMG = np.fft.fft2(img)
AMP = np.abs(IMG)


import matplotlib.pyplot as plt

plt.figure(figsize=(14,5))
plt.subplot(1,3,1)
plt.imshow(img, cmap='gray')
plt.title('Slika pravougaonika')
plt.colorbar()

plt.subplot(1,3,2)
plt.imshow(AMP, cmap='gray')
plt.title('Amplitudski spektar')
plt.colorbar()

plt.subplot(1,3,3)
plt.imshow(np.log(AMP+1), cmap='gray')
plt.title('Skaliran amplitudski spektar')
plt.colorbar()
plt.show()
