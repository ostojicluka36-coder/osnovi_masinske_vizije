import numpy as np
import matplotlib.pyplot as plt
from skimage import io, color
from skimage.transform import resize, rescale

def magnifier(img: np.ndarray, xy: tuple) -> np.ndarray:
    u, v = xy

    img_padded = np.pad(img, ((50, 50), (50, 50)), mode='constant', constant_values=0)
    img_part = img_padded[u : u + 101, v : v + 101]
    img_4x = rescale(img_part, 4, order=1, preserve_range=True)

    return img_4x


img = io.imread("../balac.png")
img = color.rgba2rgb(img)
img = color.rgb2gray(img)
img_resize = resize(img, (512, 512), order=1, preserve_range=True)
x, y = (120, 105)
new_img = magnifier(img, (x, y))

print(new_img.shape)

fig = plt.figure()
plt.imshow(new_img, cmap='gray')
plt.show()


