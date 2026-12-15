import cmath
import numpy as np
import matplotlib.pyplot as plt
from skimage import io
from skimage.transform import resize, rescale

N, M = 51, 51

promene_po_row = np.arange(0, M, 1)
promene_po_col = np.arange(0, N, 1)

x, y = np.meshgrid(promene_po_col, promene_po_row)

# City block
D4 = np.abs(y - N//2) + np.abs(x - M//2)

# Chessboard
D8 = np.maximum(np.abs(y - N//2), np.abs(x - M//2))

fig = plt.figure()
plt.subplot(1, 2, 1)
plt.imshow(D4, cmap='gray')
plt.title('City block')

plt.subplot(1, 2, 2)
plt.imshow(D8, cmap='gray')
plt.title('Chessboard')

plt.show()
