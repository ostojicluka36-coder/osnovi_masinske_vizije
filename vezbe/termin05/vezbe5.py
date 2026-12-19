import numpy as np
import matplotlib.pyplot as plt
from skimage import io
from scipy import signal
from scipy import ndimage

def myImfilter(img, kernel, padding='symmetric'):
    out = np.zeros(img.shape)

    pad_rows = kernel.shape[0]//2
    pad_columns = kernel.shape[1]//2

    img_p = np.pad(img, ((pad_rows, pad_rows), (pad_columns, pad_columns)), mode=padding)

    for row in range(out.shape[0]):
        for column in range(out.shape[1]):
            region = img_p[row: row+kernel.shape[0], column: column+kernel.shape[1]]

            res = (region * kernel).sum()

            out[row, column] = res

    return out


img = io.imread('peppers.png')
plt.figure(figsize=(14, 10))
plt.subplot(1, 4, 1)
plt.imshow(img, cmap='gray')
plt.title('Originalna slika')

kernel_shape = [(21, 21), (11, 5), (3, 7)]

for i, shape in enumerate(kernel_shape):
    w = np.ones(shape) / np.prod(shape)
    out = myImfilter(img, w, 'symmetric')
    plt.subplot(1, 4, i + 2)
    plt.imshow(out, cmap='gray')
    plt.title(f'Filtrirana slika sa\n {shape} box filtrom')

plt.show()
