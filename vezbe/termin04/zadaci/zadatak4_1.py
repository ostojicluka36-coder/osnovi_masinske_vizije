import numpy as np
import matplotlib.pyplot as plt
from skimage import io

def imageHist(img, bin_num, interval, step):
    hist = np.zeros(bin_num)
    bin_length = round(256/bin_num)
    for i in img.ravel()[::step]:
       if interval[0] < i < interval[1]:
            hist[round(i/bin_length)] += 1

    return hist

img = io.imread('../mam_2.png')

hist = imageHist(img, 100, (40, 255), 2)

plt.figure(figsize=(10, 5))
plt.plot(np.arange(100), hist)
plt.show()






