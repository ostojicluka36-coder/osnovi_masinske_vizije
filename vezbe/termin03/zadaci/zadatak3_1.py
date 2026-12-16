import numpy as np
import matplotlib.pyplot as plt
from skimage import io

def correctUnprocessed(img):
    img_float = img.astype('float')
    img_float += 1
    img_log = np.log(img_float)
    img_log = np.round(img_log / np.max(img_log) * 255).astype('uint8')

    LUT = 255 - np.arange(0, 256)

    img_out = LUT[img_log]

    return img_out


img = io.imread('../rtg_3.png')

img_log = correctUnprocessed(img)

plt.imshow(img_log, cmap='gray')
plt.show()