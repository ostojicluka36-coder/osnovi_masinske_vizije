import numpy as np
import matplotlib.pyplot as plt
from skimage import io

def moj_fliplr(img: np.ndarray) -> np.ndarray:
    _, M = img.shape
    img_flip = img.copy()
    c = M // 2

    for i in range(c):
        img_flip[:, i] = img[:, M - i - 1]
        img_flip[:, M - i - 1] = img[:, i]

    return img_flip

img = io.imread('/home/luka/faks/osnovi_masinske_vizije/vezbe/termin01/rtg_4.png')

img_flip = moj_fliplr(img)

fig = plt.figure()

plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title('Originalna slika')

plt.subplot(1, 2, 2)
plt.imshow(img_flip, cmap='gray')
plt.title('Obrnuta slika')

fig.subplots_adjust(wspace=0.3)

plt.show()
