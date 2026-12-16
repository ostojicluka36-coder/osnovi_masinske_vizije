import numpy as np
import matplotlib.pyplot as plt
from skimage import io

def tissueEmphasis(img, p1, p2):
    lut1 = np.linspace(0, 5, p1 + 1)
    lut2 = np.linspace(5, 245, p2 - p1 + 1)
    lut3 = np.linspace(245, 255, 256 - p2)
    LUT = np.concatenate((lut1[:-1], lut2[:-1], lut3), axis=0)

    img_2 = LUT[img]

    return img_2, LUT


img = io.imread('../mam_1.png')

img_2, LUT = tissueEmphasis(img, 115, 120)

plt.figure(figsize=(14,10))
plt.subplot(1,3,1)
plt.imshow(img, cmap='gray')
plt.title('Originalna slika')

plt.subplot(1,3,2)
plt.plot(np.arange(256), LUT)
plt.axis('square')
plt.xlabel('ulazni intenzitet')
plt.ylabel('izlazni intenzitet')
plt.title('LUT')

plt.subplot(1,3,3)
plt.imshow(img_2, cmap='gray')
plt.title('Modifikovana slika')
plt.show()