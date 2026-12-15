import numpy as np
import matplotlib.pyplot as plt
from skimage import io
from skimage.transform import rescale, resize

img = io.imread('/home/luka/faks/osnovi_masinske_vizije/vezbe/termin02/baboon.png')

# x4
img_2a = rescale(img, 1/4, order=0, preserve_range=True)
img_2b = resize(img_2a, img.shape, order=0, preserve_range=True)

# x8
img_3a = rescale(img, 1/8, order=0, preserve_range=True)
img_3b = resize(img_3a, img.shape, order=0, preserve_range=True)

# x16
img_4a = rescale(img, 1/16, order=0, preserve_range=True)
img_4b = resize(img_4a, img.shape, order=0, preserve_range=True)

plt.figure(figsize=(14,5))

plt.subplot(1,4,1)
plt.title('Originalna slika')
plt.imshow(img, cmap='gray')

plt.subplot(1,4,2)
plt.title('Slika umanjena pa uvecana 4x')
plt.imshow(img_2b, cmap='gray')

plt.subplot(1,4,3)
plt.title('Slika umanjena pa uvecana 8x')
plt.imshow(img_3b, cmap='gray')

plt.subplot(1,4,4)
plt.title('Slika umanjena pa uvecana 16x')
plt.imshow(img_4b, cmap='gray')

plt.show()

print(img.shape)
print(img_2b.shape)
print(img_3b.shape)
print(img_4b.shape)
