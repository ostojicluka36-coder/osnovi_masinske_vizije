import numpy as np
import matplotlib.pyplot as plt
from skimage import io


img = io.imread('cat.png')

lut1 = np.linspace(0, 50, 101)
lut2 = np.linspace(50, 250, 101)
lut3 = np.linspace(250, 255, 56)
LUT = np.concatenate((lut1[:-1], lut2[:-1], lut3), axis=0)

img_2 = LUT[img]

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
