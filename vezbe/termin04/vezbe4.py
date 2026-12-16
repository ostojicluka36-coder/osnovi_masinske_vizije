import numpy as np
import matplotlib.pyplot as plt
from skimage import io, exposure


def imageHistEq(img):
    hist = np.histogram(img, bins=np.arange(257), density=True)[0]
    T = 255 * np.cumsum(hist)
    T = np.round(T).astype('uint8')

    return T[img], T


# light
light = io.imread('light.png')
hist_light = np.histogram(light, bins = np.arange(257), density=True)[0]
light_eq, T_light = imageHistEq(light)
hist_light_eq = np.histogram(light_eq, bins = np.arange(257), density=True)[0]

plt.figure(figsize=(14,5))
plt.subplot(1,5,1)
plt.imshow(light, vmin=0, vmax=255, cmap='gray')
plt.title('Originalna slika')

plt.subplot(1,5,2)
plt.plot(np.arange(256), hist_light)
plt.gca().set_box_aspect(1)
plt.title('Polazni histogram')

plt.subplot(1,5,3)
plt.plot(np.arange(256), T_light)
plt.gca().set_box_aspect(1)
plt.title('Funkcija ekvalizacije')

plt.subplot(1,5,4)
plt.imshow(light_eq, vmin=0, vmax=255, cmap='gray')
plt.title('Ekvalizovana slika')

plt.subplot(1,5,5)
plt.plot(np.arange(256), hist_light_eq)
plt.gca().set_box_aspect(1)
plt.title('Ekvalizovani histogram')
plt.tight_layout()
plt.show()



