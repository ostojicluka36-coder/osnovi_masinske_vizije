import numpy as np
import matplotlib.pyplot as plt
from skimage import io
from scipy import ndimage, signal

def alphaTrimmedMeanFilt(g, S_shape, alpha):
    f = np.zeros(g.shape)

    pad_rows = S_shape[0]//2
    pad_cols = S_shape[1]//2

    img_p = np.pad(g, ((pad_rows, ), (pad_cols, )), mode='symmetric')

    for row in range(f.shape[0]):
        for col in range(f.shape[1]):
            region = img_p[row:row+S_shape[0], col:col+S_shape[1]]

            region = np.sort(region, axis=None)

            res = region[alpha//2:-alpha//2].mean()

            f[row, col] = res

    return f


img = io.imread('lena.png')

# Gausov sum
rng = np.random.default_rng()
img_noisy = img + rng.standard_normal(size=img.shape)*np.sqrt(100) + 0
img_noisy = np.clip(img_noisy, 0, 255)

# So i biber sum
p = rng.uniform(size=img.shape)
p0 = 0.05
img_noisy[p < p0/2] = 0
img_noisy[(p < p0) & (p >= p0/2)] = 255

S_shape = (3, 3)
alpha = 4

psnr = 10*np.log10(255**2/((img - img_noisy)**2).mean())
print(psnr)

img_f1 = alphaTrimmedMeanFilt(img_noisy, S_shape, alpha)

psnr = 10*np.log10(255**2/((img - img_f1)**2).mean())
print(psnr)

##### PLOT #####

plt.figure()
plt.subplot(1, 2, 1)
plt.imshow(img_noisy, vmin=0, vmax=255, cmap='gray')
plt.title('Originalna slika')

plt.subplot(1, 2, 2)
plt.imshow(img_f1, vmin=0, vmax=255, cmap='gray')
plt.title('Sum slika')

plt.show()
