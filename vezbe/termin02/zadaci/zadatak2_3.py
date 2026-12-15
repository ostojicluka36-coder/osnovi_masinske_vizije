import numpy as np
import matplotlib.pyplot as plt
from skimage import io, color
from skimage.transform import resize, rescale

def fastIntensityResPreview(img: np.ndarray, num_bits: int) -> np.ndarray:

    img_smaller = rescale(img, 1/5, order=0, preserve_range=True)

    bit_string = '1'*num_bits + '0'*(8 - num_bits)
    quant_mask = int(bit_string, 2)
    Q = img_smaller & quant_mask
    Q = np.round(Q/quant_mask*255).astype('uint8')

    img_output = rescale(Q, 5, order=0, preserve_range=True)

    return img_output


img = io.imread('../balac.png')
img = color.rgba2rgb(img)
img = color.rgb2gray(img)
img_resize = resize(img, (512, 512), order=1, preserve_range=True)
img_smaller = (img_resize * 255).astype(np.uint8)

transformed_image = fastIntensityResPreview(img_smaller, 2)

fig = plt.figure()
plt.imshow(transformed_image, cmap='gray')
plt.show()


