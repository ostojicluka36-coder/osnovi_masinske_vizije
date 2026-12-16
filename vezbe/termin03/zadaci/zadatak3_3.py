import numpy as np
import matplotlib.pyplot as plt
from skimage import io

def gammaCorrection(input, gamma):
  c = 65535**(1-gamma)
  LUT = c * np.arange(0,65536)**gamma
  LUT = np.round(LUT).astype('uint16')

  img_2 = LUT[input]
  img_2 = np.round(img_2/np.max(img_2)*255).astype('uint8')

  return img_2, LUT


img = io.imread('../undercurrent.jpg')

img_2, LUT = gammaCorrection(img, 0.5)

plt.figure(figsize=(14,5))
plt.subplot(1,3,1)
plt.imshow(img, vmin = 0, vmax = 255, cmap='gray')
plt.title('Originalna slika')

plt.subplot(1,3,2)
plt.plot(np.arange(0,65536), LUT)
plt.axis('square') # kvadratni oblik prikaza
plt.xlabel('ulazni intenzitet')
plt.ylabel('izlazni intenzitet')
plt.title('LUT')

plt.subplot(1,3,3)
plt.imshow(img_2, vmin = 0, vmax = 255, cmap='gray')
plt.title('Slika dobijena gama korekcijom')
plt.show()